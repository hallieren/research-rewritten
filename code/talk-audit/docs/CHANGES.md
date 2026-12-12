# Change record

Post-registration changes only. Format: date, field, old to new, reason.

- 2026-12-12, post-hoc audit, NOT part of the registered analysis. Old: none. New: 20 of the 60
  classifier-labelled talks, drawn with seed 20261213 (`data/audit_ids.txt`), are relabelled by one
  Claude Fable reader with `rubric/v0.md`, blind to the classifier's answers. Reason: the registered
  readout shows "number with comparison" at 9 of 40 on the reference-labelled talks and 28 of 60 on
  the classifier-labelled talks. The two parts are random splits of one sample and should not differ
  this much (Fisher exact p about 0.02). On holdout the classifier already said yes 8 times where the
  reference said 6. This entry was written before the audit was run. The registered numbers stand as
  registered. The audit result is reported next to them, labelled post-hoc.
- 2026-12-12, record of the loop. Round 0, rubric v0, dev agreement 0.883, 7 of 27 quotes not found
  (the classifier swapped the ids of two talks). Round 1, rubric v1, dev agreement 0.983, 0 of 27
  quotes not found. Kept. The loop stopped under the 0.95 rule after one revision. Holdout, run once
  with v1: Q1 0.960, Q2 0.920, Q3 0.880, Q4 0.800, 0 of 38 quotes not found. Accepted under the
  registered thresholds. v0 was never run on holdout, so the gain from the revision on unseen talks
  is not measured.
- 2026-12-12, post-hoc audit executed. On the 20 audited talks the classifier agrees with the
  reader on Q1 20/20, Q2 19/20, Q3 20/20, Q4 14/20. Q4 falls below the registered 0.80 on this
  sample. The classifier misses limits more than it invents them (reader 12 yes, classifier 8).
  `results/strong_labels.jsonl` holds the 60 talks read by a strong model (40 reference, 20 audit).
- 2026-12-12, red-team round, one independent session, four surfaces. Case file in
  `docs/redteam-2026-12-12.md`. Headline dispositions: (1) the single figure of 37% is withdrawn
  and replaced by two figures reported side by side; (2) "backed by a measured outcome" is narrowed
  to "state a number about their own results with something to compare it to", because the quote
  check tests existence, not support; (3) VIOLATION recorded: rubric v1 added decision rules to Q1
  and Q3 and examples that mirror two dev talks, which the registered loop rules forbid, and the
  orchestrating agent accepted it; (4) the population is narrowed to locally held transcripts.
  Registered numbers stand as registered.
- 2026-12-12, erratum to the red-team entry above. It says the registered loop rules forbid both
  the added decision rules and the examples that mirror dev talks. The preregistration forbids
  only the first (changing what counts as yes). The ban on putting dev content into the rubric was
  written in the brief given to the editor agent and never entered the preregistration. That brief
  is now kept verbatim in `docs/editor-brief.md`. Restated: one violation of the preregistration,
  and one brief instruction that was not enforced. Found by a later reader checking the book text
  against `prereg.md`; the red team's statement had been copied without that check.
