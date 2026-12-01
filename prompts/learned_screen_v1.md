# Prompt: screening papers for the learned-from-data measure (version 1)

- Protected file once docs/method.md is frozen. Drafted by claude-code on 2026-11-29; approved with decision 0019.
- Used by: docs/method.md section 7.3, steps 3 and 4.
- Corpus: arXiv OAI-PMH set `cs:cs:RO`, identifiers 2301.* to 2610.*, as harvested by Grok on 2026-11-29.
- The papers that pass step 3 are fixed in `data/interim/learned_corpus_prefilter_ids_v1.txt` (6,946 identifiers).

## Step 3: keyword prefilter (phrasing A, copied unchanged from data/grok_checks/T-006/analyze_cs_ro.py)

Case-insensitive, on the abstract only. A paper passes if it matches at least one term from each list.
Engine: Python 3 `re`, each list joined as an alternation of `(?:...)` groups, flag `re.IGNORECASE`, method `search`.

Learned-policy terms:

```
\blearning\b
\blearned\s+polic(?:y|ies)\b
\bimitation\b
\breinforcement\s+learning\b
\bdiffusion\s+polic(?:y|ies)\b
\bVLAs?\b
```

Real-robot terms:

```
\breal[-\s]?robots?\b
\breal-world\b
\breal\s+world\b
\bphysical\s+robots?\b
\bhardware\b
```

In the fixed window this matches 6,946 of 39,720 abstracts (Grok T-008; reproduced by claude-code). The figure
7,251 in earlier drafts covered one extra month. The broad phrasing is chosen for recall; step 4 removes false matches.

## Step 4: model screen

Sent to `evidence_producer` and `evidence_evaluator` separately, each with the title and abstract only:

> You are screening a robotics paper for a study of which physical tasks robots have learned from data.
> Read the title and abstract below and answer two questions with yes or no.
>
> 1. Does the paper train a robot control policy from data, by imitation learning, reinforcement learning, or a
>    vision-language-action model? Answer no if the policy is hand-programmed, if learning is used only for perception
>    or planning around a scripted controller, or if the paper only proposes a dataset or benchmark without training
>    a policy.
> 2. Does the paper report experiments in which that policy runs on real robot hardware? Answer no if results are in
>    simulation only.
>
> Quote the words from the abstract that support each answer. If the abstract does not say, answer no.
>
> Reply as JSON: {"trains_policy": "yes"|"no", "trains_policy_quote": "...", "real_hardware": "yes"|"no",
> "real_hardware_quote": "..."}

Each model's answer counts as yes only if it answers yes to both questions.

- Both models yes: the paper goes on to extraction (method 7.2).
- Both models no: the paper is out.
- They disagree: the `evidence_adjudicator` answers the same prompt and its answer decides. If it cannot quote
  support for a yes, the paper is out and is listed.

## Named papers, read in full whatever the screen says, and whatever their date

RT-1 (2212.06817), RT-2 (2307.15818), Octo (2405.12213), OpenVLA (2406.09246), π0 (2410.24164), π0.5 (2504.16054),
GR00T N1 (2503.14734), Gemini Robotics (2503.20020). Identifiers checked against arXiv on 2026-11-29.
