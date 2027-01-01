---
title: Notifications
area: settings
summary: What reaches you, where and when: only what can't wait buzzes, the rest is in one morning summary.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
---
Fewer notifications, or other ones? In **Settings**, **Notifications**, pick where each kind reaches you:

- **New to-dos**: only what can't wait, like something due today or urgent.
- **Results and questions**: a reply ready to send, a sign-in a task needs, a Fleet question.
- **Reminders**: snoozed to-dos, and replies you wait for, coming back.
- **Morning digest**: one short summary of your day. See below.
- **Evening digest**: what got done today and what's open for tomorrow. See below.

Each kind has a switch for **Phone** (the phone app, or notifications in a phone's browser), **Desktop** (the desktop app, or notifications in a computer's browser), **Telegram** once it's set up, and **Email** on a hosted Machine or one on The Machine Network. All are on, except the digests on Telegram. Phone and Desktop start as your old **Push** switch was.

A column with no device yet says **None yet** and its switches wait until one has notifications on. Under the table, each device says whether it's a phone or a desktop.

Your **Work hours** are in the same tab: work days, when notifications may go out, when snoozes land, the digest times and your time zone. See [Work hours](work-hours.md).

## Only what can't wait

A push, a Telegram buzz or an email goes only for:

- a to-do due today, or marked urgent;
- a reply someone waits for, drafted and ready to send;
- a task that needs you to sign in;
- a snooze coming back at the time you picked.

The very first to-do also gets a notification, once and without a sound, when your Machine's first look found nothing for you.

Everything else lands quietly on the dashboard (and silently in Telegram) and waits for the morning summary. On a day off only what's urgent or due today buzzes. At most 8 pushes a day. After 3 days without opening the dashboard, only the morning summary comes, until you're back.

## When it notifies

It checks whether you're actually using the dashboard, not just whether it's open:

- Using it (in front, and you clicked, typed or scrolled in the last 10 minutes): nothing buzzes. Telegram arrives silently. Opening or reloading it alone doesn't count.
- Away (in the background, closed, or idle for 10 minutes): a push goes a minute after you left, unless you came back and saw it. It goes to your phones, your computers or both, as that kind's row says.
- Nothing reached you 15 minutes later, and it can't wait: one email for it, at most one an hour. What you saw or handled is left out, and each to-do is in it once, as it stands now. Most days the morning summary is the only email.
- Reached means a notification showed on your phone or browser, or Telegram took the message. A phone that's off, offline or has notifications turned off doesn't count, and neither does Telegram while the dashboard is in use. Shown only on a computer, what's urgent or due today is still emailed: you may be out.
- No phone app, browser notifications or Telegram? The email comes for everything above.
- Telegram can't be reached: the push goes anyway, once, and Telegram is tried again by itself.
- A teammate hands you a to-do and your Machine has no phone or Telegram to reach you: one email with its title and a link, 15 minutes later if still unseen. **Email** for **Results and questions** turns it off.
- Your AI sign-in ends: one notice during work hours on the channels you picked for **Results and questions**. The push says what pauses. When your Machine has a setup page or dashboard link, the email gives you one **Sign in again** button. If your Claude sign-in has a known end date, its one email can come up to 3 days early.
- A source stops until you sign in again, or its access was taken away: one notice an hour later, on the same channels, with since when nothing new came in. Three days later, one reminder. See [Connections](connections.md).
- A LinkedIn sequence stops by itself: one notice that opens its to-do, and one reminder three working days later. See [LinkedIn](linkedin.md).
- Something else stopped by itself: LinkedIn connections or older messages not read for more than two days, a learned skill that switched itself off, or a phone or Mac that brought messages in and has been silent for three days. One notice on a work day, and one reminder three working days later.
- A routine whose last day passed is one line in the next morning summary.

If a phone's notifications stop by themselves, **Settings**, **Notifications** keeps it in the list with since when and how to get them back.
- Outside your work hours: nothing. The morning digest has it.
- A new work to-do on a day off waits for your next work day's digest time. The to-do shows when it will reach you, like Notification Mon 2 Nov · 08:30.

Progress and edits never notify. A newer result on a to-do you haven't seen yet updates it without a new notification. A burst buzzes once. The app's icon shows how many to-dos need you.

## The robot raises its hand

This is being tried out and isn't on for everyone yet. When work you asked for is ready, or is stuck on a question, the desktop robot raises its hand in place of the notification, without a sound. Beside it is what it found, or the question. It does the same for something you didn't ask for when that can't wait.

Work you asked for that can wait may raise a hand too, only in your work hours. Work that came to nothing stays a quiet line in your list. What you opened this way isn't repeated in the next morning summary, unless it's due that day.

**Show me** opens [Chat](main-chat.md) with the answer and the next step there. **Later** snoozes it for two hours. If you do nothing, the hand goes down and the to-do stays in your list.

It only happens on the computer you're at, in your work hours, and never while you're in a talk or using the dashboard. With a locked or full screen, while you present, or with the app closed, the usual way applies. So does a to-do whose text notifications may not show.

At most three a day; after that they're usual notifications. Leave three in a row alone and it stops raising its hand for a week.

