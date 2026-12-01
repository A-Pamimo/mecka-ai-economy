---
license: cc-by-4.0
extra_gated_heading: Access HubEgo-100K
extra_gated_description: >-
  Free and open under CC BY 4.0, including commercial use. Fill in the short
  form below to get access.
extra_gated_prompt: >-
  HubEgo-100K is released under the Creative Commons Attribution 4.0 license (CC
  BY 4.0). Please credit the dataset when you use it. Hub Data, Inc. uses the
  information below only to manage access and share dataset updates. We do not
  sell it.
extra_gated_fields:
  Full name: text
  Organization or affiliation: text
  Country: country
  Intended use:
    type: select
    options:
    - Research (academic)
    - Research (industry)
    - Commercial product development
    - Evaluation / benchmarking
    - label: Other
      value: other
  I will credit the dataset: checkbox
  I agree that Hub may email me dataset updates: checkbox
extra_gated_button_content: Get access
pretty_name: HubEgo-100K
language:
- en
task_categories:
- robotics
- video-classification
- video-text-to-text
source_datasets:
- original
tags:
- LeRobot
- robotics
- egocentric
- manipulation
- dexterous-manipulation
- imitation-learning
- embodied-ai
- physical-ai
- vla
- world-model
- robot-learning
- egocentric-video
- first-person
- hand-object-interaction
- human-demonstrations
- imu
- video
- lerobot
- skilled-work
- manual-work
- datasets
size_categories:
- 100K<n<1M
configs:
- config_name: annotations
  data_files: mono/meta/annotations.parquet
  default: true
- config_name: episodes
  data_files: mono/catalog.parquet
