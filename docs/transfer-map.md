# Transfer Map

**Audience:** advanced learners changing one assumption at a time.

**Prerequisites:** median rank, sortedness, and the partition invariant.

**Question:** What can move to a nearby problem, and what changes or breaks?

**Outcome:** choose a baseline and explain why the original formula no longer
applies when the contract changes.

| Target problem | What transfers | What changes or breaks | Likely implementation |
|---|---|---|---|
| kth smallest in two sorted arrays | Complementary partitions and rank conservation | Target rank replaces combined-length midpoint | [selection variants](../src/median_variants_polya/selection_variants.py) |
| k sorted arrays | Heap or count-based rank elimination | No two-boundary partition proof | [access variants](../src/median_variants_polya/access_variants.py) |
| Forward iterators | Rank counting and middle-rank selection | Random access disappears; binary partition is unavailable | Forward merge in [access variants](../src/median_variants_polya/access_variants.py) |
| Unsorted arrays | Rank can still be calculated after ordering | Sorting is required unless another promise exists | [data-quality variants](../src/median_variants_polya/data_quality_variants.py) |
| Weighted observations | Central rank/cumulative boundary ideas | Ordinary occurrence counts become weight mass | [weighted variants](../src/median_variants_polya/weighted_variants.py) |
| Repeated inserts/removes | Reading a central rank | Static partition has no update structure | Heaps or a sorted collection in [dynamic variants](../src/median_variants_polya/dynamic_variants.py) |
| Sliding windows | Central rank after each update | Window membership changes continuously | Two heaps with lazy deletion or sorted-list oracle |
| Approximate quantile | Bounded rank or value error | Exact contract becomes a guarantee with error/confidence parameters | A sketch chosen for the stated contract |
| Record median | Sorting and rank selection | Arithmetic mean may be undefined for records | Key-based central-record selection |

## Concept connections

- **Sorting:** prerequisite for the static partition.
- **Order statistics and rank:** prerequisite for median/quantile definitions.
- **Merge:** the baseline and correctness oracle.
- **Binary search:** shared technique for infeasible/feasible partition checks.
- **Partition invariant:** shared with two-sided k-th selection.
- **Loop invariant:** general technique for proving the search loop.
- **Complexity analysis:** a technique shared across all variants.
- **Weighted statistics:** a generalization of ordinary rank.
- **Streaming/dynamic data:** a materially different update model.
- **Approximation:** a changed output guarantee, not merely a faster median.

## Transfer protocol

1. Name the new output.
2. Name the data access model.
3. Identify the original assumptions that remain.
4. Identify the original assumptions that break.
5. Choose the smallest baseline that makes the contract executable.
6. Prove or empirically validate the variant's own invariant.
7. Update complexity for the new operations.
