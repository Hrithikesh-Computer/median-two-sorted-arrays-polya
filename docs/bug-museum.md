# Common Failures and Regression Tests

**Adds:** an index from failure classes to focused tests; the articles contain
the derivations and counterexample explanations.

| Failure class | Article | Regression test |
|---|---|---|
| Taking the median of per-input medians | [Articles 01 and 02](../articles/01-partition-and-order-statistics.md) / [02](../articles/02-many-sequences-and-access-models.md) | `test_median_of_input_medians_is_not_the_combined_median` |
| Moving a partition in the wrong direction or losing an edge case | [Article 01](../articles/01-partition-and-order-statistics.md) | `test_partition_trace_teaches_search_direction_and_boundaries`; `test_small_partition_matrix_exhaustive_against_merge` |
| Dropping duplicate observations | [Article 01](../articles/01-partition-and-order-statistics.md) | `test_base_median_implementations_agree` |
| Trusting an unverified displacement bound | [Article 03](../articles/03-input-order-and-data-quality.md) | `test_changed_order_and_data_quality_contracts` |
| Ignoring weights and taking an ordinary median | [Article 04](../articles/04-weighted-and-changing-data.md) | `test_unweighted_median_is_wrong_for_weighted_observations` |
| Returning a pivot merely because its count reaches the rank | [Article 05](../articles/05-approximation-and-boundaries.md) | `test_count_pivot_reaching_rank_is_not_the_selected_value` |
| Treating NaN as an ordered rank or record key | [Article 03](../articles/03-input-order-and-data-quality.md) | `test_rank_queries_and_record_keys_reject_nan` |

All tests are in [`test_variants.py`](../tests/test_variants.py). Run them with
`python -m pytest`.
