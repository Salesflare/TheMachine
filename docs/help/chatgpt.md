---
title: ChatGPT
area: connections
summary: Sign in with ChatGPT to run your Machine on your ChatGPT plan, and import your ChatGPT skills.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
---
## What it is for

Sign in with ChatGPT and your Machine reads and drafts with it, on your own ChatGPT plan. We don't train AI models: requests go straight to OpenAI, under your account and their terms.

## Sign in

On a hosted Machine, press **Sign in with ChatGPT** on your setup page.

Signed out later? Press **Sign in again** at the top of To-dos, or in the email or Telegram message about it. It all happens in one window: press **Copy code and open OpenAI**, paste the code there and come back. Your Machine then asks ChatGPT a short question and says whether it works. If the code runs out, press **Get a new code**. Your old sign-in stays until the new one is approved.

Does a card at the top of To-dos ask you to press **Sign in with ChatGPT**? That way has no code. In The Machine's app you say yes on ChatGPT's page and come back. In a browser, that page ends on one that doesn't open: copy its address, come back and press **Paste the address**. It needs a paid plan.

If you chose Included AI, it keeps doing the work. Press **Use your ChatGPT** to switch.

The first time:

**Step 1.** Open [ChatGPT security settings](https://chatgpt.com/settings/security). At the bottom, turn on "Enable device code sign-in for Codex, Excel, PowerPoint, and Word". If it's already on, go to step 2. Don't see it? You're on a work plan: see below.

**Step 2.** Press **Copy code and open OpenAI**, then paste the code there. If OpenAI turns the code down later on, **OpenAI turns the code down?** has the same switches. Rather not use ChatGPT? Press **Use something else**.

Still waiting after about a minute? Check the switch again in [ChatGPT security settings](https://chatgpt.com/settings/security). If the code runs out, press **New code**.

If the page offers **Use Included AI**, press it to get started without a sign-in. Included AI runs on Microsoft Azure OpenAI. Requests can also be processed outside the EU. The code stays open under **Connect ChatGPT too**: approve it and ChatGPT takes over. If it runs out, Included AI keeps running and you can get a new code.

On your own computer, press **Continue with ChatGPT** under **Settings**, **Model**. If your Machine works with OpenClaw there, run `openclaw models auth login` in a terminal.

## Work plans

On ChatGPT Business, Enterprise or Edu, the workspace decides whether members can sign in with a code. Until it allows that, OpenAI's page asks you to contact your workspace admin and the code on your setup page runs out.

A workspace owner or admin turns it on in ChatGPT:

1. Open [Workspace settings, Permissions & roles](https://chatgpt.com/admin/permissions).
2. Find "Codex Local" (on some workspaces "Codex and Work Local").
3. Turn on "Allow members to use Codex locally" (or "Allow members to use Codex and Work Locally") and "Enable device code authentication for Codex CLI".

Then enter the code, or press **New code** if it expired. Not an admin? Send them these steps. Meanwhile, **Use Included AI** gets you going without a sign-in, if your setup page offers it.

## Usage limits

A ChatGPT plan has a 5-hour and a weekly limit. **Settings**, **Model** shows how much of each is used and when it resets. Background work pauses well before a limit, to keep room for your own chats. When a limit is reached, the top of the dashboard says when it resets. See [Model](model.md).

## Import your ChatGPT skills

In **Learning**, **Skills**, press **Import**, pick **From ChatGPT** and press **Find my skills**. Only their instructions come in. See [Skills](skills.md).

## Remove it

Pick another model on your setup page (or, on your own computer, sign in to another provider the same way). To cut its access on OpenAI's side, sign out of the session in your ChatGPT security settings.
