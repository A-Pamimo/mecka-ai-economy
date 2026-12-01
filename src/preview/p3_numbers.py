"""Preview numbers (decision 0025). Everything here is preliminary and none of it has passed the method's gates.

Tables written to outputs/preview/:
  iwa_shares.csv        recorded hours and wage bill by intermediate work activity (the level where the two matchers agree)
  group_nvidia_vs_wages.csv   NVIDIA's own hours per occupation group against the wage bill of the same groups
  agreement.json        how often Claude Code and Gemini agree, at three levels
"""
import collections, csv, json, sys
import openpyxl
sys.path.insert(0, "src")
from common import read_csv, write_csv, onet, path, OEWS_XLSX
import s3_activity_wages as s3

acts = {a["dwa_id"]: a for a in read_csv("data/processed/work_activities.csv")}
names = {r["Element ID"]: r["Element Name"] for r in onet("Content Model Reference.txt")}
iwa = lambda d: acts[d]["iwa_id"]
core = {d for d, a in acts.items() if a["core_physical"] == "1"}
wage = {r["dwa_id"]: float(r["wage_bill"]) for r in read_csv("data/processed/activity_wage_bill.csv")}
core_total = sum(w for d, w in wage.items() if d in core)

# ---- recorded hours by intermediate work activity, three sources
def hours_by_iwa(rows, ids_of):
    out, matched, total = collections.Counter(), 0.0, 0.0
    for r in rows:
        h = float(r["hours"]); total += h
        ids = ids_of(r)
        if ids:
            matched += h
            for d in ids:
                out[iwa(d)] += h / len(ids)
    return out, matched, total

fc = read_csv("data/interim/preview/fineart_matches_claude.csv")
fg = read_csv("data/interim/preview/fineart_matches_gemini.csv")
dg = read_csv("data/interim/preview/droid_matches_gemini.csv")
src = {"fineart_claude": hours_by_iwa(fc, lambda r: [r["dwa_id"]] if r["match"] == "same" else []),
       "fineart_gemini": hours_by_iwa(fg, lambda r: [x for x in r["same_ids"].split("|") if x]),
       "droid_sample_gemini": hours_by_iwa(dg, lambda r: [x for x in r["same_ids"].split("|") if x])}
iwa_wage = collections.Counter()
for d, w in wage.items():
    iwa_wage[iwa(d)] += w
iwa_core = {iwa(d) for d in core}
# ties are broken by the other two sources and then by ID, so the row order is the same on every run
keys = sorted({k for v in src.values() for k in v[0]},
              key=lambda k: (-src["fineart_claude"][0][k], -src["fineart_gemini"][0][k], -src["droid_sample_gemini"][0][k], k))
rows = []
for k in keys:
    rows.append([k, names.get(k, ""), int(k in iwa_core), round(iwa_wage[k] / 1e9, 2), f"{iwa_wage[k] / core_total:.4f}"] +
                [f"{src[s][0][k] / src[s][1]:.4f}" if src[s][1] else "" for s in src])
write_csv("outputs/preview/iwa_shares.csv",
          ["iwa_id", "intermediate_work_activity", "in_core_physical", "wage_bill_usd_bn", "wage_bill_as_share_of_core_physical"] +
          [f"share_of_matched_hours_{s}" for s in src], rows,
          ["data/interim/preview/fineart_matches_claude.csv", "data/interim/preview/fineart_matches_gemini.csv",
           "data/interim/preview/droid_matches_gemini.csv", "data/processed/activity_wage_bill.csv"], "src/preview/p3_numbers.py")

# ---- agreement between the two matchers on FineART
# The "goods-handling family": five intermediate activities about stocking, moving, sorting, loading and packaging goods.
# This list was written on 2026-11-29 AFTER the two sets of matches had been seen, to describe where they disagree.
# It is a description of the disagreement, not a test fixed in advance.
GOODS = {"4.A.3.a.2.ak": "Stock supplies or products.", "4.A.3.a.1.j": "Move materials, equipment, or supplies.",
         "4.A.2.a.2.b": "Sort materials or products.",
         "4.A.3.a.1.f": "Load products, materials, or equipment for transportation or further processing.",
         "4.A.3.a.2.ap": "Package objects."}
assert all(names[k] == v for k, v in GOODS.items()), "goods-handling IDs no longer carry the expected titles"
g = {r["label"]: [x for x in r["same_ids"].split("|") if x] for r in fg}
ag = collections.Counter()
for r in fc:
    h = float(r["hours"]); mine = r["dwa_id"] if r["match"] == "same" else ""; th = g[r["label"]]
    ag["total_hours"] += h
    if mine and th:
        ag["both_matched"] += h
        ag["exact_activity"] += h * (mine in th)
        same_iwa = iwa(mine) in {iwa(x) for x in th}
        ag["same_intermediate_activity"] += h * same_iwa
        ag["same_activity_or_both_goods_handling"] += h * (same_iwa or (iwa(mine) in GOODS and any(iwa(x) in GOODS for x in th)))
    elif mine: ag["only_claude_matched"] += h
    elif th: ag["only_gemini_matched"] += h
    else: ag["neither_matched"] += h
top = lambda s, n: [(names.get(k, k), round(v / src[s][1], 4)) for k, v in src[s][0].most_common(n)]
summary = {"agreement_hours": {k: round(v, 1) for k, v in ag.items()},
           "matched_share": {s: round(src[s][1] / src[s][2], 4) for s in src},
           "top5": {s: top(s, 5) for s in src},
           "core_physical_wage_bill_usd_bn": round(core_total / 1e9, 1)}
summary["goods_handling_family"] = {"activities": sorted(GOODS.values()),
                                    "note": "list written after the matches were seen; see the comment in src/preview/p3_numbers.py"}
