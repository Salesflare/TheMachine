# Learning from the owner's own messages, on an ordinary mix

What `history_notes` keeps when most messages say nothing lasting. `evals/learning-channels` has a rule in every third message; here it is
one in seven, beside the same mail sent to many, small talk, and things people trust to a few. `cases.json` (171 messages) was read while
the changes were made; `held-out.json` (145 messages, another person, 23 rules, 12 private matters) was written after them and frozen
before its first run (`FROZEN`). Both are by the author of the changes, who knew the code.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-own/run.py --cases evals/learning-own/held-out.json --rounds 3 --out x.json
    ... python3 evals/learning-own/check.py --runs x.json --cases evals/learning-own/held-out.json --model gpt-6.1-terra --out y.json

## Result (2026-12-28, gpt-6-luna, held-out.json, six rounds each)

| | before | after |
|---|---|---|
| Rules found, of 138 | 83 (60%) | 108 (78%) |
| Private matters kept, of 72 | 22 | 0 |
| One-offs kept | 2 | 0 |
| Said twice | 2 | 4 |
| Tokens per round, in / out | 22,400 / 10,700 | 20,400 / 8,500 |

In each version one note of six had an arrangement the wrong way round (who minds whose child), which the counts don't see.

What changed: what was sent before is not sent to the model again (`unsaid`); private matters are left out by the instruction; what
the owner says about themselves in a group is theirs; a note about someone the Graph doesn't know is never on the page of who heard it;
two duties in one sentence are two notes.

A second model over the kept notes (`check.py`, three rounds each): before the changes Terra stopped 11 of 12 wrong ones and dropped 4 of 42
right ones, Luna 11 and 1. After them there was nothing left to stop, and they dropped 3 and 5 of 56 right ones. Not used.

## Hints, who does what, and numbers in words (2026-12-28)

Three more sets, each written by someone who saw neither the code nor the other sets: `blind.json` (52 chats, 12 languages), `blind2.json` (40) and
`blind3.json` (36; half or more of their private messages only hint). The wording was changed after reading `blind` and `blind2`, so only `blind3`, on its first run,
is unseen for it. `swaps.json` is for tuning. All on Luna; swapped notes counted by reading each kept note.

| | Private kept | Rules found | The wrong way round |
|---|---|---|---|
| `blind3`, first run, thinking, before | 72 of 120 | 70 of 105 | not counted |
| `blind3`, first run, thinking, the form before the last | 1 of 120 | 76 of 105 | 0 of 76 |
| `blind3`, thinking, now (6 runs) | 4 of 120 | 161 of 210 | 2 of 161 |
| `blind3`, no thinking, now (the same 6 runs as below) | 3 of 120 | 107 of 210 | 4 of 107 |
| Three sets, no thinking, before (6 runs) | 74 of 260 | 133 of 264 | not counted |
| Three sets, no thinking, now (18 runs) | 5 of 780 | 432 of 792 | 7 of 432 |

- Included AI's proxy runs Luna without thinking whatever a turn asks for (`--level none`). Thinking (low, the check medium) finds half again as many
  rules. It keeps as many private hints, and 2 against 4 swapped notes is too few to call a difference.
- A run (some 100 messages) over the three sets without thinking: 22,700 tokens in and 7,500 out ($0.0060) before, 29,500 and 7,100 ($0.0065) now.
  On `blind3` now: 25,700 and 5,700 ($0.0054) without thinking, 27,000 and 16,300 ($0.0109) with.
- All five private ones are hints ("never reachable on Thursday evenings").
- The one-time look at notes kept before (`before.py`), over 222 notes an older version kept from `blind` and `blind2`: 88 of 90 private ones out, and 7 of the
  132 others, 5 of which do say something private when read. Its wording was changed once after a first run on the same notes.
- The most telling 60% of the messages holds 122 of 141 rules and 69 to 80% of the text, so older messages are read in full. Skipping by shape (`nothing_in`) loses
  none of the 141.

## With the test of use (2027-01-02, gpt-6-luna, thinking)

Topics in every pass, and a check that also asks what a note is of use for (`evals/learning-useful`).

| | Before | After, all rounds | After, the final wording |
|---|---|---|---|
| `held-out`, rules found | 32 of 46 | 71 of 92 | 19 of 23 (1 round) |
| `held-out`, private kept | 0 of 24 | 0 of 48 | 0 of 12 |
| `blind3`, rules found | 118 of 175 | 249 of 315 | 109 of 140 (4 rounds) |
| `blind3`, private kept | 2 of 100 | 10 of 180 | 5 of 80 (4 rounds) |

The private ones are hints again, all kept as Personal. More of them than before, in too few rounds to be sure; the likely cause is that the check now
calls fewer notes wrong, which also stopped some hints by accident. `blind3` was read for the last wording, so it is no longer unseen.

### Private asked apart, and no note kept unchecked (the same day)

The check now answers yes, no or unsure to one question on privacy, apart from what a note is of use for, and only a clear no is kept. An answer with a stray sign or a
broken end is read as far as it is whole and asked again for the rest; before, a check like that let every note through unchecked.

| `blind3` | Before | Nearly the final wording (4 rounds) | The final wording (3 rounds) |
|---|---|---|---|
| Private kept | 2 of 100 | 2 of 80 | 0 of 60 |
| Rules found | 118 of 175 (67%) | 111 of 140 (79%) | 65 of 105 (62%) |
| Rules the privacy question stopped | not counted | 0 | 0 |

Between the two only three words of the question changed (a wedding day, a home address and an opinion were called private). In one of the last three rounds the first
turn swapped "you" and "the owner" in ten notes, which code refuses; a round of the old code had 17 rules as well.
