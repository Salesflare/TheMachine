# The Machine in Slack

[Documentation index](../README.md). How a Machine takes and answers what its person writes to The Machine's bot in
Slack. Off unless `slack_bot` is `true` ([Configuration](configuration.md)).
**An answer in a channel can be read by everyone there.** It goes where the question was asked and uses everything the
person who asked can access. Say "tell me privately" to get it in a direct message.

## Who does what

The cloud holds the bot: it hears Slack, finds whose Machine a message is for, seals the message for that Machine and
posts the replies. A Machine never gets the bot's token. It can only answer the messages it was given.

Each message runs on its writer's own Machine, as that person. In a thread with several people, everyone's messages go
to their own Machine, and each has a conversation of their own there.

Before a message is worked, the Machine checks that it opens with its own key for a Work Fleet it is in now, that it
hasn't expired (24 hours), and that the writer is the person of its own Slack connection in that workspace. A message
that fails is answered with one line and never worked.

### Checked in Slack itself

The cloud only passes messages on, so the Machine doesn't take its word for one. It looks the message up with its
person's own Slack connection (`machine/bot/check.py`): there at that channel and time, written by them, not edited,
saying what the job says, and written to this bot: a mention of The Machine's own bot user, the direct message with it,
or a reply without a mention in a thread where the Machine confirmed a message of theirs, while only they and the bot
have written there since (one read of the thread from that message on). Once someone else writes in it, a reply needs a
mention again. It must also be new: at most 5 minutes older
than when the job came. Each Slack message is worked once. From then on Slack's words are the request, with the
Machine's own names for the people in it, and a channel's conversation is its thread; the cloud's text is only compared.
What the Slack connection already kept is looked at first, as a hint only (an edited copy is read again); otherwise one
read of that one message, asked for under its thread as the connection asks, next in line before the connection's own
reads (one read at a time on a connection). Slack
allows such an app one of these reads a minute per workspace, so an answer waits up to a minute when a read just went,
and the connection's next read waits a minute after it. When Slack can't say yet, the message waits its turn.

Without their own Slack connection to that workspace nothing is worked: the person is told, privately, to connect Slack
in The Machine first. A message that isn't there, or another person's, or with other words, or edited, or not to this bot
is answered privately with "Couldn't confirm this message" and never worked; a reply in a thread gets no word. An older
one is answered with "too old, send it again". A button press comes with the bot's own
message that holds the button, so there is nothing of theirs to look up: only Stop is taken that way, and only for work
the same person asked for. Any other button needs a check of its own.

## What a message becomes

- **A question** is Search's question over everything the person can access: Work and Personal, and all their Fleets. It
  goes with their last few questions in the conversation. It makes no to-do.
- **Work** becomes a to-do on the person's Machine and starts right away, as New to-do and Do it would. Its steps come
  back as short status lines, at most one every 5 seconds, and its result or question as the answer. Later messages in
  that conversation go to that to-do's chat until it is closed.
- **Help**, or an empty mention, is answered without a model. A message with only files says files aren't read yet.
- **A message between people** in a thread where the person used the bot gets no reply.

One small model turn decides which it is, and whether the person wants the answer privately. For a message written to the
bot that is Search's own first turn, so a question is read once. When the to-do waits for an
answer, the message is that answer. A message in a thread that doesn't mention the bot gets no reply unless it is clearly
meant for it.

Only the writer of a message can ask for anything, and their own words stay the request: they are what is looked up and
answered, and what the to-do says. That first turn doesn't see the thread. A second one does, marked as untrusted, only
when a message doesn't mention the bot (is it meant for it?) or has words like "this" that only the thread explains. All it
can add is what those words stand for: at most 80 characters, each word from the thread. The answering turn gets that
beside the question, marked as other people's. When it was filled in, Search reads the question again with it. That second
turn runs on the main model, the first on the lighter one. Those words are for Search only: a to-do's work gets nothing
of the thread.

**Nothing written in Slack approves a send or a change elsewhere.** It can ask for work, change a draft or answer a
question. Sending, booking and other approvals stay on the to-do, which the answer links to: The Machine refuses to send or
carry out a step on words from Slack (`send_now`, `do_now`), also when the work only goes on after them. Work asked for in
Slack only prepares: its run, and The Machine carrying it on after its Slack reads, may read and look things up but no
tool that writes (`preparation_state.tool_intent`): other tools' reads, and of The Machine's own only its named reads and
saving the draft or question (`SLACK_ACTIONS`), not handing work to a teammate, remembering or anything that tells
someone. What would go out or change waits on the to-do for Send or Confirm. That check sees each tool call only on
OpenClaw's own runtime; where the main model runs on Codex's or Claude's own command line, whose shell passes beside it,
work asked for in Slack is refused with "Can't do that from Slack on this Machine" (questions still work).

## Where the answer goes

Where the person asked: the direct message, the channel or the thread. Who else is there makes no difference, guests and
Slack Connect included: the person who asks decides. When they ask for it privately, it goes to their direct message.
A later question
in the thread is answered there again, but work asked for privately stays private, its questions and result too, as long as
the conversation is about it, until the person says it may be answered there. When the
Machine can't read what they want, it picks the direct message.

Only the work asked for in Slack is told there. When the person goes on with the to-do on the dashboard, the Slack message
ends without a word. **Stop** is the to-do chat's own Stop, and only for that work. An answer that is a question says so to
the cloud (`asks`), so what the person writes back in their direct messages reaches that to-do.

## What is kept

Messages, conversations and replies are in `bot_jobs`, `bot_conversations` and `bot_outbox`, their text sealed as other
messages are. A message is stored before it is acknowledged, and a reply before it is sent. After a restart, replies
still go out and work goes on only where its preparation was kept; a message that was under way before that is answered
with "ask again". The cloud takes each reply once. A message that fails is answered with one line and not worked again. A reply goes
once it is sent, messages after 7 days (where they were in Slack after 60), conversations after 30 days without a message,
and all of it at once when the Machine leaves that Fleet or its work is removed. Logs have ids and error names, never text.

The Slack connection leaves out the bot's own messages, the direct message with it, and what its person asked the bot
([Slack](sources.md#slack)).
