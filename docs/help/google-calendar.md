---
title: Google Calendar
area: connections
summary: Your meetings, so you go in prepared and follow up. It changes nothing unless you tap.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
---
## What it reads

Your events from 7 days back to 30 days ahead, with repeating events filled in. Later days are read when you open them or ask about them, and an event The Machine adds is there right away. They show in the [Calendar](calendar.md) tab and help to-dos about a meeting. Files attached to an invite are kept as their title and link only.

## What it can do

Nothing on its own. It never answers an invitation, and it only invites people once you approve them by name and address.

If the sign-in may write calendars, you can add, change or delete an event without guests, on your own calendar or a shared one you may edit. Every change is your tap: in the [Calendar](calendar.md), or on a to-do that offers it.

**Connect Google**, **Sign in with Google** and `assistant connect calendar` ask Google for reading only. On your own computer, a `gog` sign-in you gave calendar write access yourself may write.

On your own computer, a to-do can also offer a change on another calendar in that Google account, one that isn't in **Connections**. It names the calendar and the account, and changes nothing until you tap. When you ask for the change yourself, your Machine can also make it directly.

With a sign-in that may write, you can also invite people from the [Calendar](calendar.md) form. The button says who gets an invite, or how many, and Google sends the invitations on that tap.

### Invite people from a to-do

This needs a sign-in that may write. Ask for it in a to-do, like "put this on Thursday at 3 and invite Sam". The to-do shows every guest with their name and address, and the button says who or how many: **Add and invite Sam**, or **Add and invite 2**.

Google emails them the invitation once you approve, not before. If the event's guests, time or title changed since, nothing goes out: the to-do says so, and you ask for it again.

- It can also add guests to an event you organize, or take them off. On an event that has guests already, nothing else changes from a to-do.
- **Edit** can [add guests or take them off](calendar.md) before anything goes out. You can also say it in the to-do's chat, like "invite Kim too".
- Name guests the way you talk about them: "invite Sam", "invite my daughter too". The address comes from your [Graph](graph.md), so you don't spell it out. With several addresses, it takes the one you invited them on before, else the one you two use most.
- If several people fit a name, it takes your family or whoever you're clearly closest to. When it still isn't sure, it asks once who you mean, and has the event ready with the others meanwhile.
- Several events at once, up to 12, are one list with one button, like **Add 9 events and invite 2**. The list names every date. If one doesn’t work, its line says why, and the button offers only that one again.
- When the event is on your calendar already with some of those guests, it offers to add the others to it, so nobody is invited twice.
- In [Talk](talk-live.md), the question names the guests and you answer yes. More than five guests wait on the screen.
- It works on your own calendar. On a calendar someone shared with you, it offers the event without guests and says so. Outlook calendars can't be changed from The Machine.

## Connect it

On a hosted Machine it connects together with Gmail: on your setup page, under **Mail and Calendar**, press **Connect Google**.

On your own computer, once it's [paired with your account](friends.md#a-machine-on-your-own-computer): open **Connections**, then **Calendar**, pick Google Calendar and press **Sign in with Google**. It connects together with Gmail.

With your own app: run `assistant connect calendar`, or open **Use your own app** there. It asks which calendar to read.

## Remove it

- On a hosted Machine: open it in **Connections**, then **Details** and **Disconnect**. That removes Gmail and Calendar for that address.
- On your own computer: **Connections**, open the calendar, **Details**, then **Disconnect**.

## Uninstall it on Google

In your Google Account, open Security, then Your connections to third-party apps and services, and remove the app. See [Gmail](gmail.md).
