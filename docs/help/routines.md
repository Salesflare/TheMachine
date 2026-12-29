---
title: Routines
area: cards
summary: Work your Machine does on its own, on a rhythm, like a Monday summary of your open deals. It only reads.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
---
## Make one

Open **Routines** in the sidebar and say what it should do and when, in one line: "every Monday at 9, sum up my open deals" or "every weekday morning, list the emails I still owe a reply". Then **Add**.

Without a time it runs at 8:00. The time is on your Machine's clock. Its first run gives it a short name.

**Add** first does a test run, so you see what it gives before you keep it. Nothing is sent or saved. Then **Add** keeps it on its rhythm, **Change** tries other words or a new name and **Cancel** drops it.

## Ask for one in a chat

In the chat of a to-do, in your chat with The Machine or in [Talk](talk-live.md), just ask: "can we repeat this every week?", "keep an eye on this", "do this every first Monday until June 15". It's on right away, without a test run, and the chat shows its name, its rhythm and the next time, with **Open** and **Change**.

One you ask for on a to-do builds on it: each run reads what came out of that to-do and who you already wrote to, so nobody gets the same message twice. The to-do shows "Repeats weekly on Wednesday", also once it's done. Tap it to open the routine.

When a run has messages to write, up to three come as one to-do, ready for you to read and **Send**. Nothing goes out by itself. A result without a message reaches you as a notification, and a run that finds nothing new stays quiet.

Ask about them the same way: "what do you do for me every week?", "make that 9 o'clock", "pause it", "run it now", "stop repeating". When a reply says something is scheduled, it is: The Machine checks the reply against your routines before you see it.

## When something happens

A routine can also run when a message comes in. Start with "whenever", then what happens, a comma and what to do: "whenever a customer reports a bug, check GitHub for existing reports and prepare a follow-up". Add a condition with "only if": "whenever an invoice comes in, only if it is over 1,000, add it to my sheet".

Its test run is a **Test against history**: it lists which messages of the past 14 days would have started it, and nothing runs. In a busy inbox it checks the latest few hundred and says how far back that got; when your messages start later, like a newly connected mailbox, it says where they start. **Test against history** on its card does it again. Its card says **When** and what happens, in place of a rhythm.

**Try it on the latest one** then runs it for real on the newest message it found, and shows the result with what it read and what it left out. It sends and saves nothing. **Try it on the next one** takes another message.

To run a skill this way, choose **Run when…** on it in Learning > Skills. Its card names the skill.

It looks at mail and chats unless your words name a service ("on Slack", "by email") or meetings ("a meeting invite"). Name an address or domain ("anyone at acme.com") to watch only those. Name a company, Work or Personal to stay in that area.

It only looks at messages that come in after you add or resume it. It never runs for imported history, what a newly connected account brings in first, your own messages or anything The Machine made, like a routine's draft.

Each run stays in the area of the messages that started it: it reads only that area's messages and uses only what The Machine learned there, and its drafts wait for you on a to-do like any routine's.

Plain checks come first: the kind of message, who sent it, its area. Only when your words need judging, like "reports a bug", does a small AI model read the new messages, in batches and with a daily cap, so it stays cheap.

Messages in one conversation start one run, and a conversation that started one doesn't start another for 12 hours. A Slack direct message counts as one conversation; a channel goes by its threads. A customer's new reply in an Intercom conversation counts as a new message, and the small model reads that reply.

A run that is still waiting takes new messages in its conversation along. When messages come in several conversations at once, each gets its own run, one after the other.

Its card says how many runs it starts a day: up to 50 unless you pick another number. Change when has Runs a day: 20, 50, 100 or No limit. When the day's runs are used up, the card says Paused for today and counts the messages left out. Raise the limit starts it again right away.

With No limit, the daily cap on messages the small model checks and your usage budget still apply, and so does each routine's own daily usage budget: when that is used up, it is paused until tomorrow.

**Change when** switches between a rhythm and "whenever ..." words. **Pause** stops it looking; after **Resume** it starts from what comes in next.

