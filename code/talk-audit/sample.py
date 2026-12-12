"""Draw the fixed random sample for the talk audit.

Reads data/corpus_index.csv (video_id, published_date, transcript_chars for every
talk in the window) and writes data/sample.csv. Deterministic: same seed, same sample.
"""
import csv
import random

SEED = 20261212
N_SAMPLE = 100
N_DEV = 15
N_HOLDOUT = 25
MIN_CHARS = 3000

rows = list(csv.DictReader(open("data/corpus_index.csv")))
rows.sort(key=lambda r: r["video_id"])
eligible = [r for r in rows if int(r["transcript_chars"]) >= MIN_CHARS]
random.Random(SEED).shuffle(eligible)
picked = eligible[:N_SAMPLE]

with open("data/sample.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order", "video_id", "published_date", "split"])
    for i, r in enumerate(picked):
        split = "dev" if i < N_DEV else "holdout" if i < N_DEV + N_HOLDOUT else "rest"
        w.writerow([i, r["video_id"], r["published_date"], split])

print(f"window={len(rows)} eligible={len(eligible)} sampled={len(picked)}")
