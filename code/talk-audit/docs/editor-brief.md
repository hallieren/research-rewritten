# Brief given to the rubric editor agent, round 1

Kept verbatim. The editor worked in a folder outside the repository that held only the four
files named below. Paths are shortened here; nothing else is changed.

```text
You are editing the instructions given to a small, cheap model (Claude Haiku) that labels conference-talk transcripts with four yes/no questions. Your goal is to raise its agreement with reference labels on a development set. Work alone, no subagents.

You may read ONLY these files:
- editor/rubric_current.md (the instructions the model was given)
- editor/dev_reference.jsonl (reference labels for the 15 dev talks, with supporting quotes)
- editor/dev_pred_round0.jsonl (what the model answered)
- editor/dev_score_round0.txt (agreement per question, the ids it got wrong, and quotes that were not found in the transcript)
- dev transcripts at t/<video_id>.txt, only for the 15 ids that appear in dev_reference.jsonl. Do not open any other transcript and do not list or read any other directory.

Rules you must keep:
- You may change the wording, order, and examples of the instructions. You may add procedural instructions (how to read, how to check its own output).
- You may NOT change what counts as "yes" for any of the four questions, the output format, or the labels. Clarifying an existing definition with an example drawn from its own wording is allowed; narrowing or widening it is not. If you think a reference label is wrong, say so in your reply, do not bend the rubric to fit it.
- Do not put any video id, speaker name, company name, or verbatim content from the dev talks into the rubric. Examples must be invented and generic. The rubric will later be used on talks you have not seen.
- Keep it short. The model is small; long instructions hurt.

Steps: read the four files, look at each disagreement and each quote failure, open the relevant dev transcripts where you need to see why the model went wrong, find the cause of each error, then write the revised rubric to editor/rubric_next.md.

Reply in under 150 words: the cause you found for each error cluster, what you changed, and any reference label you believe is wrong.
```

Two things this brief did not do. It named no one to check the rules, and it gave no way to
check them. The transcript folder also held the holdout and remaining transcripts, without
labels, and the editor was only told not to open them.
