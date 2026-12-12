# Adjudication record

Two labellers read each of the 40 dev and holdout talks in full, without seeing each other's
output: A is a Claude Fable agent, B is a Claude Opus agent. Both were given `rubric/v0.md`
and the transcript files, nothing else.

Agreement before adjudication, 40 talks: Q1 37/40, Q2 36/40, Q3 39/40, Q4 37/40, mean 0.931.
Quote receipts: A 67 of 67 found in the transcripts, B 67 of 68.

The orchestrating agent decided the 11 disagreements below by reading the quoted passages
in context. It had seen summaries of some of these talks earlier in the same session while
auditing the book, which is a contamination risk for the adjudicator and is recorded here.
Dev and holdout items were adjudicated in one pass, before any classifier was run.

| Talk | Q | A | B | Decision | Reason |
|---|---|---|---|---|---|
| 2bvtay8wGYI | Q1 | yes | no | no | The 68% and 36% figures are from an earlier model, not a result of the method the talk advocates |
| 2bvtay8wGYI | Q2 | yes | no | no | Follows Q1 |
| Lrw0jqBNaw0 | Q1 | no | yes | no | "Recommended 65% of the time" measures the starting situation, not a result of the advocated practice |
| Lrw0jqBNaw0 | Q2 | no | yes | no | Follows Q1 |
| TlOAhw9t5DA | Q1 | no | yes | no | "Maybe three to five" against "20 30 things in parallel" is a hedged capacity remark, not a measured outcome |
| TlOAhw9t5DA | Q2 | no | yes | no | Follows Q1 |
| Zf_e45GiNCE | Q2 | no | yes | yes | The half-millisecond cold start is set against a stated baseline for containers, several seconds to minutes |
| gHs5ZiY80PM | Q3 | no | yes | yes | The tools are free, but the practice advocated depends on hardware the speaker's company sells |
| 5Bn0xro2ol8 | Q4 | yes | no | no | The failure happened before the advocated practice and is told as its motivation |
| KB41dTlX1Uc | Q4 | yes | no | no | A 2023 anecdote about an early phone model, not a limit of what the panel advocates now |
| imFedndyXYQ | Q4 | yes | no | yes | About 100 of 1,600 reported vulnerabilities patched is a numeric limit of the speaker's own pipeline |

One working rule came out of these cases and was applied to all of them: a failure that
happened before the speaker adopted the method, and is told as the reason for it, is not a
limit of the method (Q4 no). A number that describes the starting situation is not an
outcome of the method (Q1 no).

That rule is a reading of `rubric/v0.md`, not a change to it. It is written here so a reader
can disagree with it.
