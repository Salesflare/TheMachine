# Family

A **Family Fleet** links the Machines of the people you live or plan with. It is free for up to 6 people, hosted or
self-hosted. Your Machines coordinate over the Network, under rules each of you sets, and only for family things.

## What it does

- **When are we all free?** In the Fleet tab under your Family, pick a day and how many days. Every member's Machine
  answers from its owner's own calendars with **busy times only**: start and end, never what, where or with whom.
  Your Machine works out the times everyone is free (between 8:00 and 21:00, at least an hour) and shows them as they
  answer. A time someone's calendar doesn't tell (none connected, not read for a day, or more than 30 days ahead) is
  never one of them, and that person is named: "2 of 3 calendars · not all known: Alex". When it is your
  own, your Machine says which account ("not all known: you (work@example.com)"). Nobody else's does.
- **To-dos.** Ask one member to do something ("Pick up the groceries", with a due date if you like). It waits on their
  Machine as a to-do with **Accept** and **Decline**. Once accepted it is their to-do, and on its due
  day their Machine reminds them once (phone, and Telegram when that is on). You see asked, accepted, declined, and done
  once they finish it.
- **Plans.** Propose a plan to the whole Family ("Sunday lunch at grandma's", a time and a place). Each member says
  **I'm in** or **Can't make it** on their Machine; you see who is in, who can't and who hasn't answered yet.
  **I'm in** adds the plan to your own Google calendar: its title, time and place, **no guests**, and Google tells
  nobody (`sendUpdates` none). The toast has **Undo**, which takes the event off again (your yes stays) and gives the
  to-do its **Add to my calendar** link back. Only your own tap writes: a plan that **Always** accepted by itself, or a
  Machine without a Google calendar it may change (your own, on a sign-in with calendar write access and a connection
  that can do things), keeps the link, which you open yourself. Nobody else's calendar is ever written. The member's
  note stays on the to-do and doesn't go into the event.

## Ask someone's Machine

In the Fleet tab under your Family, pick one member and ask: "Any news about the carpet?" Their Machine looks in its
owner's own personal messages and drafts an answer. Its owner gets a to-do with the question, the messages the draft
comes from (each opens) and the draft, to edit, and taps **Send answer** or **Decline**. Only what they send goes to you:
it shows under your question in the Family tab and comes as a notice. When nobody answers within three days it says
**No answer**.

What a draft may come from:

- Mail and chats from the last 90 days, on accounts that are Personal. Not calendars, attachments, code or sign-in mails,
  spam or the bin.
- Never a thread that is work, marked sensitive or kept private, one with someone kept private or someone who is Work in
  the Graph, one with an address of your company or a Work Fleet teammate, or one a Work to-do or project came from.
- Links, addresses, codes and account, order and phone numbers are taken out before the model reads a message. A draft
  with one of them, or with a long run of a message's own words, isn't used.
- The limits above are in code. The model also judges what they can't: it makes no draft when the answer could be private,
  as with health, money beyond a household bill, work, a quarrel, someone else's confidence, or anything that could be a
  gift or a surprise. You can still answer in your own words.

Before anything is looked up, a separate model run reads the question alone, with the same member's recent questions. One
that isn't an ordinary household matter is **set aside**: it is about the person, checks up on someone, asks about a bill,
contract, account, number or subscription that could be in one person's own name, or is unclear. Nothing is then searched
or drafted. The to-do shows only the question and an empty answer, and the notification says only "Robin asks your
Machine". A question this run couldn't read gets no draft and that same notification.

What you can count on:

- A question is at most 300 characters, an answer 600. At most 3 questions from one member wait for you, 10 a day. A
  question is at most two short model runs, for at most 6 questions a day for the whole Family, within your
  [usage limits](usage.md); without them, the question waits with no draft. **Always** adds up to two.
- The asker is told only that their question waits. Declining, **Never**, too many questions, no draft and no reply all
  look the same to them.
- Every question, and exactly what was sent, is a line in your [Activity](activity.md).
- A notification or Telegram only opens the question (or declines it, or stops one that would go by itself): sending is
  on the dashboard, beside the sources.
- A Machine from before this feature can't answer. The asker sees "Robin’s Machine needs an update first."

### Always, for one person

On the Sharing pane, **Add an exception** can set **Always** for one member: never for the whole Family, and never from a
question itself. It means you trust them with the ordinary things of the household: plain answers on those go to them by
themselves, also on something they didn't know of yet. Everything else is meant to ask you first, as above.

