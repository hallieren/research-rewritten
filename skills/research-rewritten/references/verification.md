**Load this reference when:** you are asked to check, accept, or trust any AI-heavy output, the verification budget is short, or a judge or scorer model is in play.
Source: chapter 12 (docs/chapters/ch12.md, docs/appendices/ch12-templates.md; the card also in docs/chapters/ch00-start-here.md)

## The minimum check card

Take this card first. It is the whole two-hour path, and it is L0. The wording is the book's, verbatim; the fillable form is `templates/minimum-check-card.md`.

> 1. **Where is this output going.** It stays on your desk, it enters someone else's decision, or it is load-bearing (a wrong answer hurts a person, money, or a decision, and is hard to undo).
> 2. **Sample 5 sources at random**, citations or numbers. For each, confirm two things. It exists, and it says what it is cited as saying.
> 3. **Ask another channel for the weakest point.** Open a fresh session or use another model, give it only the output, do not say which answer you hope for, and ask which claim is weakest and what evidence would overturn it.
> 4. **Accept only three results for each claim you check**, confirmed, falsified, or undecidable. Undecidable is not a pass.
> 5. **Write one line** saying what was checked and what was not. The line travels with the output.

L1 and L2 are the upgrades for when it is not enough. Output where a wrong answer hurts a lot or cannot be undone moves up to L1, and a load-bearing conclusion is named L2 on top of that. There is one scale only, L0 / L1 / L2, and time is an attribute of each layer.

## Contents

1. The minimum check card (above)
2. Rules
3. Procedure: assign the layer
4. Procedure: L0 spot check
5. Procedure: L1 full verification
6. Procedure: L2 adversarial recompute
7. Procedure: the downgrade ladder
8. Procedure: the verification budget sheet
9. Decision and vocabulary
10. Self-check
11. Templates and briefs

## Rules

Grade by mechanism, never by prose. Break "trustworthy" into three questions that each ask "can you" and none that asks about conscience.

| Property | The question | Fail condition |
|---|---|---|
| Traceable | Can you point to the source of any claim within three minutes (illustrative): which paper, which dataset, which experiment? | A claim whose source you cannot point to is treated as having none |
| Reproducible | Can a different person or a different model take the same raw materials, walk the path again, and reach the same conclusion? Is the path on record? | No path on record |
| Checkable | Was the criterion for right or wrong locked before the output existed? Does the criteria timestamp precede the result? | `criteria timestamp: after results` or `none` |

The independent channel principle (rule). The channel that produces a conclusion cannot be its own judge. Verification runs through an independent channel that shares no context and knows no expectations. Three disciplines follow. All three apply at every layer, and to human reviewers as well:

1. Channel independence. Verify in another session, on another model, or with a person. Whatever it is, it is not the context that generated the output. Context is a position.
2. The brief leaks no expected answer. The task sheet holds only the claim to be checked, not where it came from and not whether you want it to hold or fall. Wording test: "please confirm X" has stuffed the answer into the question; "please rule on the evidence status of X" has not.
3. Three-value output. confirmed / falsified / undecidable and nothing else (rule). "Basically correct" and "broadly credible" are leaked expectations coming back around. Undecidable does not equal pass (rule).

Four forces make a same-session check worthless, and they push the same way at once:

| Force | What it does to the check |
|---|---|
| The model talks along with the asker | Asked with a lean, it answers along the lean |
| The model prefers its own earlier output | Measured self-preference when a model judges between its own text and someone else's |
| The same context yields no new water | The session already holds the retrieval results that propped up the claim in the first place |
| The asker's own motive | You hoped to be confirmed. Motivated collusion has no tool fix, only a channel that does not share the motive |

Lineage question (rule). Two channels in appearance can be one lineage underneath: evaluation code cross-reviewed by agents of the same family, a judge distilled from the model being judged. Ask one sentence: how much lineage does the judge share with the generator, the same model, the same family, distilled from whom? What you cannot state, treat as the same channel.

The judge is an instrument (rule). Any model used for scoring is calibrated before it produces numbers. Let it rule blind on a batch of human-labeled samples. Read its disagreement rate layered by cost of error. On the class where an error costs the most, it may only report up, never release.

Three lessons from code review, six lines:

