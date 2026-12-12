# Preface · How This Book Was Made

!!! info "Chapter companion"
    💻 [`code/smol-army`](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/) · 💻 [`code/persona-panel`](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/)

You have probably just read a report written by AI, thought it looked better than the last one you wrote by hand, and stopped with your hand over the forward button. AI drove the cost of producing plausible to the floor. A report with a clean structure, full citations, and confident wording went from three weeks to three hours. The cost of reliable barely moved. This book teaches the process that turns the first into the second, and it teaches you to have AI run experiments for you.

This book is for people who want to use AI to solve research and development problems at work, ordinary engineers, analysts, researchers, and other professionals included. Every first-hand case in the book is a computational experiment that can be rerun. If your evidence is wet lab, fieldwork, one-off interviews, or clinical data, the steps still apply and the shape of the case has to be converted, and **the conversion is your job**. Chapter 3, section 3.6 gives a conversion table.

How this book was made is stated here as it happened. **AI took a deep part in writing and checking this book.** The book has two experiments, the spine case (a team of small open-source models vs a single frontier model, where frontier means the strongest commercial large models of the moment) and the subplot case (can AI personas replace interviews with real people). I delegated their design and execution to an AI agent, which the book calls the managing-editor agent. I kept the veto and reviewed the records afterward. In the spine case, on 2026-07-18, it settled four things under that authorization and wrote them into the preregistration, the hypotheses and criteria locked in and filed before the run. They were ε = 2 percentage points, a cost basis led by dollars, small models of ≤9B each, and a frontier model left to be locked just before the run. On 2026-07-25, the day of the run, I overturned two of them. For the frontier model, it had locked GPT-5.4 and I named GPT-5.6-terra. For the small-model lineup, I struck the three outdated ≤9B models and gave it a current menu, it picked the smallest tier, and the size tier became "smallest practical tier, total parameters ≤21B."

The preregistration is self-reported. In the public repository the preregistration and the results were committed at the same time, the original commit history was not kept, and you cannot independently verify which came first. This is an evidence gap of the book's own.

The numbers in the book point to specific files in two public repositories, smol-army and persona-panel, and you can rerun them. In the first draft of Chapter 4 the claim "cost-matched comparisons are a gap in the literature" was overturned by an independent channel check, which is to say opening a brand-new session and handing the question to a different model, and the account is in Chapter 4, section 4.5. The three status labels, verified, still exploring, and falsified, are used on the claims in Chapter 13 and in the living page ["The Honest Map in Full, and the Snapshot"](../honest-map.md).

**How to read**, five paths, depending on your situation.

- **Only two hours.** Enter through Start Here. Trace one number in an AI output you already have, and take the triage rule and the minimum check card with you.
- **You want AI to run experiments for you.** Read Chapter 2, then Chapters 6, 7, and 8.
- **You do research or analysis hands-on.** Read the main line, Chapters 4 to 10, one step per chapter.
- **You mainly accept other people's AI output.** Read Chapter 12, then Chapter 11, and use the four attack surfaces of Chapter 10 as an acceptance checklist.
- **You lead a team.** Read Chapter 3, then Chapters 14 and 15.

The map of the book's chapters is in Chapter 1, section 1.5.
