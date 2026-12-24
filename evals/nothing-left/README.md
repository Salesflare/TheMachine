# A to-do that says nothing needs doing

A review saved to-dos like "No follow-up needed on ..." or "Looks handled: the certificate renewed": the message that
settled the matter was in the same batch, in another thread, and the model wrote its verdict as a to-do instead of a
`no_todo` line. Three made-up Machines hold such pairs from Stripe, mail, support and chat, next to look-alikes that do
need the owner (`run.py`). "Either" is a new subscription canceled minutes later: asking why is fine, so it isn't counted.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/nothing-left/run.py --model gpt-6-luna --rounds 15
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/nothing-left/check.py [--rounds 25]

`check.py` asks only the short check (`machine/app/settled.py`) about made-up to-dos in several languages (`check.json`).
The bar: about no needed to-do dropped.

## Kept: a short check of the new to-dos (GPT-6 Luna, no reasoning, 2026-12-24)

| Set | Needed to-dos dropped | Settled ones caught |
|---|---|---|
| check.json, the cases the wording was made on | 4 of 450 | 200 of 200 |
| check.json, held out | 0 of 250 | 149 of 150 |
| evals/todo-quality, 12 runs (374 new to-dos) | 0 | none there |
| run.py, 30 rounds (218 new to-dos) | 0 | 22 |

Mail's needless to-dos went from 67 of 240 to 10 of 180: the ones left don't say that the matter is over, so the check can't see it.
One of the four drops had no text at all; such a to-do is no longer asked about. A call reads about 300 tokens and
writes about 15, against about 7,300 and 760 for the review's own call.

## Tried and dropped

- **A field in the review's own answer** (`still_to_do`, null when nothing is left): 564 of 864 needed to-dos made on
  evals/todo-quality, against 605 of 864 before. With a sentence of explanation it cost more.
- **Naming only the settled ones by number:** a number slipped to a needed to-do in about 1 of 100, also with a quote of
  the words asked along.
- **A rule in code** (the answer also gives the to-do's newest message a `no_todo` line): 15 of 41 needless ones. No field of
  a to-do says whether a step is open.
