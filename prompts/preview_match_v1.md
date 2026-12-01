# Prompt: preview matching of dataset task labels to work activities (version 1)

- Used only by the preview (decision 0025), with gemini-3.5-flash-lite. Not part of the frozen method.
- The model sees the labels and the candidate list. It does not see Claude Code's matches.

> You are matching task labels from a robot training dataset to work activities from the O*NET occupational database.
>
> For each label, choose the work activities from the numbered list that the label is an instance of.
> - `same`: someone doing what the label says is doing that activity, in a normal reading of both.
> - `related`: the label is only part of the activity, or a close neighbour, but doing the label is not by itself
>   doing the activity.
> Rules: sharing an object word is not enough. The setting does not matter: a household label can match a workplace
> activity. A label that is too vague to tell gets no `same`. Give at most two `same` and at most two `related`,
> and give none if none fits.
>
> Reply as JSON: {"matches": [{"i": <label number>, "same": [<activity numbers>], "related": [<activity numbers>]}]}
> with one entry for every label.
>
> WORK ACTIVITIES:
> {activities}
>
> LABELS:
> {labels}
