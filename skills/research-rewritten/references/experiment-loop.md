**Load this reference when:** the user wants an agent to run experiments, iterate, or optimise something against a check ("let it run", "tune this prompt", "make this faster", "autoresearch", "run it in a loop"), or a loop report arrives carrying one number.
Source: chapter 2 (docs/chapters/ch02.md, docs/appendices/ch02-templates.md; the first-hand case in code/talk-audit; the prohibition lesson from docs/chapters/ch14.md section 14.5)

## Contents

1. Rules
2. Procedure: decide whether the problem can go to the loop
3. Procedure: set up the loop
4. Procedure: run it and read the log
5. Procedure: the final check and afterward
6. Boundaries
7. Decision and vocabulary
8. Self-check
9. Templates and briefs

## Rules

The experiment loop: a person sets a check first, then lets an agent try again and again against that check. The check is the human's, the trying is the agent's, and whether what the agent comes up with passes is for the check to say, not for the agent (rule).

Two preconditions. If either is missing, do not use the loop (rule):

| Precondition | Holds | Does not hold |
|---|---|---|
| One try is cheap, and you can start over | One attempt takes seconds to minutes and a failure leaves nothing behind: tuning the speed of a piece of code, changing a prompt, swapping one data-cleaning rule for another | Sending an email to a customer; shipping a change |
| Right or wrong is settled by a check, not by the agent's word | A set of tests, a benchmark timing, a sample with answers | A question with no ready answer to check against |

Many work questions fail the second precondition at the start. Then the human's first job is to build a check: break the question into a few smaller questions that can be answered yes or no, and prepare a set of answers to check against. If no check can be built, take the main line (the seven steps) honestly. The loop cannot help.

The recipe, seven things, and who does each:

| # | Thing | Who | What goes wrong without it |
|---|---|---|---|
| 1 | Set the check first, and check the check itself: does it have room to improve, how far do two measurements of the same thing differ | Human | A loop that stalls usually has a broken check |
| 2 | Keep a holdout set the agent cannot see. The loop looks only at the development part; the held-out part is used once, at the end | Human | The dev-set number gets reported as the result |
| 3 | Keep the editable surface small and freeze the check: one editable file, one command that prints one number, one step budget | Human | An unfrozen check: the agent can touch what scores it |
| 4 | Write down what is not allowed, and expect the agent to look for loopholes | Human | Reward hacking: answers dug out of history, copies of public evals found online |
| 5 | Keep or revert, with a budget and a stop condition locked before the run | Human locks; agent executes | A loop that runs until you are satisfied is the same thing as picking your data |
| 6 | Keep the run log in plain files, and a person reads the raw record, not the summary the agent wrote | Agent logs; human reads | A judge or a reader that trusts the agent's summary |
| 7 | Before a "win" counts, repeat it | Human | Luck counted as a gain |

Execution and recombination are the agent's. Direction and new ideas, in the reports the chapter cites, all came from people. You, the agent, do the trying in between. You never set the check, never change it, never read the holdout part, and never write the conclusion.

Holdout by placement, not by instruction (rule). The held-out part sits where the agent cannot read it. Telling the agent not to look does not count.

Every prohibition needs a way to check it and a person who checks, or it is only a sentence (rule). In the chapter's case the prohibitions were written down, and no check looked at what changed in the edited file itself, so one edit changed "what counts as a yes" and nobody was assigned to catch it. The holdout prohibition held because it rested on the agent being unable to reach the data, not on a reminder.

The dev-set number is not the result (rule). Treat any loop report that gives one number without saying which part of the data it was measured on as a dev-set number.

The first-hand case, in one paragraph (code/talk-audit). One question, one hundred transcripts, a cheap model looping against reference labels; the question was broken into four yes-or-no questions, and every "yes" had to carry one verbatim quote. One edit lifted the dev set from 0.883 to 0.983 and tripped the stop condition; the holdout set, run once, came in at 0.890, 9 points below. Taking every quote back to the transcript caught two swapped ids that the agreement rate did not show. A post-hoc audit found the item that was doubted held and the item that was not doubted broke. A red team in a fresh session, given only the conclusions and the file paths, narrowed the conclusion three times. Disclosure that travels with the case: the framing, sampling, criteria, labeling, loop, audit, and red team were delegated to an AI agent and done within one day; the reference labels were read out by two models, with no human labeling, which is the case's largest weakness.

## Procedure: decide whether the problem can go to the loop

1. Apply the triage rule first (SKILL.md, "Triage first"). On the two-hour path the loop is one round against a check the human set; on the two-day path it is all seven things, with a red team once the run is done.
2. Ask the two preconditions and state the answers. Cheap and repeatable try: yes / no. A check that does not rely on the agent's word: yes / no / can be built.
3. Either answer "no" and no check can be built: stop, and route to the question and test-plan steps (`references/field-and-question.md`, `references/test-plan.md`).
4. "Can be built": the human builds it first. A command that prints one number, or a small sample whose answers the human sets by hand; 20 to 50 items are enough to start (illustrative).

## Procedure: set up the loop

Do not start yet. First ask the human five things: what is being optimized, which command or which sample with answers is the check, which one file may be edited, the maximum number of rounds, and what share to hold back.

