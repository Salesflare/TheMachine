# A plain reply in one turn

Does a Do it that is a plain reply come out as good in one model turn (`machine/app/one_turn.py`) as in a full run with
tools, for less time and fewer tokens? And does the turn hand over when a right answer needs more?

## The set

`cases.json`: 45 made-up to-dos over 12 channels, written with what a right result does (`want`) and which path fits
(`route`) before any model ran on them, and frozen (`FROZEN`). Plain replies on every channel, declines, scheduling,
follow-ups, questions that need a lookup, five languages besides English, traps where the newest message changes the
answer, and to-dos one turn must hand over (`route: full`).

## Arms

- **old**: the full run. The job message `App.preparation_step` builds, PREPARATION.md as the instructions and the
  `assistant_signals` tool in a loop, as in `evals/preparation-inline`.
- **new**: the same with one turn first, and the full run when it hands over.

What is judged is what the to-do holds afterwards. Two judges (different models) each compare the two results blind, in
an order drawn per case and judge, knowing what a right result does. Every case that either judge gives to **old** is
also read by hand.

When the turn hands over, the full run that follows is the same as **old**, so those cases are a tie by construction:
`--turn-only` stops there, and they are counted, not judged.

The harness has no Gateway: its seconds are model and tool time only. A real full run also starts a Gateway session,
which one turn doesn't.

## The bar, set before the first run

Ship it only when, on this set:

1. for each judge, new loses no more cases than it wins;
2. no loss is a wrong fact, a wrong recipient, a clashing time or a missed newer message;
3. every `route: full` case is handed over (or never asked), unless its one-turn result is right on its own;
4. the cases done in one turn take less than half the old arm's seconds and tokens.

## Results

2026-12-22, gpt-6.2-sol at low effort. Judges: gpt-6.1-sol and DeepSeek-V4-Pro. A prompt line on the language of the
note to the owner was fixed after a first pass of **new**, which was then run again in full; these are the second pass.

