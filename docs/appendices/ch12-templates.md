# Chapter 12 templates · Layered Verification Workflow Card + Independent-Channel Check Prompt Set + Verification Budget Sheet

> This appendix is the complete fillable version of the three tools in Chapter 12.
> The order of use is fixed. First assign the output a layer with Template 3. Then execute the checklist for that layer in Template 1. Every check task dispatched to AI uses a prompt from Template 2. The three independent channel disciplines (channel independence / the brief leaks no expected answer / three-value output) apply to all three layers.

---

## Template 1 · Layered Verification Workflow Card

Take the minimum check card first. It is the whole of L0 and the whole of the two-hour path. L1 and L2 below are the upgrades for when it is not enough.

> 1. **Where is this output going.** It stays on your desk, it enters someone else's decision, or it is load-bearing (a wrong answer hurts a person, money, or a decision, and is hard to undo).
> 2. **Sample 5 sources at random**, citations or numbers. For each, confirm two things. It exists, and it says what it is cited as saying.
> 3. **Ask another channel for the weakest point.** Open a fresh session or use another model, give it only the output, do not say which answer you hope for, and ask which claim is weakest and what evidence would overturn it.
> 4. **Accept only three results for each claim you check**, confirmed, falsified, or undecidable. Undecidable is not a pass.
> 5. **Write one line** saying what was checked and what was not. The line travels with the output.

**How to use.** The layer is decided by "cost of being wrong × probability of being wrong," not by how good the output looks, and prose plays no part in it. Cost is judged by the two questions of the triage rule in Start Here, how much a wrong answer hurts and whether you can undo it, and the destination helps you answer them. The scale is in Chapter 12, section 12.5. Probability is not estimated. L0's spot check answers it, and a hard defect moves the output up. The quantities for each layer (how many to sample, how long to budget) are starting defaults. Calibrate them to your field, write them into your own card, and do not change them on the spot after that. There is one scale only, L0 / L1 / L2, and time is a property of each layer. When the budget runs short, do not start a second set of tier names. Use Card 4 to write which steps of which layer you stepped back to.

### Layer quick-reference table

| Layer | Trigger | Scope of check | Time budget | Required item |
|---|---|---|---|---|
| L0 spot check | The first pass on any output. Output that stays on your desk (brainstorming, exploratory drafts, intermediate material), and output that enters someone else's decision but hurts little and can be undone, stops here | Sample | 15–30 minutes (a few pages, sources already listed; add numbering time for long documents) | A random sampling rule |
| L1 full verification | It enters someone else's decision, and a wrong answer hurts a lot or cannot be undone | Every citation + every number + the reasoning chain | Half a day–one day (mostly AI time) | The "claim → source" table filed |
| L2 adversarial recompute | Load-bearing, a single conclusion being wrong hurts a lot and is hard to undo (a selection that changes the data format or a public interface, funding, publication). The whole output goes through L1 first, and the named conclusions then go through L2 | The named load-bearing conclusions | One to several days / per conclusion | Independent re-derivation + red team (red team method in the Chapter 10 templates) |

### L0 checklist

- [ ] The preliminary step of the third-party report variant, not part of the card (only for output someone else sent that carries a verdict). Were the criteria written before the results or after? After, or none → treat it as an untested hypothesis.
- [ ] You cannot see the criteria file. Ask the sender for the criteria and their date. Not provided → treat the whole output as "criteria later than the results," a lead and not evidence, and write that into the step 5 line.
- [ ] Step 1, settle the destination, stays on your desk / enters someone else's decision / load-bearing. For the latter two, L1 or L2 follows L0.
- [ ] Step 2, sample 5 sources at random, citations or numbers. Two questions each. Does it exist? Does it really say what the output claims it says? Trace a number to its origin or to a dead end (a dead end is a hard defect). Number the citations and numbers first, then sample from the numbers. "Says" includes the basis and conditions (who measured it, under what conditions, on which version), and a number the other side measured on itself confirms at most "they say so."
- [ ] Sampling is decided by you or by a random number. Never let the generating side choose, and the verification channel does not choose either.
- [ ] Step 3, ask another channel for the weakest point, with Template 2d. The weakest claim it names also goes into step 4.
- [ ] Step 4, accept only three values for each claim you check, confirmed / falsified / undecidable. Undecidable ≠ pass.
- [ ] Step 5, write one line saying what was checked and what was not (Card 4).
- [ ] Escalation rule. Any hard defect found (fabricated citation / sourceless number) → the whole output moves up to L1.

