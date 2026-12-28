---
title: Gmail
area: connections
summary: Reads your mail and drafts replies in your voice. Sends an email only after you approve it.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
---
## What it reads

All your mail: the last 7 days when you connect, then everything new, in and out. New mail reaches your Machine within about a minute. Mail you send counts too, so it learns how you write and what you promised.

Mail you receive from a send-as alias shows the alias as the sender. When Gmail marks mail from that alias as sent, it shows as yours.

Promotions, newsletters, Updates and Forums mail get a quick look first: sender, subject and a few words, many at once. When one matters, it is read in full and can become a to-do. Nothing is skipped unseen.

An emoji reaction from Gmail shows as a small emoji under the email it reacts to, not as an email of its own. It never needs a reply and never becomes a to-do.

## Files in your email

Your Machine also keeps the text of PDF, Word, Excel and PowerPoint files attached to your email, in parts, with where each part is: a page, a heading, a sheet's cells or a slide. A to-do's work, Ask and a connected AI with **Messages** on then get the part that answers, with the file's name and the email it came with.

- A file is knowledge, never a to-do by itself.
- It follows its email: the same Work or Personal (a personal thread in a work mailbox stays Personal), the same rules, and it goes when the email goes. Encrypted when message protection is on.
- The same file in many emails is read once. Files over 10 MB, scanned PDFs and other kinds of files aren't kept.
- From Outlook and other email (IMAP), only files in mail from the last 30 days are read: those mailboxes don't say when you delete older mail.
- New mail's files come in a few at a time in the background, then older mail's, after the first look. It pauses like [History](history.md) does. No AI reads them.

## What it can send

An email from a to-do, and only after you approve it. **Do it** prepares a draft; **Review and send** opens it ready to edit, and nothing goes out until you press **Send now**. **Sign in with Google** asks Google for sending too. With your own app on your own computer, the sign-in is read-only until you add sending yourself.

**From** in the review is a small picker when Gmail lets this mailbox send as an alias of yours (one marked **Mine** in Settings, [Your addresses](settings.md#your-addresses)). A reply to mail that came to that alias starts from it; new mail starts from your mailbox address. Right before sending, Gmail is asked again: if it doesn't confirm the address, nothing is sent.

A reply goes into the thread of the email it answers. When it goes from another of your mailboxes than the one that email came in on, the to-do says so before you send. It still lands in their thread.

After a reply goes out, its thread leaves your inbox under a Snoozed label for a few days (3 unless the to-do says otherwise) and comes back then, or sooner when someone answers. It never stays away past the to-do's deadline: it is back the work day before, and due today it stays in your inbox. The review says so before you send. That is your mailbox: a reply that only promises the work keeps its to-do open.

React once from here to a direct email from one personal Gmail address to yours when your connection can send. Gmail delivers it as a reply and can’t take it back after delivery. Group mail, blind copies, and protected mail don’t have a picker.

## Connect it

On a hosted Machine:

1. Open your setup page at app.themachine.computer/setup.
2. Under **Mail and Calendar**, press **Connect Google** and sign in. Google's screen names Salesflare, who makes The Machine.
3. Gmail and Google Calendar connect together.

Signed up with Google and allowed Gmail and Calendar on that screen? They connect by themselves. It sends only with your approval.

Or in the dashboard: **Connections**, **Email**, pick Gmail and press **Sign in with Google**. When you're done, you're back in the dashboard.

On your own computer, once it's [paired with your account](friends.md#a-machine-on-your-own-computer):

1. In the dashboard, open **Connections**, then **Email**, and pick Gmail.
2. Press **Sign in with Google** and sign in in the tab that opens. Gmail and Google Calendar connect together.

Pairing links the Machine to your account. Gmail still needs its own Google sign-in. If a Gmail connection says **Not set up yet**, press **Connect Gmail** on it to give access. Until then, it waits and doesn't count as a failed sync.

Rather not pair it? Use your own Google OAuth client: open **Use your own app** there, or run `assistant connect gmail`. Press **Open Google** and sign in. Google Calendar for the same address comes along.

In The Machine's app, on your phone or computer, and in a browser on the Machine's own computer, it goes on by itself once you've allowed access.

In another browser, press **Open in The Machine’s app**: the setup goes on there, and the page you left follows by itself. No app on this device? Press **Get the app**, or **Paste an address instead**: allow access, then copy the address of the page that doesn't open and paste it in the dashboard.

Closed Google's page, or came back late? The setup is still open: press **Open Google again**.

A Google Workspace admin may have to allow the app first, in the Admin console.

## Remove it

- On a hosted Machine: press **Disconnect** next to the address on your setup page. That removes Gmail and Calendar for that address, and your Machine forgets the sign-in. Your other Machines keep theirs. In the dashboard, **Disconnect ↗** on Connections takes you there. **Reconnect** there signs in again without leaving the dashboard.
- On your own computer: **Connections**, open Gmail, **Details**, then **Disconnect**. It stops reading. What it already brought in stays. When nothing else on it uses that Google sign-in, it forgets it. Your other Machines keep theirs.

## Uninstall it on Google

In your Google Account, open Security, then Your connections to third-party apps and services, and remove Salesflare (Sign in with Google, or hosted) or your own app.
