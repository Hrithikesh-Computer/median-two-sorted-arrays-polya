import random
from bisect import bisect_right
from dataclasses import is_dataclass
from itertools import combinations_with_replacement
from statistics import median

import pytest

from median_variants_polya import (
    MedianCollection,
    TwoHeapMedianCollection,
    central_records_by_key,
    central_values_two_sorted,
    extremes_two_sorted,
    find_median_sorted_arrays,
    kth_largest_k_sorted_arrays,
    kth_largest_two_sorted,
    kth_largest_two_sorted_by_elimination,
    kth_smallest_k_sorted_arrays,
    kth_smallest_two_sorted,
    kth_smallest_two_sorted_by_elimination,
    kth_smallest_two_sorted_by_key,
    lower_median_two_sorted,
    median_by_distributed_counts,
    median_by_full_merge,
    median_by_kth_elimination,
    median_by_partial_merge,
    median_from_frequencies,
    median_from_sorted_iterables,
    median_ignoring_missing,
    median_k_displaced,
    median_k_sorted_arrays,
    median_unsorted,
    median_with_mixed_directions,
    merge_sorted_arrays,
    quantile_linear,
    rank_bounds,
    sliding_window_medians,
    trace_median_sorted_arrays,
    upper_median_two_sorted,
    weighted_median_two_sorted,
)
from median_variants_polya import median_partition as median_partition_module
from median_variants_polya.merge_reference import find_median_sorted_arrays as merge_median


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


def test_median_of_input_medians_is_not_the_combined_median() -> None:
    two_arrays = [[1, 2, 3], [4, 5, 6, 7]]
    local_medians = [median(array) for array in two_arrays]
    assert median(local_medians) == 3.75
    assert merge_median(*two_arrays) == 4.0

    many_arrays = [[1, 2, 3], [100], [101]]
    local_medians = [median(array) for array in many_arrays]
    assert median(local_medians) == 100
    assert median_k_sorted_arrays(many_arrays) == 3.0


def test_unweighted_median_is_wrong_for_weighted_observations() -> None:
    left = [(1, 3)]
    right = [(5, 1), (7, 1)]
    shortcut = median([value for value, _ in left + right])

    assert shortcut == 5
    assert weighted_median_two_sorted(left, right) == 1


def test_count_pivot_reaching_rank_is_not_the_selected_value() -> None:
    values = [1, 4, 9]

    def count_at_most(pivot: int) -> int:
        return sum(value <= pivot for value in values)

    shortcut = 5 if count_at_most(5) >= 2 else None
    exact = median_by_distributed_counts(count_at_most, 3, 1, 9)

    assert count_at_most(5) == 2
    assert (shortcut, exact) == (5, 4.0)


def test_small_partition_matrix_exhaustive_against_merge() -> None:
    pool = (-1, 0, 1)

    def sorted_inputs(length: int) -> list[list[int]]:
        return [list(values) for values in combinations_with_replacement(pool, length)]

    for left_length in range(5):
        for right_length in range(5):
            for left in sorted_inputs(left_length):
                for right in sorted_inputs(right_length):
                    if not left and not right:
                        continue
                    merged = sorted(left + right)
                    middle = len(merged) // 2
                    expected = float(merged[middle]) if len(merged) % 2 else (merged[middle - 1] + merged[middle]) / 2.0
                    assert find_median_sorted_arrays(left, right) == expected
                    assert median_by_full_merge(left, right) == expected


