# Partition Laboratory

**Audience:** learners predicting partition movement rather than memorizing code.

**Prerequisites:** complementary cuts, one-based ranks, and the median convention.

**Question:** Given a cut, is it valid, and which boundary violation determines
the next move?

**Outcome:** choose `i` and `j`, calculate the four boundaries, and explain the
search direction.

## Textual frame format

```text
A: [1, 2 | 3, 10]       i = 2
B: [4, 5, 6 | 7, 8]     j = 3

left1=2  right1=3
left2=6  right2=7

left1 <= right2:  true
left2 <= right1:  false
direction: move i right
```

The cut uses `j = (m+n+1)//2-i`. The left partition has exactly
`(m+n+1)//2` values.

## Frame 1: the initial failure

Try `i = 2` for `A = [1, 2, 3, 10]` and `B = [4, 5, 6, 7, 8]`.

- Left boundaries: `left1=2`, `left2=6`
- Right boundaries: `right1=3`, `right2=7`
- Failure: `left2 > right1`
- Prediction: move `i` right

**Why:** too few values from `A` are on the left. Increasing `i` raises
`left1` and, through the forced complementary cut, lowers `right2`.

**Hint 1:** calculate `j` before reading the boundary values.

**Hint 2:** if `left1 > right2`, move left; in this frame, `left2 > right1`
instead, so move right.

## Frame 2: the valid partition

Try `i = 3`:

```text
A: [1, 2, 3 | 10]       i = 3
B: [4, 5 | 6, 7, 8]     j = 2

left1=3  right1=10
left2=5  right2=6
```

Both cross-boundary checks hold. The combined length is odd, so the median
is `max(left1, left2)=5`.

## Duplicate case

For `A=[1,1]` and `B=[1,1]`, duplicate values are observations, not duplicates
to be removed. Try an exhaustive combination of cut counts or run:

```python
from median_variants_polya import find_median_sorted_arrays

assert find_median_sorted_arrays([1, 1], [1, 1]) == 1.0
```

The median stays `1.0` in both odd and even rank calculations.

## Boundary-sentinel case

For `A=[]` and `B=[8]`, conceptual sentinels are:

```text
left1=-inf  right1=inf
left2=8     right2=inf
```

The missing boundaries belong to the empty first array. The sole value is on
the left side, so the valid odd-length median is `max(left1, left2)=8`.

Repository users can retrieve the actual boundary trace, including
Python infinities, through:

```python
from median_variants_polya import trace_median_sorted_arrays

for step in trace_median_sorted_arrays([1, 2, 3, 10], [4, 5, 6, 7, 8]):
    print(step.i, step.j, step.valid, step.direction)
```

`find_median_sorted_arrays` assumes ascending integer inputs and runs in
`O(log(min(m,n)))` time. Pass `validate=True` when callers need an explicit
sortedness scan; validation adds `O(m+n)` time.

## Change Scroll

Change exactly one condition before solving again:

1. Make one array empty.
2. Make both arrays equal-length with all values duplicated.
3. Reverse the required output from median to lower median.
4. Remove random access and replace it with forward iterators.

For each change, state what stays unchanged, what no longer applies, and
which implementation from [the variants](transfer-map.md) may fit.

This is a modern learning analogy. It is not a claim that I Ching traditions
derived or contain the binary-partition algorithm.
