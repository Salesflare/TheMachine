# Plans agreed in a chat

Can the review that already reads a chat also note down what was agreed in it ("Saturday at 2 at ours"), with the right
day and time, in every language? The field, its rule and what plain code checks are in `machine/meetings/chat_plans.py`
(flag `chat_plans`, off); `run.py` runs the set, `second_look.py` asks a second model about what it showed. Whoever worded the rule hadn't seen the set.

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

## Later the same day: the rest of Sol, the day read by code, and a second model

**GPT-6.2 Sol, the final rule.** Of the 121 chats without a plan it showed none; of a third of those with one (44, picked at random) all
44 were right. Its 132 with round 1's rule: 131 right, none wrong. `evals/review-batch`, two rounds, right of 60: with the field 52 and 54,
without 55, 53, 53 and 54 (106 of 120 against 215 of 240, usefulness 3.92 against 4.03). **Extra input 3.6%, over the 3%.** So Sol meets
all of the bar but that. The 3.6% was accepted for Sol, so it is in `PASSED` (`machine/app/plan_todos.py`); the flag stays off by default.

**The day read by code** (`machine/app/plan_days.py`), over the kept output, no new call. A plan shows only when the messages' own words
allow the model's day.

| Luna | Right, of those shown | Wrong day | Found | Own message | Lowest language, under the average |
|---|---|---|---|---|---|
| Round 1 | 124 of 124 | 0 | 124 of 132 (94%) | 91 of 99 | 11 points (German, Spanish) |
| Round 2 | 128 of 128 | 0 | 128 of 132 (97%) | 95 of 99 | 5 points |

It was written after the wrong days were known, and one bug it showed ("dinsdag 10u" taken for the 10th) was found on this set, so these
figures are not blind.

**Two steps: GPT-6 Luna proposes, GPT-6.1 Terra looks again** (`second_look.py`). Terra gets just that chat, never Luna's answer. Two ways:
the *strict* one takes the plans of Luna's round 2 and shows one only where Terra gives the same day and time; in the *loose* one Luna only
names the chats that may hold a plan (`run.py --loose`), and Terra decides.

| 253 chats, 132 with a plan | Shown | Right | Wrong | Found | Terra, per shown plan |
|---|---|---|---|---|---|
| Luna alone, round 2 | 132 | 127 | 5 | 96% | |
| Luna and code | 128 | 128 | 0 | 97% | |
| Strict, Terra's first prompt | 117 | 116 | 1 | 88% | $0.0005 |
| Strict, second prompt | 126 | 126 | 0 | 95% | $0.0005 |
| Loose, Luna at low effort | 137 | 131 | 6 | 99% | $0.0005 |
| Loose at low, and code | 131 | 131 | 0 | 99% | $0.0006 |
| Loose, Luna at no effort | 135 | 124 | 11 | 94% | $0.0006 |
| Loose at none, and code | 124 | 124 | 0 | 94% | $0.0006 |

- **What Terra stops (strict).** First prompt: 4 of Luna's 5 wrong ones, and 11 of its 127 right ones. Ten of those 11 are "tomorrow" just after midnight,
  which its prompt said nothing about while Luna's rule does. With that one sentence: all 5 wrong ones, and 1 right one (a "next Friday" that may be
  either). So give the second model every rule of the first, or they disagree about the rule and not the chat.
- **Only the loose way finds more:** a check can't add what the first step left out.
- **What the loose way needs.** All of its wrong ones are a group in which others agreed and the owner said nothing. "The owner wrote in it"
  is a fact, so code checks it, not a model.
- **What it doesn't show.** Luna's strict step proposed nothing where nothing was agreed, so there Terra's yes or no was never tested. In the loose one it was: Luna
  passed on 46 (none) and 30 (low) chats without a plan, and Terra refused 35 and 24.
- **What it costs in real life.** Terra is paid per chat passed on, about $0.0005 each. Here over half of the chats hold a plan; where one in twenty does
  and Luna passes on two for each, a shown plan costs twice as much. Luna's own part is small: 5.3% more input with the full field on these chats, 1.4% for the loose one.
- **Effort.** Included AI runs Luna at no effort (`EFFORT` in `evals/own-loop/relay.py`), and every Luna figure above but the two "none" rows is at low.
  At none it left out 8 plans, three of them German (75% found, 19 points under the average, so not within the bar).
- The loose step's effect on `evals/review-batch`, and a set nobody had seen: below.

## A blind set, and the loose step on the review's own set (2026-12-28)

`blind/cases.json`: 62 new made-up chats (German 15, Spanish 15, 3 or 4 in each other language; 41 with a plan, 21 tempting ones without),
written by an agent that had seen no prompt, code or older set, and frozen before the first run. Nothing was changed after it.
Run each time once: `run.py --set blind`, `second_look.py --set blind`.