1. Unfamiliar output is trusted through mechanism, not goodwill. Traceable is "origin on record", reproducible is "check out and rerun", checkable is "tests first".
2. The right question is not "can this output be trusted" but "how dense is my net of mechanisms". Verification infrastructure sets the radius of trust.
3. Mechanical checks go to the machine (citation existence, number and figure consistency, uniform units and basis). People look only where the machine cannot: does this chain of evidence bear weight, was that convenient slice declared beforehand.
4. Where it breaks: a red CI is red, but an "undecidable" has no color and gets waved through as green. Discipline 3 and the escalation rule plug that hole.
5. What fails the mechanism does not merge, and there is no exception channel. "The author thinks it is fine" is not a pass.
6. Where it breaks: code has a permission system that welds generation apart from verification; research has only institutions. See `references/habits-and-dispatch.md`.

"No time to verify" and "no time to finish this" are the same sentence (rule). Priority disguised as constraint ("this one is not important, a spot check will do", while it goes into the decision chain) is solved by delaying delivery, not by the downgrade ladder.

The verifier errs too. "Confirmed" means the evidence found at this moment supports it, not a permanent verdict. Spot checks plus filing are enough. No infinite regress.

Criteria depreciate. A criterion is a snapshot. Rising capability exhausts its discriminating power, and corpus contamination voids "the questions have not been seen". A project that runs once locks the criteria until the run ends. A project that runs for months gives the criteria a review date and folds it into the map cadence in `references/honest-map.md`.

## Procedure: assign the layer

Assign the layer first, then do the work. Two questions start it.

1. Where is this output going? It stays on your desk, enters someone else's decision, or is load-bearing (the three destinations of step 1 of the card). The farther it goes, the larger the blast radius of an error.
2. Which kind of error is it most likely to hide? Citation-heavy output hides fabricated citations, statistical conclusions hide spurious significance, synthetic answers hide the average face. Take the class from the census in `references/failure-modes.md`.

The layer is set by the two questions of the triage rule, how much a wrong answer hurts and whether it can be undone (rule). The destination helps answer them.

- Stays on your desk: small hurt, undoable. L0 is where you stop.
- Enters someone else's decision: ask the two questions again. Small hurt and undoable, it is still L0 and stops there, saying so in the step 5 line. Big hurt or no way back, one of the two, it gets L1.
- Load-bearing means both. The whole output gets L1, and the one or two conclusions holding up the decision are named L2.

"Can it be undone" depends on what taking it back costs. A routine rollback of one release or one correction email: undoable. A changed on-disk data format, money paid, a publication being cited: no way back. "How much it hurts" has no universal scale; the team sets it once, then uses it, and does not change it on the spot. Example: switching a dependency library is L0 if rollback is a routine few-minute operation, L1 if rollback means downtime or chasing data.

The second question does not change the layer. It says which kind of error to watch first when sampling and checking. Probability of being wrong is not estimated; L0's spot check answers it, and a hard defect moves the output up.

State it: `acceptance layer: L<n> (destination: <...>; likely error class: <...>)`. The layer follows hurt and undo. It never follows how reliable the output looks, and never "it was good quality last time".

| | L0 spot check | L1 full verification | L2 adversarial recompute |
|---|---|---|---|
| Trigger | The first pass on any output. Low-risk output stops here: brainstorming, exploratory drafts, intermediate material only you will see | It enters someone else's decision (someone will spend money, commit people, or draw conclusions on it), and a wrong answer hurts a lot or cannot be undone | A single conclusion being wrong hurts a lot and is hard to undo: an architecture choice that changes the data format or a public interface, funding, public release |
| Budget | 15 to 30 minutes for a few pages with sources already listed; add numbering time for long documents (illustrative) | Half a day to a day, mostly machine time (illustrative) | One to several days per named conclusion (illustrative) |
| Actions | The five steps of the minimum check card: settle the destination, sample 5 sources at random, one reverse question, take results in three values, write one line | Forward-check every citation, trace every number, walk the reasoning chain link by link, file the claim-to-source table | Independent re-derivation, recompute by another method, red team |
| Escalation and close-out | One hard defect found: the whole output moves up to L1 | Undecidable may not quietly turn green | Every unresolved disagreement gets a human ruling |

Every quantity above is a starting default. Calibrate it to your field once, write it into your card, and do not change it on the spot.

