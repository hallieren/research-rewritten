# Minimum check card

**How to use.** This card is the whole two-hour path and the whole of L0, fifteen to thirty minutes for an output a few pages long with its sources already listed; add numbering time for long documents (illustrative). Use it as the first pass on any output; low-risk output stops here, and output that enters someone else's decision or is load-bearing goes on to templates/verification-workflow-card.md. Walk the five steps in order. Steps 2 and 3 go through an independent channel; the sample is decided by you or by a random number (`scripts/leak_check.py sample`), never by the generating side and never by the checking channel. Number the citations and numbers first, then sample from the numbers. "Says" includes the basis and conditions (who measured it, under what conditions, on which version); a number the other side measured on itself confirms at most "they say so", and for a selection claim the cheapest check is often to rerun it once on your own load. The step 4 verdicts cover the sampled items plus the weakest claim from step 3; one not checked is undecidable. One hard defect (a fabricated citation, a sourceless number) moves the whole output up to L1 (rule). The five steps below are the book's wording, verbatim.

> 1. **Where is this output going.** It stays on your desk, it enters someone else's decision, or it is load-bearing (a wrong answer hurts a person, money, or a decision, and is hard to undo).
> 2. **Sample 5 sources at random**, citations or numbers. For each, confirm two things. It exists, and it says what it is cited as saying.
> 3. **Ask another channel for the weakest point.** Open a fresh session or use another model, give it only the output, do not say which answer you hope for, and ask which claim is weakest and what evidence would overturn it.
> 4. **Accept only three results for each claim you check**, confirmed, falsified, or undecidable. Undecidable is not a pass.
> 5. **Write one line** saying what was checked and what was not. The line travels with the output.

```text
STATUS: DRAFT, not for the decision chain
Output: ____________   Date: ____________

Before the five steps (only for output that carries a verdict)
Criteria written: before results / after results / none / not provided by the sender, handled as after results
(after or none → an untested hypothesis; a third-party report whose sender gives no criteria and date → a lead, not evidence, and step 5 says so)

1 Destination: stays on my desk / enters someone else's decision / load-bearing   (someone else's decision: small hurt and undoable stays L0 and step 5 says so, otherwise L1; load-bearing: L1, named conclusions L2)
2 Five sources sampled (sampling rule or seed: ______)
  | # | Source (citation or number) | Exists? | Says what it is cited as saying? | Verdict (confirmed / falsified / undecidable) |
  |---|---|---|---|---|
  | 1 | ____________ | ____ | ____ | ________ |
3 Weakest claim named by the other channel: ____________   Evidence that would overturn it: ____________   → briefs/reverse-question.md
4 Verdicts: confirmed ___ / falsified ___ / undecidable ___   Hard defects: ___   Escalated to L1: yes / no
5 The one line (checked, not checked): ____________________________________________

verification channel: SAME-CHANNEL (void) | separate session, <model or person>, brief: briefs/<file>, leak_check: clean
answers when wrong: NOBODY | <person's name>
Signature: ____________ (must be a human)
```

### Self-check
- [ ] Destination decided by how reliable the output looks? That is grading by prose. Answer where it goes.
- [ ] Checked the few sources that look suspicious? A hunch is not a spot check. Sample with a random number or a fixed rule.
- [ ] Asked the session that generated it "are you sure"? That channel talks along with you. Use another channel and do not say what you hope for.
- [ ] Undecidable filed under pass? Undecidable is not a pass. Keep it as undecidable.
- [ ] The one line written only because the output failed? Write it when the output passes too; the reader uses it to know which layer this output passed.

Filled in → goes to: templates/verification-workflow-card.md
