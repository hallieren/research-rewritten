# Chapter 6 templates · Test Plan Template + Confounder Checklist + Plan Red-Team Prompt

> This appendix is the complete fillable version of the three tools in Chapter 6.
> The order of use is fixed. Fill Template 1 first, run every line of Template 2 when you reach item 6, and run one round of Template 3 before you sign.
> On the two-day path, fill only items 2 and 5 of Template 1 and run one falsification rehearsal. Template 2 and Template 3 are for the full path.

---

## Template 1 · Test Plan (preregistration-style fillable version)

**How to use.** Fill it in and stamp a timestamp before you run anything; after sign-off, only appended change-log entries, no edits. Not filling every blank is fine. The blanks you cannot fill are exactly where you have not thought it through. Start the run with blanks still in it and they will fill themselves in along your preference once the results are out, which is the "degrees of freedom colluding with motive" of Chapter 6. For a field that does not apply, write "not applicable" and one line of reason. If the request bodies are a fixed file, for example, record the file hash in place of a random seed.

```text
# Test plan
Project: ____________   Drafted by: ____________   Draft date: ____________
Sign-off date: ____________

## 1 Question
The question this test has to answer (one sentence):
____________________________________________

## 2 Hypothesis H (the Chapter 5 output, copied as is)
Falsifiable statement: ____________________________________________
Scope (= the [conditions/basis] of the Chapter 5 sentence): ____________________
Falsification condition (what observation kills H): ____________________

## 3 Arm design
Main arm (my design): ____________________________________________
Baseline arm (control): ____________________________________________
  - Tuning/optimization budget the baseline gets: ______ (must equal the main arm; if not, write the reason)
Steelman arm:
  - The strongest opponent's sentence ("your result is really just ____"): ____________
  - The arm built to block that sentence: ____________________________________
Other arms (one line each, stating which alternative explanation it rules out):
  - ____________________________________________

## 4 Basis
Primary basis (how it is computed, down to the formula): ____________________________
Reason for making it primary (usually = the unit the final reader thinks in): __________
Sensitivity basis (listed separately, never mixed with the primary): ______________________
Commitment (copy as is, effective on sign-off): if the two bases reach opposite conclusions, report it honestly, no picking.

## 5 Criteria and falsification condition
What counts as a win (what number triggers it): __________________________
What counts as a loss (the falsification condition of item 2, written as a number): ____________
What counts as undecided (how to word it when neither is met): ________________________
Statistical test: ____________   Significance level: ____________
Sample size / repeats per configuration: ____________   Random seed: ____________
Stopping rule (when to stop running, set first, guards against "run until significant"): __________
Falsification rehearsal record (invent a set of numbers, confirm the criteria really rule against me): ____________

## 6 Contamination and confounder check
Run every line of Template 2. Lines that do not clear:
  - Line: ______   Disposition (mitigation / written into limitations): ______________

## 7 Filing and change log
Timestamp (method and time, git commit / email / preregistration platform): ____________
Change log (append only):
  - Date: ______   What changed: ______   Reason: ______
    Did this change happen after the results were seen: ______ (yes → related conclusions downgraded to exploratory)
```

**Self-check** (run through before signing):

- [ ] Is the falsification condition in item 2 empty, or written as "judged as a whole once the results are in"? That is not criteria, that is decoration. Go back to Chapter 5 and grind it again.
- [ ] Cannot find the steelman arm in item 3? Your control only proves "better than doing nothing." Ask once more. "If the result comes out as I want, what would the strongest opponent say?" Give that sentence an arm.
- [ ] Cannot fill the tuning budget field on the baseline arm? The review meeting in section 6.1 is waiting for you.
- [ ] Is the "stopping rule" in item 5 blank? "Run until significant" is one of the best hidden degrees of freedom.
- [ ] Skipped the falsification rehearsal? Watch it go red first. Criteria that have never been able to fail do not count when they are green.
- [ ] Does the criteria wording carry "a reasonable range," "as appropriate," "at discretion"? Every one of them is a backdoor. Turn it into a number.
- [ ] No timestamp? A plan with no timestamp cannot prove three weeks later that it was "locked in first."

**A filled-in example (fictional example).** This continues the JSON serialization library example on the question-sharpening card of Chapter 5. A flame graph shows serialization takes about 25% of request CPU. All seven items are filled below, which is what the full path looks like. On the two-day path, fill only items 2 and 5 and the falsification rehearsal record.

