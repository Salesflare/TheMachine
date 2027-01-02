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

## Rows under an answer

`parts.py`: does it give meeting times, to-dos or a table where those are quicker than words and only there, and does "only the mornings" change the right rows (`answer_parts`)? 57 messages in six languages, and 18 more that
were first asked when the wording was settled. The Machine has a calendar and three quotes for it.

2027-01-01, GPT-6.1 Terra at low thinking: 55 of 57 right, and 16 of the 18 new ones. Before the wording changed, 49 of 57; the first runs had no table at all, as "compare the quotes" started a to-do, and searched the messages for the exact
words of another language. What was still wrong: rows under "how many to-dos are open?", "only the mornings" without the one at eleven, and quotes that the search didn't find in Spanish. GPT-6 Luna, which Included AI goes on with past 80% of
its month: 40 of 57. It changes rows well (17 of 18) but gives them seldom: it says the times in words, and starts a to-do for a comparison. A run costs $0.92 at list price on Terra and $0.09 on Luna.

What is looked at (`--only 'chart|marked|changed'`): 35 messages about a chart, one amount (no chart), a message with its words marked and a text that changed. Each amount is compared with the message it rests on, each marked sentence with the
message, each change with both texts. `--off` asks the same without the flag, to compare the tokens.

2027-01-02, Terra, $1.44 in three runs: no amount that isn't in its source or rightly worked out, no marked sentence that isn't in its message, and no chart for a single amount; but 21 of 35 right, where 90% is the bar. Charts 7 of 9, a
changed chart 3 of 3, one amount 5 of 8 (three weren't found), marked words 5 of 8, what changed 1 of 7. After the fixes of that night, only part of it asked again: charts 7 of 9, marked words 4 of 8, what changed 2 of 5. What is still wrong: the
head start looks up "what changed" as it was asked, finds nothing and gives no message to compare; and "where does it say" is often answered in words that name the message.

## Offering to connect a source

`connect.py`: when does it offer to connect a source (`ask_connect`), and when not? Thirty made-up questions in English, Dutch, German and Japanese. In ten a source is missing, in four it is signed out or switched off,
in twelve there is nothing to offer (another source has the answer, or connecting gives nothing), and in four they said Not now before. `--dry` asks no model, `--off` asks the same without `ask_connect`.

2027-01-02, GPT-6.1 Terra at low thinking, $1.93 in all. Without it, 10 of the 14 questions about a calendar that isn't there or isn't read got "nothing planned" or "you are free", and none a button. With it, none did.

| | first run | after the fixes |
|---|---|---|
| offers what is missing | 9 of 10 | 7 of 8 |
| says what is broken, with its button | 4 of 4 | 4 of 4 |
| offers nothing where nothing helps | 12 of 12 | 2 of 3 |
| no buttons again after Not now | 3 of 4 | 2 of 2 |
| goes on once, with the right answer | the clock here was wrong | 10 of 10 |

The fixes: "calendar" without whose is Google's and Microsoft's, the one of what they use first; a no to one of the two counts for both; and never a word about connecting without its button. Still wrong: another source
knows a part (a plumber from 8 to 10) and the offer for the rest doesn't come. A sentence for that in the prompt didn't help, and in the same run it offered a calendar for what a chat knew, so it went out again. The final
wording, asked once more where nothing helps ($0.16): 11 of 12. The one wrong: with the calendar signed out, a plumber's visit that a German message in a chat knows got "sign in again"; it was right in the first run and wrong in the two after.
The first prompt of a question has about 60 tokens less than without it, as the tool for a link (`connect_source`) leaves.