## Templates

Under **Templates** at the bottom of Routines, **Add** turns on a ready-made routine. It runs once right away, then every morning at 7:30 (Spam cleanup every hour, Second-hand finds every 3 hours, Connect the dots, What changed? and Discoveries once a week, Subscriptions and trials once a month). Its card shows its words like any routine, and **Edit** changes them or its name.

Being tried out, so you may not see it yet: on a new Machine, Birthdays, Subscriptions and trials, and Discoveries can already be on. Each comes on by itself once there is something for it: a birthday it knows, charges in your older mail, or something to look up and an AI that can search the web.

The card of one that came on by itself says **The Machine turned this on for you**, and its first to-do has **Turn off**. One you ever had, paused or stopped never comes back by itself.

With GitHub or Stripe connected, the list starts with an example of a routine that runs when something happens:

- “Whenever a check fails on main in GitHub, tell me what broke and why”
- “Whenever a Stripe payment fails, draft a friendly email to the customer”

**Add** shows its test against history first, and **Add** there keeps it. What it tells you is on its card and in a notification; a draft waits for you on a to-do. The example goes away once a routine of yours runs on that service.

When a lot of newsletters come in and Newsletter cleanup is off (25 or more in a week, from at least 5 senders), a line above your to-dos says how many came and what it would do, with **Turn it on** and **No thanks**.

Spam cleanup is offered the same way when 5 or more mails were moved to spam by hand in a week. **Turn it on** adds it as **Add** does here. **No thanks** means it isn’t offered again, and a template you had before never is.

**Newsletter cleanup** makes one to-do per area (work and personal) with the past day’s newsletters, each with **Keep** or **Unsubscribe**. Unsubscribe uses the list’s one-click link, or its unsubscribe email from your address when sending is on. Otherwise The Machine unsubscribes on the list’s page in its own browser. A login, captcha or choices there are yours: the row says why, with **Open unsubscribe page**.

Only want no to-dos from a list, and keep its mail? Say "Nothing from this list needs a to-do" in the chat of one of them.

Receipts, orders and payment notices are left out. Mail that came through a group address, like a Google Group, is listed under who wrote it and never unsubscribes you from the group. When the sender has no unsubscribe of their own, its row says **Unsubscribe by hand**.

**Spam cleanup** checks every hour for mail from unknown senders that got past your spam filter. What looks like spam waits on one to-do. Pick **Spam** or **Not spam** there: Outlook moves spam to Junk, Gmail marks it as spam. New ones join the same to-do while it’s open. A sender you marked as spam before comes with **Spam** already picked.

Spam that goes by itself is being tried out, so you may not have it yet. Then obvious spam goes to your spam folder without asking (Junk in Outlook): pitches sent to everyone, scams, phishing, fake invoices, and any sender you marked as spam before in that mailbox. Nothing is deleted. Mail from anyone you know is never moved, nor mail through a list or group.

What may be worth a look still waits on the to-do, each with a short line on why: something in your field, press, an event, or a real person who wrote it for you.

What it moved is on the routine’s card under **Moved to spam**, newest first, for 30 days: who, the subject and why. **Not spam** puts it back in your inbox and never moves that sender again. Taking it out of spam in your mailbox does the same. After a **Not spam**, it asks about that kind of mail again for a week.

It moves at most 25 emails a day and puts the rest on the to-do. No notification: the morning summary says in one line how many it moved.

Gmail connected read-only, as on a hosted Machine, can’t move mail to spam. There, spam waits on the to-do: **Spam** gives a link to mark it in Gmail, and The Machine doesn’t ask about that sender again. With no mail account connected, the template shows **Connect mail** in place of **Add**.

Unknown means you never wrote to them, and a “Re:” only counts as a conversation in a thread you wrote in. Mail that came through a group address, like a Google Group, counts under who wrote it, never the group.

A sender you picked **Not spam** for isn’t asked about or moved again in that mailbox. What you moved to spam yourself also helps it spot similar mail.

