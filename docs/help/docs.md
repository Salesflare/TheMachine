---
title: Microsoft OneDrive
area: connections
summary: Comments, mentions and tracked changes on your Word files in OneDrive. New docs and edits wait for your OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
---
## What it reads

**Microsoft OneDrive** reads your Word files in OneDrive, on a hosted Machine and on your own computer. Outlook doesn't need to be connected. For Google Docs, see below. It brings in:

- Comments and replies on your Word files, and comments there that mention you.
- Tracked changes in your Word files.
- The text of the Word files in your own OneDrive, kept as knowledge (below).

The first sync goes back 7 days. Each item links to the people and projects in your [Graph](graph.md). A comment that needs you becomes a to-do.

## What it keeps

Your Machine keeps the text of your docs, so it knows what's in them when it works on a to-do. There's nothing to turn on.

- From Microsoft OneDrive: the Word files, PDFs and text, Markdown and CSV files in your own OneDrive.
- From Google Docs: the docs you picked for your Machine and the docs it made. It doesn't see the rest of your Drive. With access to your whole Drive, all your Google Docs, and also your Sheets (the first tab) and Slides. On your own computer, see [Google Docs on your own computer](docs.md#google-docs-on-your-own-computer).

It keeps them current: an edit comes in once the doc has been still for about 15 minutes. Older docs come in too, a few at a time, after the first sync.

It keeps all of a long doc, in parts, and knows where each part is: its heading, a PDF's page or a sheet's cells. Ask, a to-do's work and a connected AI with **Messages** on get the part that answers, not just the start.

Your Search finds them. A to-do's work uses only docs from its own area, Work or Personal. A doc never becomes a to-do by itself.

When a doc is deleted, trashed, no longer shared with you or moved out of your OneDrive, its text and comments leave your Machine. A failed Google sign-in check doesn't remove a saved copy.

Files others share with you in OneDrive, files in shared drives, scanned PDFs and other kinds of files aren't kept. Your Machine reads them only when a to-do needs them.

## Files others share with you

Microsoft stops listing these in November 2026. Shares, and mentions in someone else's file, then reach your Machine only as Microsoft's own emails. Connect [Outlook](microsoft.md) too, and keep those emails on. A to-do from one opens the email, and its button opens the file. A share or mention without an email isn't seen.

## What it can do

When a to-do needs a doc's text, your Machine reads that one doc, only while it works on that to-do. It can read Word, PDF and text files.

It also looks for files of any kind in your own OneDrive, and gives you the link. It doesn't search SharePoint sites or files shared with you. It can't read a scanned PDF's text.

It can draft a reply to a comment. Word has no way to post replies from outside, so you copy the draft into Word.

It never accepts a suggestion, resolves a comment, shares a file or changes a doc without your OK.

To use it only for doing things, turn off **Read comments and shares** under **Details**. It then only finds and reads the files your to-dos need, and makes new ones.

## Create and edit docs

Your Machine can write a new doc, or change a doc a to-do is about:

- A new doc it makes right away when the to-do or a skill asks for one. It's private, in your own OneDrive or Google Drive. The to-do shows **Open the doc**. Sharing it or sending its link waits for your OK. When something is left after it, such as the reply with its link, the to-do keeps working until that is ready too.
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

On your own computer, your Machine can make a new Google Doc in a Gmail account signed in there that already has Drive access. **Docs and files** shows it as Google Docs, on that account. It can also change a doc it made there for a to-do.

If that sign-in can already read your Drive, your Machine can read your Google Docs too:

1. Open **Connections**, then **Docs and files**.
2. Under Google Docs, press **Read my Google Docs** on the account you want.

There's no second sign-in, and Google is asked for nothing new. Without the button, that sign-in can't read your Drive.

- It keeps the text of your Docs, Sheets (the first tab) and Slides, including ones shared with you, newest first. Not those in shared drives.
- It only reads there. It doesn't bring in comments, mentions or shares, so none becomes a to-do.
- It's Work or Personal like the Gmail account it comes from. Change one and the other changes too.
- To stop, open Google Docs there, then **Details** and **Disconnect**. Gmail stays connected, and what already came in stays.
- Disconnecting that Gmail account stops its Google Docs too. You're told before you confirm.
- A file too large for Google to export is left out until it changes.

It also reads a Google Sheet or Slides file linked in a to-do, or pasted in its chat, if that Google sign-in already has access to Drive, Sheets or Slides. It never asks Google for more, and doesn't change them there. If Google says no, turn on the Google Sheets or Slides API in that sign-in's own Google project.

## On people and projects

The page of a person, an organization or a project lists its **Documents**, newest first. Each one opens in its own app. An attachment opens the message it came in, and a note without a link opens right here.

Documents from your messages, without any extra access:

- Links to Google Docs, Sheets, Slides and Drive files, OneDrive and SharePoint files, and pages in Notion, Figma and Dropbox, in mail, chats and meeting invites.
- Files attached to a message: PDF, Word, Excel, PowerPoint and the like. Pictures and logos aren't listed.
- Files shared with you through Google's or Microsoft's own emails, under the person who shared them.

A document is theirs when they sent it to you, or when you sent it to them and at most four others. Being in Cc doesn't count, and neither do newsletters, automatic mail or mail to more than 20 people. A meeting's files are its organizer's, and its attendees' when there are at most five.

Each document is there once, with who shared it last and when. If your messages don't say what it's called, you see where it was sent, like **In: Q1 renewal**. If there's no subject either, it isn't listed.

Documents your Machine keeps, like your Word files, picked Google Docs, [Notion](notion.md) pages and [Obsidian](obsidian.md) notes:

- On the page of the person who owns a doc or edited it last, and on their organization's page.
- On the page of whoever a document is about: its title or folder names them, or its text keeps coming back to them. A first name alone isn't enough. When two people have the same name and the document doesn't say which one, it's on neither page.
- On a project's page, when its messages link the Google Doc, or when the document is named after it or is about it.
- On a project's page without naming it, once this is on for your Machine: a document that is close to the project's messages and names someone on it, or that goes with a document already there, like one in the same folder. It says why it's there, and **Take off** takes it off for good. This doesn't find everything: many documents stay off, above all those that name nobody on the project.

This takes no AI and costs nothing extra. After an update your older messages and notes are read bit by bit, so a page can fill up over a few hours.

A to-do's preparation uses the kept docs its people own or edited and those on its project.

Only documents you can open yourself are listed. A Personal document or note never shows on a Work page, and a Work one never on a Personal page. Documents stay out of your team's Graph, and a connected AI doesn't get this list.

## Work or personal

It follows its connection's Work or Personal label, like mail. Work docs can reach your team's Graph under your [sharing rules](sharing-rules.md). Personal ones never do.

## Remove it

Open **Connections**, then Microsoft OneDrive or Google Docs, **Details** and **Disconnect**. It stops reading. What it already brought in stays. On a hosted Machine, **Remove ↗** opens its row on your setup page: press **Remove** there.
