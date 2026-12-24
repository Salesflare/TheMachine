---
title: Run it on your own computer
area: getting-started
summary: Install the open-source app on Linux, macOS or Windows. Free, with your own model and your own data.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
---
Run The Machine on your own computer for free. It's open source (AGPL), and your data stays with you. Installing it takes a terminal. Connecting your accounts doesn't.

## What it needs

- An AI: your ChatGPT or Claude plan, or an API key.
- Python 3.12 or newer, and Node.js 24 (24.16 or newer) or 26.1 or newer, not 25.
- Tailscale, to reach your dashboard from your phone.
- A normal user account, not root.

## Install it

On Linux or macOS (macOS is in beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

On Windows (beta), it runs inside WSL2. In PowerShell, run `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. It sets up WSL2 with Ubuntu and everything the app needs, then runs `./install.sh`.

Already signed in to Claude Code there, with a paid Claude plan? The installer asks if your Machine may use it, so you don't sign in to a model again. Otherwise you choose your AI in the dashboard: see [Choose your AI](model.md#choose-your-ai-on-your-own-computer).

Using OpenClaw on that computer already? Your Machine then works with it, and takes its model and sign-in from there.

The installer finds your accounts, connects them one by one, and shows a preview of last week before anything turns on.

## After installing

- Connect your mail: at the top of **To-dos**, press **Gmail** (or **Outlook**), then **Pair this Machine** to pair it with your account. Without an account, **Use your own app** is right below it.
- Then press **Sign in with Google** (or **Sign in with Microsoft** for Outlook). Mail and calendar connect together.
- If you skipped the preview, your Machine starts its first look as soon as your AI passes a short test and the first mail is in. **To-dos** shows its progress and then what it read.
- Other sources: **Connections**, then the source's kind. Your own Google client or Entra app: `assistant connect` in a terminal.
- On the computer your Machine runs on, `assistant open` opens your dashboard without Tailscale. A first install opens it for you at the end. That browser stays signed in for 30 days after you last used it. `assistant open --sign-out` signs it out. Not tested on a Mac or on Windows yet.
- Check everything with `assistant doctor`. It prints a fix for each problem.
- It installs the newest signed release, and updates itself each night with signed releases only, when nothing runs. On Linux and Windows that's a system timer, on a Mac a background job; a Mac that slept through the night updates when it wakes. If an update fails, or your Machine hasn't been up to date for a week, a to-do says so. To update by hand instead, set `"auto_update": false` in config.json and run `./install.sh` again.
- Pair it with your account, and the phone app opens it after you sign in. The installer offers it at the end; later, run `assistant pair`. To undo it, run `assistant unpair`.

The full guide is in the repository: [Getting started](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
