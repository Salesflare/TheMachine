---
title: LinkedIn
area: connections
summary: Your LinkedIn messages, read in your Machine's own signed-in browser. Replies only after you approve.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
---
## What it reads

Your LinkedIn messages. It reads them in your Machine's own browser, signed in as you, now and then during waking hours. It marks nothing as read. Replies in conversations you archived and message requests come in too; spam stays out.

Files, photos, GIFs, videos, and voice messages appear under the message in [Inbox](inbox.md) and on to-dos. Tap an attachment to open the conversation in LinkedIn. Reviews and connected AIs can tell what was attached. Your Machine doesn't download the attachments.

Files show their name and size when LinkedIn gives them. Shared posts, profiles, and forwarded messages are labeled when LinkedIn includes their title.

If your Machine gets a LinkedIn message first through [Android notifications](android.md), it can check LinkedIn sooner during waking hours. It makes at most one extra check every five minutes per connection. If the browser is busy, it tries again shortly. The full message replaces the preview in the [Inbox](inbox.md).

In the [Inbox](inbox.md), **Seen** marks the last message LinkedIn reports as read. The Machine uses only receipts LinkedIn gives it during its usual sync. If LinkedIn doesn't share a receipt, there is no **Seen** marker.

## Titles and companies

It also keeps the titles and companies of your LinkedIn connections up to date on the people already in your Graph, from your Connections list. It doesn't open their profiles or add new people. When someone's title or company changes, their timeline says so, like "Now Head of Sales at Acme, was Sales Lead at Acme". The first time it reads someone, it only fills in their details.

The title comes from their headline, like "Head of Sales at Acme" or "VP Sales and Strategy", never a slogan. It finds them by their profile link, or by name and company. Without a company to compare, a full name only one person in your Graph has is enough. Their page also shows since when you're connected.

It reads very slowly: one page at a time, minutes apart, a few dozen pages a day, only during the day. About 3,000 connections take some four days. If LinkedIn pushes back, it stops until the next day.

## Job changes and birthdays

This is still being tested and is off. On a Machine you run yourself, `linkedin_catch_up` in `config.json` turns it on.

Once a day it then also reads LinkedIn's Catch up page: who changed jobs and whose birthday it is. That goes onto people already in your Graph. Work anniversaries are left out.

A job change becomes a to-do only when someone you're really in touch with went to another company and you haven't talked since. It comes with a short draft where you usually write to them, and goes out only when you send it. That is at most one a day and two a week, and most weeks none.

Where they went comes from their headline, so a to-do can follow up to a week later. The first time it reads the page, nothing on it becomes a to-do.

If LinkedIn refuses three days in a row, it stops reading that page. LinkedIn’s card on Connections then says so, with **Turn back on**. If LinkedIn asks you to sign in, it waits until you have.

A birthday counts for the **Birthdays** routine in [Routines](routines.md), like one from your calendar. It never replaces one you filled in yourself.

## What it can send

A reply in [Inbox](inbox.md), or a message you approve on a to-do. A reply starts when you press **Send**, from Inbox or a to-do alike, and replies go in order using your Machine's signed-in browser. Replies can reuse a tab in the background while your Machine reads older messages. If LinkedIn doesn't confirm a reply, your Machine checks for it without sending it again.

When a draft is addressed to a profile, its send preview links to the recipient's public handle or shows **LinkedIn profile** if the handle is unknown.

The LinkedIn welcome below follows its own schedule after you approve its texts.

LinkedIn doesn't offer an official way to do this. Reading and an occasional message you approved is very unlikely to cause trouble; mass or automated sending can get an account blocked.

Reactions show on the message they're on. Hover over a message or press and hold it to react from your linked LinkedIn account. Press **Remove reaction** there to take it back.

## LinkedIn welcome

The **Welcome new sign-ups** preset in LinkedIn sequences welcomes the people a connection of yours adds, like a sign-up step in Zapier: a connection request with a note, then a message 2 hours after they accept and another 3 days later.

Use **Welcome new sign-ups** in **LinkedIn sequences** to set it up. If sequences are disabled, use the standalone welcome:

