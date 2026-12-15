# Problem Recognition Catalogue

**Audience:** learners deciding whether a prompt is solvable by the base
partition algorithm.

**Prerequisites:** the median convention and an ascending combined collection.

**Question:** Does the wording preserve the base problem, or change the
output, constraints, input model, or assumptions?

**Outcome:** classify a prompt and identify the next implementation or article.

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

**Hint ladder**

1. Ask whether the input count and sortedness remain the same.
2. Ask whether the requested statistic and return type remain the same.
3. Ask whether random-access or only sequential/count-based access is available.

**Next:** use [the core article](../articles/01-partition-and-order-statistics.md)
for the base algorithm or [the transfer map](transfer-map.md) for changed assumptions.
