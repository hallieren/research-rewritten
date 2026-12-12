# talk-audit

A small first-hand case for Chapter 2 of *Research, Rewritten*: one question asked of a
pile of documents, an agent loop run against a check set in advance, and a holdout set the
loop never sees.

- `docs/prereg.md`: the question, the sample, the loop rules, and the acceptance thresholds,
  pushed before any labelling.
- `docs/CHANGES.md`: every change after the preregistration.
- `data/`: the corpus index and the fixed sample (video ids and dates only).
- `rubric/`: every version of the rubric.
- `labels/`: reference labels from two independent readers, and the adjudication record.
- `runs/`: one folder per loop round, with raw outputs and scores.
- `docs/redteam-2026-12-12.md`: one red-team round and what it overturned or narrowed.
- `results/report.md`: the readout, registered and post-hoc figures side by side.

The transcripts are not redistributed. To rerun on your own copy:

```bash
python build_index.py /path/to/transcripts   # rebuilds data/corpus_index.csv
python sample.py                             # same seed, same sample
python score.py agree labels/reference.jsonl runs/round-0/pred.jsonl dev
python score.py quotes runs/round-0/pred.jsonl /path/to/transcripts
python score.py estimate results/final_labels.jsonl
```

No dependencies beyond Python 3.11.
