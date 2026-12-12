# Three process questions card

**How to use.** Install it on the path, not on the wall: the first line of the conversation template, the first column of the dispatch brief, the head of the document template. The card has only three lines, each answered in one sentence. The fields in the optional area are not part of the three questions; when one question cannot be answered in a sentence, go down and fill in the fields under it. One card per process step; steps never share a card. Nouns and numbers count, adjectives do not. The trigger is an objective event, precise down to the action. Caught means that after running the card you changed the output or changed your next action. Retirement cadence (rule): monthly retrospective; every line either shows a recent catch record or an explicit reason to stay, and a line with neither is deleted or rewritten. The health metric is the catch record, not the length of the checklist.

```text
# Three process questions card   Process step: __________   Trigger (objective event): __________

Question one, criteria   Where does this output go, and what counts as losing: __________
Question two, delegation   What level of the ladder is AI on, and who answers when it's wrong: __________
Question three, verification   Which class is it most likely to break in, and which layer does it pass before it leaves: __________

("What counts as losing" is locked before starting; no answer, no start. "Who answers when it's wrong" is a person's name; no name → drop one level and ask again.)
answers when wrong: NOBODY | <person's name>

## Fill in when needed (optional area, not part of the three questions)

Question one, criteria
  Where does this output go?  ☐ own desk   ☐ team discussion   ☐ decision chain / public
  What counts as passing (a check a third party can execute): __________
  criteria timestamp: before results | after results | none

Question two, delegation
  Level AI sits on for this step:  ☐ tool   ☐ assistant   ☐ collaborator   ☐ autonomous (local)
  Who drafts: ____   Who reviews: ____   Who decides: ____

Question three, verification
  Signature (the specific signal in this project, not copied; classes in templates/failure-mode-census.md): __________
  Independent channel that executes it (model or person, brief file): __________

Retirement log (monthly): date ______   lines with a catch record: ______   lines kept with a reason: ______   lines deleted: ______
Signature: ____________ (must be a human)
```

### Self-check
- [ ] Card stuck on the wall instead of the path? It will not fire. Paste it at the head of the template it governs.
- [ ] An adjective in an answer ("careful review")? Replace with a noun and a number.
- [ ] Optional area filled on every card as if it were mandatory? The card is three lines. Fill the area only when a question cannot be answered in one sentence.
- [ ] `answers when wrong:` has no name? Drop one level and ask the four questions again.
- [ ] A line with no catch record and no reason to stay? Delete or rewrite it this month.
- [ ] Two steps sharing a card? Split them; the trigger and the layer differ.

Filled in → goes to: templates/ladder-self-rating.md
