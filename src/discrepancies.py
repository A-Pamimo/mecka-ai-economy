"""Register of differences between what a source states and what its own files give.

usage: python3 src/discrepancies.py        (from the repository root)

Writes docs/discrepancies.csv and docs/discrepancies.md.

Each row has two sides:
  - what the source states, quoted from a page or paper, with the place and the date it was read;
  - what we computed from the source's raw files, with the files used.
The "reading" column says what the difference means. A difference is not an error by default: several rows are two
correct measurements of different things, or a dataset that grew after its paper.

The stated side is typed in below by hand from the snapshots named in each row. The computed side is recomputed on
every run from the raw files. If a raw file is not in this copy of the repository, the last recorded value is kept and
the row says so. If a recomputed value differs from the value pinned below, the script stops with an error, so a
changed source file cannot slip through unnoticed.
"""
import csv, glob, gzip, json, os, sys
from common import path, onet

OUT_CSV, OUT_MD = "docs/discrepancies.csv", "docs/discrepancies.md"
COLS = ["id", "source", "quantity", "source_states", "stated_where", "we_found", "found_from", "recomputed_this_run",
        "reading", "what_we_do"]
READ = "2026-11-28"  # date the stated side was read, unless a row says otherwise


def have(*rels):
    return all(os.path.exists(path(r)) for r in rels)


# ---------- computed sides. Each returns a string, or None when its raw files are not in this copy. ----------
D29 = "data/raw/droid/2026-11-29/"
F29 = "data/raw/fineart/2026-11-29/"
NV = "data/raw/nvidia_human_1m/2026-11-28/bls_work_index.json.gz"
HUB = "data/raw/hubego_100k/2026-11-29/"
OXE = "data/raw/open_x_embodiment/2026-11-28/dataset_sheet.csv"
ANT = "data/raw/anthropic_robot_exposure/2026-11-28/"
_cache = {}


def droid():
    if "droid" not in _cache:
        fps = json.load(open(path(D29 + "info.json")))["fps"]
        n = frames = labelled = lab_frames = 0
        strings = set()
        for line in open(path(D29 + "episodes.jsonl")):
            e = json.loads(line)
            labs = {t for t in e["tasks"] if t and t.strip()}
            n += 1; frames += e["length"]; strings |= labs
            if labs:
                labelled += 1; lab_frames += e["length"]
        _cache["droid"] = dict(n=n, frames=frames, fps=fps, hours=frames / fps / 3600, labelled=labelled,
                               lab_hours=lab_frames / fps / 3600, strings=len(strings))
    return _cache["droid"]


def droid_episodes():
    if not have(D29 + "info.json", D29 + "episodes.jsonl"): return None
    d = droid(); return f"{d['n']:,} episodes, of which {d['labelled']:,} carry a task instruction"


def droid_hours():
    if not have(D29 + "info.json", D29 + "episodes.jsonl"): return None
    d = droid(); return f"{d['hours']:,.1f} hours ({d['frames']:,} frames at {d['fps']} per second); {d['lab_hours']:,.1f} hours in episodes that carry an instruction"


def droid_tasks():
    if not have(D29 + "info.json", D29 + "episodes.jsonl"): return None
    return f"{droid()['strings']:,} distinct instruction strings"


def openx():
    if not have(OXE): return None
    rows = list(csv.reader(open(path(OXE), encoding="utf8")))
    stated = next(r[4] for r in rows if len(r) > 4 and r[2].startswith("# Total Episodes"))
    start = next(i for i, r in enumerate(rows) if len(r) > 3 and r[1] == "Dataset" and r[3] == "# Episodes")
    vals = [int(r[3].replace(",", "")) for r in rows[start + 1:] if r[1].strip() and r[3].replace(",", "").strip().isdigit()]
    return f"{sum(vals):,} episodes summed over {len(vals)} listed datasets (the sheet's own total cell: {stated})"


def openx_droid():
    if not have(OXE): return None
    rows = list(csv.reader(open(path(OXE), encoding="utf8")))
    return next(f"{int(r[3].replace(',', '')):,} episodes in the DROID row" for r in rows if len(r) > 3 and r[1].strip() == "DROID")


