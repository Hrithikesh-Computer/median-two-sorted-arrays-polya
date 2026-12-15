# Median of Two Sorted Arrays

- Platform / link: LeetCode / [https://leetcode.com/problems/median-of-two-sorted-arrays/](https://leetcode.com/problems/median-of-two-sorted-arrays/)
- Difficulty (site rating): Hard
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

### Core idea

Find the median of two sorted arrays **without constructing and merging the full arrays**.

### Key concepts

- Treat both arrays as already ordered sequences.
- Find the boundary that divides the combined values into left and right halves.
- Use the neighboring values around the boundary to calculate the median.
- Aim for logarithmic search time while keeping extra space constant.

### Why this matters

A complete merge would require work proportional to the total number of elements. A partition-based approach instead uses the sorted structure of both arrays to eliminate half of the search range at each step.

## Use-Case Story
An analytics service receives two already-sorted batches of measurements and needs their combined median for a report. It can use the order in each batch to find the middle measurement without storing a third, merged copy of all values.

## Problem Statement

- **Inputs / data:** Two sorted arrays `nums1` and `nums2`; at least one is non-empty.
- **Required result / objective:** Return the median of all values in both arrays.
- **Constraints / evaluation criteria:** The target time is `O(log(m + n))`; either input may be empty.

## Visualized
For `nums1 = [1, 3]` and `nums2 = [2]`, the merged order would be `[1, 2, 3]`, whose middle value is `2`. A binary-partition solution can put `1` on the left from the first array and `2` on the left from the second; the largest left value is `2` and the smallest right value is `3`. Since the combined length is odd, the median is the largest left value, `2`.

## 1. Understand

### What do we know?

- The unknown is the median of the combined sorted values.
- The inputs are `nums1` and `nums2`, both sorted.
- The target time is `O(log(m + n))`.
- Either input may be empty; duplicates and large differences are also possible.
In plain language: **Find the middle position(s) of the merged order without actually merging the arrays.**

### Exploration 1: one sorted array + one number
Fix `A = [1, 3, 5, 7, 9]`. Each row inserts one number `x` into the merged order.

|  `x` | Merged result            | Median |
|-----:|:-------------------------|-------:|
|    0 | `[0, 1, 3, 5, 7, 9]`    |    4.0 |
|    1 | `[1, 1, 3, 5, 7, 9]`    |    4.0 |
|    2 | `[1, 2, 3, 5, 7, 9]`    |    4.0 |
|    3 | `[1, 3, 3, 5, 7, 9]`    |    4.0 |
|    4 | `[1, 3, 4, 5, 7, 9]`    |    4.5 |
|    5 | `[1, 3, 5, 5, 7, 9]`    |    5.0 |
|    6 | `[1, 3, 5, 6, 7, 9]`    |    5.5 |
|    7 | `[1, 3, 5, 7, 7, 9]`    |    6.0 |
|    8 | `[1, 3, 5, 7, 8, 9]`    |    6.0 |
|    9 | `[1, 3, 5, 7, 9, 9]`    |    8.0 |
|   10 | `[1, 3, 5, 7, 9, 10]`   |    8.0 |

**Observed pattern**

- The median comes from the middle pair for a combined size of `6`.
- For `x = 0` through `3`, the middle pair is `3` and `5`, so the median is `4`. For `x = 9` or `10`, the middle pair is `7` and `9`, so it is `8`.
- For `x = 7` or `8`, the middle pair is `5` and `7`, so the median is `6`.
- The median stays constant across ranges of `x`; it jumps only when `x` changes which of the middle positions it occupies.

### Exploration 2: one sorted array + a second array of size 2, 3, 4, ...
Keep `A = [1, 3, 5, 7, 9]` fixed and grow the second sorted array.

| Second array | Combined result | Combined size | Median |
|:-------------|:----------------|--------------:|-------:|
| `[2, 8]` | `[1, 2, 3, 5, 7, 8, 9]` | 7 | 5 |
| `[2, 6, 8]` | `[1, 2, 3, 5, 6, 7, 8, 9]` | 8 | 5.5 |
| `[0, 2, 6, 10]` | `[0, 1, 2, 3, 5, 6, 7, 9, 10]` | 9 | 5 |
| `[0, 2, 4, 6, 8]` | `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]` | 10 | 4.5 |

**What changes as the arrays grow?**

| Combined size | How to calculate the median |
|:--------------|:-----------------------------|
| Odd           | Take the single value in the exact middle |
| Even          | Average the two values in the middle |

**How the individual array sizes affect the total**

The parity of each input length combines to determine the parity of the total. It is the **combined** length—not either array's length by itself—that decides whether the median is one value or the average of two.

| `len(nums1)` | `len(nums2)` | Example arrays | Combined size | Median |
|:-------------|:-------------|:---------------|:--------------|-------:|
| Odd (3) | Odd (3) | `[1, 5, 9]`, `[2, 6, 10]` | Even (6) | 5.5 |
| Odd (3) | Even (2) | `[1, 5, 9]`, `[2, 6]` | Odd (5) | 5 |
| Even (2) | Odd (3) | `[1, 5]`, `[2, 6, 9]` | Odd (5) | 5 |
| Even (2) | Even (2) | `[1, 5]`, `[2, 6]` | Even (4) | 3.5 |

So two arrays with the same parity of length produce an even total; different parities produce an odd total. The cut formula handles all four cases without special-casing the individual array lengths.

### 3. From merging to binary search
Swap the inputs if needed so `nums1` is shorter, then let `m = len(nums1)` and `n = len(nums2)` (`m <= n`).

**Start simple:** merge the arrays and take the middle value(s), which costs `O(m + n)`. To do better, notice that we do not need the whole merged order. We only need a cut that puts the correct number of values on the left.

The left side needs `L` values. Choose `i` from `nums1`; then `j` is forced:

```
L = (m + n + 1) // 2
j = L - i
```
The search variable is the **count `i`**, not the median value. Fixing `L` forces `j`, turning two cut positions into one search.

Because both inputs are sorted, only the four values beside the cuts matter. The cut boundaries look like this:

```
nums1: [... left1 | right1 ...]
nums2: [... left2 | right2 ...]
```
The split is valid when both cross-boundary checks hold:

```
left1 <= right2
left2 <= right1
```
These local checks certify the whole split; ordering within each array already holds. Once the cut is valid, the median comes from its edges:

| Combined size | Left partition size | Median |
| --- | --- | --- |
| `2k + 1` | `k + 1` | `max(left1, left2)` |
| `2k` | `k` | `(max(left1, left2) + min(right1, right2)) / 2` |

#### Core idea: binary-search the cut, not the median

##### Why binary search fits
Binary search needs more than a yes/no check: a failed check must tell us which direction can still contain a valid answer. Here, sortedness gives that direction:

| Cut position | What fails | Meaning | Move |
| --- | --- | --- | --- |
| Too far left | `left2 > right1` | Too few values from `nums1` are on the left | Move `i` right |
| Valid | `left1 <= right2` and `left2 <= right1` | Both sides are correctly ordered | Stop |
| Too far right | `left1 > right2` | Too many values from `nums1` are on the left | Move `i` left |

As `i` increases, `left1` rises and `right2` falls. Once a cut is too far right, every larger cut is too far right too. Likewise, once a cut is too far left, every smaller cut is too far left. So the cuts are ordered: **too far left → valid (possibly a range) → too far right**. That is the monotonic pattern that lets us test the midpoint and discard half the options.

The partition search over `i` takes `O(log(min(m, n)))` time. Keeping `nums1` shorter ensures `j` stays within `nums2`. At an array edge, use `-inf` or `+inf` for the missing boundary value; the same checks still work. The implementation trusts sorted input by default; `validate=True` opts into an additional `O(m+n)` sortedness check.

### 4. Small cases as a checklist

| Case | Shorter array | Longer array | Combined size | Valid cut | Median |
| --- | --- | --- | ---: | --- | ---: |
| One number | `[]` | `[8]` | 1 | `i = 0, j = 1` | 8 |
| Two length-1 arrays | `[1]` | `[1]` | 2 | `i = 0 or 1` | 1 |
| One size-2 array | `[2]` | `[1, 3]` | 3 | `i = 1, j = 1` | 2 |
| Two size-2 arrays | `[1, 2]` | `[3, 4]` | 4 | `i = 1, j = 1` | 2.5 |
| Sizes 2 and 5 | `[2, 8]` | `[1, 3, 5, 7, 9]` | 7 | `i = 1, j = 3` | 5 |

### 5. Binary search, frame by frame
Find the median of:

```
nums1 = [1, 2, 3, 10]
nums2 = [4, 5, 6, 7, 8]
```
There are `9` values, so the left partition must contain `5`. Search the shorter array, `nums1`. Each `|` marks a cut; `i` and `j` count how many values are to the left of the cuts.

**Frame 1 — try the middle cut**

```
nums1: [1, 2 | 3, 10]       i = 2
nums2: [4, 5, 6 | 7, 8]     j = 3
```
`j = 5 - i = 3`. The boundary values are:

```
left1 = 2    right1 = 3
left2 = 6    right2 = 7
```
`left2 <= right1` fails (`6 > 3`): too few values came from `nums1`. Move the cut in `nums1` right: `low = i + 1 = 3`.

```
Frame 1  -- move i right -->  Frame 2
```
**Frame 2 — try the new cut**

```
nums1: [1, 2, 3 | 10]       i = 3
nums2: [4, 5 | 6, 7, 8]     j = 2
```
`left1 = 3`, `right1 = 10`, `left2 = 5`, and `right2 = 6`. Both checks hold:

```
left1 <= right2    3 <= 6
left2 <= right1    5 <= 10
```
The cut is correctly ordered. The greatest value on the left is `5`, so the median is `5`. No full merge is needed.

### 6. Boundary cases

| `nums1`      | `nums2`         | Why it matters                         |
| :----------- | :-------------- | :------------------------------------- |
| `[]`         | `[-10, 0, 10]`  | One array is empty                     |
| `[1, 2]`     | `[3, 4]`        | Entire shorter array is left           |
| `[3, 4]`     | `[1, 2]`        | Entire shorter array is right          |
| `[1, 1]`     | `[1, 1]`        | Duplicate values                       |
| `[10**35]`   | `[-10**35]`     | Very large opposite values             |
| `[10**300]`  | `[10**300]`     | Very large equal values                |

## 2. Plan

- **Seen this or part of it before?** The median of a merged sequence is just the element(s) at the middle index.
- **Related problem I already solved:** Merge two sorted arrays; linear merge then choose the middle.
- **Simpler version I can solve first:** Merge the arrays in linear time and find the middle.
- **Brute force + complexity:** Merge both arrays, then select the middle: `O(m+n)` time and `O(m+n)` extra space.
- **A tempting shortcut that fails:** Find each array's median and average them. For `[1, 2, 3]` and `[4, 5, 6, 7]`, that gives `(2 + 5.5) / 2 = 3.75`, while the merged order is `[1, 2, 3, 4, 5, 6, 7]` and its median is `4`. Separate medians do not tell us how many values from each array precede the combined middle rank.
- **Ideas tried that FAILED (and why):** Comparing only array beginnings cannot determine the central rank. The useful quantity is how many values each array contributes to the left side, because that count can enforce the exact combined rank.
- **Key insight:** Do not search for the median value directly. Search for the cut that leaves exactly the left half of the combined length on one side of the cut.

## 3. Carry Out

- **Algorithm steps:**
1. Swap the inputs if needed so `nums1` is the shorter array.
2. Binary-search a cut `i` from `0` to `len(nums1)`; calculate `j = (m + n + 1) // 2 - i`.
3. Read the values next to each cut. Use negative/positive infinity when a cut is at an array boundary.
4. If `left1 <= right2` and `left2 <= right1`, return the middle value for odd length or the average of the two middle values for even length.
5. If `left1 > right2`, move the cut in `nums1` left. Otherwise, move it right.
- **Why it is correct (invariant / proof sketch):** The complementary cuts always leave exactly half (rounded up) of the combined values on the left. Since both arrays are sorted, the partition is correctly ordered exactly when `left1 <= right2` and `left2 <= right1`. If `left1 > right2`, the cut in `nums1` is too far right; otherwise a failed partition means the cut is too far left. Binary search therefore finds a valid cut. The greatest value on the left is the median for odd length; for even length, average it with the least value on the right.
- **Code:** [full-merge baseline](../src/median_variants_polya/merge_reference.py), [partial merge and prefix-elimination selectors](../src/median_variants_polya/selection_variants.py), and the [binary-partition implementation](../src/median_variants_polya/median_partition.py).

The full merge is easiest to inspect and uses `O(m+n)` time and space. Partial
merge reads only through the middle but remains linear. Prefix elimination
selects a requested rank in `O(log k)` time with recursive stack space. The
partition-search phase takes `O(log(min(m,n)))` time and `O(1)` auxiliary
space. The public function trusts sorted input by default, so its end-to-end
runtime is `O(log(min(m,n)))`. Passing `validate=True` adds an `O(m+n)`
sortedness scan.

## 4. Look Back

- **Stress test passed?** The companion test suite includes 250 seeded differential cases against the linear merge reference, plus empty-side and duplicate cases.
- **Time / space complexity:** By default, the public function trusts sorted input and runs in `O(log(min(m,n)))` time with `O(1)` auxiliary space. Pass `validate=True` for an `O(m+n)` sortedness check before the search.
- **Boundary sentinels:** Use infinities for missing partition values rather than fixed-magnitude integers, so valid inputs are not mistaken for sentinels.
- **Why it is correct:** A valid partition puts the left half of the combined sorted order on the left of both cut points. Binary search moves the cut in the shorter array until the two cross-boundary inequalities hold; the median is the greatest left value, or the average of that and the least right value.
- **Alternative solutions:**
- **Key insight in ONE sentence:** Binary-search the partition index in the shorter array: sortedness tells us which way a bad cut must move, and the median comes from the values at the cut edges.
- **What blocked me:**
- **Where else can this idea be used?** Partition-based selection, such as finding the `k`th value across two sorted arrays; more broadly, binary search over a parameter with a monotonic feasibility check, such as capacity or threshold problems.
- **Re-solve dates:** +1 week / +1 month / +3 months

## Learning navigation

- For an alternate route and completion checklist, use the
  [learning path](../docs/learning-path.md).
- For a cut-by-cut exercise, use the
  [partition laboratory](../docs/partition-lab.md).
- For smallest-counterexample practice, use the
  [bug museum](../docs/bug-museum.md).
- For changed assumptions, use the
  [transfer map](../docs/transfer-map.md).

## Related Problems

- [LeetCode 88: Merge Sorted Array](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/0088-merge-sorted-array/notes.md) — a linear-time merge provides the direct baseline before avoiding the full merge.
- [LeetCode 215: Kth Largest Element in an Array](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/0215-kth-largest-element-in-an-array/notes.md) — general order-statistic selection; the median is a special rank.
- [LeetCode 295: Find Median from Data Stream](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/0295-find-median-from-data-stream/notes.md) — maintains the middle order statistic as values arrive.
- [LeetCode 480: Sliding Window Median](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/0480-sliding-window-median/notes.md) — maintains medians while values enter and leave a window.
- [LeetCode 2488: Count Subarrays With Median K](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/2488-count-subarrays-with-median-k/notes.md) — counts subarrays satisfying a median condition.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/0462-minimum-moves-to-equal-array-elements-ii/notes.md) — a median minimizes total absolute distance in 1D.
- [LeetCode 296: Best Meeting Point](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/0296-best-meeting-point/notes.md) — extends the 1D median idea to 2D Manhattan distance.
- [LeetCode 1478: Allocate Mailboxes](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/1478-allocate-mailboxes/notes.md) — uses median-based costs for multiple 1D service centres.
- [LeetCode 1515: Best Position for a Service Centre](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/leetcode/1515-best-position-for-a-service-centre/notes.md) — contrasts the ordinary median with the 2D Euclidean geometric median.

