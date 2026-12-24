# Support asks eval

Does the batched review make a to-do of what a customer asks the owner for in the support inbox? Four made-up Machines
with 28 cases: refunds, cancellations, bugs with a date and plain questions assigned to the owner, next to look-alikes that
need nothing (a colleague has it, the owner answered it, the customer withdrew it, a thank-you). Nothing is sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/support-asks/run.py --model gpt-6-luna --effort none --sets new --rounds 20

`dev` was used to choose the fix; `new` is for the last comparison only.

## The question and what came out (2026-12-24)

A refund request assigned to the owner got a to-do in 7 of 40 reviews on GPT-6 Luna. All 33 others gave the assignment as
the reason: the review was shown "Assigned to the owner in Intercom" and took it for "on their list already". The line now
says what follows from it (`INTERCOM_ASSIGNED` in `machine/store/review.py`).

| Measured | Before: needed made | Now: needed made | Before: needless | Now: needless |
| --- | --- | --- | --- | --- |
| `new`, Luna (no effort), 20 rounds | 82 of 140 | 135 of 140 | 10 of 140 | 9 of 140 |
| `new`, gpt-6.2-sol (low), 6 rounds | 42 of 42 | 42 of 42 | 2 of 42 | 2 of 42 |
| `evals/todo-quality`, Luna, 12 rounds | 149 of 216 | 150 of 216 | 48 | 45 |
| `evals/todo-quality`, gpt-6.2-sol, 3 rounds | 46 of 54 | 48 of 54 | 3 | 3 |

Still wrong now and then on Luna: a refund the owner already said was made (7 of 20, 9 before), and a problem that another
conversation in the same batch says is solved.

## Later the same day

Work on the extra answers a review asks for (a refused save is told back, and the whole answer comes again). Three reasons
are gone: a made-up project ("Customer support") tying one customer's conversation to another customer's to-do, a refund amount written
as "EUR 84.00", and a move on a board the owner doesn't have. Those extra answers had also been a second chance to add a
missed to-do, so the line for an assigned conversation now says that being assigned is why it needs one. One the owner
answered last says so.

| Luna, measured | Before | Now |
| --- | --- | --- |
| `new`: needed made | 389 of 420 (60 rounds) | 336 of 350 (50 rounds) |
| `new`: needless | 27 of 420 | 17 of 350 |
| of which the owner had answered it | 27 of 60 | 17 of 50 |
| `dev` and `new`: calls per review | 1.9 | 1.5 |
