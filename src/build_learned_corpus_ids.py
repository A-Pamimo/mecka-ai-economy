"""Build the fixed list of arXiv identifiers that pass the keyword prefilter (method 7.3, step 3).

Input:  Grok's T-006 list of phrasing A matches in the audit window (harvest of 2026-11-29).
Output: identifiers 2301.* to 2610.* only, sorted, one per line, plus a sidecar with checksums.
Run from the repository root:  python3 src/build_learned_corpus_ids.py
"""
import hashlib, json, re, subprocess

SRC = "data/grok_checks/T-006/phrase_A_task_examples_broad_matching_ids_announcement_window.txt"
OUT = "data/interim/learned_corpus_prefilter_ids_v1.txt"

def prefix(i):
    m = re.fullmatch(r"(\d{4})\.\d{4,5}", i)
    return m.group(1) if m else None

ids = [l.strip() for l in open(SRC) if l.strip()]
keep = sorted({i for i in ids if prefix(i) and "2301" <= prefix(i) <= "2610"})
body = "\n".join(keep) + "\n"
open(OUT, "w").write(body)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
json.dump({"output": OUT, "rows": len(keep), "sha256": sha(OUT), "input": SRC, "input_sha256": sha(SRC),
           "input_rows": len(ids), "code": "src/build_learned_corpus_ids.py", "built_on_commit": commit},
          open(OUT + ".meta.json", "w"), indent=1)
print(len(ids), "->", len(keep), sha(OUT))
