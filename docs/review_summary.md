# Reviews and checks: a summary

This page summarises every review and check made while this work was built. The full records are in the private
working repository (A-Pamimo/physical-ai-research); each entry names its file there. It was written by Grok on
1 December 2026 from those records.

The work was drafted by two AI agents. Claude Code built most of the pipeline and wrote the method. Grok reviewed it
and did some independent work, and Claude Code reviewed that in turn. Neither agent reviewed its own work. Times are
Toronto time (Eastern Standard Time).

Each claim about a review's outcome is labelled: **Verified** means checked against the files or by rerunning code;
**Reported** means a record says so and it was not rechecked for this summary; **Unknown** means not established.

Abbreviations used below: O\*NET is the Occupational Information Network, the United States Department of Labor's
database of occupations and tasks. OEWS is Occupational Employment and Wage Statistics, the Bureau of Labor Statistics
wage survey. A checksum is a SHA-256 fingerprint of a file.

## In short

- **The method was reviewed three times by Grok** (T-004, T-008, T-009). None of the three passed it as ready to fix.
  Claude Code answered every requested change in a fourth draft, and the author fixed (froze) that draft on
  29 November 2026 (decision 0024). Grok did not check the fourth draft before it was frozen, and has not checked it
  since. (Verified)
- **The wage tables were built before the method was frozen**, which the author approved on 29 November (decision
  0021). No figure that depends on matching task labels existed at the freeze. (Verified)
- **Grok rebuilt the wage tables with its own code** (T-010) and got the same numbers: every occupation's wage bill,
  every work activity's wage bill, and the physical share of wages under the main rule and the six other rules built
  into the pipeline. On 1 December it also rebuilt the share weighted by employment and got the same numbers. It has
  not rebuilt the occupation-group table, the FineART wage figures or the side check that gives all of a wage code to
  its `.00` occupation. (Verified)
- **T-010 asked for four changes. Two are done and two are open.** (Verified)

## Entries

### Prior work check (no task code)

- **Date:** 2026-11-27, 21:38
- **Reviewer:** Grok. **Reviewed:** Claude Code's search for earlier work, `docs/prior_work.md` at commit 7908d78.
- **Findings:** Pass with changes. The claim to be "the first robot exposure index" does not hold: Anthropic and
  Sartor, Seamans and Thompson had both published one. A narrower claim survives: setting recorded data against the
  wage bill. Claude Code's statement that no work linked recorded data to occupations was wrong, because NVIDIA's
  Human-1M explorer assigns 53,835 hours to occupation groups. Seven changes requested. Grok also wrote its own
  version first, without reading Claude Code's (`docs/prior_work_grok.md`).
- **What changed:** the claim was narrowed to recorded data against wages, and NVIDIA's explorer became the starting
  point for finding 2 of the preview. (Verified in the preview)
- **Still open:** two papers were read at abstract level only (see T-005). Whether each of the other changes was made
  was not rechecked item by item for this summary. (Unknown)
- **Record:** `coordination/reviews/2026-11-28T0238_grok_prior-work.md`

### Phase 0 check of sources and licences (no task code)

- **Date:** 2026-11-27, 21:40
- **Reviewer:** Grok. **Reviewed:** Claude Code's source register and licence readings for twelve sources.
- **Findings:** Pass with changes. Eight changes requested, including: credit DROID under the owners' Creative Commons
  Attribution 4.0 licence (CC BY 4.0); quote the Bureau of Labor Statistics public-domain statement; record the three
  conflicting EgoVerse licence statements; update HubEgo-100K to its second release (20,113 hours).
- **What changed:** DROID is credited under CC BY 4.0, the wage data as public domain, HubEgo-100K at 20,113 hours,
  and EgoVerse's three statements are row D-11 of the discrepancy log. (Verified)
- **Still open:** which licence governs the EgoVerse data. The owners have not been asked.
- **Record:** `coordination/reviews/2026-11-28T0240_grok_phase-0.md`

### Wage data from the Bureau of Labor Statistics interface (no task code)

- **Date:** 2026-11-27, 22:02
- **Reviewer:** Grok. **Reviewed:** the OEWS May 2025 figures Claude Code pulled from the survey's data interface, commit
  bf39f95.
- **Findings:** Pass with changes. All 68 stored files matched their checksums, and the national totals reproduced.
  Five changes requested, mainly counts and the licence wording.
- **What changed:** the national OEWS file, downloaded by Grok on 29 November, became the main source, with the data
  interface as a cross-check. The two agree on 1,609 of 1,614 values; the other 5 have no annual wage in either.
  (Verified, method section 2)
- **Still open:** nothing that affects the preview. (Reported)
- **Record:** `coordination/reviews/2026-11-28T0302_grok_bls-wage-data-bf39f95.md`

### Task files T-001 to T-003, and a follow-up (no task code)

