# Where sources and their own files differ

This page is written by `src/discrepancies.py`. Do not edit it by hand.

Each entry sets what a source states beside what we computed from that source's own files. A difference is not an error by default. The "What it means" line says which entries are two correct measurements of different things, which are growth after a paper was published, and which are not resolved. Entries beginning with M are checks that matched, kept so the list shows what was tested and not only what differed.

To reproduce the computed side: `python3 src/discrepancies.py` from the top folder. The same table is in `docs/discrepancies.csv`.

## D-01. DROID: number of episodes

- **The source states:** "76k demonstration trajectories"
- **Where it says so:** Project page droid-dataset.github.io and the owners' paper (arXiv 2403.12945, page 1); snapshots data/raw/droid/2026-11-28/site.html and arxiv_2403.12945.pdf
- **What we found:** 95,600 episodes, of which 74,697 carry a task instruction
- **Computed from:** data/raw/droid/2026-11-29/info.json and episodes.jsonl (the copy cadene/droid_1.0.1 on Hugging Face, read 2026-11-29)
- **Recomputed in this run:** yes
- **What it means:** Not explained. The copy holds about a quarter more episodes than the paper counts, and the Open X-Embodiment list gives a third figure (row D-04). We have not established why. The paper is not shown to be wrong.
- **What this work does about it:** We count only episodes that carry a task instruction, and we quote every DROID size with its source and date.

## D-02. DROID: hours of data

- **The source states:** "350h of interaction data"
- **Where it says so:** Same project page and paper as D-01
- **What we found:** 511.3 hours (27,612,581 frames at 15 per second); 366.9 hours in episodes that carry an instruction
- **Computed from:** data/raw/droid/2026-11-29/info.json and episodes.jsonl
- **Recomputed in this run:** yes
- **What it means:** Not explained, same cause as D-01 (Assumed). The labelled part of the copy, 366.9 hours, is close to the paper's 350.
- **What this work does about it:** The note uses 366.9 labelled hours, and says so. It never uses 350 or 511 as DROID's size without naming which.

## D-03. DROID: number of tasks

- **The source states:** "86 tasks"
- **Where it says so:** Same project page and paper as D-01
- **What we found:** 49,606 distinct instruction strings
- **Computed from:** data/raw/droid/2026-11-29/episodes.jsonl
- **Recomputed in this run:** yes
- **What it means:** Different units, both right. The paper counts 86 task categories. The files hold free-text instructions written by the people collecting, almost one per episode.
- **What this work does about it:** We match the free-text instructions, not the 86 categories, and we say that most of them describe single motions.

## D-04. DROID, as listed by Open X-Embodiment: number of episodes

- **The source states:** 76k (DROID paper); 95,600 (the copy, row D-01)
- **Where it says so:** See D-01
- **What we found:** 92,233 episodes in the DROID row
- **Computed from:** data/raw/open_x_embodiment/2026-11-28/dataset_sheet.csv (the Open X-Embodiment dataset list, read 2026-11-28)
- **Recomputed in this run:** yes
- **What it means:** Three sources, three counts for one dataset. Not resolved.
- **What this work does about it:** Open X-Embodiment labels are left out of this edition, so only the figures in D-01 and D-02 are used.

## D-05. DROID: licence

