# Chat

Do conversations in [Chat](../../docs/main-chat.md) end where they should? `run.py` puts made-up ones, in English, Dutch and Japanese, through the
page's own action with a real model, on the made-up Machine of [ask-questions](../ask-questions/README.md) with six to-dos, one of them with a draft.
Code checks what happened: which to-do changed, what was started, what shows. Nothing here can send, and there is no judge.

2026-12-31, GPT-6.2 Sol at low thinking, one run of each: every check held in the end. The first run showed two things to change. "Make it shorter" in Dutch and
Japanese started a whole run of the to-do instead of changing the draft at once, and "undo that" could not be done from the chat. A turn took 3 to 4
seconds in the middle, and a run of all of them costs about $0.70 at list price.

## Reactions

`reactions.py`: when does it react, and does a reaction stand in for words (`chat_reactions`)? Twenty made-up messages in English, Dutch and German, each the first of a conversation.

2027-01-01, GPT-6.1 Terra at low thinking: 11 reactions, none wrong, but good news and a joke got words as well. With a clearer line on when it says it all, the 13 messages that one
fits got 12, of which 9 (thanks, jokes, good news) in place of words, none wrong. The full twenty cost $0.26 at list price, and the turn's prompt has about 125 tokens more.
