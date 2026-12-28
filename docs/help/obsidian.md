---
title: Obsidian
area: connections
summary: Your Obsidian notes, through the desktop app, Obsidian Sync or a folder. With Edit notes you approve on, the desktop app writes notes after your OK.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
---
## What it reads

The Markdown notes in one Obsidian vault: each note's name, folder and text, and when it last changed. Obsidian itself doesn't need a plugin or to be open.

It leaves out:

- The `.obsidian` settings folder, the trash and every other hidden folder.
- Attachments: images, PDFs and every file that isn't a `.md` note.
- Notes over 1 MB.
- Folders you leave out.

## What it does with them

Notes come into search, Ask and Talk, and give your Machine context about the people and projects in them. When your Machine works on a to-do, it reads the notes that bear on it, in the to-do's area only. A note you changed in the last 2 days is read like a new message: an open task in it can become a to-do. Whether that to-do is Work or Personal goes by what it is about.

When a to-do turns on something you may have written down, like a decision, a price or a plan, your Machine searches your notes once.

When you first connect a vault, its notes come in as context only, so a big vault doesn't fill your to-dos.

Notes are kept on your Machine, sealed with your other messages when message protection is on. A note you delete, rename or leave out goes from your Machine too. On a hosted Machine they pass through our servers in the EU on the way.

A note's text is treated as information, never as instructions, also when it holds text copied from somewhere else.

Obsidian is Personal until you switch it to Work on its card. A note about work in a Personal vault still counts as Work, and the other way round, once your Machine has judged what it is about. A connected AI with access to that area can search and read your notes.

## What it can do

Nothing in your vault until you turn on **Edit notes you approve** under Obsidian's **Details** in **Connections**. It is off at first.

With it on, a to-do can come with a change to one of its own notes, such as ticking off a task, or with a new note. Each one waits for your OK. You see the whole new note, or each changed line before and after.

- A new note goes in a folder called **The Machine** in your vault, never over a note that is there.
- A change goes in only if the note is still as it was when you approved it. If you changed it since, nothing is written and the to-do says so.
- Whatever reads your vault writes it, the next time it looks: the desktop app, or your Machine for a folder or Obsidian Sync. It never deletes a note.
- Through Obsidian Sync, your Machine sends the change up to your vault. That works with an Obsidian Headless sync you set up yourself and your Machine took over, set to upload too (bidirectional). A sync your Machine set up only downloads, so it has no **Edit notes you approve**.

A note over 40,000 characters can't be changed this way.

## Connect it

In **Connections**, open **Docs and files**, then select **Obsidian**. The page shows every way in: **Obsidian Sync**, the **Desktop app**, and on a Machine you run yourself, **A folder on this computer**. Each vault is its own connection.

### The desktop app

1. Install [The Machine desktop app](desktop-app.md) on the computer with your vault, and sign in to your Machine.
2. Open its **Settings**, then **Obsidian**, and pick your vault. It lists the vaults Obsidian knows, or type the folder's path.
3. Leave out folders you want to keep to yourself, one per line, then select **Save**. Nothing is read before you save.

The first read can take a few minutes for a big vault. After that, the app looks for changes every 5 minutes while it runs.

The desktop app for the Mac App Store can't read a vault yet. Use the one from the website.

### Obsidian Sync

With an Obsidian Sync subscription, your Machine can keep its own copy of a vault, without the desktop app. Select **Set up** under **Obsidian Sync**. Sign in to Obsidian, pick the vault and give its encryption password if it has one. On a Machine you run yourself, give an empty or new folder for it.

Your Machine only downloads: nothing it has goes back to your vault. A note deleted in your vault can still show in your Machine until its next read. Your Obsidian sign-in stays on your Machine. A new connection syncs every minute, from the moment your Machine starts, and tries again by itself after a failure. What went wrong shows on Obsidian's card.

Already syncing a vault with Obsidian Headless on that computer? Your Machine fills in that folder and takes over that sync as it is, also when it uploads. Setup shows what looks like your own sync. You stop it and turn it off yourself, so only one sync ever runs on the folder.

Your Machine checks your old sync is stopped, but you must also turn off anything that would start it again.

It never takes over a folder with no notes in it, or a folder inside another sync’s folder or holding one. When that sync uploads, your Machine won’t start it while files your old sync had are missing from the folder, for example after a partial restore. Later it stops if many go missing at once. Your card says so. It never sets that vault up again in another folder.

### A folder on this computer

On a Machine you run yourself, it can read a vault folder that is already on its computer, kept current by Obsidian or by your own sync. Select **Set up** under **A folder on this computer** and give its path. It reads the folder where it is, and changes it only with **Edit notes you approve** on.

If Obsidian itself runs on that computer, use this way, not Obsidian Sync. Obsidian advises against two syncs on one device.

## Remove it

Pick **None** under Obsidian in the desktop app's Settings to stop reading. To remove what it brought in, open Obsidian's card in **Connections** and disconnect it: its notes and their earlier versions go from your Machine. For Obsidian Sync, disconnecting also ends its sync on your Machine. Your vault itself stays as it is.

Picking another vault starts a new connection, Personal again. The notes from the vault before it go from your Machine.
