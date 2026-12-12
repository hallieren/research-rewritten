# Verification budget sheet

**How to use.** One page that assigns a layer, row by row, to the project's outputs for the next month. The layer is set by the two triage questions, how much a wrong answer hurts and whether it can be undone, with the destination helping (own desk → L0; someone else's decision, small hurt and undoable → L0, big hurt or no way back → L1; load-bearing → L1, with the one or two conclusions holding up the decision named L2), never by how good the output looks. The most likely error comes from templates/failure-mode-census.md; it does not change the layer, it tells the checker what to watch first. Name the verification channel specifically and separately from the generating side; an unnamed channel takes the easy road and becomes the same one. Review monthly; when a destination changes, the layer changes with it. One scale only for the layer, L0 / L1 / L2: L0 is the first pass on every row (templates/minimum-check-card.md), and low-risk output stops there.

**Done when.** Every row's layer can be justified in one sentence by its destination; every row at L1 or above names its verification channel, and it is not the one that generated the output; no escalation trigger says "depends".

```text
# Verification budget sheet
Project: ____________   Owner: ____________   Date filled: ____________   Next review: ____________

| Output | Destination (stays on my desk / enters someone else's decision / load-bearing) | Most likely error (from the census) | Layer | Verification channel (which model or person, which brief; not the generator) | Escalation trigger | Last checked |
|---|---|---|---|---|---|---|
| ______ | ____ | ______ | L_ | ______ | ______ | ______ |
| ______ | ____ | ______ | L_ | ______ | ______ | ______ |
| ______ | ____ | ______ | L_ | ______ | ______ | ______ |

Time is a property of the layer (illustrative): L0 15 to 30 minutes (add numbering time for long documents), L1 half a day to a day, L2 one to several days. Budget short: templates/downgrade-note.md, written as which steps of which layer you stepped back to.

Table-wide escalation rules (locked, no bargaining on the spot; rule):
- A spot check finds a hard defect (fabricated citation / sourceless number) → the whole output moves up one layer
- The destination escalates (an internal draft gets cited in a decision document) → reassign by the new destination
- A conclusion gets cited by a bigger decision → that conclusion is named L2 on its own
Layer quick reference: templates/verification-workflow-card.md
Signature: ____________ (must be a human)
```

### Self-check
- [ ] Whole sheet L0? Either the project has no output where a wrong answer would hurt a lot or could not be undone, or you are exempting yourself. Ask the two questions per row.
- [ ] Whole sheet L2? The speed dividend has been handed back. Layering is pricing; all L2 is a pricing failure. Reassign by the two triage questions.
- [ ] Channel column says "AI"? Which model, which brief, and is it the generator. Name it.
- [ ] Escalation trigger says "depends"? That is a backdoor for your future self. Write the rule.
- [ ] A layer set because last time was good quality? The layer follows hurt and undo, not impressions. Reassign.

Filled in → goes to: templates/verification-workflow-card.md
