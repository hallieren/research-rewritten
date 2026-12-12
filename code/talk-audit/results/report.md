# Readout

Read `docs/redteam-2026-12-12.md` with this page. Several sentences here were narrowed by it.

## What can be said

Of 100 talks drawn at random from 782 locally held AI Engineer transcripts with upload dates
from 2026-06-15 to 2026-12-10:

| Measure | Registered readout, 100 talks | Post-hoc, 60 talks read by a strong model |
|---|---|---|
| States a number about their own results, with something to compare it to | 37 of 100, 37% (28 to 47) | 16 of 60, 27% (17 to 39) |
| Reports a concrete limit or failure of their own method | 40 of 100, 40% (31 to 50) | 30 of 60, 50% (38 to 62) |
| Speaker's organisation sells what the talk advocates | 56 of 100, 56% (46 to 65) | not recomputed |

Intervals are Wilson 95%.

- The first row is an upper bound. On 6 such talks opened at random by the red team, 4 held up.
- Sellers and non-sellers: 18 of 56 against 19 of 44 on the first measure. The intervals overlap.
  By the registered rule the sample cannot tell them apart.
- The two columns disagree on the first row by more than chance easily explains (p about 0.02).
  The cause was not found. The honest range is about a quarter to two fifths.

## What the loop did

| Round | Rubric | Set | Mean agreement | Quotes not found |
|---|---|---|---|---|
| 0 | v0 | dev, 15 talks | 0.883 | 7 of 27 |
| 1 | v1 | dev, 15 talks | 0.983 | 0 of 27 |
| final | v1 | holdout, 25 talks, run once | 0.890 | 0 of 38 |
| audit | v1 | 20 of the rest, post-hoc | 0.912 | 0 of 38 |

- The quote check caught the classifier swapping the ids of two talks in round 0. Agreement
  alone did not show it.
- Dev rose 10 points after one revision. Holdout came in 9 points under dev.
- Q4 passed holdout at exactly the threshold (20 of 25) and fell to 14 of 20 on the audit.
- The revision broke the registered loop rules (red team R5). The run is reported as it happened.

## What cannot be said

- That 27% or 37% of talks are backed by measurement. The labels record what was said.
- That the one rubric revision helped on unseen talks. v0 was never run on holdout.
- Anything about talks outside this collection.
- Anything a human reader would confirm. No human labelled the sample.

## Files

`labels/reference.jsonl` (40 talks, two readers, adjudicated), `runs/audit/reference_audit.jsonl`
(20 talks, one reader), `runs/rest/pred.jsonl` (60 talks, classifier), `results/final_labels.jsonl`
(registered readout), `results/strong_labels.jsonl` (post-hoc).
