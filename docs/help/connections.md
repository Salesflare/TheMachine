---
title: Connections
area: connections
summary: Your sources in one place: how each is doing, add a new one, or disconnect one.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
---
## How they're doing

The **Connections** tab lists your sources by kind, with **Sign-ins** and **Checks** below a line. On a phone, tap a kind to open it and **Connections** to go back. A kind with a source that needs you opens first. Each source is a row: how it's doing (Connected, Waiting for first sync, Reconnecting automatically, or Needs your help) and what came in lately. Tap it for its card and **Details**.

A failed sync that a later one made up for is shown in gray; only a failure that is still the latest one is shown as a problem, with when it tries again.

When a source needs you to sign in again, your Machine tells you once, within your work hours: "Gmail (sam@acme.com) needs you to sign in again. New mail hasn’t come in since Tue, Dec 22 at 14:10." Open it to land on **Reconnect**. If it still waits after 3 days, you get one reminder. Gmail and Google Calendar share a sign-in, so they are one message.

Trouble that isn't yours to fix, like a service that's down or a limit, is tried again by itself. After a day, a line in **Needs you** says so. A source that brought in nothing in 60 days, or that you paused, only shows here.

A connector your Machine built waits at least a minute between ordinary reads. It can read faster when it has more to bring in, then returns to its usual pace if several reads bring in nothing new. If its code stops working, for example after an update, only that connector stops. Its card says **Its code needs an update**: ask The Machine in chat to fix it, and it reads again by itself.

Its counts show everything it brought in, its [history](history.md) too, what came in the last 24 hours and what isn't checked yet. A calendar counts its events.

Each source is named after its account, the way the service names it: your address, an X profile, a Slack workspace, or whose Signal or Telegram it is. Under the name: **Work** or **Personal** first, plus the address or handle when the name doesn't already say it. Two sources of one kind with the same name also say what tells them apart, like Slack or X, or the workspace’s address.

Each source also says in one line what it brings in and, if it can act, that it acts only after you press **Send** or OK it.

## Add one

Open a kind (**Email**, **Calendar**, **Chat**, **Meetings**, **Docs and files**, **Customers**, **Projects and tasks**, **Code**, **Analytics**, **Other**) and pick a source under **Add another**, or below the list when none is connected yet. A catch-all comes last: **Other email** under Email, **Calendar link (ICS)** and **Other calendar** under Calendar. Exchange Server reads meetings, so it's under Calendar.

Each kind offers only its own sources. On a hosted Machine, **Email** also has **Connect Google**, **Connect Microsoft** and **Connect other email**, and every kind ends with **Missing a source? Ask for it.** While a source's form is open, only the form and **Back** show.

**Suggested for you** sits on top of **Connections** when your Machine sees a reason for a source, with that reason in one line: mail from Stripe, Zoom meetings on your calendar, messages that link to Google Docs, or a setup that didn't finish. The source also stays in its own group, marked **Suggested**. It counts these on your Machine; nothing leaves it. A connected source is never suggested.

Microsoft Teams shows twice: under **Chat** for its chats and under **Meetings** as **Teams meetings** for its meeting notes. Both use the same Microsoft sign-in, so connecting one connects the other.

A source you already connected says so in the list, with its account. Pick it to add another one next to it: its form says so and links to the one you have.

