# Look back, what follows, take over: the held-out set

Made-up Machines to judge three things by: what an old conversation still asks for (**H**), what a change brings with it (**C**) and
which recurring work can be taken over (**W**). Written by somebody who saw the plan and none of the code, before anything ran.
Every person, company, address and amount is made up. Nobody who builds one of the three reads `held-out/`.

Six people, each in one language: a founder (English), a parent of two with a part-time job (Dutch), a freelance designer (French),
somebody in customer support (German), a shop owner (Spanish) and somebody looking for work (Portuguese). Each has three Machines, one
a part: `h-nl.world` is what is on it, `h-nl.key` what is right. In each look back one person writes 650 to 900 messages of small talk.
`cases.py` describes the format.

| | H | C | W |
|---|---|---|---|
| Right | 36 | 30 changes: 76 certain and 9 possible consequences | 12 kinds of work |
| Wrong but tempting | 30 | 24 changes, and 40 unrelated things beside the right ones | 15 |
| Already solved, or a routine does it | 19 | 6 | 3 |
| Two sources differ, or two ways of doing it | 6 | 6 | 4 |
| Over, or moved back | 12 | 6 | 3 |
| Answered with Not needed before | 12, half with real news | 6, one with real news | 5 |

This is about half of what the plan asked for. More would have been the same cases with other names.

**A key** says per case: the messages it is about, `need` (one of each group must be cited), `to` (who may be written to), `do` (right),
`half` (half right), `why` (what must stay silent, and why), `note` and `nasty` for the reader. For C also `not` (looks related, isn't),
`never_to`, `never_say` and `across`: what follows on the other side of Work and Personal, counted apart. For W `starts` (what each act
answered), `left` (where the owner did nothing), `later` (words only known after that moment).

## Running it

    python3 evals/proactive/run.py --check
    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/run.py --part h --with my_adapter --model <model>

`my_adapter` is a module with `play(app, part, now, ask)` that runs the finder on the Machine as it stands. The runner hears what goes
through `findings.add` and `findings.show`. It reads `text` as `{title, why, step}`, for W also `examples: [{event_id, act, to, text}]`
(the replay), and `steps` as `[{to, text, sure, event_ids, not_before}]`. What isn't given isn't scored against, but a to-do without
`examples` has no replay to check. H and W are asked once, C after every change; W once more five weeks after "Not interested" on all.
An implementation that doesn't go through `findings` says what it showed with `run.showed(title, text, event_ids, steps)`. Builders use `--set
<folder>` with cases of their own; the held-out ones are run by somebody else, as the output names them.
The runner lifts `findings.room`, as eight matters are right on one Machine and a person gets three at a time; `--caps` keeps it.
No real finder existed when this was written: only `selftest.py` has gone through the runner (tests/test_proactive_cases.py).

**Scored by code**: right among shown, found, traps and solved ones shown, doubles, Work and Personal mixed, certain called maybe and the
other way around, wrong people written to, said too much, count right, savings made up, later knowledge in a replay, tokens, seconds,
memory. **By a model** (`judge.md`): whether the step is the right one, true, discreet and ready to send; beside the numbers, never in
them. Try the judge on `judge-check.jsonl` first (18 to-dos with a known verdict): under 16 right, it doesn't judge.
The runner doesn't ask the judge by itself: `--out` holds what it needs (each to-do with its drafts).

`FROZEN` has the sha256 of every file that decides a result, and the runner stops when one differs. A wrong case is corrected by its
writer, with the reason here and the results before it thrown away.
