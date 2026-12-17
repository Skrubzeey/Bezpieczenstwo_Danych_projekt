"""Analiza wyników benchmarku (M5 R8/R9): tabele, nachylenia log-log, wykresy.

Uruchomienie z katalogu głównego repozytorium:

    python -m experiments.analyze

Czyta wszystkie experiments/results/raw_*.csv (po jednym z każdej maszyny),
zapisuje experiments/results/summary.csv, experiments/results/tabele.md
oraz wykresy w plots/.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # zapis do plików, bez okna
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "experiments" / "results"
PLOTS_DIR = ROOT / "plots"

KEYS = ["machine", "experiment", "dataset", "n", "m", "algorithm"]
COLORS = {"kmp": "#1f77b4", "naive": "#ff7f0e"}
LABELS = {"kmp": "KMP", "naive": "naiwny"}
DATASET_LABELS = {
    "uniform_2": "losowy σ=2",
    "uniform_4": "losowy σ=4 (DNA)",
    "uniform_26": "losowy σ=26",
    "uniform_256": "losowy σ=256 (bajty)",
    "natural_pl": "naturalny PL",
    "natural_en": "naturalny EN",
    "naive_worst": "pesymistyczny naiwny",
    "all_matches": "wzorzec wszędzie",
    "kmp_worst": "pesymistyczny KMP",
}
MAIN_DATASETS = ["uniform_26", "natural_pl", "naive_worst"]
TYPE_DATASETS = [
    "uniform_2", "uniform_4", "uniform_26", "uniform_256", "natural_pl", "natural_en",
]  # fmt: skip


def load():
    files = sorted(RESULTS_DIR.glob("raw_*.csv"))
    if not files:
        raise SystemExit("Brak plików experiments/results/raw_*.csv")
    df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    df["time_ms"] = df["time_ns"] / 1e6
    # normalizacja: czas / czas benchmarku referencyjnego -> wynik bez jednostek
    df["time_norm"] = df["time_ns"] / df["ref_ns"]
    return df


def q1(x):
    return x.quantile(0.25)


def q3(x):
    return x.quantile(0.75)


def summarize(df):
    s = (
        df.groupby(KEYS)
        .agg(
            median_ms=("time_ms", "median"),
            q1_ms=("time_ms", q1),
            q3_ms=("time_ms", q3),
            repeats=("time_ms", "size"),
            median_norm=("time_norm", "median"),
            comparisons=("comparisons", "first"),
            occurrences=("occurrences", "first"),
            peak_mem_bytes=("peak_mem_bytes", "first"),
        )
        .reset_index()
    )
    s["iqr_ms"] = s["q3_ms"] - s["q1_ms"]
    s["comparisons_per_char"] = s["comparisons"] / s["n"]
    return s


def slopes(s):
    """Nachylenie prostej dopasowanej do log(czas) od log(n) lub log(m).

    Nachylenie ~1 oznacza wzrost liniowy, ~0 brak zależności.
    """
    rows = []
    for (machine, experiment, dataset, algorithm), g in s.groupby(
        ["machine", "experiment", "dataset", "algorithm"]
    ):
        if experiment not in ("time_vs_n", "time_vs_m"):
            continue
        x = g["n"] if experiment == "time_vs_n" else g["m"]
        if len(g) < 3:
            continue
        slope, _ = np.polyfit(np.log10(x), np.log10(g["median_ms"]), 1)
        rows.append(
            {
                "machine": machine,
                "experiment": experiment,
                "dataset": dataset,
                "algorithm": algorithm,
                "slope": slope,
            }
        )
    return pd.DataFrame(rows)


def machine_spread(s):
    """Rozrzut między maszynami (współczynnik zmienności) przed i po normalizacji."""
    if s["machine"].nunique() < 2:
        return None
    g = s.groupby(["experiment", "dataset", "n", "m", "algorithm"])
    cv = pd.DataFrame(
        {
            "cv_raw": g["median_ms"].std() / g["median_ms"].mean(),
            "cv_norm": g["median_norm"].std() / g["median_norm"].mean(),
            "machines": g["machine"].nunique(),
        }
    ).reset_index()
    return cv[cv["machines"] >= 2]


# ---------------------------------------------------------------------------
# Tabele markdown
# ---------------------------------------------------------------------------


def md_table(df, floatfmt="{:.3g}"):
    def fmt(v):
        if isinstance(v, float):
            return floatfmt.format(v)
        return str(v)

    lines = [
        "| " + " | ".join(df.columns) + " |",
        "|" + "---|" * len(df.columns),
    ]
    lines += ["| " + " | ".join(fmt(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join(lines)


def write_tables(s, sl, spread):
    out = ["# Tabele wyników (wygenerowane przez experiments/analyze.py)\n"]

    for machine, sm in s.groupby("machine"):
        out.append(f"## Maszyna: {machine}\n")

        t = sm[(sm.experiment == "time_vs_n")].copy()
        t["zbiór"] = t["dataset"].map(DATASET_LABELS)
        t["algorytm"] = t["algorithm"].map(LABELS)
        t = t[["zbiór", "n", "m", "algorytm", "median_ms", "iqr_ms", "repeats",
               "comparisons", "comparisons_per_char", "occurrences"]]  # fmt: skip
        t.columns = ["zbiór", "n", "m", "algorytm", "mediana [ms]", "IQR [ms]",
                     "powtórzenia", "porównania", "porównania / n", "wystąpienia"]  # fmt: skip
        out.append("### Czas w funkcji n (m = 16)\n")
        out.append(md_table(t) + "\n")

        t = sm[(sm.experiment == "time_vs_m")].copy()
        t["zbiór"] = t["dataset"].map(DATASET_LABELS)
        t["algorytm"] = t["algorithm"].map(LABELS)
        t = t[["zbiór", "n", "m", "algorytm", "median_ms", "iqr_ms", "repeats",
               "comparisons", "peak_mem_bytes"]]  # fmt: skip
        t.columns = ["zbiór", "n", "m", "algorytm", "mediana [ms]", "IQR [ms]",
                     "powtórzenia", "porównania", "pamięć szczytowa [B]"]  # fmt: skip
        out.append("### Czas i pamięć w funkcji m (n = 20 000)\n")
        out.append(md_table(t) + "\n")

        t = sm[(sm.experiment == "pattern_lengths")].copy()
        if len(t):
            t["zbiór"] = t["dataset"].map(DATASET_LABELS)
            t["algorytm"] = t["algorithm"].map(LABELS)
            t = t[["zbiór", "n", "m", "algorytm", "median_ms", "iqr_ms", "repeats",
                   "comparisons_per_char", "occurrences"]]  # fmt: skip
            t.columns = ["zbiór", "n", "m", "algorytm", "mediana [ms]", "IQR [ms]",
                         "powtórzenia", "porównania / n", "wystąpienia"]  # fmt: skip
            out.append("### Długości wzorców 4, 8, 24, 28 (n = 10⁶, dane typowe)\n")
            out.append(md_table(t) + "\n")

        t = sl[sl.machine == machine].copy()
        t["zbiór"] = t["dataset"].map(DATASET_LABELS)
        t["algorytm"] = t["algorithm"].map(LABELS)
        t["względem"] = t["experiment"].map({"time_vs_n": "n", "time_vs_m": "m"})
        t = t[["względem", "zbiór", "algorytm", "slope"]]
        t.columns = ["względem", "zbiór", "algorytm", "nachylenie log-log"]
        out.append("### Nachylenia prostej na skali log-log\n")
        out.append(md_table(t, "{:.2f}") + "\n")

    out.append("## Rozrzut między maszynami\n")
    if spread is None:
        out.append("Wyniki tylko z jednej maszyny – rozrzutu nie da się jeszcze policzyć.\n")
    else:
        out.append(
            f"Mediana współczynnika zmienności po wszystkich punktach: "
            f"przed normalizacją {spread.cv_raw.median():.1%}, "
            f"po normalizacji {spread.cv_norm.median():.1%}.\n"
        )

    (RESULTS_DIR / "tabele.md").write_text("\n".join(out), encoding="utf-8")


# ---------------------------------------------------------------------------
# Wykresy
# ---------------------------------------------------------------------------


def _line(ax, g, x, y="median_ms"):
    for algorithm, ga in g.groupby("algorithm"):
        ga = ga.sort_values(x)
        ax.errorbar(
            ga[x], ga[y],
            yerr=[ga[y] - ga["q1_ms"], ga["q3_ms"] - ga[y]] if y == "median_ms" else None,
            marker="o", color=COLORS[algorithm], label=LABELS[algorithm], capsize=3,
        )  # fmt: skip


def plot_time_vs(s, experiment, x, fixed_label, filename):
    fig, axes = plt.subplots(1, len(MAIN_DATASETS), figsize=(15, 4.5))
    for ax, dataset in zip(axes, MAIN_DATASETS):
        _line(ax, s[(s.experiment == experiment) & (s.dataset == dataset)], x)
        ax.set(xscale="log", yscale="log", xlabel=x, ylabel="czas [ms] (mediana, IQR)")
        ax.set_title(DATASET_LABELS[dataset])
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()
    fig.suptitle(f"Czas w funkcji {x} ({fixed_label}) – KMP vs naiwny")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / filename, dpi=150)
    plt.close(fig)


def plot_alphabet(s):
    g = s[(s.experiment == "time_vs_n") & (s.n == 10**6) & s.dataset.isin(TYPE_DATASETS)]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 4.5))
    x = np.arange(len(TYPE_DATASETS))
    for i, algorithm in enumerate(["kmp", "naive"]):
        ga = g[g.algorithm == algorithm].set_index("dataset").reindex(TYPE_DATASETS)
        ax1.bar(x + (i - 0.5) * 0.4, ga["median_ms"], 0.4,
                color=COLORS[algorithm], label=LABELS[algorithm])  # fmt: skip
        ax2.bar(x + (i - 0.5) * 0.4, ga["comparisons_per_char"], 0.4,
                color=COLORS[algorithm], label=LABELS[algorithm])  # fmt: skip
    labels = [DATASET_LABELS[d] for d in TYPE_DATASETS]
    ax1.set(ylabel="czas [ms] (mediana)", title="Czas, n = 10⁶, m = 16")
    ax2.set(ylabel="porównania / znak tekstu", title="Porównania na znak, n = 10⁶, m = 16")
    for ax in (ax1, ax2):
        ax.set_xticks(x, labels, rotation=25, ha="right")
        ax.grid(True, axis="y", alpha=0.3)
        ax.legend()
    fig.suptitle("Wpływ rozmiaru alfabetu i typu danych")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "alfabet_i_typ_danych.png", dpi=150)
    plt.close(fig)


def plot_worst_case(s):
    g = s[(s.experiment == "time_vs_m") & (s.dataset == "naive_worst")]
    n = int(g["n"].iloc[0])
    m = np.array(sorted(g["m"].unique()))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.5))
    for algorithm, ga in g.groupby("algorithm"):
        ga = ga.sort_values("m")
        ax1.plot(ga["m"], ga["comparisons"], "o", color=COLORS[algorithm],
                 label=f"{LABELS[algorithm]} – pomiar")  # fmt: skip
    ax1.plot(m, (n - m + 1) * m, "--", color=COLORS["naive"], label="teoria: (n−m+1)·m")
    ax1.plot(m, np.full(len(m), 2 * n), "--", color=COLORS["kmp"], label="teoria: 2n")
    ax1.set(xscale="log", yscale="log", xlabel="m", ylabel="liczba porównań",
            title="Porównania znaków")  # fmt: skip
    _line(ax2, g, "m")
    ax2.set(xscale="log", yscale="log", xlabel="m", ylabel="czas [ms] (mediana, IQR)",
            title="Czas")  # fmt: skip
    for ax in (ax1, ax2):
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()
    n_label = f"{n:_}".replace("_", " ")
    fig.suptitle(f"Przypadek pesymistyczny (T = aⁿ, P = aᵐ⁻¹b, n = {n_label}): "
                 "naiwny O(n·m) vs KMP O(n+m)")  # fmt: skip
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "przypadek_pesymistyczny.png", dpi=150)
    plt.close(fig)


def plot_machines(s):
    g = s[(s.experiment == "time_vs_n") & (s.n == 10**6) & (s.algorithm == "kmp")
          & s.dataset.isin(TYPE_DATASETS)]  # fmt: skip
    machines = sorted(g["machine"].unique())
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 4.5))
    x = np.arange(len(TYPE_DATASETS))
    width = 0.8 / len(machines)
    for i, machine in enumerate(machines):
        gm = g[g.machine == machine].set_index("dataset").reindex(TYPE_DATASETS)
        offset = (i - (len(machines) - 1) / 2) * width
        ax1.bar(x + offset, gm["median_ms"], width, label=machine)
        ax2.bar(x + offset, gm["median_norm"], width, label=machine)
    labels = [DATASET_LABELS[d] for d in TYPE_DATASETS]
    ax1.set(ylabel="czas [ms]", title="Przed normalizacją")
    ax2.set(ylabel="czas / czas benchmarku referencyjnego", title="Po normalizacji")
    for ax in (ax1, ax2):
        ax.set_xticks(x, labels, rotation=25, ha="right")
        ax.grid(True, axis="y", alpha=0.3)
        ax.legend(title="maszyna")
    fig.suptitle("KMP, n = 10⁶, m = 16 – czasy z różnych maszyn")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "maszyny_normalizacja.png", dpi=150)
    plt.close(fig)


def plot_memory(s):
    datasets = ["uniform_26", "natural_pl", "all_matches"]
    fig, axes = plt.subplots(1, len(datasets), figsize=(15, 4.5))
    for ax, dataset in zip(axes, datasets):
        g = s[(s.experiment == "time_vs_m") & (s.dataset == dataset)]
        for algorithm, ga in g.groupby("algorithm"):
            ga = ga.sort_values("m")
            ax.plot(ga["m"], ga["peak_mem_bytes"], "o-", color=COLORS[algorithm],
                    label=LABELS[algorithm])  # fmt: skip
        ax.set(xscale="log", yscale="log", xlabel="m", ylabel="pamięć szczytowa [B]")
        ax.set_title(DATASET_LABELS[dataset])
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()
    fig.suptitle("Dodatkowa pamięć (tracemalloc) w funkcji m, n = 20 000")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "pamiec_od_m.png", dpi=150)
    plt.close(fig)


def main():
    PLOTS_DIR.mkdir(exist_ok=True)
    s = summarize(load())
    # analizujemy osobno każdą maszynę; wykresy (poza porównaniem maszyn) – pierwsza
    first = s[s.machine == sorted(s.machine.unique())[0]]
    sl = slopes(s)
    spread = machine_spread(s)

    s.to_csv(RESULTS_DIR / "summary.csv", index=False)
    write_tables(s, sl, spread)
    plot_time_vs(first, "time_vs_n", "n", "m = 16", "czas_od_n.png")
    plot_time_vs(first, "time_vs_m", "m", "n = 20 000", "czas_od_m.png")
    plot_alphabet(first)
    plot_worst_case(first)
    plot_memory(first)
    plot_machines(s)
    print("Zapisano: experiments/results/summary.csv, tabele.md oraz plots/*.png")


if __name__ == "__main__":
    main()
