"""Сравнение Bubble Sort и Merge Sort; генерация и копирование вне таймера."""
import argparse
import csv
from pathlib import Path
from statistics import median
from time import perf_counter
from .generators import (random_data, sorted_data, reversed_data,
                         nearly_sorted_data, duplicate_data)
from .sorting import bubble_sort, merge_sort

GENERATORS = {"random": random_data, "sorted": sorted_data,
              "reversed": reversed_data, "nearly_sorted": nearly_sorted_data,
              "duplicates": duplicate_data}
SORTS = {"bubble_sort": bubble_sort, "merge_sort": merge_sort}
FIELDS = ["dataset", "size", "algorithm", "repeats", "median_ms", "min_ms"]


def run_benchmark(sizes=(100, 1000, 10000), repeats=5, seed=42,
                  datasets=None, output="results.csv"):
    """Записывает медианное и минимальное время в миллисекундах в CSV."""
    if type(repeats) is not int or repeats < 5:
        raise ValueError("at least 5 repeats are required")
    sizes = tuple(sizes)
    datasets = tuple(GENERATORS if datasets is None else datasets)
    if not sizes or any(type(n) is not int or n < 0 for n in sizes):
        raise ValueError("sizes must be non-negative integers")
    if not datasets or any(name not in GENERATORS for name in datasets):
        raise ValueError("unknown or empty dataset selection")
    rows = []
    for n in sizes:
        for name in datasets:
            data = GENERATORS[name](n, seed=seed)
            expected = sorted(data)
            for algorithm, sort in SORTS.items():
                times = []
                for _ in range(repeats):
                    sample = data.copy()
                    start = perf_counter()
                    result = sort(sample)
                    elapsed = perf_counter() - start
                    if result != expected or sample != data:
                        raise RuntimeError(f"incorrect result: {algorithm}")
                    times.append(elapsed * 1000)
                rows.append(dict(dataset=name, size=n, algorithm=algorithm,
                                 repeats=repeats, median_ms=round(median(times), 6),
                                 min_ms=round(min(times), 6)))
    with Path(output).open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=[100, 1000, 10000])
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--datasets", nargs="+", choices=list(GENERATORS),
                        default=list(GENERATORS))
    parser.add_argument("--output", default="results.csv")
    args = parser.parse_args()
    try:
        rows = run_benchmark(args.sizes, args.repeats, args.seed,
                             args.datasets, args.output)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Saved {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