Fill in what it needs (a key, an address), pick **Work** with its company or **Personal** (mail and calendars ask only when their address doesn't say), and press **Connect**. A site like LinkedIn or X opens its sign-in in your Machine's browser and goes on by itself once you're in. GitHub, WhatsApp and Codex show a code to enter, and Telegram chats and Signal chats a QR code to scan.

If LinkedIn's sign-in gets stuck, choose **Use your Machine’s browser** to continue where you left off.

**Cancel** stops adding it. Left before it finished? Open **Connections** again, on any device, and it picks up at the same step. Once connected, your Machine starts reading it right away and shows how its first sync goes.

On a hosted Machine, sources with a sign-in of their own sign in right here: Google, Microsoft (Outlook, OneDrive and Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce and Trello.

Press its sign-in button, like **Sign in with Google**. The address or workspace you sign in with decides whether it's Work or Personal. The form says which, with **Change** next to it.

Where the sign-in doesn't say whose it is, like WhatsApp or GitHub, you pick **Work**, with your company's name, or **Personal**. WhatsApp starts on **Personal**. If a sign-in doesn't finish, **Try again** keeps your choice and signs in the same account.

After signing in, this form shows how it went. GitHub, WhatsApp, Codex, Telegram chats and your Android phone show their code here too.

If LinkedIn or X is still waiting for you to sign in, the other connection still shows its own code or result. Press **Back** from that form to pick up the waiting sign-in. If you try to add a different source that also runs its setup on your Machine, it asks you to finish or stop the waiting one.

On your own computer, the same sources sign in once your Machine is paired with your account: press **Pair this Machine** the first time. Some also have another way, like your own app or a key.

**Reconnect** on a source opens the same form, and so do **Reconnect** and **Finish it** in **Needs you**. On your own computer, `assistant connect` does the same in a terminal.

## Work or personal

Each source counts as work (for a company you name) or personal. Change it under **Details**: the menu lists each of your companies, **Personal**, and **Work, another company…**. **Guessed** means your Machine picked it from the address. Work to-dos wait for your work days. In a Work Fleet, your team sees the [client work you share](team-graph.md). Personal stays with you.

Google and Microsoft mail and calendars take it from their address when it's clear: a mail provider like Gmail or Outlook.com is Personal, your team's domain is Work. An address that carries the name of a company you already connected for work, like acme.io next to acme.com, goes with that company.

Otherwise it asks once, right after you sign in. **Change** sets it yourself. If its mail later says the other, the **Get more out of The Machine** to-do asks once whether to change it.

## Abilities

A source can bring things in (what comes in becomes to-dos), do things for your to-dos (read a doc, or send, reply or change something after your OK), or both. **Details** has a switch for each, in that source's own words:

- Mail: **Read mail** and **Send emails you approve**.
- Google Calendar: **Read events** and **Add and change events you approve**. The second only works when the [sign-in may write](google-calendar.md#what-it-can-do).
- Chats: **Send messages you approve**. Intercom: **Send replies you approve**.
- Docs and Notion: **Read comments and shares** (Notion: **Read pages and comments**) and **Open docs, make edits you approve** (Notion: **Open pages, make edits you approve**).
- Linear: **Read issues** and **Add and update issues you approve**.
- Todoist, TickTick, Microsoft To Do and Google Tasks: **Add and close tasks**.
- Obsidian: **Edit notes you approve**.

One stays on: to stop both, disconnect it. A chat, a task app and Obsidian only have the second switch: what they bring in always comes in.

With the first switch off, it doesn't sync. With the second off, your Machine never reads, drafts or changes anything with it. On Obsidian, **Edit notes you approve** is off until you turn it on.

## Remove one

Open the source, **Details**, then **Disconnect**. It stops reading. What it already brought in stays. Two exceptions, which the window says too: an Obsidian vault's notes go from your Machine, and so does its own copy of your Telegram or Signal chats.

To have that go too, choose **Disconnect and delete its data**, or **Delete data** later under **Disconnected lately**. It first says how many messages and to-dos go. A to-do that also rests on another connection, or that you wrote yourself, keeps its title and the files you added. Its text, draft and results go; a draft you changed or approved stays.

Something learned stays when you also said it elsewhere: on another to-do, in a chat or in a message that stays. Google Docs that read with a Gmail account stop with it, but keep what they brought in until you choose **Delete data** for them too.

Nothing changes in the account itself, or in what you shared with a Work Fleet. A safety copy stays on your Machine for 7 days, then it goes too.

Backups from before still have it: restoring one takes it out again, once the next nightly backup is made. If you connect the account again, it reads its last days again.

With a lot of messages it can take an hour: your Machine keeps working, and carries on after a restart.

On a hosted Machine, disconnecting takes a minute or two for Google Meet, Google Tasks, Slack, Zoom, Stripe and Salesforce. A Google or Microsoft account, which several connections can share, shows **Disconnect ↗** there, which opens your setup page. Google Docs, Microsoft OneDrive, Teams and To Do show **Remove ↗**, which opens their own row there.

**Disconnected lately** lists the connections whose data is still here, and the Google, Microsoft, Zoom, Slack, Stripe and Salesforce accounts you removed in the last 30 days.

Until the service confirms, it says Pending and keeps trying. A Google account shows once, also when Google Meet or Docs had a sign-in of its own. Each shows under its own kind: a Google or Microsoft account under **Email**, Slack under **Chat**.

## Saved sign-ins

For sites like LinkedIn or X, tick **Save for next time** when you sign in. **Sign-ins** then lists them, and when a site logs your Machine out, it signs back in with one tap. Passwords stay encrypted on your Machine. **Forget** removes one.

A site can keep several accounts, such as **Work** and **Personal**. **Save as** starts at the to-do's own side, and **Other name…** takes a name of your own. A to-do signs in with the account that fits it. When that isn't clear, the dialog asks once which one, and remembers it for that to-do.

**Sign-ins** lists each site once, with its accounts underneath: the username, and a menu with its side. Change the side there any time. Sign-ins saved before accounts existed show **Work or personal?** until you pick one. A to-do that used a sign-in picks again after you change its side.

**Import** brings in sign-ins from a password manager. Pick one:

- **LastPass**, **Bitwarden** or **Google Password Manager**: its export page opens in your Machine's browser, shown right in the dialog, as with a to-do's Do it. Sign in there, and your Machine clicks on to the export. One line says what's left for you, like typing your master password. LastPass emails a link to confirm the export: your Machine starts it once, opens that link itself when the mail reaches a connected mailbox within 10 minutes, and otherwise asks you to confirm and export again. On a phone the view zooms to where you type. If the page looks different than expected, the steps to finish by hand show instead. Your Machine picks up the file, reads it once and deletes it.
- **1Password**: export a CSV from the 1Password app on a computer, then choose that file. If 1Password's `op` is signed in on your Machine, it reads from there instead (LastPass's `lpass` too).
- **From an export file**: a CSV from 1Password, LastPass, Bitwarden or Chrome. Delete it once you're done.

Then tick which ones to keep. Your Machine never signs in to your password manager for you, never types or reads its master password and never shows the page to the assistant: you type the password into the page yourself.

A saved sign-in only goes into its own web address: the same site, `https`, and port. Not a lookalike address and not another subdomain.

## Checks

**Checks** shows how your Machine reads what comes in: recent checks, and what each one found. See [No new to-dos](reviews-paused.md).

Each connection has its own article in this section, with what it reads and what it can send.
