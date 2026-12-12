# Loop brief

**How to use.** The human fills it in before the run and hands it to the agent. A cell that cannot be filled means this problem cannot go to the loop yet. Two preconditions come first: one try is cheap and can be started over, and right or wrong is settled by a check, not by the agent's word. The check, the holdout set, the editable surface, the prohibitions, the budget, the stop condition, and the acceptance threshold are the human's; the agent does the trying in between. Every prohibition needs a way to check it and a person who checks, or it is only a sentence (rule).

```text
STATUS: DRAFT, not for the decision chain
# Loop brief   Project: ____________   Date: ____________

| Field | You fill in |
|---|---|
| Goal | One sentence, which number should get better: ____________ |
| Check | One command or one sample with answers: ____________ |
| Is the check itself reliable | How far two measurements of the same thing differ: ____________ |
| Editable surface | Which one file may be edited: ____________ |
| What is frozen | The check, the sample answers, the output format: ____________ |
| The holdout set | How many, where it sits, can the agent read it: ____________ |
| Prohibitions | What is not allowed, item by item; for each, how it is checked and who checks: ____________ |
| Budget | Maximum number of rounds: ____ |
| Keep or revert | What counts as better: ____________ |
| Stop condition | Stop at what number, stop after how many reverts in a row: ____________ |
| The acceptance threshold | What the holdout set has to clear to count: ____________ |
| Who reads the log | A person, reading the raw output: ____________ |

criteria timestamp: before results | after results | none
answers when wrong: NOBODY | <person's name>
Signature: ____________ (must be a human)
```

### Self-check
- [ ] Acceptance threshold written after any result was seen? Then the result is exploratory. Write it down before the run.
- [ ] Holdout set kept apart only by telling the agent not to look? Telling does not count. Put it where it cannot be read.
- [ ] Prohibitions missing "do not change the check itself"? Add it, with the way to check it and the person who checks.
- [ ] No budget or stop condition locked before the run? A loop that runs until you are satisfied is the same thing as picking your data. Lock both.
- [ ] A cell left empty? This problem cannot go to the loop yet. Fill it or take the full path.

Filled in → goes to: templates/run-log.md
