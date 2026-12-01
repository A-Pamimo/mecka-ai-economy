"""Step 3 (method 5.2, 5.3): task weights within each occupation, and the wage bill behind each work activity.

Variants are the sensitivity runs of method section 9 that touch only the wage side.
"""
import collections, math, statistics
from common import onet, write_csv, read_csv, ONET_ZIP

TABLES = {"main": [1, 4, 24, 104, 260, 780, 2080], "sens_table": [1, 6, 30, 150, 250, 750, 2000],
          "category": [1, 2, 3, 4, 5, 6, 7]}
VARIANTS = ["main", "sens_table", "category", "importance", "equal", "suppress_drop", "physical_links_only"]
IN = ["data/processed/occupation_wage_bill.csv", "data/processed/work_activities.csv", ONET_ZIP]


def load():
    tasks = collections.defaultdict(list)
    for r in onet("Task Statements.txt"):
        tasks[r["O*NET-SOC Code"]].append(r["Task ID"])
    ft, rt, im, sup = collections.defaultdict(dict), {}, {}, set()
    for r in onet("Task Ratings.txt"):
        k = (r["O*NET-SOC Code"], r["Task ID"])
        if r["Scale ID"] == "FT":
            ft[k][int(r["Category"])] = float(r["Data Value"])
            if r["Recommend Suppress"] == "Y":
                sup.add(k)
        elif r["Scale ID"] == "RT":
            rt[k] = float(r["Data Value"])
        elif r["Scale ID"] == "IM":
            im[k] = float(r["Data Value"])
    links = collections.defaultdict(list)
    for r in onet("Tasks to DWAs.txt"):
        links[(r["O*NET-SOC Code"], r["Task ID"])].append(r["DWA Element ID"])
    return tasks, ft, rt, im, sup, links


def task_weights(occ, tids, ft, rt, im, sup, variant):
    """Normalised weights for one occupation's tasks. Returns (weights, flag)."""
    raw = {}
    for t in tids:
        k = (occ, t)
        if variant == "equal":
            raw[t] = 1.0
        elif k not in ft or (variant == "suppress_drop" and k in sup):
            raw[t] = None
        elif variant == "importance":
            raw[t] = (2 ** im[k]) * rt[k] / 100 if k in im else None
        else:
            table = TABLES.get(variant, TABLES["main"])
            raw[t] = rt[k] / 100 * sum(ft[k].get(c, 0) / 100 * table[c - 1] for c in range(1, 8))
    rated = [v for v in raw.values() if v is not None]
    if not rated or sum(rated) == 0:
        return {t: 1 / len(tids) for t in tids}, "no_rated_task"
    med = statistics.median(rated)
    filled = {t: (med if v is None else v) for t, v in raw.items()}
    s = sum(filled.values())
    return {t: v / s for t, v in filled.items()}, ("some_unrated" if len(rated) < len(tids) else "")


def activity_bills(variant, data, occs, core):
    tasks, ft, rt, im, sup, links = data
    bill = collections.defaultdict(float)
    var = collections.defaultdict(float)
    flags = {}
    for o in occs:
        code, ob, rse = o["onetsoc_code"], float(o["wage_bill"]), float(o["rse_pct"]) / 100
        w, flags[code] = task_weights(code, tasks[code], ft, rt, im, sup, variant)
        contrib = collections.defaultdict(float)
        for t, wt in w.items():
            ds = links[(code, t)]
            if variant == "physical_links_only" and any(d in core for d in ds):
                ds = [d for d in ds if d in core]
            for d in ds:
                contrib[d] += ob * wt / len(ds)
        for d, c in contrib.items():
            bill[d] += c
            var[d] += (c * rse) ** 2
    return bill, var, flags


def build():
    data = load()
    occs = read_csv("data/processed/occupation_wage_bill.csv")
    acts = read_csv("data/processed/work_activities.csv")
    core = {a["dwa_id"] for a in acts if a["core_physical"] == "1"}
    res = {v: activity_bills(v, data, occs, core) for v in VARIANTS}
    bill, var, flags = res["main"]
    total = sum(bill.values())
    core_total = sum(b for d, b in bill.items() if d in core)
    rows = []
    for a in acts:
        d = a["dwa_id"]
        b = bill.get(d, 0.0)
        rows.append([d, a["dwa_title"], a["gwa_id"], a["core_physical"], round(b, 2), round(math.sqrt(var.get(d, 0.0)), 2),
                     f"{b / total:.8f}", f"{b / core_total:.8f}" if d in core else ""])
    m = write_csv("data/processed/activity_wage_bill.csv",
                  ["dwa_id", "dwa_title", "gwa_id", "core_physical", "wage_bill", "wage_bill_se", "share_of_all_work",
                   "share_of_core_physical"], rows, IN, "src/s3_activity_wages.py")
    write_csv("data/processed/activity_wage_bill_variants.csv", ["dwa_id", "core_physical"] + VARIANTS,
              [[a["dwa_id"], a["core_physical"]] + [round(res[v][0].get(a["dwa_id"], 0.0), 2) for v in VARIANTS] for a in acts],
              IN, "src/s3_activity_wages.py")
    write_csv("data/processed/occupation_weight_flags.csv", ["onetsoc_code", "flag"],
              sorted([c, f] for c, f in flags.items() if f), IN, "src/s3_activity_wages.py")
    m.update(total_wage_bill=total, core_physical_wage_bill=core_total,
             variants_core_share={v: sum(b for d, b in res[v][0].items() if d in core) / sum(res[v][0].values()) for v in VARIANTS})
    return m


if __name__ == "__main__":
    print(build())