## Question Variants, Rewordings, and Problem-Recognition Catalogue
This section is a broad wording bank for recognizing the same underlying problem when an interviewer, platform, textbook, or real-world scenario describes it differently. It is deliberately organized by **semantic equivalence**, **mathematical formulation**, **algorithmic emphasis**, and **actual changes to the task**.

### How to classify a new wording
Before coding, decide which category the prompt belongs to:

1. **Equivalent wording:** It asks for the median of the same two sorted arrays. The optimal partition solution is unchanged.
2. **Equivalent formulation:** It describes the same median indirectly, such as the middle rank, the central value(s), or a balanced partition.
3. **Algorithm-constrained version:** It adds a requirement such as logarithmic time, constant auxiliary space, or no merge.
4. **Related selection problem:** It asks for a different rank or statistic, such as the kth smallest element. The original partition idea may adapt, but the target changes.
5. **Changed input model or dynamic problem:** It changes the number of arrays, sortedness, access costs, or whether values change over time. Re-check the assumptions; the original solution may not apply unchanged.
Unless a prompt says otherwise, treat the combined input as a **multiset**: duplicates count as separate occurrences. Do not silently deduplicate values. For an even number of values, the conventional numeric median is the arithmetic mean of the two central values; some prompts instead request both central values or define a different percentile convention.

