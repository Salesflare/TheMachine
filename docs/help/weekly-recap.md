---
title: Weekly recap
area: weekly
summary: Once a week, how your week went, what needs you and what is next, in one short message. On by default.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
---
## What's in it

One short message, to read in 20 seconds:

- One line on how the week went: how many to-dos were done, or that it was quiet, busy or your first week. After a week away it says how many to-dos can wait and how many can't. When a source stopped, it says since when nothing new came in.
- **Needs you**: at most three things. First a source to sign in to again, then what you promised and what is due, then what others owe you and what is ready for your OK. With Goals on, sometimes one very important goal that got no to-dos in 3 weeks.
- **Next week**: at most three, with what has a to-do or a date first, then your meetings with other people.

A quiet week is two lines.

## The whole week

Tap **See the whole week**, or the notification, to open Your week in the dashboard. Besides what the message says, it shows:

- What else needs you, and what else is on next week.
- Projects that got busier, and new people you know by name.
- **Still useful?**: a busy source that led to no to-dos (**Stop checking** or **Keep checking**), and a to-do you snoozed more than once (**Not needed**, **Do it** or **Keep**). Nothing changes until you choose, and **Undo** starts checking a source again.
- For The Machine team: learnings to share, if any wait for you. See [Share learnings with the team](share-learnings.md).

If you stop checking a mail system's sender, its delivery reports stay out of your Inbox and to-dos. Your Machine still notices [bounced addresses](people.md#bounced), so follow-ups can use an address that works.

## When and where

Once a week, on Friday after 16:00 in your time zone by default, and not on the day you set up The Machine. It comes on [Telegram](telegram.md), or as a notification titled "Your week" from the [phone app](phone-app.md) and the dashboard app. If text in notifications is off, the notification only says that your week is there.

Your Machine counts which kinds of lines you open, for four weeks, to put the useful ones first. The counts stay on your Machine and don't say which line it was.

## Turn it off

It's on by default. Turn it off in Settings › Notifications with the **Weekly recap** switch. If you turned it off, it stays off. On your own computer you can also set `weekly_recap` in config.json: `enabled` false with `chosen` true, and optionally `weekday` (1 to 7, Friday is 5) and `at` ("16:00"). See the [configuration guide](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
