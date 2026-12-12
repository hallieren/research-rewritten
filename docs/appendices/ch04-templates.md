# Chapter 4 templates · Controversy Map Prompt + Paper Card + Frontier-Layer Subscription Rules + Coverage Checklist

> How to use. The four tools match the three-layer intake workflow of Chapter 4. The map layer uses Template 1, the skeleton layer Template 2, the frontier layer Template 3, and Template 4 runs before you close out. Budget one afternoon for the whole first round.

---

## Template 1 · Controversy Map Prompt (map layer)

**How to use.** Fill in the field and your specific question, and use the output as a first-draft map. The hard step cannot be skipped. Every paper AI lists, confirm one by one at Semantic Scholar / Google Scholar that it exists (about twenty minutes). This is the only cordon between you and "a castle in the air built out of fabricated citations." When the evidence is not papers, replace "papers" in the prompt with "records" and "venue" with "location (a link or a file)".

```text
I need to master a field, starting with a map. Field: [your field].
My specific question is: [the question you need to answer].

Give me:
1. The 3-6 main positions/camps in this field, and each one's core claim;
2. 2-3 representative works per camp (title, authors, year, venue);
3. The real points of disagreement between camps, not differences in wording, substantive conflicts of the form "if A is right, B is wrong";
4. The 1-2 disagreements most relevant to my question.

Requirement: list only papers you can give a real source for; mark anything you are unsure exists as "unsure".
```

The controversy map table (fillable version; rows are claims, and every paper you read afterward gets filled in):

```text
| Claim | Papers that support it | Papers that oppose it | Substance of the disagreement |
|---|---|---|---|
| ____________ | ____________ | ____________ | ____________ |
| ____________ | ____________ | ____________ | ____________ |
```

**A filled-in example (fictional example).** The scenario is the same as the example in Chapter 3, Template 1, switching the JSON serialization library. The evidence is not papers. It is the official benchmark, a community benchmark, issues, and the migration guide, so "papers" in the header becomes "records".

| Claim | Records that support it | Records that oppose it | Substance of the disagreement |
|---|---|---|---|
| B is 3 times faster than A | B's official benchmark page | An independent community benchmark, only 1.3 times faster on large, deeply nested objects | The multiple depends on the shape of the objects, and the official page tested small, flat ones |
| Switching to B clearly saves our service CPU | Inferred from B's official benchmark | Our own flame graph, serialization takes about 25% of request CPU | If B really is 3 times faster, the request side saves at most about 17%; at the community benchmark's 1.3 times, only about 6% |
| Switching to B does not change the output | B's migration guide says "API compatible" | Two reports in the issue tracker, the output format of floats and dates changed | Does "compatible" mean the interface is compatible, or the output is identical byte for byte |

The engineer's question lands in the first row, which kind of object our service's load looks like. The second row decides whether the switch is worth it. The share saved = the serialization share × (1 − 1/multiple), and the 25% is fictional, so put in the number from your own flame graph. The third row does not decide whether B is faster. It decides whether the switch might need a rollback. The rows can be written in more than one way, as long as each row is a claim some record could overturn. You are done when two things hold. Every record in the table has been opened and checked to say what it is cited as saying, and at least one row states an "if A is right, B is wrong".

## Template 2 · Paper Card (skeleton layer)