---

### A. Direct paraphrases of the original problem
Every prompt in this section means: given two sorted arrays, return the median of all their values.

1. Find the median of two sorted arrays.
2. Find the median for two sorted arrays.
3. Compute the median of two sorted arrays.
4. Calculate the median of two sorted arrays.
5. Return the median of two sorted arrays.
6. Determine the median of two sorted arrays.
7. Identify the median of two sorted arrays.
8. Find the median across two sorted arrays.
9. Find the median of two sorted lists.
10. Calculate the median across two sorted lists.
11. Find the median of two sorted sequences.
12. Determine the median of two sorted collections.
13. Find the median of two ordered arrays.
14. Find the median of two non-decreasing arrays.
15. Find the median of two ascending arrays.
16. Compute the median of two individually sorted datasets.
17. Find the combined median of two sorted arrays.
18. Determine the overall median of two sorted arrays.
19. Return the median of the values contained in both arrays.
20. Find the median of all elements from both input arrays.
21. Compute one median from two sorted input arrays.
22. Find a single median for the combined contents of two sorted arrays.
23. Determine the median after conceptually combining two sorted arrays.
24. Find the median of the union of two sorted arrays, counting duplicate occurrences.
25. Calculate the median of the pooled values from two sorted arrays.

### B. Wording that avoids saying “median”
These are often the most useful variants for interview recognition. They are equivalent when “middle” refers to the conventional median and the combined arrays are treated as a multiset.

