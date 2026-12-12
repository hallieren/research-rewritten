# Chapter 5 templates · Five-Step Question-Sharpening Prompt Set + Question-Sharpening Card

> How to use. Run the five prompts in order, and everything they produce lands on the question-sharpening card at the end. Budget one hour for the whole run. If you run well over, go back and read the "Over-sharpening" item in Chapter 5, section 5.8.

---

## Part one, the five-step question-sharpening prompt set

### Step 1, diverge candidates

**How to use.** Fill in your direction, the controversy map from Chapter 4, and your real constraints. Item 4 is the mirror-risk detector, do not delete it. For a decision at work, change 20 to 10, since the extra ones are mostly the same question in a different setting.

```text
My direction: [one sentence describing your vague direction].
Background: here is my controversy map: [paste or summarize: main camps / load-bearing papers / the real disagreement; with no map, write the main claims you have heard and where they disagree].
My constraints: [time budget] / [available data and hardware] / [the edge of my skills].

Generate 20 candidate research questions. Requirements:
1. Cover different grain sizes, from "worth a few weeks" to "worth an afternoon";
2. Cover different positions, at least 5 of them questions the opposition or a skeptic would ask first;
3. Attach to each question one line, "what evidence could refute it," and if you cannot write that line, do not list it;
4. At the end, mark separately which questions have most likely already been asked in the literature, and what the clue is.
```

### Step 2, score the three tests (AI as juror)

**How to use.** The scores are yours to give (0/1/2), and this prompt only makes AI take the other side and supply attack angles you missed. "Testable" is a veto.

```text
Candidate question: [paste one candidate question].

Attack it from three angles, with the strongest single objection for each:
1. Testability: is there any evidence that could kill it? If not, point out where it is a position rather than a question;
2. Worth answering: assume the answer is "yes," then "no," and what changes in action? If nothing changes, say it is decoration;
3. Affordable: under my constraints ([paste constraints]), what is the most expensive step on the road to evidence?

Attack only, do not patch. Patching is my job.
```

### Step 3, rewrite it falsifiable

**How to use.** Write it yourself first, and ask AI for three versions to revise only when you are stuck. Anything that cannot fill every slot in the pattern goes back to step 2.

```text
Rewrite the candidate question below into a falsifiable hypothesis, strictly following the pattern:

"Under [conditions/basis], the [measurable metric] of [subject], compared with [control], is [direction and threshold].
If [specific observed outcome] is observed, the hypothesis is falsified."

Candidate question: [paste].

Requirements:
1. Give 3 versions, thresholds from strict to loose;
2. For each version, state which slot was hardest to fill and what you assumed to fill it, since those assumptions are exactly what I will recheck by hand;
3. Do not use words that no observation can refute, such as "effectiveness," "possibility," "potential."
```

### Step 4, action rehearsal

**How to use.** Item 3 matters most, since middle outcomes are the likeliest to expose a hole in the hypothesis (this is how the cost clause of the Chapter 5 spine case got added).

```text
Hypothesis: [paste the falsifiable sentence from step 3].
Reader/decision maker: [yourself / your boss / the investment committee / a reviewer].

Rehearse:
1. If the answer is "yes," what does that decision maker do? How is it different from now?
2. If the answer is "no," what do they do? How is it different from now?
3. List 2-3 middle outcomes that are "neither yes nor no" (partly holds, holds at extra cost, holds only on a subset),
   and check each one, does my falsification condition have a verdict for it? Where it is silent is a hole in the hypothesis.
If the actions in 1 and 2 are the same, say so plainly, this question changes no action.
```

### Step 5, reality-check the resources

**How to use.** Let AI list the route and the costs. Whether it is walkable is your ruling. Accept only the shrink suggestions that do not change the nature of the question.

```text
Hypothesis: [paste the falsifiable sentence].
My resources: [time] / [budget and compute] / [available data] / [the skill range of me + AI].

Give me:
1. The shortest route from the hypothesis to the "specific observed outcome," listed step by step;
2. The biggest cost item at each step (time/money/difficulty of getting the data);
3. If the whole route exceeds my resources, give 3 ways to shrink it (shrink the task scope / shrink the metric / shrink the control),
   and mark each one, after shrinking that way, is the question still the same question.
```

---

## Part two, the question-sharpening card (fillable)

**How to use.** One card per complete run of the five steps. Sign it when it is filled, and pin it to the first page of the Chapter 6 test plan. An empty box is a step of the process not finished. A candidate that drops out can become one clause of the falsifiable sentence, so note it after the "Last one standing" box. The [conditions/basis] of the falsifiable sentence is the "Scope" of item 2 in Chapter 6, Template 1. The card is done when three things hold. The second line of the falsifiable sentence names an observation that counts as losing, the "yes" and "no" actions in the action rehearsal differ, and the resource check ticks one of the first two boxes. If the five steps end with no candidate clearing, ticking one box on the "If not walkable" line also counts as done.

