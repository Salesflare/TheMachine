---
title: Obsidian
area: connections
summary: Your Obsidian notes, read from your vault by The Machine desktop app. Read only.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
---
## What it reads

The Markdown notes in one Obsidian vault on your computer: each note's name, folder and text, and when it last changed. The Machine desktop app reads them there, so Obsidian itself doesn't need a plugin or to be open.

It leaves out:

- The `.obsidian` settings folder, the trash and every other hidden folder.
- Attachments: images, PDFs and every file that isn't a `.md` note.
- Notes over 1 MB.
- Folders you leave out in the desktop app's Settings.

## What it does with them

Notes come into search, Ask and Talk, and give your Machine context about the people and projects in them. When your Machine works on a to-do, it reads the notes that bear on it and can look up others, in the to-do's area only. A note you changed in the last 2 days is read like a new message: an open task in it can become a to-do. Whether that to-do is Work or Personal goes by what it is about.

When you first connect a vault, its notes come in as context only, so a big vault doesn't fill your to-dos.

Notes are kept on your Machine, sealed with your other messages when message protection is on. A note you delete, rename or leave out goes from your Machine too. On a hosted Machine they pass through our servers in the EU on the way.

A note's text is treated as information, never as instructions, also when it holds text copied from somewhere else.

Obsidian is Personal until you switch it to Work on its card. A note about work in a Personal vault still counts as Work, and the other way round, once your Machine has judged what it is about. A connected AI with access to that area can search and read your notes.

## What it can do

Nothing in your vault. It only reads it.

## Connect it

1. Install [The Machine desktop app](desktop-app.md) on the computer with your vault, and sign in to your Machine.
2. Open its **Settings**, then **Obsidian**, and pick your vault. It lists the vaults Obsidian knows, or type the folder's path.
3. Leave out folders you want to keep to yourself, one per line, then select **Save**. Nothing is read before you save.

The first read can take a few minutes for a big vault. After that, the app looks for changes every 5 minutes while it runs.

The desktop app for the Mac App Store can't read a vault yet. Use the one from the website.

## Remove it

Pick **None** under Obsidian in the desktop app's Settings to stop reading. To remove what it brought in, open Obsidian's card in **Connections** and disconnect it: its notes and their earlier versions go from your Machine.

Picking another vault starts a new connection, Personal again. The notes from the vault before it go from your Machine.
