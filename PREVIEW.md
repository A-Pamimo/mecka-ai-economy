# Physical work and robot training data: a first look

**Status: work in progress, shared for feedback. Every figure that depends on matching task labels is preliminary and has not been checked against human labels.**

Pamimo Akinjide ([pamimoakinjide.com](https://pamimoakinjide.com)). Prepared 29 November 2026 from public data only, and revised 1 December 2026.

## The question

Robotics companies are deciding which physical tasks to collect training data for. Two things should guide that choice: how much paid work sits behind a task, and how much data already exists for it. Several groups have published measures of which jobs robots can do, and the next section names them. I have not found one that sets recorded training data against the wage bill. This note is a first attempt.

## What already exists

- **Anthropic, ["What work can robots do?"](https://www.anthropic.com/research/what-work-can-robots-do) (30 September 2026).** Russell Legate-Yang and Maxim Massenkoff had Anthropic's Claude model rate about 19,000 job tasks from the Occupational Information Network (O\*NET) database, first as physical or not, then on whether a robot can do them today. They report that physical tasks take up 46% of working time, and that robots can do about three-quarters of those tasks in at least some settings. The ratings rest on published evidence of what robots can do, not on training data. The shares are weighted by time and employment, not by pay.
- **Sartor, Seamans and Thompson, ["How exposed is work to robotics?"](https://arxiv.org/abs/2610.24267) (working paper, 2026).** A language model scores 16 robot capabilities against 52 worker abilities listed in O\*NET, and the scores rank occupations, industries and counties. The paper uses no training data and no wage weights.
- **NVIDIA's explorer for its [Human-1M dataset](https://huggingface.co/datasets/nvidia/PhysicalAI-Human-1M-100K).** NVIDIA links its own task labels to the broad occupation categories of the United States Bureau of Labor Statistics. Finding 2 below starts from that grouping and adds wages, which NVIDIA does not.
- **OpenAI's [GDPval benchmark](https://arxiv.org/abs/2510.04374) (2025).** It uses O\*NET tasks and wage data to choose economically valuable tasks for testing artificial intelligence (AI) models, but only for occupations it classes as mainly digital.
- **Aggarwal and Welleck, ["Gym-Anything for Robotics"](https://arxiv.org/abs/2610.40565) (Carnegie Mellon University, October 2026).** It uses O\*NET tasks and the Bureau of Labor Statistics wage bill for May 2025 (employment multiplied by average wage) to choose which kinds of physical work to build robot simulations for. It does not compare recorded robot data with wages or employment.

The first two measure what robots can do, the third describes one dataset, the fourth leaves physical work out, and the fifth uses wages to decide which simulations to build. None of them sets the volume of recorded training data against the wages paid for the same work. I have not found a published analysis that does, which is not proof that none exists.

## What is built so far

- **A wage map of physical work in the United States.** Every occupation's pay is split across its tasks, and on to about 2,000 standard work activities, using government occupation and wage data. It covers 98.8% of the national wage bill.
- **A written method**, fixed on 29 November 2026 before any figure that depends on matching task labels was computed. The wage tables already existed by then; I had approved building them first. A second AI agent, Grok, reviewed three drafts of the method. Each review asked for changes before the method could be fixed. The fixed version answers all of them, but Grok did not check that last version before it was fixed. Every review and check is summarised in `docs/review_summary.md`. This first look runs only part of the method, and the sections below say where it takes a shortcut.
- **Task labels and recorded volume** from four public datasets: two of robot data (FineART, DROID) and two of human video (NVIDIA Human-1M, HubEgo-100K). Three of them give hours. HubEgo-100K is counted in episodes only for now.
- **A first matching** of robot dataset labels to work activities, done twice. One pass is a list of ordered keyword rules that Claude Code, Anthropic's AI coding agent, wrote after reading the labels. The other was done by Gemini 3.5 Flash-Lite, a small AI model from Google, which did not see the first set of matches.
- **A log of where sources and their own files differ**, so every dataset size quoted here can be traced and recomputed. A short version is near the end of this note.

## Three early findings

### 1. The size of physical work

Work activities that are plainly physical (handling and moving objects, operating machines and vehicles, repairing equipment) account for about **$1.81 trillion** a year in wages, or **17%** of the wage bill. The share stays between 16.6% and 18.0% under eight different ways of splitting pay across occupations and tasks. It is a conservative count: physical work that the occupation database files under other headings, such as moving patients or sorting parcels, is not yet included.

Anthropic's report puts physical tasks at 46% of working time, far above the 17% here. The two figures measure different things, for two reasons.

- **Pay against time.** Physical work pays less than other work. When the same activities are weighted by the number of people employed instead of by pay, their share rises from 17% to 24% (`outputs/preview/side_check_employment_share.json`). Employment counts jobs, not hours, so this is an approximation of a share of time.
- **A narrower definition.** This note counts an activity as physical only if O\*NET files it under one of six headings. Anthropic rated every task one by one, which can pick up physical work filed under other headings. Most of the remaining gap, from 24% to 46%, probably comes from this difference. Anthropic's time weights and its older O\*NET version (29.3, against 31.0 here) also differ.

The 17% should therefore be read as a deliberately conservative floor, not as a rival estimate.

### 2. Human video hours against wages

NVIDIA publishes how the hours in its 100,000-hour dataset divide across occupation groups (it assigns 53,835 of them). Setting those hours beside the physical wage bill of the same groups gives the table below. It shows 8 of the 21 groups; the full table is in `outputs/preview/group_nvidia_vs_wages.csv`.

| Occupation group | Share of NVIDIA's assigned hours | Share of physical wages | Hours share ÷ wage share |
|---|---|---|---|
| Food preparation and serving | 29.0% | 14.9% | 1.9 |
| Building and grounds cleaning | 23.4% | 8.0% | 2.9 |
| Transportation and material moving | 20.3% | 17.3% | 1.2 |
| Production | 16.0% | 11.3% | 1.4 |
| Construction and extraction | 3.9% | 13.0% | 0.3 |
| Installation, maintenance and repair | 0.2% | 10.7% | 0.02 |
| Healthcare | 0.0% | 8.3% | 0.00 |
| Protective service | 0.0% | 2.9% | 0.00 |

- Food and cleaning hold **52%** of the hours and **23%** of physical wages.
- Construction, repair and healthcare hold **32%** of physical wages and **4%** of the hours.
- The highest ratio of all, 5.5, belongs to farming, fishing and forestry. It is a small group, with 2.4% of the hours and 0.4% of physical wages, and the wage survey leaves out most farm work.

This table uses no AI matching. It combines NVIDIA's own published grouping with wage statistics. NVIDIA describes its groups as "task analogues, not occupation or workforce coverage", and 46% of its hours are not assigned to any group.

### 3. Open robot data

- **The open robot data is small.** The two open robot datasets used here hold about **2,100 labelled hours**. The human-video datasets hold more than 100,000.
- **Most of it is one kind of work.** FineART (1,718 hours, 151 tasks) is the larger of the two. About 90% of its matched hours fall into four kinds of activity: stocking shelves, moving items, sorting, and setting tables. Three of the four sit inside the $1.81 trillion physical total, and together they carry about **$179 billion** in wages, or **10%** of it. The fourth, sorting, is filed under a different heading in the occupation database, so its $34 billion is outside that total. The remaining 90% of physical wages is covered by roughly 100 of FineART's 1,718 hours.
- **DROID is mostly not work at all.** In a random sample of 300 of its task labels, three in four could not be matched to any work activity. They describe single motions, such as "Close the cupboard" or "Press a button on the remote".

A match here means the label describes the same kind of action as the work activity. FineART was recorded at a table with everyday objects, so a match does not mean a robot did the job as it is done in a workplace.

## How solid is this

| Part | Confidence | Why |
|---|---|---|
| Wage map | High | Built from government data by code, with 42 automatic checks, all of which run in this copy. A second AI agent, Grok, rebuilt with its own code every occupation's wage bill, every work activity's wage bill, and the physical share under the seven ways of splitting pay built into the pipeline, by pay and by employment. All matched. It has not rebuilt the group table in finding 2, the FineART wage figures in finding 3, or the eighth way of splitting pay. Of the four changes it asked for, two are done and two are still open. One open change concerns error margins, which this note does not quote. The other is the eighth way of splitting pay, which is run here as a side check and is not yet built into the main pipeline. See `docs/review_summary.md`. |
| NVIDIA group table | Medium | No matching involved, but it rests on NVIDIA's own grouping rules and on a hand-made mapping between its 25 groups and the 22 wage groups. |
| FineART at the level of "kind of activity" | Medium | The two matchings arrive at nearly the same wage figure (9.9% and 10.1%). Wherever they disagree on the exact activity, both stay inside the same five goods-handling activities: stock, move, sort, load and package. I wrote that list of five after seeing the matches, so it describes the disagreement and is not an independent test. |
| FineART at the level of exact activity | Low | The rules and the model picked the same exact activity for only 53% of the hours both matched. "Stock", "store", "stack" and "move" are too close to tell apart from a short label. |
| DROID | Low | A 300-label sample, matched by Gemini 3.5 Flash-Lite only. |

Not done yet: checking the matching against human labels, which the method requires before anything is published; the model review that would add physical work filed under other headings; and any measure of what robots have actually learned to do.

Left out for now: EgoVerse. Its public pages name three different licences for the data. They also showed three different sizes when read on 28 November: 1,362 hours in the paper, 4,003 on egoverse.ai, and 7,170 in the explorer hosted on Mecka's partner site (partners.mecka.ai/egoverse). When the pages were read again on 1 December, the explorer showed 8,656 hours, 823,550 episodes and 46,416 tasks, while the paper and egoverse.ai were unchanged. The three sizes are probably one growing dataset seen at three dates. Nothing from it is used here until the licence is clear.

## Where sources and their own files differ

Dataset pages, papers and files do not always give the same number. A difference is not an error by default. The ones that touch this note:

- **DROID.** The paper says 76,000 episodes and 350 hours. The copy of the files I used holds 95,600 episodes and 511 hours, of which 366.9 hours carry a task instruction. I have not established why the counts differ. This note uses the 366.9 labelled hours. The owners' paper states a Creative Commons Attribution 4.0 licence, while the third-party copy of the files carries an Apache 2.0 tag. This work credits DROID under the owners' statement.
- **HubEgo-100K.** The page's headline is 20,113 hours, and its frame count divided by 30 frames a second gives 20,106 hours. Both are right. The headline is real video length, which I recomputed from the episode files as 20,113.12 hours, and the cameras run slightly under 30 frames a second. Where this work uses HubEgo hours it uses real video length, as the owners do.
- **NVIDIA Human-1M.** The published totals match the files exactly. Of the 100,000 hours, 46,165 are not assigned to any occupation group, so the shares above cover the other 53,835.

The full log, with the file behind each figure and the command that recomputes it, is in `docs/discrepancies.md`. Six of its 16 entries name a snapshot that is not part of this copy, because its licence does not clearly allow sharing it: D-01 and D-06 (the DROID and Open X-Embodiment project pages), D-05 and D-12 (records from the Hugging Face website), and D-10 and D-11 (the EgoVerse paper and web pages). D-02 and D-03 rest on the same DROID project page as D-01. Every computed figure in the log is recomputed in this copy except one, in D-12, which the log marks as carried over from the working repository.

## What this could become

The same pipeline takes any dataset's task list as input. Given a private catalogue's task labels and hours, it would show which high-wage work the catalogue covers and which it does not. That version cannot be built from public data.

## What I would value feedback on

1. Is "recorded data against wage bill" a useful lens for deciding what to collect?
2. Is the occupation-group level enough, or does it need to go down to individual work activities?
3. Should human video and robot data be counted together or kept apart? They are kept apart here.
4. Which licence governs the EgoVerse data, and which of its published sizes is current? I would like to include it.

---

## References

Full details for everything named in this note. CC BY 4.0 means the Creative Commons Attribution 4.0 licence.

### Data used

- **O\*NET 31.0 Database.** National Center for O\*NET Development, for the United States Department of Labor, Employment and Training Administration. Downloaded from [onetcenter.org/dl_files/database/db_31_0_text.zip](https://www.onetcenter.org/dl_files/database/db_31_0_text.zip) on 27 November 2026. CC BY 4.0.
- **Occupational Employment and Wage Statistics, May 2025, national estimates.** United States Bureau of Labor Statistics. The file `national_M2025_dl.xlsx` inside [bls.gov/oes/special-requests/oesm25nat.zip](https://www.bls.gov/oes/special-requests/oesm25nat.zip), downloaded on 29 November 2026. Public domain.
- **NVIDIA PhysicalAI Human-1M, 100K-hour subset**, and its explorer. NVIDIA. [huggingface.co/datasets/nvidia/PhysicalAI-Human-1M-100K](https://huggingface.co/datasets/nvidia/PhysicalAI-Human-1M-100K). CC BY 4.0. The dataset page asks for no particular citation.
- **FineART.** Choghari, J., Kooijmans, P., Agarwal, M., Ciftci, Y. U., Doriwala, A., Weaver, C., Sivapurapu, M., Yang, K., Wolf, T., Lee, J. and Mannam, P. (2026). "FineART: Fine-Grained Annotated Robotic Trajectory Dataset and Vision-Language-Action Model for Bimanual Manipulation." [arXiv 2609.36416](https://arxiv.org/abs/2609.36416). Released by Scale AI and Hugging Face LeRobot at [huggingface.co/datasets/lerobot/FineART](https://huggingface.co/datasets/lerobot/FineART). CC BY 4.0.
- **DROID.** Khazatsky, A., Pertsch, K. and co-authors (2024). "DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset." [arXiv 2403.12945](https://arxiv.org/abs/2403.12945). CC BY 4.0 as stated in the paper. The files used here come from a third-party copy, cadene/droid_1.0.1 on Hugging Face.
- **HubEgo-100K.** Amirian, J., Kiani, A., Schaeffer, L., Sprecher, T., Taha, M. and Yadati, K. (2026). "HubEgo-100K: In-the-Wild Egocentric Video of Skilled Work for Robot Learning." [arXiv 2611.21938](https://arxiv.org/abs/2611.21938). Dataset by Hub Labs (Hub Data, Inc.) at [huggingface.co/datasets/HubLabs/HubEgo-100K](https://huggingface.co/datasets/HubLabs/HubEgo-100K). CC BY 4.0.

### Named but not used

- **EgoVerse.** Punamiya, R., Kareer, S., Liu, Z. and co-authors (2026). "EgoVerse: An Egocentric Human Dataset for Robot Learning from Around the World." [arXiv 2604.07607](https://arxiv.org/abs/2604.07607). Project page: [egoverse.ai](https://egoverse.ai). Code and contributor guide: [github.com/GaTech-RL2/EgoVerse](https://github.com/GaTech-RL2/EgoVerse). Explorer: [partners.mecka.ai/egoverse](https://partners.mecka.ai/egoverse).

### Earlier work

- Legate-Yang, R. and Massenkoff, M. (30 September 2026). "What work can robots do?" Anthropic. [anthropic.com/research/what-work-can-robots-do](https://www.anthropic.com/research/what-work-can-robots-do).
- Sartor, S., Seamans, R. and Thompson, N. C. (2026). "How exposed is work to robotics? Occupational, industry, and geographic measures." Working paper. [arXiv 2610.24267](https://arxiv.org/abs/2610.24267).
- Patwardhan, T., Dias, R., Proehl, E. and co-authors (2025). "GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks." OpenAI. [arXiv 2510.04374](https://arxiv.org/abs/2510.04374).
- Aggarwal, P. and Welleck, S. (2026). "Gym-Anything for Robotics: Scaling physical simulations with digital agents." Carnegie Mellon University. [arXiv 2610.40565](https://arxiv.org/abs/2610.40565).

### Sources behind the method's choices

- **Task frequency weights.** Tomlinson, K., Jaffe, S., Wang, W., Counts, S. and Suri, S. (2025). "Working with AI: Measuring the Applicability of Generative AI to Occupations." Microsoft. [arXiv 2507.07935](https://arxiv.org/abs/2507.07935). Appendix B of version 7 turns O\*NET's seven frequency categories into 1, 4, 24, 104, 260, 780 and 2,080 occurrences a year and multiplies by the share of workers who do the task. This work uses that table for its main run. Appendix E weights tasks by 2 to the power of their importance rating, times the same share; this work uses that as one of its other ways of splitting pay.
- **Splitting each occupation's wages across its tasks** in proportion to those weights is this work's own choice (decision 0010 in the working repository). The paper above uses the table to count how often work happens across the workforce, not to split wages. The written method cites no source for this step.

### Required notice

This page includes information from the O\*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the CC BY 4.0 license. O\*NET® is a trademark of USDOL/ETA. The information has been modified; USDOL/ETA has not approved, endorsed, or tested these modifications.
