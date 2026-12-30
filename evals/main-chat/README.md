# Chat

Do conversations in [Chat](../../docs/main-chat.md) end where they should? `run.py` puts made-up ones, in English, Dutch and Japanese, through the
page's own action with a real model, on the made-up Machine of [ask-questions](../ask-questions/README.md) with six to-dos, one of them with a draft.
Code checks what happened: which to-do changed, what was started, what shows. Nothing here can send, and there is no judge.

2026-12-31, GPT-6.2 Sol at low thinking, one run of each: every check held in the end. The first run showed two things to change. "Make it shorter" in Dutch and
Japanese started a whole run of the to-do instead of changing the draft at once, and "undo that" could not be done from the chat. A turn took 3 to 4
seconds in the middle, and a run of all of them costs about $0.70 at list price.
