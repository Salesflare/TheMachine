# Chat

[Documentation index](../README.md). One ongoing conversation with The Machine, over all to-dos. On, unless `main_chat` is `false`
([Configuration](configuration.md)). A hosted Machine with Included AI but without our own engine (`own_loop`) keeps Talk in the menu, and gets Chat by itself once the engine
is on (`feature_flags.waits`). For the person using it: [Help](help/main-chat.md).

## How a message is answered

The page keeps a message under an id of its own (`main_chat_say`), so sending it again after a lost connection is still one message.
One thread answers what waits, also what a restart cut off once the page is open again. A turn is `machine/app/owner_turn.py`, the
same as for a message to the Telegram bot: one tool loop (`machine/owner_tools.py`) says what the message is and answers it. There is no
second set of tools.

It runs on the lighter model background work uses. On Included AI that model (GPT-6 Luna) often misses which to-do is meant, so there a turn goes on the model Do it uses
(GPT-6.1 Terra, `App.included_better`), until 80% of the month is used. That needs `own_loop` only, whatever `own_loop_kinds` and `own_loop_terra` say.
**Which to-do it goes to** (`machine/app/about_todo.py`, for every place: typed, spoken, Telegram, Slack's private chat). The first reply also names the open to-do a message is about (`todo`), by what it
means: never the open one only because it is open. "Sure" goes with what it was an answer to, also an offer the voice made by itself. About no to-do, a new one is made with a short title of its own (`title`)
and their own words under "You asked"; when two could be meant, it asks one short question. Before a new one is made, also by a tool, the open ones with a word of it get the check of `machine/prompts/same_ask.py`,
and the same thing goes on with the one that is there. What a short answer stood for (`ask`) goes to the to-do's run beside their words as `meant`, marked as The Machine's: a send is judged by the owner's own words alone.
`evals/main-chat/subjects.py` holds made-up conversations for it.

On a small model (`App.chat_model_small`) plain code checks which to-do is meant before a tool changes one (`machine/app/which_todo.py`): when their words fit more than one,
or none, nothing changes and it asks. When no answer comes, Chat says why where that is known (`App.why_no_answer`): Included AI is used up,
the AI is signed out, or its usage limit is reached.

- A question or a small change is answered in that turn. What a tool changed becomes a line of its own, with Undo (`App.ai_undo`, with its own checks).
- Work becomes New to-do and Do it, or the owner's next words in the chat of the to-do under way. What its run comes back with is added to
  the conversation when the page is read and before the next turn. No watcher runs for it, and it sends no notification of its own: the to-do's is the one.

Each turn gets the last 12 turns, the last of them fewer after 24 quiet hours, and `look_in_chat` finds older ones by their words. "It" means the to-do the
chat was last about. When another one fits too, it asks.

While it works, the page says what it does right now (`main_chat_view`, `thinking`: the words, the robot's pose and since when): the tool that runs, where
the search looks, how many messages it reads, and that it checks its answer when it does. The code that does the work says each step
(`machine/turn_steps.py`), so it is never a guess, and before the first one it is only "Thinking…". A line that says nothing ("Working on it", "Going through the results") is a small joke ("Rewinding the tape…", `machine/jokes.py`, with its own list in each language) when the first turn says beside its tool calls that the message is a light one; nothing sad, private or serious is, and no turn is added for it. Of calls that run at once it is the first that still runs. A name is in it
only when the owner wrote that name themselves. It is kept in memory until the answer is there, and only the owner's dashboard gets it. The to-do chats have
their run's own steps.

Where an answer's time went is in the service's log, in seconds and without a word of what was asked: `main chat waited=… seconds=…`, and in the
`owner ask` line `steps` (each model turn and tool in order) and `ask` (the parts of the search). When a question that goes on from an earlier one is
looked up both as it was typed and as the first turn completed it, the first of the two with an answer is used. The page shows an answer as soon as it
is there, while the to-do list is still read again.

With `chat_first_words` on, an answer from Ask starts before it is whole (`turn_steps.telling`), but only where Ask is the one tool the turn called, so its answer is
the turn's. What comes early is whole sentences from its start that name their message and hold against it (`search/ask.py`, `Written`); the first one that
doesn't, or says something isn't there, waits for the whole answer. Drafts, "it's done" and what the turn itself writes never come early. The page gets the
words so far in `thinking`. The voice says the first part at once and the rest in one go: its page asks `talk_turn` for each part (`main_chat_voice.Saying`).
When the answer falls short and more is looked for (`ask_further`, or older mail in the mailboxes), what is sure of it stands at once, with "I’m looking a bit further" in the voice,
Telegram and Slack. What the look adds comes under it: in Telegram as a second message, in Slack in place of the first with both in it.

## The same chat in Telegram and Slack

With The Machine's Telegram bot on, what the owner writes there is a line of the same conversation (`via`: `telegram`), so either place goes on from the
other. The app shows those lines with a small Telegram mark. Telegram shows only what was said there, and an answer goes only where the question was asked.
The result of a to-do that was started in Telegram goes there as that to-do's own message, and is a line in the app. That message is the one notification: no push goes with it (`deliver_one`), and with the app open
it makes no sound.
`telegram_said` then only keeps a message until its answer went; after that, which to-do it was about, for a week. /new starts over in both places
and deletes nothing.

The private chat with [The Machine in Slack](slack-bot.md) joins the same way (`via`: `slack`; `machine/app/bot.py`, `bot_in_chat`), also for personal things: what the owner asks about their own private matters (`learn_private`) is answered there too, and never in a channel or thread.
Channels, and threads with others, never do. Its replies, progress, Stop and the draft it has to show before a yes there counts are the bot's own, as before.
`bot_jobs` keeps the message for its work for a week at most, and deleting it in Chat takes it out there too. When a company's data leaves this Machine, what was
said in its Slack goes with it (`main_chat.left`).
A message from Slack keeps its workspace (`team` in its data), so that workspace's own emojis show as pictures in it and in its answers (`machine/sources/slack_emoji.py`).

## Stickers

`machine/stickers.py` has the robot's sixteen stickers and which emoji gets which back. A message that is only such an emoji, in Chat or in Telegram, and a sticker from the owner in Telegram, gets one
back without words and without a model turn (`machine/app/sticker_back.py`). Not while something waits for the owner: a question in the last answer, a to-do the chat is about that asks
something or has a draft ready, **Ask for changes**, and for a thumbs up in Telegram also a new to-do or request there. Not with the voice on, in a to-do's chat or in Slack either. Then, and for an
emoji without a match, it goes to the model. An emoji they typed is their answer there, under the rules of any typed word; a sticker gets only the tools that look something up (`owner_turn.answer`, `nod`) and is never a yes. When Telegram doesn't take the sticker, the answer comes in words.

With `chat_sticker_pick` on, the + of Chat's message box has **Stickers** too (`dashboard/main-chat-stickers.js`): one tap sends one (`main_chat_say` with its name), never in a to-do's chat or during a talk. Without a
connection it waits on the page and goes once there is one. It has the rules of a sticker from Telegram: one back, or to the model with only the tools that look something up. Sent together with words, it isn't in the message the model gets.

Asked for one in words ("send me a sticker", "another one", "a party one"), the turn that writes the answer also says `sticker`: its name, by what they mean, in any language (`sticker_back.KEY`). In Chat and in
Telegram it goes before the words, as a line of its own, or alone when the model has nothing to add. Not with the voice on. Slack gets none from us: the answer says so. When Telegram doesn't take it, the words go and say that the sticker didn't. Nobody gets one beside an answer without asking.

Which comes back for an emoji or a sticker is picked at random from the two to four that fit it (`BACK`): never the same picture, nor the one he sent last in this chat (`lately`). Asked for just a sticker, the model says
`any` and the same rule picks. He looks at it for 1.5 to 2.5 seconds first (`LOOKS`): typing in Telegram, thinking in Chat. Another sticker in that time joins it, for one answer; words end it, so they never wait. A restart in
that time loses nothing: it goes after the start, once. After three in a row within half an hour a short line comes instead, then a reaction (`chat_reactions`; off: a line), until they write words. A sad one never gets the line. **Done**, with its check
mark, could read as "it is done": he sends it only for an emoji like ✅ that they type, never for a picked sticker, when asked for one, after a question or with something that waits for a yes.

A line keeps the sticker's name (`sticker` in its data) and its emoji as text, never a picture. The owner's own sticker from another pack shows as its emoji, large. A bot of the
owner's own gets each picture once per start of the app and then its `file_id`, which only that bot can use; the bot that is everybody's has them in our cloud and gets the name.

## Reactions

With `chat_reactions` on (off by default; `machine/app/chat_reactions.py`), the owner reacts to a message of The Machine and The Machine to one of theirs. It is kept on the line it is on
(`react` in its data: the emoji, empty once taken back, and when), so it is sealed, exported and deleted with that line. The app has the message viewer's picker and badge
(`mcReact` in `dashboard/events-react-picker.js`), one reaction on a message, also for one that was added in Telegram or Slack.

- **The owner's.** The next turn reads it with the line it is on, once also on a line further back. No model call and no answer. Only when that line asked them something and they have said
  nothing since is it their answer, as if they had typed that emoji: one turn of its own, answered where they reacted, in a line the page doesn't show. That happens once for a line: taking the
  reaction back or changing it only changes the badge. It is never a yes to sending (`chat.unseen_draft`). With the voice on it only shows.
- **The Machine's.** The turn that writes the answer also says `react` and `enough` (`chat_reactions.KEYS`), one of six emojis, none of which can be read as done or as yes. With `enough` it stands in
  for the words, unless the answer asks something, shows a card or changed something. A plain thanks gets a heart without a model. Not with the voice on, and not as an answer to a reaction. When Telegram or Slack refuses it, the words go if it
  was the whole answer, and else nothing is said about it.
- **Telegram.** The Machine asks Telegram for `message_reaction` only with the switch on. A line keeps the numbers of its messages there (`there`). A bot may use only some emojis, so 😂 goes as 🤣.
- **Slack.** Slack tells a reaction by its name. A standard one is shown, and told to the model, as its emoji in the right skin tone (`machine/emoji_names.py`), a workspace's own as its picture, else as its name. The Machine's go with its last reply (`react`), when the cloud's job says it takes them (`reacts`). The owner's come as a job of kind `reaction`, if the workspace allowed `reactions:read`.
- A click or a tap on a line opens one box: the emojis, where it can be reacted to, with the one picked in a filled circle and **Remove reaction** under them, and below a line what is about the message: Copy, Delete and its time. A tap on the badge opens it too. Without `chat_reactions` it has only the part about the message. Copy takes the words without their markup; a sticker or a line with only files doesn't have it. The message viewer has the same circle and Remove reaction, except for email, where a reaction can't be taken back. Delete this chat is at the top of the thread.
- A reaction added in the app doesn't show in Telegram or Slack: a bot can't react in someone's name.

`evals/main-chat/reactions.py` checks when it reacts, on twenty made-up messages; with `--stickers` when it sends a sticker, on twelve.

## Capture

With `capture` on (off by default), the box of a line in Chat also has **Capture**: that line, the one before it and the rows or chart under it as a picture, square or tall, light or dark as the app is. The robot says it, or stands on the rows, in
a pose that a tap changes. It opens in the milestone's dialog (`msOpen` in `dashboard/todos-milestone-share.js`) with Share, Copy and Download, and "Check it before you share" under it every time.

- **What starts hidden** (`machine/app/capture_words.py`). Everything that isn't known to be an ordinary word: names, numbers, amounts also in words, addresses, links. Ordinary are the words of the app's own texts in that language. So a name nobody knows starts
  hidden, and now and then an unusual word does too. In a language without such texts, like Arabic, everything does. In an answer a word in small letters shows unless it is a name here: The Machine writes names with a capital, and the Graph knows the others. A name hidden in one line is hidden in all.
  What somebody else wrote (quoted, a pasted message, messages in an answer) is hidden whole, and showing it asks once; the names and numbers in it then still are.
- **Hidden is not drawn** (`dashboard/main-chat-capture.js`). In its place comes a solid bar that is equally long for every name, so its length and its number of words tell nothing. Words that stay around it can: that is what the preview is for. While an amount in a chart is hidden its bars go in
  five steps. The file has only pixels: no text, date or place.
- **What can't be in one** (`machine/app/chat_capture.py`). A line of a to-do with a draft, and one that one of the owner's [private matters](intelligence.md#private-matters) went into or that says what one says. When that is the line before, it is left out. A line that was removed meanwhile, here or on another device, isn't shared any more.
- **How much fits.** Words get smaller and then end with …, of rows the first few show with "And more". × takes a line, a sentence or a row out, and the next one comes up.
- It is made on the device. The Machine only reads the lines and answers: nothing of it is kept, logged or uploaded, and no model is asked.

## Answers they can change

With `answer_parts` on (off by default; `machine/app/answer_parts.py`), an answer can carry one part: rows they can remove, keep, put in order or pick from, by voice, in words or by tapping.
It is kept on the line it stands under (`part` in its data), so it is sealed, exported and deleted with it.

- **What it holds.** Meeting times (`slots`), to-dos (`todos`) or a small table (`table`, up to five columns). A row is a reference: a start and end, a to-do, or the message or purchase it comes from. Names, states and
  whether a time is still free are read each time it shows, so a to-do that was done since says so. Only a table's cells are kept as written, and each number in them must be in what the turn's own tools gave for that row.
- **What is looked at** (`machine/app/answer_shown.py`). A `chart` has amounts in one unit, at most 62 and no least, as who asks for one gets one; the model adds one by itself from three amounts on. They are checked as a table's numbers, and a period they can change, also back to what was taken off. An amount that its own message doesn't say and another bar's does is refused. Dates come as YYYY-MM or a day, so code puts them in order, names them in the owner's language, says the year and offers the periods. Amounts read as the owner writes them, whole on the bars and exact on a tap; in another currency by the day's European Central Bank rates. Where not every amount fits, those the answer names show. `messages` show who wrote it and when,
  with the words that count marked: the model quotes them, and code finds them in the message, now and each time it shows. `differences` show what changed in a document, note or message since an earlier reading, or between two of them.
  Code finds the text by its words and compares (`what_changed`), each changed line or sentence in a row of its own, and the model gets only the lines as they are now. What a text said before shows in the owner's own app alone: not in Telegram or Slack, and to no model.
- **Places** (`answer_map`, off by default; `machine/app/answer_places.py`). Names and addresses that the turn's own results have, how far each is in a straight line from one place (their hotel), and a map with the same numbers. Code finds each
  address in a file of our own (`machine/people/address_file.py`), to the door, the street or the town, and says which; one it can't find is in the list only. The Machine reads pieces of both files and gives them to the page, so an address goes to no map
  company, and is in no log and no error (`machine/people/map_store.py`). `scripts/map_build.py` and `scripts/map_addresses.py` make the files. On a phone two fingers move the map and one scrolls the chat. The files are ours, in a private storage, and a Machine gets links to them that last a day; who keeps them on their own computer names them in `answer_map_files`. Without the files, or when they can't be reached, it is a list.
- **Who writes it.** The model that answers adds `part` to its reply, and plain code checks it (`check`). Each reply also says what they ask to see or what its words say is there (`shows`), and that has to be the part that comes with it. A wrong one goes back with the reason; wrong again, the model says in words what didn't work, so nobody is told of a chart that isn't on the screen.
- **What was just said.** What an answer rested on (the results of its tools, at most 6,000 characters) is kept on its line for three turns (`basis`), so "put them on a chart" takes one turn, without a new look and with the same numbers. An earlier chart or table comes back as the other, in another currency or with rows added by its number (`of`), by plain code.
- **Free times.** `free_times` is plain code over the calendar The Machine already has: working days, 9:00 to 18:00 unless the owner says otherwise. Other people's calendars are not looked at, and the answer doesn't say they are free.
- **Changes.** `change_rows` in a turn, or `main_chat_part` from a tap: remove, keep, order, pick, period or undo, always on the row numbers on the screen. Numbers stay with their row. The last twenty changes can be undone in turn. A tap
  on rows that changed meanwhile is refused.
- **A pick** starts a to-do, prepared for their OK. It never books, sends, orders or pays. A time becomes a calendar step where the calendar can be written to, with a guest only when it is certain who is meant and which address is theirs.
  Without one it asks whether to write them. A yes to that makes a to-do with the draft, and never counts as the OK for the calendar (`chat.unseen_draft`).
  Undo closes that to-do, unless something happened to it since.
- **Where.** The dashboard draws it from a part of its own, loaded the first time one shows (`dashboard/main-chat-rows.js`): whole where it came up last, earlier only its name. Telegram, Slack and the watch get the rows as text. The
  voice says at most the first three, and both voices can show and change them.

## When a source is missing

With `ask_connect` on (off by default; `machine/app/ask_connect.py`), a question that needs a source that isn't there gets one sentence and the button for it, and goes on by itself once it is connected.

- **What is so comes from code.** The model names one or two sources that would help (`connect` beside its answer). Which are connected, signed out or switched off is read from the connections, as Connections shows them. One that works goes back to
  the model with "use it", so nobody is asked to connect what they have. One that can't be connected here, or that an organization's admin keeps out, goes back too: then it says so plainly. On a hosted Machine an app that
  isn't in the list can be asked for: **Build a connection to** it opens that form with its name filled in, and nothing is built before it is sent.
- **The buttons.** Connect, Sign in again or Turn it on: the same ones as in Connections, with the same sign-in. Of Google's and Microsoft's calendar or mail, the one they use already goes first. Nothing more is asked for than that source always asks.
- **Going on.** The question waits on its own line (state `needs`). The page's look and the worker's round both see when its source is there, and one write puts the line back to `waits`, so it is answered once whatever tab, device or restart that
  comes from. It goes on for 24 hours and at most three times. While a first read runs the page says so. After three minutes it answers with what is in by then, says that more is coming, and answers again when it is all in.
  An answer that goes back to Telegram or Slack is sent by whichever thread takes it first, in one write.
  Two questions that wait for the same source go on one after the other, each answered where it was asked. A sign-in or a reading that is off is waited for on that one account: once it is disconnected,
  the question ends and a short line says so, whatever else of its kind works.
- **Nothing twice.** What the first answer changed already is told to the next turn, which then only has tools that read. Connecting is an OK for nothing else.
- **Not again.** After Not now, or buttons that were left alone, the same source gets one quiet link for 30 days. It is kept with every other offer (`offers`).
- **To-dos.** A run that can't go on without a source stops with `connect`, now also for one that is signed out or switched off. The to-do has the one button, and its run starts again once the source can be read.
- **Routines.** A run reports `needs` with the source. The routine then shows one line and the button, sends no notification, spends no run on it, and runs once more when the source is there.
- **Elsewhere.** Telegram and Slack get one link into the app, and the answer comes back there (in Slack within a day, as long as its cloud keeps the question open; after that it is in Chat only). A call puts the button in the chat with
  `offer_connect`, and on a watch says that it is on the phone. A connected AI gets a note and its usual link.
- **Cost.** About the same tokens as without it: the rules for it and how the connected sources are take the place of the tool that gave a link. A question that goes on is one more normal question. The model names a source freely and code looks it up.

## Talking in it

The menu's Talk is the voice of this chat (`machine/app/main_chat_voice.py`, [Talk live](talk-live.md)): the same thread, on the newer voice or the older one, whichever the
Machine has. On a self-hosted Machine without an own key it is [Codex's voice](talk-live.md#through-codex), and what is said is answered by this chat itself. Without a voice, Chat has no voice button. A to-do's own Talk stays in that to-do.

- What both sides say is a line (`via`: `voice`), one for each turn, under an id the page has for it too, so it shows while it is said and stands there once. `talk_lines` keeps
  its own record of it: a spoken yes is judged by that alone, as before. `talk_live.lines` leaves it out of the to-do's own chat.
- The to-do the voice opens shows as its card, and once more when it asks about a draft whose card is far up. One it only passed on its way to another leaves no card. A person, meeting or message it opens is a small card.
- What it did to a to-do is a line with Undo, which works only while nothing happened to that to-do since. What it started comes back in the thread (`settle`).
- The voice starts with the last few turns of the chat, quoted, never as instructions. "Undo that" as the first words takes back what the chat changed last, if that was in the last
  ten minutes (`main_chat_voice.undo_last`).
- What is typed while the voice is on goes to the voice, so there is one answer. A file or a long text is answered in writing. While it waits for a spoken yes, a typed one doesn't count.
- A call through Codex that ends (**End**, the limit, a lost connection, moved elsewhere) before its answer was said loses nothing: Chat finishes the turn, the small robot shows it as for
  a typed message, and the answer is a written line, once, and not when the voice said most of it already (`main_chat_voice.left`). A question Chat hadn't begun waits like a typed one
  (`talk_end` with `asked`). Nothing is asked, sent or undone for a call that is over. On GPT-Live the model that answers is part of the call and ends with it, so there it must be asked again.
- The watch and Android's assistant gesture start the same voice, so they talk in the same chat.
- A Talk from the watch gets the last 8 lines as it starts (`talkEarlier`), read once: nothing polls for it during the call. Their key, `e` and the line's number,
  tells the watch that they're from before. The phone's app hands keys on as they are, so an older one does too, and an older watch shows them like any other line.
- Earlier conversations of the menu's Talk are its history: added once, before everything else (`main_chat_voice.earlier`). No message goes on from them, but `look_in_chat` finds
  them. A to-do that was talked about has one line saying so, which opens Chat at that place (`main_chat_view`, `until`).
- Deleting a line takes its words out of `talk_lines` too, and a yes that was being asked for is asked again.

## What may go out

The rules are the to-do's own and nothing here is weaker. A draft goes out by its button, or by a clear yes in the chat. That yes only counts for a draft
that showed whole on the screen before the message was written (`chat.unseen_draft`): a message can wait for the one before it, so the time it was written
counts, not the time it is read. A line deleted meanwhile is no yes. A yes in Telegram counts for a to-do whose message Telegram has, as before, and else
only for a draft that showed whole in the app.

## What the to-do shows

Its card stands under the answer that is about it, in full only where it came up last, with the same button as on the list. Its own chat gets one short line
of what changed ("Made shorter, as you asked in Chat"), and never the conversation.

## When the robot raised its hand

**Show me** on the desktop robot (`robot_invites`, `machine/delivery/hand.py`) opens `#card=<to-do>&hand`. `main_chat_show` answers with the line to show: the one that says what the to-do came back with, while the chat is still about it, or one more line with its card. Nothing is asked of a model.

## Show it on another device

With `hand_over` on (off by default; `machine/app/show_there.py`), "show that on my computer" or "put it on my phone", in Chat or in Talk, opens one thing on another device: a
to-do, a page, or an answer in Chat. A page's ⋯ menu has the same for the other kind of device. One tool does it (`show_there`), and the line in Chat says all of it: Ready on your
computer (with Undo), Shown on your computer, or Not opened on your computer.

- **Which device.** Each browser has a random id for this Machine (`tm-device`) and says whether it is a phone or a computer, while the owner touches it. The one used last gets it.
  Two computers on different systems used within a minute of each other: he asks which. None used in the last day: he says so.
- **How it gets there.** `dashboard/shell-there.js` asks `show_there`, and the Machine holds that request until there is something, 25 seconds at most. Only while the page is in front and
  was touched in the last two minutes, and only with another device used in the last day (else once an hour). The answer has only a key. Taking it gives the reference, once, so of two tabs
  one opens it. A Machine holds 8 at once, and its stop or restart ends them all. Your own proxy with a shorter limit: after two that were cut off, the page asks for shorter ones, and when
  5 seconds is still too long it asks every 15 seconds and nothing is held.
- **The desktop app.** Its robot is a device too (`desktop/src/there.rs`), while somebody is at the computer and it may speak. Where no dashboard shows it within 3 seconds, its bubble says
  Ready to show here, and **Show** opens it.
- **When it opens by itself.** On a page in use or just opened. It is one line with **Show** instead when something typed wasn't sent, a talk is on, a window is open, a link or a
  notification brought them there, or they only just came back. A page nobody touches shows nothing.
- **What is kept.** What waits is in memory, for ten minutes, so a restart forgets it and the line says it wasn't opened. On disk is one row of `notify_prefs`: the ids, their kind and
  when they were last used. Nothing is pushed, so nothing shows on a locked screen.
- **Who can't get it.** A device whose sign-in ended can't ask. Another person's Machine in the same browser has an id and a list of its own. A dashboard from before this never
  asks, so it isn't a device he can pick.

## What is kept

`main_chat` (`machine/store/main_chat.py`) holds the lines until the owner deletes one or all of them. The words are sealed like messages
(`machine/message_seal.py`), are found by The Machine's search of its own memory, and are in the export. Deleting a line leaves a hidden row without words
where a to-do's own chat needs it for its short line.

## The robot

There is one, in a row that always ends the thread and keeps its height. With nothing to do he blinks and makes a small move every 15 to 30 seconds, as the
mascot does elsewhere (`shell-touch.js`); in an empty chat the one that waves does. While a message or a to-do is under way he is at work (`robot_at_work`), with the to-do chat's own pictures
and size, his step, and its time after five seconds. He holds still with reduced motion and in a hidden tab.
While the voice is on he stands large above the message box instead, with Talk's moods (`robot_moods`), always as high, so nothing moves when someone starts or stops talking. Three poses come from what really happened and never from words (`moodPose`): thumbs up once the owner's yes
was taken and its step still waits, a wrench while a to-do they asked for there runs and the pill says something it does (`does`, `machine/browser.py` `AT_IT`; never a look-up or "Thinking"), and a check once it is finished, a confirmed step went through or something they asked for was changed.
With `robot_alive` he also looks at things (`dashboard/robot-eyes.js`, drawn from `brand/robot-eyes.webp`): `moodSight` says at what, and only at what is there. His poses, looks and their times are in `brand/robot-looks.json`. Where he is small (`smallPut` in `dashboard/todos-moods.js`) all of him share one sheet, `brand/robot-small.webp`, and one clock of five turns a second, which runs only while one that works is on the screen.
With `robot_model` on top of that he is one robot in every pose, from one 3D model (`brand/model`), and moves (`dashboard/robot-model.js`, a part that loads only then). A pose has one sheet, `brand/him-<pose>.webp`: its four steps in from calm, itself, its small movements, and the little things beside him. Poses that
often follow each other have a sheet with the steps between them (`direct`). A change that is cut off halfway turns round where he is. The page draws his face on his screen, so he blinks and looks at things in every pose. Breathing is the browser's own transform, so at rest nothing is drawn. His poses, faces and times are in
`brand/robot-model.json`, which `brand/model/pack.py` makes together with the sheets. A sheet loads when its pose is first needed. Small he has `brand/him-small.webp`, with every picture where `robot-small.webp` has it. The desktop app and the watch don't have this robot yet.
The pill and the robot show a to-do's run while the talk is about it and no longer (`moodRun`); after that it stays on its own card. A run
counts as finished only when it says `done` and leaves no draft, question or step; Chat's own turn says it with `did` (`talk_turn`). What he does stands on a small
pill under him, and mute and **×** beside the box ([Talk live](talk-live.md#what-it-is-doing-on-the-screen)). With a phone's keyboard open he is small.
