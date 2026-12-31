---
title: Microsoft Outlook and Calendar
area: connections
summary: Outlook mail and meetings, for Microsoft 365 and Outlook.com. Sends an email only after you approve it.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
---
## What it reads

- **Outlook**: all your mail, the last 7 days when you connect, then everything new.
- **Outlook Calendar**: your meetings, read only.

New mail usually comes in within a minute: Microsoft tells the hosting service that your inbox has new mail, without any of it, and the hosting service tells your Machine to check. If that isn't set up, your Machine checks every 5 minutes.

Mail in Other and newsletters get a quick look first: sender, subject and a few words. When one matters, it's read in full and can become a to-do.

It keeps the text of PDF, Word, Excel and PowerPoint files attached to your email too, as knowledge, never a to-do. See [Files in your email](gmail.md#files-in-your-email).

## What it can send and change

- An email from a to-do, only after you approve it. It goes out from the mailbox's own address, not an alias.
- A reply goes into the Outlook conversation of the email it answers.
- Files go along, up to 18 MB together. If one can’t be added, nothing is sent.
- After Outlook confirms the reply, the thread's Inbox messages move to a Snoozed folder for a few days (3 unless the to-do says otherwise). They come back then or when someone answers, and never stay away past the deadline.
- The to-do stays in **For you** and shows **Sending…** while Outlook checks. The reply can’t be edited then. If Outlook can’t confirm, the thread stays put and the warning stays in **For you**. Check Outlook before sending again. When the reply is handled, press **Mark done**.

The calendar is never changed.

A Gmail emoji reaction can show on its email. The Outlook connection can’t send email reactions.

## Photos of colleagues and contacts

Microsoft is also asked to read basic profiles in your organization (name, email and photo) and your Outlook contacts. Your Machine uses them only for photos, job titles and companies of people already in your Graph, up to 200 photos a day. Someone without a photo is checked again after 30 days.

Your organization's admin may have to approve the colleague photos. If they don't, Outlook still connects, just without these photos. An account connected before this gets one to-do: press **Reconnect**, or **Not needed** to close it for good. A personal account (Outlook.com, Hotmail) has no colleagues, so its to-do asks only for contacts’ photos.

## Connect it

On a hosted Machine:

1. Open your setup page at app.themachine.computer/setup.
2. Press **Connect Microsoft** and sign in.
3. If Microsoft asks for admin approval, send your Microsoft 365 admin the link (**Copy link**). Once they approve, everyone in your organization can connect. If you are the admin, press **I'm the admin: approve now**.

Or in the dashboard: **Connections**, **Email**, pick Outlook and press **Sign in with Microsoft**. The admin link is right under the button.

On your own computer, once it's [paired with your account](friends.md#a-machine-on-your-own-computer): open **Connections**, then **Email**, pick Outlook and press **Sign in with Microsoft**. Mail and calendar connect together. After Microsoft, you're back in **Connections** on your dashboard.

For IT teams with their own Microsoft Entra app: open **Use your own app** there, or run `assistant connect outlook`.

## If your organization blocks it

**Blocked by your organization** on Connections means your company's Microsoft rules keep The Machine out. Connecting again doesn't help. Ask your admin to allow it. Your Machine tries again every 15 minutes and catches up by itself.

For the admin, in Microsoft Entra:

1. Open the person's sign-in logs, and look under non-interactive sign-ins for the app **The Machine**.
2. The failed sign-in names the Conditional Access policy that stopped it. Allow the app or the person there.
3. No policy named? Check under Enterprise applications that The Machine is turned on and the person may use it.

The Machine reads your mail from its own computer or server, not from your work computer. A policy that asks for a company device or your office network stops it.

## Remove it

- On a hosted Machine: open it in **Connections**, then **Details** and **Disconnect**. That removes Outlook mail and calendar for that account.
- On your own computer: **Connections**, open the account, **Details**, then **Disconnect**.

## Uninstall it on Microsoft

Microsoft doesn't let us revoke a sign-in, so remove it there too:

- Work or school account: myapps.microsoft.com
- Personal account: account.live.com/consent/Manage
