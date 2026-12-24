# What a document is about

Whether the rules in `machine/graph/about_rules.py` put a document on the right person's, organization's or project's page. A
wrong document is worse than a missing one, so precision comes first. No real document is here: people, companies and texts are made up.

- `corpus.py`: 57 short documents written by hand, half of them kept apart (`held`).
- `tune.jsonl` (88) and `held.jsonl` (264): messy notes in English, Dutch, French and German (daily notes, minutes, half sentences,
  templates, exported web pages, two people with one name), written by `make_set.py` with gpt-6.1-terra. What each is about was fixed
  before it was written; a second, blind reading marks where it disagrees (`audit`). Those were settled by hand before scoring:
  the first label stands, and a link only the second reader made, or to the document's person's own organization, counts neither
  for nor against.
- The rules were written on `corpus.py` and `tune.jsonl`, committed, and only then `held.jsonl` was made and scored, once.

    python3 evals/doc-about/run.py --set held

Result, 2026-12-24 (rules):

| Set | Documents | Right of the links made | At least (95%) | Found |
| --- | --- | --- | --- | --- |
| tune | 88 | 45 of 46, 97.8% | 88.7% | 45 of 56, 80% |
| held | 264 | 120 of 122, 98.4% | 94.2% | 120 of 168, 71% |

None went to the wrong one of two people with the same name. Missed: every project a text describes without naming it, and
organizations named once in a text about their work.

A second round, the same day: a note about a project's work kept landing on the person who does that work (both wrong links
in `held`). `work.jsonl` (102 notes about six projects and the people doing them, `make_set.py --world work`) was made for it, one rule
was added, and only then `check.jsonl` (102 about others) was made and scored, once:

| Set | Right of the links made, before | After | Found, before and after |
| --- | --- | --- | --- |
| work | 97 of 127, 76.4% | 97 of 104, 93.3% | 97 of 102 |
| check | 99 of 129, 76.7% | 99 of 100, 99.0% (at least 94.6%) | 99 of 102 |

These sets are nothing but such notes, so the numbers say what the rule does, not how often it goes wrong in a real vault.
On `corpus.py`, `tune` and `held` it loses nothing.

With a model (`ask_model.py`, gpt-6-luna, eight documents a question), on the same 264: alone 154 of 198 right (77.8%); beside the
rules it adds 46 right and 44 wrong links, so found goes from 71% to 99% and precision from 98.4% to 78.3%. 310,000 tokens in and
63,000 out for 1,000 documents (about $0.06). Not used in the app.
