"""Shared helpers for the pipeline. Standard library, plus openpyxl and pyarrow where a step needs them."""
import csv, hashlib, io, json, os, subprocess, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ONET_ZIP = "data/raw/onet/2026-11-28/db_31_0_text.zip"
OEWS_XLSX = "data/raw/oews_national/2026-11-29/oesm25nat/national_M2025_dl.xlsx"
CORE_GWAS = {"4.A.3.a.1", "4.A.3.a.2", "4.A.3.a.3", "4.A.3.a.4", "4.A.3.b.4", "4.A.3.b.5"}


def path(rel):
    return os.path.join(ROOT, rel)


def sha256(rel):
    return hashlib.sha256(open(path(rel), "rb").read()).hexdigest()


def onet(name):
    """Read one tab-separated table from the O*NET zip as a list of dicts."""
    with zipfile.ZipFile(path(ONET_ZIP)) as z:
        with z.open(f"db_31_0_text/{name}") as f:
            return list(csv.DictReader(io.TextIOWrapper(f, encoding="utf8"), delimiter="\t"))


def write_csv(rel, header, rows, inputs, code):
    """Write a derived table and its sidecar record (plan section 5)."""
    os.makedirs(os.path.dirname(path(rel)), exist_ok=True)
    with open(path(rel), "w", newline="", encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    meta = {"output": rel, "rows": len(rows), "sha256": sha256(rel), "code": code, "built_on_commit": commit,
            "inputs": {i: sha256(i) for i in inputs}}
    json.dump(meta, open(path(rel) + ".meta.json", "w"), indent=1)
    return meta


def read_csv(rel):
    return list(csv.DictReader(open(path(rel), encoding="utf8")))


def not_in_this_copy():
    """Datasets a share copy does not carry. Empty in the working repository, where config/share_copy.json does not exist."""
    f = path("config/share_copy.json")
    return set(json.load(open(f))["datasets_not_included"]) if os.path.exists(f) else set()
