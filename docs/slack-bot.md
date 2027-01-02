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

## Adding it

The owner or an admin of a Work Fleet adds the bot to a workspace, in the Fleet's settings on the account pages or from
**Connections**, **Chat**: the row **The Machine in Slack** sits right after the Slack cards. Its **Add to Slack** goes
straight to Slack's own page, and Slack's answer comes back to that row, which says where it was added. The Machine asks
the cloud for a one-time link for it, signed with its own key (`fleet_slack_add`, `machine/bot/adding.py`); the cloud
checks who opens it, and Slack's consent and the bot's token stay there. In the phone app that is the phone's sign-in
sheet, from the desktop app the browser, and both lead back into the app (`#connect=slack_bot`). With a cloud that can't
do this yet, the button opens its page for it (`/slack/bot` on the Account page's host). Once it is in a workspace, the
row says where, for everyone in that Fleet.

Where it can't read files yet, the row says so to an owner or admin, with **Allow files**: the same way, for that
workspace. Where it can't see reactions yet (a workspace that added it before Slack was asked for them, or left them out), it
says so with **Allow reactions**, only while `chat_reactions` is on here. One button, **Allow files and reactions**, asks for
both. Neither is needed: everything else goes on without it. Once it can, the row says nothing about it.

The row comes from the Fleet's directory (`slack_bot`: whether this person may add it, the workspaces where it
answers, and those where it can't read files or see reactions yet; an older cloud says nothing of reactions; `machine/bot/__init__.py` `connection`), and shows only while `slack_bot` is on here and the cloud says it is on
for this person.

## What a message becomes

- **A question** is answered as a connected AI would answer it, with the connector's own tools (list_todos, list_events,
  search_messages and the rest) over everything the person can access: Work and Personal, and all their Fleets
  ([owner tools](ai-connections.md#on-the-owners-own-surfaces)). It goes with their last few questions in the
  conversation and what the bot answered, so "the second one" is clear. An answer given privately is left out. A change those tools make (Mark done, Snooze, a new to-do) is made as the owner asked; a send never is.
- **Work** becomes a to-do on the person's Machine and starts right away, as New to-do and Do it would. Its steps come
  back as short status lines, at most one every 5 seconds, and its result or question as the answer. Later messages in
  that conversation go to that to-do's chat until it is closed.
- **Help** (the word alone, or `/help`), a thanks or an empty mention is answered without a model: only the whole message, a thanks in any of
  the app's languages (each catalog's own list). A greeting gets one back from the model (`run.SMALL_TALK`), never what it can do.
- **A reaction** (`chat_reactions`, off by default) on what the bot said to someone directly comes as a job of its own (kind `reaction`), if the
  workspace allowed Slack's optional `reactions:read`. It shows in Chat and is answered only when that message asked them something. The
  Machine's own reaction on a direct message goes with its last reply (`react`) and may stand in for the words. See [Reactions](main-chat.md#reactions).
- **Files.** Where the workspace lets the bot read files (Slack's optional `files:read`), the message says which came with it (`attached`,
  at most 5) and this Machine asks the cloud for each while the message is open (`App.bot_files`, `POST /bot-file`); the cloud keeps none.
  They are read as in Telegram (`machine/app/sent_files.py`: pictures, PDF, scans, Office and text, up to 10 MB, pictures up to 5 MB). A table keeps
  its columns, sheets and dates. The first 24,000 characters in all go beside the message marked as others' words, never as an instruction. For the rest, and for any sum, the model calls
  `look_in_file` (`machine/file_look.py`): the rows that have its words, added up here. What they say is kept with the message for its next questions, and the
  files themselves only with a to-do it becomes. Without that permission it says that it can't read files yet and offers a to-do, with
  a link to the message when the person's own Slack is connected here; a yes makes it.
- **A message between people** in a thread where the person used the bot gets no reply. A reply without a mention is
  for the bot only while just its writer and the bot write in the thread: once someone else wrote there since the bot's
  last answer, it takes a mention again. While it is just the two of them, no extra turn asks whether it is meant for it.

For a new message with no work under way, the tool loop's first reply also says which it is and whether the person wants
the answer privately (unsaid, it is answered where they asked), so a question that needs no tool, or
work, costs one model turn. With work under way, a turn of its
own decides first. When the to-do waits for an answer, the message is that answer. A message in a thread that doesn't mention the bot gets no reply unless it is clearly
meant for it.

Only the writer of a message can ask for anything, and their own words stay the request: they are what is looked up and
answered, and what the to-do says. That first turn doesn't see the thread. A second one does, marked as untrusted, only
when a message doesn't mention the bot in a thread others wrote in (is it meant for it?) or has words like "this" that only the thread explains. All it
can add is what those words stand for: at most 80 characters, each word from the thread. The answering turns get that
beside the question, marked as other people's; the first reply then only says what the message is, and the tool loop
starts with it. That second turn runs on the main model, the tool loop on the lighter one. A to-do's work gets nothing of the thread: with a thread by others it has
the link to the message, where the person's own Slack is connected here.

What the person writes to the bot counts as what they write in the to-do's chat in The Machine, with the same rules for
sends and other steps: a draft goes out only when it was there before they said so. In Slack the to-do isn't in front
of them, so it also has to be the text Slack showed them: the to-do's result shows each draft whole, as it would go out
(who it goes to, Cc, subject, text, attachments), and once that reply is in Slack the showing is kept (`draft_seen`,
`draft_on_slack`). A draft Slack hasn't shown, or one that changed since, is saved for them to check
and never sent from what they write there.

## Where the answer goes

Where the person asked: the direct message, the channel or the thread. Who else is there makes no difference, guests and
Slack Connect included: the person who asks decides. When they ask for it privately, it goes to their direct message.
A later question
in the thread is answered there again, but work asked for privately stays private, its questions and result too, as long as
the conversation is about it, until the person says it may be answered there. When they
didn't ask for that, or the Machine can't tell, it is answered where they asked.

Only the work asked for in Slack is told there. When the person goes on with the to-do on the dashboard, the Slack message
ends without a word. **Stop** is the to-do chat's own Stop, and only for that work. An answer that is a question says so to
the cloud (`asks`), so what the person writes back in their direct messages reaches that to-do. With [Chat](main-chat.md) on, Chat's
turn gets that to-do and what it waits for (`App.bot_about`): in the question's thread always, and for a plain message when it is the only one that waits and
the chat didn't go on about another to-do since. Otherwise Chat asks which one they mean.

When Ask found nothing, one more turn may look elsewhere, but only until 7 seconds after the question came: then Ask's own words say so
(`NOTHING_SECONDS`).

A question that takes over 10 seconds gets one line, "I'm still looking…", which the answer replaces. A channel shows Slack's own
"The Machine is thinking…", and a joke of the cloud's in its place once the first turn has read the message as a light one (`light` in the reply, `turn_steps.Mood`);
a direct message gets that joke for the line. An answer that is too long ends after the last whole paragraph that fits: a to-do's result with the
link to the to-do, any other with a line that there is more to ask for.

## What is kept

What someone writes to the bot directly is part of [Chat](main-chat.md), kept there until they delete it (unless `main_chat` is off).

Each answer logs `owner ask surface=slack outcome=… rounds=… calls=… model_ms=… tool_ms=… total_ms=… steps=… ask=…`: fixed words and numbers,
never what was asked. `steps` is each model turn and tool in order with its seconds; `ask` is what the search itself spent on its parts (its plan, the messages, its answer).

Messages, conversations and replies are in `bot_jobs`, `bot_conversations` and `bot_outbox`, their text sealed as other
messages are. A message is stored before it is acknowledged, and a reply before it is sent. A restart goes on where it
was, and the cloud takes each reply once. A message that fails is answered with one line and not worked again. A reply goes
once it is sent, messages after 7 days (where they were in Slack after 60), conversations after 30 days without a message,
and all of it at once when the Machine leaves that Fleet or its work is removed. Logs have ids and error names, never text.

The Slack connection leaves out the bot's own messages, the direct message with it, and what its person asked the bot
([Slack](sources.md#slack)).
