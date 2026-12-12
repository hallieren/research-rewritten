# Update log

Last reviewed: 2026-12-12

This page is the change log that Chapter 16, section 16.4 promises. Each review of the honest map (Chapter 13) and the snapshot (both on the living page ["The Honest Map in Full, and the Snapshot"](honest-map.md)) writes one entry here. An entry lists the rows that moved, the evidence that moved them, and the rows that were checked with nothing moving. A review that changes nothing still writes an entry and still changes the date.

## 2026-12-12, the reader usability revision

This entry is not a map review. The status and evidence columns of the fourteen rows were not rechecked.

### How it was checked

Each chapter's text, templates, and exercises were read as a busy reader who wants AI to help with real research and development work would read them, asking five things: can it be understood, is it too long, is it too complex, does doing it pay off, and does the reader know afterwards when to use which path. Six agents also did what the book says, without API keys. They ran the smol-army and talk-audit commands, executed the prompts each chapter gives to an agent, and worked the exercises through one shared made-up scenario (switching a JSON serialization library).

### What changed

- Most templates now have a filled-in example and a done-when line. The examples follow one made-up scenario and mark where other answers would also be right.
- Chapter 3 states how the seven steps, the ladder, and the three triage paths fit together, and the panorama figure has a band showing which steps each path covers. Chapter 12 now sets the layer by the two triage questions, the same yardstick as Start Here.
- Notes around the minimum check card now say that "what it says" includes scope and conditions, that a vendor's own benchmark confirms at most "they say so", and that for a selection claim the cheapest check is often to rerun it yourself. The card's wording is unchanged.
- In-book contradictions were removed, among them the time budget in Chapter 4, who writes the falsifiable sentence in Chapter 5, the choice of format in Chapter 9, the shape of the census table in Chapter 11, the rule for "nobody knows" in Chapter 13, and the condition for dropping checklist items in Chapter 15.
- Chapter 10's "1/25" now says what it measures, the average list price of one army call at about 1/25 of the frontier model. Chapter 2 now names the two figures reported side by side, 37% and 27%, and says that the quotes for Q4 were checked only for existence.
- Code. `fetch_data.py` retries when rate-limited. `demo_naive.py` writes to `results/demo_naive_rerun.jsonl` and no longer overwrites the author's run. The README explains rerunning the mock and setting the budget cap. The chapter prompts now include the steps a reader actually has to take, such as fetching the data and clearing old results.
- The "lead a team" reading path now includes section 11.7 of Chapter 11 and section 12.5 of Chapter 12, which Chapter 15 relies on.

### What was not done, and known holes

- There is still no feedback from human readers. The agents did the work, and the times are estimates.
- The book did not get shorter overall. The repetition removed is roughly matched by the examples and done-when lines, and the text of Chapter 12 grew a little.
- The "What survives" item 1 of the Chapter 10 red-team record calls 1/25 the price of a single small model. The record is not edited, so the book and the record differ at this point.

## 2026-12-12, the v2.0 revision

This entry is not a map review. It is a structural revision. The status and evidence columns of the fourteen rows were not rechecked this time, and the last map review is still the one of 2026-12-05.

### What changed in the structure

- Chapter 2 was replaced whole by "Let It Run, Against a Check You Set". It covers the experiment loop run by an agent, brings a new case, `code/talk-audit`, and its templates are now the loop brief and the run log. The old transfer map, the five rehearsals, the three books, and the transfer failure conditions are retired, and the five lessons from coding moved into Chapter 1, section 1.4.
- Start Here has a new entrance. The first exercise traces one number in an AI output you already have, with no code and no credit card. The HumanEval demo stays in the second half and is now optional.
- The triage rule and the minimum check card are new, and they read the same word for word across the book. Every chapter opens with a "Light path" block.
- A new living page, ["The Honest Map in Full, and the Snapshot"](honest-map.md). The full fourteen rows of Chapter 13 and the snapshot of Chapter 3, section 3.5 moved there.
- Three fixed features were cut from the chapters, the "This chapter's ladder" block at the top, the closing section "The unfair advantage you now hold", and the repeated "online case library" items under Sober reminders. The "Lessons stolen from" sections were cut to two or three sentences.
- The preface was compressed and rewritten, and its title is now "How This Book Was Made". The readership was widened to people who want to use AI to solve research and development problems at work.

### What was corrected