**Spam** moves only that email, never the rest of its conversation. Mail through a group or mailing list is looked at fresh each time.

Nothing on a cleanup to-do changes until you confirm there, or say yes in [Talk](talk-live.md). Tap a sender to read the email first: it stays unread and nothing changes. Opening a newsletter loads its pictures. From Spam cleanup, web pictures stay off, so the sender can’t see it was opened.

Senders you decided on aren’t asked again. A day without newsletters or spam makes no to-do, and these to-dos never send a notification.

### Inbox Cleanup

Being tried out, so you may not see it yet. It takes the place of Newsletter cleanup and Spam cleanup: one routine, and one to-do for all your mailboxes. That to-do sits under Personal, and each row says **Work** or **Personal**.

Its card has four switches: **Mark spam**, **Unsubscribe from newsletters**, **Archive what needs no attention** and **Read, sum up, then archive**. When you add it, all but the last are on. Where a mailbox is read-only, the switch says so: you mark spam there yourself, and nothing is archived.

Every row goes along with the cleanup unless you press **Keep**. It says why it is there, like “Never opened, 12 this month”. A newsletter you often open comes with **Keep** pressed. Tap a row to read the email under it. For spam, web pictures stay off.

With **Mark spam** on, obvious spam can go to your spam folder by itself, as Spam cleanup does. Its card lists each one for 30 days, with **Not spam** to bring it back. Only spam it isn’t sure about is on the to-do.

The rest waits until you press **Clean up**. **Undo** brings it all back for a day, except an unsubscribe: that one is final. New finds join the same to-do while it is open. It shows up to 25 rows, and more follow after those.

**Archive what needs no attention** suggests newsletters and automated mail you left unread for 3 days, from senders you hardly ever open. Never mail from someone you know or with a star. Anything that looks like an invoice, a security notice, a booking or a question is left out too.

**Read, sum up, then archive** is for newsletters you do read but didn’t get to: at most 8 a day, each in two lines on the to-do.

A conversation with something open in it stays in your inbox: another to-do, a promise, a reply that still has to go out, or a newer message you haven’t seen. It checks that again right before archiving, and the row then says it was left in your inbox.

**Keep** on spam or a newsletter means that sender isn’t suggested again. For archiving, that is after three times.

If you had Newsletter cleanup or Spam cleanup, they move over by themselves, with only their own switches on. Senders you decided on stay decided, and a paused one stays paused. One whose words you changed stays as it is, with **Move it over** on its card.

Once every sender is decided, the to-do says it’s finished and **Mark done** is on it.

**Daily digest** picks the few newsletter pieces worth your time, once a day, in one to-do. Each one says in a line why it matters to you. Tap it to read the email, or use **Open in your mail**. Only newsletters: never mail from people, receipts or senders you unsubscribed from, and never what you already read. When nothing stands out, there is no to-do.

It learns what you care about from what you open, star or archive unread, and from **More like this** and **Less like this** on each pick. The topics it picks for are on its routine’s card under **More of** and **Less of**. Remove one with ×, or add your own. Dashed ones it learned itself. A new digest replaces the open one, and it never sends a notification.

It reads only the sender, subject and start of each new newsletter, and asks your AI one short question about them, with a daily cap, so it stays cheap. **Change when** sets its time. Once you change its words, it runs like any routine on your words.

**Birthdays** makes a to-do for each close contact whose birthday is today: people you write to yourself, like friends, family and regular contacts. Each comes with a short greeting drafted where you usually talk with them, like their WhatsApp chat or your email thread, in their language. It goes out only when you send it. Nobody you already wished one that day gets a to-do.

Birthdays come from your calendars (Google’s birthday events and Birthdays calendar, read each morning even when they aren’t synced, and Outlook’s Birthdays calendar), your Google contacts on a self-hosted Machine and a date field named Birthday on a person in the Graph. When none of them holds a birthday yet, its result says **No birthday info yet** and how to add some.

