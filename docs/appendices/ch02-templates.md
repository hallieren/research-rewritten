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
| The holdout set | How many, where it sits, can the agent read it | 25 talks, the agent editing the instructions gets neither their IDs nor their labels |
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