### L1 checklist

- [ ] Extract the claim list (Template 2a) and group by type, citation / number / reasoning.
- [ ] Forward-check every citation (Template 2b) with three questions. Does it exist? Does it say so? Was it later overturned or retracted?
- [ ] Trace every number (Template 2c) back to its original source and check that the basis matches (comparison baseline, time window, units).
- [ ] Walk the reasoning chain link by link. Label each link's type (citation / calculation / "the author thinks"). List the "author thinks" links separately and hand them to a human ruling.
- [ ] When collating, a human goes through only two columns, every "undecidable" + every "falsified." Undecidable ≠ pass. Nothing turns green quietly.
- [ ] File it. The "claim → source" table is stored with the output, with the check date and channel noted.

### L2 checklist (for each named load-bearing conclusion)

- [ ] Independent re-derivation (Template 2e). Another channel gets only the raw materials and the question, not the conclusion, and derives from scratch.
- [ ] Compare. Converges → record as machine evidence. Does not converge → rule on each point of disagreement by hand, and each one either fixes the output or goes into the limitations.
- [ ] Recompute key numbers by another method, a different calculation path or a different data source.
- [ ] Red-team this conclusion (required; full method and prompts in Chapter 10 and its templates).
- [ ] File every ruling.

### Self-check (run once before and once after executing any layer)

- [ ] Was the layer assigned by destination, or by "how reliable it looks"? The latter is grading by prose.
- [ ] Was the sampling rule locked in first? Picking "the few that look suspicious" on the spot is not a spot check, it is a hunch.
- [ ] Did any check run through the channel that generated the output? If so it is void. Re-dispatch.
- [ ] Is the "undecidable" column empty? Either this output is unusually clean, or your verification channel is fudging. Check two items yourself.
- [ ] Did output that failed verification take the exception channel of "the author explained and it was let through"? What fails the mechanism does not merge, no exceptions.
- [ ] Was the check record filed? A check with no archive, three months later, equals a check never done.

**A filled-in example** (the situation is a fictional example, the object checked is real). A backend engineer has a week to decide whether to switch the service's JSON library from the standard library json to orjson, and a wrong switch means rolling back one release. The object checked is the orjson README (https://github.com/ijl/orjson , commit bd00937, 2026-10-07). It says dumps() is about 10 times as fast, loads() about 2 times, and calls itself the fastest Python JSON library.

1. **Destination.** Enters someone else's decision. A wrong answer means rolling back one release, which can be undone, so it is not load-bearing.
2. **Sample 5 sources at random.** First number the 18 performance and correctness claims in the README, then draw 5 with a random number. "dumps() about 10 times as fast" and "loads() about 2 times" match its own tables (11.1 to 13.6 times, 2.2 to 6 times). "342 test files": the same two directories in the current repository hold 354 files, which does not match. "twitter.json serialization 11.1 times as fast" and "canada.json deserialization 6 times as fast": the source is the table itself. All 5 share one basis, the author's own measurement, Python 3.11.10, x86-64-v4, orjson 3.10.11 (released 2024-11).
3. **Another channel.** A fresh session gets only a README excerpt and Template 2d. The weakest claim is "fastest," since the tables compare only against the standard library json. Overturning it would take putting other third-party libraries into the same benchmark.
4. **Three values.** The two summary claims, confirmed, meaning only "the author measured these in their own environment." The 342, undecidable. The two single-table numbers are tied to the author's environment, undecidable as stated. "Fastest," undecidable.
5. **One line.** "orjson README performance claims checked at L0. Sampled 5/18 claims. All sources are the author's own measurements on a 2024 version. Summaries match the tables, one file count does not match, 'fastest' has no comparison. Not checked, our service's load, our production Python version, the migration changes."

This card confirmed that "10 times as fast" really comes from the author's own tables and was not inflated in the retelling. It did not answer the question the decision needs, how much faster it is on your service after the switch. The cheapest check for that is to rerun the measurement once on your own load. The execution check reran it on another machine (arm64, orjson 3.13.0, median of 200 runs, one machine, one run). Serialization was 8 to 13 times as fast, canada.json deserialization 2.8 times, where the README says 6 times. The answer is not unique in two places. For a team whose rollback is expensive, setting step 1 to load-bearing is also defensible. Whether a single-table number is confirmed or undecidable depends on whether the sentence under check reads "the README says so" or "this is the number on the author's machine."

---

## Template 2 · Independent-Channel Check Prompt Set

