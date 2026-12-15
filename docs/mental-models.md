# Mental Models for the Partition Solution

**Audience:** learners who benefit from several representations before a proof.

**Prerequisites:** sorted arrays and one-based ranks.

**Question:** Which representation explains a decision without substituting
for the mathematical invariant?

**Outcome:** move among merge, rank, partition, search, boundary, and proof
models and identify the limits of each.

## 1. Physical merge

```text
[1, 3] + [2] -> [1, 2, 3] -> 2
```

This explains rank and median conventions directly. It does not explain why
the result can avoid merging; it uses `O(m+n)` extra or construction work.

## 2. Invisible merged sequence

Treat the combined sorted order as an object that exists logically, not in
memory. This explains why ranks can be calculated as counts.

Failure mode: assuming every rank is associated with an array index. The
central rank is shared between the arrays.

## 3. Two-sided partition

```text
A: [1, 2 | 3, 10]
B: [4, 5, 6 | 7, 8]
```

A valid cut has the correct left count and must satisfy:

```text
left1 <= right2
left2 <= right1
```

This model explains correctness, but a single worked partition alone does not
prove that binary search will find one.

## 4. Conservation of rank

Choosing `i` values from `A` forces:

```text
j = (m+n+1)//2-i
```

This explains why only one partition variable is searched.

Failure mode: allowing `j` outside `[0,n]`; swap the arrays so `A` is shorter.

## 5. Search-space elimination

After a failed cut:

- `left1 > right2`: there are too many values from `A` on the left, move `i`
  left.
- `left2 > right1`: there are too few values from `A` on the left, move `i`
  right.

Sortedness makes these directions monotonic across candidate cuts.

## 6. Boundary sentinels

Conceptual `-inf` and `+inf` values stand for missing boundary observations.
They do not add values to the inputs and make empty-sided checks uniform.

Failure mode: averaging a sentinel as though it were real data.

## 7. Proof-first reasoning

The proof has three parts:

1. Every complementary cut leaves exactly the required left count.
2. The two cross-boundary inequalities establish that no left value exceeds a
   right value.
3. Monotonic failed cuts eliminate one half of the search range, leaving a
   valid cut whose edge values produce the median.

See [the core article](../articles/01-partition-and-order-statistics.md) for
the complete Pólya stages and [the partition laboratory](partition-lab.md)
for interactive traces.