**Import birthdays from Facebook**: once Birthdays is on, a to-do offers to read Facebook’s birthdays page. Tap **Import** and The Machine opens it in its browser, scrolls until every month has loaded and reads each friend’s name and birthday. It shows how many it found and who matched people in your Graph by first and last name. A name that more than one person has is skipped and listed.

Only **Save** keeps them, on each person’s page: the birthday, and their Facebook profile picture for someone who has no photo yet. A birthday or picture you set there stays, and a photo they already have is never replaced. Nothing is written to Facebook.

It never reads again by itself: **Import again** on the to-do does. The browser has to be signed in to Facebook. If it isn’t, tap **Sign in to Facebook** on the to-do and sign in there; once you’re in, it reads the page by itself. The Machine never signs in for you.

Friends nobody in your Graph has are counted, with a few names. **Add … as personal contacts** adds them all at once, also after Save: each with their name and birthday, never shared with a Work Fleet. A name someone in your Graph already has, or someone you deleted permanently had, is skipped. Birthday reminders still only come for people you write to.

**Undo** on the to-do takes exactly those people away again, also after **Import again**.

**Subscriptions and trials** reads your receipts, invoices and renewal notices once a month and puts your subscriptions in one to-do: what each costs, when it charges next, and a flag when a trial ends or a price goes up. Only ones it is sure of are listed. When nothing is found, there is no to-do. With [Admin](admin.md) on, they are all in its list too.

Pick **Keep** or **Cancel it** for each. A kept one isn’t asked about again unless its price changes. **Cancel it** gives their cancel page or a draft asking them to cancel, which goes only when you send it. Between runs it checks each day and makes a to-do when a trial or renewal charges within 7 days.

To have it done on their site, like moving to a free plan, ask in the to-do's chat. Asking there is your OK: The Machine does it in its browser, and anything beyond what you asked waits for your confirm (see [Do it](do-it.md)).

**Stay in touch** nudges you now and then to reach out to someone close, only when there is a real reason. On its card, pick who is in it from a short list of people you write with yourself, both ways, over months, or tap **Someone else** to find anyone else in your Graph by name or address. Enter adds the top match, Esc closes. Work contacts and colleagues don't show there. Remove someone with ×.

A nudge comes only when you haven’t talked in much longer than usual and there is something specific to say: news they shared, also from the summary on their page, a promise still open or a message you never answered.

News with a date still ahead, like a move next month, is looked at again just after that day, with their latest messages. It is one to-do with the reason and a short message drafted where you usually talk, in their language. It goes out only when you send it. Nothing to say means no to-do.

It sends at most two nudges a week, one per person a month, and none to someone you talked with lately. **Not needed** on a nudge makes it wait longer for that person, and longer again each time.

It never sends a notification, and it stays Personal: never shared with a Work Fleet, never built on work (what reached your Work accounts, or a promise or fact about work), and drafted in a conversation outside work when you have one.

**Second-hand finds** watches a search on a second-hand site, like Marktplaats, Vinted, eBay or Facebook Marketplace. Search there with the filters you want, copy the address of the results and paste it in after **Add**. Add filters in your own words if you like, such as “under 300, within 30 km, no ‘for parts’”. Each search is its own routine, so add it again for the next one.

Every 3 hours it opens the search in The Machine’s own browser and looks for listings it hasn’t seen yet. Price, distance and words you left out are checked first, in plain code.

Each new listing that passes is opened and your AI judges its condition from the photo and description, and the seller from their reviews, rating and account age. The good ones go in one to-do, each with its photo, title, price and a one-line verdict. Tap one to open the listing in The Machine’s browser.

While that to-do is open, new finds join it on top, its count goes up and it notifies you again, since good deals go fast. Mark it done and the next find starts a new one. A run with nothing good changes nothing.

It stays polite and cheap: one read of the search per run, at most 6 listings opened per run with a pause between them, and at most 40 listings checked a day across all your searches. Each check is one short question to your AI with one photo. The first run checks the newest few and takes in the rest as seen, so later runs bring only what is new.