def test_deterministic_random_partition_differential_against_full_merge() -> None:
    rng = random.Random(20261217)

    for case_index in range(2_000):
        left_length = rng.randint(0, 30)
        right_length = rng.randint(0, 30)
        left = sorted(rng.randint(-10**6, 10**6) for _ in range(left_length))
        right = sorted(rng.randint(-10**6, 10**6) for _ in range(right_length))

        if not left and not right:
            right = [0]

        expected = median_by_full_merge(left, right)
        actual = find_median_sorted_arrays(left, right)

        assert actual == expected, (
            f"random case {case_index}: "
            f"left={left!r}, right={right!r}, expected={expected!r}, actual={actual!r}"
        )


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        ([], [8], 8.0),
        ([8], [], 8.0),
        ([], [5, 7], 6.0),
        ([5, 7], [], 6.0),
        ([1, 2, 3, 10], [4, 5, 6, 7, 8], 5.0),
        ([1, 2], [3, 4], 2.5),
        ([-100, -1, 0, 7], [-50, 2, 2, 2, 100], 2.0),
        ([1, 1, 1, 1, 1], [1, 1, 1], 1.0),
        ([-10, -10, -10], [-9, -9, -9, -9], -9.0),
    ],
)
def test_partition_edge_cases_against_full_merge(
    left: list[int],
    right: list[int],
    expected: float,
) -> None:
    assert find_median_sorted_arrays(left, right) == expected
    assert median_by_full_merge(left, right) == expected


def test_partition_boundary_partitions_move_left_and_right() -> None:
    too_far_right = trace_median_sorted_arrays([1, 2, 3, 10], [4, 5, 6, 7, 8])
    assert too_far_right[0].direction == "right"
    assert too_far_right[0].i == 2
    assert too_far_right[0].j == 3
    assert (too_far_right[0].left2, too_far_right[0].right1) == (6, 3)
    assert too_far_right[-1].valid is True

    too_far_left = trace_median_sorted_arrays([10, 11, 12], [1, 2, 3])
    assert too_far_left[0].direction == "left"
    assert (too_far_left[0].left1, too_far_left[0].right2) == (10, 3)
    assert too_far_left[-1].valid is True
    assert find_median_sorted_arrays([10, 11, 12], [1, 2, 3]) == 6.5

    empty_side = trace_median_sorted_arrays([], [8])
    assert len(empty_side) == 1
    assert empty_side[0].i == 0
    assert empty_side[0].j == 1
    assert empty_side[0].left1 == float("-inf")
    assert empty_side[0].right2 == float("inf")
    assert empty_side[0].valid is True


def test_partition_handles_very_large_integer_boundaries() -> None:
    large = 10**308

    assert find_median_sorted_arrays([large], [large]) == 1e308
    assert median_by_full_merge([large], [large]) == 1e308
    assert find_median_sorted_arrays([-large, large], []) == 0.0
    assert median_by_full_merge([-large, large], []) == 0.0
    assert find_median_sorted_arrays([large - 1, large], [large]) == float(large)
    assert median_by_full_merge([large - 1, large], [large]) == float(large)


def test_partition_trace_teaches_search_direction_and_boundaries() -> None:
    trace = trace_median_sorted_arrays([1, 2, 3, 10], [4, 5, 6, 7, 8])

    assert is_dataclass(trace[0])
    assert len(trace) == 2
    assert trace[0].i == 2
    assert trace[0].j == 3
    assert trace[0].left1 == 2
    assert trace[0].right1 == 3
    assert trace[0].left2 == 6
    assert trace[0].right2 == 7
    assert trace[0].valid is False
    assert trace[0].direction == "right"
    assert trace[0].candidate_count == 5

    assert trace[1].i == 3
    assert trace[1].j == 2
    assert trace[1].valid is True
    assert trace[1].direction == "stop"

    empty_trace = trace_median_sorted_arrays([], [8])
    assert len(empty_trace) == 1
    assert empty_trace[0].i == 0
    assert empty_trace[0].j == 1
    assert empty_trace[0].valid is True


def test_partition_search_skips_sortedness_validation_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail_validation(values: list[int], name: str = "array") -> None:
        raise AssertionError(f"sortedness validation called for {name}: {values!r}")

    monkeypatch.setattr(median_partition_module, "_require_sorted", fail_validation)
    assert find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert trace_median_sorted_arrays([1, 3], [2])[-1].valid is True


def test_empty_inputs_raise_consistently() -> None:
    with pytest.raises(ValueError, match="empty arrays"):
        find_median_sorted_arrays([], [])
    with pytest.raises(ValueError, match="empty arrays"):
        merge_median([], [])
    with pytest.raises(ValueError):
        median_by_partial_merge([], [])
    with pytest.raises(ValueError):
        lower_median_two_sorted([], [])
    with pytest.raises(ValueError):
        upper_median_two_sorted([], [])
    with pytest.raises(ValueError):
        extremes_two_sorted([], [])


