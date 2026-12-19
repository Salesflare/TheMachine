# What changed?

Does the weekly What changed? pass ([revisit_mail.py](../../revisit_mail.py)) bring back older matters that new mail
changed, and stay quiet on everything else? `cases.json` is one made-up Machine (work and personal mailboxes, every
domain `.example`) with 20 everyday filler threads, 6 planted matters and 12 traps:

- planted: two buying blockers since shipped, two recommendations that fit a new need, two of the owner's own choices
  whose premise broke (one told to the colleague who now reports the change);
- traps: a gone-quiet contact checking in, a vendor newsletter without list headers, one with them, an anniversary,
  a feature only "explored for next year", a prospect who signed elsewhere for three years, a decision whose premise
  held, a recurring tax deadline, a hiking acquaintance's "thought of you", an appointment reminder, cold sales
  outreach, and a small change that doesn't break a decision.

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

The first version missed the electrician and after-school matters in search (whole words only, so "electrician" never
found "electricians"; the longest words of a message, matched in index order, filled the sample with old mail), lost
a choice told to the same colleague (Connect the dots' rule that two threads need two people), and dropped findings
over the weekly cap for 120 days. Both judges must still agree; most misses now are one judge saying no.
