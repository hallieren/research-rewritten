# Preface · How This Book Was Made

!!! info "Chapter companion"
    💻 [`code/smol-army`](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/) · 💻 [`code/persona-panel`](https://github.com/hallieren/research-rewritten/tree/main/code/persona-panel/)

You have probably just read a report written by AI, thought it looked better than the last one you wrote by hand, and stopped with your hand over the forward button. AI drove the cost of producing plausible to the floor. A report with a clean structure, full citations, and confident wording went from three weeks to three hours. The cost of reliable barely moved. This book teaches the process that turns the first into the second, and it teaches you to have AI run experiments for you.

This book is for people who want to use AI to solve research and development problems at work, ordinary engineers, analysts, researchers, and other professionals included. Every first-hand case in the book is a computational experiment that can be rerun. If your evidence is wet lab, fieldwork, one-off interviews, or clinical data, the steps still apply and the shape of the case has to be converted, and **the conversion is your job**. Chapter 3, section 3.6 gives a conversion table.

**How to read**, five paths, depending on your situation.

- **Only two hours.** Enter through Start Here. Trace one number in an AI output you already have, and take the triage rule and the minimum check card with you.
- **You want AI to run experiments for you.** Read Chapter 2, then Chapters 6, 7, and 8.
- **You do research or analysis hands-on.** Read the main line, Chapters 4 to 10, one step per chapter.
- **You mainly accept other people's AI output.** Read Chapter 12, then Chapter 11, and use the four attack surfaces of Chapter 10 as an acceptance checklist.
- **You lead a team.** Read Chapter 3, then section 11.7 of Chapter 11 and section 12.5 of Chapter 12, then Chapters 14 and 15.

The map of the book's chapters is in Chapter 1, section 1.5.

How this book was made is stated here as it happened. **AI took a deep part in writing and checking this book.** The book has two experiments, the spine case (a team of small open-source models vs a single frontier model, where frontier means the strongest commercial large models of the moment) and the subplot case (can AI personas replace interviews with real people). I delegated their design and execution to an AI agent, which the book calls the managing-editor agent. I kept the veto and reviewed the records afterward. In the spine case, on 2026-07-18, it settled four things under that authorization and wrote them into the preregistration, the hypotheses and criteria locked in and filed before the run. The four were how large a score gap still counts as a tie, how cost is counted, how small the small models are, and which frontier model to use and when to lock it. On 2026-07-25, the day of the run, I overturned two of them, the frontier model and the small-model lineup. The exact values and changes are in Chapter 6, section 6.6.

The preregistration is self-reported. In the public repository the preregistration and the results were committed at the same time, the original commit history was not kept, and you cannot independently verify which came first. This is an evidence gap of the book's own.

The numbers in the book point to specific files in two public repositories, smol-army and persona-panel, and you can rerun them. The book's own claims have been overturned too. The first draft of Chapter 4 had the claim "cost-matched comparisons are a gap in the literature," where cost-matched means both sides spend about the same money before their scores are compared. It was overturned by an independent channel check, which is to say opening a brand-new session and handing the question to a different model, and the account is in Chapter 4, section 4.5. For the book's main claims, Chapter 13 and the living page ["The Honest Map in Full, and the Snapshot"](../honest-map.md) give each one a status, verified, still exploring, or falsified.
