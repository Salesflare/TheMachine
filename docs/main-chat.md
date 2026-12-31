# Chat

[Documentation index](../README.md). One ongoing conversation with The Machine, over all to-dos. Off unless `main_chat` is `true`
([Configuration](configuration.md)). For the person using it: [Help](help/main-chat.md).

## How a message is answered

The page keeps a message under an id of its own (`main_chat_say`), so sending it again after a lost connection is still one message.
One thread answers what waits, also what a restart cut off once the page is open again. A turn is `machine/app/owner_turn.py`, the
same as for a message to the Telegram bot: one tool loop (`machine/owner_tools.py`) says what the message is and answers it. There is no
second set of tools.

- A question or a small change is answered in that turn. What a tool changed becomes a line of its own, with Undo (`App.ai_undo`, with its own checks).
- Work becomes New to-do and Do it, or the owner's next words in the chat of the to-do under way. What its run comes back with is added to
  the conversation when the page is read and before the next turn. No watcher runs for it, and it sends no notification of its own: the to-do's is the one.

Each turn gets the last 12 turns, the last of them fewer after 24 quiet hours, and `look_in_chat` finds older ones by their words. "It" means the to-do the
chat was last about. When another one fits too, it asks.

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

## What may go out

The rules are the to-do's own and nothing here is weaker. A draft goes out by its button, or by a clear yes in the chat. That yes only counts for a draft
that showed whole on the screen before the message was written (`chat.unseen_draft`): a message can wait for the one before it, so the time it was written
counts, not the time it is read. A line deleted meanwhile is no yes. A yes in Telegram counts for a to-do whose message Telegram has, as before, and else
only for a draft that showed whole in the app.

## What the to-do shows

Its card stands under the answer that is about it, in full only where it came up last, with the same button as on the list. Its own chat gets one short line
of what changed ("Made shorter, as you asked in Chat"), and never the conversation.

## What is kept

`main_chat` (`machine/store/main_chat.py`) holds the lines until the owner deletes one or all of them. The words are sealed like messages
(`machine/message_seal.py`), are found by The Machine's search of its own memory, and are in the export. Deleting a line leaves a hidden row without words
where a to-do's own chat needs it for its short line.

## The robot

There is one, in a row that always ends the thread and keeps its height: still when there is nothing to do, at work while a message or a to-do is
under way (`robot_at_work`), with the to-do chat's own pictures and size.
