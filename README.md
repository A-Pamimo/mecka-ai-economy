# Physical work and robot training data

A work in progress by Pamimo Akinjide ([pamimoakinjide.com](https://pamimoakinjide.com)). It sets public robot training data against the wages paid for the physical work it covers.

**Start with [PREVIEW.md](PREVIEW.md).** It gives three early findings and says how far each can be trusted.
Every figure that depends on matching task labels is preliminary and has not been checked against human labels.

## What is here

| Path | What it is |
|---|---|
| `PREVIEW.md` | The first findings, in plain language |
| `docs/method_summary.md` | How the numbers were built, and what has not been done yet |
| `docs/discrepancies.md` | Every place a source's stated figure differs from its own files, with what each difference means |
| `src/` | The pipeline. `src/preview/` holds the lighter steps behind the first findings. |
| `data/raw/` | Source files, each openly licensed. Licences and credits are in `data/SOURCES.csv`. |
| `data/processed/`, `data/interim/` | Tables built by the code. Each has a small `.meta.json` file listing its inputs. |
| `outputs/` | The tables behind the note, and a register tying each quoted figure to the file and code behind it |
| `config/`, `prompts/`, `evals/` | Settings, prompts and the grading rubric for the full study. Most are not used by the first findings. |

## Rebuild it

```
pip install -r requirements.txt
python3 src/run_groundwork.py            # wage tables and dataset labels; runs 38 of the 42 automatic checks (the other 4 concern HubEgo-100K, which this copy leaves out)
python3 src/preview/p3_numbers.py        # the tables behind the note
python3 src/preview/p4_dot00_check.py    # one extra sensitivity check on the wage split
python3 src/preview/p6_employment_share.py   # the physical share weighted by employment instead of pay
python3 src/discrepancies.py             # rebuilds the discrepancy log; recomputes the entries whose raw files are in this copy
```

Run them from the top folder, in this order. None of them needs an AI model or a key. The tables come out the same.
The small `.meta.json` files and the checks file are rewritten with the current commit and time, so the folder will
show changes after a rebuild.

Of the matching files in `data/interim/preview/`, the rule-based FineART matches rebuild with
`python3 src/preview/p1_fineart_match.py`. The two Gemini files were produced once by the model and are included as
they came out.

HubEgo-100K is named in the note and in the discrepancy log, but its files are not in this copy, because none of the findings uses them. Its figures were computed in the private working repository.

## What has and has not been done

- Done: the wage map of physical work; task labels and hours from the public datasets; a first matching for two robot datasets.
- Not done: checking the matching against human labels; the wider classification of physical work; any measure of
  what robots have learned to do.

This copy was built from commit `4118348857c7` of a private working repository, which also holds the decision
records and reviews.

## How the work was done

The files were drafted by two AI coding agents, Claude Code and Grok, working from my research plan under written
coordination rules. Each reviewed the other's work, and a change to a protected file needed my written approval and a
dated decision.

Some files carry reference codes from that process. A "decision" number, such as decision 0019, points to a dated
decision record. A code such as T-008 points to one of Grok's reviews or checks. `COORDINATION.md`, `RESEARCH_PLAN.md`
and `docs/method.md` are the coordination rules, the research plan and the full written method. All of these are in
the private working repository and are not part of this copy. `docs/method_summary.md` is the short version of the
method.

## Sources and credit

Full references for every dataset and paper are at the end of `PREVIEW.md`. Licences and checksums for each raw file
are in `data/SOURCES.csv`. This repository includes information from the O*NET 31.0 Database by the U.S. Department of
Labor, Employment and Training Administration (USDOL/ETA), used under the CC BY 4.0 license. O*NET® is a trademark of
USDOL/ETA. The information has been modified; USDOL/ETA has not approved, endorsed, or tested these modifications.
