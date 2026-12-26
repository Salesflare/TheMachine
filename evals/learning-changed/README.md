# Changed, or only said differently

Does the review turn of the notes from the owner's own messages (`history_notes.REVIEW`) end a note on Learning only when
a lasting state really changed? `cases.json`: 32 made-up cases frozen before the first run (sha256 `a2b2f0d6...`, checked by
`run.py`), 16 real changes (a move, another tool, price, person or habit) and 16 nuances (another emphasis, more or less detail,
worded to fit one person, an exception). They were written by the same author as the prompt, right after it.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-changed/run.py --model <model> --main <main's history_notes.py>

## Result (2026-12-27, gpt-6-luna, effort low, 3 runs an arm, 192 turns, 238,805 tokens)

| arm | real changes ended | nuances wrongly ended | notes on other matters ended |
|---|---|---|---|
| main | 48 of 48 | 16 of 48 (7, 6, 3) | 0 |
| change | 45 of 48 | 3 of 48 (1, 1, 1) | 0 |

The change misses one case, in every run ("within two days", then "the same day"): both stay on Learning, the newer first.
It still wrongly ends one, in every run (a deposit on every order, now and then waived). A new number is ended by code, whatever the turn says.

The whole pass on the made-up Machines of `evals/learning-channels`, one run an arm on the same day (61,570 tokens): the same in
both, 24 notes kept, 22 right, 1 outdated, 1 said twice, 22 of 34 key rules found.