def hubego():
    if "hub" not in _cache:
        import pyarrow.parquet as pq
        a, b = "videos/observation.images.main/from_timestamp", "videos/observation.images.main/to_timestamp"
        rows = []
        for f in sorted(glob.glob(path(HUB + "meta/episodes/chunk-*/file-*.parquet"))):
            rows += pq.read_table(f, columns=["episode_index", "length", a, b]).to_pylist()
        sec = lambda r: r[b] - r[a]
        _cache["hub"] = dict(n=len(rows), frames=sum(r["length"] for r in rows), video_h=sum(map(sec, rows)) / 3600,
                             r1=sum(sec(r) for r in rows if r["episode_index"] <= 72753) / 3600,
                             r2=sum(sec(r) for r in rows if r["episode_index"] >= 72754) / 3600,
                             fps=json.load(open(path(HUB + "meta/info.json")))["fps"])
    return _cache["hub"]


def hub_ok():
    return have(HUB + "meta/info.json") and glob.glob(path(HUB + "meta/episodes/chunk-*/file-*.parquet"))


def hubego_hours():
    if not hub_ok(): return None
    h = hubego()
    return (f"{h['video_h']:,.2f} hours of real video length (sum of each episode's video end time minus start time); "
            f"{h['frames'] / h['fps'] / 3600:,.1f} hours if the {h['frames']:,} frames are divided by exactly {h['fps']} per second; "
            f"the cameras average {h['frames'] / (h['video_h'] * 3600):.3f} frames per second")


def hubego_releases():
    if not hub_ok(): return None
    h = hubego(); return f"{h['r1']:,.2f} + {h['r2']:,.2f} = {h['r1'] + h['r2']:,.2f} hours of real video length"


def nvidia():
    if not have(NV): return None
    j = json.load(gzip.open(path(NV)))
    a, u = sum(g["hours"] for g in j["groups"]), j["unassigned"]["hours"]
    ea, eu = sum(g["episodes"] for g in j["groups"]), j["unassigned"]["episodes"]
    return (f"{a:,.0f} hours assigned to {len(j['groups'])} occupation groups + {u:,.0f} unassigned = {a + u:,.0f} hours; "
            f"{ea:,} + {eu:,} = {ea + eu:,} episodes")


def fineart():
    if not have(F29 + "info.json"): return None
    i = json.load(open(path(F29 + "info.json")))
    return f"{i['total_episodes']:,} episodes, {i['total_frames'] / i['fps'] / 3600:,.1f} hours ({i['total_frames']:,} frames at {i['fps']} per second), {i['total_tasks']} tasks"


def fineart_pickplace():
    lab = "data/interim/labels/fineart.csv"
    if not have(lab): return None
    rows = list(csv.DictReader(open(path(lab), encoding="utf8")))
    words = {"pick", "place", "placing", "put", "sort"}
    share = sum(float(r["hours"]) for r in rows if words & set(r["label"].split())) / sum(float(r["hours"]) for r in rows)
    return f"{share:.0%} of hours sit under task names that contain the word pick, place, put or sort"


def anthropic_tasks():
    if not have(ANT + "robot_exposure_tasks.csv"): return None
    csv.field_size_limit(10 ** 9)
    n = sum(1 for _ in csv.reader(open(path(ANT + "robot_exposure_tasks.csv"), newline="", encoding="utf8"))) - 1
    return f"{n:,} task rows in Anthropic's file; {len(onet('Task Statements.txt')):,} task statements in O*NET 31.0"


def anthropic_licence():
    if not have(ANT + "hf_dataset_api.json"): return None
    a = json.load(open(path(ANT + "hf_dataset_api.json")))
    return f"hosting page metadata for the whole repository: license \"{(a.get('cardData') or {}).get('license')}\""