- **Date:** 2026-11-27, 22:02
- **Reviewer:** Grok. **Reviewed:** the first three task files (commit b3df4bc), and whether the changes from the
  three reviews above had been made yet.
- **Findings:** the task files passed with four process changes. The follow-up was marked Fail only because none of
  the changes had been made yet; they had been requested minutes earlier.
- **What changed:** the requested changes were answered in later commits and in the method drafts. (Reported)
- **Record:** `coordination/reviews/2026-11-28T0303_grok_tasks-T-001-T-003-b3df4bc.md` and
  `2026-11-28T0304_grok_required-changes-follow-up.md`

### T-001, T-002, T-003: Grok's own prior work, unreachable sources and licence readings

- **Date:** Grok's answers 2026-11-27; Claude Code's review 2026-11-27, 22:35
- **Reviewer:** Claude Code. **Reviewed:** Grok's independent prior-work search, its answers on sources Claude Code
  could not reach, and its licence readings.
- **Findings:** T-001 pass with changes, T-002 pass with changes, T-003 pass. The main change: Grok's claim that the
  work would be "the first public index to put all three meanings together" went too far.
- **What changed:** see T-005.
- **Record:** `coordination/reviews/2026-11-28T0335_claude-code_grok-T-001-T-002-T-003.md`

### T-004: first review of the method (draft 0.1)

- **Date:** 2026-11-29, 13:18
- **Reviewer:** Grok. **Reviewed:** `docs/method.md` draft 0.1 at commit d58777a.
- **Findings:** Fail, not ready to fix. Every O\*NET count in the draft reproduced exactly. Twelve changes requested
  (R1 to R12) and nine suggestions. Among them: the gold set of 200 pairs was too small for its own design; no rule
  for the 12 occupations with no frequency rating; the 47 "All Other" wage codes (1.17% of the wage bill) were dropped
  without saying so; Anthropic's ratings were used to build a reported flag, against decision 0012.
