"""Step 2 (method 5.1): wage bill for each O*NET occupation with task statements, from the national wage file."""
import collections, math
import openpyxl
from common import onet, write_csv, read_csv, path, ONET_ZIP, OEWS_XLSX

COMBINED = "config/oews_combined_groups.csv"


def num(v):
    return float(v) if isinstance(v, (int, float)) else None


def build():
    occ_title = {r["O*NET-SOC Code"]: r["Title"] for r in onet("Occupation Data.txt")}
    with_tasks = sorted({r["O*NET-SOC Code"] for r in onet("Task Statements.txt")})
    by_soc6 = collections.defaultdict(list)
    for o in with_tasks:
        by_soc6[o[:7]].append(o)
    combined = collections.defaultdict(list)
    for r in read_csv(COMBINED):
        combined[r["oews_code"]].append(r["onet_soc6"])

    ws = openpyxl.load_workbook(path(OEWS_XLSX), read_only=True).worksheets[0]
    it = ws.iter_rows(values_only=True)
    ix = {k: i for i, k in enumerate(next(it))}
    rows, excluded, total = [], [], None
    seen_soc6 = set()
    for r in it:
        grp, code, title = r[ix["O_GROUP"]], r[ix["OCC_CODE"]], r[ix["OCC_TITLE"]]
        emp, amean, hmean = num(r[ix["TOT_EMP"]]), num(r[ix["A_MEAN"]]), num(r[ix["H_MEAN"]])
        if grp == "total":
            total = (emp, amean)
        if grp != "detailed":
            continue
        hourly_only = amean is None and hmean is not None
        wage = amean if amean is not None else (hmean * 2080 if hmean is not None else None)
        bill = emp * wage if emp is not None and wage is not None else None
        e, m = num(r[ix["EMP_PRSE"]]), num(r[ix["MEAN_PRSE"]])
        rse = math.sqrt((e or 0) ** 2 + (m or 0) ** 2)
        targets = [s for s in combined[code] if s in by_soc6] if code in combined else ([code] if code in by_soc6 else [])
        if not targets or bill is None:
            excluded.append([code, title, emp, bill, "no O*NET occupation with tasks" if not targets else "no wage"])
            continue
        seen_soc6.update(targets)
        # Method 5.1: a wage code's bill is divided equally among its detailed codes that have O*NET task
        # statements, and each detailed code's part equally among the O*NET occupations under it.
        for s in targets:
            n = len(targets) * len(by_soc6[s])
            for o in by_soc6[s]:
                rows.append([o, occ_title[o], code, title, n, round(emp / n, 2), round(bill / n, 2), round(rse, 3),
                             int(hourly_only), int(code in combined), int((e or 0) > 10)])
    rows.sort()
    no_wage = sorted(s for s in by_soc6 if s not in seen_soc6)
    m1 = write_csv("data/processed/occupation_wage_bill.csv",
                   ["onetsoc_code", "occupation_title", "oews_code", "oews_title", "onet_codes_sharing", "employment",
                    "wage_bill", "rse_pct", "hourly_only", "combined_group", "emp_rse_above_10"],
                   rows, [ONET_ZIP, OEWS_XLSX, COMBINED], "src/s2_wages.py")
    write_csv("data/processed/oews_codes_excluded.csv", ["oews_code", "oews_title", "employment", "wage_bill", "reason"],
              sorted(excluded), [ONET_ZIP, OEWS_XLSX, COMBINED], "src/s2_wages.py")
    write_csv("data/processed/onet_codes_without_wage.csv", ["soc6", "onetsoc_codes"],
              [[s, " ".join(by_soc6[s])] for s in no_wage], [ONET_ZIP, OEWS_XLSX, COMBINED], "src/s2_wages.py")
    m1["national_total"] = total
    return m1


if __name__ == "__main__":
    print(build())
