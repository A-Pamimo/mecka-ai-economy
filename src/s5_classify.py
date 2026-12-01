"""Method 4.2, steps 1 and 2: producer and evaluator each classify non-core work activities as physical or not.

  python3 src/s5_classify.py check         one tiny call to each provider
  python3 src/s5_classify.py pilot         200 of the 1,556 non-core activities, seed 20261129; reports cost
  python3 src/s5_classify.py pilot --dry   no calls: counts the prompt text and prints an estimate only

The pilot is charged to budget line phase_1_method_checks. It does not touch the author's gold sheet.
"""
import concurrent.futures, json, random, re, sys
sys.path.insert(0, "src")
from common import path, read_csv, write_csv
import model_calls as mc

PROMPT_FILE, VERSION, SEED, N = "prompts/classify_physical_v1.md", "classify_physical_v1", 20261129, 200
TEMPLATE = open(path(PROMPT_FILE), encoding="utf8").read().split("\n---\n", 1)[1].strip()
ROLES = ["classify_producer", "classify_evaluator"]


def parse(text):
    """Return yes, no, or invalid. An invalid answer is recorded as such and never re-asked."""
    try:
        a = json.loads(re.search(r"\{.*\}", text, re.S).group(0))
        ans, reason = str(a.get("answer", "")).strip().lower(), str(a.get("reason", ""))
    except Exception:
        return "invalid", text[:200]
    return (ans if ans in ("yes", "no") else "invalid"), reason


def pilot_sample():
    acts = [a for a in read_csv("data/processed/work_activities.csv") if a["core_physical"] == "0"]
    assert len(acts) == 1556, len(acts)
    title = {a["dwa_id"]: a["dwa_title"] for a in acts}
    return [(d, title[d]) for d in random.Random(SEED).sample(sorted(title), N)], len(acts)


def main():
    mode, dry = sys.argv[1], "--dry" in sys.argv
    if mode == "check":
        mc.require_credentials()
        for role in ROLES:
            text, rec = mc.call(role, "Reply with the single word: ok", "provider_check", "phase_1_method_checks")
            print(role, rec["model_returned"], repr(text[:20]), f"US${rec['cost_usd']:.6f}")
        return
    sample, total = pilot_sample()
    if dry:
        chars = sum(len(TEMPLATE.replace("{title}", t)) for _, t in sample) / N
        tin, tout = chars / 4, 45  # Assumed: about 4 characters per token; about 45 output tokens
        per_item = sum((tin * mc.PRICES[mc.ROLES[r]["model"]][0] + tout * mc.PRICES[mc.ROLES[r]["model"]][1]) / 1e6
                       for r in ROLES)
        print(f"dry run, no calls. About {tin:.0f} input and {tout} output tokens per call (Assumed).")
        print(f"pilot of {N}: about US${per_item * N:.3f}; all {total}: about US${per_item * total:.2f}")
        return
    mc.require_credentials()
    before = mc.spent("phase_1_method_checks")

    def one(args):
        role, (dwa, title) = args
        text, rec = mc.call(role, TEMPLATE.replace("{title}", title), VERSION, "phase_1_method_checks", dwa)
        return role, dwa, parse(text), rec

    res = {}
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        for role, dwa, (ans, reason), rec in ex.map(one, [(r, s) for r in ROLES for s in sample]):
            res[(role, dwa)] = (ans, reason, rec)
    rows, stats = [], {r: {"cost": 0.0, "in": 0, "out": 0, "invalid": 0} for r in ROLES}
    for dwa, title in sample:
        p, e = res[(ROLES[0], dwa)], res[(ROLES[1], dwa)]
        rows.append([dwa, title, p[0], e[0], int(p[0] == e[0]), p[1], e[1]])
        for r, x in zip(ROLES, (p, e)):
            s = stats[r]
            s["cost"] += x[2]["cost_usd"]; s["in"] += x[2]["tokens_in"]; s["out"] += x[2]["tokens_out"]
            s["invalid"] += x[0] == "invalid"
    write_csv("data/interim/classify/pilot_v1.csv",
              ["dwa_id", "dwa_title", "producer", "evaluator", "agree", "producer_reason", "evaluator_reason"],
              rows, ["data/processed/work_activities.csv", PROMPT_FILE], "src/s5_classify.py")
    disagree = sum(1 - r[4] for r in rows)
    cost = sum(s["cost"] for s in stats.values())
    summary = {"items": N, "of": total, "seed": SEED, "prompt_version": VERSION,
               "disagreements": disagree, "disagreement_rate": round(disagree / N, 4),
               "producer_yes": sum(r[2] == "yes" for r in rows), "evaluator_yes": sum(r[3] == "yes" for r in rows),
               "both_yes": sum(r[2] == r[3] == "yes" for r in rows), "per_role": stats,
               "cost_usd": round(cost, 6), "cost_usd_all_1556_projected": round(cost / N * total, 4),
               "budget_line": "phase_1_method_checks", "budget_spent_before_usd": round(before, 6)}
    json.dump(summary, open(path("evals/results/classify_pilot_v1.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    try:
        main()
    except mc.StopRun as e:
        sys.exit(f"STOPPED: {e}")