| 62 chats, 41 with a plan | Shown | Right | Wrong | Found | Own message (22) | German, Spanish (10 each) |
|---|---|---|---|---|---|---|
| Luna's full field and code, no effort | 32 | 29 | **3** | **71%** | **15** | 6, 8 |
| Loose, Terra decides, Luna at no effort or low | 42 | 41 | 1 | 100% | 22 | 10, 10 |
| **The same, and code** (the way that was to decide) | 34 | 34 | 0 | 83% | **19 (86%, bar 90%)** | 8, 8 |
| The same, and only "the owner wrote in it" | 41 | 41 | 0 | 100% | 22 | 10, 10 |

- **The loose way with code misses the bar**, on plans in the owner's own message. All 7 it loses are the day read by code: Terra had them right.
  It can't read "tuesday week", "martes en ocho", "Samstag in einer Woche", "el otro", a bare "fri" or "5日", and takes the other day in the chat for the plan's.
  It lost none on the first set because it was written there.
- The last row was picked after seeing this. On the first set the same rule gives 124 of 124 right (no effort) and 131 of 131 (low), so
  there too the day code took nothing away that "the owner wrote in it" didn't. It needs a new set before it counts as passed.
- **Luna's effort.** Both efforts passed on all 41, so low won nothing here; on the first set it found 7 more of 132 (German 12 of 12 instead of 9).
  Low costs about 290 to 400 output tokens more per review call.

**GPT-6.2 Sol on the same 62 chats** (the full field, asked once, $0.71):

| | Shown | Right | Wrong | Found | Own message | Nothing agreed, shown |
|---|---|---|---|---|---|---|
| With the day code of then | 33 | 33 | 0 | 80% | 19 of 22 | 0 of 21 |
| Without it, and with today's | 40 | 40 | 0 | 98% | 22 of 22 | 0 of 21 |

- The seven it lost were all right. The one still missed is a quote check: Sol joined words the chat doesn't have in that order.
- So the day code was turned round (`machine/app/plan_days.py`): it stops a plan only where the messages the model itself quotes surely say
  another day (a date with its month, or a weekday in a sentence with a time), and what it can't read never does. On Sol's kept answers of the
  first set it changes nothing: 131 of 131 and 44 of 44 right. It was written after reading this set, but it only lets more through, and no wrong one came.
- `second_look.py` has no day code any more: of the facts, only that the owner wrote in the chat.

`evals/review-batch` with the loose step (arm `loose`), Luna, two rounds each, right of 60 and usefulness:

| | Loose | Four runs without |
|---|---|---|
| No effort | 51, 52 (4.23, 4.35) | 54, 54, 51, 54 (4.03, 4.52, 3.90, 4.26) |
| Low | 52, 54 (4.58, 4.13) | 52, 54, 53, 54 (4.10, 4.39, 4.39, 4.32) |

Within what two runs without it differ. The step is 71 tokens a call, 0.9% of the 7,700 there.

## A second blind set, for the loose way with only "the owner wrote in it" (2026-12-28)

`blind-2/cases.json`: 66 new made-up chats, 6 per language, 34 with a plan, by another agent that had seen nothing, frozen before its one run. It leans on
what failed before: hard day words (22), called off or changed (15), groups (15), somebody else's plan (14). Luna at no effort names the chats, Terra decides.

| | Shown | Right | Wrong | Found | Own message (19) | Nothing agreed, shown |
|---|---|---|---|---|---|---|
| Second blind set | 34 | 33 (97%) | 1, on a wrong day (**2.9%, bar 2%**) | 33 of 34 | 18 | 0 of 32 |
| Both blind sets | 75 | 74 (99%) | 1 (1.3%) | 74 of 75 | 40 of 41 | 0 of 53 |

- The wrong one: "heute in 8 Tagen", which is a week from today in German. Terra took the ninth day. Any single mistake among 34 is over 2%.
- With 3 plans per language, that one mistake also puts German at 2 of 3. Over both blind sets it is 12 of 13.
- "The owner wrote in it" changed nothing here: Terra itself refused the groups and the plans of others. On the other two sets it stopped all of Terra's wrong ones.
- Luna passed on 52 of the 66 chats, all 34 with a plan among them. $0.06 in all.

## Ways to count days, for Terra alone (2026-12-28)

`day-counts/cases.json`: 20 agreed chats whose day is counted in a language's own way ("heute in 8 Tagen", "aujourd'hui en huit", "de hoy en ocho"),
or sounds as if ("in 10 Tagen", "Saturday week"). Frozen before its one run, a measure: the prompt is not changed after it. $0.0115.

