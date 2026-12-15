import random

import pytest

from median_partition import find_median_sorted_arrays
from median_variants import (
    MedianCollection,
    central_records_by_key,
    central_values_two_sorted,
    kth_largest_two_sorted,
    kth_smallest_two_sorted,
    median_by_distributed_counts,
    median_by_partial_merge,
    median_from_frequencies,
    median_from_sorted_iterables,
    median_ignoring_missing,
    median_k_displaced,
    median_k_sorted_arrays,
    median_unsorted,
    quantile_linear,
    rank_bounds,
    sliding_window_medians,
    weighted_median_two_sorted,
)
from merge_reference import find_median_sorted_arrays as merge_median


def test_base_median_implementations_agree() -> None:
    examples = [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5),
        ([], [1], 1.0),
        ([1, 1], [1, 1], 1.0),
    ]
    for left, right, expected in examples:
        assert find_median_sorted_arrays(left, right) == expected
        assert median_by_partial_merge(left, right) == expected
        assert merge_median(left, right) == expected


def test_seeded_rank_differential() -> None:
    rng = random.Random(4004)
    for _ in range(250):
        left = sorted(rng.randint(-50, 50) for _ in range(rng.randint(0, 15)))
        right = sorted(rng.randint(-50, 50) for _ in range(rng.randint(0, 15)))
        merged = sorted(left + right)
        if not merged:
            right = [0]
            merged = right

        assert find_median_sorted_arrays(left, right) == merge_median(left, right)
        assert median_by_partial_merge(left, right) == merge_median(left, right)
        for rank, expected in enumerate(merged, start=1):
            assert kth_smallest_two_sorted(left, right, rank) == expected
            assert kth_largest_two_sorted(left, right, len(merged) - rank + 1) == expected


def test_central_values_rank_counts_and_quantiles() -> None:
    assert central_values_two_sorted([1, 3], [2, 4]) == (2, 3)
    assert rank_bounds([1, 2, 2], [2, 4], 2) == (1, 4)
    assert quantile_linear([1, 3], [2, 4], 0.25) == 1.75
    with pytest.raises(ValueError):
        quantile_linear([], [], 0.5)


def test_many_sorted_inputs_and_forward_iterators() -> None:
    assert median_k_sorted_arrays([[1, 4, 7], [2, 5], [3, 6, 8]]) == 4.5
    assert median_from_sorted_iterables(iter([1, 3]), iter([2, 4]), 2, 2) == 2.5
    with pytest.raises(ValueError):
        median_from_sorted_iterables(iter([1]), iter([]), 2, 0)


def test_changed_order_and_data_quality_contracts() -> None:
    assert median_unsorted([5, 1], [4, 2, 3]) == 3.0
    assert median_k_displaced([2, 1, 3, 5, 4, 6], 1) == 3.5
    assert median_ignoring_missing([1, None, 5], [None, 3]) == 3.0
    assert median_from_frequencies({1: 2, 3: 1, 8: 1}) == 2.0


def test_record_selection_returns_records_not_an_average() -> None:
    left = [{"score": 1}, {"score": 3}]
    right = [{"score": 2}, {"score": 4}]

    def key(record: object) -> int:
        assert isinstance(record, dict)
        return record["score"]

    assert central_records_by_key(left, right, key) == (right[0], left[1])


def test_weighted_and_distributed_medians() -> None:
    assert weighted_median_two_sorted([(1, 1), (5, 3)], [(3, 2)]) == 3
    values = [1, 3, 3, 9]

    def count_at_most(pivot: int) -> int:
        return sum(value <= pivot for value in values)

    assert median_by_distributed_counts(count_at_most, 4, 1, 9) == 3.0


def test_dynamic_and_sliding_window_medians() -> None:
    collection = MedianCollection()
    collection.add(1)
    collection.add(5)
    collection.add(3)
    collection.add(3)
    assert collection.median() == 3.0
    collection.remove(3)
    assert collection.median() == 3.0
    assert sliding_window_medians([1, 3, -1, -3, 5, 3, 6, 7], 3) == [
        1.0,
        -1.0,
        -1.0,
        3.0,
        5.0,
        6.0,
    ]