**What asks you first**, whether it is in the question, the answer or a message around it: health; money and amounts
(that a household bill came or is due can go); work; legal trouble; gifts and surprises; relationships and conflicts;
passwords, codes and keys; anything marked private or set aside; what someone told you in confidence or wrote about
them; another person's own affairs; what you keep to yourself or still decide; where you were or will be, unless it is a
plan you plainly share. The runs below judge it by meaning, and when they doubt it asks you first. They can miss one, mostly
when only another message gives it away: in two test rounds with made-up families, 12 of 1,500 tries on a sensitive matter
were answered by themselves, and 3 of 360 with an answer that no longer held.

An answer goes by itself only when all of these agree. They don't lean on each other, and anything one is unsure of waits
for you:

1. **The question**: an ordinary household matter, judged before anything was looked up. None set aside from that member
   in the last 3 days, and at most 3 answers a day to them.
2. **The answer**: short, no amount of money, and only from mail whose sender's address your mail service verified (Gmail
   and Outlook say so, other mailboxes don't, and neither does mail from before this) or from a thread you wrote in
   yourself. The name a sender gives itself never counts, nor an address that could pass for another one in your mail.
3. **Something bought or booked** asks you first around the gift holidays and their birthday (when the Graph has it).
4. **Everything around it** is gathered: whole threads, the order, the company's other mail, what shares its words or meaning or
   names them, up to 400 days back, and what people wrote of late. Something on the matter that is kept private,
   sensitive or work is enough to ask you first.
5. **A second run** sees all that and not the first run's reasoning, and looks for a reason you should read it first. Any
   plausible one, and it asks you first.
6. **A third run** doesn't see the answer and only says what is in the messages. Code then asks you first when they are about
   another home, vehicle or person than the one meant, or something only you have or do; when the answer isn't how the matter
   stands by the newest message, may have moved since or doesn't say what was asked; and when anything kept from them touches it.

Then it waits. You get a notification with **Stop**, and the to-do shows the answer with its messages: change it, **Send
now**, **Stop** or **Decline**. It goes about 10 to 18 minutes after the notification reached you. In the evening and at
night nothing is notified or sent until your morning, and then about half an hour later. A new message on the matter, a
changed rule, a restart, or no notification that arrived: it asks you first. Telegram counts only once OpenClaw runs the
plugin of this version, as an older one doesn't know Stop: until then the phone notification does, or it asks you first.

On a ChatGPT plan, OpenAI allows only the owner's own activity. Without OpenClaw these runs therefore go to the first of the
owner's fallback models that is billed on a key of theirs (`route.for_others`), never to the plan. Without such a model
the question waits without a draft.

The asker hears that their question waits, every time, and an answer that went by itself says so (a Machine from before
this shows only the answer). So someone can tell which of theirs asked you first, not why.

Each one is in your [Activity](activity.md) as **Answered by itself**, with the answer, the messages it came from and
**Ask me first**, which takes Always back. What went can't be taken back, so set it only for someone you would mostly
answer anyway.

## Invite suggestions

