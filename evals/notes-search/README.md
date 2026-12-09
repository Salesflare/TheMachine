# Notes search in a to-do's run

Does a to-do's run (Do it, prepared ahead) use the owner's notes when one holds what the to-do turns on, without
searching them when nothing does?

## The set

One made-up Machine (`cases.json`): a Work Gmail, a Personal Gmail, a Notion workspace (Work) and an Obsidian vault
(Personal).

- **N1-N3**: the key fact is on a Notion page that was never synced (older than Notion's two-day window), so only a live
  search by title reaches it.
- **N4**: the key fact is on a synced Notion page.
- **N5-N7**: the key fact is in an Obsidian note.
- **C1-C5**: controls, where no note matters.

Each note to-do has one fact the right answer needs. The other notes are noise.

## Arms

Same harness and set; `--root` picks the app's code. Model `gpt-6.2-sol`, effort low.

- **before**: main before the notes rule.
- **notes rule**: the search-once rule, and note-find searching Notion live by title.
- **Notion history**: the notes rule, plus the older Notion pages in as Notion's history keeps them (`--backfill`),
  searchable by meaning.

```
python3 evals/notes-search/run.py --model gpt-6.2-sol --root <checkout> --embeddings <url> [--backfill] --out ARM.json
python3 evals/notes-search/judge.py --model gpt-6.1-sol before.json notes-rule.json notion-history.json
```

## Bar (set before the results)

Keep the notes rule only if, against before:

- the hit rate (note to-dos whose result uses the fact) goes up by at least 2 of 7,
- quality on controls does not drop by more than 0.3,
- note searches on controls stay at most 1 of 5 above before,
- input tokens per run grow by at most 10%.

Keep Notion history only if, against the notes rule, it is better on hit rate, quality or input tokens, and no worse on
any of them (quality within the judge's own spread of 0.4).

## Results (2026-12-09, one run per to-do and arm)

| Arm | Hit rate | Searched on note to-dos | Quality, note to-dos | Quality, controls | Searched on controls | Input tokens per run |
|---|---|---|---|---|---|---|
| before | 4/7 | 3/7 | 3.0 | 3.8 | 2/5 | 56,174 |
| notes rule | 7/7 | 3/7 | 5.0 | 3.8 to 4.0 | 2/5 | 58,953 (+5%) |
| Notion history | 7/7 | 1/7 | 5.0 | 3.8 | 2/5 | 53,799 (-4%; -9% against the notes rule) |

Quality is the judge's mean over two judgings (judge.py, `gpt-6.1-sol`). Each judging gets the whole key note, so a detail
from the note does not count as made up. On the controls it moves by up to 0.4 between judgings of the same result. For
example, one C1 draft scored 3 once and 1 the next time.

Before, N1-N3 searched with note-find, found nothing (the pages were never synced) and asked the owner. With the notes
rule, note-find also listed the pages by title, and each run read its page with `assistant doc --file` and drafted from
it. With Notion history, N1 and N2 had their page in the job message (found by meaning) and N3 found it with one
note-find, so two searches and their reads were no longer needed. N4-N7 had their note in the job message in every
arm. The controls behaved the same way in every arm: C3 and C4 searched, the other three did not.

The notes rule and Notion history both reach the ceiling here, so this set shows Notion history only as cheaper. Its
pages' titles share words with their to-dos, which is what a title search needs. A page whose title doesn't would
favor Notion history further, but that case is not in the set.

The notes rule arm was judged in two rounds: with main, and with all three arms. Its control quality was 3.8 in the
first round and 4.0 in the second, so the table shows both.