- config_name: lerobot
  data_files: mono/data/*/*.parquet
---

# HubEgo-100K

**🔴 Release 2 is live (23 Nov 2026): +10,000h added.**

<img src="https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/card/release2_is_live.jpg" alt="HubEgo-100K Release 2 is live: 20,113 hours, 124,991 episodes, 21,259 contributors, 28,104 environments" width="100%">

**A 100,000-hour dataset of first-person video of skilled manual work, recorded by [Hub](https://hub.xyz) contributors:** building sites, workshops, salons, kitchens, shops, warehouses and homes, released in stages. Releases 1 and 2 together have 20,113 hours of RGB + IMU from 21,259 contributors, in [LeRobot](https://github.com/huggingface/lerobot) and [MCAP](https://mcap.dev) formats.

**Paper:** [HubEgo-100K: In-the-Wild Egocentric Video of Skilled Work for Robot Learning](https://arxiv.org/abs/2611.21938) (arXiv:2611.21938 [cs.RO])

<video src="https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/hubego_wall_all.mp4" poster="https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/hubego_wall_all_poster.jpg" autoplay muted loop playsinline controls width="100%"></video>

## Highlights

- **Real work, in the wild:** No staged recording sessions; contributors film their own work in their own workplace or trades done in a home.
- **Skill variety:** 56 task types in 30 work categories and 35 action families, from bricklaying, wiring and plumbing to phone board microsoldering and watch repair. Every episode has its own one-line description and step-by-step instruction.
- **Dexterous manipulation:** Every episode is centered on the contributor's hands at work. Hands are in frame 95%+ of the time, and 97% of episode time is spent actively doing the task.
- **Hard tasks:** 31% of the hours are annotated as hard and 48% as medium difficulty.
- **Real environments at scale:** 28,104 contributor environments (each contributor's own workplace or home, counted once per setting type), in 11 setting types. 84% of hours are trade or business work (every setting type except Household): building sites, workshops, salons, commercial kitchens, shops, warehouses, farms and factories, plus trades done in homes. 45% of hours were filmed on commercial premises and the rest in homes.
- **Diverse contributors:** 21,259 unique contributors, all first-party. Every hour was recorded by a Hub contributor, no third-party episodes.
- **Annotated:** Every episode has a task description, a task instruction, timed action steps (about 3 million, median 16 per episode), an action family, a skill group, a difficulty level and environment.
- **High quality:** 1920x1080 mono recordings at 30 fps (RGB + IMU), with accelerometer and gyroscope aligned to every frame, plus the full native sensor streams.
- **Open:** CC BY 4.0, free to use, share and adapt, including commercially, with credit.

## Dataset summary (releases 1 + 2: 20K hours)

<table>
  <tr><td><b>Hours of video</b></td><td>20,113 h (2,171,480,379 frames)</td></tr>
  <tr><td><b>Episodes</b></td><td>124,991 (median 6.0 min, up to 32 min)</td></tr>
  <tr><td><b>Contributors</b></td><td>21,259 unique contributors</td></tr>
  <tr><td><b>Environments</b></td><td>28,104 contributor environments (contributor × setting type), in 11 setting types; 84% of hours trade or business work, 45% filmed on commercial premises</td></tr>
  <tr><td><b>Tasks</b></td><td>56 task types, 30 categories, 35 action families; a description and instruction for every episode</td></tr>
  <tr><td><b>Hands</b></td><td>in frame 95%+ of the time</td></tr>
  <tr><td><b>Video</b></td><td>1920x1080, H.264, 30 fps, head-mounted, ultra-wide lens</td></tr>
  <tr><td><b>Sensors</b></td><td>100 Hz IMU (accelerometer + gyroscope), aligned to every frame; full native streams (accelerometer, gyroscope, magnetometer, device motion, heading, barometer). IMU is interpolated to each frame; at an episode's first and last frames, and over a few sensor gaps, the value repeats (longer holds are listed in <code>episode_flags.parquet</code>)</td></tr>
  <tr><td><b>Format</b></td><td>LeRobot v3 + MCAP + per-episode catalog and annotations</td></tr>
</table>

## Releases

| Release | Episodes (`episode_index`) | Hours | Contributors (new) |
|---|---|---:|---:|
| 1 | 0 – 72,753 | 10,124 | 12,227 |
| 2 | 72,754 – 124,990 | 9,990 | 9,032 |
| **Total** | **124,991** | **20,113** | **21,259** |

Release 2 is appended: release 1's episodes, files and ids are unchanged, so code and splits built on release 1 keep working. Release 2 adds more workplace recordings (kitchens, warehouses, farms, factories), evens out the mix of work (26 of 30 categories now hold more than 200 hours) and widens the capture base (16% of hours on Android phones).

## Tasks and actions

Recordings follow a two-level taxonomy, in the spirit of the scenario labels in [Ego4D](https://ego4d-data.org) ([Grauman et al., CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Grauman_Ego4D_Around_the_World_in_3000_Hours_of_Egocentric_Video_CVPR_2022_paper.html)). Each episode belongs to one of 56 task types, grouped by industry into 30 work categories. The 26 largest categories each hold more than 200 hours, and the largest holds 8.4% of all hours.

![Hours by work category](https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/card/card_categories_top_lm.png)

Categories describe where the work happens; action families describe what the hands do. Every episode is labelled with one of 35 action families, a verb-level taxonomy comparable to the verb classes of [EPIC-KITCHENS](https://epic-kitchens.github.io) ([Damen et al., IJCV 2022](https://link.springer.com/article/10.1007/s11263-021-01531-2)). The same motion recurs across settings: Cut & trim appears in 29 categories, Assemble & install and Wash & scrub in 28 each, so each skill is seen with many different tools, materials and viewpoints.

![Hours by action family](https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/card/card_action_families_lm.png)

No single action family accounts for more than 10% of hours.

Hours per task are balanced so that no single task dominates. The full task list, with hours, is in `catalog.parquet`.

## Where the work happens

| Setting | What it covers |
|---|---|
| Home workshop & on-site trades | a trade or craft done in a home: a home sewing table or repair bench, or a tradesperson working in someone's home (plumbing, electrical, appliance and bike repair, jewelry, printing) |
| Workshop & repair bench | a dedicated workshop or repair shop |
| Construction & renovation site | building sites and homes under renovation |
| Salon & personal care | hair, nail, beauty and pet grooming, in a salon or at home |
| Commercial kitchen | restaurant, bakery and food-production kitchens |
| Shop floor | shops and supermarkets |
| Warehouse & logistics | stock rooms, warehouses, packing |
| Service & front of house | offices, clinics, hotels, reception |
| Farm & garden centre | fields, greenhouses, nurseries |
| Factory & industrial | production lines, factory floors |
| Household | home DIY and gardening, and service tasks done at home (laundry, room cleaning) |

## Diversity

Generalization in imitation learning scales with the number of environments and objects a policy sees, much more than with demonstrations per environment ([Lin et al., ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/88b7b2c896506daabc8d3fd587055167-Abstract-Conference.html)). HubEgo-100K is built on that axis: every contributor records in their own workplace or home.

![Hours per contributor](https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/card/card_contributors_lm.png)

## Annotations

Every episode comes with structured annotations in `meta/annotations.parquet` (one row per `episode_index`):

| Field | Content |
|---|---|
| `description` | short task description, e.g. "Machine-sew and overlock sleeveless top seams" |
| `task_instruction` | one or two sentences describing the main goal, actions and objects |
| `action_family` | the main manual action (cut, sew, assemble, fasten, clean, ...) |
| `skill_group` | the skill the task exercises (tool use, construction, electronics, food preparation, ...) |
| `difficulty` | easy / medium / hard |
| `environment` | where the episode was filmed |
| `on_task_share` | share of the episode spent on the task |

`meta/subtasks.parquet` and `meta/subtask_occurrences.parquet` give timed action steps: one row per step with its start and end time in the episode (about 3 million steps, median 16 per episode, covering the whole episode). Steps come from the dense video annotation and are short model-written phrases (e.g. "Measuring workpiece with caliper", "Turning workpiece on lathe"), not checked by people.

![Hours by difficulty](https://huggingface.co/spaces/HubLabs/HubEgo-100K-media/resolve/main/media/card/card_difficulty_lm.png)

## Data format

The head-mounted monocular recordings are in the `mono/` folder, a LeRobot v3 dataset; later releases can add other capture setups as sibling folders. Inside `mono/`:

- **Video:**  `videos/observation.images.main/`, one MP4 per episode, 1920x1080 H.264 at 30 fps. Most episodes are the phone's original stream; the rest were recorded at 60 fps and converted to 30 fps (`video_method` in the catalog says which).
- **Frame data:**  `data/`, LeRobot v3 parquet. `observation.state` holds the accelerometer (m/s², gravity included) and gyroscope (rad/s) at each frame's capture time.
- **Native sensors:**  `mcap/`, every sensor sample of every episode in MCAP (byte offsets in the catalog).
- **Catalog:**  `catalog.parquet`, one row per episode: task, category, duration, recording and device facts, quality signals.
- **Episode flags:**  `episode_flags.parquet`, one row per flagged episode only (1,013 episodes); join on `episode_index`.

To load a few episodes without downloading everything:

```python
import glob
import pandas as pd
from huggingface_hub import hf_hub_download, snapshot_download
from lerobot.datasets.lerobot_dataset import LeRobotDataset

REPO, G = "HubLabs/HubEgo-100K", "mono"
EPISODES = [503, 203, 454]  # soldering a phone motherboard, fitting a piston ring, engine work
local = snapshot_download(REPO, repo_type="dataset", local_dir="HubEgo-100K", allow_patterns=[f"{G}/meta/**", f"{G}/catalog.parquet"])
root = f"{local}/{G}"
meta = pd.concat(map(pd.read_parquet, glob.glob(f"{root}/meta/episodes/*/*.parquet"))).set_index("episode_index")
cat = pd.read_parquet(f"{root}/catalog.parquet").set_index("episode_index")
for e in EPISODES:
    c, f = meta.loc[e, "data/chunk_index"], meta.loc[e, "data/file_index"]
    hf_hub_download(REPO, f"{G}/data/chunk-{c:03d}/file-{f:03d}.parquet", repo_type="dataset", local_dir=local)
    hf_hub_download(REPO, f"{G}/{cat.loc[e].video_path}", repo_type="dataset", local_dir=local)
