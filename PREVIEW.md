# Physical work and robot training data: a first look

**Status: work in progress, shared for feedback. Every figure that depends on matching task labels is preliminary and has not been checked against human labels.**

Prepared 29 November 2026 from public data only.

## The question

Robotics companies are deciding which physical tasks to collect training data for. Two things should guide that choice: how much paid work sits behind a task, and how much data already exists for it. Several groups published indices this autumn of which jobs robots can do. I could not find anyone who has set recorded training data against the wage bill. This note is a first attempt.

## What is built so far

- **A wage map of physical work in the United States.** Every occupation's pay is split across its tasks, and on to about 2,000 standard work activities, using government occupation and wage data. It covers 98.8% of the national wage bill.
- **A written method**, reviewed three times and fixed before any result was computed. This first look runs only part of it, and the sections below say where it takes a shortcut.
- **Task labels and recorded volume** from four public datasets: two of robot data (FineART, DROID) and two of human video (NVIDIA Human-1M, HubEgo-100K). Three of them give hours. HubEgo-100K is counted in episodes only for now.
- **A first matching** of robot dataset labels to work activities, done twice by two different artificial intelligence (AI) models working independently.
- **A log of where sources and their own files differ**, so every dataset size quoted here can be traced and recomputed. A short version is near the end of this note.

## Three early findings

### 1. The size of physical work

Work activities that are plainly physical (handling and moving objects, operating machines and vehicles, repairing equipment) account for about **$1.81 trillion** a year in wages, or **17%** of the wage bill. The share stays between 16.6% and 18.0% under eight different ways of splitting pay across occupations and tasks. It is a conservative count: physical work that the occupation database files under other headings, such as moving patients or sorting parcels, is not yet included.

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

- **The open robot data is small.** The two open robot datasets with clear licences hold about **2,100 labelled hours**. The human-video datasets hold more than 100,000.
- **Most of it is one kind of work.** FineART (1,718 hours, 151 tasks) is the larger of the two. About 90% of its matched hours fall into four kinds of activity: stocking shelves, moving items, sorting, and setting tables. Three of the four sit inside the $1.81 trillion physical total, and together they carry about **$179 billion** in wages, or **10%** of it. The fourth, sorting, is filed under a different heading in the occupation database, so its $34 billion is outside that total. The remaining 90% of physical wages is covered by roughly 100 of FineART's 1,718 hours.
- **DROID is mostly not work at all.** In a random sample of 300 of its task labels, three in four could not be matched to any work activity. They describe single motions, such as "Close the cupboard" or "Press a button on the remote".

A match here means the label describes the same kind of action as the work activity. FineART was recorded at a table with everyday objects, so a match does not mean a robot did the job as it is done in a workplace.

## How solid is this

| Part | Confidence | Why |
|---|---|---|
| Wage map | High | Built from government data by code, with 42 automatic checks. A second AI system rebuilt every wage figure independently, with its own code, and got the same numbers. Two of the four changes it asked for are still open. One concerns error margins, which this note does not quote. The other is the eighth way of splitting pay, which is run here as a side check and is not yet built into the main pipeline. |
| NVIDIA group table | Medium | No matching involved, but it rests on NVIDIA's own grouping rules and on a hand-made mapping between its 25 groups and the 22 wage groups. |
| FineART at the level of "kind of activity" | Medium | The two models arrive at nearly the same wage figure (9.9% and 10.1%). Wherever they disagree on the exact activity, both stay inside the same five goods-handling activities: stock, move, sort, load and package. I wrote that list of five after seeing the matches, so it describes the disagreement and is not an independent test. |
| FineART at the level of exact activity | Low | The two models picked the same exact activity for only 53% of the hours both matched. "Stock", "store", "stack" and "move" are too close to tell apart from a short label. |
| DROID | Low | A 300-label sample, matched by one model only. |

Not done yet: checking the matching against human labels, which the method requires before anything is published; the model review that would add physical work filed under other headings; and any measure of what robots have actually learned to do.

Left out for now: EgoVerse. Its public pages name three different licences for the data and show three different sizes, so nothing from it is used here.

## Where sources and their own files differ

Dataset pages, papers and files do not always give the same number. A difference is not an error by default. The ones that touch this note:

- **DROID.** The paper says 76,000 episodes and 350 hours. The copy of the files I used holds 95,600 episodes and 511 hours, of which 366.9 hours carry a task instruction. I have not established why the counts differ. This note uses the 366.9 labelled hours.
- **HubEgo-100K.** The page's headline is 20,113 hours, and its frame count divided by 30 frames a second gives 20,106 hours. Both are right. The headline is real video length, which I recomputed from the episode files as 20,113.12 hours, and the cameras run slightly under 30 frames a second. Where this work uses HubEgo hours it uses real video length, as the owners do.
- **NVIDIA Human-1M.** The published totals match the files exactly. Of the 100,000 hours, 46,165 are not assigned to any occupation group, so the shares above cover the other 53,835.

The full log, with the file behind each figure and the command that recomputes it, is in `docs/discrepancies.md`.

## What this could become

The same pipeline takes any dataset's task list as input. Given a private catalogue's task labels and hours, it would show which high-wage work the catalogue covers and which it does not. That version cannot be built from public data.

## What I would value feedback on

1. Is "recorded data against wage bill" a useful lens for deciding what to collect?
2. Is the occupation-group level enough, or does it need to go down to individual work activities?
3. Should human video and robot data be counted together or kept apart? They are kept apart here.
4. Which licence governs the EgoVerse data? I would like to include it.

---

Sources: O\*NET 31.0, the Occupational Information Network database (United States Department of Labor; Creative Commons Attribution 4.0 licence, written CC BY 4.0 below); Occupational Employment and Wage Statistics, May 2025 (Bureau of Labor Statistics); NVIDIA PhysicalAI Human-1M 100K subset (CC BY 4.0); FineART (Scale AI and Hugging Face, CC BY 4.0); DROID (CC BY 4.0); HubEgo-100K (Hub Data, Inc., CC BY 4.0). This page includes information from the O\*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the CC BY 4.0 license. O\*NET® is a trademark of USDOL/ETA. The information has been modified; USDOL/ETA has not approved, endorsed, or tested these modifications.
