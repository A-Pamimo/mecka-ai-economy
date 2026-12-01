"""Side check for the preview: the physical share of work when occupations are weighted by employment, not by pay.

usage: python3 src/preview/p6_employment_share.py        (from the repository root, after src/run_groundwork.py)

The main run splits each occupation's wage bill across its tasks and on to work activities. This check runs the same
split with the number of people employed in place of the wage bill, for every variant of the task weights. It answers
one question: how much of the gap between this work's 17% of wages and published shares of working time comes from
physical work paying less? It reads the built tables and changes none of them.

Employment counts jobs, not hours. Part-time work is not adjusted for, so this is a share of jobs' task time under
the same frequency weights as the main run, and only an approximation of a share of hours.
"""
import json, sys
sys.path.insert(0, "src")
from common import read_csv, path, sha256
import s3_activity_wages as s3

OCC, ACT = "data/processed/occupation_wage_bill.csv", "data/processed/work_activities.csv"
occs, acts = read_csv(OCC), read_csv(ACT)
core = {a["dwa_id"] for a in acts if a["core_physical"] == "1"}
by_jobs = [dict(o, wage_bill=o["employment"]) for o in occs]
data = s3.load()


def share(rows, variant):
    bill, _, _ = s3.activity_bills(variant, data, rows, core)
    return sum(b for d, b in bill.items() if d in core) / sum(bill.values()), sum(bill.values())


by_variant = {}
for v in s3.VARIANTS:
    wage_share, wage_total = share(occs, v)
    job_share, job_total = share(by_jobs, v)
    assert abs(job_total - sum(float(o["employment"]) for o in occs)) < 1, "the split must not change total employment"
    by_variant[v] = {"core_physical_share_of_wages": round(wage_share, 6),
                     "core_physical_share_by_employment": round(job_share, 6)}
w, j = by_variant["main"]["core_physical_share_of_wages"], by_variant["main"]["core_physical_share_by_employment"]
out = {"main": by_variant["main"],
       "range_by_employment_across_variants": [min(x["core_physical_share_by_employment"] for x in by_variant.values()),
                                               max(x["core_physical_share_by_employment"] for x in by_variant.values())],
       "pay_per_job_in_core_physical_relative_to_all_other_work": round((w / j) / ((1 - w) / (1 - j)), 4),
       "by_variant": by_variant,
       "note": "Employment counts jobs, not hours; part-time work is not adjusted for.",
       "inputs": {OCC: sha256(OCC), ACT: sha256(ACT)}, "code": "src/preview/p6_employment_share.py"}
json.dump(out, open(path("outputs/preview/side_check_employment_share.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