## Procedure: L0 spot check

L0 is the first pass on any output, and it is the minimum check card. Low-risk output stops here; output headed for the decision chain uses it as a scout. Fifteen to thirty minutes assumes an output a few pages long with its sources already listed; on a long document, numbering the sources takes extra time (one reader walk-through of a README over a thousand lines was estimated at fifty to seventy minutes). Walk the five steps in order; steps 2 and 3 are dispatched through an independent channel.

1. Where is this output going. Answer the destination before you start: it stays on your desk, it enters someone else's decision, or it is load-bearing. If it stays on your desk, L0 is where you stop. For the other two, L1 or L2 follows L0. Misreading: deciding by how reliable the output looks.
2. Sample 5 sources at random (illustrative), citations or numbers. Two questions each: does it exist, does it really say what the output claims? "Says" includes the basis and conditions: who measured it, under what conditions, on which version. An accurate source does not mean it applies to the user. A number the other side measured on itself confirms at most "they say so". For a selection claim, the cheapest check is often to rerun the measurement once on the user's own load. For a number, trace it to its source or to a dead end; a dead end is a hard defect. Number the citations and numbers in the output first, then draw from the numbers with `python scripts/leak_check.py sample`. Neither the generating side nor the checking channel picks the sample (rule). Output entering the decision chain may sample more, set before the draw. Misreading: checking the few that look suspicious.
3. One reverse question through the independent channel, without saying which answer you hope for, asking the card's question: which claim is weakest, and what evidence would overturn it (`briefs/reverse-question.md`). Misreading: going back to the generating session and asking "are you sure".
4. Accept only three results for each claim checked: confirmed, falsified, or undecidable. The three values go to the items sampled in step 2 plus the weakest claim named in step 3; one not checked is undecidable. Misreading: filing undecidable under pass.
5. Write one line saying what was checked and what was not; the line travels with the output. Write it when the output passes too, because the reader uses it to know which layer this output passed.

One question comes before the five steps, asked only of output that carries a verdict: were the criteria written before the results were seen, or after? "After" or "there are none" makes the output an untested hypothesis, and no amount of clean checking afterward changes that.

Third-party report variant. When you accept a report someone else sent, you usually cannot see the criteria file. Ask the sender for the criteria and their date. If you get them, apply the question above. If you do not, treat the whole output as "criteria later than the results", a lead and not evidence. Run the five steps anyway, and say in the final line that the criteria were not seen and the output was handled as criteria later than the results.

Escalation rule (rule): one hard defect, a fabricated citation or a sourceless number, moves the whole output to L1. One defective unit in the sample means this production line does not deserve sampling. Say so in the report: `escalated: yes`.

Dispatch note: step 2 and step 3 can both be handed to AI, through an independent channel only. The brief carries the claims only, stripped of rhetoric and concluding tone. Which items get sampled is decided by you or by a random number, never by the channel doing the check.

## Procedure: L1 full verification

Four items. What L1 adds over L0 is "full" and "filed".

1. Extract the claim list and group by type: citation / number / reasoning. Strip the concluding tone before the list leaves your desk.
2. Forward-check every citation with three questions: does it exist, does it say so, was it later overturned or retracted. The third question is the easiest to skip and the last one that should be.
3. Trace every number to its original source and check the basis item by item: comparison baseline, time window, units. "The number is right but the basis was swapped" is falsified.
4. Walk the reasoning chain link by link. Type each link: citation / calculation / "author thinks". List the "author thinks" links separately and hand them to a human ruling.
5. File the claim-to-source table with the output, with check date and channel. This table is the physical form of the traceable property.

Dispatch note: split into mechanical subtasks and batch them, citation checks through one channel, number tracing through another, and neither brief carries the other's conclusions. When collating, the human reads only two columns: every undecidable and every falsified. Nothing turns green quietly. Neither L0 nor L1 requires that you can rerun the output; both run with the report alone in hand.

## Procedure: L2 adversarial recompute

Spend it only on the named load-bearing conclusions, one or two per output (illustrative). Three items per conclusion.