When the site asks you to sign in, shows a robot check or stops the read, a to-do says so, with **Open** to see it in The Machine’s browser. Sign in or pass the check there yourself; the next run reads again. The Machine never signs in or solves a check for you, and it never contacts a seller, bids or buys.

**Change search** on its routine’s card takes a new address or filters, and **Change when** another rhythm, like “every 6 hours”.

**Reorders** reads the order confirmations from online stores in your mail and notices what you buy again and again, like coffee, pet food or vitamins. When one is likely due again, it makes a to-do with the item, the store, the last price and when you last bought it.

**Check out at the store** opens [the store's checkout](shop.md) with the same item and quantity, when The Machine can verify a match. If it can't, it opens the item's page there. Review and pay on the store's page. The Machine never buys anything for you.

It needs at least three orders of the same item at a steady pace, so a one-off or an odd gap makes no to-do. For now it reads stores that run on Shopify. Your AI reads only new order mail from those stores, in one short question per run. These to-dos never send a notification, and ordering the item again closes the open one.

**Connect the dots** reads your recent threads side by side once a week, looking for work that only shows when separate threads are put together. For example, three customers report the same bug and another thread has the fix, or a family date clashes with a booking.

It makes at most four to-dos a week, each quoting the messages it joins, with a draft or plan ready. Work and Personal are never mixed. A weak link, a date already over or something a to-do already covers makes no to-do, and threads it joined once aren't joined again. A week with nothing clear says **Nothing new**.

It reads each thread once, and again only when a new message comes in, so a week costs your AI a few short questions. **Run now** looks right away. **Try it** in **Edit** shows what it would make, without making to-dos.

**What changed?** checks new messages against older ones each week, in your email and chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom and more), also across them: a WhatsApp message can change what an email said months ago. Work and Personal are never compared. It isn't on for everyone yet: it shows under Templates only on Machines where it was turned on.

A feature you shipped might remove a buyer's objection, a recommendation might fit a new need, or a decision you explained might rest on an assumption that no longer holds.

A to-do says plainly what changed and against what, like "Acme now says the export is live; their March email said it was missing" or "your March WhatsApp message", with both messages and a draft or comparison.

Someone's new job counts too, when LinkedIn says they moved to another company and their own earlier words give a reason to write now, like "my manager didn't approve the budget". That is at most one a week, with a short message ready. A move alone makes no to-do here, and it works only where [LinkedIn](linkedin.md#job-changes-and-birthdays)'s Catch up is read.

Nothing goes out automatically. Check-ins, anniversaries, newsletters and news with no change make no to-do. **Not needed** rules out that earlier thread, even if another update arrives. It checks a sample, at most four to-dos a week, so it can miss a match. **Stop** ends the checks.

**Discoveries** looks on the web once a week for what could change what you do: a grant or deadline that fits your work, a rule that affects a project, a better tool for a problem on your to-dos. It works from your projects, to-dos left open for days, what it learned about you and your digest interests. Finding nothing is common, and then there’s no to-do.

Work and Personal are looked at apart, and each find is a quiet to-do there, with a short why and links to its sources. It never looks up the same thing twice in a week or shows you a page twice. **Not needed** with a reason steers it, and two on one topic stop it. **Do it** on a find only reads and drafts; signing up or sending waits for your OK.

What a search sends is only plain English words, words from your digest topics and this year or next, like “small software firm innovation grant”. Every other word is left out: names of people, companies, projects and places, email domains, numbers and addresses. Changed words steer what it looks for, but it still runs on its own code, and they never change what a search may send.

When it can’t search, its card says so and what to turn on: an AI that can search the web, or **Look up work contacts** in **Settings**, under Security. That one is off with [Careful](security-levels.md).

Searches go through the web search your Machine already has: your own ChatGPT or Claude sign-in, or a search provider you set up in OpenClaw if you have it. Each run has a cap on searches and AI use, and stops when it reaches it.

Included AI and an API key can’t search for it. Then nothing is looked up, no AI is used, and the result says what turns it on.

