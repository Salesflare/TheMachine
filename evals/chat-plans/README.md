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
