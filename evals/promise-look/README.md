# The second look at a recorded promise

A review records what people promise. About half of what it recorded in our made-up mailboxes was no promise: it waits on
the other person first ("I'll book once you choose"), or nobody agreed to it. With `promise_look` on, the small model
reads each new one, and where it says drop the better model reads it too; both must say drop before it is set aside
([promise_look.py](../../machine/app/promise_look.py), prompt in
[machine/prompts/promise_look.py](../../machine/prompts/promise_look.py)).

One rule for the prompt and the labels: if the person the promise is made to does nothing more, is the thing still
coming?

`cases.jsonl`: 514 promises that reviews of made-up mailboxes recorded, in many languages. 331 are promises (`keep`),
183 are not (`drop`). They were labeled by one reader before any model was asked, and not changed after.

Result on December 28, 2026, both models without extra thinking (95% range):

| | not a promise, set aside | a promise, set aside by mistake |
|---|---|---|
| GPT-6 Luna alone | 152 of 183 | 7 of 331 |
| GPT-6 Luna, then GPT-6.1 Terra | 139 of 183 (76%) | 3 of 331, 0.9% (0.3 to 2.6) |

The labels were fixed first; the wording was then shortened for the app once and run again on the same cases, so this
isn't an unseen set for it (the first wording: 152 of 183, 4 of 331).

The bar: at least a third of the needless ones, and at most 2 in 100 promises lost. One run costs about $0.20.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/promise-look/run.py
