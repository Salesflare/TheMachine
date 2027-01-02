# Using the assistant

[Documentation index](../README.md). Current reference; dated repair evidence lives in [History](history.md).

## Telegram and the dashboard

To-dos reach you on the dashboard, as phone notifications from the dashboard app, and on Telegram when you set it up. Telegram is optional.

### Without Telegram

Install the dashboard as an app and turn on its notifications. To-dos, reminders, results and the weekly recap then arrive as phone notifications.

- **Android (Chrome):** open the dashboard, tap ⋮ → **Add to Home screen** (or **Install app**). Open The Machine from your home screen, then **Settings** (the gear at the top) → **General**, and tap the bell.
- **iPhone/iPad (iOS 16.4 or newer, Safari):** open the dashboard, tap **Share** → **Add to Home Screen**. Open The Machine from your Home Screen (notifications only work there, not in a Safari tab), then **Settings** → **General**, and tap the bell.

Turn Telegram off or back on any time:

- `assistant telegram off`, or `assistant telegram on <your Telegram user ID>`.
- `off --remove-bot` also deletes the bot and its token from OpenClaw.
- Without Telegram, **Change** is typed on the dashboard to-do.

Which kinds of message go where (push, Telegram, email) is set per kind in **Settings** → **Notifications** ([help](help/notifications.md)).
Only what can't wait buzzes (due today, urgent, a reply someone waits for, a sign-in, a snooze coming back); the rest
waits quietly for the one morning summary.

### Telegram

Telegram uses OpenClaw's existing bot and message route, never a second poller. **Send** under a draft the message shows whole
sends it, on every channel. A longer one is shown first: email, LinkedIn, Slack, X and WhatsApp there, the others on the dashboard.

**Sending safely**

- The outbox records intent before sending. A send with an unknown outcome is held as `uncertain` and checked against the chat. It is never resent blindly.
- After 30 minutes with no sign of it, the to-do says so and you may tap Send again yourself (`SEND_RETRY_AFTER`).
- On LinkedIn and X, Send again first reads the conversation once more (`machine/sending/unclear_send.py`). When the earlier try is there, nothing goes again. When it can’t tell, the to-do says once that it may already be there; your next Send goes.
- A refused send says "Last attempt failed" with the reason, and can be retried at once. Your new Send queues it again with its current text, on every channel; the same approval never goes twice.
- LinkedIn and X messages share one browser and go one at a time. A follow-up that waits (spaced in its batch, or paused) lets messages in other conversations go first; those in its own conversation stay in order behind it.
- Only a draft's own attempts lock it. When a to-do reopens with a new draft after an earlier reply went out, you can edit and send the new one. Send sends exactly the edited text.
- A send that isn't taken for now (a mail server that asks to try later, a busy browser) is tried again by itself for an hour. Then it stops, the to-do says nothing was sent, and you get one notice. Send again starts over.
- While another draft of the to-do is going out (at most 90 seconds), an edit waits.

**When to-dos go out**

- To-dos and reminders go out only within your [work hours](#work-hours) (by default 08:00 to 23:00).
- Non-urgent work to-dos wait for your next work day (by default Monday after a weekend).
- Several to-dos may go out together; only the first buzzes.

**Buttons**

- **Do it**, **Change**, **Snooze** (2 hours, tomorrow, 3 days, 1 week, when they reply, pick a date), **Mark done** and **Undo** (five minutes).
- **Not needed** (Dismiss) asks for a reason. When the reason holds beyond this to-do ("I do those myself"), the next review keeps it as a fact and stops suggesting that.
- Buttons edit the existing to-do instead of sending new messages. A finished Do it sends one short Ready notice.
- **Send** sends only the draft that message shows. When the draft changed since, nothing goes out and the message gets the new one.
- A step only you can do, in person or offline (go to a shop, pick something up, attend), has no Do it. **Done** leads, with **Plan it** for what the Machine can do around it: a calendar event at a sensible time, a link to the place with directions and opening hours, a message to the other side if plans change. Each still waits for your tap. Then **Snooze** and **Not needed**. The review judges which steps those are.
- A promise to-do says what was promised in its title, and only who and when in its one line.
- Each row holds up to three buttons that fit a phone's width, in order, so a Send shares its row with Mark done (`controls()` in `machine/cards.py` and `packRows` in the plugin follow the same rule).

**Change**

- **Change** opens Telegram's native reply box. Only a reply to that exact prompt, within ten minutes, counts as instructions.
- If the native reply box is unavailable, reply to the confirmed plain prompt. No slash command or dashboard visit is needed; the legacy slash command remains for compatibility only.
- A Change that asks for the to-do itself back later ("remind me about this next Tuesday") snoozes it, the same as **Snooze**. It leaves your list, says "Snoozed until Tue, Oct 27 at 09:00" and comes back then. A date without a time lands at your morning.
- A to-do waiting for a date is snoozed too. If The Machine promised to check something then, it does the check and brings back its result. Steps that need your approval still wait for it.
- A to-do waiting on someone else instead comes back at its check-in time or when they reply. You can ask in its chat to wait for their reply without a reminder. A separate or recurring reminder is still an automation.

### Weekly recap

The weekly recap (`weekly_recap`, on by default) arrives once a week, Fridays from 16:00 local time: on Telegram, else
as a push to the dashboard app and the phone app, and also by email when email is on for the morning digest (not with
Careful). Turn it off in Settings, Notifications.

It is one short message, made by plain code (`machine/app/recap_week.py`, no model):

- **One line on how the week went.** Promises count as kept only when a message or you showed it. "You were away" needs a
  week without a visit, a choice or a chat.
- **Needs you**, at most three: a source that stopped (the same state as Connections), your own late promises, what is
  due, what others owe you, what is ready for your OK.
- **Next week**, at most three, Saturday to Friday: what has work on it first, then your meetings with other people that
  aren't routine (from a shared calendar only those you're invited to; a meeting on two calendars once).

A quiet week is two lines. Never a cost, since the recap may go to anyone with a Machine.

**See the whole week** opens Your week in the dashboard (`#recap`): the rest of both lists, projects that got busier, new
people by name, and **Still useful?** with its choices:

- A busy automated source without results (never a group chat you write in, or one with only a few people): **Stop checking** adds an `exclude` rule for that chat, app, channel or sender, **Undo** takes it out again, **Keep checking** stops asking.
- A to-do snoozed more than once: **Not needed**, **Do it**, **Keep**.

Nothing changes until you choose. A choice only changes your own filters or to-dos and never sends anything. The buttons
under recaps sent to Telegram before keep working.

The dashboard counts which kinds of lines are opened (`recap_taps` in `milestones`): counts per week for four weeks, on
this Machine only, and in the log as `recap line opened kind=`.

## The dashboard

