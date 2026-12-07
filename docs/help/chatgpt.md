---
title: ChatGPT
area: connections
summary: Sign in with ChatGPT to run your Machine on your ChatGPT plan, and import your ChatGPT skills.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
---
## What it is for

Sign in with ChatGPT and your Machine reads and drafts with it, on your own ChatGPT plan. The Machine has no AI of its own: requests go straight to OpenAI, under your account and their terms.

## Sign in

On a hosted Machine, press **Sign in with ChatGPT** on your setup page and enter the code it shows at ChatGPT. Signed out later? Press **Reconnect ChatGPT**.

The code expired before you entered it, or the sign-in timed out? The AI step offers **Use Included AI instead**, which needs no sign-in, or **Try again** for a new code.

OpenAI turns the code down? Open your [ChatGPT security settings](https://chatgpt.com/settings/security), scroll to the bottom and turn on the switch "Enable device code sign-in for Codex, Excel, PowerPoint, and Word". Then enter the code again.

Don't see that switch? You're on a work plan: see below.

On your own computer, run `openclaw models auth login` in a terminal.

## Work plans

On ChatGPT Business, Enterprise or Edu, the workspace decides whether members can sign in with a code. Until it allows that, OpenAI's page asks you to contact your workspace admin and the code on your setup page runs out.

A workspace owner or admin turns it on in ChatGPT:

1. Open [Workspace settings, Permissions & roles](https://chatgpt.com/admin/permissions).
2. Find "Codex Local" (on some workspaces "Codex and Work Local").
3. Turn on "Allow members to use Codex locally" (or "Allow members to use Codex and Work Locally") and "Enable device code authentication for Codex CLI".

Then press **Get a new code** on your setup page. Not an admin? Send them these steps. Meanwhile, press **Use Included AI instead** below the code (or **Use Included AI** once it ran out) to get going without a sign-in, and switch to ChatGPT later.

## Usage limits

A ChatGPT plan has a 5-hour and a weekly limit. **Settings**, **Model** shows how much of each is used and when it resets. Background work pauses well before a limit, to keep room for your own chats. When a limit is reached, the top of the dashboard says when it resets. See [Model](model.md).

## Import your ChatGPT skills

In **Settings**, **Skills**, press **Import**, pick **From ChatGPT** and press **Find my skills**. Only their instructions come in. See [Skills](skills.md).

## Remove it

Pick another model on your setup page (or, on your own computer, sign in to another provider the same way). To cut its access on OpenAI's side, sign out of the session in your ChatGPT security settings.