# ---------- the register ----------
ROWS = [
 dict(id="D-01", source="DROID", quantity="Number of episodes",
      source_states="\"76k demonstration trajectories\"",
      stated_where="Project page droid-dataset.github.io and the owners' paper (arXiv 2403.12945, page 1); snapshots data/raw/droid/2026-11-28/site.html and arxiv_2403.12945.pdf",
      fn=droid_episodes, found_from=D29 + "info.json and episodes.jsonl (the copy cadene/droid_1.0.1 on Hugging Face, read 2026-11-29)",
      pin="95,600 episodes, of which 74,697 carry a task instruction",
      reading="Not explained. The copy holds about a quarter more episodes than the paper counts, and the Open X-Embodiment list gives a third figure (row D-04). We have not established why. The paper is not shown to be wrong.",
      what_we_do="We count only episodes that carry a task instruction, and we quote every DROID size with its source and date."),
 dict(id="D-02", source="DROID", quantity="Hours of data",
      source_states="\"350h of interaction data\"",
      stated_where="Same project page and paper as D-01",
      fn=droid_hours, found_from=D29 + "info.json and episodes.jsonl",
      pin="511.3 hours (27,612,581 frames at 15 per second); 366.9 hours in episodes that carry an instruction",
      reading="Not explained, same cause as D-01 (Assumed). The labelled part of the copy, 366.9 hours, is close to the paper's 350.",
      what_we_do="The note uses 366.9 labelled hours, and says so. It never uses 350 or 511 as DROID's size without naming which."),
 dict(id="D-03", source="DROID", quantity="Number of tasks",
      source_states="\"86 tasks\"",
      stated_where="Same project page and paper as D-01",
      fn=droid_tasks, found_from=D29 + "episodes.jsonl",
      pin="49,606 distinct instruction strings",
      reading="Different units, both right. The paper counts 86 task categories. The files hold free-text instructions written by the people collecting, almost one per episode.",
      what_we_do="We match the free-text instructions, not the 86 categories, and we say that most of them describe single motions."),
 dict(id="D-04", source="DROID, as listed by Open X-Embodiment", quantity="Number of episodes",
      source_states="76k (DROID paper); 95,600 (the copy, row D-01)",
      stated_where="See D-01",
      fn=openx_droid, found_from=OXE + " (the Open X-Embodiment dataset list, read 2026-11-28)",
      pin="92,233 episodes in the DROID row",
      reading="Three sources, three counts for one dataset. Not resolved.",
      what_we_do="Open X-Embodiment labels are left out of this edition, so only the figures in D-01 and D-02 are used."),
 dict(id="D-05", source="DROID", quantity="Licence",
      source_states="\"under CC-BY 4.0 license\" (owners' paper)",
      stated_where="arXiv 2403.12945, page 1; snapshot data/raw/droid/2026-11-28/arxiv_2403.12945.pdf",
      fn=None, found_from="data/raw/droid/2026-11-28/hf_api.json (the copy's own page metadata)",
      pin="the Hugging Face copy is tagged \"apache-2.0\"; the project page states no licence",
      reading="The tag was set by the person who uploaded the copy, not by the owners. The owners' statement governs (Assumed).",
      what_we_do="We credit DROID under CC BY 4.0 and record that the file came from a third-party copy."),
 dict(id="D-06", source="Open X-Embodiment", quantity="Number of episodes",
      source_states="\"1M+ real robot trajectories\"",
      stated_where="Project page robotics-transformer-x.github.io; snapshot data/raw/open_x_embodiment/2026-11-28/site.html",
      fn=openx, found_from=OXE,
      pin="2,419,193 episodes summed over 72 listed datasets (the sheet's own total cell: 2,419,193)",
      reading="The list has grown since the page was written (Assumed). Both are right for their dates.",
      what_we_do="Not used in this edition. If used later, the size is taken from the list with its date."),
 dict(id="D-07", source="HubEgo-100K", quantity="Hours of video",
      source_states="\"20,113 hours\" in the headline, set beside 2,171,480,379 frames at 30 frames per second",
      stated_where="Dataset page huggingface.co/datasets/HubLabs/HubEgo-100K, read 2026-11-29; snapshot data/raw/hubego_100k/2026-11-29/README.md and meta/info.json",
      fn=hubego_hours, found_from=HUB + "meta/episodes/ (four files) and meta/info.json",
      pin="20,113.12 hours of real video length (sum of each episode's video end time minus start time); 20,106.3 hours if the 2,171,480,379 frames are divided by exactly 30 per second; the cameras average 29.990 frames per second",
      reading="Both figures are right. They measure slightly different things: the headline is real video length, and frames divided by 30 assumes cameras that run at exactly 30 frames per second, which they do not quite do. The frame count matches the files exactly. Only the page's layout puts the two side by side.",
      what_we_do="Where HubEgo hours are used, we use real video length, the same measure as the owners' headline. This edition uses HubEgo's episode counts only."),
 dict(id="D-08", source="HubEgo-100K", quantity="Hours per release",
      source_states="Release table: 10,124 + 9,990 hours, which add to 20,114, beside a headline of 20,113",
      stated_where="Same dataset page as D-07",
      fn=hubego_releases, found_from=HUB + "meta/episodes/, split at episode 72,753 as the release table states",
      pin="10,123.54 + 9,989.58 = 20,113.12 hours of real video length",
      reading="Rounding only. Each release was rounded before the two were added.",
      what_we_do="Nothing to correct. Recorded so the one-hour gap is not mistaken for a data problem."),
 dict(id="D-09", source="HubEgo-100K", quantity="Size in the paper against size on the page",
      source_states="Paper: \"10,124 hours\" for the first release. Page: 20,113 hours. The name refers to a target of 100,000 hours.",
      stated_where="arXiv 2611.21938, page 1 (snapshot data/raw/hubego_100k/2026-11-28/arxiv_2611.21938.pdf); dataset page as D-07",
      fn=None, found_from="see D-07 and D-08",
      pin="release 1 is 10,123.54 hours in the files; releases 1 and 2 together are 20,113.12",
      reading="The dataset doubled between the paper and the page. Both are right for their dates.",
      what_we_do="Every dataset size in this work carries the date it was read."),
 dict(id="D-10", source="EgoVerse", quantity="Hours, episodes and tasks",
      source_states="Read 2026-11-28: paper 1,362 hours, 80k episodes; egoverse.ai 4,003 hours, about 80k episodes, 1,965 tasks; explorer 7,170 hours, 661,652 episodes, 45,521 tasks. Read again 2026-12-01: paper and egoverse.ai unchanged (the files are byte-identical); explorer 8,656 hours 16 minutes, 823,550 episodes, 46,416 tasks.",
      stated_where="arXiv 2604.07607 version 1, page 1; egoverse.ai; partners.mecka.ai/egoverse. Snapshots in data/raw/egoverse/2026-11-28/ and data/raw/egoverse/2026-12-01/ in the working repository; the paper and the two web pages carry no licence that allows copying them into a shared repository",
      fn=None, found_from="nothing computed: the bulk metadata is not openly downloadable",
      pin="no figure reproduced",
      reading="A living dataset shown at three stages of growth (Assumed). The explorer grew by 1,486 hours and 161,898 episodes between 28 November and 1 December, which supports that reading. Not resolved: we could not compute any of the figures.",
      what_we_do="EgoVerse is cited, not analysed, in this edition."),
 dict(id="D-11", source="EgoVerse", quantity="Licence for the data",
      source_states="Contributor guide: \"CC BY-SA 4.0\". Code repository: MIT. Explorer, on each visible episode: \"apache-2.0\".",
      stated_where="github.com/GaTech-RL2/EgoVerse (CONTRIBUTING_DATA.md and LICENSE); partners.mecka.ai/egoverse. Snapshots in data/raw/egoverse/2026-11-28/ and data/raw/egoverse/2026-12-01/; all three statements unchanged on 2026-12-01. The two licence files are MIT-licensed and are in the share copy; the explorer page is not",
      fn=None, found_from="nothing computed",
      pin="three statements; which one governs the data is not stated",
      reading="Not resolved. It matters because a share-alike licence would carry over to anything built from the task labels.",
      what_we_do="No EgoVerse data is used or copied until its owners say which licence applies."),
 dict(id="D-12", source="Anthropic robot exposure data", quantity="Licence",
      source_states="\"Data released under CC BY 4.0.\"",
      stated_where="Data description, huggingface.co/datasets/Anthropic/EconomicIndex, folder robot_exposure; snapshot data/raw/anthropic_robot_exposure/2026-11-28/README.md",
      fn=anthropic_licence, found_from=ANT + "hf_dataset_api.json",
      pin="hosting page metadata for the whole repository: license \"mit\"",
      reading="Two statements. The data description is the more specific one. Either licence allows use with credit.",
      what_we_do="Credited as CC BY 4.0. Used for comparison only, never as an input."),
 dict(id="D-13", source="Anthropic robot exposure data against O*NET 31.0", quantity="Number of tasks",
      source_states="18,796 tasks, built on O*NET 29.3",
      stated_where="Same data description as D-12",
      fn=anthropic_tasks, found_from=ANT + "robot_exposure_tasks.csv and data/raw/onet/2026-11-28/db_31_0_text.zip",
      pin="18,796 task rows in Anthropic's file; 18,838 task statements in O*NET 31.0",
      reading="A version difference of 42 tasks, not an error. Anthropic's count matches its own file exactly.",
      what_we_do="This work is built on O*NET 31.0. Any comparison with Anthropic's ratings must first map between the two versions."),
 dict(id="M-01", source="FineART", quantity="Episodes, hours and tasks",
      source_states="\"40,543 teleoperated episodes (1,718 hours)\" and \"151 tasks\"",
      stated_where="Dataset page huggingface.co/datasets/lerobot/FineART; snapshot data/raw/fineart/2026-11-28/README.md",
      fn=fineart, found_from=F29 + "info.json",
      pin="40,543 episodes, 1,717.9 hours (185,534,500 frames at 30 per second), 151 tasks",
      reading="Matches.",
      what_we_do="Used as stated."),
 dict(id="M-02", source="FineART", quantity="Share that is pick-and-place and sorting",
      source_states="\"everyday pick-and-place and sorting (~77% of hours)\"",
      stated_where="Same dataset page as M-01",
      fn=fineart_pickplace, found_from="data/interim/labels/fineart.csv (built from " + F29 + "episodes_file-000.parquet)",
      pin="73% of hours sit under task names that contain the word pick, place, put or sort",
      reading="Close. A word count on task names is a rough check, and the owners do not publish how they grouped tasks.",
      what_we_do="The note makes its own, narrower statement from the matching and does not rely on the 77%."),
 dict(id="M-03", source="NVIDIA PhysicalAI Human-1M, 100K-hour subset", quantity="Hours and episodes",
      source_states="\"100,000 hours\" and \"3,405,573 episodes\"",
      stated_where="Dataset page huggingface.co/datasets/nvidia/PhysicalAI-Human-1M-100K; snapshot data/raw/nvidia_human_1m/2026-11-28/dataset_README.md",
      fn=nvidia, found_from=NV,
      pin="53,835 hours assigned to 25 occupation groups + 46,165 unassigned = 100,000 hours; 1,781,276 + 1,624,297 = 3,405,573 episodes",
      reading="Matches. Note that 46% of the hours are not assigned to any occupation group, by the owner's own rules.",
      what_we_do="Shares are computed over the 53,835 assigned hours, and the note says that 46% is unassigned."),
]


