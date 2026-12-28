# What a prepared to-do is told about calendars and WhatsApp

Two texts, each in its old and new words, on the same run: the job message `App.preparation_step` builds, PREPARATION.md and the
`assistant_signals` tool in a loop (evals/one-turn and evals/preparation-inline have the parts). Everything is made up, nothing is sent.

- **calendar** (7 cases): a to-do prepared ahead whose last step is an event of the owner's own. The old text sent everything but a message
  and a merge to a browser step (`kind:finish`), while the same message says the owner's calendars are changed with `kind:calendar`.
- **other** (3): the last step is a reply or a page to submit, with a date in it. An event must not take its place.
- **whatsapp** (6): a reply on WhatsApp. The old note called the source "read-only", which can read as "can't reply here".

`run.py count` marks a run right by rule: the steps on the to-do against the case's `steps` (kind, operation, day and time). `judge` compares
the drafts blind.

## The bar, set before the first run

Three runs of each case per text and model: GPT-6.2 Sol at low effort, and GPT-6 Luna without reasoning (Included AI).

1. calendar: the new text is right at least as often as the old one, on each model.
2. other and whatsapp: the new text is right at most one run less often than the old one, on each model, and the blind judge doesn't prefer
   the old text by more than two pairs.

A text that misses its part stays as it was. The two are decided apart: calendar by 1 and the other cases, WhatsApp by its own cases.

## Results (2026-12-28)

Right by rule, three runs of each case:

| Text, model | calendar | other | whatsapp |
|---|---|---|---|
| old, Sol | 21 of 21 | 8 of 9 | 18 of 18 |
| new, Sol | 21 of 21 | 8 of 9 | 18 of 18 |
| old, Luna | 18 of 21 | 8 of 9 | 18 of 18 |
| new, Luna | 21 of 21 | 8 of 9 | 18 of 18 |

Blind judge (GPT-6.1 Terra), pairs for new, old and equal: calendar 12, 7 and 23; other 5, 2 and 11; whatsapp 6, 3 and 27. Both texts pass and stay.
They change little: in no run did the old text send a calendar change to the browser.

- The Luna rows are its second round. In the first, both texts lost runs to a fault in the app (calendar: old 16, new 9 of 21): Luna named the
  calendar by the owner's address, which stands beside its id in the prompt, and the save looked for it among the calendars that aren't
  connected. The app now knows a connected calendar by its address or name too. The texts and cases stayed the same.
- `run.py` counted a draft for a mailbox as wrong at first (the cases say `gmail`, the app keeps `email`). Corrected after the first round, for
  both texts alike.
