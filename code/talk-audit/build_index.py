"""Build data/corpus_index.csv from a local folder of transcripts.

The transcripts are not redistributed with this repository. Each file is named
<video_id>--<title>.md and carries YAML front matter with published_date and
transcript_chars. Usage: python build_index.py /path/to/transcripts
"""
import csv
import os
import re
import sys

WINDOW_START = "2026-06-12"
WINDOW_END = "2026-12-12"

src = sys.argv[1]
out = []
for name in sorted(os.listdir(src)):
    if not name.endswith(".md") or "--" not in name:
        continue
    head = open(os.path.join(src, name), encoding="utf-8").read(2000)
    d = re.search(r'published_date: "(.*?)"', head)
    c = re.search(r"transcript_chars: (\d+)", head)
    v = re.search(r'video_id: "(.*?)"', head)
    if not (d and c and v):
        continue
    if WINDOW_START <= d.group(1) <= WINDOW_END:
        out.append((v.group(1), d.group(1), c.group(1)))

with open("data/corpus_index.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["video_id", "published_date", "transcript_chars"])
    w.writerows(out)
print(len(out), "talks in window")
