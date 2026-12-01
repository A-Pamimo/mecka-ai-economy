# Rubric: grading crosswalk matches (version 2)

- Protected file (COORDINATION.md section 8). Drafted by claude-code on 2026-11-29; approved with decision 0019.
- Used by: the `match_evaluator` role in docs/method.md section 6.3.
- The evaluator sees: the dataset label, its dataset name and layer, the candidate work activity titles, and the
  producer's picks with their `same` or `related` tags. It does not see the producer's reasoning.

## Definitions

- **same**: the label describes work that is an instance of the activity. Someone doing what the label says is doing
  the activity, in a normal reading of both. Example: label "fold the towel"; activity "Fold laundry" would be `same`
  if such an activity existed.
- **related**: the label describes part of the activity, or a closely neighbouring activity, but doing the label is
  not by itself doing the activity. Example: label "pick up the sponge"; activity "Clean work areas." is `related`,
  not `same`, unless the label says something is being cleaned. (The example was changed on 2026-11-29 so that it no
  longer uses an anchor activity; Grok review T-008, S-f.)
- **different**: neither of the above.

## Criteria, each scored pass or fail with a quoted reason

1. **Each `same` pick is an instance.** Quote the words in the label that make it an instance. Fail if none can be quoted.
2. **No `same` pick rests on a shared object alone.** Sharing an object ("cup", "box") is not enough. Fail if the
   only link is an object word.
3. **Each `related` pick is not actually `same` or `different`.** Quote the reason.
4. **No missed `same`.** Fail if a candidate not picked is plainly `same`. Name it.
5. **Setting is not used to decide.** A kitchen label can match a factory activity, and the reverse. Fail if a
   pick was refused only because of the setting.
6. **Vague labels.** Labels such as "do the task" or "episode 4" have no `same` match. Fail if any was given one.

## Output

For each criterion: `pass` or `fail`, plus one quoted reason. Then an overall verdict: `agree` if all six pass,
otherwise `disagree`, with the corrected picks.
