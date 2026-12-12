# Chapter 8 templates · Result Interrogation Checklist + Preregistered/Post-hoc Side-by-Side Report Template + Surprise-Result Red Flags

> This appendix is the complete fillable version of the three tools in Chapter 8.
> The order of use is fixed. The moment a result arrives, scan Template 3 first (the red flags, two minutes). If any flag is hit, or you notice you want to announce, run Template 1 (the interrogation checklist). Whatever the interrogation finds, deliver the numbers with Template 2 (the side-by-side report), no exceptions.

---

## Template 1 · Result Interrogation Checklist (fillable)

**How to use.** The trigger is "wanting to announce," not "feeling something is wrong." You do not need to doubt it to interrogate, you only need to notice that you are excited. Fill it in before any number leaves your desk. The interrogation itself is post-hoc analysis. Everything it produces goes into the "post-hoc" column of Template 2, and the preregistered numbers may not be revised.

```text
# Result interrogation record
Project: ____________   Interrogator: ____________   Date: ____________
Source of the result (repo / file / commit): ____________

## 0 Announcement sentence (write it first, as the autopsy subject)
The sentence I originally wanted to say out loud (not a word changed):
____________________________________________
Compared with my prior expectation/odds, this result is: as expected / better / worse (circle one)
My stake in it (does it benefit me if it holds): ____________________
-> If either "better than expected" or "benefits me" holds: every item on this checklist is mandatory, no sampling.

## 1 Question one: can the scorer be trusted
- Did you pull out the original text of the samples scored wrong (all, or a random sample, no picking): ______
- Do the wrong answers have a pattern (numerical relation / fixed format / concentrated in one class): __________
- Messy wrongness (like a capability boundary) or tidy wrongness (like a sick scorer/gold answer): ______
- Did you spot-check the gold answers themselves, is their definition of "correct" ambiguous: ______
- Did you walk one sample through every link of the scoring chain (parse -> match -> score): ______

## 2 Question two: what does the data look like
- Have you seen the raw problem text/samples with your own eyes (not a statistical summary, the originals): ______
- How many "molds" do the samples come from (templates / sources / batches): ____________
- Estimated effective sample size (number of independent units, not rows): ____________
- Does the CI / significance test assume independent samples? Does that assumption hold: ______
- Could the sampling method (first N rows / random / stratified) introduce structure: ______

## 3 Question three: where is the win concentrated
- Did you spread the effect out by problem/slice (per-problem difference, ordered by id): ______
- Is the effect spread evenly or concentrated in a small handful: ____________
- If concentrated: did that handful get its own interrogation (back to questions 1 and 2): ______
- The control arm's performance on the same handful (an anomaly in the same direction = a data problem signal): ______
- With that handful removed, how much effect is left, and did the direction change: ____________

## Beyond the three questions, two more
- Change one assumption, does the conclusion move (which assumptions the conclusion depends on / which one you changed / whether the conclusion changed): ____________
- Did you check against the raw records (tool returns, logs, raw data, not the agent's own summary): ______

## 4 Ruling (signed by a human, AI may not sign on their behalf)
Fate of the announcement sentence: alive as is / alive after narrowing (new wording: ______) / dead
Post-hoc breakdowns entered in the report side by side per Template 2: ______
Interrogation record archived (location): ____________
```

**Interrogation dispatch prompt** (the independent channel for handing the mechanical work to AI; no expectations of yours in the brief, and no "help me confirm"):

```text
These are the raw per-problem results of an experiment (data/file path attached).
Do factual organization only, and make no evaluation of "whether the result is credible":

1 List every sample scored wrong for [arm X]: sample id, the model's raw answer, the gold answer,
  and the numerical/literal relation between the two, ordered by id;
2 Summarize patterns in the wrong samples: numerical relation (such as always k times), format features,
  id distribution (whether concentrated in a continuous stretch);
3 Cluster the problem text of all samples by template: after removing proper nouns and numbers, how many
  literal templates remain, and how many problems in each; then go through the samples in id order and see whether
  neighbors come from the same mold, and report both counts;
4 Output a per-problem table of [arm A − arm B] differences, and mark the stretches of samples where the difference concentrates.

Forbidden: any ruling that "the overall conclusion is reliable/unreliable"; that is not your job.
```

