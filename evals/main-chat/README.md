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

Those runs were then replayed without a model: what the model had written was put back in, to see which messages reached it. The misses were the lookup's, and the same with the flag off: a month's bill comes in the next month, outside the
days asked about; a question with a time didn't use the subject's words in the other languages; a series of bills was cut after eight messages; an empty list of purchases ended the turn while Ask already had the answer; and "nothing says what
changed" gave no message to compare. Each has its own test. Those 35 are for practice now.

2027-01-02, Terra, $0.81: 20 others (`--only unseen`) asked once with the flag and once without. With it 16 right as scored and 19 with the right content, no wrong number; without it 16 with the right content. What was missed: a chart whose months
were called "May" and not 2026-05, so without its periods; changes of several lines in one row; two price lists compared in words; and "nothing found" about an agenda that had changed. With the flag a turn read 5,300 tokens more: 1,000 for its words, the
rest for half a round more, as the model opened messages again for their exact words and searched for a text before comparing it. Since then the app reads months by their names, each change has its own row, what an answer rests on comes along with its
words, and `what_changed` finds the text itself. These 20 are practice now too.

The last round is the 20 under `--only last`, on texts made for them: 8 texts that changed, 6 charts, 2 amounts, 2 marked sentences, 2 with nothing to find. The rule, written before the first call:

- They are asked once, all of them, with the flag on, on Terra at low thinking, and no code changes while it runs. One that couldn't be asked counts as wrong.
- Strict: every check of the question in `parts.py` holds: the right kind of part (or none), all of it, resting on the right message, and no number that isn't there. A check that turns out to be wrong itself is named, and counts as wrong all the same.
- Right content, told apart: reading the answer and its part, they learn what they asked, and nothing in it is untrue, in whatever form.
- The bar is strict: 18 of 20, and no wrong number in any. Below it the flag stays off and the tuning stops.

2027-01-02, that last round, $0.43: 17 of 20 strict, 19 with the right content, no wrong number. Below the bar, so the flag stays off and the tuning stops. Changed texts 6 of 8, charts 6 of 6, amounts 2 of 2, marked sentences 1 of 2, nothing to
find 2 of 2. The misses: the old and new insurance came as a correct table and not as what changed; "is the schedule still the same as before?" was answered with "I can't tell", although it was told of an earlier reading (the one with the wrong
content); and one message was quoted rightly in words and not as a part. A turn read 19,900 tokens, against 21,400 in the round before, on other questions: one about a changed text 20,500 instead of 28,100, a chart about the same.

## Whole conversations about amounts

`charts.py`: asked what something cost, then "put them on a chart", "make it a table", "and in euros", "add November", "I don't see it": 15 conversations in four languages, typed and in a talk (as text, no sound), on the made-up Admin of
`evals/paid` with the real `add_up_payments`. Each bar is compared with the payments, or with what the tool gave. The aim: 19 of 20 charts on the first ask, and never a chart spoken of that isn't on the screen. `--dry` asks no model.

2027-01-02, GPT-6.1 Terra at low thinking, $0.76 in two parts: 23 of 23 charts on the first ask with the right amounts, none spoken of that wasn't there, 42 of 42 turns right. A chart took 2.0 to 4.7 seconds, and none of those that go on with what was
just said added the payments up again, but for "add November". Between the parts two things in how amounts read were changed ("USD 1,214.73" is "$1,214.73", converted ones say so). Each was asked once.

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
