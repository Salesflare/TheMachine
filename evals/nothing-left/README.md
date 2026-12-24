# A to-do that says nothing needs doing

A review saved to-dos like "No follow-up needed on ..." or "Looks handled: the certificate renewed": the message that
settled the matter was in the same batch, in another thread, and the model wrote its verdict as a to-do instead of a
`no_todo` line. Three made-up Machines hold such pairs from Stripe, mail, support and chat, next to look-alikes that do
need the owner. "Either" is a new subscription canceled minutes later: asking why is fine, so it isn't counted.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/nothing-left/run.py --model gpt-6-luna --rounds 15

GPT-6 Luna, no reasoning, 2026-12-24 (needless to-dos; needed ones made):

| Prompt | Mail | Support and chat | Needed, support and chat |
|---|---|---|---|
| before | 17 of 90, some only to say nothing is needed | 0 of 200 | 33 of 80 |
| each to-do names the step still open (`still_to_do`), null: not made | 3 of 120, none that says so | 1 of 200 | 41 of 80 |
| the same, with a sentence on what counts as settled | 2 of 120 | 2 of 200 | 26 of 80 |
| the same, "decide this first" | 2 of 90 | 0 of 200 | 16 of 80 |

So the field stays and the sentences don't: each of them cost needed to-dos.
