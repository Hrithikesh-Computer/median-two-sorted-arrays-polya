from __future__ import annotations

import argparse
import json
from statistics import median
from time import perf_counter

from median_variants_polya import find_median_sorted_arrays, median_by_full_merge


def compare(size: int, repeats: int) -> dict[str, float | int]:
    if size < 1:
        raise ValueError("size must be positive")
    if repeats < 1:
        raise ValueError("repeats must be positive")

    left = list(range(0, size * 2, 2))
    right = list(range(1, size * 2, 2))
    expected = median_by_full_merge(left, right)
    measurements: dict[str, float] = {}
    for name, algorithm in (
        ("partition", find_median_sorted_arrays),
        ("full_merge", median_by_full_merge),
    ):
        durations = []
        for _ in range(repeats):
            started = perf_counter()
            result = algorithm(left, right)
            durations.append(perf_counter() - started)
            if result != expected:
                raise AssertionError(f"{name} returned a result that differs from reference")
        measurements[name] = median(durations)

    return {
        "size_per_input": size,
        "repeats": repeats,
        **measurements,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare two median methods on deterministic local inputs.")
    parser.add_argument("--sizes", nargs="+", type=int, default=[1_000, 10_000, 50_000])
    parser.add_argument("--repeats", type=int, default=5)
    args = parser.parse_args()
    for size in args.sizes:
        print(json.dumps(compare(size, args.repeats), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
