---
title: Notion
area: connections
summary: Your Notion pages, comments, mentions and tasks assigned to you. Replies, new pages, edits and marking tasks done wait for your OK.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
---
## What it reads

The pages your Notion connection can see. It brings in:

- Comments on your pages, replies in discussions you're in, and comments that mention you. One that needs you becomes a to-do.
- Database items assigned to you, with their due date and status. Each becomes a to-do, and its due date shows in **Calendar**. When the item is done in Notion, the to-do closes by itself. **Undo** opens it again.
- Pages you wrote or edited in the last 2 days, with their text. An open checkbox, an action item or a follow-up after a meeting can become a to-do. The rest is context.
- New pages someone else adds that you can see, with their text. In a database, only rows an app made, like a notes app.
- Meeting notes: Notion AI meeting notes, and transcript pages a notes app writes, for example as rows in a meeting database. They show on the meeting in **Calendar**, marked **From Notion**, like Zoom or Granola notes. Only action items that are yours become to-dos. Ticked boxes and items for others are context.
- A quiet heads-up when someone changes a page you asked to have changed. It never buzzes.

Pages work like [Obsidian](obsidian.md) notes. When you edit a page, the same page updates. When your Machine works on a to-do, it reads the pages that bear on it, in the to-do's area only. When you first connect, your pages come in as context only, so they don't fill your to-dos.

When you delete a page, move it to the trash or stop sharing it with The Machine, your Machine forgets it on a later check: its text, earlier versions and comments.

When a to-do turns on something you may have written down, like a decision, a price or a plan, your Machine searches your pages once, older pages too by their title.

The first sync goes back 7 days. After that, your older pages come in slowly as [history](history.md), about a year back by default, so your Machine can find them by meaning. They never become to-dos. People link to your [Graph](graph.md) by their email address. When Notion doesn't share one, only by a full name exactly one person in your Graph has.

To use it only for doing things, turn off **Read pages and comments** under **Details**.

## What it can do

When a to-do or a meeting needs another page, your Machine reads that one page, only while it works on it. Of a file on a page it sees only the name. It finds pages by their title, not the files on them.

Each of these waits for your OK on its to-do:

- Reply to a comment, in its discussion.
- Create a new page. It's private until you share it.
- Edit a page. Press **Review changes** to see each paragraph before and after, then **Save**. It writes only into the page as you saw it. If someone changed it in the meantime, nothing is written and the to-do says so.
- Mark a task assigned to you done. Only its status changes.

It never deletes, shares or moves a page.

## Connect it

1. In the dashboard: **Connections**, **Docs and files**, Notion. Or on a hosted Machine's setup page at app.themachine.computer/setup: **More sources**, Notion. On your own computer, pair it with your account first.
2. Press **Sign in with Notion**, pick your workspace and the pages it may see, and allow access.
3. Back in The Machine, it checks the sign-in right away and shows the workspace's name.

For another workspace, add Notion again.

## Paste a token instead

Under **Or paste an integration token**, press **Get your token**. Notion opens its integrations page: make an internal integration, allow reading and inserting content and comments, and reading user information with email addresses. Copy its token, paste it and press **Connect**.

Then share your pages with it in Notion, under **Connections** on each page. The pages under a shared page come along. When it sees almost no pages, its card in **Connections** says so. On your own computer, `assistant connect notion` asks for it too.

## Remove it

- In the dashboard: **Connections**, open Notion, **Details**, then **Disconnect**. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Revoke it in Notion

In Notion: **Settings**, **Connections**, then disconnect The Machine. A pasted token: delete the integration on the integrations page.
