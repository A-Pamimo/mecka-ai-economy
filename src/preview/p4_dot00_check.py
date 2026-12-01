"""Side check for the preview: the '.00' sensitivity run named in method section 9 (review T-010, point R-c).

usage: python3 src/preview/p4_dot00_check.py        (from the repository root, after src/run_groundwork.py)

Where several O*NET occupations sit under one wage code, the main run splits that code's wage bill equally among them.
This check gives the whole of it to the occupation whose code ends in .00, where there is one, and recomputes the
physical share of the wage bill with the main task weights. It reads the built tables and changes none of them.
It is a side check, not yet one of the variants in src/s3_activity_wages.py.
"""
import collections, json, sys
sys.path.insert(0, "src")
from common import read_csv, path, sha256
import s3_activity_wages as s3

OCC, ACT = "data/processed/occupation_wage_bill.csv", "data/processed/work_activities.csv"
occs, acts = read_csv(OCC), read_csv(ACT)
core = {a["dwa_id"] for a in acts if a["core_physical"] == "1"}
by6 = collections.defaultdict(list)
for o in occs:
    by6[o["onetsoc_code"][:7]].append(o)
alt, changed = [], 0
for group in by6.values():
    dot = [o for o in group if o["onetsoc_code"].endswith(".00")]
    if len(group) > 1 and dot:
        changed += 1
        total = sum(float(o["wage_bill"]) for o in group)
        alt += [dict(o, wage_bill=str(total if o is dot[0] else 0.0)) for o in group]
    else:
        alt += group
data = s3.load()


def share(rows):
    bill, _, _ = s3.activity_bills("main", data, rows, core)
    return sum(b for d, b in bill.items() if d in core) / sum(bill.values()), sum(bill.values())


main_share, main_total = share(occs)
alt_share, alt_total = share(alt)
assert abs(main_total - alt_total) < 1, "the check must not change the total wage bill"
out = {"main_equal_split_core_physical_share": round(main_share, 6),
       "all_to_dot00_core_physical_share": round(alt_share, 6),
       "six_digit_codes_with_several_onet_occupations": sum(len(g) > 1 for g in by6.values()),
       "of_which_have_a_dot00_occupation_and_were_changed": changed,
       "inputs": {OCC: sha256(OCC), ACT: sha256(ACT)}, "code": "src/preview/p4_dot00_check.py"}
json.dump(out, open(path("outputs/preview/side_check_dot00.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
