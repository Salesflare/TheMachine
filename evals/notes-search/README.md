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

Same harness and set; `--root` picks the app's code: main, or this branch. Model `gpt-6.2-sol`, effort low.

```
python3 evals/notes-search/run.py --model gpt-6.2-sol --root <main checkout> --embeddings <url> --out main.json
python3 evals/notes-search/run.py --model gpt-6.2-sol --embeddings <url> --out branch.json
python3 evals/notes-search/judge.py --model gpt-6.1-sol main.json branch.json
```

## Bar (set before the results)

Keep the change only if, against main:

- the hit rate (note to-dos whose result uses the fact) goes up by at least 2 of 7,
- quality on controls does not drop by more than 0.3,
- note searches on controls stay at most 1 of 5 above main,
- input tokens per run grow by at most 10%.

## Results (2026-12-09, one run per to-do and arm)

| Arm | Hit rate | Searched on note to-dos | Quality, note to-dos | Quality, controls | Searched on controls | Input tokens per run |
|---|---|---|---|---|---|---|
| main | 4/7 | 3/7 | 3.0 | 3.8 | 2/5 | 56,174 |
| branch | 7/7 | 3/7 | 5.0 | 3.8 | 2/5 | 58,953 (+5%) |

Quality is the judge's mean over two judgings (judge.py, `gpt-6.1-sol`). Each judging gets the whole key note, so a detail
from the note does not count as made up. On the controls it moves by up to 0.4 between judgings of the same result. For
example, one C1 draft scored 3 once and 1 the next time.

On main, N1-N3 searched with note-find, found nothing (the pages were never synced) and asked the owner. On the branch,
note-find also listed the pages by title, and each run read its page with `assistant doc --file` and drafted from it.
N4-N7 had their note in the job message on both arms. The controls behaved the same way on both arms: C3 and C4
searched, the other three did not.