While a template’s routine keeps the template’s words, it runs on its own code, without your AI plan (Spam cleanup first lists new mail from unknown senders in code, and asks your AI one short question only when there is some; Stay in touch asks only about the one or two people it picked). A new name keeps that. Once you change its words, it runs like any routine on your words.

Newsletter cleanup and Spam cleanup still end in the same to-do with a choice per mail, and an edited Spam cleanup moves nothing by itself. An edited Birthdays gives its result and at most one draft, not a to-do per person. **Back to the template** in **Edit** puts its words back.

## What a routine does

At its time your Machine reads what it needs, like your messages, meetings and the Graph, and puts the result on the Routines page. Each result says **Ready**, **Nothing new** (with why) or **Didn’t work** (with why). A run that ends without a result counts as one that didn't work, never as done.

Routines only read: your messages, web pages, GitHub and sites like X in the browser. They don’t send, reply, post or change anything. They open pages they found in what they read or in a search, plain page addresses and well-known sites, never an address made up to carry what they read. Only a template changes mail: what you confirm on its to-do, and obvious spam where that goes by itself.

When a routine’s job ends in a post or a message, it does everything up to that step and shows the draft, like **Would post on X:**. After a real run you get it as a to-do to approve; a test run only shows it.

Its name says what it is about and where it goes, and **From your routine** under it opens the routine. Its button names the step, like **Prepare post**: that gets it ready and posts nothing. You post it from the result, and when The Machine can’t post it for you, the button there opens the page where you do.

The to-do starts in the area of the account it goes out from, like Work for your company’s X account, so it never asks to be moved.

A run can follow your [skills](skills.md) that are on, picked by what the routine does: only the ones that fit are read in full. The result names them under **Used:**. A skill never makes a routine send or change anything.

Your routines are under **Your routines**, below any suggestions. A long result folds to a short preview; **Show more**, or a tap on it, opens it.

Each run knows the last result, so it can say what changed since then.

After a good run, your Machine may write itself a recipe for the reading that is the same each time, like which mails or GitHub changes to look at. The next runs read those first, in plain code, and the AI only picks what matters and writes it, with fewer tokens. A recipe only reads; when it stops working, the run reads by itself and fixes it. It shows under **Advanced: script steps** in the ⋯ menu.

## Missed days

When your Machine was off or busy, a missed run isn't stacked: only the newest one runs, once. Each date runs once, even after a restart.

A routine starts within about a minute of its time. Two at the same time run one after the other, and all of them wait when your AI plan's usage is low, like all background work.

On a small computer with OpenClaw, a routine can wait for a check of your messages to end, up to half an hour.

**Run now** runs it right away, ahead of scheduled runs; its result shows on the card when it is ready. A run that gets stuck or can't start that day shows as didn't work, and the next run tries again.

When a run is cut off, by a restart, a lost connection or an AI service that is too busy, your Machine tries it again the same day: after 1, 10, 30 and 120 minutes, and at your AI plan's limit once there is room. The card says when. It is still that date's one run, so you never get two results. Don't want to wait? Press **Run now**.

When it still doesn't work, or its day is over, the card says why, and **Run now** (on a routine that runs when something happens: **Run again**) runs it once more.

## Change or stop it

These are in the ⋯ menu on the routine. **Edit** changes its name and what it does; when it runs and its results so far stay. **Change when** takes a new rhythm in your own words, like "every weekday at 8". Both have **Save** and **Cancel**; on a computer, Esc or a click outside cancels too.

In **Edit**, **Try it** runs the new words once and shows the result there. The routine stays as it was until **Save**.

**Pause** stops the runs until **Resume** on its card; paused routines wait under **Paused**, below your routines, and nothing missed while paused runs afterwards. **Stop** ends a routine for good.

Up to 20 routines fit, paused ones included. Stop one to add another.

