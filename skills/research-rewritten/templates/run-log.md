# Run log

**How to use.** One plain text file. Append one block per round and never edit the old ones. The agent writes the first four lines of each block; the last line is written by a person, after reading the raw output and not the summary the agent wrote. When the score jumps a lot, find out first whether the loop found a loophole. The holdout set is run once, at the end, and only when the human says start. The human writes what the result can and cannot say; the agent does not write the conclusion.

```text
# Run log   Loop brief: ____________   Started: ____________

Round:
What changed (one sentence, with the diff or file path):
Where the raw output of the check is:
Score (dev set):        vs previous round:        keep / revert:
What I saw reading the raw output (written by a person):
```

Final check and afterward (each written once only):

```text
Number on the holdout set:          gap from the last dev-set round:
Repeated before counting it as a win (how many runs, how far they differ):
What this result can say:
What this result cannot say:
Any check done afterward (state that it is post-hoc):

criteria timestamp: before results | after results | none
answers when wrong: NOBODY | <person's name>
Signature: ____________ (must be a human)
```

### Self-check
- [ ] Raw output of a round gone, or a path that does not open? The round cannot be read back. Keep every round's raw output.
- [ ] Score jumped a lot in a round and nobody went to find the cause? Look for a loophole first. Read that round's raw output.
- [ ] A post-hoc check run before its reason was written down? Write the reason and the method into the log first, then run it.
- [ ] One number reported without saying which part of the data it was measured on? Treat it as a dev-set number. Report the holdout number and the gap.
- [ ] Holdout set run more than once? The rule is once only. Say next to the number how many times it was run.

Filled in → goes to: templates/result-interrogation-record.md
