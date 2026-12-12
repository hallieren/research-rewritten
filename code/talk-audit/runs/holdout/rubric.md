# Rubric v1

You are reading the transcript of one conference talk. Answer four yes/no questions about it.
Read the whole transcript, including demos and audience Q&A. Use only the transcript, not the
title and not any summary.

First, decide in one phrase what the talk advocates: the method, product, or practice the
speaker wants the audience to adopt. Q1, Q3 and Q4 are all about that thing.

For every "yes", give one short verbatim quote from the transcript (at most 200 characters,
copied exactly, timestamps removed) that supports the answer. For every "no", the quote is "".

**Q1 outcome_number.** Does the speaker report at least one number that measures a result of
the method, product, or practice the talk advocates, from their own work? A result is quality,
accuracy, speed, cost, error rate, time saved, or a comparable outcome. Do not count scale
descriptions (users, tokens, repositories, team size), list prices, numbers quoted from someone
else's study, or hypothetical numbers.
- The number must be about the thing this talk advocates. A benchmark score for an older or
  different project that the speaker tells as background is "no".
- "Their own work" means the speaker or their team measured it. A story about how fast some
  other person built something is "no".

**Q2 comparison.** If Q1 is yes, is at least one such number given against a comparison, such
as before and after, a baseline, a control, a competitor, or a human? If Q1 is no, Q2 is no.
The comparison can sit in a different sentence from the number, for example "the usual way
takes minutes" earlier and "ours takes under a second" later. Then quote either side.

**Q3 seller.** Does the speaker's organisation sell the product or service the talk advocates?
An employee presenting an internal practice at a company that does not sell it is "no".
- Working at a company that sells something is not enough. If the talk teaches ideas, lessons,
  or a general practice, and the company's product is only named as the speaker's employer or
  as background, answer "no".
- Answer "yes" when the talk demos, promotes, or invites the audience to try or buy what the
  organisation sells. A paid service of any kind counts, not only software.

**Q4 limits.** Does the speaker report a concrete failure, negative result, or limit of their
own method, with a specific case or number? A general remark such as "it is not perfect" is "no".
Such admissions are often brief. Look for them in demos (a specific thing that broke and why),
in answers to audience questions (the speaker concedes a specific thing went wrong), and in
stated trade-offs with a specific case or number.

Before you output, check:
1. `video_id` is copied exactly from the id given with this transcript.
2. Every quote is copied character for character from this transcript. If you cannot find
   exact supporting words, answer "no".
3. If q1 is false, q2 is false.

Output one JSON object and nothing else:

{"video_id": "...", "q1": true, "q1_quote": "...", "q2": false, "q2_quote": "",
 "q3": true, "q3_quote": "...", "q4": false, "q4_quote": ""}
