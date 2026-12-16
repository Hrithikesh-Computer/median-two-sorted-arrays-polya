from median_variants_polya import find_median_sorted_arrays


def main() -> int:
    """Print a deterministic offline median example."""
    left = [1, 3]
    right = [2, 4]
    median = find_median_sorted_arrays(left, right)
    print("mode=offline deterministic")
    print(f"median={median}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
