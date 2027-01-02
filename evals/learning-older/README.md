# What is worth keeping of older messages and AI chats

What the older passes (`assistant learn older`, also with `--source ai-chats`) keep of 41 made-up messages (English, Dutch, some French, German and
Spanish) and 25 made-up AI-chat turns of one person: matters worth keeping, some said in several messages, among invitations, bills, sales lines,
program trouble, introductions and requests to one person. `cases.json` was written before the prompts were changed and frozen (`FROZEN`). Half of it (`open`)
was read while they were; the other half (`unseen`) ran once they were final. Both by the author of the change, who knew the code and what had gone wrong.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-older/run.py --half unseen --model gpt-6.2-sol --rounds 3 --spend spend.json --out x.json

`--old` takes a folder with another `history_notes.py` and `private_matters.py`.

## Result (2027-01-01), totals over the rounds

| | rounds | matters kept | wrongly kept | said twice | "unknown whether" on what was over |
|---|---|---|---|---|---|
| unseen, GPT-6.2 Sol, before | 3 | 39 of 42 | 7 | 5 | 3 |
| unseen, GPT-6.2 Sol, after, first run | 3 | 39 of 42 | 0 | 5 | 0 |
| unseen, GPT-6 Luna, before | 3 | 27 of 42 | 1 | 4 | 2 |
| unseen, GPT-6 Luna, after, first run | 3 | 32 of 42 | 0 | 2 | 2 |
| open, GPT-6.2 Sol, before | 2 | 28 of 30 | 6 | 2 | 2 |
| open, GPT-6.2 Sol, after | 2 | 30 of 30 | 2 | 0 | 0 |
| open, GPT-6 Luna, before | 3 | 24 of 45 | 2 | 0 | 0 |
| open, GPT-6 Luna, after | 3 | 37 of 45 | 0 | 0 | 0 |

- One line is corrected by reading: the script counts a former job as kept in the after runs on Sol, while only a side remark from that message was ("you knew how
  their tenders worked"), which it also counts as a false "unknown whether". The job itself was lost in all three.
- The unseen half showed two faults in code, mended after it: a newer note said at work did not end the older one said at home, and a rule that joined what was over with
  what may still be so lost the first. One more round on Sol, with the first mended: the accountant is one note, 1 said twice, nothing wrongly kept, 12 of 14 matters. With both mended, the
  recorded answers (no new model run) keep the job in each round. So these two are no longer measured on unseen cases.
- Still twice: a dog, once calm indoors and once not fond of being alone.
- On the open half the Sol runs came before the last sentence of `CHECK_OLDER` and the past-tense rule (`WAS`), which were added for Luna.
- The prompts of the ordinary passes were the same, letter for letter.
- Since January 2027 the ending is "that may have changed since", and a house or flat of the family has none (`KEPT_LONG` in `run.py`, as `cases.json` is frozen). The prompts
  changed with it, and no round was run on them here yet: see `evals/learning-useful`.
- Tokens a round on Sol: 17,900 in and 5,700 out before, 20,200 and 5,700 after, in as many turns. Here each turn pays its instructions for ten messages; in a real pass for twenty.
