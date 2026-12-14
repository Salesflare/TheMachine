---
title: Get support
area: troubleshooting
summary: Report a bug from your dashboard, write to us, or let our team look at your Machine for a day.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
---
## Write to us

Email support@themachine.computer. A person answers.

On a hosted Machine, the dashboard's footer has "Something's wrong?", which opens your account's **Report a problem** form.

## Report a bug

Open **Help**, then **Report a bug**. An error message has a **Report a bug** button too.

1. Say what went wrong.
2. Add a screenshot if it helps: **Take a screenshot** of the dashboard, or **Attach an image**.
3. Leave **Include a support report** on if you can. It adds versions, checks and recent errors, without messages, keys or addresses, and lets our team read your Machine's logs and settings for 24 hours. See [Support access](get-support.md#support-access). Unticked, only what you wrote and your screenshot go.
4. Tap **Send**. The form closes at once, and the support report follows by itself.

We take it from there. A self-hosted Machine can send one when it's on the Network; otherwise write to us.

Or just tell your Machine in chat that something is wrong. It opens **Report a bug** for you, with your words and a short summary filled in. Nothing goes until you tap **Send**.

Once we fix a bug you reported and your Machine runs the fix, we tell you once: a short line on your dashboard and a short email. A self-hosted Machine hears of it when it's on the Network. There the email comes as soon as the release with the fix is out, with how to update now and whether your Machine updates itself tonight. The dashboard line follows once it runs the fix.

The line asks if it really works now. Tap **Works now**, or **Still not right** to say what's still off, with an image if it helps. That goes to us as a new report, linked to the first one. **×** closes the line without an answer.

Offline, or sent many in a row? Your report isn't lost. Your Machine keeps it and sends it later by itself. Until then it shows under **Waiting to go out**.

## Support access

Our team can look at your Machine for you, but only once you allow it. When you report a bug with **Include a support report** on, it turns on when you press **Send**. On your own computer, it needs your Machine [paired with your account](friends.md).

- Read-only: logs, settings, versions, how each connection syncs and recent errors, scrubbed like the support report. Never your messages, keys, passwords or who your contacts are.
- It turns on only once your account confirms it, and off on your Machine at once. It ends by itself after 24 hours. While it's on, **Settings**, **Security** shows it: **Turn off** ends it now.
- Every look is listed in Settings, **Activity**, with when. See [Activity](activity.md).

## From your own computer

Run `assistant support-bundle`. It saves a file with versions, the checks from `assistant doctor`, recent logs and your settings, without keys, tokens, passwords or addresses. Look through it, then send it to whoever helps you.

For a bug in the open-source app, open an issue on [GitHub](https://github.com/Salesflare/TheMachine/issues), with made-up data only.
