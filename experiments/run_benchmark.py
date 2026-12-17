"""Benchmark: KMP vs algorytm naiwny (M5 R8).

Uruchomienie z katalogu głównego repozytorium (każda osoba na swoim komputerze):

    python -m experiments.run_benchmark --machine <imie>

Wynik: experiments/results/raw_<imie>.csv – surowe wyniki, jeden wiersz
na jedno powtórzenie pomiaru, razem z metadanymi maszyny.

Metodyka:
- czas: time.perf_counter_ns, 1 przebieg rozgrzewkowy, REPEATS powtórzeń,
  wyłączony garbage collector; mediana i IQR liczone w analyze.py,
- porównania znaków: liczniki z src/utils.py (osobny przebieg, żeby licznik
  nie spowalniał mierzonego czasu),
- pamięć: tracemalloc (osobny przebieg, bo tracemalloc spowalnia program),
- normalizacja: na początku mierzony jest stały benchmark referencyjny;
  czas / czas_referencyjny = wynik bez jednostek, porównywalny między maszynami.
"""

import argparse
import csv
import gc
import os
import platform
import random
import statistics
import subprocess
import sys
import time
import tracemalloc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from algorithms.kmp_algorithm import kmp_algorithm  # noqa: E402
from algorithms.naive_algorithm import naive_search  # noqa: E402
from utils import kmp_comparisons, naive_comparisons  # noqa: E402

from experiments.datasets import (  # noqa: E402
    ALPHABET_SIZES,
    WORST_CASES,
    natural_case,
    random_text,
    uniform_case,
)

RESULTS_DIR = ROOT / "experiments" / "results"

SEED = 2025
REPEATS = 10

# Siatka parametrów (wersja ograniczona, uzgodniona w zespole).
M_FIXED = 16  # eksperyment "czas w funkcji n"
N_VALUES = [10**3, 10**4, 10**5, 10**6]
N_BIG = 10**7  # tylko uniform_26 – jeden punkt dla bardzo długiego tekstu
N_FIXED = 2 * 10**4  # eksperyment "czas w funkcji m" (+ pamięć)
M_VALUES = [4, 8, 16, 32, 64, 128, 256, 512, 1024]
N_PATTERNS = 10**6  # eksperyment "długości wzorców" na danych typowych
M_PATTERNS = [4, 8, 24, 28]

# Limit porównań naiwnego w przypadkach pesymistycznych: (n-m+1)*m.
# Powyżej tej wartości jeden przebieg w Pythonie trwa zbyt długo.
NAIVE_BUDGET = 2 * 10**7

ALGORITHMS = {
    "kmp": (lambda t, p: kmp_algorithm(text=t, pattern=p), kmp_comparisons),
    "naive": (lambda t, p: naive_search(text=t, pattern=p), naive_comparisons),
}

DATASETS = {
    **{
        f"uniform_{s}": (lambda n, m, rng, s=s: uniform_case(n, m, s, rng))
        for s in ALPHABET_SIZES
    },
    **{
        f"natural_{lang}": (lambda n, m, rng, lang=lang: natural_case(n, m, lang, rng))
        for lang in ("pl", "en")
    },
    **{name: (lambda n, m, rng, f=f: f(n, m)) for name, f in WORST_CASES.items()},
}
TYPICAL = [d for d in DATASETS if d not in WORST_CASES]  # 4 alfabety + PL + EN
EXPERIMENTS = ["time_vs_n", "time_vs_m", "pattern_lengths"]


def grid():
    """(eksperyment, zbiór, n, m) – kolejność nie wpływa na dane (ziarno per punkt)."""
    for dataset in DATASETS:
        for n in N_VALUES:
            yield "time_vs_n", dataset, n, M_FIXED
        for m in M_VALUES:
            yield "time_vs_m", dataset, N_FIXED, m
    yield "time_vs_n", "uniform_26", N_BIG, M_FIXED
    for dataset in TYPICAL:
        for m in M_PATTERNS:
            yield "pattern_lengths", dataset, N_PATTERNS, m


def make_case(dataset, n, m):
    # ziarno zależy od punktu siatki, więc każdy punkt jest powtarzalny osobno
    rng = random.Random(f"{SEED}-{dataset}-{n}-{m}")
    return DATASETS[dataset](n, m, rng)


def skip_naive(dataset, n, m):
    return dataset in WORST_CASES and (n - m + 1) * m > NAIVE_BUDGET