```text
════════════ Question-sharpening card ════════════
Date: ____________  Project: ____________

[Direction] (raw material, vague is allowed)
____________________________________

[Candidate pool] (output of step 1)
- Total candidates: ____  Of them marked "already asked": ____
- Top three entering scoring:
  A. ________________________________
  B. ________________________________
  C. ________________________________

[Three-test scores] (0/1/2; a 0 on testable = veto)
              Testable  Worth answering  Affordable  Total
  Candidate A:   ___          ___           ___       ___
  Candidate B:   ___          ___           ___       ___
  Candidate C:   ___          ___           ___       ___
  Last one standing: ____ (fill in after step 3 through step 5)

[Falsifiable sentence] (output of step 3, both lines required)
Under __________________ (conditions/basis),
the __________________ (measurable metric) of __________________ (subject),
compared with __________________ (control), is __________________ (direction and threshold).
If __________________________________ is observed, the hypothesis is falsified.

[Action rehearsal] (output of step 4)
- Action if the answer is "yes": ______________________
- Action if the answer is "no": ______________________
- Are they different?  ☐ Yes (pass)  ☐ No (back to step 2)
- Middle outcomes and their verdicts (at least one):
  ____________________________________

[Resource check] (output of step 5)
- The most expensive step: ______________________
- Walkable?  ☐ Walkable  ☐ Walkable only after shrinking (what was shrunk: ________)  ☐ Not walkable
- If not walkable: ☐ Switch candidate  ☐ Back to Chapter 4 for a different battlefield  ☐ Shelve it honestly

[Sign-off] I ruled on this question. AI only supplied candidates and counterpoints.
Signature: ____________
══════════════════════════════════════════════════
```

### Self-check (tick each before submitting)

- [ ] My "question" has a finished state, and I can say under what conditions it counts as answered or falsified (otherwise it is a direction).
- [ ] The falsifiable sentence has no unkillable words like "effectiveness/possibility/potential" (wish-list hypotheses).
- [ ] The surviving candidate is my ruling, not AI's recommendation (this step has no cheap ground truth, and nobody answers for AI's recommendation).
- [ ] I read the "already asked" marks and confirmed the survivor is not among them (the mirror risk, AI candidates lean toward old questions in the corpus).
- [ ] If scoring relies on a measurement one side picked itself (an LLM judge, a vendor's own benchmark), I have confirmed that its preference will not contaminate the measurement into a second research question (if that cannot be done, change the task or the measurement).
- [ ] The action rehearsal covered middle outcomes, and the falsification condition has a verdict for every one of them.
- [ ] The whole run took about an hour. If it ran far over, I confirm I am not using sharpening to put off starting.
- [ ] Threshold numbers (ε and the like) have their reasons recorded, left for the final sign-off at the test design preregistration (Chapter 6).

**A filled-in example (fictional example, two-day path, continuing the JSON serialization library scenario of Chapter 4, Template 1).**

```text
════════════ Question-sharpening card ════════════
Date: 2026-12-14  Project: order service JSON library choice

[Direction] (raw material, vague is allowed)
Should we switch the JSON serialization library from A to B

[Candidate pool] (output of step 1)
- Total candidates: 20  Of them marked "already asked": 6 (how much faster B is on small objects, the official and community benchmarks both measured it)
- Top three entering scoring:
  A. On our real request bodies, how much lower is B's serialization time than A's
  B. After switching to B, is the output byte-for-byte identical to A's
  C. After switching to B, how much does the whole service's CPU per request drop

[Three-test scores] (0/1/2; a 0 on testable = veto)
              Testable  Worth answering  Affordable  Total
  Candidate A:   2            2             2         6
  Candidate B:   2            1             2         5
  Candidate C:   2            2             0         4 (measurable only in a canary release, not doable within the week)
  Last one standing: A. B is folded into the falsification condition. It cannot settle switch or not on its own, but it decides whether we roll back

[Falsifiable sentence] (output of step 3, both lines required)
Under request bodies sampled from production traffic, the current server type, current stable releases of A and B, B configured for date and float format per its migration guide, benchmarked on their own (conditions/basis),
the serialization time at p50 and p99 (measurable metric) of the B library (subject),
compared with the A library (control), is at least 30% lower on both, with output byte-for-byte identical to A's (direction and threshold).
If B's p99 time dropping by less than 10%, or any sampled request's output differing from A's, is observed, the hypothesis is falsified.

[Action rehearsal] (output of step 4)
- Action if the answer is "yes": schedule the migration, canary one instance first
- Action if the answer is "no": do not switch, keep A
- Are they different?  Yes (pass)
- Middle outcomes and their verdicts (at least one):
  B is faster, but the date format changed. The original sentence was silent, so "output byte-for-byte identical" was added. A loss.
  B's p50 drops 40%, p99 only 6%. The original sentence only named the average, so p99 was added. A loss.
  The drop lands between 10% and 30%. Undecided, do not switch this time, and do not say B is slower.

[Resource check] (output of step 5)
- The most expensive step: sample request bodies from production and scrub them, about half a day
- Walkable?  Walkable only after shrinking (what was shrunk: sample 500 requests, not ten thousand. The question is the same, the interval is just wider)
- If not walkable: does not apply

[Sign-off] I ruled on this question. AI only supplied candidates and counterpoints.
Signature: backend engineer L (fictional)
══════════════════════════════════════════════════
```

Why it is filled this way. The 30% line comes from the flame graph. Serialization is about 25% of request CPU, so a 30% drop works out to about 7.5% per request, and the team judged that less than that is not worth a migration. This is a trade-off, not a theorem, and the smaller serialization's share, the higher the line should sit. The community benchmark's 1.3 times in Chapter 4 works out to about a 23% drop in serialization time, below 30%, so the private odds before starting were "probably no switch." That is only intuition, and the data has to rule. The compatibility clause and the p99 clause both came out of the action rehearsal, the same move as adding the cost clause to the spine case in Chapter 5, section 5.5. The answer is not unique in places, the three thresholds, and whether candidate B is folded in as a clause or kept as a second question. What cannot be missing is the two-line falsifiable sentence and one number that counts as losing. This falsifiable sentence is copied as is into item 2 of Chapter 6, Template 1.
