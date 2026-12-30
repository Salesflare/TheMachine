# What a confirmed step leaves

The owner presses Confirm on a prepared step (Sign, Pay, Submit). When that was all the messages asked, the to-do closes.
When they asked for more, or someone waits to hear that it is done, it stays, with the reply ready to send. Every person,
company and message is made up, and nothing is sent.

`make_cases.py` writes `cases.json`: 42 cases in English, Dutch, French, German, Spanish, Italian and Portuguese, 21 with
something left.

| Set | Cases | What it is |
| --- | --- | --- |
| pilot (p) | 6 | the wording was written on these |
| held (l, d) | 26 | 13 with something left, 13 without |
| fresh (f) | 10 | 5 and 5, written after the first round of the held ones was read |

    python3 evals/finish-left/run.py run --root <checkout> --set held --model <model> --arm own ...
    python3 evals/finish-left/run.py table before.json after.json

The other arguments and the relay are those of `evals/own-loop/run.py`.

## Results (2026-12-23)

"Closed wrongly" counts the cases with something left. "Open for nothing" counts the cases with nothing left: kept open with a
question or a wait. "No result" is a run that stopped before it said how the step went.

| Engine, model, set | Closed wrongly, before | now | Open for nothing, before | now | No result, before | now |
| --- | --- | --- | --- | --- | --- | --- |
| own, gpt-6.2-sol, held | not run | 0 of 13 | not run | 0 of 13 | not run | 0 |
| OpenClaw, gpt-6.2-sol, fresh | 4 of 4 (f1 to f4) | 0 of 5 | not run | 0 of 5 | 0 | 0 |
| own, gpt-6-luna, held | 13 of 13 | 0 of 13 | 0 of 13 | 1 of 13 | 0 | 0 |
| own, gpt-6-luna, fresh | 5 of 5 | 0 of 5 | 0 of 5 | 0 of 5 | 0 | 0 |
| OpenClaw, gpt-6-luna, held | 13 of 13 | 2 of 13 | 0 of 13 | 2 of 13 | 0 | 3 |
| OpenClaw, gpt-6-luna, fresh | 5 of 5 | 3 of 5 | 0 of 5 | 0 of 5 | 1 | 0 |

- No case with nothing left got a draft, on any row. The three open for nothing are a wait for someone else's signature (twice)
  and "check the invoice in your email".
- Some that stay open have only a question and no draft, when the answer is the owner's: 1 of 13 for sol on the held ones.
- gpt-6-luna through OpenClaw still says too often that nothing was asked, with the messages in its start.
- "No result" on OpenClaw with luna varies per round: 3 of 26 on the old code too in an earlier round.

| Per run, median | Tokens in (of which cached) | Out | Seconds |
| --- | --- | --- | --- |
| own, luna, held: before | 39,900 (26,500) | 187 | 19.1 |
| own, luna, held: now | 56,000 (41,800) | 314 | 22.5 |
| own, sol, held: now | 56,000 (41,800) | 304 | 20.4 |
| OpenClaw, luna, fresh: before | 167,900 (142,900) | 425 | 33.9 |
| OpenClaw, luna, fresh: now | 171,400 (144,600) | 481 | 33.5 |

No call was added for this, but on our engine a run now often looks one thing up before it saves (4 calls instead of 3). Nearly all of
the extra input is cached.

What to keep in mind: one run per case. The wording changed once after a first round of the held cases was read, and the save began
to require the list after f1 to f4 were seen on luna, so only f5 to f10 were new to the final version. sol ran on the old code for
f1 to f4 only, to stay within the budget.

## Was the step the result itself? (2026-12-30)

A to-do can have a done when ("The refund is in"). After a confirmed step it closes only when the run says the step was that result
(`done_when_met`), else it waits. `result.py` asks for that one answer with the app's own rules and start message: no whole run, no
tools. `result_cases.json` has 12 confirmed steps (6 the result, 6 not) and 4 changes written for the owner's OK (2 and 2), in five
languages. The cases were written before the first run and the wording did not change after it.

| Model, runs | Confirmed step: closed where it was the result | Closed wrongly | Change for the OK: marked where it is the result | Marked wrongly |
| --- | --- | --- | --- | --- |
| gpt-6-luna, 4 | 23 of 24 | 0 of 24 | 3 of 8 | 0 of 8 |
| gpt-6.1-terra, 1 | 6 of 6 | 0 of 6 | 2 of 2 | 0 of 2 |

The one miss of a confirmed step was an answer without a save. luna mostly leaves the mark off a change (closing a ticket: 0 of 4), and
the to-do then waits as before. About 11,900 tokens in per question; $0.31 at list price for all of it.