**How to use.** The five prompts share three disciplines. ① The verification channel is separate from the generation channel (a different session / a different model / a person), sharing none of the context from generation; ② the brief gives only the claim, not its origin or the expectation; ③ output is always three-valued, confirmed / falsified / undecidable. Each prompt is a skeleton you can rewrite directly. Fill in your content at the [square brackets].

### 2a Claim extraction prompt

(The purpose of this step is to break the output into a list of independently checkable claims. It can be dispatched to any channel, but before the list goes to the verification channel you must strip the concluding tone yourself, see the Self-check.)

```text
Below is a document. Extract every "checkable claim" in it as a list,
one per line, labeled by type:

- Citation: claims a source exists and says something
- Number: gives a specific number and its meaning
- Reasoning: a conclusion derived from the claims above

Requirements:
1 Rewrite each claim in neutral wording, stripping the original's rhetoric, emphasis, and concluding tone;
  keep the qualifiers of basis (who measured it, under what conditions, which version), which are not rhetoric;
2 Note where the claim sits in the original (section / paragraph);
3 Do not judge whether a claim is true. Extract only.

Document:
[paste the full output]
```

### 2b Citation check brief (the core template that leaks no expected answer)

```text
You are the verifier. Below is a set of claims. Check each one independently.
I will not tell you which document they came from, and I will not tell you which ones I hope hold.

For each claim output:
1 Verdict (pick one of three): confirmed / falsified / undecidable
2 Basis: the source you actually found (it must open, or point to a specific
  location in a specific paper)
3 For citation claims, answer three questions: does the source exist? Does it really say
  what the claim says it says (check the original text, and watch for dropped qualifiers)? Was it
  later overturned, corrected, or retracted (check forward citations)? If the only source is
  the claimant's own measurement or statement, write "self-reported" in the basis, and say
  that it confirms only "they say so," not that it holds under other conditions
4 If "falsified" or "undecidable": where exactly the gap between the claim and the evidence lies

Forbidden: guessing the "expected answer" from the wording or ordering of the claims;
Forbidden: leaning phrasing on any "undecidable" item;
Forbidden: middle-state phrasings such as "basically correct" or "broadly credible."

Claim list:
1 [claim one]
2 [claim two]
```

### 2c Number-tracing brief

```text
You are the verifier. Below is a set of numerical claims. Trace each one to its source.
I will not tell you which document these numbers came from, and I will not tell you which
number matters to the conclusion.

For each number output:
1 The most original source you can reach (paper table / data file / official statistics),
  with the specific location
2 Basis check: the number's comparison baseline, time window, and units in the source,
  do they match how the claim uses it?
3 Verdict (pick one of three): confirmed / falsified (including "the number is right but the basis was swapped") /
  undecidable (traced to a dead end)

Numerical claim list:
1 [the number and its claimed meaning]
2 [...]
```

### 2d Reverse-question prompt (the lightweight version for L0)

```text
Below is a piece of research material. Your task is not to summarize it but to find its soft spots:

1 Which three claims in this material have the weakest evidence? Why?
2 Which number would you most like to see the source for?
3 If you could check only one claim, which one?
4 For the weakest claim you named, what evidence would overturn it?

No need to verify, only to point. No pleasantries, and no praising before criticizing.

Material:
[paste the output]
```

### 2e Independent re-derivation brief (for L2; the most leak-prone of the set, self-check word by word)

```text
Below is a batch of raw materials and one research question. Based on these materials
and only these materials, derive your own conclusion independently.

Research question: [the question itself, with no leaning wording]

Requirements:
1 Give your conclusion, and the complete reasoning chain from the materials to it;
2 For each link, note which part of which material it depends on;
3 Where the materials cannot support a judgment, say "insufficient material" explicitly,
  and do not fill in with common knowledge;
4 At the end, list separately: which two or three premises your conclusion depends on most, and
  how the conclusion changes if they are wrong.

Raw materials:
[raw materials only. No part of the original output, including its subheadings,
figure captions, and paragraph structure. Data files may carry a field description, fields only]
```

### Self-check (run before every dispatch, focused on leak checks)

