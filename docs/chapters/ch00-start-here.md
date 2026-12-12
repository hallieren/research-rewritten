# Start Here · A Two-Hour Win

!!! info "Chapter companion"
    💻 [`code/smol-army`](https://github.com/hallieren/research-rewritten/tree/main/code/smol-army/)

> This chapter skips the argument and starts with your hands. Two hours from now you will hold a number you traced to the bottom yourself, a rule that decides how heavy the process should be, a five-step card, and a one-sentence real problem you picked yourself, none of it needing code. Readers who want to run an experiment themselves will find one in the middle, for a few cents, and readers who don't run it can read the stored results.

---

## Trace one number first

Install nothing. Find the most recent AI output you have at hand, a research report, a piece of data analysis, a one-page technology recommendation, any of them. There is one requirement. It contains numbers, and someone will make a decision from it.

1. Pick the one number that most affects the decision.
2. Give yourself ten minutes to trace its source to the bottom. If the report has a citation, open the citation. If it has none, ask the AI where the number came from, then go and look in the place it names.
3. When the ten minutes are up, you will have landed on one of three outcomes. The source is found and the number matches. The source is found, but it does not say this, and the basis, the year, or the scope is off. The source cannot be found.

On the first outcome, the number can be used for now. On the other two, it is a lead for the moment and cannot enter anyone's decision.

> **Fictional example.** A backend engineer gets a one-page technology recommendation written by AI. It says to switch the service's JSON serialization library from A to B, on the grounds that "B is 3 times faster." He traces the number to the benchmark page on B's official site. The number is there, but it measures serialization only, on single 1 KB objects, while his service mostly deserializes objects of tens of KB. That is the second outcome, the basis is off. "3 times faster" drops to a lead, and before it enters the decision it has to be measured on his own requests.

Most people who do this exercise for the first time land on the last two. That does not mean AI is useless. In ten minutes it wrote what you could not write in three days. It means one thing. How smoothly an output reads and whether its numbers hold up are two separate matters. This book calls the first **plausible** and the second **reliable**. The whole book is about doing work at AI's speed while turning what is plausible into what is reliable.

## Triage, two questions first

Tracing one number takes ten minutes. Tracing every number in a report takes a full day. Not everything deserves a full day, so triage before you start.

> Before you start, ask two things. **How much does a wrong answer hurt, and can you undo it.**
>
> - Small hurt, and you can undo it. Take the **two-hour path**. Run the minimum check card, or let an agent run one round against a check you set (Chapter 2).
> - Big hurt, or no way back, one of the two. Take the **two-day path**. Write one question that can be overturned and the number that counts as losing, run a mock and then a small pilot, put the result through the three interrogation questions, and hand over a one-page memo.
> - Big hurt, and no way back. Take the **full path**. Chapters 4 to 10 with no step skipped, plus a red team.

If some words in the two-day path mean nothing to you yet, that is fine. Each has its own chapter, the mock and the pilot in Chapter 7, the three interrogation questions in Chapter 8, the memo in Chapter 9, the red team in Chapter 10.

A scale for the two questions. If a routine rollback of one release or one correction email takes it back, you can undo it. If the on-disk data format has changed, the money is paid, or it is published and being cited, there is no way back. "How much it hurts" has no universal scale. Set it once for your team, then use it. Take the JSON serialization library switch. If a wrong switch costs only a routine few-minute rollback of one release, and your team counts one rollback as small hurt, take the two-hour path. In the examples of later chapters, that team judges the hurt as not small and takes the two-day path. If the data written to your store changes after the switch to B, for example large integers silently turned into floats, there is no way back, so take at least the two-day path.

This rule is not this book's invention. It is what a number of engineering practitioners each described in the second half of 2026, and everything cited here is reported by others. Kent C. Dodds sorts changes into one-way doors and two-way doors, where a one-way door is the kind that is expensive to undo (a personal practice, uploaded 2026-12-02, <https://www.youtube.com/watch?v=Zo4hSRXD1Ww>). Dex Horthy admits to overdoing it and spending six hours on one spec (uploaded 2026-11-23, <https://www.youtube.com/watch?v=-NFMsM2y0Vk>). A nine-person team at Aviator dropped the practice of writing a full spec first, and now writes only the intent and the acceptance criteria, then reviews evidence (self-reported, the speakers sell a related tool, uploaded 2026-12-04, <https://www.youtube.com/watch?v=Hs6nyeN5-bw>). What the three share is that heavy process is kept for what cannot be undone.

## One card, the whole two-hour path

> 1. **Where is this output going.** It stays on your desk, it enters someone else's decision, or it is load-bearing (a wrong answer hurts a person, money, or a decision, and is hard to undo).
> 2. **Sample 5 sources at random**, citations or numbers. For each, confirm two things. It exists, and it says what it is cited as saying.
> 3. **Ask another channel for the weakest point.** Open a fresh session or use another model, give it only the output, do not say which answer you hope for, and ask which claim is weakest and what evidence would overturn it.
> 4. **Accept only three results for each claim you check**, confirmed, falsified, or undecidable. Undecidable is not a pass.
> 5. **Write one line** saying what was checked and what was not. The line travels with the output.

This is **the minimum check card**. The exercise you just did is its step 2, with one source sampled. Why each step is set the way it is, and when the card is not enough, is Chapter 12. For now copy it down, and use it once on the next AI output that reaches you.

Checking takes effort, and that is said up front. Hrishi Olickel of Southbridge cleaned a public campaign-finance dataset with a budget set in advance at 800 dollars. The job came to 795, of which 545 went to checking and 128 to first answers, and in his words "Checking cost about four times as much as doing" (reported by others, a method in use, the speaker sells a related tool, uploaded 2026-10-12, <https://www.youtube.com/watch?v=Fa3hQVIKShw>). That is what the triage rule is for. It puts the effort of checking where it is deserved.

## Want to run a number yourself, optional

The three sections above need no code. The install and the run in this section are optional, for readers who want to run an experiment with their own hands. Without running it you can still follow the last three sections of this chapter, and it does not hold up the later chapters.

The book's spine case, the main case that runs through the whole book, chases one question. **Can a team of small open-source models tie a single frontier model?** Frontier here means the strongest batch of commercial closed-source models of the moment. Companies that believe "yes" are saving money, companies that believe "no" are paying the bill, and the research literature has not settled the fight. Here we run the most naive version, no team, one small model alone against the frontier.

The materials list has three items.

- A computer that can run Python. The models all go through APIs, no GPU needed.
- Two API keys, one for OpenRouter (calls the open-source small model) and one for OpenAI (calls the frontier model).
- A budget of a few cents.

You can read this section without running code, or without any keys. The repository keeps the raw results of the run in `results/demo_naive.jsonl`. Each line is one model answering one problem, `score` 1 means all tests passed and 0 means they did not, `usage` is the token count, and the code the model wrote is not stored. Read along the four steps below, and at Step 4 count how many scores of 1 each model has yourself. If you count 19 and 20, you are keeping up.

From installing the environment from zero to seeing the score, budget two hours, of which the machine's actual working time is a small fraction. If the last time you set up a Python environment was under someone else's guidance, double the budget. The first time you get any unfamiliar toolchain running, getting stuck is normal, and it has nothing to do with how smart you are. Before you run, spend 15 minutes on the check below.

> **The 15-minute pre-run check**
>
> - [ ] OpenRouter account registered, API key in hand
> - [ ] OpenAI account registered, API key in hand
> - [ ] $1 loaded on each (the demo spends a few cents, but a zero balance stalls on the first problem)
> - [ ] Python 3.11+ and uv installed (uv is the package manager this book uses throughout, `uv --version` prints a version number)

The item on the check most easily underestimated is the third. Both platforms require a foreign credit card, and in some countries and regions that gate is harder to pass than every technical step after it combined. There is one way around it that costs you the book's exact numbers and nothing else. Each contestant's endpoint is three lines in `config/run.toml` (`id`, `base_url`, `key_env`), so any OpenAI-compatible service you can pay for, or a small model served on your own machine, can stand in for either side.A local model needs no key, but the environment variable named by `key_env` still has to be set, to any value. Make sure both sides connect first. The script writes results only after both sides finish, so if one side fails, the other side's run is lost.

Two more defaults in the toolchain. First, package management uses uv, not conda or pip, and the repository README guarantees only the uv path. Second, the `export` line that sets environment variables comes from macOS/Linux. On Windows use `set` instead, or `$env:` in PowerShell.

Then, four steps.

**Step 1, install the environment.** Pull down the book's companion repository smol-army (at <https://github.com/hallieren/research-rewritten/tree/main/code/smol-army>), install uv, and set the two keys as environment variables. The README has a one-line export instruction, copy it as is.

**Step 2, get the problems.** The exam is HumanEval+, a code generation benchmark. The plus sign means it added more test cases on top of the original problems, and the problems are the same set. Each problem gives a function description, the model writes the implementation, passing the test cases counts as right, failing counts as wrong, and scoring needs no human opinion. We take the first 20 problems of the dataset. Run `uv run python scripts/fetch_data.py` to download the problems into the `data/` directory, and this step needs no key.

**Step 3, each contestant answers once.** On the small-model side is gpt-oss-20b, a 20B open-source model whose weights anyone can download. The frontier side's model has most likely been replaced by the time you read this. Swap in the frontier of your day, which is one line, the `id` under `[models.frontier]` in `config/run.toml`. The number will change, and the seven-item list coming up will not. This run used GPT-5.6-terra. Each problem gets one chance, single-shot, one call only, no retries, no rerun on failure, no ensembling, no merging answers from several models. The core loop is these few lines.

```python
for it in items:
    text, usage = llm.chat([{"role": "user", "content": it["prompt"]}], seed=0)
    score = tasks.score("code", tasks.extract_code(text), it)
```

**Step 4, count the score.**

```text
$ uv run python scripts/demo_naive.py
...
gptoss: 19/20
frontier: 20/20
```

Done. This is the number the run really produced on 2026-07-25, and the raw results sit in the repository at `results/demo_naive.jsonl`.Your own run is written to `results/demo_naive_rerun.jsonl` and does not overwrite it. If you ran along and your score does not match 19/20, do not rush to doubt yourself. Remember that feeling. Item 2 on the list is there to serve it.

## 19 to 20

![Naive demo result, gpt-oss-20b 19/20, frontier 20/20, one point short of a tie, but don't trust this number yet](../assets/images/demo-19-20.svg)

Pause a second and look at what this number says.

GPT-5.6-terra was one of the strongest models money could buy on the day of this run (2026-07-25, and newer generations have shipped since), and priced per token it cost tens of times what the small model did. gpt-oss-20b is a 20B model with open weights that anyone can download. Twenty problems, one point apart.

If you are the person your manager asked "can we bring inference cost down," this number looks like the answer. **The small model looks like it can tie.** Make one slide, put this 19 to 20 on it, and Wednesday's review will go very well.

The first reaction to those two lines of output is excitement. That excitement is right. It means you have hit a question worth being serious about. The word "looks," though, is the book's number one enemy. Everything in this demo stops at **plausible**.

Before sending this number to anyone, write a list. **This conclusion, where I don't trust it yet.** Don't read on yet. Write for five minutes yourself, then check against the seven items in the next section. The ones you missed are where you need the later chapters most.

## Slam the brakes, seven "don't trust it yet" items

The seven items below are all real defects of this demo. Not one is a straw man.

1. **Too few problems.** With 20 problems, one problem is 5 percentage points. The gap between 19/20 and 20/20 looks exactly like one swing of luck, and the eye cannot tell them apart. How many problems are enough, and how to compute a gap so it counts, is the statistical debt of Chapter 8.
2. **Each problem answered only once.** A single sample, no repeats. Rerun at another time and does the number change? I do not know, I did not rerun. If you got 18/20 or 20/20, neither is a surprise. The repeat count and the seed should be locked in before the run, Chapter 6.
3. **Cost not accounted for.** "Tie" is a price word. Frontier tokens cost tens of times more, but how much more, and how many cents each side spent, I did not compute. The `usage` field sits right there in the results file, and I did not read it. A "tie" with no price tag means nothing. The cost basis is set in Chapters 5 and 6.
4. **Only one subject tested, and possibly a leaked one.** No task outside code generation was touched. HumanEval is also one of the best-known code benchmarks, and most likely sits in both models' training corpora. Testing memorized problems tests memory, not ability. How to pick tasks and how to check for contamination, Chapter 6.
5. **No control arm.** When a team really gets formed later and the score really rises, does the credit go to "teaming up" or to "spending a few more samples"? A control arm is the group in an experiment set up to rule out one alternative explanation. The group missing here is "same budget, let one model answer several times and take the majority." Without it, the two explanations cannot be told apart in the numbers. How to design the control arm, Chapter 6.
6. **Nobody reviewed the scorer.** The scoring code was written in passing. It says 19, so it is 19? One problem misscored and the whole story gets told differently. The scorer is code too, and code has bugs, Chapter 7.
7. **The first 20 problems are laziness, not sampling.** Who says the first 20 problems of a dataset represent the whole dataset? The hand of whoever arranged them hides in the problem order. The sampling rule should be locked in before the run, Chapter 6 again.

Count them and you will see that most of these seven debts are booked to the same account. **The rules were not locked in before the experiment ran.** That is no coincidence. Every chapter that follows repays a few of them, and this list is the roadmap of the whole book.

## This is not a death sentence for the demo

To be clear. After the seven items were listed, this demo was not deleted, and running it was no loss. **An experiment that takes one coffee's worth of time should be run.** It cost 4 cents in total. The arithmetic takes the token counts from the `usage` field in the results file and multiplies by the list prices in the repository's config/prices.toml, checked on 2026-07-25. The frontier side 4.0 cents, the small-model side 0.14 cents. Roughly 30 times apart. This is a simulated account at list price, not a bill, and Chapter 10 will find its deviation on the bill basis. Yes, that is the debt item 3 on the list owes.

Those 4 cents bought three things. A question worth being serious about. First-hand feel, what the two models' APIs look like and what HumanEval+ problems look like. And a code starting point that every serious experiment later reuses. Only one extra thing was done. In the repository it is labeled "not preregistered." Preregistration means locking in, before the run, the claim to be tested and the standard for right and wrong. This demo locked in none of that, so this number may only inspire questions, never support conclusions.

There is only one wrong way to treat the demo, which is to run it and go make slides. Between "looks like a tie" and "dare to sign off at the review" lies a whole process. The question has to be sharpened into a falsifiable hypothesis, a judgment the results can overturn. The criteria have to be locked in first, meaning what counts as right and wrong is decided before the run. The experiment has to run reproducibly. The ghosts in the results have to be dragged out one by one. The conclusion has to be written as a deliverable that survives being taken apart. And at the end someone has to beat it up hard. That process is the main line of this book. This demo is the first act of the spine case. Chapters 4 to 10 each push it one gate further, and every item on the seven-item list gets settled along the way. One sentence on the ending first. It is not pretty, none of the three task families gives a clean "can tie", and the process is written out in Chapters 8 to 10.

## One thing while you are here, pick your real problem

Watching someone else run experiments will not teach you to run experiments. While you are here, pick a problem of your own. There are only three criteria. If the answer is wrong, something real gets hurt. All you have right now is a "plausible" answer. Within the next two or three months you really have to take a position on it.

What it looks like in a few different trades.

- **Technology selection**, "Should the retrieval layer be swapped from the current design to a vector database?"
- **Troubleshooting**, "p99 latency got worse last week. Was it that dependency upgrade?"
- **Data analysis**, "Did retention fall because the new users are different, or because of the redesign?"
- **Market research**, "Will target users really pay $20 a month for this product?"
- **Policy argument**, "Does the new 'three days a week back in the office' rule have evidence behind it?"
- **Academic topic**, "That line in my thesis proposal, 'A regulates B through some pathway,' how far does the existing evidence carry it?"

Write your problem as one sentence, check it against the three criteria one by one, and if all three hold you have picked it. Stick it to the edge of your screen. From Chapter 4 on, every chapter ends with a "Swap in your project" block that translates the step the spine case just took into a concrete action on your project, and this sentence is what it acts on. When you finish this book, what you hand over is a real project that has been run through once in full, not a reading reflection.

**Want an agent to run it with you?** Paste the block below into Claude Code, Codex, or any coding agent:

```text
Clone https://github.com/hallieren/research-rewritten, go into code/smol-army, run uv sync --extra dev and uv run pytest,
then run uv run python scripts/fetch_data.py to download the problems, then run uv run python -m smol_army.run --mock to walk the whole chain offline, and show me the output verbatim.
Then open results/demo_naive.jsonl and src/smol_army/tasks.py, and explain to me, following the four steps in Start Here, how one code problem gets scored 1 or 0.
Do not total the score for me, I want to count the 19 to 20 number myself.
If I have OPENROUTER_API_KEY and OPENAI_API_KEY configured, wait until I say go before running uv run python scripts/demo_naive.py,
it will cost a few cents. The seven-item "don't trust it yet" list is mine to write, do not write a single item for me. If any command errors, stop and show me the output.
```