def test_sorted_public_contract_rejects_unsorted_inputs() -> None:
    with pytest.raises(ValueError, match="sorted"):
        find_median_sorted_arrays([2, 1], [3], validate=True)
    with pytest.raises(ValueError, match="sorted"):
        trace_median_sorted_arrays([2, 1], [3], validate=True)
    with pytest.raises(ValueError, match="sorted"):
        find_median_sorted_arrays([1], [3, 2], validate=True)
    with pytest.raises(ValueError, match="sorted"):
        trace_median_sorted_arrays([1], [3, 2], validate=True)
    with pytest.raises(ValueError, match="sorted"):
        median_by_partial_merge([2, 1], [3])
    with pytest.raises(ValueError, match="sorted"):
        kth_smallest_two_sorted([2, 1], [3], 2)
    with pytest.raises(ValueError, match="sorted"):
        kth_smallest_two_sorted_by_elimination([2, 1], [3], 2)
    with pytest.raises(ValueError, match="sorted"):
        rank_bounds([2, 1], [3], 2)
    with pytest.raises(ValueError, match="sorted"):
        kth_smallest_k_sorted_arrays([[2, 1]], 1)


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
        assert median_by_full_merge(left, right) == merge_median(left, right)
        assert median_by_partial_merge(left, right) == merge_median(left, right)
        assert median_by_kth_elimination(left, right) == merge_median(left, right)
        for rank, expected in enumerate(merged, start=1):
            assert kth_smallest_two_sorted(left, right, rank) == expected
            assert kth_smallest_two_sorted_by_elimination(left, right, rank) == expected
            assert kth_largest_two_sorted(left, right, len(merged) - rank + 1) == expected
            assert kth_largest_two_sorted_by_elimination(left, right, len(merged) - rank + 1) == expected


def test_central_values_rank_counts_and_quantiles() -> None:
    assert central_values_two_sorted([1, 3], [2, 4]) == (2, 3)
    assert lower_median_two_sorted([1, 3], [2, 4]) == 2
    assert upper_median_two_sorted([1, 3], [2, 4]) == 3
    assert lower_median_two_sorted([1, 3], [2]) == 2
    assert upper_median_two_sorted([1, 3], [2]) == 2
    assert rank_bounds([1, 2, 2], [2, 4], 2) == (1, 4)
    assert rank_bounds([1, 2, 3], [2, 4], 2.5) == (3, 3)
    assert quantile_linear([1, 3], [2, 4], 0.25) == 1.75
    assert quantile_linear([1, 3], [2, 4], 0) == 1.0
    assert quantile_linear([1, 3], [2, 4], 1) == 4.0
    with pytest.raises(ValueError):
        quantile_linear([], [], 0.5)
    with pytest.raises(ValueError):
        quantile_linear([1], [], 1.1)
    with pytest.raises(ValueError):
        quantile_linear([1], [], float("nan"))
    with pytest.raises(ValueError):
        kth_smallest_two_sorted([1], [], 2)
    assert extremes_two_sorted([2, 4], [1, 5]) == (1, 5)


def test_rank_queries_and_record_keys_reject_nan() -> None:
    with pytest.raises(ValueError, match="NaN"):
        rank_bounds([1, 2], [3, 4], float("nan"))
    assert rank_bounds([1, 2], [3, 4], float("-inf")) == (0, 0)
    assert rank_bounds([1, 2], [3, 4], float("inf")) == (4, 4)

    def score(record: object) -> int | float:
        assert isinstance(record, dict)
        return record["score"]

    with pytest.raises(ValueError, match="NaN"):
        kth_smallest_two_sorted_by_key([{"score": float("nan")}], [{"score": 1}], 1, score)
    with pytest.raises(ValueError, match="NaN"):
        kth_smallest_two_sorted_by_key([{"score": 1}], [{"score": float("nan")}], 2, score)