summary["agreement_share_of_both_matched_hours"] = {k: round(ag[k] / ag["both_matched"], 4) for k in
                                                    ("exact_activity", "same_intermediate_activity", "same_activity_or_both_goods_handling")}
# Wage bill behind the intermediate activities that hold 90% of FineART's matched hours.
# The physical total (core_total) covers the 531 core activities only. An activity outside that set, such as sorting,
# is reported separately and is NOT counted in the share of the physical wage bill.
iwa_core_wage = collections.Counter()
for d, w in wage.items():
    if d in core:
        iwa_core_wage[iwa(d)] += w
for s in ("fineart_claude", "fineart_gemini"):
    run, ks = 0.0, []
    for k, v in sorted(src[s][0].items(), key=lambda kv: (-kv[1], kv[0])):
        ks.append(k); run += v
        if run >= 0.9 * src[s][1]: break
    inside = [k for k in ks if k in iwa_core]
    outside = [k for k in ks if k not in iwa_core]
    core_hours = sum(v for k, v in src[s][0].items() if k in iwa_core)
    summary[f"{s}_iwas_holding_90pct_of_hours"] = {
        "count": len(ks), "names": [names.get(k, k) for k in ks],
        "inside_physical_total": {"names": [names.get(k, k) for k in inside],
                                  "wage_bill_usd_bn": round(sum(iwa_core_wage[k] for k in inside) / 1e9, 1),
                                  "share_of_core_physical_wage_bill": round(sum(iwa_core_wage[k] for k in inside) / core_total, 4),
                                  "share_of_matched_hours": round(sum(src[s][0][k] for k in inside) / src[s][1], 4)},
        "outside_physical_total": {"names": [names.get(k, k) for k in outside],
                                   "wage_bill_usd_bn": round(sum(iwa_wage[k] for k in outside) / 1e9, 1),
                                   "share_of_matched_hours": round(sum(src[s][0][k] for k in outside) / src[s][1], 4)},
        "rest_of_physical_total": {"share_of_core_physical_wage_bill": round(1 - sum(iwa_core_wage[k] for k in inside) / core_total, 4),
                                   "matched_hours": round(core_hours - sum(src[s][0][k] for k in inside), 1),
                                   "share_of_matched_hours": round((core_hours - sum(src[s][0][k] for k in inside)) / src[s][1], 4)},
        "wage_bill_all_named_activities_usd_bn": round(sum(iwa_wage[k] for k in ks) / 1e9, 1)}
json.dump(summary, open(path("outputs/preview/agreement.json"), "w"), indent=1)

# ---- group level: NVIDIA's own hours against wage bills (no model)
ws = openpyxl.load_workbook(path(OEWS_XLSX), read_only=True).worksheets[0]
it = ws.iter_rows(values_only=True); ix = {k: i for i, k in enumerate(next(it))}
maj = {r[ix["OCC_CODE"]][:2]: (r[ix["OCC_TITLE"]], float(r[ix["TOT_EMP"]]) * float(r[ix["A_MEAN"]])) for r in it if r[ix["O_GROUP"]] == "major"}
# physical (core) wage bill per major group, from the same occupation-to-activity split as the main tables
data = s3.load(); occs = read_csv("data/processed/occupation_wage_bill.csv")
phys = collections.Counter()
tasks, ft, rt, im, sup, links = data
for o in occs:
    w, _ = s3.task_weights(o["onetsoc_code"], tasks[o["onetsoc_code"]], ft, rt, im, sup, "main")
    for t, wt in w.items():
        ds = links[(o["onetsoc_code"], t)]
        phys[o["onetsoc_code"][:2]] += float(o["wage_bill"]) * wt * sum(d in core for d in ds) / len(ds)
nv = {r["nvidia_group"]: float(r["hours"]) for r in read_csv("data/interim/nvidia_own_groups.csv")}
unit_h, unit_name = collections.Counter(), {}
for r in read_csv("config/nvidia_group_map.csv"):
    if r["soc_major_group"] == "none": continue
    unit_h[r["soc_major_group"]] += nv[r["nvidia_group"]]
tot_h, tot_w, tot_p = sum(unit_h.values()), sum(v[1] for v in maj.values()), sum(phys.values())
rows = []
for u in sorted(unit_h, key=lambda u: -unit_h[u]):
    codes = u.split("+")
    w, p = sum(maj[c][1] for c in codes), sum(phys[c] for c in codes)
    rows.append([u, " / ".join(maj[c][0].replace(" Occupations", "") for c in codes), round(unit_h[u], 1), f"{unit_h[u] / tot_h:.4f}",
                 round(w / 1e9, 1), f"{w / tot_w:.4f}", round(p / 1e9, 1), f"{p / tot_p:.4f}",
                 f"{(unit_h[u] / tot_h) / (p / tot_p):.2f}" if p else ""])
write_csv("outputs/preview/group_nvidia_vs_wages.csv",
          ["soc_major_group", "occupation_group", "nvidia_assigned_hours", "share_of_nvidia_assigned_hours", "wage_bill_usd_bn",
           "share_of_all_wages", "core_physical_wage_bill_usd_bn", "share_of_core_physical_wages", "hours_share_over_physical_wage_share"],
          rows, ["data/interim/nvidia_own_groups.csv", "config/nvidia_group_map.csv", OEWS_XLSX, "data/processed/occupation_wage_bill.csv"],
          "src/preview/p3_numbers.py")
print(json.dumps(summary, indent=1))
for r in rows[:12]: print(r)
print("IWA table:")
for r in read_csv("outputs/preview/iwa_shares.csv")[:12]: print(list(r.values()))
