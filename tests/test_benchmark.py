import pandas as pd
from utils import naive_comparisons

from experiments import analyze, run_benchmark


def test_measure_point_rows():
    rows = run_benchmark.measure_point("time_vs_m", "naive_worst", 200, 8)

    assert len(rows) == 2 * run_benchmark.REPEATS
    naive = [r for r in rows if r["algorithm"] == "naive"]
    assert all(r["comparisons"] == (200 - 8 + 1) * 8 for r in naive)
    assert all(r["time_ns"] > 0 for r in rows)
    assert all(r["peak_mem_bytes"] != "" for r in rows)


def test_same_point_same_data():
    a = run_benchmark.make_case("uniform_4", 500, 8)
    b = run_benchmark.make_case("uniform_4", 500, 8)

    assert a == b


def test_pattern_lengths_grid():
    points = [p for p in run_benchmark.grid() if p[0] == "pattern_lengths"]

    assert len(points) == 6 * 4
    assert {p[1] for p in points} == {
        "uniform_2", "uniform_4", "uniform_26", "uniform_256", "natural_pl", "natural_en",
    }  # fmt: skip
    assert {(p[2], p[3]) for p in points} == {(10**6, m) for m in (4, 8, 24, 28)}


def test_naive_budget_skips_only_worst_cases():
    assert run_benchmark.skip_naive("naive_worst", 10**7, 1024)
    assert not run_benchmark.skip_naive("uniform_26", 10**7, 1024)
    assert not run_benchmark.skip_naive("naive_worst", 2 * 10**4, 1024)


def test_summary_and_slope():
    t, p = run_benchmark.make_case("naive_worst", 100, 4)
    rows = [
        {
            "machine": "x", "experiment": "time_vs_n", "dataset": "d", "n": n, "m": 4,
            "algorithm": "kmp", "repeat": r, "time_ns": n * 1000 + r, "ref_ns": 10**6,
            "comparisons": naive_comparisons(t, p), "occurrences": 0, "peak_mem_bytes": 0,
        }  # fmt: skip
        for n in (10**3, 10**4, 10**5)
        for r in range(5)
    ]
    df = pd.DataFrame(rows)
    df["time_ms"] = df.time_ns / 1e6
    df["time_norm"] = df.time_ns / df.ref_ns

    s = analyze.summarize(df)

    assert list(s["repeats"]) == [5, 5, 5]
    assert list(s["median_ms"]) == [1.000002, 10.000002, 100.000002]
    # czas proporcjonalny do n -> nachylenie 1 na skali log-log
    assert abs(analyze.slopes(s)["slope"].iloc[0] - 1) < 1e-3