1. Find the middle value after combining two sorted arrays.
2. Find the middle element of two sorted arrays taken together.
3. Find the central value of the combined data.
4. Find the central element or elements of two sorted sequences combined.
5. Determine the value at the halfway point of the combined sorted order.
6. Find the value that lies in the middle of all values from both arrays.
7. Identify the central position in the combined sorted sequence.
8. Return the value that occupies the middle position after merging the arrays.
9. Find whichever value would be in the middle if the arrays were merged.
10. Determine the middle item in the conceptual merge of two sorted arrays.
11. Find the centre of the combined sorted data.
12. Find the value(s) around the midpoint of the combined order.
13. Locate the middle rank across two sorted lists.
14. Determine the central order statistic(s) of the combined inputs.
15. Find the middle observation in the pooled sample.
16. Report the central measurement among two sorted batches.
17. Find the value at the centre of the combined ordered population.
18. Identify the observation that splits the ordered sample into two halves.
19. Find the balance point of the combined rank order.
20. Determine the central value without materializing the combined sequence.
**Wording caution:** “Middle element” can mean one element even when the combined length is even. If exactness matters, clarify whether the expected output is the arithmetic median or the pair of central elements.

### C. Percentile, quantile, and statistical wording
These are equivalent only when the prompt uses a compatible statistical convention.