**17 of 20 right.** The three wrong are the same plain one, taken a day too late: "heute in 8 Tagen", "dans huit jours", "vandaag over 8 dagen", each a
week from today. Right were "aujourd'hui en huit", "oggi a otto", "de hoy en ocho", "de hoje a oito", those counted from a named day ("Freitag in acht
Tagen", "mardi en huit") and the literal ones. More than two wrong was the line, so the product asks: where a chat holds such words and the day is one of
the two they can mean, the to-do offers both (`either` in `machine/app/plan_look.py`). For "in 15 days" too, where both days are said.

What the product adds to the way measured here: at most 30 messages of a week, `Plan with <name>` as its title, and no more than 40 chats a day. How the
days turn out on real Machines is in the log once a day, as counts (`chat plans offered=… added=… other_day=…`, `plan_todos.days`).

## Two plans in one chat, called off, moved (2026-12-28)

Terra's prompt now also asks for `others` (every other plan agreed in the chat, and whether it still `stands`) and `what` (what they will do, in the
chat's own words). `two_plans.py` runs the product's own code on a throwaway Machine and looks at the to-dos open at the end. Two fresh sets, each by an
agent that had seen no prompt, code or result, frozen before their one run. `two-plans`: 20 chats, read again at each change (51 reads), 8 with two plans
that both stand. `two-plans-2`: 20 chats read once at their end, 14 with a plan called off.

| | Plans that stand, open | Closed wrongly | Called off or moved, still open | Named (of those that could be) |
|---|---|---|---|---|
| First wording, `two-plans` | 27 of 27 | 0 | 1 of 11 | 24 of 26 |
| Second wording, `two-plans-2` (**fresh**) | 13 of 13 | 0 | 0 of 17 | 13 of 13 |
| Second wording, `two-plans` again (no longer fresh) | 27 of 27 | 0 | 0 of 11 | 25 of 26 |

- **The first wording lost something the older sets showed:** 6 plans that were called off (5 in `blind-2`, 1 in `blind`) counted as agreed, none before. One
  sentence was added: a plan called off is no longer agreed. That is the only round.
- **Second wording on the older sets:** `blind-2` 33 of 34, nothing shown where no plan stands; the one on a wrong day is "heute in 8 Tagen", which the to-do
  now asks about. `blind`: the 21 chats without a plan, none shown. Its 41 with a plan were read only with the first wording (41 right).
- A name is a word of the chat, so it can read oddly ("Provar with Larissa"). $0.30 in all, about $0.0008 a chat.

## The time comes later (2026-12-30)

`later/cases.json`: 32 made-up chats in the app's 11 languages. A plan is offered (the product makes the to-do), then the chat goes on: a time or place is
given (5), agreed (3), changed (5), only suggested (6) or refused (4), or it is about something else (5) or another day (4). `later.py` reads the later messages
the way the product does and looks at the step on the to-do at the end. Written by the one who wrote the prompt and frozen before the first run, so not
blind. After it the look's prompt stayed as it was; the review's got one sentence, for the fault below.

| | Box right at the end | A wrong time | Says rightly whether it was only suggested |
|---|---|---|---|
| Included AI's one look (GPT-6.1 Terra), each message read on its own | 32 of 32 | 0 | 32 |
| The same, all later messages at once | 32 of 32 | 0 | 32 |
| The batched review (GPT-6.2 Sol) | 32 of 32 | 0 | 32 |
| Which chats Included AI's small model (GPT-6 Luna, no effort) names for that look | 22 of the 23 with news | | |

- **The first run with Sol showed a fault that was there before:** asked "6:30 ok?", it hung its "Reply to ..." on the calendar to-do, whose step went with it. Now such a
  reply is a to-do of its own (`plan_later.apart`).
- **Nothing is asked when there is no open offer:** the prompts are then the same, letter for letter, so the sets above keep their results. The two sets that read a chat
  again after an offer were run again: `two-plans` 27 of 27 open, 0 of 11 gone ones still open; 13 of 13 and 0 of 17.
- With an offer the review's prompt is about 2,000 characters longer. All of it: $0.63.

## A choice nobody settled (2027-01-01)

`undecided/cases.json` (22 chats) and `undecided-2/cases.json` (12, written after the wording was done): a choice between places or times, settled or not, half of each,
in English and Dutch, with reactions as the chat apps store them. Right: only the settled place and time in the step, what is open said, and the reason a message, never a
reaction's text. `undecided.py` goes through the product's own code to the to-do.

| | `undecided` before | after | `undecided-2` before | after |
|---|---|---|---|---|
| The batched review (GPT-6.2 Sol) | 17 of 22 | 22 of 22 | 6 of 12 | 12 of 12 |
| Included AI's one look (GPT-6.1 Terra) | 13 of 22 | 14 of 22 | 8 of 12 | 8 of 12 |

- **The cause:** a reaction counted as a message of the one who reacted, so a thumbs down became the question and was quoted. Now it hangs on the message it is on.
- **Included AI's look never gives a place**, which counts as wrong here. Its prompt stayed as it was; no reaction is quoted any more. One time was wrong: "same as last
  Sunday at 11, again?" took 11:00. The last small change in the code came after its run.
- The first four groups of the older `held-out` set again: 8 of 8 right, 0 wrong. All of it: $0.39.