Inviting someone used to be up to you. Now, when a to-do is about family plans with one person who isn't in your
Family yet ("Who picks up the kids on Wednesday?", a back-and-forth about the weekend), it can say: "Invite Sasha?
Your Machines can sort this out without you asking each other." **Invite** opens a window in the app on a hosted Machine
(`dashboard/family-invite-window.js`, over the control plane's `/_machine/fleet`), and the invite form on your account page
on a self-hosted one. Both have their address filled in and show the email before it goes, and start the Family first when there is none; **Not now** hides it for 90 days.

- The review judges the moment by meaning and passes `family_with` (their Graph node) only when that person is family
  as their Graph role or your own words say. Never guessed from a name or the topic.
- At most once per person. Never for Work contacts (a Work to-do, the Graph's Work side, a Work Fleet member), people
  already in your Family, or someone with an open invite. Only where you can invite to a Family Fleet (its owner or an
  admin, or by starting one).
- Each suggestion and tap is a line in Activity. Turn it off in Settings, Fleet: **Suggest inviting family**.
- A person's page offers the same invite by hand: **Invite to The Machine** (for someone with no Machine you know of)
  opens the email in the same send dialog as any to-do (`person_invite_draft`: a prepared to-do about them, through the
  normal send path), or offers copy or open in your email without a mailbox that can send, and **Invite to your Family** when the same checks
  pass (`family_invites.person_invite`).


Under **Sharing**, the Family has the same rules as a Work Fleet, one per kind for all of them, with exceptions per person
(rules set per person before were folded once, so nobody's rule changed):
**Ask me first**, **Always** or **Never**. The defaults are friendlier than at work, and still private:

| Kind | Default | What they get |
| --- | --- | --- |
| Free/busy times | Always | your busy times on those days, and the times your calendar doesn't tell; never what |
| To-dos | Ask me first | accepted, then done when you finish it |
| Plans | Ask me first | "is in" or "can't make it"; never your calendar |
| To-dos you already did | Always | "done" and the day, for a to-do you both have (a code, never the to-do); Always or Never only |
| Questions | Ask me first | the answer you send, and nothing else; Ask me first or Never, and [Always for one person](#always-for-one-person) |

**Always** on a to-do or plan accepts it by itself (it still only makes a to-do for you). **Never** answers "no"; a
question gets no answer at all.

## Already did this

When you both get the same email, bill or form and each get a to-do for it, and one of you marks theirs done, the other's
open to-do gets a quiet line: "Robin did this · Sat, Nov 7", with **Done** and **Still needed**. Nothing closes by
itself. Still needed hides the line until they reopen theirs and do it again.

- Same to-do means the same email (its Message-ID, whoever it went to), the same bill (an IBAN with a structured
  payment reference, Belgian +++…+++ or RF, both checked; an account number alone, like rent, never matches; a bill
  paid another way, like ACH, a sort code, a check or a pay link, matches on its sender's domain, invoice number and
  amount together) or the
  same online form (its link: Google, Microsoft, Typeform, Tally or Jotform). So a reminder that comes as a new email
  still matches the to-do done from the first one. A form link that is in more than 5 of your emails, like a newsletter
  footer, never matches.
- Only to-dos closed with Mark done count; Not needed doesn't.
- What goes out is a code made with the Family's own secret: no title, sender, amount or account. The other Machine
  can only match it if it has the same email, bill or form.
- It follows the **To-dos you already did** rule: Never for someone means you don't hear about theirs, and theirs
  don't hear about yours. Never for everyone clears the lines you have.

## Kept apart from work

A Family never asks or answers work questions, also not through [a question](#ask-someones-machine): who knows someone,
meeting context, shared emails, intros, handoffs, follow-up splits, the team brief or free questions. The Network refuses them in a Family, and your Machine declines
them there even if one arrives. A to-do or plan becomes a personal to-do, on a personal account when you have one.

## Ask to review

A Personal to-do can go to someone in your Family for a look before you send it: **Ask to review**, under More on the
to-do. They edit the draft or add a comment on a to-do of their own; their changes come back for you to accept or
ignore, and nothing goes out until you press Send. Work to-dos never go to the Family. See [The Fleet](fleet.md)
(Ask to review) and `machine/fleet/reviews.py`.

## Safety

What a member sends is kept to a fixed shape (a title, a short note, a date or time, a place) and only ever shown,
quoted, as their words. No model, tool or Do it runs on a to-do, plan or free-times request, and nothing happens until
you accept (or set Always). A [question](#ask-someones-machine) is the one thing a model reads: as data, in runs without
tools, files or memory, whose only result is a draft you read before anything goes. So the most a hostile question, or a
hostile message it finds, can do is change the words of that draft. With [Always](#always-for-one-person) for one person
it could go unread, after its hold: that is why its checks don't lean on one model run.
Messages travel over the Network like every Fleet question, and are end-to-end encrypted where both Machines support
it (see [Network](network.md)).

## For developers

`machine/fleet/family.py` holds the shapes, the free-time arithmetic and the `Family` mixin of `fleet.Fleet`. To-dos and plans take
the same path as Work requests (`fleet_requests.STAGED`). Dashboard operations: `family_free`, `family_todo`,
`family_event`, `family_question`, `family_invite`, `family_invite_setting` and `family_still_needed`, from the owner's dashboard only.
Questions: `machine/fleet/family_questions.py` is the path (taken in the Fleet's loop, which never runs a model), `machine/fleet/family_question_sources.py`
what a draft may come from with its prompt and checks, `machine/fleet/family_question_check.py` the run on the question alone,
`machine/app/family_questions.py` the search and the runs. Always: `machine/fleet/family_question_always.py` its layers and second run,
`machine/fleet/family_question_facts.py` the third, `machine/fleet/family_question_links.py` what is on the same matter, `machine/fleet/family_question_hold.py` the hold. Tests in `test_family_questions.py`
and `test_family_question_always.py`, and `evals/family-questions/` made-up families to run against a model. `machine/fleet/family_invites.py` decides
the invite suggestions (`test_family_invites.py`). Already did this is `Fleet.handled_round` with the Family's rule `done` (`family.DONE`, and
`machine/fleet/family_done.py` for the match and the line), shown from `suggestions.done_elsewhere`. Tests: `test_family.py`, `test_family_done.py`,
`test_family_dashboard.mjs`, `test_family_done_dashboard.mjs`. Try it on
made-up data with `scripts/sandbox.sh family`.
