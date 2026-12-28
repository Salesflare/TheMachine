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
Not measured: the made-up Machines have no mailbox behind them, so the second look in older mail, which only the full answer
starts, never found anything here.

`trigger.py` checks which tool an AI starts with, from the server's own instructions and tool list: `ask` for 11 of 12 open questions
(Luna) and 12 of 12 (Sol), and never for the 12 others.
