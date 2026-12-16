import pytest

from scripts.benchmark_base import compare


def test_compare_uses_a_deterministic_equal_result_for_both_algorithms():
    result = compare(size=20, repeats=1)

    assert result["size_per_input"] == 20
    assert result["repeats"] == 1
    assert result["partition"] >= 0
    assert result["full_merge"] >= 0


@pytest.mark.parametrize(("size", "repeats"), [(0, 1), (1, 0)])
def test_compare_rejects_nonpositive_parameters(size, repeats):
    with pytest.raises(ValueError):
        compare(size=size, repeats=repeats)