```text
# Test plan
Project: JSON library choice for the order service   Drafted by: backend engineer L   Draft date: 2026-12-15
Sign-off date: 2026-12-15

## 1 Question
On our requests, is switching to B worth one migration?

## 2 Hypothesis H
Falsifiable statement: B's serialization time is at least 30% lower than A's at both p50 and p99, and its output is byte-for-byte identical to A's.
Scope: request bodies sampled from production traffic, the current server type, current stable releases of A and B, benchmarked on their own.
Falsification condition: B's p99 drops by less than 10%, or the output for any sampled request differs from A's.

## 3 Arm design
Main arm: B, with date and float formats configured per its migration guide.
Baseline arm: A, with its current production configuration.
  - Tuning budget: half a day of configuration each for A and B, by the same person.
Steelman arm:
  - The strongest opponent's sentence: your result is really just "A ran on default settings, without its own acceleration option."
  - The arm built to block it: A with the acceleration option on, also given half a day. The main verdict compares B against this arm.
Other arms: none.

## 4 Basis
Primary basis: time per serialization, at p50 and p99, in microseconds.
Reason: a rollback is usually about tail latency, so p99 counts.
Sensitivity basis: CPU drop per request, = drop in serialization time × 25%.
Commitment: if the two bases reach opposite conclusions, report it honestly, no picking.

## 5 Criteria and falsification condition
What counts as a win: against the "A with acceleration" arm, B is more than 30% lower at both p50 and p99, and every output matches.
What counts as a loss: p99 drops by less than 10%, or any request's output differs.
What counts as undecided: a drop between 10% and 30%. Record "undecided," do not switch this time, and do not say B is slower.
Statistical test: none, 5 rounds per arm, take the median, judge by the thresholds above.
              Rounds interleaved (A, B, A with acceleration, repeat) against drift in machine state.
Significance level: not applicable, same reason.
Sample size / repeats per configuration: 500 request bodies, stratified by size, 5 rounds per arm.
Random seed: not applicable, the request bodies are a fixed file, record the file hash.
Stopping rule: exactly 5 rounds per arm. If the result is undecided, one extension to 10 rounds is allowed, once.
Falsification rehearsal record: invented p99, A default 120 microseconds, A with acceleration 80, B 74.
              B is only 7.5% below A with acceleration, a loss. B is 38% below default A, which would be a win without the steelman arm.
              The criteria can rule against me, pass.

## 6 Contamination and confounder check
  - Group D, line 1 (seen by a model): not applicable, no model involved.
  - Group D, line 2 (seen by your development process): tune configuration on Monday's request bodies, measure on Tuesday's.
  - Group F, line 2 (blinding): not applicable, no human judging.
  - Written into limitations: only a standalone benchmark, not the whole service in production. The effect of GC on p99 waits for the canary rollout.

## 7 Filing and change log
Timestamp: git commit to the team's decisions repo, commit ______
Change log:
  - Date: 2026-12-15   What changed: compatibility test list frozen at 12 cases, 3 each for dates and floats
    Reason: the plan red team pointed out the tests could be changed afterward   After the results were seen: no
```

Why it is filled this way. The official "3 times faster" comes from a load B picked itself, so H speaks only of "our requests." The compatibility clause comes from the second row of the controversy map in Chapter 4, Template 1. If the output changes, the release gets rolled back, so it goes into the falsification condition. The steelman arm is the heart of the plan. In the rehearsal B is 38% faster than default A and only 7.5% faster than A with acceleration. Without that arm you would misreport "B wins," when the right action may be "keep the library and turn on A's acceleration option." That arm is the review meeting of section 6.1, and it matches the self-consistency arm of the spine case. The answer is not unique in places. The 30% and 10% lines, the round count, and the sample size are this team's trade-offs, and the smaller serialization's share of total request time, the higher the win line should sit. The steelman arm is not a trade-off. Once the strongest opponent's sentence is written down, the arm cannot be skipped.

---

## Template 2 · Confounder Checklist

**How to use.** Run it line by line while filling item 6 of Template 1. The goal is not to tick every line, the goal is **honest disposition**. Tick what clears; for what does not clear, write a mitigation, or write it honestly into the limitations. An all-green checklist is itself suspect. You can let AI run your plan against this list line by line first (breadth is its strong suit), but the final tick on every line is yours. For a line that does not apply, write "not applicable" and one line of reason, and it does not count as a failure. In a project with no model in it, line 1 of group D is not applicable and line 2 still gets run, since tuning and measuring on the same data is human overfitting.

**A Baseline fairness**

- [ ] Did the baseline get a tuning/prompt-optimization budget equal to the main arm?
- [ ] Is the baseline's version/configuration the strong form of that method rather than a straw man (default parameters, an outdated version, an obviously suboptimal setting)?
- [ ] If the baseline is a number from someone else's paper, are the runtime environment and the data slice comparable to your main arm? Or should it be rerun?

**B Budget and basis alignment**

- [ ] Are the resources both sides consume (money / compute / number of calls / person-hours) measured on the same basis?
- [ ] Is the definition of "same budget" locked in? (Otherwise budget alignment is itself a degree of freedom to fiddle with afterward)
- [ ] Are the primary basis and the sensitivity basis listed separately, with a commitment to report both?

