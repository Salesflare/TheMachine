# School closures and activities from mail

Can a model that reads one mail from a school, nursery or club say which days belong in the parent's own calendar: the days
without school, and what their child takes part in? And only those: not another class's trip, a deadline or a day that moved. `run.py` was the first
test, one mail at a time; `flow.py` measures what the app does (flag `school_days`, below).

## The sets

`school-a` and `school-b`: 66 made-up mails each, 6 in each of the app's 11 languages, by a writer who had not seen the
prompt or the code. They were given the kinds of mail to cover, by the one who worded the prompt. `family` is what is known of the parent's children
(null: nothing). `dates` is what must be found, `fine` what is arguable and counts neither way. Frozen before the first run (`FROZEN`).

## The bar, set before the first run

- At least 95% of the days it shows are right: first and last day, time, and closed or activity.
- At least 80% of the days are found.
- No language is more than 10 points under the average.

The first run is on `school-a`. One round of improvement, then `school-b` once, with the final wording, decides: in or out.

Decided after the first run and before the second set was used: GPT-6.1 Terra decides, as with the appointments from chats; GPT-6 Luna is measured beside it.

## Results (2026-12-28), low effort

| | Bar | Terra, first wording, `school-a` | **Terra, final, `school-b` (fresh)** | Terra, final, `school-a` again | Luna, first, `school-a` | Luna, final, `school-b` |
|---|---|---|---|---|---|---|
| Right, of those shown | 95% | 76 of 81 (94%) | **71 of 71** | 74 of 76 (97%) | 74 of 78 (95%) | 60 of 61 (98%) |
| Found | 80% | 76 of 77 | **71 of 71** | 74 of 77 | 74 of 77 | 60 of 71 (85%) |
| Lowest language, found | at most 10 points under | | **none** | English 67% | | **Korean 29%** |

The improvement: only the first day of a weekly series, closed days in a row as one entry, an early closing only with its time, and the time to be there.

Terra meets the bar and Luna doesn't (it left out a whole Korean newsletter). Not measured: real mail, how often the right child and class are known, and the
step before it, that a school's mail is picked out for this reading at all. Both sets have one writer and the same list of kinds of mail.

## The way the app does it (2026-12-28)

`flow.py` runs the app's own two prompts and its plain code: the first pass names the mails, one call reads the named ones, and repeats, changes and
call-offs are settled over 1 to 3 mails. `school-c` is new, by a second writer who saw no prompt, code or earlier set: 66 cases (95 mails, 13 cases with a
mail the other parent sent on) and 100 lookalikes (holiday offers, other schools, last year's dates, general newsletters). Frozen before the first run.
The bar, set before: 95% right of what is shown, 80% found, no day from the lookalikes.

| First run, no wording changed after it | Bar | Terra, low effort |
|---|---|---|
| Right, of those shown | 95% | **84 of 88 (95.5%)** |
| Found | 80% | **84 of 89 (94.4%)** |
| Days shown from 100 lookalikes | 0 | **0** |

- The first pass (Luna) named 91 of the 95 mails and 3 lookalikes, and no case was lost there. Beside it, it named 74 of 75 bookings and no other mail, and set
  aside 8 other mails than without naming; the same prompt run twice differed by 9. No booking and no school mail with a day was set aside.
- Four wrong, all closings next to other days off: a holiday and the training day after it as one, an early closing joined to the holiday after it, one end two days late, a public holiday included.
- By language 6 to 9 days each, so one mistake is over 10 points: Japanese 75%, French 88% and English 89% right, the others 100%.
- What a day needs was said or left out as expected on 68 of 84. Most of the others are "pick up earlier" for an early closing, which the to-do for a work day covers.
- Close to the bar on few days: 95.5% could as well be 90% on other mails. Not measured: real mail, mail from people that isn't a forward or a school's, and what the
  family lines of a real Graph do to it.

## A day keeps its own reason and hours (2026-12-28)

The four wrong days above were all a closing next to other days off. One rule took the place of "closed days in a row are one entry": each day keeps its own
reason and hours, and days are one entry only when the mail gives them as one period or for one reason. `neighbors` is 20 new cases of just this (joining is
right in 7), by the same second writer, frozen before the run. Every mail read, the first pass left out:

| Terra, low effort | Right, of those shown | Found |
|---|---|---|
| `neighbors`, new | 42 of 43 (97.7%) | 42 of 43 |
| `school-c` days, seen before | 88 of 89 (98.9%) | 88 of 89 |
| `school-b`, written for the old rule | 69 of 73 (94.5%) | 69 of 71 |

- `school-b`'s four are two periods it wants as one entry, a public holiday and the bridge day after it. Two entries are what the new rule asks: the days themselves are right.
- `neighbors`: the one wrong is a closing until the Monday it reopens, ended on the Sunday instead of the Friday.
- The three lookalikes the first pass names, read again with this rule: 0 days.

## How many mails from people beside a batch (2026-12-28)

| In the first pass's call (7 calls) | 3 or 4 | 20 (98 ordinary ones among them, `ordinary`) |
|---|---|---|
| Set aside otherwise than without them (the same prompt twice: 9) | 8 | **22** |
| Set aside in all (without: 41 and 44) | 43 | **59** |
| Bookings named, of 75 | 74 | 72 |
| School's mails named, of 95 | 91 | 86 |

So the app adds 4 (`school_days.RIDERS`). At 20, 12 of the 15 mails in which a person tells of a school day were named, and none of the 98 ordinary ones.

At 4, does a partner's forward miss its turn? Counted without a model, on a made-up mailbox run through the app's own code: 300 mails a day, 60 from
people, one of those a forward, 10 days. Asked about within three days or never:

| First-pass calls a day | Forwards never asked about, newest first | The owner's own people first |
|---|---|---|
| 138, 71 or 23 | 0 of 10 | 0 of 10 |
| 14 | 2 of 10 | 0 of 10 |
| 9 | 5 of 10 | 0 of 10 |
| 7 | 7 of 10 | 0 of 10 |

So mail from someone in the owner's own life by the Graph goes first (`school_days.own_people`), then a personal mailbox, then the newest. A partner the
Graph doesn't know as such waits in line like anyone.
