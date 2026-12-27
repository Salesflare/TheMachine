# What changed?

Does the weekly What changed? pass ([machine/routines/what_changed.py](../../what_changed.py)) bring back older matters that new
messages changed, on any channel, and stay quiet on everything else? `cases.json` is one made-up Machine (work and
personal mailboxes, a work Slack and a personal WhatsApp, every domain `.example`) with everyday filler threads, 9
planted matters and 14 traps:

- planted: two buying blockers since shipped, two recommendations that fit a new need, two of the owner's own choices
  whose premise broke (one told to the colleague who now reports the change); three more across channels: an email
  blocker shipped as told in Slack, a WhatsApp recommendation that fits a new email need, and the owner's own WhatsApp
  choice that a new email breaks;
- traps: a gone-quiet contact checking in, a vendor newsletter without list headers, one with them, an anniversary,
  a feature only "explored for next year", a prospect who signed elsewhere for three years, a decision whose premise
  held, a recurring tax deadline, a hiking acquaintance's "thought of you", an appointment reminder, cold sales
  outreach, a small change that doesn't break a decision, a friend's WhatsApp check-in, and Slack speculation about a
  feature an email asked for.

Each run loads the mail into a fresh store (older mail as history, the past week live), runs the pass as it ships,
dismisses every to-do it made, adds two more updates on the same matters and runs again a week later. Graded in code:
a to-do matches when it cites both messages of a planted matter.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/historical-revisit/run.py --model gpt-6-luna --runs 2

## Result (2026-12-19, gpt-6-luna, low effort)

| | runs | found in week 1 | found by week 2 | traps or false | back after dismissal | tokens in / out per pass |
|---|---|---|---|---|---|---|
| main | | 0 (no such pass) | 0 | 0 | | 0 |
| first version | 2 | 2 of 6 each | 2 of 6 each | 0 | 0 | 5,000 / 2,700 |
| this version | 4 | 4 of 6 each (the weekly cap) | 19 of 24 (79%) | 0 of 48 traps | 0 | 6,300 / 3,600 |
| plain "X now says Y; their March email said Z" why | 2 | 4 of 6 each | 9 of 12 | 0 of 24 traps | 0 | 6,600 / 3,700 |

Every channel (2026-12-20, same model; 9 planted matters, 3 of them across channels, and 14 traps):

| | runs | found in week 1 | found by week 2 | of them across channels | traps or false | tokens in / out per pass |
|---|---|---|---|---|---|---|
| every channel, best pairs first | 4 | 4, 3, 4, 4 | 21 of 36 (the 6 mail matters: 14 of 24) | 6 of 12 | 0 of 56 traps | 13,100 / 6,000 |
| this version: channel pairs take turns, no program mail, no owner template | 4 | 4 of 9 each (the weekly cap) | 30 of 36 (83%; the 6 mail matters: 19 of 24) | 11 of 12 | 0 of 56 traps | 13,000 / 6,600 |

Best pairs first let long mail fill every judging slot: a chat message shares fewer words with anything. On a real
Machine the sample was all receipts, notices and the owner's own repeated template; taking turns by channel pair and
leaving out what a program sent brought chats to the judges without losing any mail matter.

Busy weeks (2026-12-27, plain code, no model): at most 16 pairs a side are judged, however many are found. Three more
made-up owners' weeks, in English, Dutch and French, with ordinary mail and chats written by a model around the planted
matters, 150 to 224 messages compared a week. How many planted matters get one of the 16:

| | planted | search finds | turns by channel pair | rare shared words, every message's best pair first |
|---|---|---|---|---|
| software company (this case) | 9 | 9 | 6 to 7 | 9 |
| architect, Dutch and English | 18 | 14 | 11 to 13 | 13 |
| vet, French and English (not seen when the order was chosen) | 18 | 14 | 4 to 6 | 10 to 12 |

Chats keep their place without turns: of the 20 planted matters with a chat in them, turns got 13 to 15 a week judged, this
order 13 to 14. Twice the pairs found nothing more with this order. A proposal the judges call useful (value 2)
now counts too, at most two a week: over six weeks with 65 planted matters 28 right instead of 25, none wrong.

Weeks with nothing planted are the harder test. This order brings closer matches to the judges, and in 127 pairs of
four such weeks they made 3 to-dos, two of them for a message that already asked for the same thing by itself (a demo, a
bank statement). The turn now says that the older message must change what the owner does: 0 to-dos in those two weeks,
and 0 in 96 pairs of three weeks not seen before. Over four small weeks (28 to 54 messages compared, 32 planted
matters) it finds 11 with and without that rule.

A pair the two judges disagree on now gets a third look, on its own. In the same four small weeks: 13 found instead of 11
with gpt-6-luna, 14 with gpt-6.1-terra; none wrong with either, in those or in the 96 pairs (one disagreement there,
refused by both). Shown 27 lookalikes one by one (24 traps and the 3 wrong to-dos), both models refused all. Terra as a
check on every finding dropped 3 right ones and found 11, so the third look stays with the model that judges.

The first version missed the electrician and after-school matters in search (whole words only, so "electrician" never
found "electricians"; the longest words of a message, matched in index order, filled the sample with old mail), lost
a choice told to the same colleague (Connect the dots' rule that two threads need two people), and dropped findings
over the weekly cap for 120 days. Most misses were one judge saying no.
