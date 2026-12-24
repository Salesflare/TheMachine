---
title: Android notifications
area: connections
summary: The notifications and calls on your Android phone, through The Machine app.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
---
## What it reads

The notifications on your Android phone, through The Machine app. One-time codes stay out, and so do ongoing ones like music. So do new mail and chat notifications from an app your Machine already reads through its own connection, like Gmail, Slack or Signal, while that connection works. Calls, reminders and events from those apps still come in.

For an app with several accounts, like Gmail or Slack, only the connected account's stay out, when the notification's account line is exactly that account's address or workspace. Without a connection, or while it has a problem, they come in. Notifications that already came in stay.

Messages in your chat with your Machine's own Telegram bot are its own notices. They are kept, but never read for to-dos and never shown as where a to-do came from.

Notifications from other apps always come in, including WhatsApp, Teams, LinkedIn, X, Salesflare and Google Calendar, since their connections read only part of what they notify or can't tell which account a notification is for. Through the OpenClaw app, WhatsApp, Telegram, Signal and Discord stay out.

People who write to you on Messenger, Instagram or by text count in your Graph too, also when only the phone shows it. A full name that fits one person you know links to them. Otherwise the chat stands on its own, and you can merge it. When two people you know have that name, it links to neither. A first name, a handle or a text from someone new links to nobody.

Your own answers in those apps aren't in a notification, so your Machine never says you didn't answer there.

New message notifications from LinkedIn, X, Teams, and Intercom can ask your Machine to check the connected app sooner. When it can match a preview to a LinkedIn, X, or Teams chat, it shows it in the [Inbox](inbox.md) until the full message arrives.

### Calls

The Machine app can also bring in your calls: incoming, outgoing, missed and declined, with the number and its country, whether the caller hid it, the contact name your phone shows, the time, how long, and the calling app if it isn't the phone's own.

Calls are their own connection, apart from notifications: in the app, open **Connections**, then **Other**, pick Android calls and press **Allow call log access**. The app says what goes where, then Android asks for access to call logs. A phone that only sends its calls shows its notifications as off, and your Machine doesn't ask you to turn them on.

The last 30 days come first, then new calls in the background. Calls show in the timeline and link to people by their number. They go only to your Machine, never to the Network.

Calls come in on your phone's card in **Connections**, counted apart from its notifications. Android calls says Connected, with the phone's name, while that phone sends its calls. **Open its card** opens that card. If you turn off call log access, it stops saying Connected once the phone next checks in.

To stop, turn off access to call logs for The Machine app in Android's settings, or remove the phone. Calls already in stay.

## What it can do

It reads notifications and, once you say yes, your calls. It never opens or dismisses a notification.

### Messenger and Instagram chats

This is being tried out and isn't on for everyone yet. Where it is, open **Connections**, then Android, in the app on your phone and press **Turn on** next to Messenger and Instagram chats. The app says what goes where first.

- What comes in: the messages a Messenger or Instagram notification holds, with who wrote them and when, your own answers there included. Older messages, photos and files stay out.
- Answering: a reply you approve goes out through the chat's notification on your phone, from your own account. Text only.
- When it can't: once the notification is gone, because you read the chat or swiped it away, an answer can't go out from here. Your Machine then says nothing was sent and offers to open Messenger or Instagram instead. The same goes for a phone that is off or out of reach. A Machine you host yourself without our relay can't wake your phone: keep the app open on it when you send, or nothing goes out and the to-do says so.

Press **Turn off** in the same place to stop. Messages already in stay. It stops this phone only; the card names another phone that still sends its chats.

## Connect it

1. Install The Machine app from Google Play and sign in.
2. In the app, open **Connections**, then **Other**, pick Android notifications and press **Allow notification access**.
3. Turn on The Machine in Android's notification access screen, then go back to the app. The page then says Connected.

Notifications then come in as they arrive. When the phone is offline, the app keeps them and sends them later. The card is named after the phone's model and says Waiting for the phone until the phone first sends.

With a Wear OS watch paired to the same Android phone, install The Machine on the watch too for voice capture, your to-dos, and meeting notes. See [Wear OS watch app](wear-os.md).

### Or through the OpenClaw app

On a hosted Machine:

1. Install OpenClaw from Google Play on your phone.
2. In the dashboard, open **Connections**, then **Other**, pick Android notifications, press **Use the OpenClaw app instead**, then **Show a setup code**.
3. In the OpenClaw app, add a Gateway and scan the code. Back in the dashboard, press **Approve**.
4. Allow notification access when the app asks. Then turn on Forward Notification Events in the app's settings, so notifications come in as they arrive, not only at the check every 10 minutes.

On your own computer, pair the phone in the OpenClaw app, then run `assistant connect android`.

## Remove a phone

In the dashboard: **Connections**, open Android, then **Remove** next to the phone. It stops sending right away, and what it sent that wasn't read yet goes too. What it already brought in stays. To connect it again, open **Android notifications** under **Add another** in The Machine app on the phone. While the page says **Waiting for the phone**, **Try again** sets it up afresh.

## Phone not connected

Open The Machine app on the phone. The card says **Waiting for the phone** until it checks in, usually within a few minutes. If the card says notification access is off, press **Allow notification access** in the app again.

A phone paired through the OpenClaw app: open the OpenClaw app on it. A new phone needs pairing first:

- On a hosted Machine: press **Show a setup code** and scan it in the OpenClaw app, as in Connect it.
- On your own computer: run `openclaw qr` in a terminal, then scan the code in the OpenClaw app.

## Remove it

- In the dashboard: **Connections**, open Android, **Details**, then **Disconnect**. Every phone stops sending.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Remove it on the phone

Turn off notification access for The Machine app in Android's settings. If you connected it through the OpenClaw app, turn it off for that app, or unpair the phone there. For calls, turn off access to call logs for The Machine app.
