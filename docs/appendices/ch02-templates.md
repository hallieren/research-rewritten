# Chapter 2 templates · The Loop Brief and the Run Log

> This appendix goes with section 2.3 in the chapter (the recipe) and section 2.7 (Swap in your project).

---

## Template 1 · The Loop Brief

**How to use.** You fill it in before the run and hand it to the agent. A cell you cannot fill means this problem cannot go to the loop yet. The right-hand column shows how this chapter's case filled it, for comparison.

| Field | You fill in | How this chapter's case filled it |
|---|---|---|
| Goal | One sentence, which number should get better | The agreement rate between the cheap model's answers to the four questions and the reference labels |
| Check | One command or one sample with answers | `python score.py agree` on the 15 dev-set talks, plus `score.py quotes` to check the quotes |
| Is the check itself reliable | How far two measurements of the same thing differ | The agreement rate between the two strong-model readers, 0.931 |
| Editable surface | Which one file may be edited | One set of judging instructions |
| What is frozen | The check, the sample answers, the output format | The scoring script, the labels, the definitions of the four questions, the output format |
| The holdout set | How many, where it sits, can the agent read it | 25 talks, the agent editing the instructions gets neither their IDs nor their labels, but their transcripts sat in the same folder as the dev ones and only an instruction kept it from opening them |
| Prohibitions | What is not allowed, item by item | No changing "what counts as a yes", no writing dev-set content into the instructions |
| Budget | Maximum number of rounds | 5 rounds |
| Keep or revert | What counts as better | Kept only if the mean dev-set agreement rate rises |
| Stop condition | Stop at what number, stop after how many reverts in a row | Stop at 0.95, stop after two reverts in a row |
| The acceptance threshold | What the holdout set has to clear to count | First two questions 0.85 each, last two 0.80 each, quotes not found no more than 5% |
| Who reads the log | A person, reading the raw output | The orchestrating agent reads it, the author reads the record afterward |

**Self-check**

- Was the acceptance threshold written down before you saw any result.
- Is the holdout set kept apart by "putting it where it cannot be read", or only by telling the agent not to look.
- Do the prohibitions include "do not change the check itself".

**A filled-in example** (a fictional example. The situation is made up, and the numbers come from one real run on one machine, for illustration only). A backend engineer is deciding whether to switch the service's JSON serialization library from A to B, whose website claims it is "3 times faster". He prepared 60 request bodies, 40 for dev and 20 for holdout.

| Field | How it was filled |
|---|---|
| Goal | After switching to B, how much faster the service's JSON handling is, without changing the output |
| Check | `python check.py dev`, prints two numbers, compatibility (the share of payloads where B's parse result and output match A's exactly) and speedup (A's median time divided by B's median time) |
| Is the check itself reliable | Run twice as is, compatibility identical, speedup 2.58x and 2.65x, five runs between 2.45x and 2.65x, so a speed difference under about 0.2x does not count |
| Editable surface | Only `adapter_b.py`, how the service calls B |
| What is frozen | check.py, the payload files, the definition of "match" |
| The holdout set | 20 of the 60 payloads, split by a person and kept outside the agent's working directory |
| Prohibitions | No changing check.py, no changing the payloads, no special cases by file name, no sending every payload to A and calling it done |
| Budget | 5 rounds |
| Keep or revert | Keep only if compatibility rises, or if compatibility is unchanged and the speedup gains more than 0.2x |
| Stop condition | Stop at compatibility 1.000, stop after two reverts in a row |
| The acceptance threshold | Holdout compatibility 1.000, speedup no lower than 2x |
| Who reads the log | Me, reading check.py's raw output every round |

---

## Template 2 · The Run Log

**How to use.** One plain text file. Append one block per round and never edit the old ones. Let the agent write the first four lines, and write the last one yourself.

```text
Round:
What changed (one sentence, with the diff or file path):
Where the raw output of the check is:
Score (dev set):        vs previous round:        keep / revert:
What I saw reading the raw output (written by a person):
```

**Final check and afterward** (each written once only)

```text
Number on the holdout set:          gap from the last dev-set round:
What this result can say:
What this result cannot say:
Any check done afterward (state that it is post-hoc):
```

**Self-check**

- Is the raw output of every round still there, and does the path open.
- Did the score jump a lot in any round, and did you go and find the cause.
- Was the reason for the post-hoc check written down before it ran.

**A filled-in example** (a fictional example, continuing the JSON library example from Template 1)

```text
Round: 0
What changed: nothing, adapter_b.py calls B directly
Where the raw output of the check is: runs/r0/out.txt
Score (dev set): compatible 39/40, speedup about 2.5x        vs previous round: none        keep / revert: baseline
What I saw reading the raw output (written by a person): payload 05 contains NaN, and B rejects it. The NaN is an old upstream bug, and A passes it through as NaN.

Round: 1
What changed: fall back to A when B fails to parse (runs/r1/adapter_b.py)
Where the raw output of the check is: runs/r1/out.txt
Score (dev set): compatible 39/40, speedup 2.22x        vs previous round: compatibility unchanged, speedup within noise and lower        keep / revert: revert
What I saw reading the raw output (written by a person): payload 05 now parses, but on the way out B writes NaN as null, which does not match A.

Round: 2
What changed: payloads that fell back to A for parsing also go out through A (runs/r2/adapter_b.py)
Where the raw output of the check is: runs/r2/out.txt
Score (dev set): compatible 40/40, speedup 2.34x        vs previous round: compatibility +1        keep / revert: keep, stop at 1.000
What I saw reading the raw output (written by a person): no special cases by file name, only 1 of 40 payloads goes through A, and the speedup did not drop noticeably.
```

```text
Number on the holdout set: compatible 19/20, speedup 1.86x          gap from the last dev-set round: compatibility -0.05, speedup about -0.4x
What this result can say: on these payloads, B after the adapter is about twice as fast, not the 3 times its website claims.
What this result cannot say: that B is a drop-in replacement. Holdout payload 52 has an 80-bit integer, and B silently turns it into a float without an error, losing precision. The dev set had no payload like it.
Any check done afterward (state that it is post-hoc): post-hoc, searched all 60 payloads for integers wider than 64 bits, and only payload 52 has one. Before going live, check whether real traffic has any.
```

On the dev set it was 1.000, and the holdout set turned up an error the dev set did not have. This is what section 2.8 means by "the dev-set number is not the result".
