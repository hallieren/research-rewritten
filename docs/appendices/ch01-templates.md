# Chapter 1 templates · The "Is This Book for You" Self-Test

> How to use. Answer the seven questions below honestly, one by one, and score each by the rule it gives. Total time about one minute.
> This checklist is the self-test that the end of section 1.5 of Chapter 1 points to. It does not test your level. It tests your **situation**. The value of this book depends on whether a wrong answer from you really hurts something. The first six questions are scored. The seventh is not scored, and it decides how you read Part II.

## Self-test questions

**1. The last "conclusive output" you handed over (a report / analysis / judgment / review). If its core conclusion were wrong, what would happen?**
- Someone would make a costly decision based on it (spend money, set an architecture, launch a project, seek treatment, invest) → **+2**
- I would lose face, but no real decision depends on it → **+1**
- Nothing would happen → **0**

**2. Are you already using AI (or being asked to use AI) to produce this kind of content?**
- Yes, and the frequency is rising → **+2**
- Not yet, but colleagues / competitors / upstream suppliers are → **+1**
- Not at all, and not in the near term → **0**

**3. Have you received material with deep AI involvement (reports, reviews, due diligence) where the sender did not say so?**
- Definitely yes → **+2**
- Cannot rule it out → **+1**
- Definitely not (and I can say why I am sure) → **0**
- Hint: if you want to answer "probably not," that is "cannot rule it out," not "definitely not."

**4. Can you accept the premise that "verification takes work"?**
- Yes, I want the work made affordable, not made zero → **+2**
- I hope one day it will be reliable in one click → **0** (this book will disappoint you)

**5. Are you willing to accept honest but unsatisfying answers like "still exploring / nobody knows"?**
- Yes, I would rather have an honest map than a categorical one → **+2**
- I need a definite conclusion for every question → **0**

**6. Do you have a real, unsolved problem in hand right now that can carry the exercises through the book?**
- Yes, and I can write it as one sentence right now → **+2**
- No, but I want to find one → **+1**
- No, and I do not plan to → **0**

**7. Is your evidence something that can be rerun? (not scored)**
- Yes, code, data, a ledger that can be recomputed, and a bad run can be redone → the first-hand cases in the book have the same shape as your evidence, follow Part II as written
- Partly, for example I have data but the collection cannot be redone → read Chapter 3, section 3.6, check the five premises one by one, and convert wherever one breaks
- No, wet lab, one-shot interviews, clinical data → the steps still apply, but the shape of the case has to be converted, Chapter 3, section 3.6 is your exchange-rate table, read it before entering Part II

## Scoring

- **8–12 points.** This book is written for your situation. Pick the one of the five paths below that looks most like you and enter there. Before you pick, ask the two triage questions from Start Here, how much does a wrong answer hurt, and can you undo it. The answers decide whether you take the two-hour path or the two-day path on that route.
- **4–7 points.** This book is useful to you. Take the "Only two hours" path first, and switch to another path when a real problem shows up in your hands.
- **0–3 points.** What you need right now is probably a good search or Q&A tool, not this book. That is not a criticism. Paying verification cost for answers that hurt nothing is waste.

A filled example (fictional example).

> Lin, a backend engineer, has one week to decide whether to switch the service's JSON serialization library from A to B. B's official benchmark claims it is "3 times faster," and a wrong switch means rolling back one release.
> Q1 +2, the review decides on it whether to switch, and a wrong switch means a rollback. Q2 +2, the comparison of candidate libraries was drafted by AI. Q3 +1, whether B's comparison blog post was written by AI cannot be ruled out. Q4 +2. Q5 +2. Q6 +2, the one sentence is "does B bring p99 down on our real payloads, with byte-identical output." Total 11 points. Q7 is "yes," the benchmark can be rerun.
> Next, ask the two triage questions. A wrong answer means rolling back one release. The hurt is not small, but it can be undone. One of the two holds, so take the two-day path.
> The answer is not unique. Q2 and Q3 depend on your team. A team whose rollback takes minutes and affects no one can judge the hurt small and take the two-hour path.

The five reading paths, the same as in the preface and in section 1.5 of Chapter 1.

- **Only two hours.** Enter through Start Here. Trace one number in an AI output you already have, and take the triage rule and the minimum check card with you.
- **You want AI to run experiments for you.** Read Chapter 2, then Chapters 6, 7, and 8.
- **You do research or analysis hands-on.** Read the main line, Chapters 4 to 10, one step per chapter.
- **You mainly accept other people's AI output.** Read Chapter 12, then Chapter 11, and use the four attack surfaces of Chapter 10 as an acceptance checklist.
- **You lead a team.** Read Chapter 3, then section 11.7 of Chapter 11 and section 12.5 of Chapter 12, then Chapters 14 and 15.

## Self-check (Chapter 1 failure modes)

- [ ] I have not taken "AI can make scientific discoveries" (AlphaFold-style headlines) as a reason to believe "the AI report on my desk is reliable." No credibility passes between the two.
- [ ] I know a report's persuasiveness and its correctness are decoupled. To judge whether it is reliable, I look at the process that produced it, not at how smoothly the text reads.
- [ ] Before forwarding any AI output, I have picked at least one number that would change the conclusion and asked, "where did this number come from?"
- [ ] I have not abandoned the whole thing over one fabricated citation, and I have not signed and forwarded because it was "mostly right." Chapter 1 names both reactions.
