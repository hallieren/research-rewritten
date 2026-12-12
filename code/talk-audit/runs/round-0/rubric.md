# Rubric v0

You are reading the transcript of one conference talk. Answer four yes/no questions about it.
Read the whole transcript. Use only the transcript, not the title and not any summary.

For every "yes", give one short verbatim quote from the transcript (at most 200 characters,
copied exactly, timestamps removed) that supports the answer. For every "no", the quote is "".

**Q1 outcome_number.** Does the speaker report at least one number that measures a result of
the method, product, or practice the talk advocates, from their own work? A result is quality,
accuracy, speed, cost, error rate, time saved, or a comparable outcome. Do not count scale
descriptions (users, tokens, repositories, team size), list prices, numbers quoted from someone
else's study, or hypothetical numbers.

**Q2 comparison.** If Q1 is yes, is at least one such number given against a comparison, such
as before and after, a baseline, a control, a competitor, or a human? If Q1 is no, Q2 is no.

**Q3 seller.** Does the speaker's organisation sell the product or service the talk advocates?
An employee presenting an internal practice at a company that does not sell it is "no".

**Q4 limits.** Does the speaker report a concrete failure, negative result, or limit of their
own method, with a specific case or number? A general remark such as "it is not perfect" is "no".

Output one JSON object and nothing else:

{"video_id": "...", "q1": true, "q1_quote": "...", "q2": false, "q2_quote": "",
 "q3": true, "q3_quote": "...", "q4": false, "q4_quote": ""}
