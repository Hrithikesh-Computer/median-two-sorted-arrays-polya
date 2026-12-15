# Test Laboratory

**Audience:** learners and maintainers discovering requirements through tests.

**Prerequisites:** merge behavior, median conventions, and pytest basics.

**Question:** Which assumption or partition defect does a test category check?

**Outcome:** add a small failing example, state why it fails conceptually, and
compare the optimized result with the merge oracle.

## Test categories

| Category | Representative inputs | Assumption or defect checked |
|---|---|---|
| Two singleton arrays | `[1]`, `[1]` | Combined parity, boundary sentinel, and equal-value handling |
| One empty array | `[]`, `[8]` | Missing left/right boundary and odd-length median |
| Two empty arrays | `[]`, `[]` | Undefined-result contract |
| Highly unequal lengths | `[1,2,3,4]`, `[5]` | Shorter-array search and complementary cut bounds |
| Arrays separated left/right | `[1,2]`, `[3,4]` | Entire shorter array can occupy one side |
| Interleaved arrays | `[1,3,5]`, `[2,4,6]` | Cross-boundary partition and even length |
| Duplicates | `[1,1]`, `[1,1]` | Duplicates remain separate observations |
| All equal | `[7,7,7]`, `[7,7]` | No deduplication and every cut may appear valid |
| Negative values | `[-5,-1]`, `[-3,0]` | Sign does not affect rank; sentinels are conceptual |
| Extreme equal values | `[10**300]`, `[10**300]` | Overflow-safe midpoint arithmetic |
| Opposite extremes | `[-10**300]`, `[10**300]` | No overflow when averaging opposite magnitudes |
| Odd and even totals | Various lengths | Left-size formula and median return shape |
| Cuts at boundaries | `i=0` and `i=m` | Missing boundary sentinels and final cut direction |
| Shorter array first/second | Both input orders | Input swapping preserves median |

Passing tests verify examples and implementation consistency; they do not
replace a correctness proof.

## Differential method

For every small sorted pair:

1. Merge the arrays without deduplicating, preserving their sorted order.
2. Select the lower rank, upper rank, or both central ranks from that merged
   sequence.
3. Compare with the optimized implementation.

The repository's deterministic exhaustive matrix uses lengths `0` through `4`
over the values `-1`, `0`, and `1`. It exercises every small sorted combination
in that finite value domain.

## Randomized method

Use a fixed random seed, generate ascending arrays, and merge as an oracle.
The existing 250-case seeded differential test covers varied lengths,
duplicates, negatives, and array partition shapes.

## Running the laboratory

```text
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

Next: inspect [the bug museum](bug-museum.md), then reconstruct the proof in
[the mental-model guide](mental-models.md).