When you use **Ask for changes** on a routine’s to-do, or write in its chat, and your note is meant for every run, like "never use emoji", the to-do offers **Also change the routine**, on the to-do and in its chat under the reply. It shows what changes in the routine’s words, and the routine only changes when you tap **Change it**. **Keep it as is** leaves it. A fix to just that draft offers nothing.

## Advanced: script steps

No script needed: say what a routine should do in your own words, and your Machine works out the rest.

For power users, a routine can also run your own commands on your Machine: in the ⋯ menu, pick **Advanced: script steps**. **Edit** shows them only once a routine has some. **Get data** runs a command first, in its folder (your home folder if empty) for at most its seconds. What it prints goes to the run to work with. With no words, what it prints is the result.

After two runs fail the same way, your Machine checks whether a skill is off, a command or folder is missing or inaccessible, or a search page is missing. If so, it tells you once and waits. Open the routine to fix it. Automatic runs return when the setup works again. A routine you paused stays paused.

Temporary outages, usage limits, browser timeouts and **Nothing new** don’t put a routine on hold. **Try it** doesn’t count toward the two failures.

**Check** gets the result as input after the run. If it exits with an error, the run shows **Didn’t work** with what the check said. A Get data command that fails shows the same way.

A command is one line, run without a shell: no pipes or variables. Script steps are yours, set on your dashboard only. A test run and **Try it** run Get data too and say so; they still send and keep nothing. A routine never sends, so a script step should only read.

## From your OpenClaw jobs

If you made scheduled jobs in OpenClaw before, your Machine reads them (it never changes them) and offers the ones that fit as routines under **Suggested**. Each one ran once, so you see a real result.

It keeps your corrections to the job and leaves out what it sent or posted. A job that ran a script, or read what a script job collected, brings it along as Get data. **Add** makes it a routine, **No thanks** never asks about that job again. A job that reminded you to do something comes as a recurring to-do offer on To-dos instead.

Before you add a suggestion, **Edit** and **Change when** in its ⋯ menu change it like any routine. **Run again** runs it now with its current words, to see newer results, say after a quiet weekend. It only reads, runs once per tap, and its new result replaces the old one.

When a to-do's chat made such a job for you before, it is offered under **Suggested** too, with a link to that to-do. **Add** then turns the old job off in the same tap, so nothing runs twice.

At most three other suggestions wait at a time. After a week of good runs, the routine asks **Turn off the old OpenClaw job?** It only turns off when you tap **Turn it off**, and you can turn it back on in OpenClaw. **Keep it** leaves both running.

## From what you do

Your Machine also notices work you do on a rhythm and offers it as a routine under **Suggested**, also without OpenClaw. It looks for:

- the same ask, three times or more in a row, like "sum up the open support tickets" every Monday;
- a mail you send on a rhythm, like a weekly report to your team;
- newsletters and update mails that keep coming every week;
- a busy Slack channel that others write in every week;
- mail you forward one by one to the same person, like school and club mails to your partner: a weekly digest for them saves the forwarding;
- the same request you answer on a rhythm, like a monthly approval for the same person.

Each suggestion says what it saw, like "Asked 4 times in a row" or "Forwarded 6 mails to Sam in 3 weeks", and ran once so you see a real result. Think of a team recap, a brief before a weekly call, a support or dev summary, a pulse on your numbers, or a digest of the newsletters you get.

It only suggests what is specific to you and clearly useful: a news digest only over your own newsletters, never a generic one. When nothing fits, there is no suggestion.

It looks at most once a day and brings at most one new suggestion a week, without a notification. **No thanks** never brings that one back. Forwards and replies stay with the account they were sent from, so Work and Personal don’t mix. All of it stays on your Machine. A to-do you close on a rhythm comes as a recurring to-do offer instead.

## Routines and recurring to-dos

It depends on who does the work each time. You do it: a [recurring to-do](recurring.md) brings it back. Your Machine does it: a routine, also when you still approve what it drafted. Asked in a chat, it picks the right one. Use a recurring to-do for "pay the rent on the first", and a routine for "every Friday, tell me which deals went quiet".
