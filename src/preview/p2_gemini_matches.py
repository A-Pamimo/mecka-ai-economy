"""Preview: Gemini's independent matches for FineART (all labels) and a DROID sample (seed 20261129).

usage: python3 src/preview/p2_gemini_matches.py fineart|droid [sample_size]
"""
import json, random, re, sys
sys.path.insert(0, "src"); sys.path.insert(0, "src/preview")
from common import read_csv, write_csv, path
import gemini

MODEL, BATCH, VERSION = "gemini-3.5-flash-lite", 15, "preview_match_v1"
SORT = ["4.A.2.a.2.b.1", "4.A.2.a.2.b.2", "4.A.2.a.2.b.3", "4.A.2.a.2.b.4", "4.A.2.a.2.b.5", "4.A.2.a.2.b.6"]


def candidates():
    acts = read_csv("data/processed/work_activities.csv")
    return [a for a in acts if a["core_physical"] == "1" or a["dwa_id"] in SORT]


def main(dataset, n=None):
    rows = read_csv(f"data/interim/labels/{dataset}.csv")
    if n:
        rows = random.Random(20261129).sample(sorted(rows, key=lambda r: r["label"]), n)
    cand = candidates()
    tmpl = open(path("prompts/preview_match_v1.md")).read()
    tmpl = "\n".join(l[2:] if l.startswith("> ") else "" for l in tmpl.splitlines() if l.startswith(">"))
    acts_txt = "\n".join(f"{i}. {a['dwa_title']}" for i, a in enumerate(cand))
    out = []
    for b in range(0, len(rows), BATCH):
        chunk = rows[b:b + BATCH]
        prompt = tmpl.replace("{activities}", acts_txt).replace("{labels}", "\n".join(f"{b + k}. {r['label_raw_example']}" for k, r in enumerate(chunk)))
        text = gemini.call(MODEL, prompt, f"preview matching, {dataset}", VERSION)
        try:
            got = {int(m["i"]): m for m in json.loads(text)["matches"]}
        except Exception:
            got = {}
        for k, r in enumerate(chunk):
            m = got.get(b + k, {})
            ok = lambda xs: [cand[int(x)] for x in (xs or []) if str(x).isdigit() and int(x) < len(cand)]
            same, rel = ok(m.get("same")), ok(m.get("related"))
            out.append([r["label"], r["label_raw_example"], r["hours"], r["episodes"], "|".join(a["dwa_id"] for a in same),
                        "|".join(a["dwa_title"] for a in same), "|".join(a["dwa_title"] for a in rel), int((b + k) in got)])
        print(dataset, min(b + BATCH, len(rows)), "of", len(rows), f"spent ${gemini.spent():.3f}", flush=True)
    write_csv(f"data/interim/preview/{dataset}_matches_gemini.csv",
              ["label", "label_raw", "hours", "episodes", "same_ids", "same_titles", "related_titles", "answered"], out,
              [f"data/interim/labels/{dataset}.csv", "data/processed/work_activities.csv", "prompts/preview_match_v1.md"],
              "src/preview/p2_gemini_matches.py")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
