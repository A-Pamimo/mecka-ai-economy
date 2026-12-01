"""Preview (decision 0025): Claude Code's matches for the 151 FineART task labels.

Claude Code read all 151 labels and the 531 core physical work activities, then wrote the ordered rules below so
that every match is visible and repeatable. The first rule that fires decides. `same` means the label is an instance
of the activity; `related` means it is only part of it or a neighbour, and the label then counts as unmatched.
Sorting activities sit outside the core 531 in O*NET (under "Processing Information"); they are allowed here and
flagged, because a third of FineART is sorting.
"""
import re, sys
sys.path.insert(0, "src")
from common import read_csv, write_csv

T = {  # the work activities used, by exact O*NET title; IDs are looked up, never typed
    "move": "Move materials, equipment, or supplies.",
    "store": "Store items.",
    "stock": "Stock supplies or merchandise.",
    "store_kitchen": "Store supplies or goods in kitchens or storage areas.",
    "sort": "Sort materials or products.",  # outside the core 531
    "tables": "Arrange tables or dining areas.",
    "package": "Package materials or products.",
    "package_food": "Package food or supplies.",
    "unload": "Unload materials or equipment.",
    "connect": "Connect electrical components or equipment.",
    "trash_remove": "Remove trash.",
    "trash_dispose": "Dispose of trash or waste materials.",
    "clean_equipment": "Clean equipment or supplies.",
    "clean_objects": "Clean objects.",
    "housekeeping": "Perform housekeeping duties.",
    "medical_supplies": "Prepare medical supplies or equipment for use.",
    "display": "Arrange items for use or display.",
    "cables": "Lay cables to connect equipment.",
    "replace_parts": "Replace worn equipment components.",
    "records": "Store records or related materials.",
}
_by_title = {a["dwa_title"]: a["dwa_id"] for a in read_csv("data/processed/work_activities.csv")}
A = {k: _by_title[v] for k, v in T.items()}  # raises KeyError if a title is not in O*NET 31.0
RULES = [  # (pattern on the lower-cased label, activity key, same|related, reason)
    (r"trash.*bag|remove bag", "trash_remove", "same", "taking out and replacing a trash bag"),
    (r"trash", "trash_dispose", "same", "putting trash in a bin"),
    (r"clean tablet", "clean_equipment", "same", "cleaning a device"),
    (r"apply microfiber cloth", "clean_objects", "related", "wiping is implied but the label does not say what is cleaned"),
    (r"roll bandage", "medical_supplies", "same", "rolling bandages prepares medical supplies"),
    (r"\bfold\b|roll (microfiber )?towel|roll napkin", "housekeeping", "related", "folding linen is part of housekeeping; O*NET has no activity for folding itself"),
    (r"set table|breakfast setting|on tray", "tables", "same", "laying out place settings"),
    (r"set up tray", "tables", "related", "the label does not say it is a dining tray"),
    (r"build produce basket", "package_food", "same", "assembling a basket of produce"),
    (r"wrap|\bpack\b|zip bag", "package", "same", "wrapping or packing items"),
    (r"unpack boxes", "unload", "same", "emptying boxes"),
    (r"unpack", "unload", "related", "emptying a personal bag"),
    (r"plug in|insert usb", "connect", "same", "plugging in a cable or charger"),
    (r"insert battery|screw lightbulb", "replace_parts", "related", "fitting a consumable part"),
    (r"ziptie|coil|cables in duct", "cables", "related", "tidying cables, not laying them to connect equipment"),
    (r"unhang", "store", "related", "taking items down"),
    (r"\bhang\b", "store", "same", "hanging items in their place"),
    (r"flowers into a va", "display", "same", "arranging flowers for display"),
    (r"\bsort", "sort", "same", "sorting objects"),
    (r"stock|shelf spices|on(to)? (a |the )?shelf|into the shelf", "stock", "same", "putting goods on a shelf"),
    (r"tupperware", "store_kitchen", "same", "storing food in containers"),
    (r"organize paper", "records", "related", "tidying paper, not filing records"),
    (r"prefit", "store", "related", "the label is unclear"),
    (r"into (a |the )?(bin|basket|container|organizer|supply box)|in (gardening bag|baskets?)|in basket|into bin|into bins|in baskets/containers|baskets/containers", "store", "same", "putting items into a container"),
    (r"stack|nest|organi[sz]e|place coffee mugs", "store", "same", "stacking or putting items away"),
    (r"pick|place", "move", "same", "picking up and placing an object"),
]


def match(label):
    low = label.lower()
    for pat, key, kind, why in RULES:
        if re.search(pat, low):
            return A[key], kind, why
    return "", "none", "no rule"


def build():
    title = {a["dwa_id"]: a["dwa_title"] for a in read_csv("data/processed/work_activities.csv")}
    core = {a["dwa_id"] for a in read_csv("data/processed/work_activities.csv") if a["core_physical"] == "1"}
    rows = []
    for r in sorted(read_csv("data/interim/labels/fineart.csv"), key=lambda r: -float(r["hours"])):
        d, kind, why = match(r["label_raw_example"])
        rows.append([r["label"], r["label_raw_example"], r["hours"], d, title.get(d, ""), kind, int(d in core) if d else "", why])
    return write_csv("data/interim/preview/fineart_matches_claude.csv",
                     ["label", "label_raw", "hours", "dwa_id", "dwa_title", "match", "in_core_531", "reason"], rows,
                     ["data/interim/labels/fineart.csv", "data/processed/work_activities.csv"], "src/preview/p1_fineart_match.py")


if __name__ == "__main__":
    build()
    import collections
    rows = read_csv("data/interim/preview/fineart_matches_claude.csv")
    for r in rows:
        print(f"{float(r['hours']):6.1f} | {r['label_raw'][:52]:52} | {r['match']:7} | {r['dwa_title'][:45]}")
    h = collections.Counter()
    for r in rows:
        h[(r["match"], r["dwa_title"])] += float(r["hours"])
    print()
    for k, v in h.most_common():
        print(f"{v:7.1f}", k)