**C Alternative explanations**

- [ ] Have you listed at least three cheap explanations that "explain the same result without your hypothesis"?
- [ ] Does every cheap explanation point at an arm or a step in the plan built to rule it out?
- [ ] Does the cheapest explanation of all have an arm of its own? (The lesson of the spine case, the two-arm design of army vs frontier cannot tell "teaming works" from "spending works," and it takes the same-budget self-consistency arm to do that. The "same budget" label was later withdrawn, see Chapter 10, section 10.7)

**D Data contamination**

- [ ] Could the evaluation data have been "seen" by the model during training? (Public benchmarks, public survey data, question banks circulating online, treated as seen by default)
- [ ] Could it have been "seen" by your own development process? (Looking at the same validation set over and over while tuning = human overfitting)
- [ ] Is the contamination check a step written into the plan, or one line saying "should be fine"?

**E Criteria backdoors**

- [ ] Is the metric unique and set beforehand? (Counting several metrics equals picking the metric afterward)
- [ ] Is the data slice set beforehand? ("Significant on some subset" counts only when that subset was declared in advance)
- [ ] Is the exclusion rule for outliers set beforehand?
- [ ] Is the stopping rule set beforehand?

**F The measurement itself**

- [ ] Could the way scoring and judging works favor one arm? (The spine case ruling out LLM-judged tasks in Chapter 5 is exactly this line, judge preference would contaminate the measurement into a second research question)
- [ ] If there is a human judging stage, does the judge know which arm a sample came from? (Blind it wherever you can)

---

## Template 3 · Plan Red-Team Prompt

**How to use.** Use it the moment you believe the plan is final but have not signed it, since the earlier you take the beating the cheaper it is. The output is a draft list, not a ruling. Go line by line, what you adopt turns into a change to the plan, what you reject gets one line of reason on file (that rejection record becomes your ammunition at the defense later). Mind the division of labor. Red-teaming **conclusions** is Chapter 10's business. What gets red-teamed here is a **plan** that has not run yet.

```text
This is my test plan:

[paste the full plan, including arm design, basis, criteria]

Your job is to overturn it, not to improve it. Assume you are the reviewer
who least wants this conclusion to hold.

1 List every degree of freedom in the plan that "can still be moved after the results are in";
2 For each one, say which conclusion it would favor if adjusted after the fact;
3 Give one cheapest alternative explanation that, with the arm design unchanged,
  would produce the same result;
4 Point out which criterion's wording leaves a backdoor (words like "as appropriate," "a reasonable range");
5 Check the baseline arm. Is it the strong form of that comparison method? Where does it look like a straw man?
6 If you were to add one arm built to make trouble for my conclusion, which arm would you add and why?

Raise only problems specific enough to act on, no general methodology advice.
Output each one in three parts, "the problem → who it favors → how to fix it."
```

**Self-check** (run through when you use the red-team output):

- [ ] Did you adopt only the lines that were easy to hear? The ones that deserve the closest look are exactly the ones that irritate you.
- [ ] AI reported no serious problem? Do not take that as evidence the plan is solid. In the words of the living page ["The Honest Map in Full, and the Snapshot"](../honest-map.md), the most expensive flaws in a plan (unfair baseline, basis drift, a criteria backdoor) are exactly the kind it does not flag itself. When the red-team output is empty, the confounder checklist (Template 2) still gets run.
- [ ] Planning to reject a "new arm" it proposed? Write the reason for rejecting before you reject. What you cannot write out, you should probably adopt.
- [ ] Changed the criteria after the red team? Legitimate, and changing them at this moment is exactly the point. But the change still goes into the change log. Want to change them after sign-off and a different rule applies (see item 7 of Template 1).
- [ ] Only ran one round? Fix it and feed it another round, until a new round returns only old lines you have deliberately rejected.

**A filled-in example (fictional example, continuing the Template 1 example).** In a separate session with only the plan pasted, the red team returned 8 lines. 5 were adopted and 3 rejected.

- Adopted. The compatibility test list was not frozen, so a failing case could be dropped after the results, now frozen and logged as a change. "Configured per its migration guide" left a backdoor, so item 3 now lists the specific settings. A sample of 500 could miss the long tail of large objects, so it is now stratified by size. The half day of tuning did not say who tunes, now the same person. The interleaving order was not locked, now it is.
- Rejected. Adding an arm for "library C," because it is outside this question. Measuring whole-service CPU in production, because it cannot be done within the week, now written into the limitations. Switching to a significance test, because 5 rounds is too small a sample and threshold judgment is more honest.

You are done when every line is either "adopted" or "rejected with a reason," and none is left hanging.
