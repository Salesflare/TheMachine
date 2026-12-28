# School closures and activities from mail

Can a model that reads one mail from a school, nursery or club say which days belong in the parent's own calendar: the days
without school, and what their child takes part in? And only those: not another class's trip, a deadline or a day that moved. A test
only (`run.py`); nothing in the app reads these mails this way.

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
