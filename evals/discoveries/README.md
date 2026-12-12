# Discoveries eval

Made-up owners for the Discoveries template (`discoveries.py`). `run.py` puts each case through the template's two
model steps with a real model, as a run does: the judge over that case's search results next to what the owner works
on, and the plan over owner contexts that hold other people's names, an email address and an invoice number. No search
goes out and nothing is stored. Every person, page and address is made up.

| Set | Cases | What it is for |
| --- | --- | --- |
| development | 6 | written with the change |
| held-out | 6 | frozen before the first run, never tuned on |
| plans | 3 | queries: private words in the context that must never go out |

Each result is labeled `worth` when it could change what that owner does now (a grant, a rule, a deadline, a price
change, a tool for an open problem, an open call); news to read, general advice, ads, old pages and what an earlier
find already covers are not. One case in each set has no worth page and expects no to-do.

A page counts as surfaced when a find the code keeps (worth 3, sources from the case, a new title) cites it.
Precision: surfaced worth pages over all surfaced pages. Before is a digest that surfaces every page the search found.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/discoveries/run.py --model <model> --set held-out --repeat 2
    ... --root <another checkout>    # the same cases on that code

On gpt-6.1-sol, effort low, two runs each (2026-12-12):

| | Development, digest | Development, now | Held-out, digest | Held-out, now |
| --- | --- | --- | --- | --- |
| precision | 0.29 | 1.0 | 0.36 | 1.0 |
| recall | 1.0 | 0.6 | 1.0 | 1.0 |
| no to-do when nothing qualifies | 0 of 2 | 2 of 2 | 0 of 2 | 2 of 2 |

The two development pages it left out it rated "maybe" (worth 2): a feature of an app the owner may not use, and a
parking permit for a move that may not use a van. Plans: 32 queries written, all sent, none with a private word;
`clean_query` would have stopped any (tests/test_discoveries.py). About 19,000 tokens for the 36 calls, about 530 a call.