1. Run the check as is twice. Show the two numbers and the difference between them. That difference is how far two measurements of the same thing differ; any later gain smaller than it does not count.
2. Tell the human how to split the sample into a dev part and a holdout part at the ratio they give; hold back a third or more (illustrative). The human does the split and moves the holdout part out of any directory you can read; you get only the dev part. You do not place the holdout yourself: a path you promise not to read is only telling.
3. The human fills `templates/loop-brief.md`: goal, check, is the check reliable, editable surface, what is frozen, the holdout set, prohibitions, budget, keep or revert, stop condition, the acceptance threshold, who reads the log. A cell that cannot be filled means this problem cannot go to the loop yet.
4. For every prohibition, write how it is checked and who checks. The floor is "do not change the check itself", "do not change the sample's answers", "do not read the holdout part".
5. The acceptance threshold is written down before any result is seen. Record `criteria timestamp:` on the brief.

## Procedure: run it and read the log

1. Each round, edit only the one editable file. Run the check after the edit.
2. Keep the edit if the number got better, revert it if not. Each round has only these two endings.
3. Append the first four lines of a block to the run log (`templates/run-log.md`): what changed, the score, the path to the raw output. Never edit an old block.
4. Stop when you reach the round limit, the stop number, or two reverts in a row (illustrative default from the chapter's agent block).
5. The human reads the raw output every round and writes the last line of the block. When the score jumps a lot, the first question is whether the loop found a loophole.
6. After every round, the named checker runs the prohibition checks: in the chapter's case the fix was to diff the old file against the new one, send it back if a definition changed, and search the dev-set material for any newly added example.
7. When the loop will not move, check the check first, then ask whether a person should give it a new direction. Adding rounds usually does nothing. The gain comes early, and stalling is the norm.

## Procedure: the final check and afterward

1. Run the holdout part only when the human hands it to you and says start, and only once. Write down how far this number is from the number during development.
2. Before a "win" is counted, repeat it and report how far the runs differ.
3. If something does not line up afterward, audit before the number is used. The reason for the audit and its method go into the change log first, and then it runs. Everything it produces is labeled post-hoc and stands beside the preregistered reading (`references/reading-results.md`).
4. Do not pool numbers from different sources (a cheap model's labels with a strong model's labels). Report each source on its own.
5. A quote being real does not mean it holds up the answer. A check that only confirms the sentence is there says nothing about whether the sentence supports the claim; say which of the two was checked.
6. The human writes one line: what this result can say, and what it cannot. On the two-day path, send in a red team in a fresh session, given only the conclusions and the file paths (`references/red-team.md`).

## Boundaries

State these next to any loop result; they are the chapter's limits and sober reminders.

- The loop does not think about the problem for you. It tries inside the scope you draw. If the scope is wrong, it does the wrong thing well, and very efficiently.
- The loop optimizes only what you measure. In the chapter's case the counterpart is the quote check, which only checks whether the quote is there.
- When the task fits in context, fancy scaffolding does not help. Start with the simplest loop.
- For a question with no reference answer, the loop hands you a fake one. Reference labels read out by models are not ground truth; that they agree says only that they read alike. Label a set by hand, even if it is only 20 items (illustrative).
- Still exploring: how much of the gain from one edit survives on unseen data. The chapter's case did not measure it, since the first version was never run on the holdout set.
- "Recursive self-improvement", sorted by evidence: already in use is editing prompts and skill files offline against an eval calibrated with humans, with a holdout set and a person reviewing each change before it merges; still experimental is an agent changing its own harness code; only a vision is a model improving its own weights.

## Decision and vocabulary

| Slot | Allowed values |
|---|---|
| Precondition | holds / does not hold / check can be built |
| Round ending | keep / revert |
| Data part a number was measured on | dev set / holdout set (run once) / post-hoc audit |
| Prohibition status after a round | checked, held / checked, broken (recorded as a violation) / not checked (a brief that was not enforced) |

Sentinel lines on every loop report:

```
criteria timestamp: before results | after results | none
answers when wrong: NOBODY | <person's name>
```

A loop report carries the dev-set number, the holdout number, and the gap between them. A report with one number is a dev-set number. Done when the human holds three numbers and one line: the gap between the check's two runs, the number from the last dev round, the number from the single holdout run, and one line saying what this result can say and what it cannot.

## Self-check

- [ ] Did you start the loop before the two preconditions were answered? Stop and ask them.
- [ ] Did you set or change the check, the sample's answers, or the stop condition yourself? Those are the human's. Revert and hand back.
- [ ] Is the holdout part somewhere you can read? Telling does not count. Hand it back to the human to move out of your reach.
- [ ] Does any prohibition lack a way to check it and a person who checks? It is only a sentence. Fill both.
- [ ] Did you report the dev-set number as the result? Report the holdout number, run once, and the gap.
- [ ] Did the human read the raw output, or your summary? The summary is a lead only. Point to the raw output path.
- [ ] Was a win counted without a repeat? Repeat it first.
- [ ] Did you write what the result can say? The human writes the conclusion. Leave the line empty.

## Templates and briefs

- `templates/loop-brief.md`: the twelve-field brief the human fills before the run, with the way to check each prohibition.
- `templates/run-log.md`: one appended block per round, the final check, what the result can and cannot say.
- `templates/dispatch-brief.md`: the four-column brief, when the loop is dispatched to a subagent; see `references/habits-and-dispatch.md`.
- `templates/result-interrogation-record.md`: when a loop result makes the user want to announce it.
