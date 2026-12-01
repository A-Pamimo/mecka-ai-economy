"""Draw the sample of FineART matches for a person to check by hand (preview only; not the method's gold set).

usage: python3 src/preview/p5_review_sample.py        (from the repository root)

Takes the 15 labels with the most hours, plus 15 drawn at random from the rest (seed 20261129), and writes them with
both matchers' answers side by side and two empty columns for the reviewer. The file is written once: if it already
exists the script stops, so a filled-in sheet is never overwritten.
"""
import os, random, sys
sys.path.insert(0, "src")
from common import read_csv, write_csv, path

OUT = "evals/review/fineart_match_sample_v1.csv"
if os.path.exists(path(OUT)):
    sys.exit(f"{OUT} already exists; not overwriting it")
A, B = "data/interim/preview/fineart_matches_claude.csv", "data/interim/preview/fineart_matches_gemini.csv"
first = sorted(read_csv(A), key=lambda r: (-float(r["hours"]), r["label"]))
second = {r["label"]: r for r in read_csv(B)}
top, rest = first[:15], first[15:]
picked = top + sorted(random.Random(20261129).sample(rest, 15), key=lambda r: (-float(r["hours"]), r["label"]))
total = sum(float(r["hours"]) for r in first)
rows = [[i + 1, r["label_raw"], f"{float(r['hours']):.1f}", "largest 15" if r in top else "random 15",
         r["dwa_title"] if r["match"] == "same" else f"(no match; nearest: {r['dwa_title']})",
         second[r["label"]]["same_titles"].replace("|", " / ") or "(no match)", "", ""] for i, r in enumerate(picked)]
write_csv(OUT, ["row", "task_label", "hours", "drawn_as", "first_matcher_says", "second_matcher_says",
                "your_verdict_first_second_both_or_neither", "your_note"], rows, [A, B], "src/preview/p5_review_sample.py")
print(len(rows), "rows;", f"{sum(float(r[2]) for r in rows) / total:.0%} of FineART hours")