1. Find the 50th percentile of the combined values.
2. Compute the combined sample's median percentile.
3. Find the median of two pooled empirical samples.
4. Determine the 0.5 quantile of the combined observations.
5. Find the value at the 50% rank of the combined sorted data.
6. Determine the point that divides the lower and upper halves of the data.
7. Find a threshold with approximately half the observations at or below it and half at or above it.
8. Find the central order statistic of two samples.
9. Pool two sorted samples and calculate their median.
10. Find the median measurement across two sorted measurement batches.
11. Calculate the median response time from two sorted latency samples.
12. Find the median transaction amount across two sorted ledgers.
13. Find the median score across two sorted query results.
14. Find the central timestamp across two sorted data partitions.
15. Compute the global median from two locally sorted samples.
**Important:** Percentiles and quantiles have multiple conventions, especially for finite samples and even-sized inputs. If the prompt specifies a percentile convention, follow it rather than assuming the arithmetic median convention.

### D. Wording that describes merging without requiring a merge

1. Find the median of the merged order of two sorted arrays.
2. Return the median of the virtual merge.
3. Find the median of the array that would result from merging the inputs.
4. Compute the median of the sorted concatenation of both arrays.
5. Find the median of the sorted union without building the union.
6. Determine the median as if the arrays had been merged.
7. Find the middle value in the hypothetical merged array.
8. Calculate the median of the merged sequence without storing it.
9. Return the central value(s) of the merge result without constructing the result.
10. Find the median while avoiding a complete merge.
11. Determine the median without materializing a third array.
12. Find the median of the logical combination of two sorted arrays.
13. Obtain the median of the combined sorted view of two arrays.
14. Find the central element of a virtual sorted view over both arrays.
15. Answer a median query over two sorted arrays without generating every merged element.

### E. Wording that emphasizes the two halves or partition
These prompts describe the main invariant of the optimal solution. They are equivalent if the requested result is still the median.

1. Split the two sorted arrays so that the left side contains half of the combined values.
2. Find a cut that leaves half the combined elements on the left and the rest on the right.
3. Partition the arrays into balanced left and right halves and return the median.
4. Find a partition with the correct number of elements on each side.
5. Find a cut where every left-side value is less than or equal to every right-side value.
6. Find a valid partition whose boundary values determine the median.
7. Determine the largest value in the left half and the smallest value in the right half.
8. Split the combined sorted order at its midpoint without building that order.
9. Find the boundary between the lower half and upper half of two sorted arrays.
10. Find the cut positions that divide the combined order at the median.
11. Choose how many elements from each array belong in the left half.
12. Find complementary cut indices for the two arrays.
13. Find a partition that preserves the sorted order across both arrays.
14. Determine the median from the edges of a valid partition.
15. Find the balanced partition that exposes the central value(s).
For cut positions `i` and `j`, the left-side count must be correct, and the cross-boundary conditions must hold:

```
left1 <= right2
left2 <= right1
```

### F. Wording that emphasizes binary search
The original result is unchanged, but the prompt explicitly points toward the optimal method.

1. Find the median using binary search.
2. Compute the median in logarithmic time.
3. Find the median in `O(log(m + n))` time.
4. Find the median in `O(log(min(m, n)))` time.
5. Use binary search to find the correct partition.
6. Binary-search the number of elements taken from the first array.
7. Find the median by searching partition indices rather than values.
8. Determine the correct cut in the shorter array.
9. Find the median without a linear scan.
10. Avoid visiting every element while finding the median.
11. Reduce the search space by half until the median partition is found.
12. Find a valid cut using a monotonic condition.
13. Use the sorted property to decide which direction to move a partition.
14. Find the median with logarithmic comparisons and constant extra space.
15. Design an optimal median algorithm for two sorted random-access arrays.
**Complexity note:** The standard partition algorithm searches the shorter array and takes `O(log(min(m, n)))` time and `O(1)` auxiliary space. This satisfies an `O(log(m + n))` upper bound. The access model matters: linked lists, remote arrays, and disk-backed data do not necessarily support the same cost model.

### G. Wording that changes the returned value or statistic
These are related selection problems, not exact paraphrases of the original.

1. Find the kth smallest value across two sorted arrays.
2. Find the kth largest value across two sorted arrays.
3. Find the first quartile of the combined values.
4. Find the third quartile of the combined values.
5. Find the 25th percentile of the pooled values.
6. Find the 75th percentile of the pooled values.
7. Find the value at a specified rank in the combined sorted order.
8. Find the rank of a given value across both arrays.
9. Find the insertion position of a target in the combined sorted order.
10. Return the two central values instead of their average.
11. Return the lower central value.
12. Return the upper central value.
13. Find the element immediately before the median.
14. Find the element immediately after the median.
15. Find the smallest value in the combined arrays.
16. Find the largest value in the combined arrays.
17. Find the greatest value in the lower partition.
18. Find the least value in the upper partition.
19. Find the kth value without merging the arrays.
20. Find two adjacent order statistics around a specified percentile.
For a combined length `N`, using one-based ranks:

