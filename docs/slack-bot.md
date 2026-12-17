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
hasn't expired (24 hours), and that the writer is the person of its own Slack connection in that workspace. Without
such a connection, the link made on the account page decides. A message that fails is answered with one line and never
worked.

## What a message becomes

- **A question** is Search's question over everything the person can access: Work and Personal, and all their Fleets. It
  goes with their last few questions in the conversation. It makes no to-do.
- **Work** becomes a to-do on the person's Machine and starts right away, as New to-do and Do it would. Its steps come
  back as short status lines, at most one every 5 seconds, and its result or question as the answer. Later messages in
  that conversation go to that to-do's chat until it is closed.
- **Help**, or an empty mention, is answered without a model.
- **A message between people** in a thread where the person used the bot gets no reply.

One small model turn decides which it is, and whether the person wants the answer privately. When the to-do waits for an
answer, the message is that answer. A message in a thread that doesn't mention the bot gets no reply unless it is clearly
meant for it.

Only the writer of a message can ask for anything, and their own words stay the request: they are what is looked up and
answered, and what the to-do says. That first turn doesn't see the thread. A second one does, marked as untrusted, only
when a message doesn't mention the bot (is it meant for it?) or has words like "this" that only the thread explains. All it
can add is what those words stand for: at most 80 characters, each word from the thread. The answering turn gets that
beside the question, marked as other people's. That second turn runs on the main model, the first on the lighter one. A to-do's work gets the thread in a marked block too.

Sending, booking and other approvals stay on the to-do, which the answer links to.

## Where the answer goes

Where the person asked: the direct message, the channel or the thread. Who else is there makes no difference, guests and
Slack Connect included: the person who asks decides. When they ask for it privately, it goes to their direct message.
A later question
in the thread is answered there again, but work asked for privately stays private, its questions and result too, until the
person says it may be answered there. When the
Machine can't read what they want, it picks the direct message. **Stop** is the to-do chat's own Stop.

## What is kept

Messages, conversations and replies are in `bot_jobs`, `bot_conversations` and `bot_outbox`, their text sealed as other
messages are. A message is stored before it is acknowledged, and a reply before it is sent. A restart goes on where it
was, and the cloud takes each reply once. A reply goes once it is sent, messages after 7 days, conversations after 30
days without a message, and all of it at once when the Machine leaves that Fleet or its
work is removed. Logs have ids and error names, never text.

The Slack connection leaves the bot out of what it collects ([Slack](sources.md#slack)).
