# Bug Museum

**Audience:** developers learning by finding the smallest counterexample.

**Prerequisites:** the partition invariant and one-based rank convention.

**Question:** Which boundary or parity defect explains a wrong result?

**Outcome:** learners should find a small failing input, name the broken
assumption, and repair the invariant.

## 1. Search the longer array

**Fault:** binary-search `nums1` when it is not guaranteed to be the shorter.

**Smallest counterexample:** a direct implementation that searches a cut range
of `[0, len(nums1)]` while returning median edges can read no valid
complementary cut if `nums1` is long enough that `j` becomes negative. For
`nums1 = [1, 2, 3, 4]`, `nums2 = [5]`, a cut near the right can require
`j < 0` unless the shorter array is selected first. Swapping first keeps
`j` inside `nums2`.

**Repair:** swap the inputs so the search domain has length
`min(m, n)`.

## 2. Lose one central rank

**Fault:** use `(m+n)//2` left elements for every combined length.

**Smallest counterexample:** `nums1 = [1, 3]`, `nums2 = [2]`.
The combined length is odd and needs one median value, not an even-length mean.

**Repair:** use `(m+n+1)//2` left elements and return `max(left1, left2)`
for odd length.

## 3. Average sentinel infinities

**Fault:** return or average a conceptual boundary value from an empty
partition.

**Smallest counterexample:** `[]`, `[8]`.

**Repair:** represent missing left/right values with negative/positive infinity
and use the valid boundary on the occupied side.

## 4. Confuse a too-far-left cut

**Fault:** move the cut left because `left2 > right1`, or right in the opposite
case.

**Smallest example:** `[1, 2, 3, 10]`, `[4, 5, 6, 7, 8]`, at `i = 2`.
Here `left2 = 6 > right1 = 3`, so too few values came from the first array.

**Repair:** move `i` right when `left2 > right1`; move left when
`left1 > right2`.

## 5. Compare only one cross-boundary

**Fault:** check `left1 <= right2` but not `left2 <= right1`.

**Example:** at cut `i = 0` for `[1, 100]` and `[2, 3]`, the left side of
the first array is empty and `j = 2`. Then `left1 = -inf <= right2 = 3`, but
`left2 = 3 <= right1 = 1` fails. A local first check hides an overlap in the
other direction.

**Repair:** require both inequalities.

## 6. Ignore duplicates

**Fault:** treat equal values as evidence that one value can be dropped.

**Smallest counterexample:** `[1, 1]`, `[1, 1]`.

**Repair:** keep duplicates as separate observations and search over cut
counts, not unique values.

## Verification mission

The merge implementation is the independent oracle. For a candidate set, merge
without deduplicating and select the required central rank. The smallest
failure may differ for a bug; test the class, not one memorized example.
