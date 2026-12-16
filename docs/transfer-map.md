# Transfer Map

**Adds:** a compact cross-index from changed input promises to an article and
implementation; each article explains its own algorithm and proof.

| Changed contract | Read | Candidate implementation | What changes from the base |
|---|---|---|---|
| More sequences or forward-only access | [Article 02](../articles/02-many-sequences-and-access-models.md) | [Access variants](../src/median_variants_polya/access_variants.py) | Heap work, sequential reads, or count queries replace a two-array cut |
| Unsorted, descending, missing, or displaced values | [Article 03](../articles/03-input-order-and-data-quality.md) | [Data-quality variants](../src/median_variants_polya/data_quality_variants.py) | Ordering and observation policy must be made explicit |
| Weighted observations or changing values | [Article 04](../articles/04-weighted-and-changing-data.md) | [Weighted variants](../src/median_variants_polya/weighted_variants.py) and [dynamic variants](../src/median_variants_polya/dynamic_variants.py) | Cumulative mass or update state replaces one static rank query |
| Approximate or distributed requirements | [Article 05](../articles/05-approximation-and-boundaries.md) | [Exact bounded counts](../src/median_variants_polya/access_variants.py); no sketch is bundled | Error guarantees or aggregate operations become part of the contract |
| Wording or requested output changes | [Problem-recognition catalogue](problem-recognition.md) | The closest article above | Classify the requested statistic before selecting a method |