## Buttons on notifications

Each notification has buttons for the next step. On the phone app:

- New to-do: Do it, Snooze, Mark done.
- Draft ready: Open draft, Snooze, Mark done.
- Result ready: Open, Mark done, Snooze.
- Needs your answer, stuck or a sign-in: Answer, Open or Sign in, then Snooze and Mark done.
- Reminder: Mark done, Snooze, Open.
- Someone still hasn't answered: Write a nudge, Snooze, Mark done. On iPhone the first says Do it.
- Morning digest: tap it to open.

A browser and Telegram show two of them. Fleet questions keep Answer once and Decline.

Nothing is sent, paid or submitted from a notification. A draft always opens first, so you see it before it goes. Open draft shows the to-do in your list with its draft in full. Do it only starts the work on a new to-do, and Write a nudge only drafts it.

On the phone app, Snooze and Mark done ask you to unlock first. In a browser the buttons open the dashboard, which does it. Snooze brings the to-do back in two hours, or tomorrow morning on a reminder.

Emails have Open links (and Snooze for what waits). They only open the dashboard.

Tapping a notification, or Open in an email or on Telegram, shows the to-do in your list, highlighted, wherever it is now: **Just done**, **Done**, **Coming back later** or another view. It never opens the chat. If the page hadn't caught up yet, it follows the to-do once it has. A notification about something else opens that: a page that is ready, a routine, a connection to sign in to again.

## The morning digest

It comes on work days at your **Morning digest** time, unless there's nothing to say. When that's earlier than **Snoozes land at**, it waits until 5 minutes after, so the to-dos coming back that morning are in it. **Preview** shows it without sending it.

When it can't reach you anywhere, like before your computer is back online, it tries again every 5 minutes, for up to 3 hours and within your work hours. The evening digest does the same.

By default it's a push and an email, short enough to read at a glance:

- a greeting with what matters today, like "Morning Sam, 2 replies are ready to send" or, for one to-do, "Morning Sam, ready for your OK: Send the order form". Only to-dos with a draft or result to approve count as ready; one that needs your answer first doesn't;
- the to-dos the greeting counts, each with an Open link, and what's due today; otherwise at most three things to do;
- to-dos you added yourself that wait on you, up to five, whatever the greeting counts;
- how many more can wait, and how long they take at your pace, like "12 more can wait, about 5 min to clear." To-dos that wait on your answer aren't in that time, and one that's due today but snoozed until later, or that The Machine is still working on, isn't counted until it waits on you. The count matches the to-dos waiting in your list.
- your meetings in one line.

Open shows that to-do in your list, highlighted, also when it's done or snoozed. A promise opens its to-do, or its own page when it has none yet.

The push says the same without links. Tap it, or the link at the end of the email, to read this digest again in **To-dos**. In Telegram it comes with a hello and a closing line, and **Open** under it does the same.

### As a story

This is being tried out and isn't on for everyone yet. With **Write it as a story** on, under **Morning digest** in Settings, **Notifications**, the digest you open in **To-dos** starts with a short story of your day: the one or two things that matter most and why, what moved since your last work day and what's coming. What it names is a link.

It doesn't name everything. The usual list is under it, and the notification and email stay as they are.

Work and Personal each have their own part, made from their own items only, so **Copy Work** never has anything Personal in it. With the **Work** or **Personal** filter on, you see and copy that part alone.

**Listen** reads it aloud with your device's own voice, so nothing is sent anywhere for it. **Stop** ends it. A device without a voice for your language has no button.

Your Machine checks every sentence against the to-dos and meetings it's about, and leaves out one that doesn't hold up. When too little is left, or the story isn't ready in time, you get the digest without one. The same on a day with one thing to tell, and when [Careful](security-levels.md) or **Text in notifications** hides to-do text.

## The evening digest

It comes once on work days at its time in **Work hours**, by default 15 minutes before **Until**, the ways you picked in its row above. It only comes on a day you were there: you used the dashboard, or made a choice on a to-do there, in Telegram, in chat or by voice. A day without a to-do done or a meeting held gets none.

It starts with the day in a count, like "Evening Sam, 4 to-dos done today", then a **Work** part and a **Personal** part. A part with nothing in it is left out. An alert about your Machine itself is in neither. Each has:

- **Done today**: up to three to-dos you or your Machine finished, then "+12 more" and the day's meetings, like "+3 meetings: Pricing call and 2 more";
- **Open for tomorrow** (on a Friday, your next work day): the first meetings and what's due.

It ends with how many to-dos still need you. Tap the push, or the link at the end of the email, to read it again, with **Copy Work** and **Copy Personal**. To stop it, turn off its row.

## Privacy

Push goes from your Machine straight to your device, encrypted for it. Email passes through The Machine's mail server and your mail provider. When [Careful](security-levels.md) hides to-do text in notifications, emails only have counts. Turn off **Email** for a kind to keep it off email.

Turn on push for a device in **This device**, or see [Install the app](phone-app.md). The [mobile app](mobile-app.md) gets a plain line through Apple or Google, then asks your Machine for the title and next step.
