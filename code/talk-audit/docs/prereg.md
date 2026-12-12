# Preregistration: how much of what AI engineering talks claim is measured

Written and pushed to the public repository on 2026-12-12, before any transcript in the
sample was labelled. Changes after this commit go to `CHANGES.md` only. The push time on
GitHub is the third-party timestamp.

## Question

Among talks published on the AI Engineer channel between 2026-06-12 and 2026-12-12, what
share back their central practical claim with a measured outcome and a comparison, and what
share report a concrete limit or failure of their own method? Does the answer differ between
speakers who sell what they advocate and speakers who do not?

## Why this question

The book these files accompany changed its advice on the strength of these talks. A reader
deserves to know how much of that body of talks rests on measurement. It is also a common
kind of work question: a pile of documents, and one question to answer about the pile.

## Population and sample

- Population: 782 talks with a transcript and a `published_date` in the window
  (`data/corpus_index.csv`). The date is the upload date, which can be weeks after the talk.
- Sample: 100 talks, simple random, seed 20261212 (`sample.py`, `data/sample.csv`).
  The first 15 in the shuffled order are the dev set, the next 25 the holdout set, the
  remaining 60 the rest.
- The transcripts are machine captions of public videos and are not redistributed here.
  Only the English transcript section is read. Titles and machine summaries are not used.

## What is measured

Four yes/no questions per talk, defined in `rubric/v0.md`: an outcome number from the
speaker's own work (Q1), a comparison for it (Q2), whether the speaker sells what the talk
advocates (Q3), whether a concrete limit or failure is reported (Q4). Every "yes" carries a
verbatim quote. `score.py quotes` checks that each quote occurs in the transcript.

## Reference labels

No human labels the sample. The author declined to label and delegated it. The 40 talks in
dev and holdout are each read in full by two labellers that cannot see each other's output:
one Claude Fable agent and one Claude Opus agent, both given `rubric/v0.md` and nothing else.
Where the two disagree, the orchestrating agent reads the quoted passages and decides, and
records the decision and the reason in `labels/adjudication.md`. The reference labels are
therefore model readings with quote receipts. They are not ground truth, and that limit
applies to every number below.

## The loop

A cheaper classifier (Claude Haiku) answers the same four questions from a rubric. An
editor agent may revise the rubric to raise agreement with the reference labels.

- The editor sees dev transcripts, dev reference labels, and dev disagreements. It never
  sees holdout ids, labels, or outputs.
- The editor may change the wording, order, and examples of the instructions. It may not
  change the four questions' definitions of "yes", the output format, the scorer, or the labels.
- Budget: at most 5 revisions. A revision is kept only if mean dev agreement rises;
  otherwise the previous rubric stays (keep or revert).
- Stop early if mean dev agreement reaches 0.95 or two revisions in a row are reverted.
- Every round is logged in `runs/` with the rubric, the raw outputs, and the score.

## Acceptance of the classifier

The final rubric is run once on the holdout set. The classifier is accepted if holdout
agreement with the reference labels is at least 0.85 on Q1 and on Q2, and at least 0.80 on
Q3 and on Q4, and at most 5% of its quotes fail the receipt check.

- If accepted, the classifier labels the 60 remaining talks, and the estimates use all 100
  talks (reference labels for 40, classifier labels for 60).
- If not accepted, the classifier is reported as failed, the 60 are not used, and the
  estimates come from the 40 reference-labelled talks only.

## Estimates and what would count as an answer

Proportions with Wilson 95% intervals: Q1, Q1 and Q2 together, Q4, each overall and split by
Q3. With 100 talks an interval is roughly plus or minus 10 points, with 40 roughly plus or
minus 15. A difference between sellers and non-sellers is reported as found only if the two
intervals do not overlap. Otherwise the report says the sample cannot tell.

## Known limits, stated before the run

- Labellers, classifier, editor, and adjudicator are all models from one vendor. Shared
  blind spots survive this design.
- Machine captions garble names and numbers.
- One channel, one half-year. It says nothing about practice outside conference talks.
- A talk can be honest and useful with no number in it. The questions measure what is
  reported, not whether the speaker is right.

## Decision record

Question, rubric, sample size, thresholds, and budget were proposed by the orchestrating
AI agent (Claude) on 2026-12-12 and approved in outline by the author, who chose this case
from four options and delegated the labelling. The author has not reviewed this file line
by line before the run.
