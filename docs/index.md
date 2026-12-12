# Research, Rewritten

<img src="assets/cover.png" alt="Research, Rewritten book cover" width="220" align="right">

> **When Is an AI Answer Good Enough to Put Your Name On?**

This is a hands-on book for people who want to use AI to solve research and development problems at work, ordinary engineers, analysts, researchers, and other professionals included. You are asked to stand behind a judgment (can this AI report be trusted, should this approach be swapped, can this number enter someone else's decision), and the signature is yours. Every first-hand case in the book is a computational experiment that can be rerun. If your evidence has another shape, the steps still apply, and the case converts as Chapter 3, section 3.6 shows. What these readers share is one thing. If your answer is wrong, someone, some money, or some decision really gets hurt.

It teaches you to wire general-purpose AI and agents into every step of truth-seeking work, from reading the literature, asking questions, and designing tests, to running analysis, reading results, writing, and red-teaming. At every step it says three things plainly, where you can hand it to AI, where you must gate it yourself, and where nobody knows yet.

![Panorama of the seven steps of the truth-seeking workflow](assets/images/workflow-panorama.svg)

## Where to start

- **Only two hours.** Enter through [Start Here](chapters/ch00-start-here.md). Trace one number in an AI output you already have, and take the triage rule and the minimum check card with you.
- **You want AI to run experiments for you.** Read [Chapter 2](chapters/ch02.md), then Chapters [6](chapters/ch06.md), [7](chapters/ch07.md), and [8](chapters/ch08.md).
- **You do research or analysis hands-on.** Read the main line, Chapters [4](chapters/ch04.md) to [10](chapters/ch10.md), one step per chapter.
- **You mainly accept other people's AI output.** Read [Chapter 12](chapters/ch12.md), then [Chapter 11](chapters/ch11.md), and use the four attack surfaces of [Chapter 10](chapters/ch10.md) as an acceptance checklist.
- **You lead a team.** Read [Chapter 3](chapters/ch03.md), then [section 11.7](chapters/ch11.md) of Chapter 11 and [section 12.5](chapters/ch12.md) of Chapter 12, then Chapters [14](chapters/ch14.md) and [15](chapters/ch15.md).

## Chapter overview

| Chapter | Title | Templates | Code |
|---|---|---|---|
| [Preface](chapters/ch-preface.md) | How This Book Was Made | / | [smol-army](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/) · [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Start Here](chapters/ch00-start-here.md) | A Two-Hour Win | / | [smol-army](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/) |
| [Chapter 1](chapters/ch01.md) | After Coding, Research | [Templates](appendices/ch01-templates.md) | |
| [Chapter 2](chapters/ch02.md) | Let It Run, Against a Check You Set | [Templates](appendices/ch02-templates.md) | [talk-audit](https://github.com/hallieren/research-rewritten/tree/main/code/talk-audit/) |
| [Chapter 3](chapters/ch03.md) | The Truth-Seeking Workflow and the Autonomy Ladder | [Templates](appendices/ch03-templates.md) | |
| [Chapter 4](chapters/ch04.md) | Master a Field | [Templates](appendices/ch04-templates.md) | |
| [Chapter 5](chapters/ch05.md) | Questions and Hypotheses | [Templates](appendices/ch05-templates.md) | [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Chapter 6](chapters/ch06.md) | Turn an Idea into a Falsifiable Test Plan | [Templates](appendices/ch06-templates.md) | [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Chapter 7](chapters/ch07.md) | Execution | [Templates](appendices/ch07-templates.md) | |
| [Chapter 8](chapters/ch08.md) | Read the Results, Catch the Errors | [Templates](appendices/ch08-templates.md) | [smol-army](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/) · [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Chapter 9](chapters/ch09.md) | Delivery | [Templates](appendices/ch09-templates.md) | [smol-army](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/) |
| [Chapter 10](chapters/ch10.md) | Red Team | [Templates](appendices/ch10-templates.md) | [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Chapter 11](chapters/ch11.md) | Failure Modes Unique to Research | [Templates](appendices/ch11-templates.md) | [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Chapter 12](chapters/ch12.md) | The Verification Workflow | [Templates](appendices/ch12-templates.md) | [persona-panel](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/) |
| [Chapter 13](chapters/ch13.md) | An Honest Map | [Templates](appendices/ch13-templates.md) | |
| [Chapter 14](chapters/ch14.md) | The Researcher's New Craft | [Templates](appendices/ch14-templates.md) | |
| [Chapter 15](chapters/ch15.md) | Make It a Habit and a Capability | [Templates](appendices/ch15-templates.md) | |
| [Chapter 16](chapters/ch16.md) | Coda · How This Book Stays Current | [Templates](appendices/ch16-templates.md) | |

All templates are indexed in the [Template index](appendices/template-index.md).

The part that expires has its own living page, ["The Honest Map in Full, and the Snapshot"](honest-map.md). The full fourteen rows of Chapter 13 and the 2026 snapshot are there.

## The spine case that runs through the book

**Can a team of small open-source models tie a single frontier model?** Two camps of papers fight it out in the literature. Nobody knew the answer in advance. The author delegated the design and execution of the experiment to an AI agent, which the book calls the managing-editor agent. The author kept the veto and reviewed the records afterward. The case goes from doubt to conclusion, through the literature, hypotheses, preregistration, experiments, delivery, and a red team's beatings, and every pit is written down as it happened. Every number points to raw results in the repository. You do not need to believe it. You can rerun it.

Chapter 2 has a second case, [talk-audit](https://github.com/hallieren/research-rewritten/tree/main/code/talk-audit/). The question is how many of a batch of engineering talks, uploaded to the AI Engineer channel in the second half of 2026, state a number about their own results with something to compare it to. A cheap model looped against a set of reference labels and the run finished in one day. The registered readout is 37 of 100 talks drawn at random, the count on the 60 talks read by a strong model is 16, and after the red team both numbers are reported side by side, each as an upper bound.

## This book was verified by its own method

Preregistrations, red-team records, cost ledgers, raw results. The entry point is the [Experiment ledger index](experiments.md). The preregistrations are self-reported. For smol-army and persona-panel the preregistration and the results entered the public repository at the same time, the original commit history was not kept, and you cannot independently verify which came first. This is an evidence gap of the book's own. talk-audit is different. Its preregistration was pushed to the public repository before any labelling (commit 957b80b, 2026-12-12 19:35 UTC), and the push time can be checked by a third party. Last reviewed 2026-12-12, and what changed at each review is in the [update log](updates.md).

## Companion code in 30 seconds

```bash
git clone https://github.com/hallieren/research-rewritten.git
cd research-rewritten/code/smol-army
uv sync --extra dev && uv run pytest        # offline unit tests
uv run python -m smol_army.run --mock       # no spend, the whole chain runs offline
```

smol-army and persona-panel are managed with [uv](https://docs.astral.sh/uv/), and `--mock` mode costs zero API spend. A real run needs `OPENROUTER_API_KEY` and `OPENAI_API_KEY`, see each project's README. talk-audit, the Chapter 2 case, needs only Python 3.11. Its transcripts are not redistributed, and its README says how to rerun it on your own copy.

**Want an agent to set it up?** Paste the block below into Claude Code, Codex, or any coding agent:

```text
Clone https://github.com/hallieren/research-rewritten, read code/smol-army/README.md and code/persona-panel/README.md,
run uv sync --extra dev and uv run pytest in both directories, then run uv run python -m smol_army.run --mock in code/smol-army,
and show me the output verbatim. Use uv only, not pip or conda. Ask me before any command that needs an API key, do not run it yourself.
If any command errors, stop and show me the output.
```

After each chapter's exercise block there is a "Want an agent to run it with you?" instruction. It walks you through the chapter's appendix prompt set and leaves the criteria and the signature to you. An agent can also read the whole book, [llms.txt](llms.txt) is the index and [llms-full.txt](llms-full.txt) is the full text. For offline reading there is the [EPUB](research-rewritten.epub).