- **The source states:** "under CC-BY 4.0 license" (owners' paper)
- **Where it says so:** arXiv 2403.12945, page 1; snapshot data/raw/droid/2026-11-28/arxiv_2403.12945.pdf
- **What we found:** the Hugging Face copy is tagged "apache-2.0"; the project page states no licence
- **Computed from:** data/raw/droid/2026-11-28/hf_api.json (the copy's own page metadata)
- **Recomputed in this run:** read, not computed
- **What it means:** The tag was set by the person who uploaded the copy, not by the owners. The owners' statement governs (Assumed).
- **What this work does about it:** We credit DROID under CC BY 4.0 and record that the file came from a third-party copy.

## D-06. Open X-Embodiment: number of episodes

- **The source states:** "1M+ real robot trajectories"
- **Where it says so:** Project page robotics-transformer-x.github.io; snapshot data/raw/open_x_embodiment/2026-11-28/site.html
- **What we found:** 2,419,193 episodes summed over 72 listed datasets (the sheet's own total cell: 2,419,193)
- **Computed from:** data/raw/open_x_embodiment/2026-11-28/dataset_sheet.csv
- **Recomputed in this run:** yes
- **What it means:** The list has grown since the page was written (Assumed). Both are right for their dates.
- **What this work does about it:** Not used in this edition. If used later, the size is taken from the list with its date.

## D-07. HubEgo-100K: hours of video

- **The source states:** "20,113 hours" in the headline, set beside 2,171,480,379 frames at 30 frames per second
- **Where it says so:** Dataset page huggingface.co/datasets/HubLabs/HubEgo-100K, read 2026-11-29; snapshot data/raw/hubego_100k/2026-11-29/README.md and meta/info.json
- **What we found:** 20,113.12 hours of real video length (sum of each episode's video end time minus start time); 20,106.3 hours if the 2,171,480,379 frames are divided by exactly 30 per second; the cameras average 29.990 frames per second
- **Computed from:** data/raw/hubego_100k/2026-11-29/meta/episodes/ (four files) and meta/info.json
- **Recomputed in this run:** yes
- **What it means:** Both figures are right. They measure slightly different things: the headline is real video length, and frames divided by 30 assumes cameras that run at exactly 30 frames per second, which they do not quite do. The frame count matches the files exactly. Only the page's layout puts the two side by side.
- **What this work does about it:** Where HubEgo hours are used, we use real video length, the same measure as the owners' headline. This edition uses HubEgo's episode counts only.

## D-08. HubEgo-100K: hours per release

- **The source states:** Release table: 10,124 + 9,990 hours, which add to 20,114, beside a headline of 20,113
- **Where it says so:** Same dataset page as D-07
- **What we found:** 10,123.54 + 9,989.58 = 20,113.12 hours of real video length
- **Computed from:** data/raw/hubego_100k/2026-11-29/meta/episodes/, split at episode 72,753 as the release table states
- **Recomputed in this run:** yes
- **What it means:** Rounding only. Each release was rounded before the two were added.
- **What this work does about it:** Nothing to correct. Recorded so the one-hour gap is not mistaken for a data problem.

## D-09. HubEgo-100K: size in the paper against size on the page

- **The source states:** Paper: "10,124 hours" for the first release. Page: 20,113 hours. The name refers to a target of 100,000 hours.
- **Where it says so:** arXiv 2611.21938, page 1 (snapshot data/raw/hubego_100k/2026-11-28/arxiv_2611.21938.pdf); dataset page as D-07
- **What we found:** release 1 is 10,123.54 hours in the files; releases 1 and 2 together are 20,113.12
- **Computed from:** see D-07 and D-08
- **Recomputed in this run:** read, not computed
- **What it means:** The dataset doubled between the paper and the page. Both are right for their dates.
- **What this work does about it:** Every dataset size in this work carries the date it was read.

## D-10. EgoVerse: hours, episodes and tasks

- **The source states:** Read 2026-11-28: paper 1,362 hours, 80k episodes; egoverse.ai 4,003 hours, about 80k episodes, 1,965 tasks; explorer 7,170 hours, 661,652 episodes, 45,521 tasks. Read again 2026-12-01: paper and egoverse.ai unchanged (the files are byte-identical); explorer 8,656 hours 16 minutes, 823,550 episodes, 46,416 tasks.
- **Where it says so:** arXiv 2604.07607 version 1, page 1; egoverse.ai; partners.mecka.ai/egoverse. Snapshots in data/raw/egoverse/2026-11-28/ and data/raw/egoverse/2026-12-01/ in the working repository; the paper and the two web pages carry no licence that allows copying them into a shared repository
- **What we found:** no figure reproduced
- **Computed from:** nothing computed: the bulk metadata is not openly downloadable
- **Recomputed in this run:** read, not computed
- **What it means:** A living dataset shown at three stages of growth (Assumed). The explorer grew by 1,486 hours and 161,898 episodes between 28 November and 1 December, which supports that reading. Not resolved: we could not compute any of the figures.
- **What this work does about it:** EgoVerse is cited, not analysed, in this edition.

## D-11. EgoVerse: licence for the data

- **The source states:** Contributor guide: "CC BY-SA 4.0". Code repository: MIT. Explorer, on each visible episode: "apache-2.0".
- **Where it says so:** github.com/GaTech-RL2/EgoVerse (CONTRIBUTING_DATA.md and LICENSE); partners.mecka.ai/egoverse. Snapshots in data/raw/egoverse/2026-11-28/ and data/raw/egoverse/2026-12-01/; all three statements unchanged on 2026-12-01. The two licence files are MIT-licensed and are in the share copy; the explorer page is not
- **What we found:** three statements; which one governs the data is not stated
- **Computed from:** nothing computed
- **Recomputed in this run:** read, not computed
- **What it means:** Not resolved. It matters because a share-alike licence would carry over to anything built from the task labels.
- **What this work does about it:** No EgoVerse data is used or copied until its owners say which licence applies.

## D-12. Anthropic robot exposure data: licence

- **The source states:** "Data released under CC BY 4.0."
- **Where it says so:** Data description, huggingface.co/datasets/Anthropic/EconomicIndex, folder robot_exposure; snapshot data/raw/anthropic_robot_exposure/2026-11-28/README.md
- **What we found:** hosting page metadata for the whole repository: license "mit"
- **Computed from:** data/raw/anthropic_robot_exposure/2026-11-28/hf_dataset_api.json
- **Recomputed in this run:** no: raw files are not in this copy; value carried from the working repository
- **What it means:** Two statements. The data description is the more specific one. Either licence allows use with credit.
- **What this work does about it:** Credited as CC BY 4.0. Used for comparison only, never as an input.

## D-13. Anthropic robot exposure data against O*NET 31.0: number of tasks

- **The source states:** 18,796 tasks, built on O*NET 29.3
- **Where it says so:** Same data description as D-12
- **What we found:** 18,796 task rows in Anthropic's file; 18,838 task statements in O*NET 31.0
- **Computed from:** data/raw/anthropic_robot_exposure/2026-11-28/robot_exposure_tasks.csv and data/raw/onet/2026-11-28/db_31_0_text.zip
- **Recomputed in this run:** yes
- **What it means:** A version difference of 42 tasks, not an error. Anthropic's count matches its own file exactly.
- **What this work does about it:** This work is built on O*NET 31.0. Any comparison with Anthropic's ratings must first map between the two versions.

## M-01. FineART: episodes, hours and tasks

- **The source states:** "40,543 teleoperated episodes (1,718 hours)" and "151 tasks"
- **Where it says so:** Dataset page huggingface.co/datasets/lerobot/FineART; snapshot data/raw/fineart/2026-11-28/README.md
- **What we found:** 40,543 episodes, 1,717.9 hours (185,534,500 frames at 30 per second), 151 tasks
- **Computed from:** data/raw/fineart/2026-11-29/info.json
- **Recomputed in this run:** yes
- **What it means:** Matches.
- **What this work does about it:** Used as stated.

## M-02. FineART: share that is pick-and-place and sorting

- **The source states:** "everyday pick-and-place and sorting (~77% of hours)"
- **Where it says so:** Same dataset page as M-01
- **What we found:** 73% of hours sit under task names that contain the word pick, place, put or sort
- **Computed from:** data/interim/labels/fineart.csv (built from data/raw/fineart/2026-11-29/episodes_file-000.parquet)
- **Recomputed in this run:** yes
- **What it means:** Close. A word count on task names is a rough check, and the owners do not publish how they grouped tasks.
- **What this work does about it:** The note makes its own, narrower statement from the matching and does not rely on the 77%.

## M-03. NVIDIA PhysicalAI Human-1M, 100K-hour subset: hours and episodes

- **The source states:** "100,000 hours" and "3,405,573 episodes"
- **Where it says so:** Dataset page huggingface.co/datasets/nvidia/PhysicalAI-Human-1M-100K; snapshot data/raw/nvidia_human_1m/2026-11-28/dataset_README.md
- **What we found:** 53,835 hours assigned to 25 occupation groups + 46,165 unassigned = 100,000 hours; 1,781,276 + 1,624,297 = 3,405,573 episodes
- **Computed from:** data/raw/nvidia_human_1m/2026-11-28/bls_work_index.json.gz
- **Recomputed in this run:** yes
- **What it means:** Matches. Note that 46% of the hours are not assigned to any occupation group, by the owner's own rules.
- **What this work does about it:** Shares are computed over the 53,835 assigned hours, and the note says that 46% is unassigned.