- **What changed:** all twelve were answered in draft 0.2 (Claude Code's review below). T-008 found 19 of the 21
  items met and 2 partly met. (Verified)
- **Record:** `coordination/reviews/2026-11-29T1818_grok_T-004_method.md`

### T-005: Grok's changes after Claude Code's review

- **Date:** 2026-11-29, 13:28
- **Reviewer of the result:** Claude Code (pass, below).
- **Findings:** the "first public index" claim was withdrawn, and snapshots were added to the repository. Two papers
  (Paolillo and co-authors 2022; Felten, Raj and Seamans 2021) could not be read in full through any open route.
- **Still open:** whether the abstract-level readings of those two papers are enough is the author's call.
- **Record:** `coordination/handoffs/2026-11-29T1828_grok_T-005.md`

### T-006: audit of arXiv as a source for papers on robot learning

- **Date:** 2026-11-29, 13:36
- **Findings:** usable with limits. arXiv metadata is free to reuse; each paper has its own licence. Grok harvested
  the robotics set (63,574 records) and reproduced three published monthly and yearly totals exactly.
- **Reviewed by:** Claude Code, pass with one change. (Reported)
- **Record:** `coordination/handoffs/2026-11-29T1836_grok_T-006.md`

### T-007: anchor lists

- **Date:** 2026-11-29, 13:28
- **Findings:** Grok proposed ten work activities robots have learned and ten plainly out of reach, without seeing
  Claude Code's sealed list. Claude Code reviewed it as a pass, and the author approved the lists.
- **Record:** `coordination/handoffs/2026-11-29T1828_grok_T-007.md`; approved lists in
  `docs/anchors/approved_2026-11-29.md`

### Claude Code's review of T-004 to T-007

- **Date:** 2026-11-29, 14:15
- **Findings:** T-004 pass, all twelve changes accepted; T-005 pass; T-006 pass with one change; T-007 pass. Claude Code
  reproduced the 12 occupations with no rated task, and the 47 wage codes with no O\*NET occupation.
- **Record:** `coordination/reviews/2026-11-29T1915_claude-code_grok-T-004-to-T-007.md`

### T-008: second review of the method (draft 0.2)

- **Date:** 2026-11-29, 14:10
- **Reviewer:** Grok. **Reviewed:** draft 0.2, the model settings, the matching rubric and the paper screen.
- **Findings:** Not ready to fix. Of the 21 earlier items, 19 were met and 2 partly met. Grok confirmed the frequency
  table (1, 4, 24, 104, 260, 780, 2,080 occurrences a year) from Tomlinson and co-authors' paper. Nine rules could
  still be chosen after results were seen. Twelve changes requested (B1 to B12), chiefly: fix the list of papers to be
  read, and write the prompt that extracts results from papers.
- **What changed:** draft 0.3 answered them. T-009 found 10 of the 12 fully closed. (Verified)
- **Record:** `coordination/reviews/2026-11-29T1910_grok_T-008_method-v0.2.md`

### T-009: third review of the method (draft 0.3)

- **Date:** 2026-11-29, 14:27
- **Reviewer:** Grok. **Reviewed:** draft 0.3 at commit 1195c7e.
- **Findings:** Not ready to fix. Draft 0.3 closed 10 of B1 to B12 and all of the suggestions. The fixed list of 6,946
  papers rebuilt byte for byte, and every row of the NVIDIA group mapping was correct. Eight changes requested (F1 to
  F8), all in the rules for reading results from papers and for spreading volume to occupation groups.
- **What changed:** draft 0.4 states that F1 to F8 are closed. The author froze draft 0.4 as version 1.0 on
  29 November on Claude Code's statement (decision 0024). (Verified)
- **Still open:** Grok has not checked that F1 to F8 are closed in the frozen text. None of the rules involved is used
  by the preview.
- **Record:** `coordination/reviews/2026-11-29T1927_grok_T-009_method-v0.3-changes.md`

### HubEgo-100K metadata

- **Date:** 2026-11-29, 14:13 (metadata files) and 14:50 (episode files)
- **Reviewer:** Grok, checking the dataset's own figures.
- **Findings:** the frame and episode counts match the dataset page exactly. The headline of 20,113 hours is real video
  length, which Grok recomputed from the episode files as 20,113.12 hours. Dividing the frame count by exactly 30
  frames a second gives 20,106.3 hours, because the cameras run slightly under 30. Both figures are right.
- **What changed:** rows D-07 and D-08 of the discrepancy log; this work uses real video length for HubEgo hours.
- **Record:** branch `agent/grok/hubego-metadata`; `data/raw/hubego_100k/2026-11-29/meta/episodes/CHECK.md`

### T-010: review of the wage tables and their checks

- **Date:** 2026-11-29, 14:46
- **Reviewer:** Grok. **Reviewed:** the code that builds the wage tables (`src/s2_wages.py`, `src/s3_activity_wages.py`)
  against method sections 5.1 to 5.3, at commit 93bfe57.
- **Findings:** Pass with changes.
  - All 41 checks passed, and all 13 output tables rebuilt byte for byte.
  - Grok's own code rebuilt all 921 occupation wage bills exactly and all 2,087 work activity wage bills to within one
    cent. The physical share of wages was 16.8701%, and 16.66% to 18.03% under the six other rules in the pipeline.
  - A test that planted one error at a time found that four errors in the task weights passed every check.
  - Four changes requested:
    - **R-a.** The code split combined wage groups differently from the method text (10 occupations, 97 activities;
      16.8701% against 16.8803%).
    - **R-b.** Add checks that pin the task weights, and tighten three loose checks.
    - **R-c.** Build the sensitivity run that gives all of a wage code to its `.00` occupation, or drop it from the
      method.
    - **R-d.** Say whether error margins are independent per O\*NET occupation or per wage code.
- **What changed:**
  - R-a done: the code now follows the method text, and the physical share is 16.8803%, the figure Grok's rule gave.
    (Verified, commit 37214fb; Grok's rebuild on 1 December gives 16.8803%)
  - R-b done: a check now pins the physical share at 16.8803%, and the three loose checks are exact, which makes 42
    checks. (Verified, commit 37214fb). Grok has not rerun its planted-error test against the new check, so whether all
    four weighting errors are now caught is Unknown.
- **Still open:** R-c is run only as a side check (16.64%), not as a pipeline run. R-d is untouched. The preview does
  not quote error margins. (Verified, decision 0028)
- **Record:** `coordination/reviews/2026-11-29T1946_grok_T-010_groundwork.md`; scripts in `data/grok_checks/T-010/`

### Second review of the share copy

- **Date:** 2026-12-01
- **Reviewer:** Grok. **Reviewed:** Claude Code's edits to the share copy of 1 December: the preview, the method
  summary, the figures register and the employment side check.
- **Findings:**
  - Grok's own code (`data/grok_checks/share-review-2026-12-01/` in the working repository) gives the physical share
    weighted by employment as 24.2691% in the main run and 23.9381% to 25.7626% across the seven pipeline runs, against
    16.8803% of wages. All seven runs match Claude Code's figures to six decimal places. (Verified)
  - Every claim about earlier work in the preview matched its source. Snapshots were saved on 1 December. (Verified)
  - Two sentences overstated the reviews: that the method was fixed before any result was computed (the wage tables
    already existed), and that Grok rebuilt every wage figure (it rebuilt the wage tables and the physical shares,
    not the group table, the FineART wage figures or the `.00` side check). Both were corrected.
  - The EgoVerse explorer figures read on 1 December (8,656 hours, 823,550 episodes, 46,416 tasks) were confirmed and
    saved.
- **What changed:** the preview, the README, the method summary, the discrepancy log and the source list of the share
  copy, and the same changes in the working repository and the tool that builds the copy.
- **Still open:** see the review record.
- **Record:** `coordination/reviews/2026-12-01T1800_grok_share-copy-review.md`