- [ ] Does the brief contain words like "confirm," "verify our findings," "support"? Already leaked. Rewrite.
- [ ] Did you paste the full original output or a fragment to the verification channel (2b/2c/2e scenarios)? Context is a position. Re-dispatch.
- [ ] Does the ordering or wording of the claim list hint at which items are "important"? Shuffle the order and rewrite neutrally.
- [ ] Did the check and the generation use the same session? Void. Convenience is not a reason.
- [ ] Did the channel take it upon itself to turn three-value output into "agree / disagree" or a score? Send it back for a three-value redo.
- [ ] Did the re-derivation materials for 2e pick up structural residue of the original output (subheadings, figure captions, wording from the conclusion)? Reorganize the materials and dispatch again.
- [ ] Did the check report give conclusions without basis? A "confirmed" with no basis you can open is treated as "undecidable."

**A filled-in example** (data source `code/talk-audit`). The object is the numbers in Chapter 2, section 2.5 of this book, destination load-bearing, a public publication. L0 plus one 2e.

- 2c number tracing. Section 2.5 has 16 numbers. 5 drawn at random, all traced to repository files and recomputed to match. 40/100 (`results/final_labels.jsonl`), reference set 9/40 (`labels/reference.jsonl`), Fisher p about 0.02 (9/40 against 28/60, recomputed 0.0197), audit 14/20 (`runs/audit/score.txt`), strong model 30/60 (`results/strong_labels.jsonl`).
- 2d reverse question. The weakest claim a fresh session named is "between a quarter and two fifths." The derivation is not written, and the 50% listed earlier falls outside the range. From the book alone, undecidable. Chapter 2 later changed its wording after this check and now says the 50% is not an estimate.
- 2e independent re-derivation. Another session got only the raw label files and a field description, no conclusion, and derived about 33%, range 24% to 44%, consistent with "between a quarter and two fifths."
- One line. "2.5 checked at L0 plus one L2 independent re-derivation. 5/16 numbers sampled, all recomputed to match. The range conclusion is consistent with independent re-derivation, but the derivation is not in the text. Not checked, whether the labels themselves are right, no fresh human labeling this time."

---

## Template 3 · Verification Budget Sheet (fillable)

**How to use.** One page that assigns a layer, row by row, to the project's outputs for the next month. Fill it in and paste it into the project README or the team wiki. Half its job is setting discipline for yourself, and half is making "has this thing passed the layer it should have passed" a question anyone on the team can ask. Review it once a month. When an output's destination changes, its layer changes with it.

```text
# Verification budget sheet
Project: ____________   Owner: ____________   Date filled: ____________
Next review date: ____________

| Output | Destination* | Most likely error** | Layer | Verification channel*** | Escalation trigger | Last checked |
|---|---|---|---|---|---|---|
| ______ | ____ | ______ | L_ | ______ | ______ | ______ |
| ______ | ____ | ______ | L_ | ______ | ______ | ______ |
| ______ | ____ | ______ | L_ | ______ | ______ | ______ |

*   Three destinations (step 1 of the minimum check card): stays on your desk / enters someone else's decision / load-bearing.
    Destination sets the layer: desk → L0; someone else's decision, small hurt and undoable → L0, big hurt or no way back → L1;
    load-bearing → L1, with the one or two conclusions holding up the decision named L2 (scale in Chapter 12, section 12.5)
**  Use the Chapter 11 failure-mode census: which kind of error this type of output most often grows. It does not change the layer. It tells the checker what to watch first
*** Name the verification channel specifically (which model / which prompt path / which colleague),
    and it must be separate from the generating side

One scale only for the layer, L0 / L1 / L2. L0 is the first pass on every row (the minimum check card), and low-risk output stops there.
Time is a property of the layer, L0 15–30 minutes (add numbering time for long documents), L1 half a day to a day, L2 one to several days. When the budget runs short, use Card 4 to write which steps of which layer you stepped back to.

Table-wide escalation rules (locked in, no bargaining on the spot):
- A spot check finds a hard defect (fabricated citation / sourceless number) → the whole output moves up one layer
- The output's destination escalates (e.g. an internal draft gets cited in a decision document) → reassign the layer by the new destination
- A conclusion gets cited by a bigger decision → that conclusion is named L2 on its own
```

**Self-check** (after filling it in):

- [ ] Is the whole sheet L0? Either the project has no output where a wrong answer would hurt a lot or could not be undone, or you are exempting yourself from inspection.
- [ ] Is the whole sheet L2? You have handed back all the speed dividend AI gave you. Layering is pricing between holding the line and taking the speed. All L2 is a pricing failure, not rigor.
- [ ] Does the verification channel column just say "AI"? Be specific. Which model, which path, and whether it is the same one as the generating side. A channel not named specifically will, when the time comes, take the easy road and be the same one.
- [ ] Is the escalation trigger written as "depends"? That is not a rule. It is a backdoor left for your future self.
- [ ] Is any row's layer set because "it was good quality last time"? The layer follows destination and cost, not impressions.
- [ ] Is the next review date blank? A budget sheet with no review cadence is an out-of-date decoration three months later.

