---
title: Follow-ups
area: graph
summary: Follow up by itself when someone doesn't reply, for a whole board or one project. Asks first unless you say otherwise.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
---
When a person on a board stops replying, your Machine drafts the follow-up for you, in your voice and in the same conversation. Off until you turn it on. When one of your skills fits the board, the drafts follow it, including what comes first in the email.

## Turn it on

**⋯** on a board, then **Follow-ups…**, and tick **Follow up when there’s no reply**. It covers every project on that board. Or tap **Follow-ups off** under the board's name, or **Follow them up** in a stage with projects that got no reply in 10+ days.

For one project, **Follow-ups…** in its **⋯** on the board or on its page. **For this project** picks **On**, **Off**, or the board's setting. A project's own setting wins over its board's.

## Settings

- Wait 3 to 7 days without a reply, by default. A follow-up is drafted after the shortest wait and goes out by the longest, even when your usage is tight.
- **Only on work days**: nothing is drafted or sent on your days off (from **Settings** > **Notifications** > **Work hours**), on January 1, or on a public holiday from a holidays calendar you follow in Google Calendar. What comes due then waits for your next work morning. On for Work, off for Personal.
- Follow up 1 to 3 times, by default. It always sends the minimum and drafts the rest. When it thinks you'd better stop, the draft says why ("The Machine would stop here: 9 unanswered emails since August") and isn't ticked: send it, skip it, or pick **Stop follow-ups here**. Never more than the maximum.
- **Stages**: **All open stages**, so not the board's last stage or Stalled or declined. **Customize** turns stages on or off and gives a stage its own wait.
- **Channels**: the connected ones that can send. A follow-up goes out on the same channel as the last message. **Switch channel if there’s no reply** tries the next allowed one.
- **Move to Stalled or declined after the last one**: on when the board has that row.

## Asking or sending by itself

**Ask me before sending** is the default: drafts wait in your to-dos. **Send without asking** is a standing yes for that board or project, for emails to people already in its conversation. Anything unusual or failed, or addressed to someone new, still waits for you, and the Careful level always asks. A follow-up never goes out twice.

Follow-ups never notify you, by push or email: their drafts wait in your list and the morning digest.

When a to-do already waits on them in that conversation, under **Waiting on others**, the follow-up is that to-do's: it comes back as it would at its chase time, with **Write a short nudge**, instead of a second to-do.

Right before one goes, the thread is checked again. If anyone wrote since the draft, it isn't sent: "Not sent: new message in the thread". The to-do shows that message, who wrote it and when, with **Read it** and **Redo for this message**, which asks for a new draft that takes it into account.

## Reviewing them

A board's follow-ups come as one to-do, never one per email. While they're drafted it says "Writing 3 follow-ups…", then "8 follow-ups ready for Alpha testers".

**Review** shows them one under the other, each in full, so one scroll reads them all. **Send**, **Edit** and **Skip** show on the current one. On a keyboard, j and k (or the arrows) move, Enter sends, e edits, s skips (again to undo), x ticks or unticks, and c changes. **Send all checked** sends the ones still ticked.

While one goes, its button says "Sending…". Closing the review doesn't stop it: you still see "1 follow-up on its way", or why it wasn't sent.

Every follow-up comes with its draft. When one can't be written, it says what's needed first ("No draft. Needed first: who it goes to.") and isn't ticked; **Write it** asks for the draft anyway. When a draft has more than one possible recipient, it says "Who gets it: pick on Send", and **Send** asks you to pick.

**Skip** unticks a draft and moves it to the bottom, marked Skipped with an **Undo**; it's skipped for good when you close the review. A skipped one comes back with **Bring back** in the project's follow-ups or on its to-do in Done, as long as no newer follow-up came. A single project's follow-up is a normal to-do.

**Ask for changes…** rewrites all checked drafts, or only the current one, the way you say; nothing is sent, and **Undo change** brings back the old text. While its box is open or a rewrite runs, nothing can be sent, and a draft that changed is shown again before it can go.

When several go out in a row, also with Send without asking, each mailbox sends one every 30 to 45 seconds, and the to-do shows how far it got: "Sending 3 of 8…". **Stop sending** stops the rest: one already on its way still goes, and the others are back in the review as drafts, to send later ("Stopped. 1 sent, 11 kept as drafts.").

## Emails sent before your Machine

Emails you sent from another app, before your Machine read that mailbox, count too. It reads the conversation itself (or, when it can't, the earlier emails quoted in your last one), so three emails with no reply count as three, and "No reply for" counts from the first. If you already reached the maximum, it doesn't draft another one.

## When it stops

Follow-ups stop when they reply, when the project is won, lost, archived or moved to a closed stage, and when you snooze or skip one. Before drafting, your Machine checks the conversation for anything newer, so it doesn't nag someone who already answered somewhere else.

One also closes when someone already wrote again in that same conversation. Another project's follow-up never counts. When your Machine thinks one isn't needed for another reason, the to-do stays open and says why: you decide.

**Pause** in **Follow-ups…** holds a board or project without turning follow-ups off: nothing is drafted or sent, no round ends, and open follow-up to-dos stay open. Pick a day to resume on, or tap **Resume** when ready. The wait picks up where it was, and what was due comes one by one. It shows **Paused** meanwhile. Your other messages still go out.

After the last follow-up with no reply, the project shows "No reply after 3 follow-ups" and moves to Stalled or declined if that's on. Stopped before any went out, it says "Follow-ups stopped" and stays in its stage.

If their email bounced and they have another address, the follow-up goes there instead ("Bounced, now to <address>"). A draft whose address bounces before it goes is held: "Not sent: <address> bounced", and moves to their other address to wait for your Send.

A resend can also show which address to use. If you sent the same subject and text to just one other address from the same mailbox within seven days, and both emails are on the follow-up, it uses the resend's thread. If a follow-up was waiting for you to pick an address, it prepares the draft again once the address is clear.

With no other address, follow-ups move to LinkedIn or WhatsApp when that's allowed and you talk there. Otherwise they stop with "Email bounced". When the project matters, you get a to-do to find a new address.

## Where you see it

The board header says "Follow-ups on, next Thu". A project on the board shows its next follow-up, or that one is ready. The project's page lists what went out, including what was sent automatically.

Follow-ups wait while your Machine is busy or near its usage limit, and catch up later. On Included AI they share the month's room for drafts with to-dos prepared ahead, so they never use it up. On a shared board, only the project owner's Machine follows up.
