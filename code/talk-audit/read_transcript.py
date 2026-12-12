"""Print only the English transcript section of one talk, by video id.

Usage: python read_transcript.py <transcripts_dir> <video_id>
"""
import os
import sys

tdir, vid = sys.argv[1], sys.argv[2]
name = [n for n in os.listdir(tdir) if n.startswith(vid + "--")][0]
text = open(os.path.join(tdir, name), encoding="utf-8").read()
print(text.split("## English Transcript", 1)[-1])