ds = LeRobotDataset(REPO, root=root, episodes=EPISODES)
```

```python
import pandas as pd
cat = pd.read_parquet("hf://datasets/HubLabs/HubEgo-100K/mono/catalog.parquet")
ann = pd.read_parquet("hf://datasets/HubLabs/HubEgo-100K/mono/meta/annotations.parquet")
```

## Data fields

Two tables describe every episode. Both are keyed by `episode_index`, the same id used in the LeRobot data and the videos.

### annotations.parquet (mono/meta/)

- `episode_index`: episode id, the same across every file
- `description`: what the contributor does in the episode, in one sentence
- `task_instruction`: step-level instruction for the episode, written as a sequence of actions
- `action_family`: main type of hand action (35 families, e.g. Repair & maintain, Cut & trim, Fasten & connect)
- `skill_group`: skill area the task belongs to (18 groups, e.g. Electronics & Diagnostics)
- `difficulty`: easy, medium or hard
- `environment`: setting type where the episode was recorded (11 types, e.g. Workshop & repair bench)
- `on_task_share`: share of the episode spent actively doing the task (0 to 1)

### catalog.parquet (mono/)

- `episode_index`: episode id, the same across every file
- `recording_id`: anonymous id of the source recording; one recording can yield several episodes
- `segment_index`: index of the kept segment within its source recording; to put the episodes of one recording in order, sort by `recording_start_s`
- `part`: [i, n] when one long continuous stretch was cut into n equal episodes (episodes are capped at about 30 min), i 0-based; [0, 1] or null when not split
- `task`: task type the contributor was asked to record (56 task types)
- `category`: work category of the task (30 categories)
- `contributor_id`: anonymous contributor id, stable across episodes
- `recorded_date`: recording date (YYYY-MM-DD)
- `time_of_day`: morning, afternoon, evening or night, local time
- `device_make`, `device_model`, `os`: capture phone (e.g. Apple, iPhone14,5, ios)
- `lens`, `fov_diag_deg`: camera lens used (ultra_wide or wide) and its diagonal field of view in degrees
- `frames`, `duration_s`: number of video frames and episode length in seconds
- `recording_start_s`, `recording_end_s`: where the episode starts and ends inside its source recording, in seconds
- `video_method`, `source_fps`: stream copy of the phone's 30 fps video, or 60 fps re-encoded to 30 fps
- `frames_repeated`: frames duplicated to keep a constant 30 fps (re-encoded episodes only)
- `median_frame_interval_s`, `max_frame_interval_s`: typical and largest time between consecutive frames
- `frame_gaps_over_1_5x`: number of frame gaps longer than 1.5x the nominal interval
- `drift_vs_nominal_fps_s`: difference in seconds between the real duration and frames / 30
- `imu_samples_json`: number of native sensor samples per stream (accel, gyro, mag, motion, heading, baro)
- `hands_share`: share of frames with at least one of the wearer's hands in view, from the capture pipeline's panel models on one frame every 2 s (885 batch 2 episodes: see `hands_share_method` in episode_flags.parquet)
- `hands_share_both`: share of frames with both hands in view
- `video_path`, `video_bytes`: path of the episode video in the repo and its size in bytes
- `mcap_tar`, `mcap_member`, `mcap_offset`, `mcap_bytes`: where the episode's native sensor file sits: tar archive, file name, byte offset and size (lets you read one episode without extracting the archive)

### episode_flags.parquet (mono/)

Episodes that need a note, one row each; every other episode has no row. Columns are empty where a flag does not apply.

- `episode_index`: episode id
- `duplicate_of_episode`: set on 44 release 1 episodes (6.6 h) whose footage repeats the opening of the given episode
- `imu_longest_hold_s`, `imu_longest_hold_at_s`, `imu_held_frames`: set on the 84 episodes where the frame-aligned IMU (`observation.state`) repeats one value for 0.25 s or more (a sensor gap): the longest run in seconds, where it starts in the episode, and the episode's repeated frames in total. Shorter repeats, mostly a few frames at an episode's first or last frame where there is no sample to interpolate from, are not listed (0.0015% of all frames). The native streams in MCAP keep the real sample times
- `hands_share_method`: set on 885 batch 2 episodes whose panel results predate the hand fields. `gemini_recompute_2s` (880 episodes): `hands_share` recomputed with one model on the same 2-s grid, within 0.03 of the panel value on average in a check on other episodes; `hands_share_both` left empty. `not_measured` (5 episodes): both left empty

## How the data was curated

1. Contributors recorded a named task with a head-mounted monocular camera, during their own work, in their own workplace or home.
2. A dense vision-language pass segmented every recording in time and kept only the stretches where the wearer's hands perform the task, so 97% of kept time is on-task.
3. Human review decisions, where available, override the automated ones; frame timing, repeated frames and frame-rate drift are logged per episode in the catalog.
4. Privacy filtering (below) was applied to every episode before release.
5. Hours were rebalanced across tasks, so no single task type dominates the release.

## Privacy

The dataset contains egocentric footage recorded by contributors who agreed to have their recordings used to train and evaluate AI and robotics systems. Before release, we removed personal and sensitive content from the footage.

What was removed before release:

- Stretches where a child, another person's face or private text (documents, screens, cards, licence plates) was detected, cut out with a margin; recordings where faces fill a large share of the footage.
- Episodes in which the video annotation detected a minor.
- Care tasks performed on another person.
- Audio, location, device identifiers and contributor identity.

## Citation

If you use HubEgo-100K, please cite the paper:

```bibtex
@misc{amirian2026hubego100kinthewildegocentricvideo,
  title         = {{HubEgo-100K}: In-the-Wild Egocentric Video of Skilled Work for Robot Learning},
  author        = {Javad Amirian and Armin Kiani and Loïc Schaeffer and Tim Sprecher and Mohamed Taha and Karthik Yadati},
  year          = {2026},
  eprint        = {2611.21938},
  archivePrefix = {arXiv},
  primaryClass  = {cs.RO},
  doi           = {10.48550/arXiv.2611.21938},
  url           = {https://arxiv.org/abs/2611.21938}
}
```

To cite the dataset release itself:

```bibtex
@dataset{hubego100k2026,
  author    = {{Hub Labs (Hub Data, Inc.)}},
  title     = {{HubEgo-100K}},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/HubLabs/HubEgo-100K}
}
```

## License and attribution

**[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** (`LICENSE.md`): free to use, share and adapt for any purpose, including commercially, with credit.

Credit: "HubEgo-100K, Hub Labs (Hub Data, Inc.), https://huggingface.co/datasets/HubLabs/HubEgo-100K, CC BY 4.0".

Paper: https://arxiv.org/abs/2611.21938

Work with us: https://hub.xyz/

Legal: legal@hub.xyz