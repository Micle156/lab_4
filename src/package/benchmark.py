import csv
import statistics
import time

from .constants import ALGO_SIZE, ALGORITHMS, GENERATORS, SEED


def benchmark_one(sort_fn, arr):
    times = []
    for i in range(7):
        arr_c = arr.copy()
        t_1 = time.perf_counter()
        sort_fn(arr_c)
        t_2 = time.perf_counter()
        times.append(t_2 - t_1)
    return min(times), statistics.median(times)

def run_benchmark():
    rows = []
    for alg_name, sort_fn in ALGORITHMS.items():
        for case_name, gen_fn in GENERATORS.items():
            for n in ALGO_SIZE[alg_name]:
                data = gen_fn(n, seed=SEED)
                t_min, t_med = benchmark_one(sort_fn, data)
                rows.append({
                    "algorithm": alg_name,
                    "case": case_name,
                    "size": n,
                    "min_s": round(t_min, 6),
                    "median_s": round(t_med, 6),
                })
    return rows

def write_csv(rows, path="benchmark.csv"):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(
            f, fieldnames=["algorithm", "case", "size", "min_s", "median_s"]
        )
        w.writeheader()
        w.writerows(rows)

def print_report(rows):
    by_key = {(r["algorithm"], r["case"], r["size"]): r["min_s"] for r in rows}
    print()
    for alg in ALGORITHMS:
        for case in GENERATORS:
            sizes = sorted(s for (a, c, s) in by_key if a == alg and c == case)
            for s1, s2 in zip(sizes, sizes[1:]):
                t1 = by_key[(alg, case, s1)]
                t2 = by_key[(alg, case, s2)]
                if t1 > 0:
                    print(f"{alg:7} {case:14} t({s2})/t({s1}) = {t2/t1:6.1f}")