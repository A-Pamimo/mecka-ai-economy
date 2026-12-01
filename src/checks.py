"""Deterministic checks for the model-free groundwork (plan section 6). Exits non-zero if any check fails."""
import collections, datetime, json, os, subprocess, sys
from common import read_csv, path, sha256, not_in_this_copy

R = []


def check(name, ok, detail):
    R.append({"check": name, "pass": bool(ok), "detail": detail})


def nodup(rel, key):
    rows = read_csv(rel)
    keys = [tuple(r[k] for k in key) for r in rows]
    check(f"no duplicate keys in {rel}", len(keys) == len(set(keys)), f"{len(keys)} rows")
    return rows


acts = nodup("data/processed/work_activities.csv", ["dwa_id"])
check("2,087 work activities", len(acts) == 2087, len(acts))
core = [a for a in acts if a["core_physical"] == "1"]
check("531 core physical activities", len(core) == 531, len(core))
per_gwa = collections.Counter(a["gwa_id"] for a in core)
check("core counts per heading are 126, 271, 58, 14, 32, 30",
      [per_gwa[g] for g in ("4.A.3.a.1", "4.A.3.a.2", "4.A.3.a.3", "4.A.3.a.4", "4.A.3.b.4", "4.A.3.b.5")] == [126, 271, 58, 14, 32, 30], dict(per_gwa))
check("one core activity has no linked task", sum(a["has_linked_task"] == "0" for a in core) == 1,
      [a["dwa_id"] for a in core if a["has_linked_task"] == "0"])

occ = nodup("data/processed/occupation_wage_bill.csv", ["onetsoc_code"])
check("921 occupations have a wage bill (923 less 2 with no wage data)", len(occ) == 921, len(occ))
nowage = read_csv("data/processed/onet_codes_without_wage.csv")
check("the two codes without wage data are 11-1031 and 45-3031", sorted(r["soc6"] for r in nowage) == ["11-1031", "45-3031"], [r["soc6"] for r in nowage])
excl = read_csv("data/processed/oews_codes_excluded.csv")
check("47 wage codes excluded, all 'All Other'", len(excl) == 47 and all("All Other" in r["oews_title"] for r in excl), len(excl))
emp, bill = sum(float(o["employment"]) for o in occ), sum(float(o["wage_bill"]) for o in occ)
NAT_EMP, NAT_WAGE = 155495730, 69770
check("employment joined is below the national total", emp < NAT_EMP, f"{emp:,.0f} of {NAT_EMP:,}")
cov = bill / (NAT_EMP * NAT_WAGE)
check("wage bill coverage of the national total is 98.81%", abs(cov - 0.9881) < 0.0001, f"{cov:.4%}")
ex_bill = sum(float(r["wage_bill"]) for r in excl if r["wage_bill"])
check("excluded codes hold about 1.17% of the detailed wage bill", abs(ex_bill / (ex_bill + bill) - 0.0117) < 0.0005, f"{ex_bill / (ex_bill + bill):.4%}")
check("exactly four occupations are fed by hourly-only wage codes", sum(o["hourly_only"] == "1" for o in occ) == 4, sum(o["hourly_only"] == "1" for o in occ))

aw = nodup("data/processed/activity_wage_bill.csv", ["dwa_id"])
tot = sum(float(a["wage_bill"]) for a in aw)
check("activity wage bills sum to the joined occupation wage bill", abs(tot - bill) / bill < 1e-6, f"{tot:,.0f} against {bill:,.0f}")
zero_with_task = sorted(a["dwa_id"] for a, x in zip(aw, acts) if float(a["wage_bill"]) == 0 and x["has_linked_task"] == "1")
check("activities with a linked task but no wage bill are the four tied only to 45-3031 (no wage data)",
      zero_with_task == ["4.A.3.a.2.ac.2", "4.A.3.a.2.ar.1", "4.A.3.a.2.ar.2", "4.A.3.a.2.v.3"], zero_with_task)
check("no activity without a linked task has a wage bill",
      all(float(a["wage_bill"]) == 0 for a, x in zip(aw, acts) if x["has_linked_task"] == "0"), "")
core_share = sum(float(a["wage_bill"]) for a in aw if a["core_physical"] == "1") / tot
check("core physical share of the wage bill is 16.88% (pins the task weighting; Grok T-010 R-b)", abs(core_share - 0.168803) < 0.00001, f"{core_share:.6f}")
var = read_csv("data/processed/activity_wage_bill_variants.csv")
for v in [c for c in var[0] if c not in ("dwa_id", "core_physical")]:
    s = sum(float(r[v]) for r in var)
    check(f"variant '{v}' sums to the joined wage bill", abs(s - bill) / bill < 1e-6, f"{s:,.0f}")
flags = collections.Counter(r["flag"] for r in read_csv("data/processed/occupation_weight_flags.csv"))
check("exactly 11 occupations with a wage bill have no rated task", flags["no_rated_task"] == 11, dict(flags))

EXPECT = {"droid": ("robot", 511.3, 95600), "fineart": ("robot", 1717.9, 40543),
          "nvidia_human_1m": ("human_video", 100000.0, 3405573), "hubego_100k": ("human_video", None, 124991)}
SKIPPED = sorted(not_in_this_copy() & set(EXPECT))  # only ever non-empty in a share copy
for d, (layer, hours, eps) in EXPECT.items():
    if d in SKIPPED:
        continue
    rows = nodup(f"data/interim/labels/{d}.csv", ["label"])
    m = json.load(open(path(f"data/interim/labels/{d}.csv.meta.json")))
    check(f"{d}: one layer only, and it is {layer}", {r["layer"] for r in rows} == {layer}, "")
    e = sum(float(r["episodes"]) for r in rows)
    check(f"{d}: labelled episodes are a whole number no larger than the published {eps:,}", abs(e - round(e)) < 1e-3 and e <= eps + 0.5, f"{e:,.1f}")
    if hours:
        h = sum(float(r["hours"]) for r in rows)
        check(f"{d}: labelled hours are no larger than the published {hours:,}", h <= hours * 1.001, f"{h:,.1f}")
    else:
        check(f"{d}: no hours column filled (episodes only)", all(r["hours"] == "" for r in rows), "")

commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
out = {"run": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "commit": commit,
       "snapshots": {"onet": sha256("data/raw/onet/2026-11-28/db_31_0_text.zip"),
                     "oews": sha256("data/raw/oews_national/2026-11-29/oesm25nat/national_M2025_dl.xlsx")},
       "passed": sum(r["pass"] for r in R), "failed": sum(not r["pass"] for r in R),
       "datasets_not_in_this_copy": SKIPPED, "checks": R}
os.makedirs(path("evals/results"), exist_ok=True)
json.dump(out, open(path("evals/results/groundwork_checks.json"), "w"), indent=1, default=str)
for r in R:
    print("PASS" if r["pass"] else "FAIL", "|", r["check"], "|", r["detail"])
for d in SKIPPED:
    print("SKIP |", d, "| four checks not run: this dataset is not included in this copy")
print(out["passed"], "passed,", out["failed"], "failed")
sys.exit(1 if out["failed"] else 0)
