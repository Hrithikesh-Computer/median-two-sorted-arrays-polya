# Learning Path: Discover to Transfer

**Audience:** learners moving from a wording to a verified algorithm.

**Prerequisites:** sorted arrays, integer ranks, and basic binary search.

**Question:** Which route connects recognition, derivation, implementation,
testing, and transfer without forcing every reader through every page?

**Outcome:** a reader should be able to classify a prompt, derive the central
partition, explain why it works, test it, and identify where a changed
assumption requires a different solution.

## Route A - Quick Quest

1. Read the [30-second recognition exercise](problem-recognition.md).
2. Predict the median for `[1, 3]` and `[2]`; answer: `2`.
3. Try `[1, 2]` and `[3, 4]`; answer: `2.5`.
4. Trace a cut in [Partition and order statistics](../articles/01-partition-and-order-statistics.md).
5. Recall one invariant and one edge case without looking.

For a repository-native textual partition trace, call
`trace_median_sorted_arrays(nums1, nums2)`. It returns typed `PartitionStep`
records with `i`, `j`, the four boundary values, validity, and search
direction. Sortedness is a precondition; pass `validate=True` to scan-check
both inputs. The default trace does not construct a merged array.

## Route B - Pólya Investigator

1. **Understand:** restate input, output, sorting, median convention, and
   empty-array contract.
2. **Plan:** compare full merge, prefix selection, and binary partition.
3. **Carry out:** inspect the [partition implementation](../src/median_variants_polya/median_partition.py).
4. **Look back:** prove the two cross-boundary inequalities and verify with
   the [merge oracle](../src/median_variants_polya/merge_reference.py).

## Route C - Adversarial Tester

1. Inspect the [bug museum](bug-museum.md).
2. For each defect, predict the smallest failing input.
3. Run or write a differential test against the merge reference.
4. Categorize the finding: parity, boundary, duplicate, direction, or contract.

## Route D - Transfer Architect

1. Use the [recognition catalogue](problem-recognition.md) to classify prompts.
2. Follow [many sequences and access models](../articles/02-many-sequences-and-access-models.md).
3. Then change input quality, weights, or updates:
   [3](../articles/03-input-order-and-data-quality.md),
   [4](../articles/04-weighted-and-changing-data.md),
   [5](../articles/05-approximation-and-boundaries.md).
4. For each branch, state what transfers and what breaks.

## Progressive exercises

### 1. Spot the task
Classify: “find the 50th percentile” of two sorted arrays. If the standard
even-length average convention and a compatible 50th-percentile convention
are specified, this is equivalent to the base median problem. Otherwise ask
which sample-quantile convention is intended.

### 2. Predict the result
- `[1, 1]`, `[1, 1]` -> `1`
- `[]`, `[8]` -> `8`
- `[1, 2]`, `[3, 4]` -> `2.5`

**Wrong answer:** using the shorter array's median alone. It can ignore values
that determine the central rank in the combined list.

### 3. Predict the partition
For `[1, 2, 3, 10]` and `[4, 5, 6, 7, 8]`, test `i = 2`. The boundaries are
`2, 3, 6, 7`; `left2 > right1`, so move `i` right.

**Hint 1:** calculate `j = (m + n + 1) // 2 - i`.

**Hint 2:** when `left1 > right2`, move left; otherwise, in this non-valid
partition, move right.

### 4. Break the implementation
Find the smallest input that breaks a function that compares only
`nums1[i] <= nums2[j]` while implementing a median. Then verify against the
merge oracle.

**Verification:** a merge-and-select baseline is in
[`merge_reference.py`](../src/median_variants_polya/merge_reference.py).

### 5. Explain the invariant
Complete this statement: the cut in the second array makes the left partition
contain exactly `___` values, and a valid partition satisfies `___` and `___`.

**Solution:** `(m+n+1)//2`; `left1 <= right2`; `left2 <= right1`.

### 6. Transfer
How does the reasoning change for k sorted arrays? The cut conservation and
two-boundary proof no longer apply as written; a heap or k-way merge is a
suitable static baseline.

### 7. Prompt Multiverse
Classify 10 differently worded prompts as the same problem, a changed
constraint, a changed output, or a different problem in
[the recognition catalogue](problem-recognition.md).

**Objective:** defend every classification by naming the changed assumption.

**Common wrong answer:** using the word “median” as if it removed the need to
state the even-length convention or data-access model.

### 8. Boss-level proof
Explain why a valid two-boundary partition is sufficient for the cross-array
order and why a failed boundary identifies the binary-search direction.

**Expected artifact:** a written proof in intuition, invariant, and
mathematical form.

**Verification:** compare against [the partition laboratory](partition-lab.md).

### 9. Three-language mastery
Explain the solution in three forms:

1. to a beginner in 30 seconds;
2. to a software engineer through code and invariants;
3. mathematically through partition inequalities and loop termination.

The exercise is complete only when all three explanations agree.

### 10. Teach-back card
Without looking, recall:

- the left partition size;
- the complementary cut formula;
- both cross-boundary inequalities;
- `O(log(min(m,n)))` search time (the current API also validates sortedness in `O(m+n)`);
- `O(1)` auxiliary space;
- one empty-array or duplicate edge case.

Use [the test laboratory](test-laboratory.md) to verify the edge case.

## Completion criteria

The core route is complete when the learner can:

- classify an unfamiliar prompt;
- derive the left cut size and complementary cut;
- calculate all four boundary values;
- move the search in the correct direction;
- explain a proof from the partition invariant;
- compare merge and partition complexity;
- produce a smallest failing input for at least one partition bug;
- change one assumption and name which parts survive or fail.

## Complexity derivation

For a full merge, the baseline scans `m+n` values, builds `m+n` result entries,
and takes `O(m+n)` time and `O(m+n)` auxiliary space.

For the partition search, there are at most `m+1` candidate cuts and binary
search inspects one midpoint cut per iteration. The search takes
`O(log(min(m,n)))` time and `O(1)` auxiliary space for the iterative
implementation. The current public function scans both inputs to validate
sortedness first, so its end-to-end runtime is `O(m+n)`. This is asymptotic
analysis, not a timing result.

## Concept map

Sorting -> order statistics -> rank -> median/quantile

Merge -> linear baseline -> partition invariants

Binary search -> search-space elimination -> loop invariant -> proof

Static two arrays -> kth selection -> k-way heap -> streaming/remote access

Change the contract (input type, duplicates, weights, updates) and track which
links remain prerequisites, generalizations, special cases, shared techniques,
or materially different problems.
