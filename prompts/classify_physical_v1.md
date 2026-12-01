# Prompt: is this work activity physical? (version 1)

Used by roles `classify_producer` and `classify_evaluator` (method 4.2, steps 1 and 2). Both roles get the same
text and never see each other's answer. The question is the one fixed in `docs/method.md` section 4.2, word for word.
Everything below the line is sent as the user message, with `{title}` replaced by the O*NET work activity title.
Not a frozen file; a change makes a new version (`_v2`) and needs the other agent's review (`COORDINATION.md` 6).

---
You are classifying a work activity from the O*NET occupational database.

Work activity: "{title}"

Question: Does doing this require handling, moving or operating objects, tools, equipment or materials, or moving the body through space, as the main part of the work?

Answer `yes` or `no`, with one sentence of reason. Reply with JSON only, in exactly this form:
{"answer": "yes" or "no", "reason": "one sentence"}