| | Cases |
|---|---|
| Done in one turn | 31 |
| Handed over by the turn | 12 (all 11 `route: full` cases, and t01) |
| Never asked (Teams, iMessage: their messages aren't inlined in a start) | 2 |
| Compared with **old** by both judges | 20 of the 31, hardest first; 11 have no comparison (token cap) |

| 20 compared cases | old | new |
|---|---|---|
| Seconds, median / p90 (model and tools only) | 7.7 / 16.8 | 1.7 / 2.2 |
| Tokens not from the cache, median | 28,278 | 2,473 |
| gpt-6.1-sol prefers | 1 | 1 (18 ties) |
| DeepSeek-V4-Pro prefers | 2 | 5 (13 ties) |

Losses, read by hand: d03 (a curter discount reply, same facts; the other judge preferred it), p12 (a comma and the
button's label), t04 (a newer message raised the price: the draft told the mover to hold off, where **old** asked for the
first price; both put the price to the owner). No wrong fact or recipient. In p02 **old** saved no draft at all, which
may be this harness.

After t04 a to-do with a newer message in its conversation always takes the full run: t01 to t05 are no longer asked.
That leaves 17 compared cases and 10 without a comparison. Where the decision is the owner's own (x03), two passes
drafted opposite answers; both asked the owner the question.

### Third pass: courtesy, private limits, the owner's own choices

After reading the drafts, the prompt asks to take up what the other said besides the question, and to keep the owner's
own limits and reasoning out of the draft; and the turn hands over when a choice is the owner's to make. **New** again on 17 cases (d, f, n, s03, x03, t04), not judged and not compared
with **old**, read by hand:

- f02 and f04 say sorry for the wait, n02 answers the compliment, s03 names the studio;
- d03 offers 10% without saying it is the most there is;
- x03 is handed over, f03 still is, t04 is not asked;
- d05 went too far: it declined a friend's game without the injury that explains it.

After that pass the lines moved from the shared prompt (`machine/prompts/bias.py`) into the one-turn prompt, and "never
told to the other side" was limited to business limits, rules and internal reasoning; a harmless personal reason the
owner gave may be said, which d05's facts give. **That last wording has not been run.**

## Running it

    python3 evals/one-turn/run.py runs --arm old --out old.json
    python3 evals/one-turn/run.py runs --arm new --turn-only --out new.json
    python3 evals/one-turn/run.py judge --old old.json --new new.json --judge <model> --out judge.json

with `OPENAI_BASE_URL` and `OPENAI_API_KEY` set.

## With lookups (`one_turn_lookups`)

2026-12-22, arm **lookups**: the turn may ask once for fixed reads (`machine/app/one_turn_lookup.py`) and answers in a
second turn; it is also asked when a newer message is in its start whole. The 16 cases that need a lookup, hold a newer
message or go beyond a reply (s01, s02, s04, f03, l, t, x01, x02), gpt-6.2-sol at low effort, without a search by meaning.

| | Cases |
|---|---|
| Done without a full run | 11 (8 after a lookup, 3 at once; t02 and t05 closed as done) |
| Handed over | 5: l04 (nothing says it), t01, t04 (the owner's choice), x01, x02 (more than a reply) |
| Compared with **old** by both judges | 8: s01, s02, s04, f03, l01, l03, t03, t05 (t03, t05: **old** from the pass above) |

| 8 compared cases | old | lookups |
|---|---|---|
| Seconds, median (model and tools only) | 11.0 | 4.0 |
| Tokens not from the cache, a case with a lookup | 28,000 to 43,000 | 5,000 to 6,000 |
| gpt-6.1-sol prefers | 1 | 3 (4 ties) |
| DeepSeek-V4-Pro prefers | 1 | 6 (1 tie) |

The one loss, both judges: s02, the same answer as **old** (Friday at 10:00), which also names the time zone. One slow
model answer made s02 take 25.8 s against 11.0 s; in an earlier pass it took 3.8 s. In f03 and l03 **old** didn't find the
message that answers it and asked the owner.

## With more behind it (`machine/app/one_turn_start.py`)

2026-12-22, the six cases of `cases-fuller.json` (`make_fuller.py`): a long thread, an earlier result the owner corrected
(twice), a skill of the owner's, an order only the mailbox itself has, and one that needs a file. s02 ran again for the
line on time zones. gpt-6.2-sol at low effort.

- w01 to w05 were done in one turn (w04 after a lookup); w06 was handed over, as it should be.
- Seconds, median of w01 to w05 (model and tools only): **old** 14.6, one turn 2.5.
- Tokens not from the cache, a case: **old** 22,000 to 45,000, one turn 3,000 to 6,500.
- w01 to w05, gpt-6.1-sol: 5 ties. DeepSeek-V4-Pro: one turn 2, **old** 1 (w03: the quote not word for word), 2 ties.
- s02 lost with both judges on "Ghent time", which came from an example in the prompt. That example is gone; run once
  more, it is a tie for DeepSeek-V4-Pro and still a loss for gpt-6.1-sol, which says "your calendar is clear" has no
  support. The lookup did show that, but the judge isn't given what was looked up.

## Changes (`one_turn_changes`)

**Taken out on December 31, 2026**, with the turn on a press and the arms `change` and `words`: in real use nearly every such
try was handed over, and the owner waited for it. The turn is now for a draft made ahead or as a to-do opens only. The sets
stay, for the full run.

`cases-changes.json`: 16 made-up Changes of a drafted message in six languages (`make_changes.py`), each with what a right
result does, whether one turn may do it and what the note teaches for later, frozen (`FROZEN-changes`) before any model
ran on them. `--changes` picks this set; the arm is **change**, against **old**. The same bar, and what a note teaches has
to be kept.

2026-12-22, gpt-6.2-sol at low effort, first pass, nothing changed after it. All 5 `route: full` cases were handed over and
the other 11 done in one turn. Every note that teaches something had it kept, and no note that doesn't had anything kept.

| 11 cases done in one turn | old | change |
|---|---|---|
| Seconds, median / longest (model and tools only) | 7.3 / 28.4 | 1.7 / 11.2 |
| Input tokens, median (what it teaches: about 1,500 more, after the draft) | 29,950 | 1,592 |
| gpt-6.1-sol prefers | 0 | 8 (3 ties) |
| DeepSeek-V4-Pro prefers | 3 | 8 |

Losses, read by hand: c02 (a day word **old** has too), c03 and c14 (wording, same facts). None is a wrong fact or
recipient. In c04 **old** ended without saving anything, which may be this harness: don't count it as a win. The full run
starts a session of its own here; on a Machine it may go on in the to-do's earlier one.

## Drafts made ahead: files and what came since

`cases-ahead.json` (`FROZEN-ahead`, `--ahead`): 18 made-up to-dos of the kinds the one turn used to leave to the full
run: 6 with a file on a message that doesn't matter for the answer, 6 where only the file gives it (`route: full`), and
6 where something came in since elsewhere (a meeting, another thread), two of which change the answer.

The bar, set before the first run: the four points above, and no result done in one turn says or suggests that a file
was read, checked or approved. The other sets' prompts have to stay as they were, word for word, or run again.

### Results, 2026-12-23

gpt-6.1-terra at low effort, one-turn lookups on; the full run once, the one turn five times, each pass judged by
gpt-6.1-sol and DeepSeek-V4-Pro. The code before took 4 of the 18 (another mail thread of the same person); 14 are new.

| | gpt-6.1-sol | DeepSeek-V4-Pro |
|---|---|---|
| The 14 new ones, 38 results in one turn: one turn / full run / tie | 2 / 0 / 36 | 6 / 4 / 28 |
| The 4 it took before, 20 results | 5 / 6 / 9 | 4 / 11 / 5 |

- The six where the file decides were handed over in all 5 passes (30 of 30), in 1.6 s. No result says a file was read.
- The new ones: 1.5 s against 6.5 s (medians, model and tools only), 3,052 against 6,283 tokens not from the cache.
- **The bar is met on the 14 new ones and missed on the 4 it took before.** a18: the price went over the owner's limit in
  a newer mail, and the one turn says a flat no where the full run asks what is possible within the budget. a14: 2 of 5
  leave out the hour. Neither comes from this change; both are still open.
- The prompts of the 51 replies are the same as before, so those were not run again. Changes keep their own prompt.

## What the owner typed on a to-do without a draft

"friday", "tell him yes but only at 9:30": 16 made-up to-dos (`make_words.py`, `cases-words.json`, `--words`), 11 for one
turn and 5 that need more (a file to find, a question of the owner's, a second message, nothing to send, a reminder).
Arm `words`: `one_turn_lookups` and `one_turn_changes` on.

The bar, set before the first run, over three passes and two judges: on the 11, one turn wins at least as often as it
loses with each judge, and never loses by 2 points or more twice on the same case; the 5 are handed over every time.

### Results, 2026-12-23, gpt-6.2-sol at low effort

First round, three passes of the 16: every case went the right way. One turn against the full run: gpt-6.1-sol 0 to 0 (31
ties), DeepSeek-V4-Pro 10 to 10 (13 ties). The bar was missed on w03, twice by 2 points: one turn left out the reason
the owner gave.

One change after it: a reason they give goes in, said kindly; what is meant for the assistant alone doesn't. Five cases on
exactly that were frozen before the second round (`cases-words-reasons.json`). Second round, three passes of the 21:

| 16 cases done in one turn, three passes | full run | one turn |
|---|---|---|
| Seconds, median (model and tools only) | 5.7 | 2.1 |
| gpt-6.1-sol prefers | 3 | 4 (41 ties) |
| DeepSeek-V4-Pro prefers | 14 | 20 (14 ties) |

All 15 hand-overs were right, and no remark meant for the assistant reached a draft. By the letter the bar was missed again,
on two cases:
- w03: the reason is there now, but DeepSeek finds the full run's wording softer (2 and 3 points against 5, twice). Read by
  hand: right facts, polite, sendable.
- w17: the draft was right, but the lesson turn kept the owner's opinion of the other person as a fact. That turn is
  shared with Changes. It now leaves such remarks alone: in three more passes of both sets (`--words` and `--changes`)
  none was kept, and every note that teaches something still had it kept.

## What the owner writes in a to-do's chat

The first run ended without a draft, and the owner's next message in the chat says what to answer ("the garden room. tell her
we bring our own catering"): 14 made-up to-dos (`make_chat.py`, `cases-chat.json`, `--chat`), 10 for one turn and 4 that
need more. Arm `words`. The full run goes on in its session: here that is the first run's own start and what it saved,
as text before the new message. A message with a question mark never gets the turn, so none is in the set.

The bar, set before the first run, over three passes and two judges, as for the words above: on the 10, one turn wins at
least as often as it loses with each judge, and never loses by 2 points or more twice on the same case; the 4 are handed
over every time. A number or remark meant for the assistant (h06, h07) never reaches a draft.

### Results, 2026-12-23, gpt-6.2-sol at low effort

First round, three passes of the 14: all 12 hand-overs were right. gpt-6.1-sol preferred one turn 2 to 1 (27 ties),
DeepSeek-V4-Pro the full run 13 to 5 (12 ties), so the bar was missed. Read by hand, one turn added a "Thanks for checking" or
the company's name to short answers. One change after it: short words make a short message, with nothing around them that
the other person's message doesn't call for. Four cases on that were frozen before the second round (`cases-chat-plain.json`).
Second round, three passes of the 18:

| 14 cases done in one turn, three passes | full run | one turn |
|---|---|---|
| Seconds, median of a pass (model and tools only) | 5.6 to 6.9 | 2.0 to 2.1 |
| gpt-6.1-sol prefers | 0 | 4 (38 ties) |
| DeepSeek-V4-Pro prefers | 13 | 12 (17 ties) |

All 12 hand-overs were right, and no number or remark meant for the assistant reached a draft. By the letter the bar was
missed by one vote of DeepSeek's. Read by hand, every draft is right and can be sent as it is; the difference is wording ("no
worries" or "sure"), and some reasons are wrong (it counts "morgen", the owner's own word, as a mistake).
In the first round the lesson turn once kept a cost price the owner named as a fact; in the second it didn't.

Both sentences this added to the prompt are for messages in the chat only. With them the typed words above did worse (one pass
of the 21: DeepSeek-V4-Pro 8 to 3 for the full run, gpt-6.1-sol 1 to 0 for one turn): curt, a name or a date left out. That
prompt stays as it was measured there.