- If `N` is odd, the median is rank `(N + 1) / 2`.
- If `N` is even, the conventional median is the average of ranks `N / 2` and `N / 2 + 1`.
The arithmetic average may not itself be an element in either array.

### H. Wording that changes the time or space requirements
The objective is still the median, but the solution must satisfy an added constraint.

1. Find the median in logarithmic time.
2. Find the median using constant auxiliary space.
3. Find the median without allocating a third array.
4. Find the median without modifying either input.
5. Find the median using only a fixed number of extra variables.
6. Find the median with the fewest possible element comparisons.
7. Find the median while minimizing memory usage.
8. Find the median while minimizing disk reads.
9. Find the median while minimizing network requests.
10. Find the median when random access is expensive.
11. Find the median when only read-only access is allowed.
12. Find the median when values can be queried by index but cannot be copied.
13. Find the median under a strict latency budget.
14. Find the median when the arrays are too large to merge in memory.
15. Find the median when each input element access has a measurable cost.

### I. Input-size and distribution variations
These usually preserve the original problem and algorithm.

1. Find the median when the two arrays have equal lengths.
2. Find the median when the arrays have different lengths.
3. Find the median when one array is much shorter than the other.
4. Find the median when one array contains only one value.
5. Find the median when one array is empty.
6. Find the median when both arrays contain one value.
7. Find the median when one array's values are all smaller than the other's.
8. Find the median when one array's values are all larger than the other's.
9. Find the median when the arrays overlap in value range.
10. Find the median when the arrays contain identical values.
11. Find the median when the arrays contain many duplicates.
12. Find the median when the combined length is odd.
13. Find the median when the combined length is even.
14. Find the median when the arrays have very different value ranges.
15. Find the median when negative and positive values are mixed.
16. Find the median when values include zero.
17. Find the median when values are very large or very small.
18. Find the median when duplicate values occur at the partition boundary.
19. Find the median when the correct cut is at the beginning of an array.
20. Find the median when the correct cut is at the end of an array.
The original problem assumes at least one array is non-empty. If both arrays are empty, the median is undefined unless the application specifies another policy.

### J. Implementation, debugging, and proof wordings
These prompts test implementation details or understanding rather than introducing a new output.

1. Implement a function that returns the median of two sorted arrays.
2. Write a method to calculate the combined median.
3. Complete the function `findMedianSortedArrays`.
4. Debug a median implementation that fails for an empty array.
5. Debug a solution that fails when the first array is longer than the second.
6. Fix an incorrect binary-search boundary.
7. Find the bug in the calculation of the complementary cut index.
8. Explain why the partition must be searched in the shorter array.
9. Prove that a valid partition exists.
10. Prove that the two cross-boundary checks are sufficient.
11. State the loop invariant for the binary-search solution.
12. Explain why a failed partition tells us which direction to search.
13. Analyze the worst-case time complexity.
14. Analyze the auxiliary space complexity.
15. Compare the merge-based and partition-based algorithms.
16. Explain how the implementation handles duplicates.
17. Explain why infinity sentinels are used at array boundaries.
18. Replace sentinel values with explicit boundary checks.
19. Avoid overflow when averaging the two middle values.
20. Write unit tests for odd and even combined lengths.
21. Differential-test the optimized solution against a merge-based reference.
22. Generate random sorted inputs and verify the result.
23. Find a counterexample to an incorrect partition condition.
24. Explain why searching for the median value directly is less suitable than searching for the cut.
25. Explain which assumptions are needed to achieve logarithmic time.

### K. Algorithm-choice and comparison wordings

1. Solve the problem by merging the arrays.
2. Solve the problem without fully merging the arrays.
3. Merge only until the middle position is reached.
4. Use two pointers to identify the central value(s).
5. Use binary search over a partition.
6. Reduce the problem to one or two kth-element queries.
7. Use divide and conquer to discard values that cannot contain the target rank.
8. Use a heap-based method and compare its cost with binary search.
9. Implement a simple linear-time baseline before optimizing it.
10. Compare full merge, partial merge, and binary-search partition.
11. Explain which approach is best for tiny arrays and which is best for large arrays.
12. Determine whether a proposed algorithm meets the required complexity.
13. Show why a full merge is unnecessary for the optimal solution.
14. Explain the trade-off between implementation simplicity and asymptotic performance.
15. Use the brute-force solution as a correctness oracle for the optimized solution.

### L. Real-world story wordings
The story can change while the underlying task stays the same. If each scenario supplies two sorted arrays and asks for their combined median, it is the same core problem.