1. On the LinkedIn card in **Connections**, open **LinkedIn welcome** and press **Set up**.
2. Write the note and the two messages. Put `first_name` in curly braces in any of the three boxes to insert the person's first name. The note counter estimates its length with a long first name.
3. Set the daily invite limit. Under **Adds people**, pick the key that adds people. If you don't have a Read & edit key, follow **Add a key** to **Settings**, **Apps**.
4. Press **Approve and turn on**.

From then on it sends these by itself, in your work hours. It skips people you're already connected with or invited, and stops for a person when they write to you or their profile has another name. Each invite and message shows in Activity.

Changing a text pauses it until you approve again. Careful pauses it too, and so does LinkedIn signing your Machine out or asking for a security check: **LinkedIn welcome** on the card then says it needs you, and why. **Pause** and **Stop** are there too.

The key starts it for someone with the tool `start_linkedin_welcome`, giving their `name` and `linkedin_url`.

## LinkedIn sequences

LinkedIn sequences are available when you connect LinkedIn. Each new sequence stays off until you approve it. If you already set up the welcome, it keeps its texts, people, and approval.

On the LinkedIn card in **Connections**, open **LinkedIn sequences**. Closed, it says how many are on or paused and when the next send is. It opens by itself when a sequence needs you; otherwise it stays as you left it.

If your Machine's browser is busy or LinkedIn can't be reached, a sequence tries again by itself: after half an hour, two hours and the next working day. Only then does it pause. Nothing is ever sent twice: when it's unclear whether something went out, it isn't sent again.

### When a sequence stops by itself

It asks you once, with a to-do and a notification on a work day: which sequence, why, how many people wait, and the button that fixes it. After three working days there is one reminder. The to-do closes itself once the sequence runs again. The LinkedIn row in **Connections** shows it too, like "2 sequences paused".

- LinkedIn couldn't be reached for a working day: it looks again once a day and goes on when that works. **Resume** tries right away.
- LinkedIn is signed out: press **Sign in to LinkedIn**. It goes on by itself within a few hours of signing in.
- LinkedIn's own limit was reached: it goes on by itself after a week. The account's daily limit is halved first. Raise it again under **Limits**.
- LinkedIn asks for a security check: press **Open LinkedIn**, finish the check, then press **Resume**. It never goes on without you. All sequences on that LinkedIn account wait, and so does reading job changes and birthdays, until LinkedIn reads normally again.
- A sequence that goes on by itself says when. To keep it off until you press **Resume**, open it with **Edit** and press **Keep it paused**.
- **Send messages you approve** was turned off for LinkedIn, under **Details**: it goes on once that is on again.
- Its LinkedIn account is no longer connected: connect LinkedIn, then approve the sequence again under **Edit**.

A sequence you paused yourself stays paused until you resume it.

If only one person's profile keeps failing, the sequence goes on without them. In **People** they show "Couldn't be reached, 2 tries". Add their link again to try once more.

Press **New sequence** and start from one of three:

- **Message existing connections (2 messages)**: a message, then a second one later.
- **Connect or message, thank on accept**: a **Message or invite** step, and a thank-you within the hour after they accept.
- **Welcome new sign-ups**: the LinkedIn welcome.

Each step is an invite, a connection request with an optional note, or a message. A **Message or invite** step has one text: it goes as a message to someone you're connected with, and as the connection request's note to anyone else, so the counter under it shows the note's room. Which one is decided when it sends: someone who connected with you while waiting gets the message.

A step after they accept follows it naturally. Each other step goes to anyone, only if connected, or only if not connected, right away or some minutes, hours or days after the step before, or after they accept. Add, remove and reorder steps.

Put `first_name`, `name`, `company` or `personal_line` in curly braces to fill them in. Someone with no known value for one is skipped, with the reason in the list.

Press **Approve and turn on**. It saves first. If something keeps it from turning on, the window shows what to fix, at the field it's about, and your texts stay saved. A placeholder needs its curly braces: `first_name` without them would go out as that word, so it isn't accepted. Closing the window with unsaved changes asks first.

Changing a text or a step pauses it until you approve again.

A limit above your account's isn't accepted: raise it first with **Limits** on the LinkedIn card.

Under **People**, press **Add people** and paste LinkedIn profile links, one per line, or **Upload a CSV** with a link, name and company per line. Up to 500 at a time. The list shows each person's step and state. **Stop** ends a person's sequence, **Remove** takes them out.

