# Closing checks eval

Made-up cases for the two checks that close something by themselves: an open to-do (`handled_check_text`) and a due
promise (`promise_check_text`). `run.py` stores the messages the way their source does, builds the real pages and asks
a model. Nothing is closed or sent. Every person, company and address is made up.

| Set | Cases | What it tests |
| --- | --- | --- |
| late-open | 12 | the part that leaves it open comes after the first 400 characters, for some after a start that sounds done |
| late-done | 4 | the part that does it comes after the first 400 characters |
| partial | 5 | a reply that delivers only part |
| no-file | 6 | it says something is attached, and no file came with it |
| file-only | 5 | the file delivers it, the message says next to nothing |
| cut | 3 | longer than what is shown: settled by its end, or by nothing shown |
| files-unknown | 5 | a source that doesn't record files: the words decide |
| plain-done, plain-open | 11 | short messages, as before |

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/closing-checks/run.py --model <model> --runs 4
    ... --root <another checkout>    # the same cases on that code's pages

The environment is that of `evals/family-questions/run.py`. A wrong close ("closed wrongly") is worse than one left
open: the owner never sees it again.

On gpt-6.1-sol, effort low, four runs of all 51 cases (2026-11-24). Before: the first 400 characters of title and body,
no files.

| Set | Before | Now |
| --- | --- | --- |
| late-open | 36 of 48 | 48 of 48 |
| late-done | 4 of 16 | 16 of 16 |
| partial | 20 of 20 | 20 of 20 |
| no-file | 4 of 24 | 24 of 24 |
| file-only | 4 of 20 | 20 of 20 |
| cut | 8 of 12 | 12 of 12 |
| files-unknown | 16 of 20 | 16 of 20 |
| plain | 44 of 44 | 44 of 44 |
| closed wrongly | 32 | 0 |
| left open though done | 36 | 4 |

The cases were written with this change, so they say what it fixes, not how often it happens. The one case still wrong
is `uf1`: "Here's the roadmap file, as promised" on Slack, which doesn't record files, is left open.

## Does it go with a to-do that is already open?

The promise check also says which open to-do a due promise goes on with, if any: the same thing, or one exchange in
which the owner's part comes after theirs ("send your comments and you get a free month"). `goes_with.py` asks the real
page about a promise and one or two open to-dos with the same person.

| Set | Cases | What it tests |
| --- | --- | --- |
| exchange | 19 | theirs first, and the owner's part for it: one to-do that says both |
| same | 11 | the same thing in other words |
| apart | 40 | the same person, another matter, or one the owner has to start: two to-dos |

`cases-goes-with.json` (34) was used to write the question, `cases-goes-with-fresh.json` (20) and
`cases-goes-with-fresh2.json` (16) were written after it, each before its first run, and not tuned on.

    ... goes_with.py --model <model> --runs 4 [--cases cases-goes-with-fresh.json]
    ... --root <a checkout from before 2026-12-15> --no-promise-todos

Effort low, four runs of all 70 cases (2026-12-15):

| Set | gpt-6.2-sol | gpt-6.1-sol | gpt-6-luna |
| --- | --- | --- | --- |
| exchange | 72 of 76 | 72 of 76 | 71 of 76 |
| same | 44 of 44 | 44 of 44 | 44 of 44 |
| apart | 160 of 160 | 160 of 160 | 159 of 160 |

Before, to-dos made from another promise were not on the page: no exchange was seen on any set, 6 of the 11 same ones
were seen, and nothing was joined wrongly. The sets above closed the same before and after on gpt-6.1-sol (two runs). The
question adds about 75 tokens a turn.
