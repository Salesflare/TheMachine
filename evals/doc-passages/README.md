# doc-passages

Does a to-do's preparation get the part of a document that answers it, in the same room or less?

## The set

`corpus.py` builds 19 made-up documents the same way every time: 8 long docs with headings (about 45,000 characters
each, so past the 20,000 a document's event keeps; Google Docs, a Notion page and an Obsidian note), 4 PDFs of 20 pages,
3 sheets of 300 rows, and 4 short notes. Each holds facts at a known place (a section, a page or a row) among filler
that shares the questions' common words, as other parts and other documents do. 48 questions, each a to-do title that
needs one fact: every third is the dev split (16, used while building), the rest held out (32).

## The arms

Both build the notes block of a preparation in its room (`obsidian.PREP_NOTES_CHARS`, at most `PREP_NOTES` lines),
from the query a to-do makes (`related_query`):

- current: `note_lines` as it is: the documents App.related finds (words, or words and meaning fused with
  embeddings on), each line the start of its text (`PREP_NOTE_CHARS`).
- passages: `passages.search`, at most two parts a document, each line the part around the asked words
  (`passages.excerpt`) with where it is (`passages.where`). With embeddings on, the same documents' closeness lifts
  their parts (`near`).

No model call: the measure is what the model would be given. Scored per question: the answer in the block, the
right document among the first lines, the place named (the part with the answer says its section, page or a range
holding its row), the block's size (tokens: characters / 4) and the search's time.

## Run

    python3 evals/doc-passages/run.py --split heldout
    python3 evals/doc-passages/run.py --split heldout --embeddings http://127.0.0.1:8792

The second needs a local embedding server (llama-server with embeddinggemma-300m, as a Machine runs it).

## The bar

The answer in the block far more often than now, the right document as often or more, and a block no larger than
now, without embeddings. Embeddings may lift it further but are never needed.

## The shipped paths

`--wired` also runs what ships, on the same questions, with each kind in its own Work connection:

- prep: `App.note_lines` for a to-do with the question as its title (the whole notes block, its rule included).
- ask: Ask's `documents` block (`ask_memory.documents`, inside `MEMORY_CHARS`). Before it, Ask read no document.
- ai: a connected AI's `search_notes` with Messages on, Work. Before it, only Obsidian notes.

Held-out, 32 questions, no model call:

| Path | Answer in what the model gets (before / after) | Right doc in first 4 | Tokens (before / after) | Median ms, no embeddings / with |
|---|---|---|---|---|
| prep | 0% / 78% | 66% / 88% | 625 / 635 | 240 / 255 |
| ask | 0% / 75% | 0% / 84% | 0 / 241 | 45 / 31 |
| ai | 0% / 84% | 0% / 91% | 0 / 1307 | 62 / 42 |

The same with embeddings on, apart from time: meaning lifts nothing the words miss here.

    python3 evals/doc-passages/run.py --split heldout --wired [--embeddings http://127.0.0.1:8792]

