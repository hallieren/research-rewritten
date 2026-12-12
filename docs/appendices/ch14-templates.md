# Chapter 14 templates · Process Self-Check Sheet + Dispatch Brief Template

> Prerequisite. You have read the Chapter 14 prose. Template 1 goes with 14.3/14.8 (the craft migration list and the "my process list" exercise), Template 2 goes with 14.5 (dispatch craft).

---

## Template 1 · Process Self-Check Sheet (fillable)

**How to use.** List the process steps you actually did last week (list them against your calendar, not from impression), label each one with the two sorting questions, work out the time distribution, and circle the first step you will dispatch this week. Refill it once a quarter. When the two sorting questions disagree, cheap ground truth decides, so a step without it is judgment. Meetings and communication time stay out of the denominator.

Examples 1 and 2 are a fictional example, the same scenario as the example in Chapter 13, template A, switching the JSON serialization library.

| # | Process step (verb first, down to the object) | Cheap ground truth? (yes / no) | How fast do errors show up (on the spot / at delivery / only downstream) | Transcription (depreciating) / judgment (appreciating) | Share of last week | Action (dispatch / keep / drill) |
|---|---|---|---|---|---|---|
| Example 1 | Write the adapter layer and unit tests for library B | Yes | On the spot | Transcription | 17% | Dispatch |
| Example 2 | Decide which kinds of payload the benchmark uses | No | Only downstream | Judgment | 3% | Keep + drill |
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |
| 11 | | | | | | |
| 12 | | | | | | |
| 13 | | | | | | |
| 14 | | | | | | |
| 15 | | | | | | |

**Three summary lines once it is filled in:**

- Total share of time on the depreciating side: ______%
- This week's first dispatch (the most time-consuming step on the depreciating side, go write Template 2): ____________
- Weakest item on the appreciating side (pick one of taste in questions / criteria design / dispatch craft / verification discipline / honest calibration): ____________

Once all three lines are filled in and the first dispatch has gone out, the sheet is done.

**Self-check**:

- [ ] Every step is specific down to "verb + object"; anything written at the grain of "did research" or "read the literature" gets split again;
- [ ] Time shares filled in against a calendar or a time log, not from impression, self-perception is not trustworthy;
- [ ] The "judgment" label has to pass a test. If you cannot say what counts as wrong for this step, do not label it judgment yet, it may be transcription you have not thought through;
- [ ] Any step labeled "mixed" must be split in two and refilled; "mixed" is the usual escape from sorting;
- [ ] Depreciating does not mean stop doing it. A depreciating step goes from "you do it by hand" to "you dispatch and accept," what disappears is the hand, not the responsibility;
- [ ] This sheet is a snapshot, not a verdict. The dividing line moves with the tools, and an expired list is as dangerous as an expired map.

---

## Template 2 · Dispatch Brief (task / context / boundaries / acceptance criteria, four columns, fillable)

**How to use.** Once it is written, run it through the "stranger executor test." Can an executor who has never met you and cannot ask you questions start work from this brief alone, and know what counts as delivered? If it does not pass, fix the brief before you dispatch.

```text
[TASK]
What to produce (verb first, one sentence):
Medium and format (file type / table structure / word or line count):
Deadline and priority:

[CONTEXT]
Background in one sentence (why this task exists, who the output is for):
Required reading list (files / links, and which one wins in a conflict):
Key terms and basis (in this task "X" is defined as ...):
Existing conclusions, or ones already overturned (if any, state the status):
☐ Confirmed before dispatch, the context pack is the current version
  (stale facts are the top source of rework, an agent does not refresh facts on its own)

[BOUNDARIES]
Not allowed. Inventing facts, citations, numbers. Anything uncertain gets marked "to verify"
Do not touch (what is outside the executor's remit this time, such as the wording of claim strength):
When information is missing. Come back with a list of "facts I need," no filling in from imagination
Explicitly out of scope:

[ACCEPTANCE CRITERIA]
Executable checks that the deliverable passes (a third party can run them):
1.
2.
3.
Rework conditions (any one of the following sends it back):
```

### Bad brief and good brief, side by side

(Fictional example, the same scenario as Examples 1 and 2 in Template 1.)

**Bad brief.**

```text
Try switching our JSON library to B and see whether it is really faster,
make it solid, and don't break production.
```

Item by item, what is wrong. "Try switching" defines no deliverable, a change to production code or only a switchable adapter layer. "Faster" has no basis. "Solid" and "don't break production" cannot be accepted against. Zero context, the executor does not know this is an evaluation, which interface wins, or what known problems B has. Zero boundaries, it can touch business code or edit the test samples until the comparison passes, and nobody will catch it. Whatever comes back, good or bad, you have no acceptance standard, and the rework rate is left to chance.

**Good brief.**

```text
[TASK] Add a serialization adapter layer for library B to the service and deliver one PR, adapter/json_b.py
and its unit tests, with an interface identical to adapter/json_a.py. By 18:00 today.

[CONTEXT] Purpose. Evaluate whether to switch the JSON library from A to B. This PR only builds a switchable adapter layer
and does not switch production. Required reading. adapter/json_a.py (its interface wins), and the 10,000 production
response samples under tests/golden/ (anonymized). Basis. "Identical" means byte-for-byte identical output, including
field order, float format and null handling. Known risk. B's issue tracker has an open issue on Decimal precision,
not yet confirmed to affect us.
[ ] Confirmed before dispatch. The golden samples are this week's export.

[BOUNDARIES]
Do not change any file outside adapter/. Check. The CI diff check allows changes only in adapter/ and
tests/adapter/, run automatically by CI and visible on the PR page.
Do not change the samples under tests/golden/ or the comparison script. Check. Same as above, and I read the diff list in review.
Do not special-case individual samples in the adapter layer to make tests pass. Check. In review I search for
sample IDs and hard-coded strings.
If B does not support a type, do not write your own conversion around it. Come back with a list.

[ACCEPTANCE CRITERIA]
1. Everything in tests/adapter/ passes;
2. The golden comparison script runs on all 10,000 samples, the count of byte-identical outputs from B and A = 10000,
   and any mismatch is listed with its ID and diff;
3. The CI diff check passes.
Rework conditions. Any change outside adapter/, or a mismatch that is not listed.
```

Every prohibition has a way to check it and a person who checks. Not unique here, the sample size and the deadline depend on your team.

**Brief self-check**:

- [ ] The stranger executor test passes. Someone who cannot ask you questions can start from it and knows what counts as delivered;
- [ ] The context pack has been updated to the current version (the rework lesson from this book's own case, a writing agent read an old version of the facts doc and three passages came back for redoing);
- [ ] The acceptance criteria can be run by a third party, with no criteria of the "write it better" or "go a bit deeper" kind;
- [ ] For a verification task, the brief leaks no expected answer and gives only the claim to be checked (the channel discipline in Chapter 12);
- [ ] Every prohibition has a way to check it and a person who checks, and a prohibition without them is only a sentence (the second example in 14.5);
- [ ] The boundaries column carries "come back with a list when facts are missing," giving the executor a way out other than imagination, the cheapest gate there is against hallucination.