The dashboard shows the same to-dos grouped as **For you** (what's due by tomorrow first, each marked **Prepared**, **Needs you** or **Preparing…**), **Older** (folded: nothing new on them for a week, with **Dismiss all**) and **Coming back later**. It also has:

- the open [promises](architecture.md#promises), each with its own page: who promised what to whom and by when, where it stands, the message it came from, who and what it's about, its to-do and a short history, with **Done**, **Change date** and **Not needed** (Done and Not needed show **Undo**, which opens it again);
- Work/Personal filters, deadlines, sources and their health;
- every done or dismissed to-do, latest first, older ones loading as you scroll (`/api/cards/done?cursor=&q=&scope=` answers a page of 30 with `next` and `total`);
- review runs, feedback and learned facts.

It is served on `127.0.0.1:<port>` and reached through Tailscale Serve or Caddy; see [Security](../SECURITY.md).

### Reading a to-do

- A to-do leads with one short status line under its title: where it stands and what's left for you ("Needs you: approve the reply", "Ready for you to check and submit", "Looks handled: …").
- It shows a few lines of its text, with the rest behind **Show more** (or a tap on the text) and **Read result**, which offers **Copy draft** only when there is a draft or text file to copy. Another open to-do it names is linked by its title.
- It shows its main action and two more. The rest, such as **Hand off** to a teammate in a Fleet, sit under **More**. **Not needed** is one compact choice.

When a message shows that a to-do is already finished before its first notification, that notification doesn't go out. The to-do moves to **Done / dismissed** as **Looks done**, with **Reopen**, and closes by itself a day after the time the notification was planned for.

**Questions for you**

- When the status line is a question for you, or a run stopped to ask you something (not a sign-in), **Answer** leads, also on a to-do a teammate handed back.
- Answer opens a box under the question. Your answer goes back like a **Change** note, so the work carries on. On Telegram, Answer asks for a reply.
- A Change or answer after a handoff came back makes the to-do yours again.
- A run that stops for your input asks short, plain questions, with quick picks for a clear choice that fill the answer box. The box holds only your answer: the to-do keeps which question it answers, and its chat shows the question as a quiet line above it. Small calls with an obvious default it makes itself.
- After a Try again that came back asking the same, Try again is no longer offered.

**Reviews off:** the dashboard says so, with the way to turn them on. When to-dos are already there, it says they came from the one-time first look.

**During the first look:** To-dos shows the same progress bar while the AI connects and checks, before the first batch starts, and between batches. The bar starts empty, and the count appears when reading starts. The count covers the whole week (`review_live` `first_dig`: read, total, to-dos found, its pace per signal). To-dos shows an estimate for the first results when it can.

**After the first look:** for a day (a week for someone who never had a to-do, then with all that was read since), the list says what it read, in counts only (its reviewer sorts each signal into people, meetings, newsletters, notifications or other, `finish_analysis` `read`). With nothing for you, or once the one to-do it found is handled, it offers one or two next steps that fit your setup: connect a service that mails you often (like Slack), connect a calendar, add another inbox, Talk, or a to-do of your own. With to-dos, one line above them says what it read and found.

**The last check:** the line of counters above the to-dos ends with when messages were last checked ("Checked 16:11"). While a check runs it says so there, and when one failed or is late it says that, with **Check now** beside it. Tap it for what the last check that read new messages (within 12 hours) found in every source it read, in one total ("13 messages · no new to-dos"), **Check now**, and what came of it ("· 2 new to-dos", "1 to-do held until tomorrow 08:30" for one that waits for its delivery time), and each email thread, chat, notification or update with its source's icon. Each opens its new messages in the message viewer, with what was said around them (`ids`, when there are several): sender, subject or first words, and its new to-do or the review's reason it needed nothing (`finish_analysis` `no_todo` `[{"event_id", "why"}]`, kept with the review's items; `check_now.mail_check`). A reason under three words, or one given for three or more threads of the same check, is left out.

### Reading the original message

Any signal, on a to-do or in message search and the Graph, opens in a built-in reader: the full email with its images and attachments (fetched read-only), or the calendar text. A chat (Slack, WhatsApp, Telegram, LinkedIn, X, Intercom) reads as one thread: the conversation named once, its messages oldest first with each sender's run under their name and time once, Slack's `:emoji:` codes as emoji, the to-do's own message marked when more came after it, a day line between days, a Slack thread's replies along a line under the message they answer (Slack's own count, the ones not shown a press away; `slack_threads` in `machine/store/conversation.py`), and one link to open it in the app (`event_views` `chat`/`dm`, an Intercom conversation's `turns`; `chatThreadHTML`). WhatsApp, Telegram, Signal, LinkedIn, X and Teams read like their app: the owner's bubbles on the right, each bubble with its time, a photo or file without a caption as a chip (`media`), and a bare link as the page it leads to. You don't need the original app.

Wherever it is opened (a to-do, the last check, search, the Graph, Ask's sources, the Fleet), a message reads with what was said around it: a chat or Slack thread its messages before and after, with **Show earlier**, an email its thread folded around it; the opened one is marked, and all the new ones of a check's row are. One path, `emailOpen` over `api/originals` (`id=`, `event=`, or `events=` with `near=`) and `Store.message_context`: only messages of the same connection and kind, read when opened, nothing marked as read. A message with nothing stored around it opens alone.

The to-dos on screen read their email ahead, so it opens at once. The service keeps the last 40 emails it read for 10 minutes, in memory.

### Notifications and links

- The dashboard installs as a phone app and sends a push notification for each to-do, with or without Telegram.
- A link in a notification or a Telegram message opens that to-do's own page (`#chat=<id>`), in the installed app where the phone allows it.
- The mobile app for iPhone and Android ([App Store](https://apps.apple.com/app/id6829875215), [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app); a shell around the dashboard) gets its notifications from the control plane, which this Machine asks for a wakeup with a fixed text per kind (`app_push_register`, `app_push_unregister`; `notify.app_push`). No to-do text leaves the Machine for it, and the Machine keeps no push token. It needs a hosted or paired Machine. Sharing to The Machine from the phone opens **New to-do** with what was shared, to check and add ([help](help/mobile-app.md)).
- At inbox zero you can poke the sleeping robot. Poke it a few times and it offers a 20-second mini game, Catch the Zzz.

### The Machine's browser

- A Preparing to-do that is working in the browser shows that tab live (see [Sources](sources.md#the-machines-browser)).
- When the Machine has a browser view, a quiet **Browser** pill beside Settings opens it.
- On a computer it opens in the main area next to the sidebar, with **Open in new tab ↗**. The session keeps running while you look at something else. `#browser` opens it too.
- In a phone's browser it opens in a new tab. The phone app and the dashboard installed on a phone have no tabs: there it fills the screen, under the top bar, and its X goes back.

### Settings

**Settings** (the gear at the top right) has tabs in a pill row. A tab with nothing to show is left out, and the last one you opened is kept.

- **Account**, first on a Machine linked to an account at app.themachine.computer (hosted, or self-hosted and paired with the Network): your plan and its status, the next invoice (excluding VAT), the server's size and region, the Google and Microsoft accounts connected there and your Fleets. Its buttons open that page of the account in a new tab. On a hosted Machine already signed in, that goes through a one-time link that works once, for a minute, in that browser only. Stripe's billing portal opens at Stripe. A hosted Machine also has **Sign out** here, which signs you out of the account too.
- **General:** this device's light mode and phone notifications, and a link to your Fleet rules when you are in a Fleet.
- **Security** and **Activity:** see [Activity](activity.md) for the list of everything The Machine did.
- **Notifications:** where each kind of message reaches you, and your [work hours](#work-hours).
- **Writing:** email signatures and **How you write**: a few lines per channel that drafts follow, read from your own messages and kept up to date by your notes and edits. Edit or remove any.
- **Skills**, **Apps** (the phone and computer apps, and other AIs connected over MCP: [help](help/ai-connections.md)) and **Model**.

Links open a tab: `#settings`, `#settings/apps` or `#settings=apps` (also `account`, `general`, `security`, `activity`, `notify`, `writing`, `model`; `ai` opens Apps, `hours` opens Notifications, `skills` opens Learning, Skills).

### Graph and Connections

Graph and Connections have sub-tabs, like Fleet:

- **Graph:** People, Projects and Organizations.
- **Connections:** your sources by kind (the groups below: Email, Calendar, Chat, Meetings and so on), then saved **Sign-ins** and **Checks** below a line. On a computer the kinds sit on the left; on a phone they are a list, and a kind opens as its own page with a way back. Each kind lists its accounts as rows (Work or Personal first, then how it's doing and what came in lately); a row opens its full card. A kind with a source that needs you shows how many and opens first.

Links open a tab or sub-tab: `#events`, `#graph`, `#graph=roles` (`people`, `projects`, `orgs`), `#connections`, `#connections=chat` (any kind: `mail`, `calendar`, `meetings`, `docs`, `customers`, `work`, `other`; and `signins`, `reviews`). `#connections=add` opens Email on a computer and the list of kinds on a phone; the old `phone` opens Other. `#connect=<source>` opens one source's form or sign-in there, by its name in `assistant connect` (`#connect=imap`, `#connect=slack`); nothing starts until you press its button, and an unknown name does nothing. The older `#people` and `#health` still work.

### Adding a source

Each kind of Connections lists every source of that kind this Machine can add, under **Add another** once one is connected, and how many of each are connected. Picking one runs the same steps as `assistant connect <source>`, inside the service:

1. Its questions show one at a time. A key goes in a password field and only to the step that asked for it.
2. A test read.
3. The service restarts to start reading it.

How each kind signs in:

- **Google with your own app:** gog's read-only sign-in. It comes back by itself in The Machine's app and on the Machine's own computer. Another browser offers to go on in the app, or you paste the address Google sends you to.
- **Outlook:** a device code.
- **WhatsApp** and other steps that need a terminal (a QR code) say which command to run.
- **Hosted Machine:** Google and Microsoft link to your account page, which signs them in. The dashboard never shows terminal commands.
- **Self-hosted Machine paired with an account:** **Sign in with Intercom**, **Sign in with Trello**, **Sign in with Google** (Gmail and Google Calendar), **Sign in with Microsoft** (Outlook), **Sign in with Slack** and **Sign in with Zoom**. It opens the sign-in in a new tab, and the row follows it until "Connected to <workspace or address>" ([the Fleet](fleet.md)). Not paired, it links to pairing first. Your own app stays under **Use your own app**. Slack, Zoom, Intercom and Trello sign in only.

One source at a time; **Stop** ends it.

### Reconnecting and disconnecting

- A connection whose sign-in expired or was revoked shows **Reconnect** on Connections. It runs the same steps for that account, keeping its address, calendar and access.
- For a Google account gog already holds, Reconnect asks Google for exactly the scopes that sign-in has now (checked with gog's dry run), never more or less. When those can't be matched, it says which command to run instead. The terminal command stays under **Or use a terminal**.
- Each connection's **Details** also has **Reconnect** and **Disconnect**.
- Disconnect asks first, takes the account out of `config.json` (the old file stays as `config.json.bak`), and the running service stops reading it, with no restart. **Disconnect and delete its data**, or **Delete data** on a disconnected connection, also takes out what it brought in (`machine/connection_data.py`): in short steps, carried on after a restart, noted in the backup's journal so a restore takes it out again (from the journal's next upload, at the latest with the nightly backup), and with a copy from just before in `work-removal-backups` for 7 days. Otherwise what it already brought in stays, and so do sign-ins and keys, which other accounts may share.
- Connecting, Reconnect, Disconnect, Work or Personal, and **Brings in signals** or **Can do things** never restart the service, also from your account page: it stops the old read and starts the new one itself, right away. A read under way finishes first. Telegram, Signal, WhatsApp, the OpenClaw Gateway, Android notifications through OpenClaw, and a connection a Fleet share rests behind still restart it, since only a start sets those up.
- On a hosted Machine, Google and Microsoft accounts reconnect and disconnect on your account page.

## Calendar

The **Calendar** tab is an agenda that starts today and runs on as you scroll. Later days load as you near the end, earlier ones when you scroll up at the top.

**What it shows**

- Meetings from your connected calendars, with their prep to-do when there is one.
- To-dos due or coming back that day, and handoff check-ins.
- Promises with a date, each once. A plan made together reads "With …". One about a meeting that day with the same person sits on that meeting's row.
- An event on someone else's calendar shared with you is marked with their name and muted. One on both calendars shows once, as yours.
- All-day and multi-day events show as All day with their dates.
- Days more than 30 days ahead are read from your calendars when you open them. They aren't kept, and make no to-dos.
- Overdue to-dos and promises come first.

A row opens its to-do's chat, the promise's page, or the meeting in its own calendar. Looking changes nothing.

**Adding and changing events**

- When a calendar's sign-in may write, **New event** adds one to your own calendar or a shared one marked `writable`. An event there without guests opens a small editor (Save, or Delete twice). Each change is your tap. An all-day event is added as Free; a to-do's can be Busy, for days you're away or taken, and says so next to its dates.
- On a phone, New event is a round **+** on the Today row.
- **Where** suggests your own places first, then OpenStreetMap addresses your Machine looks up with only the typed text (`place_search`).
- On your own calendar, **Invite** adds people from the Graph or any address as chips. The list of who gets an invite sits above the button, which says who or how many (**Add and invite Kim**, **Add and invite 2**). Google sends the invitations on that tap. Without guests nobody is invited or gets an update.
- **Several calendar changes** on one to-do, up to 12, are one list with one button (**Add 9 events and invite 2**): a line per event with its date, and the calendar and guests once when they are the same for all. Each goes out once, also after a restart halfway. One that fails says so on its line, and the button then offers only that one.
- A to-do can offer a calendar change too ("add it to the family calendar"). It shows what changes, and only your **Add**, **Save** or **Delete** makes it, once. On your own calendar it can invite people too, or change who is invited to an event you organize: it names every guest and says Google emails them. With a `gog` sign-in that may write, that can also be a calendar of that Google account that isn't connected; the to-do names the calendar and the account.
- A to-do can offer a change in Google Drive the same way: a new folder, files added, a file or folder moved or renamed, or a reply to a comment ([Drive changes](sources.md#drive-changes)). What you ask for yourself, a run that can does directly.

**Scheduling with other Machines**

- When someone with a Machine asks to meet, your Machine asks theirs for free times over the Network and picks a slot within both your work hours (ending by 18:00), after your buffer and in your preferred times. Each of you gets one to-do, like "Meet Alex Example" with the time, length and video link below it. **Book it** on both sides adds the event to your own Google calendar and invites them; **Other time** tries the next slot (3 rounds); **Not needed** closes both to-dos.
- No Machine there, no answer within 3 minutes, or no slot: the to-do's email draft gets a booking link where they pick one of your free times (07:00 to 21:00 their time by default). Their pick is a to-do with **Book it** and **Not needed**; nothing is booked before your tap. The link ends once booked, or after 14 days. The email shows it as "Pick a time"; **Footer on booking links** (on by default) adds "<Name>'s Machine found these times. Get yours." to the page only.
- The Network pane sets **What other Machines may ask mine** (**Free/busy for scheduling**, or **Off**; Off at the Careful level), the meeting length, buffer and preferred times. A Machine answers only people you emailed both ways, free or busy only, for at most 14 days, on a 15-minute grid. Each ask is a line in Activity, under Calendar. Design: [scheduling-between-machines.md](scheduling-between-machines.md).

**Views**

**Today**, ‹ › and the dates on show stay on top, with a switch between **Agenda** (the default), **Week** and **Month**. ‹ › move by the view's span.

- **Week** on a computer is a time grid, Monday to Sunday. Each meeting is a block as long as it lasts, overlapping ones sit side by side, all-day items and dates without a time sit in a strip on top, and a line marks now.
- **Week** on a phone shows three days; swipe or use ‹ › to move three days.
- **Month** runs from the Monday on or before the 1st to the Sunday on or after the last day, with the days around it dimmed. A computer shows up to three items a day and "+N more", which opens the day in the agenda. A phone shows dots, and a tap lists the day under the grid.

The keys are t, ← → (or k j), a, w and m. The view is remembered on the device, the Calendar always opens on the current period, and the address keeps the view and date (`#calendar?view=month&date=2026-11-01`).

## Work hours

One setting for when The Machine works with you: on the dashboard under **Settings** (the gear at the top) → **Notifications** → **Work hours** (phone-friendly), with `assistant hours`, or as `work_hours` in `config.json`.

- **Work days** (default Monday to Friday): work to-dos (from `work:` sources) wait for a work day, and snoozed work and returning email threads come back on one. Personal to-dos keep their timing.
- **Messages from / until** (default 08:00 to 23:00): nothing is sent outside these hours, to Telegram or the phone; it waits until they start. Reviews keep running in the background. A range like 20:00 to 04:00 wraps past midnight.
- **Snoozes land at** (default 08:00): where Tomorrow, 3 days and 1 week land, and when a snoozed email thread comes back. A thread The Machine puts away after a reply never stays away past the to-do's deadline (or the day the reply promises): it is back the morning of the work day before, else that morning, and with neither left it stays in the inbox.
- **Evening digest** (`evening_at`, default 15 minutes before the end of the hours): on work days, what got done today and what's open for the next work day, the ways picked in its row under **Notifications**. Only on a day the owner was there (a dashboard visit, or a decision in the dashboard, Telegram, chat or voice), and nothing on a day without a to-do done or a meeting held.
- **Morning digest** (`digest_at`, default 08:30, at least 5 minutes after **Snoozes land at** so those to-dos are in it; a time set earlier is saved as that) and **time zone** (`timezone`). The installer takes this computer's time zone, and the dashboard offers the device's when it differs.

Saved from the dashboard, it takes effect at once and is written to `config.json` (the old file stays as `config.json.bak`).

<a id="card-chat"></a>
## To-do chat

### Opening it

Tap a to-do's title (on a phone; on a computer a click on it renames the to-do), its quiet **Chat ›** link (a dot marks a to-do that already has a conversation), its **Asked** note, or **See in chat ›** after a Change. The to-do opens as a conversation (`#chat=<id>`).

- A **Change** typed on the to-do stays on the to-do; the chat never opens by itself.
- Chat opens only from a to-do, on a tap (not on the tap that stops a scroll).
- The header holds back (to the to-do), the title and a ⋮ menu with the to-do's other actions and your task list (beside the chat on a wider screen).

### The thread

The thread runs strictly by time in a calm column about 720px wide. The Machine's and a coding agent's replies are plain text, your messages are soft pills on the right, and times show on hover.

In order, it shows:

1. **What the to-do is about:** who wrote it, how, and its first lines, with **Read the thread**. An email shows only its new text, with the earlier messages it quotes folded under **Earlier messages**. For a support conversation: what the other side asked, then a teammate's internal note. An internal note shows as a note, and never stands in for what the other side asked.
2. **The to-do itself**, as the Machine's first message: what is going on and, when it waits on a call, the question in one line ("Your call: …"), with the to-do's choices under it while it is open.
3. **Each run** while it runs: one quiet "Checked 5 things" line that counts along, the typing dots (with how long since the message after 30 seconds, and why it waits when the AI is busy or away), and the browser's picture while it uses one; nothing above the message box, where Stop takes Send's place, and never the to-do's "Making your change…" line or an echo of the message. A run whose own steps don't reach the conversation as it goes (Claude Code) shows its latest step beside the dots instead ("Reading the mail", the to-do's Preparing line, from its journaled tool calls), changing in place. Which one is told by the run's messages, not by the model: OpenClaw's own runtime writes every tool call down as it goes, whether on a ChatGPT sign-in, an API key or Azure. You can open the "Checked 5 things" line, with one row per kind of step and how many times ("Used the browser on example.com · 3"; a site, never an address, command or file), followed by what it said and the draft it left, inline with **Show what changed** against the draft before.
4. **Work handed to a coding agent:** your messages to it ("To Codex") and each answer, its files as chips.

The one open result (a draft waiting on you, an outcome summary or the to-do's question) is the only raised card. A draft that went out turns quiet with a muted "Sent".

The to-do's own text stays its status (where it stands, what is ready). An answer to your message shows only in the chat. What it did, or is still doing, is part of the to-do from then on: chat replies, later runs and the review build on it, so the next step never repeats finished work.

**Lines in the thread**

- A handoff to a teammate's Machine is a line with its time ("Handed off to Pat's Machine · 14:02"), then their answer when it comes ("Pat declined it. Their note: …").
- Back for a check-in with no answer, "No answer from Pat yet" sits under it, with Mark done, Snooze and Not needed instead of Do it. One that didn't go out says so, with **Try again**.
- A step without a draft (a calendar change, a merge) says when it didn't work or was canceled.
- Your own taps are small muted lines, verb first ("Chose Do it", "Snoozed it 5 times", "Sent to Sam · 10:21"), lined up with the right edge of your messages. A tap you took back within a minute is left out.
- Replies are redacted like Technical details and leave out the agent's bookkeeping. A learned skill shows only as "Saved to what I’ve learned" right under the reply’s text, linked to Learning, saved files as chips, and "Codex sent nothing" as a quiet note (left out when something went out after).
- A reply that left a page open in the Machine's browser offers **View in Machine browser**.
- A file a reply points to (a draft, sources) is a chip that opens it, never a bare title.

**Drafts that can't be sent from here**

A draft with no send path is the raised result itself, named for what it is ("Internal answer for Sam · Intercom note"). It shows only the draft, with its sources behind **Open**, **Copy draft** first and one line saying why. The to-do shows the same. A draft for a web page (a form, a post) isn't one of these: **Do it** leads, and the Machine's browser fills it in and submits it after that tap.

**Names and sources**

- Only the draft that went out says "Sent"; one canceled before it says "Not sent".
- A send names the person and the app ("Sent to Sam on Slack"), never a channel or ID.
- A small muted icon marks where a message came from (email, chat, calendar, note), on the to-do's source line too.
- That source line names the person ("Slack DM with Sam Lee"), never a channel handle or ID. When no name is known yet, it names only the app ("Slack").
- The person chip on a to-do uses their name as they write it elsewhere, not a lower-case chat handle.
- That chip is whoever sent the message the to-do is about, also when someone closer to you is on copy or in a meeting on it.

### Writing in the chat

At the bottom are a status line with its one way back ("Snoozed until Fri 09:00 · Unsnooze", "Done · Reopen", "Not needed · Reopen") and a one-line message box that grows as you type. There are no canned suggestions.

- You can ask about the thread, the people or the context, as well as change the draft. A question gets an answer and leaves the draft as it is.
- A message is a **Change** on that to-do: the same path, so the to-do's status, Telegram, outcomes and learning stay in step. On a snoozed to-do it brings it back; on a done to-do it reopens it first.
- It continues the to-do's session with a short follow-up prompt instead of the full to-do context.
- Approvals stay on the to-do's buttons, and you can't add files.

**Drafts are never sent in the same reply.** A draft written or changed in a chat reply is shown first, also when your message says what to do ("email Sam now"). You read it and tap Send, or say "send it" in a later message. The service checks this itself: the Machine sends for you only a draft that was on the to-do, unchanged, before the message that approves it.

A message you send from the chat shows on its draft: **Sending…** with a bar, then **Sent**, or why it didn't go out, with **Try again**. One line under it is the record: who it went to and when ("Sent to Sam · 10:21"). The to-do's buttons sit under that line, not on the sent message, since they are about what's left: **Mark done** when nothing is, **Do it** when the reply only promised the work ("Kept open for the work the reply promised").

Ask whether a message went out, and your Machine answers from its own outbox: whether it was sent, when and to whom.

### Live updates

- While a run goes, the view checks about once a second and shows the reply as it grows.
- A check that fails meanwhile (the Gateway busy with the run) changes nothing on screen. A chat whose replies couldn't be loaded at all says so once the run is over, and tries again a few seconds later.
- A refresh while you type keeps your text, caret and focus. A refresh changes only what changed: you stay at the end if you were within a line of it, else where you were reading, and anything you opened stays open.
- A snooze that has ended is back in Ready at once, also before the next refresh.
- When the Machine can't be reached, the top shows "Offline · updated 10:42" with the last to-dos (or "Restarting · retrying" during an update). It tries again quietly, as soon as the service says. An open page reloads itself after an update.

### Layout

- Long titles fit on one line (two on a phone) and fade out, with the full title on hover.
- On a wider screen the list and the chat scroll on their own and the page itself stays put.
- On a phone the chat is one screen-high column, as in the ChatGPT and Claude apps. The thread scrolls in its own space and the box stays at the bottom, on the keyboard when it's open, also while the address bar moves and in the installed app. The view respects the notch and home bar.

### How it reads the session

The service reads the session through the OpenClaw Gateway's `chat.history` with the pinned official client (`@openclaw/gateway-client`, installed by `npm ci` from `package-lock.json`), as its own operator device with read access only. It takes the source messages, your notes and taps, what went out and each run's saved result from its own database. The browser never talks to the Gateway or holds its token.

<a id="new-card"></a>
## New to-do

Add a to-do yourself:

- **New to-do** under Search on a computer, or press **N**, or open the palette and type "new";
- **+** in the top bar (it also offers New person, New organization and New project);
- **New to-do** in the task list on a phone.

Type what needs doing and press Enter; nothing else is needed. Optional chips: Work or Personal, a due date ("Friday", "in 2 weeks", "24 Oct"), a person or organization from the Graph, and an email to attach.

It is a normal to-do made by the same path as the review's (`card_new`), with the same buttons, chat, snooze, Done, projects and handoffs, and "by you" next to when it was added, under **Details**. Creating it sends nothing.

The next review fills it in (a cleaner title, people and threads, the next step, a draft prepared ahead), but never dismisses it or folds it into another to-do. Its title and body keep everything you said, and your words open its chat. If the review thinks it is the same as another to-do, the to-do asks "Looks like the same as … Merge?" and only your tap merges. When work on the other to-do has started (a draft, a run), your words become your note on it, so its draft takes them in.

<a id="rename"></a>
## Rename

Give any to-do your own title:

- Rename in a to-do's More menu or the chat's ⋮ menu;
- a click on the chat's title, or on a to-do's title on a computer;
- in the sidebar: the ⋯ on hover, a double click, a right click, or a long press on a phone.

Enter saves, Esc cancels, an empty title keeps the old one, up to 200 characters.

Or ask in the to-do's chat, like "Rename it to …" (up to 90 characters). The chat's header and the sidebar show the new title with the reply, and the reply says it renamed the to-do only when it did.

Your title shows everywhere the to-do does: the dashboard, Telegram (which edits its message), notifications and a Fleet handoff. Reviews and preparations keep updating the summary and next step, but never the title. **Reset to suggested title** goes back to the latest generated one. The chat gets a quiet "Renamed" line.

<a id="keyboard"></a>
## Keyboard

Everything on the dashboard can be reached from the keyboard. Keys never fire while you type.

**The palette:** **⌘K** on a Mac or **Ctrl K** on Windows and Linux (or **/**). Type to find an action, a page, a to-do, a person, an organization, a project or a message, then ↑ ↓ and Enter. Its **Messages** group searches everything the Machine read, the same search as the results page, and **See all results** opens that page. Recent commands come first. With a board on Projects, the palette also switches Projects between Board and List view. On a phone it is the search icon in the top bar.

**?** shows every shortcut.

**Go to a page:** **G** then a letter.

| Key | Page | Key | Page |
|---|---|---|---|
| **T** | To-dos | **J** | Projects |
| **C** | Calendar | **F** | Fleet |
| **P** | People | **L** | Learning |
| **O** | Organizations | **N** | Connections |
| **,** | Settings | | |

**E** opens the message search results, and the old **S** and **B** still work.

**In a list:** **J** and **K** move (in a chat: the next or previous to-do) and Enter opens.

**On a to-do:** **E** renames, **S** snoozes, **D** marks it done, **R** writes in its chat. **N** is a new to-do anywhere.

Nothing that sends, approves or posts runs from a key or straight from the palette. Review the email… only opens the Send dialog, and Hand to Codex… only opens the brief, where you read it and confirm.

For developers: a feature adds its own entries with `actionAdd({id, group, label, keywords, keys, run, when})` (`dashboard/shell-keys.js`; one without a key goes in `dashboard/shell-palette-actions.js`, which loads with the palette), and the palette, the keys and the ? sheet all pick them up.

## Do it

**Do it** queues a preparation: an isolated turn `agent:main:assistant-review-preparation-<job>` of your main agent with `USER.md`, `PREPARATION.md`, the to-do, your latest note and the full evidence.

The button is named for what its next step writes (`doVerb` in `dashboard/todos-cards.js`): **Write reply** for a reply (an email with `in_reply_to` or `thread_id`, a Slack thread, a quoted chat message, an X reply, Intercom, a doc comment reply), **Write email** or **Write message** for a new one, **Write it** for a doc, and **Do it** for anything else, for steps of different kinds or when no step is known yet. Its hover text says it only prepares.

- Up to `preparation_concurrency` run at once (what you ask for may go a little over it) and share the OpenClaw browser through a lease.
- A command the run waits for is stopped after 10 minutes (2 in a to-do prepared ahead and in a routine), so one that hangs doesn't hold the run. The run is told and carries on. A command given its own time (`timeoutSeconds`) keeps it, and setting `tools.exec.timeoutSeconds` in your OpenClaw config replaces this limit.
- The agent does the work and saves a short result with `prepare` (longer output goes in `memory/assistant/` in the workspace), or records a plain-language blocker.

**What comes back**

- A task it finds already done or no longer needed comes back as "Looks done already", with **Mark done** first. It stays open until you mark it done: your Machine's own judgment never closes it.
- When it only answered your question, explained or made a plan, the to-do says "Answered. Nothing done yet." and **Do it** leads again. With no draft, file or skill beside the answer it reads **Needs you**, not **Prepared**, on the card, in its notification and in the morning digest.
- When what it made can't be used until you answer (a proposal without its price, a draft with blanks), it reads **Needs you** everywhere, with the question as its line and **Answer** first; the draft stays on it. When it can go as it is and your answer would only improve it, it stays **Prepared** and its line says what is ready before the question. The run itself says which (`needs_first`). A question next to only a file, where it didn't say, reads **Needs you**.
- Emails come back as a draft with a **Send** button. Read result on the dashboard shows the draft too.
- In Telegram the to-do shows the draft itself (to, cc, subject, text), so **Send** there sends exactly that revision, and **Edit** opens it in the dashboard. A draft too long for the to-do, or one where you still pick the recipient, first shows a full preview and sends on **Send now**.

**Send later** (next to Send now, in the dashboard and the app only) keeps the approved message until the time you picked. If they write first, or it is over an hour late, the to-do comes back with the reason instead ([help](help/send-later.md), [how](architecture.md#send-later)).

**After a send**

- Sends go through the account's Gmail. The to-do then says who it went to and when, and moves to done (Undo or Reopen bring it back).
- A reply that only promises the work for later ("I'll send the files by Tuesday") keeps the to-do open instead, due that day, with the promise linked to it. The run marks such a draft (`still_owed`), judged by what it means, and the send review says the to-do stays open. That mark goes with the drafted words: an edit that changes them drops it, and right after the send the to-do stays open with its own date and no promise while a short background check reads the words that actually went out. If those words still promise work, the promise and promised day join the to-do on their own; if they do not, or cannot be judged, the to-do stays open until a later message shows the work done or the review of the sent reply records what it promises (matching across email and chat). Every message sent from one to-do keeps its own promise. With nothing else ready, the to-do reads **Needs you**, not **Prepared**: "Holding reply ready. Still to do: …".
- A handoff instead waits for the reply.
- A to-do with another send still waiting stays in For you.

**When a run stops**

- A run interrupted by a crash or outage resumes with its history instead of redoing finished steps.
- A run that fails, ends without a result, is cut off by a restart or doesn't finish within 35 minutes (it is stopped) is tried once more by itself, a minute later. Then the to-do says **Stuck**, with **Try again**.
- A run that can't start because the AI is down (a restart) waits for it and carries on by itself. After 35 minutes it stops waiting: the to-do says so and the run is tried once more once the AI is back.
- A run whose start can't go out at all (its message is too long, or its images aren't ones it can read) is **Stuck** right away and isn't tried by itself again. A to-do with a lot of history doesn't get there: what doesn't fit is left out, least needed first, and the run is told where to read it.
- A to-do stuck because its run failed (not a question, a Stop or a usage limit) gets one fresh try after the Machine updates (a new release or bridge), once per version, at least 15 minutes after it failed, in its same session, one at a time, outside quiet hours and within usage. Only those stuck in the last 7 days, never a confirmed step or a snoozed to-do.
- A to-do gets at most 2 automatic retries in all. More come only with something new for it: new messages, your words in its chat, **Do it**, or a sign-in or connection it waited on. **Try again** runs it once, without new automatic retries.
- A restart or an update never redoes a to-do that finished. Each run records why it started and how it ended (Activity). A run that saved its result gets a moment to end by itself, also when something new already waits for it.
- A to-do that finished keeps its result when its snooze ends. It is prepared again only when something new came in for it while it was snoozed. Unfinished work carries on as before.
- A confirmed last step whose run stopped (Stuck, a snooze) waits, paused, and carries on with **Try again** or when the snooze ends. Until then the to-do says in one line that it isn't done, why, and when it carries on, instead of the earlier result. That also holds when new work you asked for replaced that step ("not confirmed yet" when it may have gone through).

<a id="prepared-ahead"></a>
### Prepared ahead

When the review is confident you'd say yes, the work starts before you tap anything, and the to-do arrives done up to the one step that commits something:

- a reply arrives as a draft with **Send**;
- a form arrives filled in with **Submit…**, an invoice set up with **Pay…**, a booking picked with **Book…**.

That button shows what goes out (amounts, dates, names, text). **Confirm** runs only that last step, checks that it went through and reports back. Once it went through, the to-do is done, unless its messages asked for more or someone waits to hear from you: then it stays, with that reply ready to send. If the page shows something else by then, it stops and tells you instead.

- **A message in a web app** (a reply in a support inbox, a chat or DM): the to-do shows its exact text like an email draft. **Edit** in the Submit dialog (or Telegram) changes it. Confirm then types exactly the edited text, replacing the earlier draft on the page, and checks that it went out.
- **Files:** a file it uploads (a receipt with a reply) is listed in that dialog and opens from there. Confirm uploads exactly those files. When none are listed, it says it attaches no file.

If the work stops on something only you can settle (a question, a sign-in, another mailbox), the to-do arrives with **Needs your help**, the reason and its questions. **Answer** or **Try again** starts it for you and it carries on.

Nothing is sent, submitted, paid or changed before you confirm. Reviews can request drafts as they find work. Your Machine also checks the order in For you and keeps the first three eligible to-dos ready if usage allows. When you open the dashboard, it continues down the list in order for up to 15 minutes. It skips drafts already made from the same evidence.

**Do it** and to-do chat take priority while you're waiting for them. Background drafts pause and can continue later. A provider usage limit can still hold the work you ask for; a press of yours (**Do it**, a word in the chat) is then tried at once, one a minute (`pressed_at_limit`), and when it goes through, everything that waited goes on. Not at the end of Included AI's month. A review that has fallen far behind can also hold some drafts until it catches up.

The default is 24 drafts in 24 hours, including up to six started by rank. The last quarter is kept for urgent work or work due within two days. The rest goes mostly to kinds of to-dos whose drafts you use and direct asks. Included AI paces drafts and automated follow-ups together against 40% of the remaining monthly budget, spread over the days left. See `prepare_ahead`, `prepare_ahead_per_day` and `prepare_ahead_top` in [Configuration](configuration.md).

<a id="draft-on-open"></a>**When you open a to-do.** With `draft_on_open` on (off by default), a to-do that waits for your reply and has no draft gets one when you open it and stay on it for a moment. Only a plain reply is written this way, in one model turn: nothing is sent, no page opens and no tool runs. **Do it** pressed meanwhile joins the draft already being written. If the reply needs more than that, the to-do stays as it was and **Do it** works as always. Leaving the to-do doesn't stop it. The chat says “Writing the draft” while it does. It happens once until something new comes in (a try that failed may run again the next time you open it, three times at most), and counts toward the same 24 drafts. On Included AI it counts as the small turn it is, apart from the drafts prepared ahead.

<a id="draft-before-slack"></a>**While Slack is still being checked.** Slack lets your Machine read a conversation only every few minutes. When you press **Do it**, the draft shows as soon as it is written, with the line "Still checking Slack". You can send it right away. If Slack brings something that changes it, the draft updates and the chat says why. Once you edited it, opened it to send or sent it, it stays as you have it, and a short line in the chat says what came in. If the messages show it is done already, the to-do says so and you decide. Drafts prepared ahead don't wait for Slack: they use what is here already. When the work itself needs a conversation that wasn't read lately, the to-do says **Waiting for Slack…** and goes on within about 3 minutes.

**Far behind on reviews** (after a usage limit or a long pause), an AI plan's room goes to the reviews first. New to-dos still arrive at once, with **Do it**, but their drafts wait: until the Machine has caught up (newest first), or 15 hours at most (oldest first), one after another and as the usage budget allows. Urgent work, work due or closing within 2 days and a to-do you open don't wait. One you close, snooze, hand off or start yourself is no longer drafted ahead. With an API key, Azure, a local model or a working backup model nothing waits, nor in a new Machine's first day.

## The Machine fixes itself

The service keeps track of its own bugs and can fix them. Small fixes that prove themselves merge on their own and stay undoable for a day; everything else waits for your Merge.

### What it records

Every error raised in The Machine's own code (logged by a worker, or a thread that dies) is kept per code location and day:

- the exception type;
- its message, with quoted text, email addresses, links, long numbers and anything token-like taken out;
- the file, line and function, how often, and the code version.

Never arguments, values or message content. Trouble outside the code (a source or the network down, a full disk, a busy database) isn't recorded as a bug.

### How it reaches you

- The first `gateway` source turns them into `machine.fault` signals: the first occurrence of a day, then again at 3, 10, 30, 100…
- Each starts with a plain line: what failed, what you may notice, and whether The Machine can fix it itself. The code locations sit under Details.
- When an outside service failed (a 5xx, a timeout or a dropped connection, read from where the error came from), it says so instead: The Machine retries and nothing is needed from you. No fix is offered or merged for it.
- A review suggests a fix when an error recurs or breaks something you rely on.
- A to-do about an error nobody acted on closes by itself once newer code has gone a day without it.

### Bugs only

A fix changes The Machine's code only for a bug: existing, intended behavior that is broken. That means an error or crash, wrong data, something documented or clearly intended not working, a regression, or UI that is unreadable, overlapping or unclickable.

- **Not a bug**, even when it says "broken": new or changed behavior, wording or a design that works as designed, a preference or nice-to-have, a new option or setting, anything that changes what The Machine does or decides, and anything that loosens permissions, privacy or sending rules. "The button is broken, it should also archive", "it doesn't support Outlook" and "the routines field is too small" are all requests, not bugs.
- **Unsure** counts as not a bug.
- **Judged by meaning**, never by words, in the same turn that makes the fix (no extra model call).
- **Not a bug:** no code changes. The to-do becomes a suggestion for you: what it asks for and why it isn't a bug.
- **Mixed:** only the bug part is fixed. The rest is named on the Merge fix as left for you.
- **Evidence:** a fix says which intended behavior is broken and where that intent shows: a file, line or test of the running code, or an earlier release. The service checks that place exists. A fix without a bug verdict and evidence can't be saved, so there is nothing to merge.

### Do it and Merge fix

- **Do it** never touches the running code (the plugin blocks that). The agent clones it into `fix_dir/<job id>`, finds the cause, fixes it, adds a test, runs the whole suite and commits.
- The to-do then has a **Merge fix** button with the summary, the files and the full diff.
- **Merge now** runs the tests again in that clone (`self_test`, by default `scripts/test.py`). It checks that neither the running code nor the fix changed since you reviewed it, and that the running code has no local changes. Then it fast-forwards the running checkout to exactly that commit, pushes it when the branch has an upstream (`self_fix_push`) and restarts the service, along with the Telegram and Signal chat mirrors that run now. An undo restarts them the same way.
- Anything off means nothing is merged, with the reason on the to-do. A fix whose base moved has to be redone.
- `send_now` can't approve a merge; only the small proven-fix exception below is automatic.
- A change to the OpenClaw plugin takes effect after `openclaw plugins reload personal-assistant-bridge`.

### Merging by itself

A fix to one of its own recorded errors merges without a tap when it is small and proven:

- at most 3 Python files of the service and 50 lines besides the tests;
- a new test that fails without the fix (checked on a copy of the old code);
- no changes to the plugin, `AGENTS.md`/`PREPARATION.md`, the database layout or the config;
- one a day at most;
- a second check agrees. Last, after the tests, one model turn of its own that never saw the run reads the problem, the fix's bug evidence and the diff. It must say it is a bug and the diff only restores the intended behavior. Not a bug, more than a restore, unsure or no answer: it is parked for you and never merges by itself. **Merge fix** stays your call.

The to-do says it merged and has **Undo merge** for 24 hours, which reverts the commits, pushes and restarts. It undoes itself when the merged version records the same error again, or any new error within the first hour.

- `self_fix_auto: false` turns it off; anything that doesn't qualify keeps the Merge fix button.
- A fix that merged by itself stays on this machine. It isn't pushed upstream (often the public project) unless you set `self_fix_auto_push: true`, and the to-do suggests pushing it or opening a pull request.
- A later push never carries along commits that aren't upstream yet, and an undo is pushed only when its fix was.

## The computer's own logs

On Linux with systemd, the Machine health source also reads the computer's own logs (`machine/system_logs.py`) every 30 minutes, to explain and fix problems on the computer itself.

- **What it reads:** `journalctl --user` for the owner's own session and units, filtered to systemd's own records (a restart was scheduled, a unit ended with a result, a process dumped core) over the last 24 hours, at most 3,000 of them. It also reads how starts ended for units that failed 3 times, and for scheduled jobs with a recent failure or an open to-do about repeated failures. `coredumpctl list` only when that journal has no crash records. On Omarchy also `hyprctl configerrors`. No sudo, never the system journal.
- **No log text:** it reads only structured fields (unit, result, restart count, program name, signal). A crash's command line, cgroup and working folder are read only to tell a browser's helper, a headless test browser or a developer's run apart and to name a script, and are never kept.
- **Developer, test and agent runs stay quiet:** a crash under a coding agent's unit or cgroup (unless the agent itself crashed), of a test runner or test file, or of a program or working folder in a temporary or cache folder (not an AppImage's `/tmp/.mount_*`) makes no to-do. A script's crash is named by the script (`machine/backup/core.py crashed`), not its interpreter.
- **Real problems only:** a unit that restarted 5 times within an hour, one systemd gave up on (`start-limit-hit`), one killed for memory, one that failed 3 times in a day and has not run well since (a run that finished well after the last failed one means it is fine again), one still failed an hour after its last failure, and a crash dump of a program's main process. On Omarchy, a Hyprland or bar crash and Hyprland settings errors get their own words and Omarchy's commands. Routine restarts and single failures stay silent, as the Gateway source has done since October 10, 2026. A failed unit nobody asks to run is not down: `systemctl --user show` says it is not enabled and no other unit wants, needs or triggers it (as when a newer unit took over its job), so it gets no "is down" or "stopped after failing to start" to-do and no restart.
- **Scheduled jobs:** a unit started only by a timer is not down if systemd says the timer is waiting and has a next run. Two failed runs in a row within the journal window, or the usual three in a day, bring a repeated-failure to-do. Its next successful run closes it, even if the unit is inactive afterward.
- **To-dos:** each finding is a to-do with the cause in plain words and the command that shows why, except a restart loop, whose chat reads the journal when asked (`assistant doctor` still prints its command). A unit The Machine runs for a connection (`the-machine-<account>.service`) is named by its service, as in "Signal keeps restarting", never by the unit. Nothing runs by itself.
- **Do it:** when a finding has a safe, known fix, its to-do offers Do it, which runs only that command once and saves how it went as the to-do's result, in its chat: `systemctl --user restart <unit>` for a failed unit of the owner's own (never The Machine's own units or the OpenClaw Gateway), or Omarchy's `omarchy-restart-shell` for a bar crash. Its output is never read. A chat message on the to-do is an ordinary AI turn. One that didn't work offers Do it again.
- **Fixed itself:** a service that restarted or failed often but is up again (`systemctl --user show` reads since when) brings no such to-do once it has run 30 minutes since its last failure (`HEALTHY`; longer when its failures came further apart), or right away when its failures were one short burst, as in a network drop. An open "keeps restarting" or "failed 3 times" to-do closes itself after the required uptime ("Running fine again."), unless the owner is chatting in it.
- **No longer failed:** every Machine health sync checks whether units with a down to-do are still listed as failed. If a unit has started or been reset, the to-do closes even if the sync has no new findings. Full journal scans still run at most every 30 minutes.
- **Quiet:** the same problem comes back at most once in 14 days and never while its to-do is open; at most 2 new ones a day. `assistant doctor` lists the same findings, scrubbed like learnings, since bug reports carry its output.
- **Elsewhere:** macOS, Windows, WSL without systemd and other systems without journald read nothing; `assistant doctor` says why.
- **Hosted Machines:** no scan and no to-dos. The server and its services are The Machine team's to keep running; the server's own agent reports a service that keeps restarting or runs out of memory to the team.
- **Off:** `"computer_logs": false` in config.json.

## Command line

`assistant` (linked by the installer; code in `cli.py`) talks to the running service with the local API token. `busy`, `connect`, `doctor`, `export`, `import`, `message-key`, `service` and `support-bundle` work on this machine's files and also run while the service is down. Every command takes `--json`.

| Command | What it does |
|---|---|
| `assistant tasks` | Outstanding tasks; `--later`, `--done` or `--all` for the other tabs. One that looks done is under Done, as on the dashboard |
| `assistant show <id>` | One task (a unique ID prefix is enough) with decisions and evidence; `--full` keeps long evidence whole, `--no-evidence` leaves it out |
| `assistant promises` | Open promises, yours and those made to you; `--all` adds the ones closed in the last two weeks |
| `assistant search "<text>"` | Full-text search over all sources; `--account <id>` (repeatable) narrows it, `--limit` (20) |
| `assistant events --account <id> --ids 12,13` | Specific signals, or `--query` within explicit accounts |
| `assistant sources` | Connection health per source |
| `assistant look-back clear` | Takes back what the look back over older messages made and you never touched: how many, and with `--yes` for real, once `look_further` is off. To-dos you did something with stay, and so does what you said no to |
| `assistant reviews` | Review backlog and recent runs |
| `assistant check` | Check now: every source reads now and a review of what came in starts, as **Check now** on To-dos does; `--wait` waits and says what it found |
| `assistant busy` | What runs right now: agent jobs, sends, confirmed steps and preparations being worked on, and the background runs: reviews of new messages, learning about you, routines and other runs of The Machine's own engine. A background run that was cut off stops counting within the hour, also with the service down. Exits 3 while something runs, 0 when a restart or update cuts nothing off. A run that stopped (Stuck, Needs your help, snoozed) isn't running |
| `assistant learn older --messages 1000` | Reads that many more of the messages you sent, once, for what they say about you: those no learning has read, most from one-to-one personal chats, then personal mail, groups and work, spread over people and years. In the background over about a day, after checks and Do it runs. `--status` shows counts only (messages read, from how many chats and which years, facts kept per kind, known already, tokens), `--stop` ends it and keeps what it learned, `--undo` removes all of it. Nothing starts it but this command |
| `assistant learn older --source ai-chats --most 1` | The same for what you typed to ChatGPT and Claude, never their answers; what it learns stays yours only. `--estimate` first says how much is new and what it would cost, without sending anything; it stops at the price you give, 5 dollars at most (1 when you name none). Run again, it reads only what is new. `--status`, `--stop` and `--undo` work for these chats alone |
| `assistant activity` | Counts per day of the last 7 days: to-dos shown, opened, done and snoozed, how many The Machine closed itself and how many of those you opened again, and how many you closed or left open after writing in their conversation yourself. Under it, per week, how many of the to-dos made were worth it, by where they came from and what made them. Numbers only; read-only, also while the service is down |
| `assistant drains` | What you do again and again, the ten most frequent of the last 56 days (`--limit` for more): writing again to someone who didn't answer, the same mail, answer, forward or to-do, and Do it with the same skill, each with how often and in how many weeks. Only counts while `time_drains` is on ([Configuration](configuration.md)). With `takeover` on, the kinds of work these are come first, Work only, such as following up on a quote, for how many people and how they come back, and above them what became of the ones that are prepared each time. With two of Trello, Shortcut and Salesforce connected for Work it also counts how often the same thing was changed in both within a day. Read-only, also while the service is down |
| `assistant changes` | How many bookings, calendar events and promises changed in the last 30 days (`--days`, at most 120), and how many of those touched something else, such as a hotel that no longer fits a later flight. Where it reads messages for that: how many it read, and how many never as the budget was used up. Once it is on: how many to-dos it made, what the check refused and why, and how many lines were sent or not needed. Counts only, no names; read-only, also while the service is down |
| `assistant feedback` | Recent decisions and written feedback |
| `assistant prepare <id> --file brief.md` | Save a short preparation (at most 1,000 characters) on an accepted task; `--body` instead of `--file`, `--next-action` for an exact draft |
| `assistant meeting-notes --event <id> --file notes.md` | Put notes (or with `--field transcript` a transcript) in Markdown on a calendar meeting, where the Calendar shows them and reviews use them. `--append` adds below what it has, `--remove` takes them off. `--day 2026-10-28 --query board` lists a day's meetings with their ids; `--event <id>` alone prints its notes |
| `assistant preview` | Before activation: one review of the last 7 days; prints the to-dos, sends nothing |
| `assistant details "<name>"` | Where a person's or organization's details come from: every source's value with its day and message, what it was before, and why it changed. `--all` also lists changes of a source whose value isn't shown. Needs `detail_sources` on. Read-only |
| `assistant roles` | Your agent reads the first and latest messages with your closest people and notes what each is to you in the Graph (also the last step of `assistant profile`; `--again` to run it again right away) |
| `assistant profile` | Your agent drafts how you write and what matters to you from your own messages, and notes what your closest people are to you in the Graph. The draft is saved to `USER.md` only after your yes, within the 4,000 characters OpenClaw loads (`--again` for a fresh draft, `--all` to keep every line, `--yes` to save without asking) |
| `assistant connect [<source>]` | Set up or redo a source (sign-in or key, IDs, a test read, first sync). Without a source, lists what still needs connecting. `--account <id>` picks or adds one of several |
| `assistant hours` | Your [work hours](#work-hours); `--days mon-fri --start 08:00 --end 23:00 --morning 09:00 --digest 08:30 --evening 22:45 --timezone Europe/Brussels` changes them and restarts the service (`--no-restart` only saves) |
| `assistant telegram status\|on <id>\|off\|hand-over\|take-back` | Telegram is optional: turn to-do delivery there off (to-dos then reach you through the dashboard app) or back on. `off --remove-bot` also deletes the bot and its token from OpenClaw. `hand-over` and `take-back` are only for whoever runs The Machine's own bot for everybody: they move its token through a pipe and never show it |
| `assistant doctor` | Checks the service, OpenClaw bridge, Telegram approval, every source, reviews, dashboard and `USER.md`; every problem comes with its fix. Exits 1 when something is broken |
| `assistant service status\|start\|stop\|restart\|logs` | The background service (systemd on Linux, launchd on macOS); `logs -n 200`, `-f` |
| `assistant report-bug "<their words>" --summary "<one sentence>"` | Writes up a problem with The Machine the owner told an agent about and prints the link that opens **Report a bug** with it filled in. Nothing is sent until the owner taps **Send** |
| `assistant ai chatgpt\|claude\|anthropic\|openai\|google\|mistral\|openrouter` | On a Machine without OpenClaw: which AI it uses, as under Settings, Model; without a name it says which one. A key is asked for on a line that doesn't show it, or read from stdin; a new choice is kept only when it answers a short question |
| `assistant openclaw status\|off\|lean\|sign-ins\|unused\|back` | Turn OpenClaw off on this Machine once nothing here needs it, leave it only the ChatGPT sign-in (`lean`), leave it to you alone (`unused`), or bring it back (`--now`: at once, also when work goes on, which is cut off then); `sign-ins` gives the link where The Machine signs in to your tools itself, which can be done before; `status` says what still needs it, and what does less without it (`off --yes` accepts that) ([Operations](operations.md#without-openclaw)) |
| `assistant support-bundle` | Versions, doctor and recent logs in one file to send when asking for help, with keys and tokens taken out ([Operations](operations.md#operations)) |
| `assistant message-key status\|to-keyring\|to-file` | Where the message key is kept ([Configuration](configuration.md#the-key-in-your-keyring-linux-desktop)) |
| `assistant enrich [domain]` | Organization and work contact data from your enrichment service: status, or look up one domain now |
| `assistant backup status\|setup\|now\|check\|key\|restore` | The built-in nightly backup with restic, off until `setup --repository <where>`, which shows a recovery key once (`--save <file>` writes it to a file instead); `key` makes a new one; `restore` puts the newest snapshot back on a clean install with that key (`--snapshot`, `--earlier-key`). See [Configuration](configuration.md#backup) |
| `assistant export` | Everything The Machine knows and how it is set up, in one encrypted archive, with an export code it shows once (`--keys` adds your keys, with a passphrase you pick instead; `--estimate` only says how big; `--out` picks the folder). See [Moving to another computer](operations.md#moving-to-another-computer) |
| `assistant experience <id>` | What is kept of the experience behind a to-do (seen, proposed, shown, decided, executed, outcome, learned) and every piece that is not, each with its reason. Read-only. `--as-of` shows only what was written by a day or a time; `--detail` adds each tool call. See [The experience behind a to-do](intelligence.md#the-experience-behind-a-to-do) |
| `assistant experience-situation <message id>` | One situation from a message outward: its conversation, every to-do built on any of its messages (each read as `assistant experience` reads it) and what a review made no to-do of, with its reason. Read-only; `--as-of` and `--detail` as above |
| `assistant experience-coverage` | How many of each kind of gap the to-dos' experiences have, in numbers only (`--as-of`, `--limit`). Read-only |
| `assistant admin count` | How many of your messages of the last thirteen months may be about a purchase, a subscription or a utility, and about how many tokens and days reading them takes (the `admin` setting, off). Numbers only, read-only, no model call |
| `assistant careful-names` | How many people the `careful_names` setting (on by default) tells apart: by what says they are two, and what moves with them. Numbers only, read-only ([One name, two people](intelligence.md#one-name-two-people)) |
| `assistant journal-scan` | How many kept tool calls and run evidence rows hold a secret, a one-time code or a signed link, in numbers only (`--limit`). Read-only: rows stored before `journal_scrub` stay as they are ([Retention](operations.md#retention-and-local-copies)) |
| `assistant export-knowledge` | What The Machine learned, as Markdown, JSONL and CSV files for another AI, in a zip (`--out` picks the folder; `--folder` writes a folder instead; `--messages` adds message text; `--private` adds private and Careful content; `--encrypt` asks for a passphrase). See [Knowledge for another AI](knowledge-export.md) |
| `assistant import <file>` | Put an export back on a fresh install (asks its export code or passphrase) and list what to connect again; `--force` replaces a setup that already has sources, keeping a copy |
| `assistant open` | Open your dashboard in this computer's own browser, without Tailscale. `--link` prints the link instead, which works once, for 2 minutes; `--sign-out` signs every browser on this computer out; `--if-browser` (the installer's, at the end of a first install) does nothing on a computer without a browser. Not tested on macOS or WSL yet ([On this computer](architecture.md#on-this-computer)) |
| `assistant passkey` | Add a passkey for this Machine's address for AIs, in a browser on the computer it runs on, so you can let an AI in from any browser, without Tailscale ([A passkey](ai-connections.md#a-passkey)). `assistant passkey reset` removes them all; connected AIs stay connected |
| `assistant pair` | Pair this Machine with your account, as **Set up** under **Get your address** does: opens the page there, shows the code to compare and waits until you confirm ([Pairing](ai-connections.md#pairing)). Already paired, it says so and changes nothing. `--label` names it there; `--json` prints one line per state |
| `assistant unpair` | Unpair this Machine from your account, as **Unpair this Machine** in Settings, Account does. It asks first (`--yes` skips the question; `--json` prints the result) |
| `assistant fleet-pair <code>` | Pair this Machine with your account for a [Fleet](fleet.md), with a code from that account; `--label` names it there |
| `assistant skills` | Skills your agent follows: yours, proposed and shared ones (edit them in Learning, Skills) |
| `assistant task-import '<link>'` | Add a task someone sent you by email, from its link (opens your dashboard to confirm) |
| `assistant raw <action> '<json>'` | Any other non-owner service action |
| `assistant office-check <files>` | Check that Excel, Word, PowerPoint and PDF files open before they are uploaded or attached: the package, its XML and the namespace prefixes Excel needs. LibreOffice opening a file is not enough; it forgives what Excel refuses |
| `assistant xlsx-set <from.xlsx> <new.xlsx> B2=2025-03-31 C3=42` | A new Excel file from an earlier one (last month's invoice) with some cells set. Everything else stays byte for byte, a date keeps its format, formulas are never overwritten and recalculate when it opens, and the result is checked before it is kept |

Used by the agent during a preparation, not by hand: `attachment` (an email's attachments, read-only, or one saved for the run), `doc`, `doc-find` and `doc-draft` (a doc's text, docs that match some words, and a check of a doc draft; see [Doc writes](#doc-writes)), `note-find` and `note` (the owner's Obsidian notes and Notion pages in the to-do's area, and by title Notion pages never synced; see [Sources](sources.md#obsidian)), `page-new` (with `living_pages` on, a private page the owner asked for in a to-do chat, in any language; see [Pages](help/pages.md)), `connector-build` (with `own_connector_writer` on, how a hosted Machine's agent has a new connector written: the request as JSON on stdin, then `--state <job>`), `skills-propose` and `skills-found`. `office-check` and `xlsx-set` are for preparations too, and work by hand.

## Message actions

Each of these goes through the same approval path as email: the owner reviews and confirms, and an unclear outcome is checked, never resent.

### Slack messages and hand-offs

A Do it result can carry a Slack direct message from your own Slack account (as you) to one person, named by Slack `user_id` or work email, with their name.

- `SlackTransport` in `next_actions.py` is separate from the read-only Slack source. It can only look the person up (`users.info`, `users.lookupByEmail`), open the DM, post one message and read that DM back.
- Before sending, it checks that it's an active person, not a bot, and that it's the same person: the Slack user ID the to-do targets, the direct message with that ID, and a name that is theirs (their Slack name, display name or handle, a first-name handle too, or a name your people graph knows them by). A different user ID or someone else's name blocks it.
- An unclear outcome stays uncertain and is checked by finding exactly one message from you with that text in the DM. It's never resent.
- Sending needs a Slack connection that can post as you.

**Hand-offs:** `delegate:true` (on Slack, or an email to one address) hands the task over. After the send, the to-do is snoozed for `wait_days` (default 3; a weekday at the snooze time, 08:00 by default; sooner for a deadline still ahead) with a watch on that person. When they reply (in that DM, or in that email thread or to that email, from any address of theirs; never an out-of-office or someone else in the thread), the to-do closes itself and their reply is reviewed as an answer to the to-do. Without a reply it comes back saying so.

For a teammate in your Work Fleet, the result is a Fleet handoff instead (`kind:handoff`, the message written to them). Its **Hand off** button opens the [Fleet handoff](fleet.md) form with that message, and nothing goes before you send it there.

### LinkedIn messages

- The `linkedin` action either replies in a conversation from the task's own LinkedIn signals (`conversation_id`, from the account the message came in on, whatever the to-do's area; filled in when there is only one), or writes to a profile slug you gave (`profile` plus `to_name`, from an account in the to-do's area).
- When you press Send on a reply into a conversation, in the reply window or on a to-do's draft, the bundled reader checks the signed-in mailbox and sends the approved message in one visit. It reuses its neutral tab for the next reply. A new message to a profile and scheduled sends still resolve the recipient in a separate preview. A profile whose name doesn't match `to_name` blocks the send.
- The reader uses the job ID as token and records its intent before the one write (fsynced, token admission locked). It never repeats a write with that token.
- An unclear outcome stays uncertain and is checked through `linkedin_inbox.py verify` by exact message identity, not by matching text or time. Missing or damaged send evidence stays uncertain and is never resent by itself: only the owner's own Send again sends it once more, after another look.
- A busy browser just waits.

### X replies and DMs

These go through the same signed-in x.com session the X source reads with.

- The `x` action either replies to a post from the task's own `x.mention` signals (`reply_to`, its tweet ID), or answers in a DM conversation from its `x.dm` signals (`conversation_id`), from the account the signal came in on.
- Plain text, no media. At most 280 characters for a reply (links count 23, as on X; 25,000 with `long_posts`) and 10,000 for a DM.
- Send shows the account, the post replied to or the conversation, and the text. The bundled reader checks an immediate dashboard DM during the same visit it sends it. Public replies and other sends still resolve the target in a separate preview without writing.
- `XTransport` then runs `x_inbox.py send --yes` with the job ID as token.
- **A reply** goes through X's own composer (`x.com/intent/post`). The tab first checks that the composer holds exactly the approved text for the approved post, then clicks Reply once, and blocks every other post request.
- **X's new web app:** an account X shows its new web app can't reply through The Machine yet: the send stops before anything is written and says so. DMs send as before.
- **A DM** goes to the DM inbox API (`dm/new2`) with a request ID derived from the token.
- The reader logs its intent before the one write (fsynced, in `~/.local/share/x-inbox/sends.jsonl`) and never sends a token that is already in the log. It switches accounts only under its run lock and always switches back.
- An unclear outcome stays uncertain and is checked through `x_inbox.py verify` (the returned post ID, else that account's reply to the post with the same text; for a DM the request ID). Never resent by itself: only the owner's own Send again sends it once more, after another look.
- Encrypted X Chat conversations are refused.
- By hand, `x_inbox.py send --handle <h> --primary <p> --reply-to <id> --text '…'` only previews; `--check` also fills X's composer without posting; only `--yes` sends.

### WhatsApp messages

The owner presses Send in the conversation or on a to-do draft, never `send_now`.

- The `whatsapp` action replies in a chat from the task's own `whatsapp.message` signals (`chat_id`, from the account the message came in on). Text of at most 4,000 characters, or one file (`attachments`, stored and checksummed like an email's, up to 18 MB) with an optional caption of at most 1,024. The send dialog and the Telegram preview list the file.
- WhatsApp and Signal to-do drafts quote their source message only when someone else has written in the same chat since. Messages typed in the conversation don't quote earlier messages.
- When the owner has WhatsApp, Telegram or Signal linked, the Do it prompt says so (`chats_prompt`): messages there go out as this action, never through the app's web version in the browser, and the run never asks the owner to link or scan a QR code for them. Telegram and Signal carry text only; for a file there the run says so and offers WhatsApp or email.
- When the owner says they talk to that person on WhatsApp, a to-do from another channel switches to their existing chat. The action names the owner's WhatsApp account and the `chat_id` (checked against that account's messages, else `wacli chats show`) or `to_name` (looked up with `wacli chats list --query`, which must match exactly one chat).
- Excluded chats and new numbers are refused.
- `WhatsAppTransport` checks read-only first (the linked number still matches `identity_sha256`, the chat is in the store). Then it makes the one writable wacli call, `wacli send text --to <chat> --message …` (a file: `wacli send file --file … --filename … --mime … --caption …`, from a private copy of the approved bytes that is deleted right after), without `--read-only`. Every other wacli call stays read-only. With the sync running, wacli hands the send to it.
- wacli has no send token, so an unclear outcome stays uncertain. It is checked by finding exactly one message from you with that text (a file: a media message with that caption and file name) in the chat, newer than the saved pre-send message inventory and dispatch time. It's never resent.
- A busy store waits.

### Intercom replies

Only from a to-do: the owner's Send, never `send_now`.

- The `intercom` action replies in a conversation from the task's own `intercom.conversation` signals (`conversation_id`), at most 10,000 characters of plain text, with files in `attachments` like an email's (at most 10, 18 MB together). File types Intercom blocks in every workspace are refused when the draft is saved.
- A reply stays in the conversation it answers, files too. An email to that customer (To, Cc or Bcc) is refused unless the owner clearly asked for another channel (`by_email`), and they are never among the recipients offered to pick at Send.
- It goes as the owner's own Intercom admin, with a reply token in a credential file of its own (`reply_credential`, with `reply_admin_id` and `reply_admin_name`).
- Only the owner's own Sign in with Intercom sets these: on a hosted Machine's setup page, or on a paired self-hosted one's dashboard (Connections, Customers). `onboarding.enable_replies` checks the token's workspace on `GET /me`.
- A pasted token only reads, and a token shared through a Fleet only reads, even if its app could write.
- The connector allows one write: `POST /conversations/<id>/reply` with `type: admin`, `message_type: comment`, the owner's own `admin_id`, the body and, when the draft has files, `attachment_files`: the bytes inline, exactly the approved ones (name, type, size and SHA-256 each checked again), and no other field. `attachment_urls`, notes, assigning, closing and tags are refused before any token is read.
- `IntercomTransport` checks first, read-only: the reply token is still that admin in that workspace, and the conversation exists. It then sends once.
- Intercom has no send token, so an unclear outcome is checked by finding exactly one new comment from that admin with that text. It is never resent. A later try by the owner first looks for the earlier one. Once the comment is found, its id is kept as the receipt: nothing offers a retry again, also when a later read fails. When it is there without its files, the to-do says so.
- The text and its files go in one request. When Intercom refuses a file, the to-do says so, nothing goes out, and it doesn't switch to email.
- A follow-up's Intercom reply with files always waits for the owner, also with Send without asking.
- The to-do's events say "Sent as <name> in Intercom". A customer's answer brings the to-do back.

### Doc comment replies

Only from a to-do: the owner's Post, never `send_now`.

- The `doc_reply` action answers one comment from the task's own `docs.comment` or `docs.mention` events (`comment_id`), at most 4,000 characters of plain text.
- Only Google Docs, and only when the owner granted the separate `drive` reply consent. Without it, or on Word, the reply stays a draft with an Open link.
- The connector allows one write, `drive.replies.create` on that comment.
- `DocReplyTransport` reads the comment's replies first, posts once, and settles an unclear outcome by finding exactly one new reply of the owner's with that text, never resending.
- The to-do's events say "Reply posted in the doc".

### Doc writes

Only from a to-do: the owner's Create or Save, never `send_now`. Telegram links to the dashboard's review.

- The `doc_write` action creates a doc (`op: create`: a Docs connection, a title and plain text whose `# ` to `### ` lines are headings), or edits a doc of the task's own doc events (`op: edit`, up to 20 changes: replace text within a paragraph, add paragraphs after one or at the end).
- The owner sees the new doc in full, or each changed paragraph before and after.
- Saving the draft reads the doc and pins its version. `DocWriteTransport` (`machine/sending/doc_writes.py`) reads it again first and refuses when it changed, writes once, and settles an unclear outcome by reading the doc back.
- Google needs the `drive` opt-in for edits and `drive.file` for a new doc. Word needs Allow edits (`Files.ReadWrite.All`). Obsidian needs Edit notes you approve on its card (off at first); the desktop app writes the note, or the Machine for a folder or Obsidian Sync (a Sync setup that uploads).

Details per provider: [Sources, Doc writes](sources.md#doc-writes).