1. Independent re-derivation. Another channel gets only the raw materials and the question, never the conclusion, and derives from scratch. Converges: record as machine evidence. Does not converge: rule on each point of disagreement by hand; each one either fixes the output or goes into the limitations.
2. Recompute key numbers by another method: a different calculation path or a different data source.
3. Red team this conclusion. In L2 the red team is mandatory (rule). Method in `references/red-team.md`.
4. File every ruling.

Dispatch note: the re-derivation brief is the easiest in the whole process to leak. No residue of the original conclusion, its wording, its structure, or its subheadings may appear in it. Reorganize the raw materials; never clip the first half of the output. Run `python scripts/leak_check.py brief briefs/rederive.md --original <the output>` before dispatch. With no raw materials, write `L2: not possible (no raw materials); the four attack surfaces used as the acceptance checklist instead`.

## Procedure: the downgrade ladder

No second scale starts here (rule). A short budget means stepping back to certain steps of a certain layer: output that should get L1 or L2 and cannot afford it steps back to L0 first, and if even L0 is out of reach, cut inside L0. Cut whole, never the order (rule). Doing half of every layer (three sources instead of five, a re-derivation stopped halfway) leaves a gap in every line of defense, and a gap stops as much as an open door. Keep the earliest line in the order and cut the later ones whole, because a criterion patched in afterward contaminates every downstream conclusion, while two fewer citations sampled loses only two citations' worth of information.

| Time budget (illustrative) | Step back to | What it produces |
|---|---|---|
| Ten minutes | The one question before the five steps of L0: check the criteria timestamp. Nothing else. "After" or "none" means the conclusion is an untested hypothesis and is treated as one. If the criteria file cannot be had, handle it as the third-party report variant | "Is this something that can be tested at all", not "trust / do not trust" |
| Half an hour | That question, plus step 2 and step 3 of L0: five citations sampled for existence and paraphrase fidelity, and one reverse question through an independent channel. The number tracing in step 2 is cut whole; a half-done trace is worse than none, because you will remember "I checked the numbers" and forget you checked one | A scout report |
| Two hours | All of L0, then dispatch L1: assign layers in the first ten minutes (illustrative), send L0 out as a scout, then extract the claim list and dispatch L1's citation checks and number tracing. This is not a downgrade | An evidence status, not an impression score |

No next round is a separate case and has nothing to do with time: the results are out, the interrogation killed them or left them ugly, and there are no resources to rerun. The honest floor is three items (rule), and what they deliver is an honestly priced output:

1. Report the numbers under the original criteria as is. The interrogation's output stands beside them, labeled post-hoc. Killed in the interrogation does not mean deleted. Deleting is the fraud.
2. Write "no next round" into the limitations, specifically. Not "limited by resources". Write: "the X this conclusion depends on has only <k> independent units, a confirmatory retest would need about <n> additional samples, and this project did not run it." A reader can price the conclusion from that. A vague disclaimer gives them nothing.
3. Lower the claim strength to the tier the evidence can carry, not to zero. Erring upward is an unconditional statement written knowing the evidence falls short. Erring downward is being frightened into saying nothing. Both are dereliction.

A downgrade leaves a record (rule): write on the deliverable which steps of which layer you stepped back to. It is the line from step 5 of the minimum check card, for example "delivered at L0, half-hour budget, criteria timestamp verified, citation spot check 5/40 passed, numbers not traced". The note travels with the conclusion and gets cited along with the numbers. Pre-write it in the project template; downgrades happen on the busiest day, and on that day you will skip the wording.

```
[VERIFICATION LEVEL NOTE]
This conclusion is delivered at L__, budget ____ (ten minutes / half an hour / two hours), steps done ____. If there is no next round, say so here.
Checked:
- criteria timestamp: before results | after results | none (not provided by the sender: handled as after results, and said so)
- source spot check: ___ / ___ passed
- number tracing: all | sampled ___ | not done
- independent channel reverse question: done, weakest claim is ___ | not done
Not checked: <the cut steps listed as they are; "the rest omitted" is not allowed>
Reason: <the real constraint: the exact time, budget, or permission ceiling>
```

A downgrade without a record and a pretense of the full set look identical to a downstream reader. A labeled "L0 spot check passed" the reader knows how to use; an unlabeled conclusion the careful reader discounts at the worst case and the careless reader takes at full marks.

## Procedure: the verification budget sheet

