# Problem Recognition Catalogue

**Adds:** the repository's single catalogue of prompt wording and contract
changes; the articles hold the algorithm derivations.

**Audience:** learners deciding whether a prompt is solvable by the base
partition algorithm.

**Prerequisites:** the median convention and an ascending combined collection.

**Question:** Does the wording preserve the base problem, or change the
output, constraints, input model, or assumptions?

**Outcome:** classify a prompt and identify the next implementation or article.

## Contents

- [Identity checklist](#identity-checklist)
- [Wording families](#wording-families)
- [Decision tree](#decision-tree)
- [Counterexamples](#counterexamples)
- [Prompt multiverse](#prompt-multiverse)
- [Hint ladder](#hint-ladder)
- [Extended wording catalogue](#extended-wording-catalogue)

Extended catalogue sections:

[A. Direct paraphrases](#a-direct-paraphrases-of-the-original-problem) · [B. Middle wording](#b-wording-that-avoids-saying-median) · [C. Percentiles and quantiles](#c-percentile-quantile-and-statistical-wording) · [D. Merge wording](#d-wording-that-describes-merging-without-requiring-a-merge) · [E. Partition wording](#e-wording-that-emphasizes-the-two-halves-or-partition) · [F. Binary search](#f-wording-that-emphasizes-binary-search)

[G. Changed statistic](#g-wording-that-changes-the-returned-value-or-statistic) · [H. Complexity constraints](#h-wording-that-changes-the-time-or-space-requirements) · [I. Input sizes](#i-input-size-and-distribution-variations) · [J. Proof and debugging](#j-implementation-debugging-and-proof-wordings) · [K. Algorithm choices](#k-algorithm-choice-and-comparison-wordings) · [L. Real-world stories](#l-real-world-story-wordings)

[M. Number of inputs](#m-changes-to-the-number-of-inputs) · [N. Access models](#n-changes-to-the-data-structure-or-access-model) · [O. Sortedness and quality](#o-changes-to-sortedness-or-data-quality) · [P. Dynamic queries](#p-dynamic-and-repeated-query-variants) · [Q. Specialized statistics](#q-weighted-approximate-and-specialized-statistics) · [R. Wording traps](#r-common-wording-traps-and-how-to-interpret-them)

[S. Prompt templates](#s-prompt-templates-for-generating-further-natural-language-variants) · [T. Recognition checklist](#t-a-recognition-checklist-for-any-unfamiliar-prompt) · [U. Core connections](#u-core-connections-to-remember) · [V. Practice prompts](#v-practice-prompts-from-recognition-to-implementation)

## Identity checklist

Before coding, answer:

- What value, record, rank, or range is requested?
- Are duplicates separate observations?
- Is even-length median the mean of the two central values?
- Are both inputs ascending, descending, or unsorted?
- May an input be empty?
- Is the number of inputs fixed at two?
- Can values be accessed by random index?
- Is data static, streaming, weighted, distributed, or changing?
- Is the answer exact or approximate?
- What time and auxiliary-space bounds are required?
- Which assumptions are explicit, and which are inferred?

## Wording families

| Representative wording | Underlying task | Relationship | Assumptions and consequence |
|---|---|---|---|
| “Find the median of these two sorted arrays.” | Central value(s) of merged ascending observations | Base problem | Mean convention for even combined length |
| “Find the middle element” | Central rank | Equivalent | Combined length odd; otherwise “middle pair” is ambiguous |
| “Find the two central elements” | Lower and upper middle ranks | Output variant | Return two values, not necessarily their average |
| “Return the 50th percentile” | Quantile at probability `0.5` | Equivalent only if conventions match | State interpolation/rank convention, especially for even lengths |
| “Find the kth smallest across two arrays” | One-based rank selection | Generalization | Different rank; partition formula uses `k` |
| “Select the kth element of the virtual merge” | Rank in concatenated sorted order | Equivalent for `k` | No merge required if random access is available |
| “Search a partition rather than values” | Partition feasibility | Mental model, not output | Same base binary partition |
| “Use O(log(m+n)) time” | Complexity requirement | Constraint | Often means logarithmic in length; exact formulation matters |
| “Combine sorted linked lists” | Central forward-merge ranks | Changed access model | Requires forward iteration and known or discoverable lengths |
| “Median of sorted timestamps/scores” | Same rank over numeric records | Equivalent if ordering is defined | Define ties, units, and record-vs-score return |
| “Median of three or k arrays” | Central rank of k sequences | Changed input number | Heap or k-way selection; do not use two-array formula |
| “Median of unsorted arrays” | Median after sorting or other preprocessing | Changed input constraint | Base `O(log)` sorted partition no longer applies |
| “Median of weighted observations” | First cumulative weight reaching half | Changed statistic | Ordinary and weighted median differ |
| “Median after insert/delete” | Repeated central queries | Changed data model | A dynamic collection or heaps |
| “Approximate median” | Quantile within stated error | Changed output guarantee | Exactness, rank/value error, and confidence must be specified |
| “Median with missing measurements” | Median under a missing-data policy | Changed input/data quality | Ignore, reject, or impute; each gives a different population |

## Decision tree

```text
Does the input have exactly two ascending random-access sequences?
  no -> Did sorting/record access/weight/update assumptions change?
         -> use the relevant data-quality, weighted, dynamic, or access article
  yes -> Is output the ordinary exact median of the combined observations?
           no -> rank/quantile/records/weighted variant: use the closest article
           yes -> Is at least one sequence non-empty?
                    no -> median is undefined
                    yes -> use partition search or merge oracle
```

## Counterexamples

- “Middle element” for `[1, 2, 3, 4]` is ambiguous until the lower/upper median
  convention is stated.
- “Median of unsorted arrays” changes a prerequisite; sorting is required.
- “Median of a distributed dataset” is under-specified unless count/query,
  indexed, or streamed access is named.
- “Approximate median” is under-specified until error and confidence are named.

## Prompt Multiverse

Classify each prompt before reading the answer. The first answers are given
for the standard shared contract: ascending arrays, duplicates are separate
observations, and at least one array is non-empty.

| Prompt | Classification | Reason |
|---|---|---|
| Find the combined median of two ascending arrays. | Same problem | Direct restatement |
| Find the first element if the arrays were merged. | Not enough information | “First” means rank 1, not median |
| Find the 50th percentile without constructing the merge. | Equivalent if conventions match | 50th-percentile quantile convention must yield the repository's median |
| Return the two central values. | Changed output | The median may be their mean; the return shape differs |
| Find the kth smallest across three sorted arrays. | Changed input and rank | It needs k-way or k-th-rank selection |
| Find the median of unsorted arrays. | Changed constraint | Sorting or a different contract is required |
| Find the median after deleting an element repeatedly. | Changed data model | Dynamic median support is required |
| Find the weighted median of two sorted samples. | Changed statistic | Weights determine rank mass |
| Find the median using only forward iterators. | Changed access model | Indexed binary partition is not directly available |
| Find an approximate median within a stated rank error. | Changed output guarantee | The exact median contract is relaxed |

## Hint ladder

1. Ask whether the input count and sortedness remain the same.
2. Ask whether the requested statistic and return type remain the same.
3. Ask whether random-access or only sequential/count-based access is available.

## Extended Wording Catalogue
This section is a broad wording bank for recognizing the same underlying problem when an interviewer, platform, textbook, or real-world scenario describes it differently. It is deliberately organized by **semantic equivalence**, **mathematical formulation**, **algorithmic emphasis**, and **actual changes to the task**.

### How to classify a new wording
Before coding, decide which category the prompt belongs to:

1. **Equivalent wording:** It asks for the median of the same two sorted arrays. The optimal partition solution is unchanged.
2. **Equivalent formulation:** It describes the same median indirectly, such as the middle rank, the central value(s), or a balanced partition.
3. **Algorithm-constrained version:** It adds a requirement such as logarithmic time, constant auxiliary space, or no merge.
4. **Related selection problem:** It asks for a different rank or statistic, such as the kth smallest element. The original partition idea may adapt, but the target changes.
5. **Changed input model or dynamic problem:** It changes the number of arrays, sortedness, access costs, or whether values change over time. Re-check the assumptions; the original solution may not apply unchanged.

Unless a prompt says otherwise, treat the combined input as a **multiset**: duplicates count as separate occurrences. Do not silently deduplicate values. For an even number of values, the conventional numeric median is the arithmetic mean of the two central values; some prompts instead request both central values or define a different percentile convention.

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

```text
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

**Next:** use [the core article](../articles/01-partition-and-order-statistics.md) for the base algorithm or [the transfer map](transfer-map.md) for changed assumptions.
