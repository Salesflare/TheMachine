---
title: Calendar
area: calendar
summary: The week ahead in one place: meetings, to-dos that are due, snoozed to-dos and promises.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
---
## What it shows

Your days from today on, with:

- meetings from the calendars you connected,
- to-dos due that day, and snoozed to-dos on the day they come back,
- check-ins on work you handed off,
- promises with a date,
- [trips and events](calendar.md#trips-and-events) from your booking and ticket mail.

A meeting on two calendars shows once. A calendar someone shared with you shows their events muted, with their first name; those never make a to-do. All-day and multi-day events show as all day, on each day they cover. A trip is first on each of its days in Agenda, and one band across its days in Week and Month, like "Lisbon trip".

A plan made together is one promise, marked "With" and their name. A promise about a meeting that day with the same person sits on that meeting's row.

**Overdue** comes first. A meeting with an open to-do shows it: **Prep ready**, **Preparing** while The Machine works on it, or **To-do**. A to-do that looks done (you already answered, or its run found it done) is not shown as **Due**.

## Agenda, week or month

- **Agenda** lists each day. Scroll down for later days, or up (or **Show earlier days**) for earlier ones. It goes back to a week before you connected your calendar, and a line at the top says from which day. Once its [history](history.md) is in, it goes back about a year. Your calendar is read 30 days ahead. Days after that are read when you open them, in every view. If a calendar can't be read then, its name shows with **Try again**.
- **Week** shows a grid, Monday to Sunday. On a phone it shows three days.
- **Month** shows the whole month. A computer shows up to three items a day; a phone shows dots, and a tap lists that day.

**Today**, ‹ and › at the top move through the weeks or months. The view you pick is remembered on that device.

In the week grid, events at the same time sit side by side while each stays readable. The rest show as **+N**, which opens that day in the agenda.

## Open something

Click a row to open its to-do's chat, the promise, the trip or event, or the meeting. A meeting you can't change here, like someone else's or one with guests, shows its details: when, where and who. Someone your Graph knows, and the organizations and projects the meeting is on, are links to their page. Someone the invite gives no name shows by the name your Graph has for them, else by their address.

On a meeting with a to-do, the row opens the meeting and its label (**To-do**, **Prep ready**) opens the to-do. On a phone, open the meeting and tap its to-do under **To-do**.

**Open in Google Calendar** (or **Open in Outlook**) in the **⋮** menu at the top right opens it there. Looking changes nothing.

A meeting room booked on a meeting shows under where, never as a person or in your Graph.

A meeting link shows as its service, like Zoom, Google Meet or Teams, or as **Video call**. Open the meeting to join.

Files attached to a Google Calendar invite show under **Files**, each a link to where it is. Your Machine keeps only the title and the link, never the file.

## Trips and events

When a flight, hotel, holiday home, train, bus, ferry, rental car, taxi or airport parking booking reaches your mail, your Machine adds it to a trip. Bookings for one journey go on one trip, from any of your mailboxes: the train to the airport, the flights, the car, the stay and the way back. Bookings join when their days overlap or one picks up where the other ends.

The trip shows as one band across its days. Open it for each booking in time order, with its times, address, booking code and seat.

Tickets for a concert, a match, a festival or a conference make an event, one per event, with where it is, the booking code, seat and number of tickets. A second order for the same event goes on the same one. An event booked on your work mailbox is Work, otherwise it's Personal. Tickets for something during a trip go on the trip instead.

For a trip still ahead, your Machine says what is missing, like **No place to stay booked for 2 nights**, or nothing booked from the airport to your hotel. Those lines are muted and tagged **No booking**. A trip with no stays at all only says **No stay found in your mail** on its page, as you may be staying with friends.

- Each line says who the booking came from, like **From Example Tickets**, and opens that mail.
- If a to-do came from the mail, like paying for the tickets, **Open the to-do** shows it.
- A changed booking updates its line, and a canceled one goes. When every booking is canceled, the trip or event goes too.
- A booking for someone else, like a colleague's flight sent on to you, stays off your trips.

### Your next trip above your to-dos

This is still being tested and is off. On a Machine you run yourself, `trip_line` in `config.json` turns it on.

From a week before a trip until it ends, one line above your to-dos shows it: its dates, then tomorrow's or today's flight, train, bus or ferry with its time and seat. When a mail changes a time, the line says the new and the old one for two days.

If some nights have a stay and others don't, the line comes two weeks ahead and counts them, like **1 night without a stay**. The Calendar's band shows that count too.

With this line on, a trip's page also keeps up with what was canceled:

- A canceled booking stays on the page, muted, as **Canceled: …**, while the rest of the trip goes on.
- A [refund](promises.md#refunds) promised for a booking is on that booking's line: when it is expected, that it is late, or that it came in. A late one has one to-do, which names the trip. **Open the to-do** opens it.

Tap the line to open the trip. **×** hides it for that trip, on all your devices. It isn't a to-do and never sends a notification.

### How bookings are read

Most confirmations carry their details in a form your Machine reads without AI. For one that doesn't, like a forwarded mail or a small booking site, your [model](model.md) reads the mail in the background, a few at a time, and waits while you're near your usage limit. Booking mail from the year of [history](history.md) your Machine keeps is read in the background once that history is in.

## Meeting notes and transcript

A meeting's details have two parts. **Notes** is the summary: decisions and action items. **Transcript** is what was said, word for word. It starts folded, with how long it runs; **Show** opens it.

If they don't load, it tries again by itself for about half a minute. After that, tap **Try again**.

Each has its own **Add notes** or **Add transcript**, **Upload file** for a Markdown or text file, **Edit** and **Remove** (tap twice). What goes in one stays there. On a meeting you can change, **Notes** under its form opens them.

With [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) or [Notion](notion.md) connected, its notes show in Notes and its transcript in Transcript, marked **From Zoom**, **From Google Meet**, **From Teams**, **From Granola**, **From Fireflies** or **From Notion**. They never replace what you added: when both are there, both show.

Notes can also come in the meeting's own calendar event, added after it started, or by mail from Zoom or Gemini. After the meeting ends, The Machine makes to-dos from them only for clear next steps. The same notes coming two ways make one to-do, with the meeting as its source: "Source: notes from" the meeting.

Promises made for you in a meeting count, also in notes a teammate forwards. Two things get a check first: someone you never dealt with saying you agreed to free work, a lower price or a payment, and a request to send things to an address you never used.

When a meeting's notes or transcript come in, The Machine writes its own notes by itself, marked **The Machine, with context**. They show next to yours and the app's and never replace them.

They have a short summary, decisions, and action items with who does them, in the meeting's language, plus a part or two that the kind of meeting needs, like objections on a sales call. To get names and roles right, it reads the transcript (else the app's notes), who was invited as your Graph knows them, earlier meetings with them and open promises.

Names the transcript misheard are written as your Graph has them. When it isn't sure, it says so: "Dentrion (likely Deltrian)". Unnamed speakers get a name only when it's clear who they are. Someone's job or organization said in the meeting shows under **People**, and your Graph learns it.

**Checked against the deck** lists numbers, names or facts said in the meeting that a shared file says otherwise. It checks files emailed with the guests around the meeting and your own documents that fit it, from [Docs](docs.md), [Notion](notion.md) or [Obsidian](obsidian.md). It names the files it checked.

It runs once per meeting, on your cheaper background model, within your usage limits. While it writes, the meeting says **Writing notes…**. If it couldn't, **Try again** is there.

The Machine can add them too. Ask on a to-do, like "add this transcript to today's board meeting". A transcript goes in Transcript, a summary in Notes. A meeting with them says **Notes** or **Transcript** in the Calendar.

The Machine reads both for the meeting's follow-ups. They are Work or Personal like the meeting, and go to your team only when the meeting does.

A meeting opens with these details wherever you find it: on a timeline, in a message search or as a to-do's source. **Original invite** in the **⋮** menu at the top right shows the invite as it came in. On a phone it opens as its own screen: **Back** at the top left, or your phone's Back, takes you to where you were.

### Conversations outside a meeting

A recording from your watch, phone or computer that matched no meeting shows on the day and time it began, as one thin muted line with its title. It never takes room from an event or makes you busy, and isn't in the day's count. Month shows nothing in its grid. Only you see them, also when you share a calendar.

More than three on a day are one line, like **12 conversations**. Press it to see each.

Press one to open its notes, with **Transcript** folded below. **Delete** in the **⋮** menu removes the notes and the transcript together, and what quoted them. It asks once. Found in a search, a recording opens the same way.

## Add or change an event

Your own Google calendar can be changed from here only when its sign-in may write. The ones The Machine sets up only read, so then you change events in Google Calendar itself. [Which sign-in may write](google-calendar.md#what-it-can-do). Outlook and other calendars only show.

With a sign-in that may write, **New event** adds one (on a phone it's under **+** in the top bar): pick the calendar, a title and the time. Click an event without guests on that calendar to change it, or **Delete** it (tap twice).

**Where** suggests places as you type: ones you used before and your organizations first, then addresses from [OpenStreetMap](https://www.openstreetmap.org), a free map. Only the words you type are sent to look them up. Pick one or keep your own text.

With a self-hosted Machine you can also pick your own Photon address lookup, or turn it off: `place_search` in `config.json`.

**Invite** adds people from your Graph, or any email address. It's there on your own calendar only. Who gets an invite is listed above the button, and the button says who or how many: **Add and invite Kim**, or **Add and invite 2**. Google sends the invitations when you tap it, not before. Without guests nobody is invited or gets an update.

A to-do can offer a change too, like a pick-up to add. It shows exactly what changes, and only your **Add**, **Save** or **Delete** makes it. On your own Google calendar it can also [invite people](google-calendar.md#invite-people-from-a-to-do).

**Edit** on it changes the title, day, time, place or notes first, and for a new event which calendar it goes on. What's on your screen when you tap is what goes in. A start without an end takes an hour. Close it without adding and the to-do says **Edited, not added**: open it again and your changes are there.

**Invite** in the same form adds people, as on the Calendar page: for a new event, and for one you organize that has no guests yet. Tap the × to take someone off. A calendar that can't send invitations says so and leaves them off.

On a Personal event it offers up to two people you usually take along, like **Invite Kim**: your partner, if you told your Machine who that is, and whoever you invited most in the last year. Nothing goes out until you tap **Add and invite Kim**.

No meetings yet? Without a calendar, **Connect your calendar** opens Connections: connect [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) or [another calendar](other-calendars.md).

## School days

When mail from a school, daycare, club or camp says there is no school, that it closes early, or that your child has a trip, a match or a performance, your Machine can note the day. It also reads such mail when your partner sends it on. The day is in your Calendar here, like "School closed" or "Trip to Willow Farm". Your morning summary has the ones of today and tomorrow.

One to-do comes when a closed day falls on one of your work days, or when the day needs something: pick them up earlier, bring, sign or pay. It comes two weeks before, never twice, and not when another to-do already came from that mail.

The same day in several mails shows once. When a later mail moves it or calls it off, your Calendar follows, and a to-do you did nothing on closes by itself. If your Machine knows your child's class, from what you told it, it leaves out other classes. If it doesn't, the day names the class the mail names. It never guesses which child.

Click a day to read its mail. It's always Personal and never shared with your team. These days are never added to your Google or Outlook calendar by themselves.

This is still being tested and is off. On a Machine you run yourself, `school_days` in `config.json` turns it on. At most five mails a day are read, by the [model](model.md) you use for your work, or on Included AI by its larger one, until 80% of the month is used. On a small model it doesn't run.

## Plans from your chats

This is still being tested and is off. On a Machine you run yourself, `chat_plans` in `config.json` turns it on.

When you agree with someone in a chat to do something on a day, like "Saturday at 2 at ours" and "yes!", your Machine can make a to-do that offers it for your Google Calendar. It shows the day in words, like "Tuesday, January 12", beside the message it came from. **Add to calendar** adds it. Nothing is added until you tap it, and nobody is invited unless you add them under **Invite**.

It needs a yes from one side and a question from the other, one of them you, in the same chat. A maybe, a joke, or a plan between others in a group gives nothing. Two plans in one chat are two to-dos. Each plan comes up once, and not at all when a calendar already has it. When the plan is called off or moves, or you add it yourself, its to-do closes. An event you already added stays in your calendar: change it there.

When a later message gives or changes the time or place, the open to-do follows, with a line that says from what, like "Sam: 1 pm would be good". If it was only suggested and you haven't answered, the line says it was suggested. A no takes it back out.

If you edited the event yourself, yours stays and one button offers theirs, like **Change it to 13:00**. If you already added it, a new to-do offers to change that same event.

Some words can mean two days: "in 8 days" is a week from today in German, French and Dutch. Then the to-do asks which day you agreed on. Pick one, and it has its **Add to calendar**.

When nobody said how long, it takes an hour. Without a time, it's for the whole day. A choice nobody settled, like "the park or the pool?", is not filled in. While GPT-6.2 Sol reads your messages, the to-do shows that question as still open. An emoji on a message can be a yes to it, but never picks between two.

It works while GPT-6.2 Sol reads your messages, or on [Included AI](model.md): the [models](model.md) that did well enough in our tests. On Included AI, a chat that may hold a plan is read once more. That counts toward your month, and stops once 80% of it is used.

## Clashes with your other calendar

When a work meeting overlaps something in your personal calendar, or the other way around, The Machine makes one to-do about the newer of the two. It can draft a short note to move it, or offer to decline. Nothing goes out until you approve it.

An event that overlaps several is one to-do, about that event. A new overlap joins it while it's open. Once it's done or dismissed, only a meeting made or changed later brings it back.

All-day, free and tentative events never count, and each clash comes up once, unless it goes away and comes back.

Google's working location, focus time and out of office don't count either. Neither does a block of your own that holds other meetings, like an office day: only the meetings in it can clash. A block with nobody else on it and no meetings in it, like a flight, still clashes with an event that has others on it.

A Work to-do only says there is a conflict, so your team never sees the personal event. Only you see what it clashes with: the first two, then how many more. A to-do you did nothing on closes by itself when you move, cancel or decline one of the two, when its clash is on another to-do, or when it wasn't one after all.

## Ready for your meetings

Before a meeting with people from outside your company, The Machine makes one to-do: **Prepare for** the meeting. It's a short briefing:

- **Who:** who they are, from your Graph, with something from their background when it's known.
- **Organization:** what their company does, for whom and at what price, when that matters for the meeting.
- **So far:** what you discussed, asked and offered, and where it stands. Those messages are the to-do's sources, after the meeting.
- **Agreed earlier:**, **Changed since:** and **Still open:** what came out of earlier meetings with the same people, each line with the meeting or message it comes from.
- **Open promises:** what you or they still owe, from the promises on your Machine.
- **Open questions:** what is still unanswered.
- **Decide or bring:** what to settle or bring along, and what they'll likely care about.

When new messages about the meeting come in later, what they say goes on top as **Changed since:** and the rest of the briefing stays.

It comes on the morning of a work day: the meeting's own day when it's in the afternoon, else the work day before. It is there to read: **Done** when you have read it. A promise or question in it that needs doing has its own to-do.

Ask about the meeting in its chat, or add what you know: The Machine answers, or works your note into the briefing, like **Decide or bring**, and learns from it. Nothing is sent from a briefing.

Earlier meetings count when someone from outside is in both, whatever the meeting was called and whichever address they used. It reads the notes your Machine has: yours, your meeting app's, or the notes it mailed you, else the transcript or the notes in the calendar event. The newest ones weigh most, and a point settled later isn't shown as open.

Notes and messages from [History](history.md) count too, so a briefing knows about meetings from before you started.

A work briefing reads no personal notes, and nothing from someone else's Machine. You may read it on a shared screen, so a mail on your work mailbox that only led to Personal to-dos stays out too, like a question about photos for a party. Its text stays with you: a handoff never takes it along, and it can't go out for review. With no notes, those lines aren't there.

It uses what is already on your Machine. For a first meeting with someone at a company, it also reads the home page of the company's website.

It also does a short web search on their name and company. It uses your own ChatGPT or Claude sign-in, which takes a little of that plan. If you set up a search provider in OpenClaw, it uses that one. With Included AI, an OpenAI API key or another model and no provider, nothing is searched. To keep only the sign-in search off, set `meeting_prep_signin_search` to `false` in `config.json`.

Only their public name, company name and website go to the search, never your messages. What it found comes with a link and is reused for 30 days. On ChatGPT the model names the link and nothing checks it: open it before you rely on what it says. The to-do's chat shows **Searched the web**.

So a first meeting you said yes to can get a briefing before you have exchanged a word: what their company does, what that means for you and, when it's known, who they are. With only a first name, it keeps what the search finds only when that points to one person. With **Look up work contacts** off (Settings, Security), nothing is looked up or searched.

A meeting that repeats gets one only when there is something since the last time: a message, notes, a promise. It says what is new, not what the last briefing said. It comes once the time before is over, for two repeating meetings a day at most.

A meeting with only your own team has a briefing only when earlier notes of the same series (or the same title, with one of them on it) leave a point for you: your own open step, a question to you, a decision still to take, or a promise you made. Steps only colleagues owe give none. It doesn't look up your colleagues, and it arrives on the meeting's own morning when it can.

With nothing useful to say, there's no to-do. Personal and declined meetings get none. A meeting that moves keeps its one to-do, at the new time. A dismissed one doesn't come back, and one you decline or that is canceled closes its to-do by itself.

When an update changes what a briefing holds, open briefings for meetings still ahead are written again once, in the new form. Their title, sources and place in your list stay. One you changed, snoozed or closed stays as it is, and so does one for a meeting starting in the next few minutes.

The meeting's details show its to-do under **To-do**, one tap from its chat.