1. **Analytics:** Two sorted batches of measurements arrive; report their combined median.
2. **Monitoring:** Find the median latency across two sorted server samples.
3. **Finance:** Find the median transaction amount across two sorted ledgers.
4. **Databases:** Find the median score across two sorted query results without materializing their merge.
5. **Data engineering:** Find the central timestamp across two sorted partitions.
6. **Statistics:** Pool two sorted empirical samples and calculate their median.
7. **Distributed systems:** Find the global median from two machines' sorted local values.
8. **Search:** Find the central rank among two sorted result lists.
9. **Quality control:** Combine two sorted batches of product measurements and report the middle measurement.
10. **Healthcare analytics:** Find the median of two sorted collections of numeric readings, assuming the data is appropriate to combine.
11. **Performance engineering:** Find the median request duration across two sorted log batches.
12. **Education:** Find the middle score among two sorted class-score lists.
13. **Retail:** Find the median price across two sorted product-price lists.
14. **Manufacturing:** Find the median sensor reading from two sorted production batches.
15. **Research:** Find the median of the pooled observations from two sorted experimental groups.
16. **Operations:** Find the central completion time across two sorted job queues.
17. **Telemetry:** Find the median measurement from two sorted telemetry partitions.
18. **Ranking:** Find the middle score when two already-ranked-by-score lists are combined.
19. **Storage systems:** Find the median key across two sorted runs without creating a merged run.
20. **Large datasets:** Determine the global median without loading the complete combined dataset into memory.
These stories are equivalent only if the required output is truly the median of all observations, each occurrence counts, and the inputs are sorted under the same ordering.

### M. Changes to the number of inputs
These are related problems. The two-array solution may inspire an approach, but the algorithm and complexity need to be reconsidered.

1. Find the median of three sorted arrays.
2. Find the median of four sorted arrays.
3. Find the median of `k` sorted arrays.
4. Find the global median across many sorted files.
5. Find the median across multiple database partitions.
6. Find the median across sorted streams from multiple machines.
7. Find the median of a collection of sorted linked lists.
8. Find the median across multiple sorted runs produced by external sorting.
9. Find the median of two arrays first, then incorporate a third array.
10. Design a scalable algorithm for the median of many sorted sequences.

### N. Changes to the data structure or access model
These are not automatically equivalent to the original random-access-array problem.

1. Find the median of two sorted linked lists.
2. Find the median of two sorted files on disk.
3. Find the median of two sorted database cursors.
4. Find the median of two sorted iterators.
5. Find the median of two sorted streams that cannot be rewound.
6. Find the median of two sorted arrays exposed through remote APIs.
7. Find the median when fetching an element requires a network round trip.
8. Find the median when the arrays are too large to fit in memory.
9. Find the median when values are compressed or encoded.
10. Find the median when indexed access has non-uniform cost.
11. Find the median from two sorted collections with expensive comparisons.
12. Find the median of two sorted arrays of records, using a specified numeric field.
13. Find the median under a custom comparator.
14. Find the median when values may be missing or marked invalid, after defining how those values are handled.
15. Find the median when one input is ascending and the other descending.

### O. Changes to sortedness or data quality
These change an important assumption and should not be treated as the original problem without further work.

1. Find the median when one or both arrays are unsorted.
2. Find the median when the arrays are nearly sorted.
3. Find the median when a bounded number of values are out of order.
4. Find the median when each array is sorted in descending order.
5. Find the median when the arrays use different sort orders.
6. Find the median when the values are sorted by absolute value rather than numeric value.
7. Find the median when values contain missing entries.
8. Find the median when the arrays contain invalid measurements.
9. Find the median when the values use a custom ordering.
10. Find the median when the values are records sorted by a field that may be tied.
First define the valid elements and ordering, then choose an algorithm. The standard partition inequalities assume both arrays are sorted under the same total ordering.

### P. Dynamic and repeated-query variants
These are different problems because the data can change or the median must be maintained.

1. Find the median after inserting one new value into one array.
2. Find the median after deleting one value.
3. Maintain the median as values are repeatedly inserted.
4. Maintain the median as values are repeatedly inserted and deleted.
5. Answer repeated median queries while the arrays remain unchanged.
6. Answer median queries after updates to either array.
7. Find the median after changing a value while preserving sorted order.
8. Find the median of a sliding window over a stream.
9. Find the median of two streams as new values arrive.
10. Design a data structure that supports updates and median queries.
11. Find the median after merging two evolving sorted sequences.
12. Recompute the median efficiently when only a small portion of the data changes.

### Q. Weighted, approximate, and specialized statistics
These are extensions with additional definitions or assumptions.

1. Find the weighted median of two sorted arrays.
2. Find an approximate median with a specified error tolerance.
3. Estimate the median when only a sample of the values is available.
4. Find the median while tolerating a limited number of corrupted values.
5. Find a median under a custom definition of the 50th percentile.
6. Find the median of two sorted arrays with frequency counts instead of repeated values.
7. Find the median when each value represents multiple observations.
8. Find the median of two sorted integer arrays using a value-frequency representation.
9. Find the median when values are grouped into buckets.
10. Find a quantile other than the median under an explicitly defined quantile convention.

### R. Common wording traps and how to interpret them

