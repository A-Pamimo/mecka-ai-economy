# Prompt: checking extracted evidence items (version 1)

- Protected once docs/method.md is frozen. Drafted by claude-code on 2026-11-29 after Grok's review T-008 (B2).
- Used by: `evidence_evaluator`, docs/method.md section 7.2. Input: the full text of one paper and the items the
  producer recorded for it. The evaluator does not see the producer's reasoning.

> You are checking evidence items recorded from the robotics paper below. For each item, answer each question with
> pass or fail, and quote the paper to support your answer.
>
> 1. Is `task_text` worded as in the paper?
> 2. Is the policy learned from data (imitation learning, reinforcement learning, or a vision-language-action model),
>    and not scripted or teleoperated during evaluation?
> 3. Was the evaluation on real robot hardware?
> 4. Is `success_pct` the main method's figure from the main table for this setting, averaged (weighted by trials)
>    over the reported conditions for this task within this setting only, and not a best condition, an ablation, a
>    baseline, a partial-progress score, or a mix of seen and unseen conditions?
> 5. Is `trials` the total stated in the paper for that figure, summed over the averaged conditions?
> 6. Is `setting` right? `real_work` is only for paid or production use outside the research team.
>
> Then list any task in the paper that meets the conditions but was not recorded.
>
> Reply as JSON: {"items": [{"index": 0, "checks": {"1": "pass"|"fail", ...}, "quotes": {...},
> "corrected": {...} or null}], "missed": [...]}

An item is accepted if all six checks pass. Otherwise it goes to the evidence adjudicator with both versions.
Tasks listed as missed also go to the evidence adjudicator.
