"""Draw the 200 work activities the human labels as physical or not (method 4.2, step 4).

The sheet shows only the ID and title, so the labeller sees neither the O*NET heading nor any model answer.
Seed 20261129. Run from the repository root:  python3 src/draw_physical_sample.py
"""
import random, sys
sys.path.insert(0, "src")
from common import read_csv, write_csv

acts = read_csv("data/processed/work_activities.csv")
rng = random.Random(20261129)
pick = rng.sample(sorted(a["dwa_id"] for a in acts), 200)
title = {a["dwa_id"]: a["dwa_title"] for a in acts}
print(write_csv("evals/gold/physical_sample_v1.csv", ["dwa_id", "dwa_title", "physical_yes_or_no", "note"],
                [[d, title[d], "", ""] for d in pick], ["data/processed/work_activities.csv"], "src/draw_physical_sample.py"))
