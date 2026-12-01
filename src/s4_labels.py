"""Step 4 (method 6.1, 6.2): task labels and recorded volume from each dataset's own metadata, in one format.

One file per dataset in data/interim/labels/. Columns: dataset, layer, label, label_raw_example, hours, episodes.
Labels are merged only within a dataset. Hours are never added across layers.
An episode with several labels splits its hours and its episode count equally among them.
"""
import collections, gzip, json, re
import pyarrow.parquet as pq
from common import write_csv, path, not_in_this_copy

HEADER = ["dataset", "layer", "label", "label_raw_example", "hours", "episodes"]
DATASET_OF = {"droid": "droid", "fineart": "fineart", "nvidia": "nvidia_human_1m", "hubego": "hubego_100k"}
OUT = "data/interim/labels/{}.csv"


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s.lower())).strip()


def collect(dataset, layer, items, inputs):
    """items: iterable of (raw_label, hours_or_None, episodes). Merges identical normalised labels."""
    hours, eps, example, unl_h, unl_e, has_hours = collections.defaultdict(float), collections.defaultdict(float), {}, 0.0, 0.0, True
    for raw, h, e in items:
        n = norm(raw or "")
        if h is None:
            has_hours = False
        if not n:
            unl_h += h or 0.0
            unl_e += e
            continue
        hours[n] += h or 0.0
        eps[n] += e
        example.setdefault(n, raw)
    rows = [[dataset, layer, n, example[n], f"{hours[n]:.4f}" if has_hours else "", f"{eps[n]:.4f}"] for n in sorted(hours)]
    m = write_csv(OUT.format(dataset), HEADER, rows, inputs, "src/s4_labels.py")
    m.update(labels=len(rows), labelled_hours=sum(hours.values()) if has_hours else None, labelled_episodes=sum(eps.values()),
             unlabelled_hours=unl_h if has_hours else None, unlabelled_episodes=unl_e)
    return m


def per_episode(episodes, fps):
    for tasks, length in episodes:
        labs = sorted({t for t in tasks if t and t.strip()})
        h = length / fps / 3600
        if not labs:
            yield "", h, 1.0
        for t in labs:
            yield t, h / len(labs), 1.0 / len(labs)


def droid():
    d = "data/raw/droid/2026-11-29/"
    fps = json.load(open(path(d + "info.json")))["fps"]
    eps = ((e["tasks"], e["length"]) for e in map(json.loads, open(path(d + "episodes.jsonl"))))
    return collect("droid", "robot", per_episode(eps, fps), [d + "episodes.jsonl", d + "info.json"])


def fineart():
    d = "data/raw/fineart/2026-11-29/"
    fps = json.load(open(path(d + "info.json")))["fps"]
    t = pq.read_table(path(d + "episodes_file-000.parquet"), columns=["tasks", "length"]).to_pydict()
    return collect("fineart", "robot", per_episode(zip(t["tasks"], t["length"]), fps),
                   [d + "episodes_file-000.parquet", d + "info.json"])


def nvidia():
    f = "data/raw/nvidia_human_1m/2026-11-28/bls_work_index.json.gz"
    j = json.load(gzip.open(path(f)))
    c = {k: i for i, k in enumerate(j["group_columns"])}
    items, group_rows = [], []
    for g in j["groups"]:
        group_rows.append([g["name"], f"{g['hours']:.4f}", g["episodes"]])
        for t in g["tasks"]:
            items.append((t[c["task"]], t[c["hours"]], t[c["episodes"]]))
    items.append(("", j["unassigned"]["hours"], j["unassigned"]["episodes"]))
    write_csv("data/interim/nvidia_own_groups.csv", ["nvidia_group", "hours", "episodes"], group_rows, [f], "src/s4_labels.py")
    return collect("nvidia_human_1m", "human_video", items, [f])


def hubego():
    f = "data/raw/hubego_100k/2026-11-29/mono/meta/annotations.parquet"
    t = pq.read_table(path(f), columns=["description"]).to_pydict()
    return collect("hubego_100k", "human_video", ((d, None, 1.0) for d in t["description"]), [f])


def build():
    # A share copy lists the datasets it does not carry in config/share_copy.json (written by tools/build_share_export.py).
    # In the working repository that file does not exist, so every dataset is built and a missing raw file is an error.
    skip = not_in_this_copy()
    for f in (droid, fineart, nvidia, hubego):
        if DATASET_OF[f.__name__] in skip:
            print("skipped", DATASET_OF[f.__name__], "(not included in this copy)")
    return {f.__name__: f() for f in (droid, fineart, nvidia, hubego) if DATASET_OF[f.__name__] not in skip}


if __name__ == "__main__":
    for k, v in build().items():
        print(k, {x: v[x] for x in ("rows", "labelled_hours", "labelled_episodes", "unlabelled_hours", "unlabelled_episodes")})