def time_runs(fn, text, pattern, repeats=REPEATS):
    """Czasy [ns] kolejnych powtórzeń, po jednym przebiegu rozgrzewkowym."""
    fn(text, pattern)
    gc_was_enabled = gc.isenabled()
    gc.disable()
    try:
        times = []
        for _ in range(repeats):
            start = time.perf_counter_ns()
            fn(text, pattern)
            times.append(time.perf_counter_ns() - start)
    finally:
        if gc_was_enabled:
            gc.enable()
    return times


def peak_memory(fn, text, pattern):
    """Szczytowa dodatkowa pamięć [B] zaalokowana w trakcie wywołania."""
    tracemalloc.start()
    try:
        fn(text, pattern)
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def _count_a(text, _pattern):
    count = 0
    for c in text:
        if c == "a":
            count += 1
    return count


def reference_ns():
    """Benchmark referencyjny: pętla porównująca 10^6 znaków ze stałym znakiem.

    To ten sam rodzaj pracy co w obu algorytmach (pętla Pythona + porównanie
    znaków), więc jego czas dobrze oddaje "moc" danej maszyny.
    """
    text = random_text(10**6, 26, random.Random(SEED))
    return int(statistics.median(time_runs(_count_a, text, None)))


def cpu_name():
    try:
        if sys.platform == "win32":
            import winreg

            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            )
            return winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
        if sys.platform == "darwin":
            return subprocess.check_output(
                ["sysctl", "-n", "machdep.cpu.brand_string"], text=True
            ).strip()
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def ram_gb():
    try:
        if sys.platform == "win32":
            import ctypes

            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            status = MemoryStatus()
            status.dwLength = ctypes.sizeof(MemoryStatus)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
            total = status.ullTotalPhys
        else:
            total = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
        return round(total / 2**30, 1)
    except (OSError, ValueError, AttributeError):
        return ""


def machine_info(name):
    return {
        "machine": name,
        "os": platform.platform(),
        "cpu": cpu_name(),
        "cores": os.cpu_count(),
        "ram_gb": ram_gb(),
        "python": platform.python_version(),
    }


FIELDS = [
    "machine", "os", "cpu", "cores", "ram_gb", "python", "ref_ns",
    "experiment", "dataset", "n", "m", "algorithm",
    "comparisons", "occurrences", "peak_mem_bytes", "repeat", "time_ns",
]  # fmt: skip


def measure_point(experiment, dataset, n, m):
    """Wiersze CSV (bez metadanych maszyny) dla jednego punktu siatki."""
    text, pattern = make_case(dataset, n, m)
    rows = []
    for algorithm, (fn, count) in ALGORITHMS.items():
        if algorithm == "naive" and skip_naive(dataset, n, m):
            continue
        base = {
            "experiment": experiment,
            "dataset": dataset,
            "n": n,
            "m": m,
            "algorithm": algorithm,
            "comparisons": count(text, pattern),
            "occurrences": len(fn(text, pattern)),
            # pamięć tylko w eksperymencie "w funkcji m" (tam jest zadanie)
            "peak_mem_bytes": (
                peak_memory(fn, text, pattern) if experiment == "time_vs_m" else ""
            ),
        }
        for i, t in enumerate(time_runs(fn, text, pattern)):
            rows.append({**base, "repeat": i, "time_ns": t})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--machine", required=True, help="krótka nazwa, np. imię")
    parser.add_argument(
        "--experiment",
        choices=EXPERIMENTS,
        help="zmierz tylko ten eksperyment i dopisz wyniki do istniejącego pliku",
    )
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out = RESULTS_DIR / f"raw_{args.machine}.csv"

    meta = machine_info(args.machine)
    print("Maszyna:", meta)
    meta["ref_ns"] = reference_ns()
    print(f"Benchmark referencyjny: {meta['ref_ns'] / 1e6:.1f} ms")

    points = [p for p in grid() if args.experiment in (None, p[0])]
    # shortcut: ponowne dopisanie tego samego eksperymentu podwaja powtórzenia, wtedy usuń stare wiersze ręcznie
    append = args.experiment is not None and out.exists()
    started = time.perf_counter()
    with out.open("a" if append else "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not append:
            writer.writeheader()
        for i, point in enumerate(points, 1):
            print(f"[{i}/{len(points)}] {point}", flush=True)
            for row in measure_point(*point):
                writer.writerow({**meta, **row})
            f.flush()  # przy przerwaniu zostają dotychczasowe wyniki

    print(f"Gotowe w {time.perf_counter() - started:.0f} s -> {out}")


if __name__ == "__main__":
    main()