- The narrator of the main-line case. The earlier text read as if the author made every decision by hand. The repository records say that the design and execution of the experiment were delegated to an AI agent (the managing-editor agent), and that the author kept the veto and reviewed the records afterward. The text now states the delegation as it was.
- The size tier in Chapter 6, section 6.6 is told as `CHANGES.md` records it. On 2026-07-25, the day of the run, it changed from "≤9B each" to "smallest practical tier, total parameters ≤21B".
- The decision rule is now the preregistered confidence-interval rule everywhere. Paired bootstrap, and a tie when the whole 95% CI falls inside [−2pp, +2pp]. It is not a point-difference rule.
- "The timestamps can testify" is withdrawn. For smol-army and persona-panel the preregistration and the results entered the public repository at the same time, the original commit history was not kept, and a reader cannot independently verify which came first. The preregistration is self-reported, and the book records this as an evidence gap of its own.
- The amortization account and the compute-sensitivity basis are now stated as not done. The preregistration planned both, and the result files hold no numbers for either.
- The withdrawal of "same budget" now carries a note. The k of the self-consistency arm stayed at 5 and was never tuned to within ±10% of the army's cost as the preregistration required. Where the label appears before Chapter 10, a note points to Chapter 10, section 10.7.

### What the changes rest on

- Practitioner talks from the AI Engineer channel in the second half of 2026. Citations use the transcripts only and are dated by upload date.
- Every citation is marked as reported by others, not as a first-hand case of this book, and carries its evidence category, such as a single experiment, a method in use, a personal practice, and whether the speaker sells a related tool.
- One newly run first-hand case, talk-audit. It asks how many of these talks state a number about their own results with something to compare it to. Its preregistration was pushed to the public repository before any labelling, and the push time can be checked by a third party. The readout is in the [Experiment ledger index](experiments.md).

### What was not done, and known holes

- There is no feedback from human readers on usefulness. The changes in this version were not tested on readers.
- talk-audit has no human labels. The reference labels come from models, and there is no data on whether a human reader would agree.
- The map was not reviewed, as the top of this entry says.
- The numbering of columns. Earlier entries on this page call "what evidence would change its status" the fifth column, which counts the row number as a column. From this version on, the text counts without the row number and calls it the fourth column. Earlier entries are left as they are.

## 2026-12-05 review

**Late.** By the cadence in Chapter 13, section 13.6, rows marked evidence accumulating are reviewed every three months. They were last reviewed in 2026-07 and 2026-08, so this review was due in 2026-10 and 2026-11. Until this entry the repository front page carried no review date. Both gaps are recorded here.

**What was run.** The fifth column of rows 1, 2, 3, 5, 6, 7, 8, 9, 10, and 11. Rows 4 and 12 are tombstones and are not reviewed. Rows 13 and 14 are the book's own experiments. They were not rerun, and their models and list prices are those of 2026-07-25.

**No status changed.** Every row keeps its status. What changed is the evidence column, one last column, the wording of one status, and the dates.

### The honest map, row by row

| Row | What moved | Source |
|---|---|---|
| 1 | Evidence added. LLM summaries from six models, written from the titles and abstracts of 100 articles, take more narrative license than those abstracts under basic prompts. The baseline is the abstract, not a human distiller, so the measurement the row asks for is still undone | Isch and Jennings, ACL 2026, <https://aclanthology.org/2026.acl-long.746/> |
| 2 | Evidence added. Experts comparing anonymized drafts, about 3,000 judgments, the strongest literature-review systems win 23.0% of decisive matches against human drafts on overall utility | Zhao et al., LitReview Arena, ICML 2026, <https://icml.cc/virtual/2026/poster/63625> |
| 3 | Evidence added, marked as vendor self-report. Two labs' internal measurements of agents in AI R&D work | OpenAI, 2026-09-06, <https://openai.com/index/research-acceleration-view-inside-openai/>; Anthropic, 2026-09-17, <https://www.anthropic.com/institute/measuring-pace-of-ai-development> |
| 5 | Evidence added, two studies on the skeptics' side. Neither is a dollar-basis comparison across task families | Jwalapuram et al., arXiv:2606.13003; Sajjadi Mohammadabadi, arXiv:2611.17610 |
| 6 | Status wording extended to "weak signal, stronger where a machine can check the result". A third channel added, mathematics checked by proof assistants. A survey of AI-scientist systems added | Ramos, Hulak, and de Queiroz, Archive of Formal Proofs, 2026-07-20, <https://isa-afp.org/entries/Jacobian_Counterexample.html>; van den Essen, arXiv:2609.17795; OpenAI, 2026-09-08, <https://openai.com/index/navier-stokes-solution/>; Ding et al., arXiv:2608.05179; Sakana AI, 2026-03-26, <https://sakana.ai/ai-scientist-nature/> |
| 7 | Evidence added. NeurIPS 2026 position paper track, 28.2% of submissions flagged, 18.4% desk-rejected | NeurIPS blog, 2026-06-02, <https://blog.neurips.cc/2026/06/02/ai-generated-papers-in-the-neurips-2026-position-paper-track/> |
| 8 | Evidence added. Digital twins of a real survey panel miss by 12 percentage points on average | Pew Research Center, 2026-09-30, <https://www.pewresearch.org/data-labs/2026/09/30/can-ai-stand-in-for-human-survey-takers-not-really/> |
| 9 | Evidence and last column rewritten. The row rests on the gap between self-rating and measurement in the 2025 study, not on AI still slowing developers down. The follow-up should have been in the first edition and was missed | METR, 2026-02-24, <https://metr.org/blog/2026-02-24-uplift-update/> |
| 10 | Evidence added. Evaluation awareness and undetected underperformance reported by the labs for their 2026 models | Anthropic, 2026-09-22, <https://www.anthropic.com/research/claude-opus-5-5>; OpenAI, 2026-09-03, <https://openai.com/index/safety-overview-gpt-6-astra>; OpenAI, 2026-11-17, <https://deploymentsafety.openai.com/gpt-6-2-astra-sol> |
| 11 | Evidence added. Agents show worse judgment than human experts on METR's judgment tasks | METR, 2026-11-20, <https://metr.org/blog/2026-11-20-q4-2026-capability-update/> |
| 13 | Date note added, models and prices are those of 2026-07-25. Not reviewed | / |

