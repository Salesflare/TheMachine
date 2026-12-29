# Ask for connected AIs

What should the `ask` tool ([docs](../../docs/ai-connections.md#ask)) give another AI: the owner's model's answer with its sources
(**full**), or only what that model would have read, for the other AI to answer from (**evidence**)? `run.py` asks 30 made-up
questions, spread over the sets of [ask-questions](../ask-questions/README.md), has a small and a large outside model write the
reply from each, and has a third model grade it. All of it is made up.

2026-12-28, the owner's model GPT-6 Luna, graded by GPT-6.1 Terra, 30 questions once:

| Tool gives | Outside model | Right | Wrong | Nothing | Refused by the provider's filter | Middle time | Their tokens in |
| --- | --- | --- | --- | --- | --- | --- | --- |
| full | GPT-6 Luna | 19 | 0 | 8 | 3 | 6.8 s | 210 |
| full | GPT-6.2 Sol | 17 | 1 | 9 | 3 | 7.5 s | 210 |
| evidence | GPT-6 Luna | 21 | 0 | 7 | 2 | 4.8 s | 942 |
| evidence | GPT-6.2 Sol | 21 | 0 | 7 | 2 | 5.2 s | 942 |

The owner's model reads 1,871 tokens a question for full, about 990 for evidence. One run of 30: a lead of two to four is within
chance. Seven of the questions with nothing are also missed by the owner's own Ask on this eval, where the features they need are off.
Neither looks in older mail: a question from a connected AI is answered from what is collected only.

`trigger.py` checks which tool an AI starts with, from the server's own instructions and tool list: `ask` for 11 of 12 open questions
(Luna) and 12 of 12 (Sol), and never for the 12 others.

`open_with.py` asks the same question again and again, as one answer says little: what is still open with someone, and what was
promised. 2026-12-29, GPT-6 Luna without thinking, as Included AI runs it, on a made-up Machine. Before is one round, after is two.

| What is there | Messages | Right before | Right after |
| --- | --- | --- | --- |
| An open to-do and promise | off | 19 of 20 | 40 of 40 |
| | on | 14 of 20 | 40 of 40 |
| The reply drafted and not sent, its promise marked done | off | 2 of 20 | 40 of 40 |
| | on | 2 of 20 | 40 of 40 |
| Promises both ways | off | 20 of 20 | 40 of 40 |
| A mail that was sent, and a new draft | off | 0 of 10 | 20 of 20 |
| | on | 1 of 10 | 20 of 20 |
| The company is also the name of a mailbox | off | 8 of 10 | 20 of 20 |
| | on | 8 of 10 | 20 of 20 |
| Nothing: "found nothing" is right | off | 10 of 10 | 20 of 20 |
| | on | 10 of 10 | 19 of 20 |

Those were `ask` as fixed first (`3f5cd2975`). On the review Machines it then missed what was open beside finished to-dos with more of the
question's words. With what is open first, all 420 answers of two rounds over every shape were right. The two new shapes:

| What is there | Messages | Right before | Right after |
| --- | --- | --- | --- |
| A new draft beside three finished to-dos | off | 0 of 10 | 40 of 40 |
| | on | 1 of 10 | 40 of 40 |
| A snoozed reply and an open promise beside two finished ones | off | 3 of 10 | 20 of 20 |
| | on | 1 of 10 | 20 of 20 |

In the first table, the one after that is not right told of someone else's mail first, then said it doesn't know who they asked about.
