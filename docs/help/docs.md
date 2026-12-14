---
title: Microsoft OneDrive
area: connections
summary: Comments, mentions and tracked changes on your Word files in OneDrive. New docs and edits wait for your OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
---
## What it reads

**Microsoft OneDrive** reads your Word files in OneDrive, on a hosted Machine and on your own computer. Outlook doesn't need to be connected. For Google Docs, see below. It brings in:

- Comments and replies on your Word files, and comments there that mention you.
- Tracked changes in your Word files.
- The text of supported OneDrive files, kept as knowledge (below).

The first sync goes back 7 days. Each item links to the people and projects in your [Graph](graph.md). A comment that needs you becomes a to-do.

## What it keeps

Your Machine keeps the text of your docs, so it knows what's in them when it works on a to-do. There's nothing to turn on.

- From Microsoft OneDrive: Word files, PDFs and text, Markdown and CSV files in your own OneDrive or shared directly with you, when Microsoft lists them.
- From Google Docs: the docs you picked for your Machine and the docs it made. It doesn't see the rest of your Drive. With access to your whole Drive, also your Sheets (the first tab) and Slides.

It keeps them current: an edit comes in once the doc has been still for about 15 minutes. Older docs come in too, a few at a time, after the first sync.

It keeps all of a long doc, in parts, and knows where each part is: its heading, a PDF's page or a sheet's cells. Ask, a to-do's work and a connected AI with **Messages** on get the part that answers, not just the start.

Your Search finds them. A to-do's work uses only docs from its own area, Work or Personal. A doc never becomes a to-do by itself.

When a doc is deleted, trashed, no longer shared with you or moved out of your OneDrive, its text and comments leave your Machine.

Files in shared drives that weren't shared directly with you, scanned PDFs and other kinds of files aren't kept.

## Files others share with you

When Microsoft lists files shared with you, your Machine indexes their text during sync and removes it if you lose access. These files follow the same Work or Personal rules as files you own.

Microsoft retired this list after November 2026. If it returns no files, your Machine can't discover shared files to index. Shares and mentions can still reach your Machine through Microsoft's emails. Connect [Outlook](microsoft.md) and keep those emails on. A to-do from one opens the email, and its button opens the file.

## What it can do

When a to-do needs a doc's text, your Machine reads that one doc, only while it works on that to-do. It can read Word, PDF and text files.

It also looks for files of any kind in your own OneDrive, and gives you the link. It doesn't search SharePoint sites or files shared with you. It can't read a scanned PDF's text.

It can draft a reply to a comment. Word has no way to post replies from outside, so you copy the draft into Word.

It never accepts a suggestion, resolves a comment, shares a file or changes a doc without your OK.

To use it only for doing things, turn off **Read comments and shares** under **Details**. It then only finds and reads the files your to-dos need, and makes new ones.

## Create and edit docs

Your Machine can write a new doc, or change a doc a to-do is about:

- A new doc it makes right away when the to-do or a skill asks for one. It's private, in your own OneDrive or Google Drive. The to-do shows **Open the doc**. Sharing it or sending its link waits for your OK.
- A change to an existing doc it only prepares. Press **Review changes** to see each paragraph before and after, then **Save**. A change you ask for in the to-do's chat it makes right away.
- It writes only into the doc as you saw it. If someone changed it in the meantime, nothing is written and the to-do says so. Ask for a new draft.
- In Talk, it reads the whole change aloud and waits for a clear yes.
- If Microsoft or Google refuses a new doc, the to-do says why and shows **Review and create** to try again.

It can replace text and add text, paragraphs and headings. In Google Docs it can also format: bold, italic, underline, links, headings, bulleted and numbered lists, a page break, and space after paragraphs. A new Google Doc gets that space by itself. **Review changes** shows each one.

When it writes text for someone else's page, like an entry in their list or article, it reads the entries already there first and matches their headings, parts, length and tone. It can't make tables, and images, tracked changes and fields stay as they are.

A Work to-do's doc goes to that company's account, never to a personal one. On your own computer, a Google account connected for Gmail with Drive access can take new Google Docs too. If no account fits, the to-do says what to connect for Work: Microsoft OneDrive, or Google Docs where your Machine can use it.

When the doc isn't the last step, like a reply with its link, the to-do stays open and drafts that step for your OK.

Editing comes with connecting. An older connection that can only read shows **Allow edits** in **Connections**. Press it once and accept.

## What it asks for

