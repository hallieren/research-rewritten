"""Score classifier output against reference labels, and check quote receipts.

Usage:
  python score.py agree  <reference.jsonl> <predicted.jsonl> [split]
  python score.py quotes <predicted.jsonl> <transcripts_dir>
  python score.py estimate <labels.jsonl>
"""
import csv
import json
import math
import os
import re
import sys

QS = ["q1", "q2", "q3", "q4"]


def load(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line:
            r = json.loads(line)
            out[r["video_id"]] = r
    return out


def split_ids(split):
    return {r["video_id"] for r in csv.DictReader(open("data/sample.csv")) if r["split"] == split}


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def norm(s):
    s = re.sub(r"\[\d{1,2}:\d{2}(?::\d{2})? - \d{1,2}:\d{2}(?::\d{2})?\]", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def agree(ref_path, pred_path, split=None):
    ref, pred = load(ref_path), load(pred_path)
    ids = sorted(set(ref) & set(pred))
    if split:
        ids = [i for i in ids if i in split_ids(split)]
    print(f"n={len(ids)}")
    total = 0
    for q in QS:
        k = sum(bool(ref[i][q]) == bool(pred[i][q]) for i in ids)
        total += k
        miss = [i for i in ids if bool(ref[i][q]) != bool(pred[i][q])]
        print(f"{q}: {k}/{len(ids)} = {k / len(ids):.3f}  disagree: {' '.join(miss)}")
    print(f"mean agreement: {total / (len(QS) * len(ids)):.3f}")


def quotes(pred_path, tdir):
    pred = load(pred_path)
    files = {n.split("--")[0]: n for n in os.listdir(tdir) if "--" in n}
    bad = n = 0
    for vid, r in pred.items():
        text = open(os.path.join(tdir, files[vid]), encoding="utf-8").read()
        body = norm(text.split("## English Transcript", 1)[-1])
        for q in QS:
            quote = r.get(q + "_quote", "")
            if r[q]:
                n += 1
                if not quote or norm(quote) not in body:
                    bad += 1
                    print(f"NOT FOUND {vid} {q}: {quote[:80]}")
    print(f"quotes checked={n} not found={bad}")


def estimate(path):
    lab = load(path)
    n = len(lab)

    def show(name, k, m):
        lo, hi = wilson(k, m)
        print(f"{name}: {k}/{m} = {k / m:.3f}  95% CI [{lo:.3f}, {hi:.3f}]")

    show("outcome number (q1)", sum(bool(r["q1"]) for r in lab.values()), n)
    show("number with comparison (q1 and q2)", sum(bool(r["q1"] and r["q2"]) for r in lab.values()), n)
    show("seller (q3)", sum(bool(r["q3"]) for r in lab.values()), n)
    show("reports a limit (q4)", sum(bool(r["q4"]) for r in lab.values()), n)
    for flag in (True, False):
        sub = [r for r in lab.values() if bool(r["q3"]) == flag]
        if sub:
            show(f"number with comparison | seller={flag}", sum(bool(r["q1"] and r["q2"]) for r in sub), len(sub))
            show(f"reports a limit | seller={flag}", sum(bool(r["q4"]) for r in sub), len(sub))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "agree":
        agree(*sys.argv[2:5])
    elif cmd == "quotes":
        quotes(sys.argv[2], sys.argv[3])
    elif cmd == "estimate":
        estimate(sys.argv[2])
