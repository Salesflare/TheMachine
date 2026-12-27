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

## By meaning, without a model that costs money

`by_meaning.py`, 2026-12-27: can what a Machine has already (the vectors of search by meaning, and the messages on its projects) find the
projects a text describes without naming them? A document goes on a project when the rules found no project and nothing in its title or
folder, somebody of the project is in it by first name, its three nearest messages of the project are at 0.42 or closer on average, and
that is 0.04 closer than any other project. The model is the free one search by meaning brings, on the computer itself.

The documents had no messages beside them, so `project_messages.py` has some for 32 projects (22 of these sets, 10 others), written by hand.
The missed documents of `tune` had been read before that, so its score is too good; no text of `held` or `check` had. The rule was fixed on
`tune` and `work` and committed, and then `held` and `check` were scored, once:

| Set | Right, rules | With meaning | Found, rules | With meaning |
| --- | --- | --- | --- | --- |
| tune | 45 of 46, 97.8% | 52 of 53, 98.1% | 80.4% | 92.9% |
| held | 120 of 121, 99.2% | 133 of 136, 97.8% (at least 93.7%) | 71.4% | 79.2% |
| check | 99 of 100, 99.0% | the same | 97.1% | the same |

Of the 15 links it added in `held`, 13 were right. Both wrong ones put a note about a person on a project of theirs. It is built, off by
default (`docs_by_meaning`, `machine/graph/doc_meaning.py`): there only on the document's own side (Work or Personal), and never one the owner
took off.

Not tested, as the sets have nothing of it: dates, notes in the same folder, notes that link each other, projects much like each other with
the same people, and projects with hundreds of messages, which have more chances of three near ones.

What it would cost, measured with vectors only (Python, on a desktop): 22 MB and 0.2 s a document for every 20,000 messages on projects.
With 15,000 notes that is some 50 minutes of computing once, and then 0.2 s for a new or changed one.

In `held`, 6 of the 9 unnamed documents it still missed name two or three people of the right project, the other 3 its only one. Two people of
one project may say more than the vectors do; that was seen after the score, and these documents were written with at least two in each where
a project has them, so it needs new documents to test.

`fresh.jsonl` (117 documents, 90 links: 68 projects, 14 people, 8 organizations; its records in `fresh_world.json`, its projects' messages with
their days in `fresh_messages.py`) has what the other sets lack: documents that name nobody or one person, family and colleagues who are on
everything, attendance lists, notes about a person, two pairs of projects with the same people (`look-alike projects`), and documents only their
day, folder, links, title pattern or the message they came with can place (`day`, `folder`, `links`, `came`). Written by hand and committed before
any of it was scored. It isn't independent: one author wrote the documents, the messages and the rules, after seeing why `held` missed what it
missed. It has no project with hundreds of messages.