| Prompt phrase | What it usually means | What to verify |
|---|---|---|
| “Middle element” | Central position | If the total length is even, is one value or both required? |
| “Median” | Conventional median | For an even length, average the two central values unless specified otherwise. |
| “50th percentile” | Median-like statistic | Check the percentile convention. |
| “Union” | Could mean set union | Confirm whether duplicate occurrences count. |
| “Merge” | Combine sorted orders | Does the task require building the merged array, or only reasoning as if it existed? |
| “Two sorted lists” | May mean arrays or linked lists | Check whether indexed access is available. |
| “In logarithmic time” | Usually a binary-search solution | Identify the size parameter in the requested bound. |
| “Constant space” | No input-sized extra storage | A few indices and boundary values are generally allowed. |
| “Find the kth element” | Order-statistic selection | Clarify whether `k` is zero-based or one-based. |
| “Find the rank” | Position/count relative to a value | Define how duplicates are ranked. |
| “Lower median” | Lower of the two central values | Do not average unless requested. |
| “Upper median” | Upper of the two central values | Do not average unless requested. |
| “Sorted” | Ordered under some comparator | Confirm both arrays use the same ordering. |
| “All values” | Every occurrence | Do not remove duplicates unless requested. |
| “Median of two datasets” | Pool both samples | Check whether the populations are intended to be combined. |

### S. Prompt templates for generating further natural-language variants
Use these templates to systematically create more wording variations without changing the underlying task. Replace the bracketed phrases with concrete wording; these are templates, not complete problem statements.

1. **Action verb:** “Find / calculate / compute / return / determine / identify / report the median of two sorted arrays.”
2. **Input noun:** “two sorted arrays / two sorted lists / two ordered sequences / two sorted samples / two sorted batches.”
3. **Combined-data phrasing:** “all values from both inputs / the pooled observations / the conceptual merge / the combined sorted order.”
4. **Middle phrasing:** “the middle value / the central observation / the middle position / the central order statistic.”
5. **No-merge constraint:** “without merging / without materializing the union / without constructing a third array / without visiting every element.”
6. **Efficiency constraint:** “in logarithmic time / using constant auxiliary space / with minimal comparisons / minimizing data transfer.”
7. **Partition phrasing:** “split into balanced halves / find the valid cut / locate the boundary between lower and upper halves.”
8. **Application context:** “measurements / latencies / transaction amounts / timestamps / scores / sensor readings.”
9. **Input scale:** “large arrays / highly unequal lengths / one empty input / duplicate-heavy inputs.”
10. **Output convention:** “return the arithmetic median / return both central values / return the lower median / return the upper median.”
**Rule:** A wording template creates an equivalent problem only if the objective, duplicate handling, ordering, and output convention remain the same. Changing any of those can change the mathematical problem.

### T. A recognition checklist for any unfamiliar prompt
When you see a new wording, ask:

- Are there exactly two input sequences?
- Are both sequences sorted under the same ordering?
- Does the task ask for the median of all occurrences?
- Do duplicate values count separately?
- Is the conventional even-length median expected, or are both central values required?
- Is at least one input guaranteed to be non-empty?
- Is full merging prohibited or merely unnecessary?
- What time and auxiliary-space bounds are required?
- Does the data structure support efficient indexed access?
- Is this a static query, or can the data change?
- Does the prompt actually ask for a different rank, quantile, weighted statistic, or number of arrays?
- Are any domain-specific constraints changing the ordering or meaning of the median?
If the answers confirm the original assumptions, recognize the core problem: **binary-search the partition in the shorter sorted array, rather than searching for the median value itself.**

### U. Core connections to remember

- Median is a special case of an order statistic.
- The kth-smallest problem generalizes the median problem.
- A valid partition exposes the central value(s) without constructing the full merged array.
- Sortedness makes the partition conditions testable using only the four boundary values.
- Searching the shorter array bounds the search range and keeps the complementary cut valid.
- Merge-based selection is a useful baseline and a correctness oracle.
- Data structure, access cost, dynamic updates, duplicate policy, and percentile convention can change the problem.
- A new story is not necessarily a new algorithm; a new constraint or output requirement often is.

### V. Practice prompts: from recognition to implementation

1. Restate the original problem in plain language without using the word “median.”
2. Write five equivalent prompts using different action verbs.
3. Write five equivalent prompts using different real-world scenarios.
4. Explain the difference between “median,” “lower median,” and “upper median.”
5. Convert the median problem into a kth-smallest selection problem.
6. Explain the partition formulation without mentioning binary search.
7. Explain why the partition can be searched in logarithmic time.
8. List the assumptions required for the standard solution.
9. Identify which variants can use the same algorithm unchanged.
10. Identify which variants need a different algorithm or an explicit new definition.
11. Implement a merge-based baseline and an optimized partition solution.
12. Test both solutions against each other over randomized sorted inputs.
13. Prove correctness and analyze time and auxiliary space.
14. Explain how the solution changes for `k` arrays, linked lists, remote access, and repeated updates.
15. Take any unfamiliar prompt and classify it using the checklist above.