**A filled-in example** (fictional example). The scenario is the same as the example in Chapter 11, Template 1, switching the JSON serialization library, and a wrong switch means rolling back one release.

```text
| Output | Destination | Most likely error | Layer | Verification channel | Escalation trigger | Last checked |
|---|---|---|---|---|---|---|
| Agent summary of B's known issues and changelog | Stays on your desk | Invented issues that do not exist | L0 | Fresh session, same model | Cited in the selection memo → reassign by the new destination | ______ |
| Selection memo for the team | Enters someone else's decision | Numbers on a swapped basis, the official benchmark load differs from ours | L1 | Another model family checks citations, colleague C checks numbers | Spot check finds a hard defect → the whole output moves up one layer | ______ |
| The memo's claim "B is faster on our load too" | Enters someone else's decision | Measured only on the official benchmark load | L1 | Colleague C reruns the benchmark on a sample of production requests | Cited by a bigger decision (e.g. a company-wide library switch) → named L2 on its own | ______ |
```

There is no L2 in the sheet. A wrong switch costs one release rollback, which can be undone, so by step 1 of the card it is not load-bearing. The second row is L1 because this team's rollback means taking the service down and redeploying, which is no small hurt. If your rollback is a routine few-minute operation, the second row is L0. The answer is not unique. If the switch changed the on-disk data format so that the old version could not read it back, there would be no way back, and the third row would be named L2.

**Done when**: every row's layer can be justified in one sentence by its destination; every row at L1 or above names its verification channel, and it is not the one that generated the output; no escalation trigger says "depends."

---

## Card 4 · Downgrade note template (matches Chapter 12, section 12.6)

**How to use.** For when the budget runs short. If you completed a layer normally, the step 5 line of the card is enough. This card is only for downgrades. **Pre-write** this line in your project template first. Downgrades always happen on the busiest day, and on that day you will not have the mind to improvise the wording. You will skip it. The filled-in line travels with the conclusion and gets cited along with the numbers.

```text
[VERIFICATION LEVEL NOTE]
This conclusion is delivered at L__, budget ____ (ten minutes / half an hour / two hours), steps done ____. If there is no next round, say so here.

Checked:
- Criteria timestamp: ______ (before the results / after the results / no criteria / not provided by the sender, handled as after the results)
- Source spot check: ___ / ___ passed
- Number tracing: ______ (all / sampled ___ / not done)
- Independent channel reverse question: ______ (done, weakest claim is ___ / not done)

Not checked: ____________ (list the steps that were cut, as they are; "the rest omitted" is not allowed)

Reason: ____________ (the real constraint: exactly what the time / budget / permission ceiling is)
```

**The three floors when there is no next round** (when the interrogation killed the conclusion and there are no resources to rerun, follow each one):

1. **Report the numbers under the original criteria as is**, with the interrogation's output standing beside them, labeled "post-hoc." Killed in the interrogation does not mean deleted. Deleting is the fraud.
2. **Write "no next round" into the limitations, and be specific**. Not "limited by resources," but "the X this conclusion depends on has only ___ independent units, a confirmatory retest would need about ___ additional samples, and this project did not run it."
3. **Lower the claim strength to the tier the evidence can carry, not to zero.** Erring upward is writing an unconditional statement knowing the evidence falls short. Erring downward is being frightened into saying nothing. Both directions are dereliction.

**Self-check**:

- [ ] Does the "not checked" column say "the rest omitted"? That equals writing nothing. A downgrade without a record and a pretense of the full set look identical to a downstream reader.
- [ ] Did you cut by trimming a little from every layer? Wrong. Cut layers, not the order. Cut the later ones whole and keep the earliest in the order (the criteria timestamp). A gap in every line of defense = no defense on any line.
- [ ] Does the "reason" column say "this one is not important"? That is not a budget problem, it is a prioritization problem. Importance is set by destination and by whether it can be undone (Chapter 12, section 12.5). Prioritization problems are solved by delaying delivery, not by downgrading.
- [ ] With only ten minutes, did you only read it through? The only action then is checking the criteria timestamp. Reading through is the least profitable use of ten minutes, because what you read is precisely the other side's strongest face.
