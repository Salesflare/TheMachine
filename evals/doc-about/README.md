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

## More signs

`placed.py` measures each further sign by itself and together; `--signs app` is what the app does (`machine/graph/doc_meaning.py`, `decide`). Two
more sets were written by hand, each committed before it was scored: `fresh.jsonl` (117 documents, 90 links) and, after the rule was fixed on it,
`last.jsonl` (69 documents, 45 links). They have documents that name nobody, family and colleagues who are on everything, attendance lists,
meetings about many things, notes about a person, projects with the same people (in `last` at the same time), folders, linked notes, numbered
titles, days, and in `last` a project of 300 messages, which are put together from 40 sentences. One author wrote the documents, the messages and
the rules, so these sets say what a rule does, not how a real vault scores.

- **Two or more people of one project named, and nobody else**: 6 more right in `held`, none wrong. The most useful one.
- **A folder, a link or a numbered title shared with a document that is on a project for sure**: 5 more in `fresh`, none wrong.
- **The project's days**: finds nothing by itself; it keeps projects with the same people apart.
- **A note about a person is theirs**: takes away both wrong links in `held`, and 5 right ones in `tune` and `work`.
- **Large and small projects compared as if each had 15 messages**: before this, `last` had 5 wrong links, all on the project of 300. Found on
  `last` after it was scored, as was the rule for a title that names a person: so `last` is no unseen set for these two.
- Left out: a document in passages (fewer found, more wrong), one person named with less nearness (1 more right, 3 wrong), nobody named at
  all (2 right in `fresh`, 1 wrong in `held`), and the only person or organization a document names (organizations found in `held` from 59%
  to 94%, but 18 recipes and travel notes with a side remark too).

- **Only a set's own projects** (`--alone`, as a person has only their own): with fewer projects to be further from, `fresh` and `last` had 4
  wrong links of 56. Since then a document near a project may name nobody from outside it, or must be at 0.48, and the project of the
  document beside it must be the nearest of all, at 0.37. That took away all 4, and 1 right one.

`fresh` and `last` have both been looked at while the rules changed. A set written by somebody else, who hadn't read the rules, was scored
once, after the rule was fixed (2026-12-27, `placed.py FOLDER --set FILE.json --signs app`: one file with its own `records`, `messages` and
`documents`): **43 links by meaning, 43 right** (at least 91.8%), and none on its 67 documents that belong nowhere. It found 44 of the 99
project links: 1 of 36 documents that name nobody on the project, 27 of 43 that name one person and 16 of 20 that name more. Not tested
there: documents beside each other, and many documents that name a project's people but are about something else. Loosening the rule needs a new
such set.

Links right and found, with only a set's own projects:

| Set | Right, rules | App now | Found, rules | App now | Projects found |
| --- | --- | --- | --- | --- | --- |
| tune | 45 of 46 | 50 of 51 | 80% | 89% | 90% |
| held | 120 of 121 | 138 of 139 | 71% | 82% | 87% |
| fresh | 23 of 25 | 55 of 57 | 26% | 61% | 63% |
| last | 8 of 8 | 26 of 26 | 18% | 58% | 54% |

What still counts as wrong was put there by the rules (names), not by meaning.