The list says when a step was skipped because its condition didn't apply, like "Step 1 skipped: not connected": nothing was sent for it. Someone added without a personal line their texts need shows **No personal line: add one to send** right away.

A person stops when they write to you, when they're already invited, when the profile isn't found, when the profile has another name, or when you press **Stop**.

A short form of a first name counts as the same name, like Alex for Alexander or Bob for Robert. Their messages use the name they were added with. If someone stopped because the profile has another name, add them again with the name on their profile. They go on from where they stopped, and nothing already sent goes again.

### A line of their own

Put `personal_line` in curly braces in an invite note or a message to say something different to each person. Under the note, the window shows how many characters are left for it.

Whoever adds the person writes the line: you, in a CSV with the header `link,name,company,personal_line`, or a key, with each person. You approve the texts around it once. The line itself goes out as written, without a separate approval.

**People** shows each person's messages as they will go out, with their line in bold: whoever needs a line first, then who goes next. Further down, press **Show messages**. **Edit line** changes it until it's sent, and the sequence keeps running. **Stop** ends it for that person. Someone without a line is skipped: press **Write line** and they go on. Activity shows what was sent.

A line is one line of plain text, up to 300 characters, without placeholders or links. In an invite note it has to fit LinkedIn's 200 characters together with the rest, which is checked when you add it.

### Limits and send hours

**Limits** on the Sequences list hold for your whole LinkedIn account, across all sequences, and Inbox replies count toward them:

- Connection requests: 20 a day, 5 an hour
- Messages: 50 a day, 10 an hour

Each sequence also has its own daily and hourly limit for new people, never above the account's.

A sequence spreads sends over its send hours, your work hours unless you pick others. Even a step set to go right away waits for its hours and limits. Each sequence shows its next planned send.

In **People**, only the person scheduled to go next shows "Sends at". Later people show an estimate, rounded to five minutes for today or tomorrow, and just the weekday farther out. Estimates can change as people reply or accept, or as other sends use the account's limits. A person who needs a line, is waiting for an accept, or is too far out has no estimate.

### Add people with your API key

Zapier, Make or your own script can add people with a Read & edit key. In the sequence, under **Who can add people**, press **New key**. It makes a Read & edit key named after the sequence, for a year, and ticks it. Copy the key right away: it shows only once. Save, or approve again if the sequence is on. A key you made in **Settings**, **Apps** shows in the same list. Then send one request per person:

- `POST` to your Machine's `/mcp` address, with the header `Authorization: Bearer` and your key, and `Content-Type: application/json`.
- The body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` and `personal_line` are optional. Leave out `personal_line` when the texts don't use it. When they do, someone without one is skipped, and the answer says so.
- Adding someone twice changes nothing, their line neither.
- A key can add up to 500 people a day. Someone already in it doesn't count. Past that, the answer says when it works again.

`list_linkedin_sequences` gives the names of your sequences, and `needs_personal_line` on one whose texts use it. A connected AI in Ask can use the same two tools. AIs connected with Read & edit, like ChatGPT or Claude, show under **Who can add people** too: ticked, they can add people the same way.

## Connect it

1. In the dashboard, open **Connections**, then **Chat**, and pick LinkedIn.
2. Pick **Work** (with its company) or **Personal**, then press **Connect**.
3. Press **Sign in to LinkedIn** and sign in in your Machine's browser. It connects by itself once you're in.

On a hosted Machine, your setup page at app.themachine.computer/setup works too: go to **More sources**, open LinkedIn, sign in when it asks, then press **Connect**. On your own computer, `assistant connect linkedin` does the same in a terminal.

A second LinkedIn account gets a browser of its own. If LinkedIn signs your Machine out, see [Signed out of a site](signed-out.md).

## If LinkedIn asks for a code

LinkedIn often emails a code the first time your Machine signs in. Type it in the sign-in dialog under **Code** and press **Sign in**. The page stays put while you type.

If LinkedIn goes back to the start, or nothing happens for two minutes, wait a minute and press **Try again**. If LinkedIn shows a robot check, finish it in your Machine's browser.

## Remove it

- In the dashboard: **Connections**, open LinkedIn, **Details**, then **Disconnect**. It stops reading. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Sign it out on LinkedIn

In LinkedIn, open Settings, Sign in and security, Where you're signed in, and sign out the session of your Machine's browser.
