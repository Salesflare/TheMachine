# Describing a Graph list

Does a sentence in the Graph's search ("software founders in Belgium I haven't spoken to since summer") become the
right filters? `cases.json` has a made-up Graph and its sentences in English, Dutch, French and German, with names,
nonsense and orders among them. Each goes through the app's own `graph_describe` with a real small model; `run.py`
compares the filters set, what it says it left out, tokens and time.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/graph-filters/run.py --set cases   # or more, fresh

The prompt was tuned on `cases` and `more`. `fresh` was written after that and first run on a finished prompt.

2026-12-22, gpt-6-luna without thinking, median 560 tokens in and 30 out, 1.3 seconds (slowest 4.4):

| set | right | first run |
| --- | --- | --- |
| cases | 32 of 32 | 23 of 32 |
| more | 20 of 25 | 17 of 25 |
| fresh | 16 of 18 | 16 of 18 |

Answers vary a little between runs: `cases` had 29 to 32 right in the last ones, `fresh` 14 to 16. No name, nonsense
or order did anything but set a filter or nothing. What still goes wrong:

- a condition left out: "clients allemands avec un projet en cours" gives no *customer*, "op naam" no order;
- a word for a job that isn't the one on people's profiles: "Einkaufsleiter" as *purchasing manager*, not *procurement*;
- a kind of company without a clear industry: "small agencies";
- a word that only says what is listed, given as something it can't filter on: "candidats";
- an industry too narrow: *Software Development* where *software* finds more;
- "please write an email to all customers" filters on customers. Nothing is written or sent.
