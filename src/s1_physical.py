"""Step 1 (method 4.1): the table of Detailed Work Activities with the deterministic core-physical flag."""
from common import onet, write_csv, CORE_GWAS, ONET_ZIP


def build():
    names = {r["Element ID"]: r["Element Name"] for r in onet("Content Model Reference.txt")}
    linked = {r["DWA Element ID"] for r in onet("Tasks to DWAs.txt")}
    rows = []
    for r in onet("GWAs to IWAs to DWAs.txt"):
        g = r["GWA Element ID"]
        rows.append([r["DWA Element ID"], r["DWA Element Name"], r["IWA Element ID"], g, names.get(g, ""),
                     int(g in CORE_GWAS), int(r["DWA Element ID"] in linked)])
    rows.sort()
    return write_csv("data/processed/work_activities.csv",
                     ["dwa_id", "dwa_title", "iwa_id", "gwa_id", "gwa_title", "core_physical", "has_linked_task"],
                     rows, [ONET_ZIP], "src/s1_physical.py")


if __name__ == "__main__":
    print(build())
