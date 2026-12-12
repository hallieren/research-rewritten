# Verification workflow card

**How to use.** The layer is set by the two triage questions, how much a wrong answer hurts and whether it can be undone, with the destination helping you answer them (scale in `references/verification.md`, "assign the layer"); never by how reliable the output looks. The most likely error class does not change the layer; it says what to watch first. State it as `acceptance layer: L<n>`. Run the layer's checklist through independent channels only; a check in the generating session is void (rule). Neither the generating side nor the checking side picks the sample; `scripts/leak_check.py sample` does. The human reads two columns only, undecidable and falsified; undecidable is not pass and nothing turns green quietly (rule). There is one scale only, L0 / L1 / L2, and time is a property of each layer. Short on time, go to templates/downgrade-note.md and write which steps of which layer you stepped back to: cut whole, keep the order.

| Layer | Trigger | Scope | Time (illustrative) | Required item |
|---|---|---|---|---|
| L0 spot check | The first pass on any output. Output that stays on your desk (brainstorming, exploratory drafts, intermediate material), and output that enters someone else's decision but hurts little and can be undone, stops here | A sample | 15 to 30 minutes (a few pages, sources already listed; add numbering time for long documents) | A random sampling rule, locked first |
| L1 full verification | It enters someone else's decision, and a wrong answer hurts a lot or cannot be undone | Every citation, every number, the reasoning chain | Half a day to a day, mostly AI time | The claim-to-source table filed with date and channel |
| L2 adversarial recompute | Load-bearing: a single conclusion being wrong hurts a lot and is hard to undo (a selection that changes the data format or a public interface, funding, publication). The whole output goes through L1 first | The named load-bearing conclusions | One to several days per conclusion | Independent re-derivation plus red team |

```text
STATUS: DRAFT, not for the decision chain
Output: ____________   Date: ____________   Destination: stays on my desk / enters someone else's decision / load-bearing
Hurt if wrong: small / big   Can be undone: yes / no
Most likely error class: fabricated citation / criteria backdoor / leakage / sycophancy drift / average face
acceptance layer: L__

L0 (the minimum check card, templates/minimum-check-card.md; steps 2 and 3 through an independent channel)
☐ Before the five steps, only for output that carries a verdict: criteria written before the results or after? After or none → an untested hypothesis
☐ Third-party report, criteria file not visible: ask the sender for the criteria and their date; not provided → a lead, not evidence, and the step 5 line says so
☐ Step 1, destination settled: stays on my desk / enters someone else's decision / load-bearing (the last two: L1 or L2 follows)
☐ Step 2, 5 sources sampled at random, citations or numbers, by `python scripts/leak_check.py sample <source list> --n 5 --pct 0 --seed <s>` (illustrative); sources numbered first; each: exists? says so, basis and conditions included (a self-measured number confirms at most "they say so")? a number traced to origin or dead end (a dead end is a hard defect) → briefs/verify-citations.md, briefs/trace-numbers.md
☐ Step 3, one reverse question → briefs/reverse-question.md
☐ Step 4, three values only per claim checked (the sampled items plus the weakest claim from step 3; not checked = undecidable): confirmed / falsified / undecidable
☐ Step 5, one line saying what was checked and what was not
☐ Escalation (rule): any hard defect → the whole output goes to L1; say so

L1 (every item)
☐ Claim list extracted and grouped: citation / number / reasoning → briefs/verify-citations.md
☐ Every citation: exists, says so, later retracted or overturned
☐ Every number: original source, basis match (baseline, window, units) → briefs/trace-numbers.md
☐ Every reasoning link typed citation / calculation / "author thinks"; "author thinks" links listed for the human
☐ Claim-to-source table filed (below)

L2 (per named load-bearing conclusion)
☐ Independent re-derivation from raw materials only, no residue of the original → briefs/rederive.md; converges: machine evidence; diverges: each point ruled by hand
☐ Key numbers recomputed by another method or data source
☐ Red team, mandatory → templates/red-team-dispatch-brief.md
☐ No raw materials: write "L2: not possible (no raw materials); the four attack surfaces used as the acceptance checklist instead"

Claim-to-source table (filed with the output)
| # | Claim (neutral wording) | Type (citation / number / reasoning) | Source found (opens, or exact location) | Verdict (confirmed / falsified / undecidable) | Channel | Date |
|---|---|---|---|---|---|---|
| 1 | ____________ | ______ | ____________ | ________ | ______ | ______ |

acceptance layer: L<n> (destination: <...>; likely error class: <...>)
checked: <list>   not checked: <list>
verdicts: confirmed <a> / falsified <b> / undecidable <c>   hard defects: <n>   escalated: yes/no
criteria timestamp: before results | after results | none
verification channel: separate session, <model or person>, brief: briefs/<file>, leak_check: clean
verification level note: <layer, budget, steps done>; reason: <the real constraint>
ruling (fit for <destination>): <draft value> | signed by: UNSIGNED
answers when wrong: NOBODY | <person's name>
Signature: ____________ (must be a human)
```

### Self-check
- [ ] Layer assigned by how reliable it looks? That is grading by prose. Reassign by the two triage questions, with the destination helping.
- [ ] Sample picked by hand on the spot? A hunch is not a spot check. Lock the rule and let the script pick.
- [ ] Any check run in the generating channel? Void. Re-dispatch with the brief as the only payload.
- [ ] Undecidable column empty? Either unusually clean or the channel is fudging. Check two items yourself.
- [ ] A failed item let through because the author explained? What fails the mechanism does not merge. Keep it falsified.

Filled in → goes to: templates/downgrade-note.md
