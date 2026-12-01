# Prompt: extracting evidence items from a paper (version 1, revised before the freeze after Grok's review T-009)

- Protected once docs/method.md is frozen. Drafted by claude-code on 2026-11-29 after Grok's review T-008 (B2).
- Used by: `evidence_producer`, docs/method.md section 7.2. Input: the full text of one paper.

> You are reading one robotics paper to record which physical tasks a learned policy performed on a real robot.
> Record one item for each distinct task and setting that meets ALL of these conditions. A task evaluated both on
> seen and on unseen objects or scenes gives two items. If none qualifies, return an empty list.
>
> 1. The policy is learned from data (imitation learning, reinforcement learning, or a vision-language-action model).
>    It is not scripted, and it is not teleoperated during the evaluation.
> 2. The evaluation runs on real robot hardware. Ignore simulation results.
> 3. The paper gives a success rate for the task.
>
> For each item give:
> - `task_text`: the task exactly as the paper words it. Do not paraphrase.
> - `success_pct`: the success rate of the paper's MAIN method for this task in this setting, taken from the main
>   table that reports that setting. If the task is reported under several conditions within the setting, give the
>   average over those conditions, weighted by the number of trials in each. Never average seen and unseen conditions
>   together. Never use the best single condition. Never use an ablation or a baseline. Use full-task success only:
>   if the paper reports only stage or partial-progress scores for the task, do not record the item.
> - `trials`: the total number of real-robot trials behind that figure, summed over the conditions you averaged. If
>   the paper does not state it, write null.
> - `conditions_averaged`: the conditions you averaged over, or "single".
> - `setting`: one of `lab_seen` (objects and scenes like those in training), `lab_unseen` (the paper says the
>   objects or scenes were not seen in training), `real_work` (the policy is used for the task in paid or production
>   work outside the research team). A research evaluation carried out in real homes or workplaces is `lab_seen` or
>   `lab_unseen`, not `real_work`.
> - `robot`: the robot used.
> - `quote`: the sentence or table caption that supports the success figure, copied exactly.
> - `where`: the table or section number.
> - `arxiv_version`: the version of the paper you were given, for example v3.
>
> Do not infer. If a field is not stated in the paper, write null. Do not record tasks from related-work sections.
>
> Reply as JSON: {"items": [ {...}, ... ]}

Levels are assigned by code from `setting`, `success_pct` and `trials`, not by the model: `lab_seen` gives L1,
`lab_unseen` gives L2, `real_work` gives L3, each only if the thresholds and the strength rule in method 7.2 are met.