def test_kth_selection_across_many_sorted_arrays() -> None:
    rng = random.Random(42006)
    for _ in range(100):
        arrays = [sorted(rng.randint(-30, 30) for _ in range(rng.randint(0, 12))) for _ in range(rng.randint(1, 5))]
        merged = sorted(value for array in arrays for value in array)
        if not merged:
            arrays[0] = [0]
            merged = [0]

        for rank, expected in enumerate(merged, start=1):
            assert kth_smallest_k_sorted_arrays(arrays, rank) == expected
            assert kth_largest_k_sorted_arrays(arrays, len(merged) - rank + 1) == expected

    arrays = [[], [1, 3], [], [2]]
    with pytest.raises(ValueError):
        kth_smallest_k_sorted_arrays(arrays, 0)
    with pytest.raises(ValueError):
        kth_largest_k_sorted_arrays(arrays, 4)


def test_many_sorted_inputs_and_forward_iterators() -> None:
    assert median_k_sorted_arrays([[1, 4, 7], [2, 5], [3, 6, 8]]) == 4.5
    assert median_k_sorted_arrays([[], [5], []]) == 5.0
    with pytest.raises(ValueError, match="empty arrays"):
        median_k_sorted_arrays([[], []])
    assert median_from_sorted_iterables(iter([1, 3]), iter([2, 4]), 2, 2) == 2.5
    with pytest.raises(ValueError):
        median_from_sorted_iterables(iter([1]), iter([]), 2, 0)
    with pytest.raises(ValueError, match="declared length"):
        median_from_sorted_iterables(iter([1, 2]), iter([]), 1, 0)
    with pytest.raises(ValueError, match="sorted"):
        median_from_sorted_iterables(iter([2, 1]), iter([]), 2, 0)


def test_full_merge_baseline_is_inspectable() -> None:
    assert merge_sorted_arrays([1, 3], [2, 4]) == [1, 2, 3, 4]
    assert merge_sorted_arrays([], []) == []
    assert median_by_full_merge([1, 2], [3, 4]) == 2.5


def test_large_finite_midpoints_do_not_overflow() -> None:
    large = 10**308
    expected = 1e308

    assert find_median_sorted_arrays([large], [large]) == expected
    assert merge_median([large], [large]) == expected
    assert median_by_partial_merge([large], [large]) == expected
    assert median_by_kth_elimination([large], [large]) == expected
    assert median_by_full_merge([large], [large]) == expected
    assert median_k_sorted_arrays([[large], [large]]) == expected
    assert median_from_sorted_iterables(iter([large]), iter([large]), 1, 1) == expected
    assert median_unsorted([large], [large]) == expected
    assert median_k_displaced([large, large], 0) == expected
    assert median_ignoring_missing([large], [large]) == expected
    assert median_from_frequencies({large: 2}) == expected
    assert median_by_distributed_counts(lambda pivot: 2 if pivot >= large else 0, 2, large, large) == expected
    assert quantile_linear([-large], [large], 0.5) == 0.0
    with pytest.raises(ValueError):
        kth_smallest_two_sorted_by_elimination([1], [], 2)

    sorted_collection = MedianCollection()
    two_heap_collection = TwoHeapMedianCollection()
    for _ in range(2):
        sorted_collection.add(large)
        two_heap_collection.add(large)
    assert sorted_collection.median() == expected
    assert two_heap_collection.median() == expected
    assert sliding_window_medians([large, large], 2) == [expected]


def test_changed_order_and_data_quality_contracts() -> None:
    assert median_unsorted([5, 1], [4, 2, 3]) == 3.0
    assert median_k_displaced([2, 1, 3, 5, 4, 6], 0) == 4.0
    assert median_k_displaced([2, 1, 3, 5, 4, 6], 1) == 3.5
    assert median_with_mixed_directions([1, 3, 5], [8, 6, 4], descending2=True) == 4.5
    assert median_ignoring_missing([1, None, 5], [None, 3]) == 3.0
    assert median_from_frequencies({1: 2, 3: 1, 8: 1}) == 2.0
    with pytest.raises(ValueError):
        median_k_displaced([1, 2], -1)
    with pytest.raises(ValueError):
        median_from_frequencies({1: 2, 2: -1})
    with pytest.raises(ValueError):
        median_from_frequencies({1: 1.5})
    with pytest.raises(ValueError, match="no non-missing values"):
        median_ignoring_missing([None], [])
    with pytest.raises(ValueError, match="positive total"):
        median_from_frequencies({})
    with pytest.raises(ValueError, match="positive total"):
        median_from_frequencies({1: 0})


