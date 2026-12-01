# How the numbers were built

This page describes what was actually run for the first look in `PREVIEW.md`. A longer written method exists for the full study. It was fixed before any result was computed, and only part of it has been run so far. The last section lists the differences.

## Sources

- **Work and tasks:** the Occupational Information Network database, known as O\*NET, version 31.0, from the United States Department of Labor. It lists 923 occupations with task statements, 18,838 tasks, and 2,087 standard work activities that tasks are filed under.
- **Jobs and pay:** Occupational Employment and Wage Statistics for May 2025, from the United States Bureau of Labor Statistics. This survey covers employees. It leaves out the self-employed, household workers and most farm work.
- **Recorded data:** the metadata files published with FineART and DROID (robot data), and with NVIDIA Human-1M and HubEgo-100K (human video). No video was downloaded.

Every raw file is kept exactly as downloaded, with its web address, the time it was read and a checksum. Every table built from them records which files and which code produced it.

## Which work counts as physical

A work activity counts as physical if O\*NET files it under one of six headings: performing general physical activities; handling and moving objects; controlling machines and processes; operating vehicles and equipment; repairing mechanical equipment; and repairing electronic equipment. That gives 531 of the 2,087 activities.

This rule is deliberately narrow, and it misses real physical work. Sorting, for example, is filed under a heading about processing information. The full method adds a model review of the other 1,556 activities, checked against human labels. That review has not been run.

## The wage bill behind each activity

1. **Each occupation's wage bill** is its employment multiplied by its average annual wage. The joined occupations cover 98.8% of the national wage bill. The rest sits in "all other" wage categories that have no matching occupation in O\*NET.
2. **Each occupation's wage bill is split across its tasks** by how often each task is done. O\*NET reports, for every task, the share of workers who do it and how frequently. Frequency counts how often a task happens, not how long it takes, which is the main weakness of this step.
3. **Each task's share is passed on to its work activities.** A task filed under several activities is split equally among them.

Because these steps involve choices, the calculation was repeated under seven other rules, such as equal task weights and weights by rated importance. The physical share of the wage bill moves between 16.6% and 18.0% across all eight.

## Recorded data

For each dataset, the code reads every task label and the hours recorded under it. Hours are frames divided by the frame rate. An episode with several labels splits its hours equally among them. Robot data and human video are never added together.

## Matching labels to work activities

This is the weakest step, and the one where the first look takes a shortcut.

- **FineART, 151 labels.** The labels were matched twice. The first matching is a list of ordered keyword rules in `src/preview/p1_fineart_match.py`. Claude Code, Anthropic's coding agent, wrote the rules after reading all 151 labels and the 531 physical activities, and the first rule that fits a label decides its match. The second matching was done by Gemini 3.5 Flash-Lite, a small model from Google, using the prompt in `prompts/preview_match_v1.md`. It saw the labels and the candidate activities, but not the first set of matches. The note reports how often the two agree.
- **DROID, 300 labels drawn at random.** Matched by Gemini 3.5 Flash-Lite only.
- **NVIDIA Human-1M.** No matching was needed for it. NVIDIA's own assignment of hours to occupation groups is used as published, joined to wage groups through a small hand-made table.

## What the full method requires that has not been done

- **Human labels.** The full method requires 400 label-to-activity pairs labelled by a person, with a pass mark set in advance, before any matched figure is published. None of them has been labelled yet.
- **The wider definition of physical work**, described above.
- **A measure of what robots have learned to do**, built from published results. Nothing in the first look says whether any task can be done by a robot.

## What this work does not claim

- That public datasets represent the market. Private collection is probably far larger.
- That recorded means learnable, or that learnable means a task will be automated.
- Anything about timelines, job losses, or whether a robot is cheaper than a person.

## Rebuilding it

`README.md` gives the commands. The wage tables and dataset tables rebuild from the raw files with no model and no key. The rule-based FineART matches also rebuild from the code. The Gemini matches were produced once and are included as they came out.

## Reviews

The written method was reviewed three times before any result was computed, and a second AI system, Grok, rebuilt the wage figures independently with its own code. Those review records are in the private working repository and are not part of this copy. Until a summary of them is added here, a reader cannot check these two statements from this repository alone.