**How to use.** Generate one card for every load-bearing paper (each camp's representative works, the repeatedly cited sources, the empirical studies tied directly to your question, usually five to fifteen of them). The last field is always left blank, and you fill it by hand after reading the key passages of the original. A card where you filled in "how much I believe it" is your own judgment. An AI summary is only a compression of somebody else's.

```text
Read this paper and distill it in the format below, no embellishment:
- Core claim (one sentence, in the paper's own wording)
- Evidence (what experiment/data/task, at what scale)
- Where the claim applies (limits the authors admit, in the limitations section and hidden in footnotes)
- Which prior work this paper refutes or depends on
- [Blank] How much I believe it:
```

**A filled-in example (fictional example, continuing the scenario of Template 1).** When the evidence is not papers, the paper card becomes a record card. This card covers B's official benchmark page.

```text
- Core claim: B serializes 3 times as fast as A (the official page's own words, "3 times faster")
- Evidence: one benchmark script on the official page, a batch of small, flat objects, single-threaded
- Where the claim applies: the page does not say how deeply the objects nest, or whether A's built-in acceleration option was on
- Which prior work this paper refutes or depends on: it compares against the previous major version of A
- [Blank] How much I believe it: I believe it for small, flat objects. For our service I do not believe it reaches 3 times. Our load is large, deeply nested objects, and I have not run it on our own data.
```

"How much I believe it" has more than one right answer. Write a degree and one reason, and point the reason at a raw record you have read or a check you have not done yet. Writing only "fairly sure" does not count as filled in.

## Template 3 · Frontier-Layer Subscription Rules

**How to use.** Set it up once after the map is built, then run it a fixed half hour every week. The admission criterion is locked in. Without a rule that permits letting things flow past, chasing the frontier is nothing but anxiety. A one-off decision (made within a few days and not followed afterward) does not need this layer.

```text
1 Citation alerts: at Google Scholar / Semantic Scholar, set citation alerts for
  [3-5 load-bearing papers]. Whoever cites them may be shaking or reinforcing your map.
2 Weekly scan prompt (fixed output format):
  "This is my controversy map: [paste]. This is this week's new literature: [paste search results].
   Output in three columns: new evidence relevant to the map / signals the map needs changing / noise I can ignore."
3 Admission criterion (locked in): a new paper is worth entering the skeleton layer if and only if it could
  change who wins a row of the controversy map. Let the rest flow past.
```

## Template 4 · Coverage Checklist (before you close out)

**How to use.** The blind spots of a single search path are systematic. Before you close out, go through the four-way cross-check one item at a time. AI never volunteers "I missed a community". The only antidote is this step, not a cleverer prompt.

- [ ] **Keyword multipath**: have AI generate 5-8 sets of search terms from different terminology systems (the same thing goes by different names in different communities), and run a round on each;
- [ ] **Citation graph**: start from the load-bearing papers and walk one layer forward (who cited it) and one layer backward (who it cited);
- [ ] **Reverse test**: ask AI "if one paper could overturn my current map, what would it most likely look like and which community would it sit in", then go search whether it exists;
- [ ] **Human anchor**: take the controversy map to someone who really knows the field and ask "what did I miss".

You are done when each of the four paths has one line of result, and at least one path brought back something not on the map or says "none found". "None found" is a valid result, a blank is not.

**A filled-in example (fictional example, continuing the scenario of Template 1).**

```text
- [x] Keyword multipath: besides "JSON serialization benchmark", also searched "databind performance",
      "A acceleration module", "B migration float format". Brought back one thing not on the map: A has
      a built-in acceleration option, and the community benchmark ran A with it off.
- [x] Citation graph: backward, the benchmark repo linked from the official page compares against the
      previous major version of A. Forward, who links to the official benchmark, which led to the two format reports in the issue tracker.
- [x] Reverse test: asked "what record could overturn this map", answer "B allocates more memory on large objects, and p99 gets worse".
      Searched, found nothing. Logged "none found", left for the later validation to measure.
- [x] Human anchor: asked the colleague who ran the last library migration, who said "our date fields use a custom format, check that first".
```

---

### Self-check (tick each item before you hand over the map)

- [ ] **Fabricated citation**: has every paper AI listed been confirmed to exist in an academic search engine? The title is plausible, the authors are common names, the journal is real. A paper that does not exist is AI's most typical invention.
- [ ] **Misremembered title**: for a citation you wrote from memory, did you go back to a first-hand source and check the title word by word? A title off by one word is, in search and under someone else's check, a paper that does not exist. The inventor is not necessarily AI, it can also be your memory.
- [ ] **Secondhand drift**: has every claim entering a decision been checked against that passage in the original? Each hand it passes through drops a little of the qualifier, and the qualifier is exactly the part judgment needs most.
- [ ] **The coverage illusion**: did all four paths of Template 4 really run? A fluent, complete answer is not complete coverage, especially when you want a "gap", where AI only wraps it to look more real.
- [ ] Does the controversy map hold at least one line of "if A is right, B is wrong"? A map with no disagreement usually means you have not found the battlefield yet.