### The snapshot and other chapters

| Place | What moved | Source |
|---|---|---|
| Chapter 3, section 3.5 | Water lines unchanged. Notes updated on the questions, execution, and read-and-catch-errors rows | OpenAI and Anthropic reports above; METR 2026-11-20 |
| Chapter 3, section 3.3 | The autonomous researcher level now names the institutional exceptions | Chapter 13, rows 3 and 6 |
| Chapter 1, section 1.2 | The line between the two worlds is redrawn from "specialized versus general" to "who checks the output" | The mathematics sources in row 6; Google DeepMind, 2026-05-19, <https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/> |
| Chapter 2, sections 2.2 and 2.6 | The METR follow-up added to lesson three. The 2.6 prediction reconciled again, with the material checked now listed | METR 2026-02-24 and 2026-11-20 |
| Chapter 5, section 5.8 | One sentence on mathematical results | Row 6 sources |
| Chapter 7, section 7.7 | New reminder, this harness runs model-written code with no isolation | OpenAI, 2026-08-26, <https://openai.com/index/hugging-face-incident-and-the-road-ahead/>; OpenAI, 2026-09-25, <https://openai.com/safety-alignment/misalignment-reports/an-agent-used-dns-to-reach-an-external-chatbot/> |
| Chapter 10, section 10.8 | NeurIPS 2026 reviewing experiment added | <https://neurips.cc/Conferences/2026/ai-reviewing-experiment> |
| Chapter 11, sections 11.4 and 11.8, and its templates | The agent that goes for the score added | Anthropic, 2026-08-28, <https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures>; Zhong, Raghunathan, and Carlini, arXiv:2510.20270 |
| Chapter 12, sections 12.3 and 12.9 | Two 2026 notes on model judges | METR 2026-11-20; Anthropic 2026-09-17 |
| Start Here | The frontier model's description dated to 2026-07-25 | / |

### Errors fixed that had nothing to do with dates

- The home page said the spine case went through "submission and its beatings". There was no submission (Chapter 10, section 10.9).
- The experiment ledger index said "math the army ahead". The math family was retired in both directions after the red team.
- The experiment ledger index pointed to section 15.7 for the verification counts. They are in section 15.6.
- Chapter 7 said the pilot spends 3-5% of the total budget. The denominator is the budget cap, $1.23 against $35.
- Chapter 8 gave the army's code score as 94% in one table and 93.7% elsewhere. It is 93.7%.
- Chapter 15 said the DORA 2025 report found organizational delivery metrics flat. The report says AI adoption now raises delivery throughput and still raises delivery instability. Found in the source check before v1.1, along with narrower wording for the ACL, METR, Pew, Navier-Stokes, and Hugging Face items.

### Clarifications

- Chapter 12, section 12.3 now orders the three verification channels (fresh session, another model family, a person) and says how subagents count. Chapter 10, section 10.5 points to it.
- The agent block in Chapter 11, section 11.7 no longer has the generating agent run the self-check prompts on its own output.
- Chapter 1, section 1.4 adds the Stack Overflow 2026 survey next to the 2025 figures (<https://survey.stackoverflow.co/2026/ai>). The OSS-Fuzz figure in Chapter 10 and the DORA 2025 report cited in Chapter 15 are still the latest official editions.
- Chapter 2 now names the 2024 demo and the 1998 paper. Chapter 5 points to the competition case named in Chapter 13.
- Start Here says how to swap either contestant's endpoint and where the frontier model id lives. Chapter 9 points to the skill's interlock script, and its templates warn that part one predates the red team.

### How the new sources were checked

Every source above was opened twice, by two separate channels. The first channel searched and reported. The second was given only the addresses and a list of questions, without the numbers the first had reported, and read the figures off the pages again. Where the two disagreed the page's wording won, and two claims were corrected that way before they reached the text. Two limits remain. The METR 2026-11-20 page and the GPT-6.2 system card are long. At a second pass their full text was searched and the cited passages were read in context, and the body of the ACL paper was read, which narrowed the row 1 wording. And the OpenAI and Anthropic reports are the labs' accounts of themselves, which this book counts as triggers for investigation and not as evidence that sets a status.