**Filled example** (for demonstration, not an independent review. The data come from Chapter 2's `code/talk-audit`, recomputed in 2026-12. The person filling it in had already read its red-team record, so this is not a blind review. The transcripts are not distributed with the repo, so "check against the raw records" could not be done.)

```text
# Result interrogation record
Project: talk-audit   Date: 2026-12-12
Source of the result: code/talk-audit/results/final_labels.jsonl, strong_labels.jsonl

## 0 Announcement sentence
"37% of talks at the AI engineering conference backed their conclusions with numbers and comparisons from their own results."
Compared with my prior expectation: no odds were written down beforehand
My stake: this book changed its advice on the strength of these talks, so it benefits the book if it holds -> every item mandatory

## 1 Question one: can the scorer be trusted
- Original text pulled: drawn at random with a fixed seed, 6 talks with yes on Q1+Q2, 8 with yes on Q4, quotes only
- Pattern: every quote is in the source, but some do not support the answer. Of the 6 on Q1+Q2, 1 "comparison" is not
  a comparison; of the 8 on Q4, 2 are not about a limit, 1 is unclear
- Messy or tidy: tidy, always "the quote exists, the content is off the question"
- Is "correct" ambiguous: "limit" on Q4 was read as "any constraint"
- One sample walked through the scoring chain: Q4 of one talk, the substring match passes, the quote is "the runtime is about 10 MB", which is not a limit

## 2 Question two: what does the data look like
- Raw samples: quotes only, no full text
- Molds: 100 talks across 56 upload dates, at most 10 on one day; 3 label sources
  (reference labels from two model readers 40, one strong model 20, classifier only 40)
- Effective sample size: n=100, independent by talk. Results inside a same-day group do not move together (5/10, 1/5, 0/5), no merge
- Independence assumption: holds by talk; does not hold by label source, see question three
- Sampling method: simple random, fixed seed, introduces no structure

## 3 Question three: where is the win concentrated
- Spread by label source (yes on Q1+Q2): reference labels 9/40, one strong model 8/20, classifier only 20/40
- Concentrated in the 40 talks labeled by the classifier only
- That block interrogated on its own: quote check as in question one
- With it removed: 16/60 = 27% on the 60 talks a strong model read, down from 37%

## Beyond the three questions, two more
- Change one assumption: at the red team's quote-support rate of 4/6, 37% becomes about 25%, the conclusion moves
- Checked against the raw records: could not, the transcripts are not distributed, recorded as a limit

## 4 Ruling
Fate of the announcement sentence: alive after narrowing
New wording: "Of 100 talks drawn at random, about a quarter to two fifths stated a number about their own results with something to compare it to. This is an upper bound."
```

**Self-check**:

- [ ] Did you interrogate only the undesirable results? The interrogation trigger is surprise and stakes, in either direction. Favorable results must go through the same checklist.
- [ ] Did you ask AI "is this result credible"? That hands the judge's seat to sycophancy. Dispatch again, factual organization only, and make the ruling yourself.
- [ ] Are the wrong examples "I spot-checked a few and found nothing"? Sampling is either random or complete. "Picking a few to look at" avoids exactly the ones that hurt most.
- [ ] Is the effective sample size field just the row count? Samples from the same template/source/batch are not independent units. The 150 problems of Chapter 8 held only ~3 template families.
- [ ] Did the interrogation change the conclusion, and then you reported only the post-interrogation numbers? Go read the first rule of Template 2.

---

## Template 2 · Preregistered/Post-hoc Side-by-Side Report Template (fillable)

**How to use.** For any test with a preregistration (or criteria locked in beforehand, Chapter 6 style), deliver the numbers with this table. There are only three rules, all hard. ① The preregistered numbers are **reported as is**, however much you dislike them after the interrogation; ② post-hoc breakdowns are **reported side by side**, each labeled "post-hoc" with the reason for the breakdown stated; ③ **under no circumstances may a post-hoc number replace a preregistered one**. A post-hoc number that wants promotion gets preregistered and retested in the next round.

```text
# Result report: ____________ (project / experiment name)
Preregistration file and timestamp: ____________   Results file and commit: ____________
Audit script (if any, with commit): ____________

| Basis | Preregistered result (as is) | Post-hoc breakdown (labeled post-hoc) | Reason for breakdown |
|---|---|---|---|
| ____ | ____________ | ____________ | ________ |
| ____ | ____________ | ____________ | ________ |

## Criteria reconciliation (walk the preregistered win/lose/undecided conditions one by one)
- Falsification condition 1: ____________ -> triggered / not triggered
- Falsification condition 2: ____________ -> triggered / not triggered
- Status of hypothesis H (pick one + one qualifying clause):
  falsified / not falsified but not holding across the board (qualifier: ____________) / holds

## Known statistical weaknesses (list them honestly)
- Effective sample size issue: ____________
- Status of the CI's independence assumption: ____________

## Change log pointer
All post-hoc analyses this report involves are registered at: ____________ (date + entry)
```

**Filled example** (fictional example, continuing the JSON serialization library example of Chapter 7, Template 1. The criterion is the one locked in by the example of Chapter 6, Template 1, and the main verdict compares B with the "A with its speedup option on" arm. Both p50 and p99 more than 30% lower with all outputs identical is a win. A p99 drop under 10%, or any request whose output differs, is a loss. The sample is 500 request bodies sampled by size from 4 endpoints, 5 rounds per arm.)

| Basis | Preregistered result (as is) | Post-hoc breakdown (labeled post-hoc) | Reason for breakdown |
|---|---|---|---|
| Serialization time drop (B vs A with speedup on) | p50 −12% [−13%, −11%], p99 −7%, under 10%, triggers a loss (vs default A, p50 −38%); sensitivity basis, CPU per request about −3% | By endpoint p50 −35% / −30% / −15% / −2%; weighted by production CPU share, serialization CPU about −8%, CPU per request about −2% | Question three, the speedup is concentrated in small responses, and the CPU is spent in /report |
| Byte-identical | 15/500 outputs differ, triggers a loss | All 15 are small floats written in scientific notation, 12 of them in /report | Question one, the differences are tidy, a formatting option |

Criteria reconciliation, both losing conditions triggered, so by the rule written beforehand, no switch. Known statistical weaknesses, n=500 with 4 independent units (by endpoint, the drop moves together within an endpoint), so the interval is too narrow; the CPU share comes from one day of profiler data.

**Self-check**:

- [ ] Does the table have numbers only in the post-hoc column, with "see above" in the preregistered column? Not allowed. Both columns in the same table in the same position, so the reader compares across in one glance.
- [ ] Does the post-hoc column lack a reason for the breakdown? A breakdown without a reason is indistinguishable from picking data.
- [ ] Was "not falsified" written as "holds"? A falsification condition not triggered ≠ the hypothesis holds. Chapter 8's H is the standard example, not falsified, not holding across the board, landing narrowed to "which tasks have a shot."
- [ ] Did the sensitivity basis / the undesirable set of accounts stay out of the table? The commitment signed in Chapter 6. If the two bases reach opposite conclusions, report it honestly, no picking.
- [ ] Did the audit/breakdown stay out of the change log? Post-hoc analysis is allowed. Post-hoc analysis without a record is not.

---

## Template 3 · Surprise-Result Red Flags

**How to use.** Scan it the moment a result arrives, two minutes. Each flag on its own has an innocent explanation. A flag does not mean "the result is wrong." It means "check here first." Hit any one, go into Template 1, and the matching "first move" is where the interrogation starts. Hit three or more, treat the announcement sentence as a condemned prisoner first.

| # | Red flag | What it usually means | First move |
|---|---|---|---|
| 1 | The effect beats the odds you set beforehand yourself | Either you are about to get rich, or the scorer/data is sick, and the latter is far cheaper | Into Template 1, every item, no sampling |
| 2 | The control arm shows an anomaly in the same direction (the control also "won" where it should not) | The effect does not come from your treatment, it comes from shared data or a shared scoring chain | Check the links both arms share: problem set, parser, gold answers |
| 3 | The strong player dies on an easy task (a frontier-grade model gets grade-school problems wrong) | "'select' Isn't Broken": suspect the gold answer first, the world second | Pull the original text of the wrong answers, look for a numerical/format pattern |
| 4 | The wrong answers are highly regular (always k times, always off by a constant, always with a certain suffix) | Not a capability boundary, it is question ambiguity or a scorer parsing defect | Read the problem text word by word, look for two defensible readings |
| 5 | Wrong answers concentrate in a continuous id stretch / a single source batch | A data structure problem: same-template variants, sampling not shuffled | Cluster the problem text by template, re-estimate the effective sample size |
| 6 | The CI is abnormally narrow (relative to sample size and task noise) | Samples are correlated, the independence assumption is bankrupt, the CI is falsely confident | Count independent units, and write n and the number of independent units side by side, as in step 3 of Chapter 8, section 8.7 |
| 7 | Every metric improves at once, without exception | Real improvement rarely blooms everywhere; a shared-source error does | Find a pair of metrics that ought to trade off, and see whether it also "wins both" |
| 8 | Remove a small handful of samples and the effect vanishes or flips sign | The conclusion hangs on that handful | That handful gets its own interrogation (Template 1, questions 1 and 2) |
| 9 | The result confirms exactly the prediction you have already said in public | The desirability flag: the drive to check is at its lowest right now, prime ground for motivated collusion | Symmetry discipline, run the full set as for red flag 1 |
| 10 | You are already thinking about how to word the announcement | The trigger itself | Stop, write down the announcement sentence first, then into Template 1 |

**Self-check**:

- [ ] While scanning, did you find an "innocent explanation" for a flag and skip it? The innocent explanation goes into the record after the interrogation. It may not serve as an inspection waiver before it.
- [ ] Zero hits on the whole table and a mediocre result? Low risk, an L0 spot check (Chapter 12) is enough. Do not run the interrogation checklist as a ritual.
- [ ] Zero hits on the whole table but a major result? The stakes themselves are a variant of flag 9. Into Template 1.
- [ ] Nobody has hit red flag 9 in a long time? Most likely it is not that you have no desirable results. It is that you have not looked at yourself.
