# The Machine in Slack

[Documentation index](../README.md). How a Machine takes and answers what its person writes to The Machine's bot in
Slack. Off unless `slack_bot` is `true` ([Configuration](configuration.md)). What may be said in a channel itself:
[Answers in Slack channels](fleet.md#answers-in-slack-channels).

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

- **A question** is Search's question, with the last few questions of the conversation. It makes no to-do.
- **Work** becomes a to-do on the person's Machine and starts right away, as New to-do and Do it would. Its steps come
  back as short status lines, at most one every 5 seconds, and its result or question as the answer. Later messages in
  that conversation go to that to-do's chat until it is closed.
- **Help**, or an empty mention, is answered without a model.
- **A message between people** in a thread the bot was mentioned in gets no reply.

One small model turn decides which it is. It is skipped when the to-do waits for an answer, and then the message is
that answer. Messages others wrote in the thread go along for context, marked as untrusted text: they are never an
instruction.

Sending, booking and other approvals stay on the to-do, which the answer links to.

## Where the answer goes

In a direct message, to the person. In a channel, the Machine answers in the thread only from what the whole Work Fleet
may see, and only when the cloud says everyone there is in that Fleet. Everything else goes to the person privately,
with **Post in thread**. That posts exactly the text they saw, once. **Stop** is the to-do chat's own Stop.

## What is kept

Messages, conversations and replies are in `bot_jobs`, `bot_conversations` and `bot_outbox`, their text sealed as other
messages are. A message is stored before it is acknowledged, and a reply before it is sent. A restart goes on where it
was, and the cloud takes each reply once. Messages and replies go after 7 days, conversations after 30 days without a
message, and all of it at once when the Machine leaves that Fleet or its work is removed. Logs have ids and error names,
never text.

The Slack connection leaves the bot out of what it collects ([Slack](sources.md#slack)).
