# Chat

Do conversations in [Chat](../../docs/main-chat.md) end where they should? `run.py` puts made-up ones, in English, Dutch and Japanese, through the
page's own action with a real model, on the made-up Machine of [ask-questions](../ask-questions/README.md) with six to-dos, one of them with a draft.
Code checks what happened: which to-do changed, what was started, what shows. Nothing here can send, and there is no judge.

2026-12-31, GPT-6.2 Sol at low thinking, one run of each: every check held in the end. The first run showed two things to change. "Make it shorter" in Dutch and
Japanese started a whole run of the to-do instead of changing the draft at once, and "undo that" could not be done from the chat. A turn took 3 to 4
seconds in the middle, and a run of all of them costs about $0.70 at list price.

## The right to-do

`subjects.py` has conversations with two subjects in them: back and forth, "sure" to something the voice offered, something that is on the list already, typed and on a call, in English and Dutch. On GPT-6.1 Terra,
2027-01-01: 2 of 15 went right before `machine/app/about_todo.py`, 15 of 15 with it, at the same 2.2 seconds. `--talks` plays four whole calls of 9 to 10 turns; the voice's own words are written by the model there, not spoken.

`--starts` is about the first words of a call that goes on from a chat: in which language is the answer, and is the chat known? On GPT-6 Luna, 2027-01-01, as written words: 13 of 19 in the right language before (short Dutch or misheard
French words changed it), 29 of 29 with the rules in `machine/gpt_live.py`. Real sound is another thing: a mishearing can't show here.

## Reactions

`reactions.py`: when does it react, and does a reaction stand in for words (`chat_reactions`)? Twenty made-up messages in English, Dutch and German, each the first of a conversation.

2027-01-01, GPT-6.1 Terra at low thinking: 11 reactions, none wrong, but good news and a joke got words as well. With a clearer line on when it says it all, the 13 messages that one
fits got 12, of which 9 (thanks, jokes, good news) in place of words, none wrong. The full twenty cost $0.26 at list price, and the turn's prompt has about 125 tokens more.