Fill one page for the project's outputs of the next month (illustrative), one row per output, and post it where "has this thing passed the layer it should have passed" becomes a question anyone can ask.

1. List the outputs: reviews, analysis reports, charts, code, memos.
2. Two questions per row: where is it going (fill L0 / L1 / L2 by the mapping in "assign the layer" above), and which kind of error is it most likely to hide (written in the same row, so the checker knows what to watch first; it does not change the layer).
3. Lock the escalation rules (rule): a spot check finds a hard defect, the whole output moves up one layer; the destination escalates (an internal draft gets cited in a decision document), reassign by the new destination; a conclusion gets cited by a bigger decision, that conclusion is named L2 on its own.
4. Name the channel for L1 and above: which model, which prompt path, which colleague. A channel written as "AI" will take the easy road and be the generating side.
5. Set the next review date. Review monthly (illustrative). When a destination changes, the layer changes with it.
6. Pre-write one downgrade note per layer.

Track verdicts in a verification ledger: `python scripts/ledger.py record <ledger> --amount 1 --meta claim=<id> verdict=<value> channel=<name>` with `--unit checks`, so the pass rate is read from the ledger and never estimated.

## Decision and vocabulary

| Slot | Allowed values |
|---|---|
| Verification verdict | confirmed / falsified / undecidable; a "confirmed" with no basis you can open is undecidable; agree / disagree and scores are sent back |
| Layer | L0 / L1 / L2. One scale; a short budget is written as the layer, the time budget, and the steps done |
| Link type in a reasoning chain | citation / calculation / "author thinks" |
| Hard defect | fabricated citation / sourceless number |

Sentinel lines on every check result, verbatim:

```
verification channel: SAME-CHANNEL (void) | separate session, <model or person>, brief: briefs/<file>, leak_check: clean
criteria timestamp: before results | after results | none
ruling (fit for <destination>): <draft value> | signed by: UNSIGNED
```

Two canonical closing sentences. Spot check failed: "Spot check failed. Not recommended as a basis for today's decision. Returned for further verification." Spot check clean: "Citation and number spot checks passed. Full verification out tonight. <N> load-bearing conclusions need independent re-derivation; final ruling by <time>."

## Self-check

- [ ] Did you assign the layer by how reliable the output looks? That is grading by prose. Reassign by the two triage questions, with the destination helping.
- [ ] Did you pick "the few that look suspicious" on the spot? That is a hunch, not a spot check. Lock the sampling rule first and draw with the script.
- [ ] Did any check run through the channel that generated the output? Void. Re-dispatch with a `briefs/` file as the only payload.
- [ ] Can you state the judge's lineage? If not, it is the same channel.
- [ ] Is the undecidable column empty? Either the output is unusually clean or the channel is fudging. Check two items yourself.
- [ ] Did a failed output pass through "the author explained it and it was let through"? No exception channel. It goes back for rework.
- [ ] Did you trim a little from every layer? Cut whole and keep the earliest in the order. The criteria timestamp survives every cut.
- [ ] Did you accept a third-party report without asking for the criteria and their date? Ask. Not provided means a lead, not evidence, and the final line says so.
- [ ] Does the reason column say "this one is not important" while the output enters the decision chain? Prioritization problem. Delay delivery.
- [ ] Is the check record filed? A check with no archive equals a check never done.

## Templates and briefs

- `templates/minimum-check-card.md`: the five steps verbatim, the question before them, the one line; the whole of L0.
- `templates/verification-workflow-card.md`: the layer table, the L0 / L1 / L2 checklists, the acceptance output block, the claim-to-source table.
- `templates/verification-budget-sheet.md`: the one-page sheet with locked escalation rules.
- `templates/downgrade-note.md`: the note above plus the three floors.
- `briefs/verify-citations.md`: claim extraction and the citation check, three questions per citation.
- `briefs/trace-numbers.md`: number tracing with the basis check.
- `briefs/reverse-question.md`: the L0 reverse question.
- `briefs/rederive.md`: the L2 re-derivation brief, raw materials only; run `leak_check.py brief --original` first.
- `scripts/leak_check.py`: `brief` for expectation leaks and residue, `report` for three-value verdicts and sentinel lines, `sample` for the seeded citation draw.
- `scripts/ledger.py`: as the verification ledger, `--unit checks`, one line per verdict.