Microsoft asks you for one OK: to read and change your files, including ones shared with you. Each change still waits for your OK on its to-do. Your mail and calendar access don't change.

If that OK is taken back later, Microsoft OneDrive says **Waiting for your OK to read docs** in **Connections**.

## Connect it

On a hosted Machine, or your own computer paired with your account:

- Open **Connections**, then **Docs and files**, and pick **Microsoft OneDrive**.
- Press **Sign in with Microsoft** and allow reading and editing your files.

If Microsoft doesn't allow reading, it isn't added. If you press **Allow edits** and Microsoft doesn't allow edits, it says so.

## Google Docs

On a hosted Machine, open **Connections**, then **Docs and files**, and pick **Google Docs**. Google asks you to let it see and edit the docs you point it to, and make new ones. Gmail doesn't need to be connected, and your Gmail access doesn't change.

Then your Machine:

- Reads a Google Doc linked in a to-do's messages, or pasted in its chat, only while it works on that to-do.
- Prepares changes to that doc. Each waits for your OK, as above.
- Makes new private docs in your Google Drive.

With more than one Google Docs connection in a to-do's area, it reads and changes a file through one that can open it and may change it.

It keeps the text of the docs you picked for it and the docs it made, as above. It doesn't search the rest of your Drive. It sees comments, shares and suggestions only on docs it made. More would need access to your whole Drive, which it doesn't ask for.

## Google Sheets and Slides

If Google Docs under **Connections** shows **Allow Sheets and Slides**, press it and allow both. Google asks to let your Machine see your Sheets and Slides files. It can't change them.

Then your Machine also reads a Google Sheet or Slides file linked in a to-do's messages, or pasted in its chat, only while it works on that to-do:

- From a sheet, the linked tab or cells first, then the other tabs, up to 2,000 cells. A formula shows as its value. Hidden tabs are read only when linked or asked for.
- From slides, the text and speaker notes, in order. Images and charts aren't read.

### Edit Sheets and Slides

Once your Machine reads them, it may also change a Sheet or Slides file linked in a to-do or pasted in its chat, the same way it changes a doc: it only prepares the change, **Review changes** shows it, and nothing is written until you press **Save**.

Google lets it change only the files you pick for it. The first time, the to-do shows **Give access**. Press it, pick the file in Google's window, then go back and press **Save**. Each file needs this once.

- In a sheet: new values for cells in a tab, rows added under the last row, or a new tab. Each cell shows before and after. Values go in as text; a formula goes in as a formula only when the to-do says so.
- In slides: text replaced on one slide, before and after, or a new slide with a title and text.
- It writes only into the file as you saw it. If someone changed those cells or the slides in the meantime, nothing is written and the to-do says so.

Formatting, charts, images and Excel or PowerPoint files stay as they are.

For a large file, ask in the chat for the tab, cells or slides you mean. If a file is private to someone else, deleted or an Excel or PowerPoint file, the to-do says so. A Google Drive link works the same way when it is a Google Doc, Sheet or Slides file.

## Google Docs on your own computer

On your own computer, your Machine can make a new Google Doc in a Gmail account signed in there that already has Drive access. It doesn't read your other Google Docs or their comments. **Docs and files** shows it as Google Docs, on that account. It can also change a doc it made there for a to-do.

It also reads a Google Sheet or Slides file linked in a to-do, or pasted in its chat, if that Google sign-in already has access to Drive, Sheets or Slides. It never asks Google for more, and doesn't change them there. If Google says no, turn on the Google Sheets or Slides API in that sign-in's own Google project.

## On people and projects

Each doc it keeps also shows where it belongs:

- On the page of the person who owns it or edited it last, and on their organization's page. Your Machine reads those names from the file itself, never from who it's shared with.
- On a project's page, when its messages link the Google Doc, or when the doc's title is the project's name. Word files join a project by title only.
- In a to-do's preparation, when the to-do is about those people or that project.

A record's page lists them under **Documents**, newest edit first. Each opens in Google Docs or Word.

A Personal doc never shows on a Work page or reaches a Work to-do, and a Work doc never shows on a Personal one. Docs stay out of your team's Graph.

## Work or personal

It follows its connection's Work or Personal label, like mail. Work docs can reach your team's Graph under your [sharing rules](sharing-rules.md). Personal ones never do.

## Remove it

Open **Connections**, then Microsoft OneDrive or Google Docs, **Details** and **Disconnect**. It stops reading. What it already brought in stays. On a hosted Machine, **Disconnect ↗** opens your setup page, which holds the sign-in.