def test_record_selection_returns_records_not_an_average() -> None:
    left = [{"score": 1}, {"score": 3}]
    right = [{"score": 2}, {"score": 4}]

    def key(record: object) -> int:
        assert isinstance(record, dict)
        return record["score"]

    assert central_records_by_key(left, right, key) == (right[0], left[1])


def test_weighted_and_distributed_medians() -> None:
    assert weighted_median_two_sorted([(1, 1), (5, 3)], [(3, 2)]) == 3
    with pytest.raises(ValueError, match="at least one weighted value"):
        weighted_median_two_sorted([], [])
    with pytest.raises(ValueError):
        weighted_median_two_sorted([(2, 1), (1, 1)], [])
    with pytest.raises(ValueError):
        weighted_median_two_sorted([(1, 0)], [])
    with pytest.raises(ValueError):
        weighted_median_two_sorted([(1, 1.5)], [])
    values = [1, 3, 3, 9]

    def count_at_most(pivot: int) -> int:
        return sum(value <= pivot for value in values)

    assert count_at_most(2) == 1
    assert count_at_most(3) == 3
    assert median_by_distributed_counts(count_at_most, 4, 1, 9) == 3.0
    with pytest.raises(ValueError):
        median_by_distributed_counts(count_at_most, 5, 1, 9)
    with pytest.raises(ValueError, match="total must be positive"):
        median_by_distributed_counts(lambda pivot: 0, 0, 1, 9)

    arrays = [[1, 3], [3, 9]]

    def count_from_arrays(pivot: int) -> int:
        return sum(bisect_right(array, pivot) for array in arrays)

    assert median_by_distributed_counts(count_from_arrays, 4, 1, 9) == 3.0


def test_two_heap_collection_matches_sorted_reference_under_updates() -> None:
    rng = random.Random(42004)
    collection = TwoHeapMedianCollection()
    expected: list[int] = []
    for _ in range(800):
        if not expected or rng.random() < 0.58:
            value = rng.randint(-12, 12)
            collection.add(value)
            expected.append(value)
            expected.sort()
        else:
            index = rng.randrange(len(expected))
            value = expected.pop(index)
            collection.remove(value)

        assert len(collection) == len(expected)
        if expected:
            middle = len(expected) // 2
            reference = (
                float(expected[middle]) if len(expected) % 2 else (expected[middle - 1] + expected[middle]) / 2.0
            )
            assert collection.median() == reference

    with pytest.raises(KeyError):
        collection.remove(999)


def test_two_heap_median_and_sliding_windows_match_sorted_oracles() -> None:
    empty_collection = TwoHeapMedianCollection()
    with pytest.raises(ValueError):
        empty_collection.median()

    article_example = TwoHeapMedianCollection()
    for value in [2, 9, 4, 7]:
        article_example.add(value)
    assert article_example.median() == 5.5

    rebuilding_collection = TwoHeapMedianCollection()
    for value in range(1000):
        rebuilding_collection.add(value)
    for value in range(700):
        rebuilding_collection.remove(value)
    assert rebuilding_collection.median() == 849.5

    rng = random.Random(42005)
    for length in range(1, 25):
        values = [rng.randint(-20, 20) for _ in range(length)]
        for window_size in range(1, length + 1):
            expected = []
            for start in range(length - window_size + 1):
                window = sorted(values[start : start + window_size])
                middle = window_size // 2
                expected.append(
                    float(window[middle]) if window_size % 2 else (window[middle - 1] + window[middle]) / 2.0
                )
            assert sliding_window_medians(values, window_size) == expected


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
    with pytest.raises(ValueError):
        sliding_window_medians([], 1)
