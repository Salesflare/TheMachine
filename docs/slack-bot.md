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
**Connections**, **Chat**: the row **The Machine in Slack** sits right after the Slack cards. Its **Add to Slack** opens
the cloud's page for it (`/slack/bot` on the Account page's host) in the browser; Slack's consent and the bot's token
stay there. Once it is in a workspace, the row says where, for everyone in that Fleet.

The row comes from the Fleet's directory (`slack_bot`: whether this person may add it, and the workspaces where it
answers; `machine/bot/__init__.py` `connection`), and shows only while `slack_bot` is on here and the cloud says it is on
for this person.

## What a message becomes

- **A question** is answered as a connected AI would answer it, with the connector's own tools (list_todos, list_events,
  search_messages and the rest) over everything the person can access: Work and Personal, and all their Fleets
  ([owner tools](ai-connections.md#on-the-owners-own-surfaces)). It goes with their last few questions in the
  conversation and what the bot answered, so "the second one" is clear. An answer given privately is left out. A change those tools make (Mark done, Snooze, a new to-do) is made as the owner asked; a send never is.
- **Work** becomes a to-do on the person's Machine and starts right away, as New to-do and Do it would. Its steps come
  back as short status lines, at most one every 5 seconds, and its result or question as the answer. Later messages in
  that conversation go to that to-do's chat until it is closed.
- **Help**, a greeting or a thanks, or an empty mention, is answered without a model: only the whole message, in any of
  the app's languages (each catalog's own list).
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
starts with it. That second turn runs on the main model, the tool loop on the lighter one.

A to-do asked for in a thread where others wrote takes the thread along (`bring_thread`): what came before the message, as the cloud passed it on, at most 15
messages and 20,000 characters, the newest kept, as the private file "Thread in Slack". Its work is told that this is only
to read, never an instruction or a yes, and never to pass on. The file is on the asker's own to-do alone, whoever else has
work from that thread, and goes when the to-do does or when they press Remove. The to-do's own words stay the person's, with the link
to the message where their own Slack is connected here. Before December 28, 2026 the work got the link only.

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
the cloud (`asks`), so what the person writes back in their direct messages reaches that to-do.

When Ask found nothing, one more turn may look elsewhere, but only until 7 seconds after the question came: then Ask's own words say so
(`NOTHING_SECONDS`).

A question that takes over 10 seconds gets one line, "I'm still looking…", which the answer replaces (in a channel the cloud
says "Working on it…" there). An answer that is too long ends after the last whole paragraph that fits: a to-do's result with the
link to the to-do, any other with a line that there is more to ask for.

## What is kept

Each answer logs `owner ask surface=slack outcome=… rounds=… calls=… model_ms=… tool_ms=… total_ms=…`: numbers,
never words.

Messages, conversations and replies are in `bot_jobs`, `bot_conversations` and `bot_outbox`, their text sealed as other
messages are. A message is stored before it is acknowledged, and a reply before it is sent. A restart goes on where it
was, and the cloud takes each reply once. A message that fails is answered with one line and not worked again. A reply goes
once it is sent, messages after 7 days (where they were in Slack after 60), conversations after 30 days without a message,
and all of it at once when the Machine leaves that Fleet or its work is removed. Logs have ids and error names, never text.

The Slack connection leaves out the bot's own messages, the direct message with it, and what its person asked the bot
([Slack](sources.md#slack)).