def main():
    old = {}
    if os.path.exists(path(OUT_CSV)):
        old = {r["id"]: r for r in csv.DictReader(open(path(OUT_CSV), encoding="utf8"))}
    out, bad = [], []
    for r in ROWS:
        got = r["fn"]() if r["fn"] else None
        if r["fn"] is None:
            found, how = r["pin"], "read, not computed"
        elif got is None:
            found, how = old.get(r["id"], {}).get("we_found", r["pin"]), "no: raw files are not in this copy; value carried from the working repository"
        else:
            found, how = got, "yes"
            if got != r["pin"]:
                bad.append((r["id"], r["pin"], got))
        out.append([r["id"], r["source"], r["quantity"], r["source_states"], r["stated_where"], found, r["found_from"], how,
                    r["reading"], r["what_we_do"]])
    os.makedirs(path("docs"), exist_ok=True)
    with open(path(OUT_CSV), "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(COLS); w.writerows(out)
    with open(path(OUT_MD), "w", encoding="utf8") as f:
        f.write("# Where sources and their own files differ\n\n"
                "This page is written by `src/discrepancies.py`. Do not edit it by hand.\n\n"
                "Each entry sets what a source states beside what we computed from that source's own files. "
                "A difference is not an error by default. The \"What it means\" line says which entries are two correct "
                "measurements of different things, which are growth after a paper was published, and which are not resolved. "
                "Entries beginning with M are checks that matched, kept so the list shows what was tested and not only what differed.\n\n"
                "To reproduce the computed side: `python3 src/discrepancies.py` from the top folder. "
                "The same table is in `docs/discrepancies.csv`.\n")
        for o in out:
            d = dict(zip(COLS, o))
            f.write(f"\n## {d['id']}. {d['source']}: {d['quantity'].lower()}\n\n"
                    f"- **The source states:** {d['source_states']}\n"
                    f"- **Where it says so:** {d['stated_where']}\n"
                    f"- **What we found:** {d['we_found']}\n"
                    f"- **Computed from:** {d['found_from']}\n"
                    f"- **Recomputed in this run:** {d['recomputed_this_run']}\n"
                    f"- **What it means:** {d['reading']}\n"
                    f"- **What this work does about it:** {d['what_we_do']}\n")
    n_yes = sum(o[7] == "yes" for o in out)
    print(f"{len(out)} entries written; {n_yes} recomputed from raw files in this run")
    for i, pin, got in bad:
        print(f"CHANGED {i}: expected [{pin}] but computed [{got}]")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
