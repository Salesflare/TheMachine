# attachment-passages

Does the part of an email's file that answers a to-do reach the model, with the file, where in it and which email,
without a model call while reading and in less room than opening the file?

## The set

`corpus.py` builds 18 made-up emails the same way every time: 6 with a file that holds facts (two PDFs, two Word
files, a workbook of 300 rows, a deck of 20 slides), 2 forwards of those files (the same file in a second email) and
10 with Word files of filler. The filler shares the questions' words, so a part that only repeats them competes with
the one that answers. 16 questions, each a to-do title that needs one fact in one file: every third is the dev split
(6), the rest held out (10). The emails' own text never names a fact.

## The arms

The three shipped paths a model reads from, on the same store:

- prep: `attachment_passages.prep_lines`, the files block of a to-do's preparation.
- ask: Ask's `documents` block (`ask_memory.documents`).
- ai: the `files` of a connected AI's `search_messages` (Work, Messages on).

Before: the files not read, as main has them (a model reaches a file only by opening one email's file by name).
After: once the background steps (`attachment_passages.step`) have read them. Scored per question: the answer in
what the model gets, the email it came with named, the file and place named (page, heading, cell range or slide),
and its size (tokens: characters / 4), next to what opening the whole file costs.

Reading: time per MB for each format, and for larger files (a 40,000-row workbook, a 150-page PDF and deck, a long
Word file) the time and peak memory of one file, the caps stopping the reader early.

## Run

    python3 evals/attachment-passages/run.py --split heldout

## The bar

The answer reachable far more often than before, the email always named, in a few hundred tokens instead of the
thousands a whole file costs; a file read in well under a second per MB, no model call.

## Result

Held-out, 10 questions, no model call, 0 tokens spent reading:

| Path | Answer (before / after) | Email named | File and place named | Tokens (after) |
|---|---|---|---|---|
| prep | 0 / 8 | 10 | 9 | 304 |
| ask | 0 / 7 | 10 | 9 | 244 |
| ai | 0 / 7 | 10 | 9 | 434 |

Opening the whole file instead: about 5,000 tokens. Where the answer is missed, the right file and section are named
but the excerpt shows a filler paragraph of the same words; the model can open that part's file (`mail_attachment`).
The two forwards were not downloaded again (16 files read for 18 emails).

Reading, the reader alone: larger files 0.3 to 1.6 s per MB (a 1.6 MB workbook in 0.5 s, peak 23 MB; a 150-page PDF
in 0.25 s). The whole background run on the small set (store writes included) took 0.8 s in 6 steps.
