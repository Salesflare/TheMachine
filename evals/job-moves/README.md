# Someone's new job, in What changed?

Do the two judges of the weekly pass ([machine/routines/what_changed.py](../../machine/routines/what_changed.py), `moves`) find
the reason to write in someone's own earlier words, and stay quiet when there is none? `cases.json` has 31 made-up people
who all moved to another company this week: 11 whose words give a reason (no budget, not their decision, a rule of that
company, "ask me again when", an open agreement) and 20 without (thanks, a finished or settled matter, turned down for a
reason of their own, small talk). English, Dutch, French, German; email and WhatsApp. The ids starting with `hold` were
written after the rule and not used to change it.

The pass as it ships, eight people at a time, without the weekly cap of one so that everyone counts.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/job-moves/run.py --model gpt-6-luna --runs 3

## Result (2026-12-28, gpt-6-luna, low effort)

| | runs | reasons found | of them `hold` | to-dos for someone without a reason | tokens in / out per person |
|---|---|---|---|---|---|
| eight people in one question | 3 | 17 of 33 | 5 of 12 | 0 of 60 | 640 / 220 |
| each person by themselves (this version) | 6 | 53 of 66 (80%) | 21 of 24 | 0 of 120 | 2,460 / 350 |

Eight people in one question mixed them up: a Dutch message got a French draft, an English one began with "Hola". Judged
by themselves, all drafts read had the right language, and more reasons were found. It costs more per person, but only in a
week in which someone the owner wrote with moved. Then "in July" in the draft read as a date gone by and dropped good
finds, so the rule keeps months out of the draft. What is still missed is mostly one of the two judges saying no; the open
agreement ("contract") is missed most. Both must agree, so there is no third look here.

These are made-up people with one clear message each. How often real words give a reason isn't measured.
