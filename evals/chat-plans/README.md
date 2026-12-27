# Plans agreed in a chat

Can the review that already reads a chat also note down what was agreed in it ("Saturday at 2 at ours"), with the right
day and time, in every language? The field, its rule and what plain code checks are in `machine/meetings/chat_plans.py`
(flag `chat_plans`, off); `run.py` runs the set. Whoever worded the rule hadn't seen the set.

## The held-out set

`held-out/cases.json`: 253 made-up short chats, 23 situations in each of the app's 11 languages, written before any
prompt for it exists and frozen (`FROZEN` has the file's sha256). Each language's chats are from another week, so the
same words mean other dates. `plan` is what must be found: `days` (any of them is right) and `time` (null: none was
said), or null when nothing was agreed. The last message is the new one, the ones before it are what came earlier.

- **12 with a plan (132 chats, 99 of them agreed in the owner's own message):** a playdate, dinner tomorrow, tomorrow
  morning (the words that also mean "morning"), a date over New Year, "tomorrow" said after midnight, next Friday, a day
  without a time, one moved to another day, a group the owner agrees in, a date in digits, a call, half past seven (which
  is "half eight" in German and Dutch).
- **11 without (121 chats):** canceled, only asked, maybe, declined, already past, a joke, someone else's plan, a group
  where the owner said nothing, a habit, a task ("I'll send them tomorrow"), a shop's offer.

"Next Friday" said on a Monday may be either Friday, except in Japanese, Korean and Chinese, whose words mean the week after.
The languages tell the same 23 situations, so a result over all of them is worth less than 253 separate chats.

## The bar, set before the first run

- At least 95% of the plans it notes are right, and at most 2% are on a wrong day.
- At least 80% of the plans are found, and 90% of those agreed in the owner's own message.
- No language is more than 10 points under the average.
- `evals/review-batch` gets no worse than between two identical runs, for at most 3% more input.

One improvement round, then it stops.

## Results (2026-12-27): not kept on GPT-6 Luna

Low effort everywhere. Round 2 is the one improvement: plain code finds the message with the yes by its words, and one sentence
says that a plan for the owner's child or partner counts (written after round 1's misses were read, so not blind to the set).

| | Bar | Luna, round 1 | Luna, round 2 | GPT-6.2 Sol, round 1's rule, only the 132 chats with a plan |
|---|---|---|---|---|
| Right, of those shown | 95% | 122 of 124 (98%) | 127 of 132 (96%) | 131 of 131 |
| On a wrong day | at most 2% | 2 (1.6%) | **4 (3.0%)** | 0 |
| Found | 80% | 122 of 132 (92%) | 127 of 132 (96%) | 131 of 132 |
| Found, the owner's own message | 90% | **89 of 99 (89.9%)** | 94 of 99 (95%) | 98 of 99 |
| Lowest language, under the average | at most 10 points | 9 | **13 (Korean)** | 8 (Italian, one chat) |
| Shown where nothing was agreed | | 0 of 121 | 0 of 121 | not run |
| `evals/review-batch`, right of 60: with the field; two runs without | no worse | 53; 51 and 53 | **48; 51 and 55** | not run |
| The same, usefulness of its to-dos | no worse | 4.42; 4.32 and 4.35 | **3.55; 4.35 and 4.19** | not run |
| Extra input | at most 3% | **3.6% there, 5% on these short chats** | **as round 1, and a sentence more** | not run |

- Luna's wrong days in round 2: "next week's Friday" taken as this Friday in Japanese, Korean and Chinese, and "tomorrow" just
  after midnight in English. The weekday check can't see the first: it is a Friday too.
- Both rounds of `evals/review-batch` together: 101 of 120 with the field, 210 of 240 without. That is within what
  one run differs from the next, so it doesn't prove harm, nor that there is none.
- Sol was asked once, with round 1's rule. How often it shows a plan where none was agreed is not measured.
