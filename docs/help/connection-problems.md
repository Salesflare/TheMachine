---
title: A connection needs help
area: troubleshooting
summary: A source says Needs your help, or stops bringing anything in. What to try.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
---
## Check its status

Open **Connections**. Each source says how it's doing:

- **Reconnecting automatically**: a short hiccup. It retries by itself.
- **Waiting for first sync**: just connected. Give it a few minutes.
- **Reads again at** 07:00: X and LinkedIn only read during the day. Nothing to do.
- **Not set up yet**: nobody signed in to it here yet. Press **Connect**. It starts within a minute after.
- **Needs your help**: open **Details**. It says what went wrong and what to do.
- **Blocked by your organization**: your company's Microsoft rules keep The Machine out. Ask your admin. See [If your organization blocks it](microsoft.md#if-your-organization-blocks-it).
- **Phone disconnected**: your Android phone isn't reaching your Machine. Open The Machine app on it, or the OpenClaw app if you connected it that way.

A source that brings in nothing for longer than usual says **Waiting for a fresh sync**. It clears by itself once a sync gets through.

The number on **Connections** only counts sources that need your help.

## Common fixes

- "Sign in to Google again" (or Microsoft): one **Reconnect** brings back all of that account's sources, like Gmail and Calendar. You see this when the sign-in ran out, or when you removed The Machine's access in your Google or Microsoft account.
- "needs you to sign in again": press **Reconnect** and sign in.
- "needs a program that isn't on this computer": run the command on its card in a terminal on that computer. It says what to install, or finds a program that moved.
- Microsoft still setting up access: it tries again by itself.
- "Connect Microsoft To Do again" (or another source): press **Reconnect** and sign in.
- "turned down a request", "Couldn't read" or "Couldn't reach": it tries again by itself. If it keeps saying so, send a report from **Help**, **Report a bug**.
- Slack or Zoom: press **Reconnect**. On an older connection, press **Sign in with Slack** or **Sign in with Zoom** and use the same account.
- Android: open The Machine app on the phone and allow it notification access. If you connected it through the OpenClaw app, do that there.

On your own computer, `assistant doctor` checks every source and says how to fix each problem.

Still stuck? See [Get support](get-support.md).
