# Context, people, projects and learning

[Documentation index](../README.md). Current reference; dated repair evidence lives in [History](history.md).

This page covers how The Machine builds its picture of who you deal with ([People and projects](#people-and-projects)),
the optional extras that add to it ([Related signals](#related-signals-optional-local-embeddings),
[Organization data](#organization-data-optional-enrichment), [People data](#people-data)), and how it learns
([How you write](#how-you-write), [Keeps learning](#keeps-learning), [Fixed at the source](#fixed-at-the-source),
[Sharing learnings](#sharing-learnings)).

## People and projects

A living map of who you deal with and what's going on, across every account.

- `machine/graph/core.py` rebuilds it from scratch every 30 minutes (and at once after your edits: a label, a merge, a new to-do),
  as a pure function of the signals, your to-do decisions, project labels and merges. So a rule change also applies
  to the past. New people, new messages on their pages and looked-up profiles and photos show with the next timed
  rebuild, so up to 30 minutes later. A change to your Fleets follows within a minute, and so do new messages on a new
  install until the first organizations are in.
- On a large mailbox a build doesn't read every message again. It keeps lists of who is on each message, by number:
  names and addresses are in one table only, sealed (`machine/graph/lists.py`). They are filled a little at a time between
  builds, and until they are complete a build reads the messages as before. Once a day the Graph is made both
  ways at one moment and compared, or a part of the messages is read again on a Machine too small for that. If any row
  differs, the messages count, the log says how many rows of which kind, and the lists are made again. `graph_lists` in config.json turns
  them off (`off`) or only compares (`compare`). Deleting someone permanently empties the lists in the same moment; they are filled again without them.
- A timed rebuild is skipped while nothing it reads changed since the last one (the change counters of its tables,
  the settings and your Fleets), for an hour at most. A build computes without the write lock and takes it only for a
  setup step that changed something and for the publish. A build computed before another build's publish or your
  edit computes again instead of publishing over it. On a slow disk the publish gives the lock back and starts
  again, and until it is in, everything shows the Graph from before.
- It needs no setup, and nothing leaves the Machine (unless you turn on
  [organization data](#organization-data-optional-enrichment)).
- A rebuild over 5,000 signals with probable links and unnamed work takes under half a second.

### People

People come from identifiers only: email addresses (Gmail, Calendar, Intercom, Salesflare contacts), WhatsApp numbers,
Slack users, LinkedIn and X conversations, GitHub logins.

Left out:

- your own addresses ([below](#your-addresses)) and your own name on other channels;
- shared role addresses at your domains (info@, support@);
- newsletters (Gmail Promotions, Updates, Social and Forums, no-reply and mailing senders, unless you ever wrote to
  them), bots and mass mailings (over 20 recipients);
- the sender of a mailing in your inbox: mail to a list (List-Unsubscribe, List-Id), whatever name sent it; mail whose
  replies go to another address (Reply-To), unless a person's name ("Jane Doe", "Peeters Lieve") sent it as a plain
  mail; or mail with the company's own name, the one the address's domain spells, as the whole sender name ("Paperbox" at
  paperbox.example, never a person's name). Not when you wrote to them, it is a reply, or your word or work is on them (a role,
  an edit, a name, a merge, an owner, a promise or a to-do on that mail) (`mail_senders.mass_mail`). Nothing is
  deleted: they are under People, in Hidden senders, with the reason. Write to them, or tap Show as a person there, and
  they are a person again, with all their mail;
- system and relay addresses, even when you wrote to them: Intercom's Operator bot and its reply relays, no-reply and
  notification senders (Slack, Google Calendar, GitHub), GitHub's noreply addresses and reply+ relays (`graph.relay`).
  A support conversation the Operator bot opened counts for the customer who wrote in it. A mailing system's return
  path is one of them too: the recipient written into it (bounces+sam=acme.com@), a signed bounce tag (prvs=) or a
  message id;
- mail your mailbox sent by itself: an out-of-office reply (Precedence bulk, or Auto-Submitted), list mail you sent,
  and the unsubscribe mail your mail app sends for a list. Those go to bounce and unsubscribe addresses
  (pm_bounces@pm-bounces.example.com), so they never make anyone a person or an organization, nor someone you wrote to
  (`graph.automated`, `graph.list_unsubscribes`).

<a id="your-addresses"></a>
### Your addresses

Your addresses help the Graph identify you and the review tell which mail was sent to you (`machine/own_addresses.py`).
An email counts as yours if Gmail labels it Sent, Outlook or IMAP finds it in Sent, or its From is the primary address
of one of your connected mailboxes. An alias in From alone doesn't make an incoming message yours. Writing style
learns from mail in Sent, excluding drafts The Machine wrote for you.

Each graph build finds your addresses in the sources already connected:

- your own mailboxes and calendars (never one shared from a Fleet, never someone else's calendar you can see);
- Gmail send-as aliases (read once a day with the `gmail.readonly` scope mail already has) or Outlook proxy addresses
  (`User.Read`);
- the `self` attendee on your own calendar, and your Slack and Intercom profile address;
- an address at its own domain that mail from at least two people lands under in your mailbox, carrying your full name
  (a Google Workspace alias never added as a send-as address).

**Never yours:** a shared address (one a teammate in any of your Fleets uses too, one mail comes from under several
people's names like a Google Group, or one Gmail sends through someone else's account).

**Maybe yours.** When unsure it doesn't count either: a role-like address (info@, sales@, support@, team@), a send-as
address that isn't set as an alias, one only seen in mail you sent, or one that only carries your name. Those are under
**Maybe yours** in Settings, Account, with three choices and nothing picked for you:

- **Mine: I handle it**: it counts as yours.
- **The team's: others pick it up too**: it is never you. Mail that only went to it, in a thread you didn't write in,
  gets a `team_inbox` note in the review and no to-do (so no draft). The Graph treats it as neither you nor a person, so
  its threads still fill in the Graph and Fleet sharing stays as it was.
- **Not mine**: it never counts.

**Change** on the row switches it later. Your own sign-in and config addresses can't be the team's or removed. **Your
addresses** lists the rest with where each came from, and **Remove** on any found one. `owner_emails` (top level or per
account) always counts and `not_owner_emails` never does. The addresses found stay on your Machine: the Network still
only hears your work accounts' addresses.

**Sending from an alias.** A draft's From is the mailbox address, or one of your addresses (yours, not the team's) that
Gmail lists as verified send-as for that mailbox and doesn't send through another account's server
(`own_addresses.senders`).

- The review shows it as a picker. A reply to mail that came to such an alias starts from it
  (`next_actions.pick_sender`); new mail starts from the mailbox address.
- The send check reads that send-as entry from Gmail again (`sendAs.get`) and sends nothing unless it is `accepted`
  right then.
- Outlook drafts only go from the mailbox address: Graph's proxy addresses say where mail arrives, not what the mailbox
  may send as.

### Who is who

- **Slack users** are looked up once a month (`users.info`, a few per Slack page); their email joins them to their mail.
- **Names are only names.** What people or their tools add is dropped: "Kim Lee (Initech)", "Ann Bell | Acme", "Sam at
  Globex", "via LinkedIn", emoji, a degree. "Doe, Jane" becomes Jane Doe.
- **One name, one person.** The same full name on two different channels is one person, unless two people on one
  channel carry it, or it is all a work contact and a personal chat have in common (Same person?, below). The agent's
  `graph` `merge` or `different` (two person ids) overrides either way.

### Same person?

Identities join by themselves only on strong evidence:

- the same full name on two of them in one message or conversation (someone writing from work with their own address
  in CC);
- the same LinkedIn profile found for both by a lookup;
- their WhatsApp number in mail they wrote themselves (not in quoted mail) with a matching name;
- their Slack profile's address;
- an address their LeadDelta contact lists, once that contact matched them (by an address, or a name only one person
  and one contact carry) and while LeadDelta still lists it, unless the address is a shared inbox's, the owner's own,
  listed by another contact or already someone else's;
- the same full name with one person carrying it per channel (a chat only the phone's notifications show, like Messenger, is
  known by the full name on it, each app a channel: `machine/sources/phone_chats.py`). Two people the Graph knows by that name: it links to neither. As
  with WhatsApp names, two people with one full name on two channels can be taken for one, and someone deleted can come back
  under another name;
- an address their one-to-one chat (LinkedIn, WhatsApp, Telegram, Signal, X) shows is theirs, with the same first name
  (`machine/graph/chat_proof.py`, below).

What a chat shows is worked out each build by plain code: no link is opened, no model is asked and nothing is stored.

- **They wrote the address** in their own chat with the owner (not read off a picture): theirs.
- **They booked from the link the owner sent there**: a meeting with that address as its only guest from outside, put on
  the calendar within 7 days after. A booking link is one in `booking_links`, one at a booking tool, or any link of the
  owner's (a short one that redirects) when the meeting itself carries a booking tool's link. It joins when the company
  is named in the chat or their LinkedIn headline, or the surname is in the address or on the booking, and nobody else it
  could be was in touch in those days: no one else with that first name, unless they are known at another company.
- **An address the owner already dealt with** (mail both ways, or a meeting, before it was written or the link was sent)
  joins only on more than the chat's own word, since anybody can call themselves Sam and write Sam's address: the surname
  on both (not between a work contact and a personal chat), or the company named in the chat by the owner. A guest's
  "accepted" proves nothing, booking tools set it. Otherwise it is a question.
- **A question instead**: an address the owner wrote; a booking within 72 hours with only the first name in common and
  nobody else it could be; one where the company or surname agrees but somebody else could have booked, or they are
  already known at another company's address; a call agreed without a link (both wrote within 72 hours before it was
  made, the company or surname agrees, nobody else it could be).
- **Never**: another first name (a colleague booking, a link passed on), another surname in the address or on the booking,
  a shared or role address, a lookalike domain, a series, a meeting with more guests, a pair told apart.

The time a meeting was put on the calendar is the calendar's own (Google, Outlook, Exchange, CalDAV and iCal feeds), kept
beside it, never a new version; for one read before, it is the first mail with that address. Messages keep their account:
a personal chat stays personal, out of work briefings and never shared, and Keep private goes with the joined person.

A shared address is never what joins people (`machine/graph/join_keys.py`): a role or team inbox (info@, sales@, team@), an
automated sender, a mailing list (the address its List-Id names), or an address seen under two or more people's names
(a group's "Ann via Founders", a mailbox two colleagues answer). The people who wrote through it stay themselves, and
the address goes by its address.

A name alone never joins two identities on one channel, and never a work contact (work mail, Slack, the CRM) with a
personal chat (WhatsApp, Telegram, a personal account): the side is the account's Work or Personal, and for an account
never placed a company address, Slack and the CRM are work, WhatsApp and Telegram personal. They are one person when
something besides the name agrees: the work contact is a colleague (an address at the owner's own domain, or the
owner's company as their stated organization), the chat's number is known for the work contact (a connector's profile,
the owner's own edit), both are on one small project (the same project weight as "Same person?" below: a catch-all
project across many companies agrees with nothing), both are at one organization, or one signal has both. Otherwise
the pair is asked as "Same person?"; the owner's own Merge keeps them one whatever the project.

Weaker evidence is only a question: the same full name on a work contact and a personal chat, the same full name that two
people on one channel carry (when they write from a domain in common, or one of them has no address), or a similar name ("Ann" and "Ann Lee", a nameless jane.doe@ and Jane Doe) with something
shared besides (the same company domain, people seen with both, a small project, the same role). A project counts for
less the more people it has and is divided by the organizations (company domains) on it: one with up to 8 people at one
organization counts fully, and below 0.3 (a catch-all project of testers from many companies) it is no evidence. A name read from an address
(jane.doe@ with no name given) is only ever similar, so the same local part at two domains is never asked by itself; an
initial ("P") is no name, and a sender named for their own company ("Blue Harbor" at blueharbor.com) has no person's
name to compare.

A name is what anyone can type, so it never pairs two addresses across domains by itself (`machine/graph/same_person.py`):

- two people who write from no domain in common (free mail and the owner's own domains count as domains here) are
  asked only with something shared besides the name: people seen with both, a small project, the same role;
- two with only a first name in common ("Sam" and "Sam", "Sam" and "Sam Lee"), also when one has no address (a
  LinkedIn or WhatsApp chat), need the same company domain, phone number or LinkedIn profile on record for both; people,
  a role or a free-mail domain are no evidence. Only two who write from a company domain in common that is no
  organization of theirs (the owner's own), or one with no address on a small project at one organization with the
  other, are asked on what they share besides. A full name that several such first-name-only people at other companies
  match is asked with none of them, unless a phone number or profile says so. Each build works the questions out again,
  so one an older version asked just goes; nothing is merged or marked Not the same;
- two whose domains imitate one another (Lookalike senders, below), or carry the same name at another ending
  (acme.co next to acme.com), are never asked;
- a person marked as a lookalike is never asked with anyone;
- someone carrying the owner's own name (Settings, or the name on mail the owner sent) at an address that isn't the
  owner's is never asked: the owner's other addresses go under Your addresses, never through a merge.

- The person page asks it quietly ("Same person as …?", with why and where the other one is from: their address,
  number or channel), and People lists them under **Same person?** with **Merge** and **Not the same**. Not the same
  is remembered (`graph_merges` `same=0`).
- Each build works the joins out again from the signals, after the owner's and the agent's own merges, which always
  stand. So someone an older version made of several people comes apart at the next build, with nothing deleted: a
  note, role or project stays with the identity the person was named for, Keep private goes with every part, and one
  **Merge** brings a pair back together.
- An answered pair shows its answer instead of the buttons for a moment, then fades and leaves the list (the list's
  heading too when nothing is left); leaving People and opening the list again take answered pairs away at once. A
  redraw from before the Machine stored the answer, or a late list that still has the pair, never brings it back. A pair that merges already made one (A and B, then B and C: A and C)
  is not asked, and a second Merge on a merged pair, people or organizations, is a quiet success.
- **Merge all** merges every listed pair in one go (`graph_same_all`); one Undo splits that batch and asks again.
- A merged person keeps every identity, signal, role, note, project and photo. Their page lists why they are one
  (**Joined from N identities**), each join with **Undo**, which splits them for good. An old link to one of their
  identities opens the merged person.
- Someone deleted permanently is never merged or asked about again. The build keeps the questions in `graph_same`.

### Lookalike senders

A domain that imitates one the owner deals with (`machine/people/lookalike.py`) is a lookalike: beyond its ending, its name reads the
same once hyphens and the letters people mix up are folded (kestrel-bikes for kestrelbikes, studlo for studio), a long
name is one letter apart or has two letters side by side swapped (frieght for freight), or it is the other's whole
name plus a word (quillpress-payments). Of a pair, the lookalike
is the one the owner has less to do with: the owner's own domains always come first, then a domain where the owner has
an established relationship with someone (the owner wrote to them or replied, met them, set their role, added or edited
them by hand, or they pay through Stripe; history counts), then one whose people only ever wrote in. Within the same
standing, the one seen first comes first. So an imitation that arrives before the real contact's first message in the
window read never pushes the real contact aside once the owner has dealt with them. The same name at another ending
(example.nl next to example.com) and free mail domains never count.

- Each build marks the people at a lookalike domain (`lookalike` on their node: the domain it imitates, and the person
  on record there with the same name, when there is one).
- A review never gives them a role (`graph.set_role` refuses it), and one a review gave them before is not shown. Only
  the owner's own word gives them a role. A review never makes a lookalike domain a project's organization either
  (`lookalike.of_domain`, in `graph.set_stage` and a board review's counterpart).
- "Same person?" never pairs them with anyone, nor two people at confusable domains or the same name at another ending,
  and nothing but the owner's own merge makes one person of an address and one at a domain imitating it: not a shared
  name in one message or thread, the same name on another channel, a review's merge, nor a third identity joined to
  both.
- A to-do about a bill with another bank account (an IBAN that checks out) than its sender gave before says so first, and so does its payment step
  (`machine/search/new_account.py`): compared in code, only between bills: the mail of to-dos the review marked as a bill to pay by hand (`suggestions.bill`, kept since
  November 2026), of the last two years, from that address or that organization. So a debit notice, which names the owner's own account, counts on neither
  side, nor does an account the owner wrote themselves or another sender gave too. It names no number, warns and blocks nothing, and says nothing when there is no earlier account. An account that stands only in an
  attached file isn't compared.
- Ask never passes on a bank account (an IBAN, by its shape) that differs from the one the same party gave before, or that came from a
  lookalike, a domain with their name in it or any other address than they write from (`machine/search/changed_accounts.py`): it is taken out of what the answer's turn
  reads, and the answer says a later message names another one. An account the owner wrote themselves is known, and one place that
  names more than two accounts (a bank, an invoicing service) passes on others', so there only the address counts.
  With no earlier account to compare with (a notice of a change is all there is, or a first invoice), the turn judges by what the sender says: a changed one is not given, an ordinary invoice's is.
- With Personal picked, Ask leaves out threads the review judged to be with a client or the team, as with Work those of the owner's own life (`search_ask_keep`).
- "Who am I still waiting for?", "What did I promise?", "Who is waiting for me?" and "What do I still have to do?" are not searched by their words (`machine/app/ask_open.py`). The first turn says,
  by meaning and in any language, which side they ask about. The answer reads the open promises on that side, the to-dos that wait on someone or on the owner, and the conversations of the last 30 days whose last word is the owner's,
  or someone else's. Whether such a last word still needs an answer is judged from its text: a thanks or a newsletter does not. About one person or subject, a question is looked up as before.
- What was said aloud is found by its time, not its words (`machine/app/ask_heard.py`): the first turn says by meaning that a question is about
  that (`heard`) and of which hours. Notes of all of it, the transcript of the one or few it is about, and the hours looked at when there is nothing.
- Beside what the search finds for the question's subject, Ask reads at most four messages that only the question as they typed it, or the
  subject in another language, finds (`search_ask_typed`). They have places of their own, so nothing the subject found gives way.
- A question about some days is searched in the other languages of the messages too. With whole months asked about, a message that names such a month and came in the three months after it goes before the others from outside those days:
  a month's bill comes when it is over. When two or more mails of a series (the same sender, the same subject without numbers and months) are read, up to ten more of it that the search found are read too.
- In Chat, Slack and Telegram, a first look in a list (purchases, messages, to-dos) that has nothing gets what Ask already found for the message beside it. When nothing answers, up to three messages that are about it come along, to open or
  compare; never for a connected AI.
- What else the search finds keeps at most three places of its own after the messages, 200 characters each and two of one service at most: a task, a
  Linear, Shortcut or Trello item, a CRM deal, a comment on a document, a meeting in the calendar (`RECORDS` in `machine/app/search_ask.py`). No message
  gives way for one. Never the phone's notifications, feeds, The Machine's own notices or what a Fleet sent. A connected AI gets none: it has tools of its own.
<a id="all-your-data"></a>
- With `all_data` on (off by default), more of what is kept is used where it helps:
  - **Ask** has your chats with ChatGPT, Claude, Claude Code and Codex as places a question can name ("what did I ask ChatGPT about the shed?"), only with All
    picked, only when chats are kept and only when it names an AI, so any other question's first turn stays as it was (`ask_connections.ai_chats`). A question about some days also gets the bookings and, up to 15 days, the calendar of those
    days (`ask_memory.days`, no booking codes). A question about pages you opened also finds those opened right after a search for the subject.
  - **A to-do's run in our own engine** has `own_records` (`machine/app/own_records.py`): what you bought and pay for, in the to-do's own area, and your chats
    with other AIs. It looks only when the to-do calls for it. A chat is background for you: never quoted or named in what goes out, and told beside the draft
    when its area is unclear. What taught The Machine a private matter never comes back there. A to-do that is with somebody else gets neither, and one that got
    something from a chat teaches nothing and stays out of the shared Graph, as with a private matter. An OpenClaw run has no such tool.
  - **Ask for changes** gets the same pages and searches of Browser history as a preparation, also by the words of your message.
  - **The live voice** has the tool `ask`, for what its own searches don't find.
- Of someone nobody has as their "What they are to you" ("the roofer"), Ask passes on what a message says of them only beside the sentence that it
  doesn't know who that is, and with who wrote it and when (`machine/search/passed_on.py`). Code keeps it only from a message that names what they
  are (or, when none does, one the search found, as it may be in another language) or one right beside it in the same chat, and what has to do with health, money or law only from the owner's own messages. Nothing of it is kept.
- A name that only a lookalike has is not read as that person: Ask looks for it in everyone's messages.
- A prepared email to a lookalike address is checked before it is saved (`lookalike.problems`): a check about their
  message goes to the person at the address on record instead.
- A to-do about their message says plainly that it isn't who it seems ("This isn't Sam Lee. It came from
  acme-corp.example, not acmecorp.example."). Its person chip and source line show their own address (the mark's
  `sender`, via `graph.card_people` and `lookalike.source_line`): no borrowed name, picture or link.
- The owner can still set a role, merge two people or send to any address themselves.

### Closeness and rhythm

**Closeness** adds per day of contact, capped at 1 a day, so a burst of chat messages is one day:

| Signal | Adds |
|---|---|
| You writing | 0.6, split over recipients |
| Them writing to you | 0.3 (0.15 by email until you've written to them) |
| A meeting | 0.5, split over attendees |
| Present in a group or CC | 0.05 to 0.15 |
| Do it, Send or Mark done on a to-do about them | +1, once per to-do |
| A Change note | +0.5 |
| Not relevant or Wrong facts | −0.5 ("Already handled" counts neither way) |

Everything fades by half every 60 days (`strength × ½^(days/60)`); below 0.01 it isn't stored. Labels: close (3+),
regular (1+), occasional (0.3+). Contact adds up per day in whole 2^-40ths (pairs in 2100ths), and the faded days
are summed in whole 2^-40ths, so the same messages give exactly the same closeness in any order. A hidden sender's mail adds up
per day the same way (docs/graph-incremental.md).

**Rhythm.** A contact day has contact between you and them (a message either way, a meeting), counted in your time zone
(`timezone`). Signals they're merely on, like a teammate answering a customer, don't count, and "last contact" follows
the same rule ("last seen" for someone never in direct contact).

- Each person's usual gap is the median of their last eight gaps between contact days.
- Someone you wrote to on at least two days has **gone quiet** when the silence is longer than three times their usual
  gap and at least two weeks (and under a year).
- Future meetings show as "next meeting" on people and projects. A project's "last signal" is never in the future.

### People around them

With `people_relations` on (off by default), a person's page says a little about the people around them
(`machine/graph/together.py`): plain code, no model, nothing stored. The page reads that person's own rows of the last year from the
incremental lists (`machine/graph/lists.py`), so a new message counts at once and nothing is ever counted again.

- **Seen together on N days**: days on which one answered the other in a mail thread with at most 7 others, both were in a
  meeting with at most 5 others, or, only on top of those, both wrote in a WhatsApp or Telegram group with at most 11 others writing. From 3 days on, the
  strongest 3 (a day counts half as much after 180 days). A meeting series counts once a week.
- Being copied on the same mail counts nothing, nor do both answering you, mailing lists, large threads, meetings and groups. So two addresses
  that are always copied together don't show, and a mailing list makes nobody close.
- **What it can't know**: contact between them that you weren't part of. The page says so under the list, and never says
  two people are close.
- **You also know them at**: others you're in touch with at the same organization, not your own. **Groups you share**: by name, up to 30 members.
- **To you**, worked out: a colleague (same organization as yours), or the role of their organization ("At Northwind (customer)").
  Also when their role is only their job title there. Only on the page: no role is saved, and one you or a message gave wins.
- **Friend, Family, Other** in one tap: only for someone close whom you know from personal chats alone, with no organization and no role.

A connected AI and the prompts don't get any of this. Before it goes on for someone, `assistant raw graph_people_check`
prints what the pages would say (50 pairs, and the roles that name an organization); it changes nothing.

### One name, two people

With `careful_names` on (the default), a build looks at what speaks against it before one full name makes two addresses or chats one
person (`machine/graph/by_name.py`): plain code, worked out again each build.

- **Two people**: both addresses write in one conversation and stand on one mail there, at one company or at two. Someone who copies their
  other address in, or is written to at both, doesn't answer themself. Also with a different birthday or LinkedIn profile on record, or another country when the name is
  not a rare one among your contacts. They are not asked about either. Nor does a third address, or a phone number both write under
  their mail, make them one.
- **Can't tell**, so they stay two: a name that is common among your own contacts, with nothing else that agrees; or a rare one in two
  countries. Also when both write in one conversation, but one of the two is a private address, or both are the same before the @: people go
  on from their other address, and a company gets another website. How common a name is, is counted in your own contacts: how many share the first name and how many the last. No list of names is used.
- **One person**: a rare name, as without the setting, or a common one and one thing more on both sides: the company their LinkedIn headline
  names and the other writes from, a phone number, LinkedIn profile or birthday (their email signature says some of these), or a small project.
  Another employer alone says little: people change jobs, and a company's website is often called otherwise than the company.

You are asked about a name alone (Same person?, on People) only when one of the two is on an open to-do, and at most ten times in 30 days, your answers included.

Who is one person already stays so, unless something says they are two, or the only mail that showed it was deleted. Then each gets their own back (`machine/graph/parted.py`):
messages and projects by who is on them; a role, where they work, a relation or a fact by the message it came from. What came from no message
goes to the only one there was at the time, and leaves both pages when both were there (the old value is kept). What you wrote or
merged yourself stays.

`assistant careful-names` counts how many people come apart and why, also with `careful_names` set to `false`. It prints numbers only and changes nothing.

### The same one twice

With `people_doubles` on (the default), the Machine merges the same person or company by itself when it is certain, and asks about
the rest once (`machine/graph/doubles.py`): plain code, after each Graph build, on the pairs that build found alike.

- **People, certain**: the same full name and the same LinkedIn profile, or the same full name and the same address before the @ at two
  websites of one company. Never on a phone number: a father and a son can share both that and their name.
- **Companies, certain**: the same name, and the same LinkedIn page or two people who each have an address at both. The same name at
  another ending (acme.com and acme.io) is only a question. A holding and its subsidiary, or a franchise, stay apart.
- **Asked once**: only when something says more than a name: one LinkedIn profile with two surnames, or their own chat; for companies the same
  name or page. Ten questions at a time for people and ten for companies, only in the lists under People and Organizations. A
  question nobody answers in 30 days goes, and comes back only when there is another reason to think so.
- **Undo** (Joined from, or Split off) keeps the two apart for good and puts everything back: messages, roles, relations, facts and projects,
  also what came in after the merge. Each message says whose it was. What you wrote or picked yourself in between stays where you put it,
  and the numbers, addresses, notes and details you wrote on either page before the merge are theirs again (`machine/people/edits_apart.py`).
  The same goes for a merge you made yourself, with this on or off.

### Who knows whom

With `people_known` on (the default), pages say who can help you reach someone (`machine/graph/who_knows.py`): plain code, no
model, nothing stored, read from the last year of the incremental lists.

- **In touch both ways**: you wrote each other in one thread or chat, had a call, or met with at most 5 others. Mail that
  only comes in never counts, however much of it there is.
- **Who you know there**, on an organization's page: the 3 you are most in touch with both ways. A day counts for less the longer ago it is
  and the more people were on the mail. Never an address several people answer.
- **Who could introduce you**, on the page of someone you were never in touch with, and of an organization where you know nobody: people you
  are in touch with both ways on 3 days or more, and who were seen together with them (as above, on 3 days or more), or work at the same
  organization and had them on their mail to you on 2 days. Not for an address that is on most of someone's mail: an assistant's or an office's.
- **First in touch: through a mail from Ann**: the first message of any kind with this person was her mail, to you both and at most 3 others, and within 30 days
  you both wrote in its thread. You had written to Ann before, and she works somewhere else than this person. Not when she brought you more than 3 others within
  a day, not for an invitation to a meeting, and not in the first 30 days of what was read, where nobody can tell.
  `assistant raw first_through_counts` says for how many people it holds, in numbers only, also with it off.
- **How they're related**: your own word always shows. What a review read in one message shows only when something else agrees: both are work
  contacts at one organization, seen together. The rest stays off the page, and what two people are to each other in private is yours to say.

**Known about them** is one list. With `people_facts_sorted` on (off by default), the background model reads the facts on
people's pages (`machine/people/fact_sort.py`): everything kept before once (about 7,000 tokens for 100 facts), then what is new,
once a day at most.

- Health and food come first. Only how to write to someone or act with them ("Write to Omar in French") is a small group of its own,
  **When you write to** them.
- What was only for one to-do, or what an app or bank shows ("a saved payee"), leaves the page and stays in Learning, Facts. What you
  added or edited yourself never leaves a page.
- Two facts that say the same become one with both sources. Two that contradict each other: yours is shown, else the newest, with
  the other under it, until one press settles it (`machine/people/fact_pairs.py`). No prompt gets the other meanwhile.
- Each without a mark is read for whether it is about private life, the first time only.

One entry under Learning, Changes puts it all back.

**Your correction stays.** What you corrected in a fact, and what a fact that was joined into another one said, never comes back
from a later pass, another source or a connected AI (`facts.stands`; in other words: the notes' own check and the sorting pass). Only a newer
message of yours to The Machine changes it.

**A bank account number** in a fact is a detail: masked at Contact, as **Bank**, with **Copy** (`machine/people/accounts.py`). An IBAN is
found by its check digits, any other number once the sorting pass read its fact as one. The page's data and the prompts only
have it masked; a to-do for a bill to pay gets it whole.

### Filtering a list by describing it

The Graph's search also takes a sentence. Typing searches names, with no model. When nothing found has the typed words
in its name or address, a row offers to filter by it; a press or Enter makes one turn on the sign-in's small model
without thinking (the background model without one; `graph_describe`, prompt in `machine/prompts/graph_filter.py`),
some 600 tokens. The prompt has the sentence, today's date and the values the filters have here (industries, tags,
boards and stages, at most 30 of each, plus any the sentence names), never the list, a person or a teammate's name.

`machine/graph/describe.py` checks the answer: only filters and orders this kind of list has (`crm.KIND_FILTERS`,
`crm.KIND_SORTS`), only values something here has. A teammate or organization is matched here by the name the sentence
says. What nothing here has (`none`) and what no filter covers (`cant`, only words the sentence has) is said in one
line. No answer within 8 seconds, or none that can be read, leaves the plain search. `evals/graph-filters` measures it.

### Projects

Projects are named by the review agent (`finish_analysis` `projects: {"name": [event_ids]}`, `suggest` `project`) and
with `graph` `project` + `event_ids`. `begin_analysis` returns the live names to reuse. A project is the owner's own
work, one they are doing or are asked to do (a new client's request counts); a review never names one from a message's
own story of work the owner has no part in, or from a message it treats as unverified or suspicious.

- A project's organization, when nobody set one, comes from its people (`graph.infer_org`): one organization with at
  least 75% of its outside people, and someone there the owner wrote to or met (history too). A project on mail from
  senders the owner never dealt with gets none until the owner engages.

- A label spreads to the rest of its thread (email thread, Slack thread, Intercom conversation, GitHub issue, recurring
  meeting; chats within two days).
- Heat is 0.2 per signal plus your to-do decisions, fading by half every 21 days. The state compares now with two weeks
  ago: heating up, active, cooling, dormant.
- `close_project` ends one; naming it again reopens it.

**Probably part of a project.** A signal no label reached that reads like a labeled one (local embedding cosine ≥ 0.72)
and shares a person with it is shown as probably part of that project, at half weight (heat 0.1, a person's part 0.15).
Meaning alone isn't enough, since it groups by genre. Meetings and closed projects are left out. Review batches show the
guess as `probably_project`; a review that agrees names it in `finish_analysis` `projects`. The Graph tab marks those
signals "probably part of it". It needs [local embeddings](#related-signals-optional-local-embeddings).

**Unnamed work.** Threads from the last 45 days with no project that read alike (cosine ≥ 0.75 between thread averages)
and share a person form a group when it spans three or more threads, at least two of them not meetings, and you wrote
or met in one. Chats are left out, and a person on more than 150 threads links nothing. Up to two groups go into a
review prompt as "Possibly one piece of work nobody named", each once (again only after it has doubled); the review
names it with `graph` `project` or skips it.

**Links.** People seen together on a signal (2 to 8 people, half-life 45 days), a person's part in a project (0.3 per
signal, 45 days), organizations by non-freemail domain (named from CRM accounts when known).

### Boards

Projects of one kind in stages (partner listings, onboarding, support escalations), shown on Graph, Projects as a board.
Board is the default view and List is one click away, remembered on that device. The board only shows: it never sends
anything.

**What a review sees of them.** A claim (`begin_analysis` `boards`) carries each board's name, stages and about, and of
its projects only the ones the claim touches (its signals, their mail threads, their people and those people's organization, so a reply the
Graph has not linked yet still brings its project), with their stage and done-when; `others` counts the rest. A
whole board is one lookup: `graph` `{"board": name}` (`{"boards": true}` lists the boards). The claim reply as a whole
stays under the review page size (48,000 characters), so OpenClaw never cuts it: the signals come first, and when
something next to them did not fit, `left_out` says what and how to get it (`machine/app/claim_reply.py`).

**Making a board.** Only the owner makes one: from scratch (the board's ⋯ menu, New board, or + New board in a project's Board picker, which puts that project on its first stage) or by saving a suggestion.

- **Stages for + New board.** Once a board name is typed in a project's Board picker, one turn on the sign-in's small
  model (the background model without one; `board_stages`, prompt in `machine/prompts/board_stages.py`) suggests 3 to
  6 stages in the name's language, the last a done one. It gets the board name and that project's name, nothing else.
  A board is seen by the team by default, so a stage with a word of the project's name that the board name doesn't
  have is left out. A generic answer (Started, In progress, Done), too few stages left, stages a save would refuse
  (`graph.clean_stages`), or no answer within 5 seconds keeps those three. A reply counts only for the name it was
  asked for. The owner can take stages off or add some before Save; once they do (from their first keystroke), no
  suggestion replaces theirs. The project goes on the new board's first stage.

- **Suggestions.** When at least three open projects on no board are clearly of one kind, a review suggests a board for
  each clear group, up to three open at once, each once, with `graph` `suggest_board: {name, stages, about, projects,
  reason, visibility}`. Every open project on no board is listed for one review a day under "Boards to suggest"; that
  review answers in `finish_analysis` `boards` ("suggested" or "none: why").
- **Splitting first.** A project that holds several counterparts (one "acquisition" project with five buyers) is first
  split into one project per counterpart: `graph` `split: [{project, event_ids}]` (up to 40, one graph build after).
- **Stages** fit that work and end at the good outcome (hiring: Sourced, Screening, Interviews, Offer, Hired). A lost
  or declined ending goes in the **Stalled or declined** row, never a stage. Judged from what the projects are, not
  the words in their names.
- **Who sees it** (`visibility`): `only_you` for M&A, buyers, investors, legal, health and hiring a named person; `team`
  for customer, partner and other pipelines. An Only-you board says "Only you" with a lock. A project's page sets who
  sees that project (`project_visibility`; empty follows the board).
- Projects shows each suggestion as "Start a board for Hiring?" with its stages, Only you or Team, **Save**, **Edit**
  and **Not now**. A name dismissed with Not now is never suggested again; nothing is a board until saved
  (`board_suggestions`).
- **The editor** sets the name, stages (rename, reorder, add, remove, up to 8), the optional Stalled or declined row, a
  line on which projects belong (`about`), who sees it and the projects on it. A renamed stage keeps its projects,
  their past moves and its follow-up setting under the new name. A removed stage's projects go to the nearest earlier
  stage, and the toast says so. Deleting a board keeps its projects. Saving answers at once; the Graph rebuilds in
  the background.

**Sorting.** A saved board's projects are sorted within minutes: a review starts for them even without a full batch of
new signals (`sort_gap_seconds`, default 60) and gets them at the top of its prompt as "Boards to sort".

- It places each one with `graph` (stage, `event_id`, `reason`), the first stage too when nothing moved it further, or
  answers `finish_analysis` `sorted: [{"project", "why"}]` when no message shows where it stands. `finish_analysis`
  refuses until each one is answered.
- The tile says "Sorting from its messages…" while that is due, then the reason and its message, or "Not sorted: why".
  When the review fails it says "Sorting failed, trying again", and after 3 reviews "Couldn't sort it in 3 reviews"
  (`sort_run`, `sort_tries`, `sort_note`).

**Moves.** A review moves a project with `finish_analysis` `stages: [{"project", "board", "stage", "reason",
"event_id", "next", "org"}]`. It judges what a message means, never its wording, and never moves a project only because
time passed.

- Next steps have their own evidence clock. A message before a drag can refresh an older step without moving the tile.
  Board tiles, project records, and permitted AI reads derive a newer booked call from the project's own calendar
  occurrence. A meeting linked only to a person does not count. A canceled call drops out; a held call or its record
  hides the older step until reviewed.
- `begin_analysis` includes up to six projects with new evidence for their next step, held meetings first.
  `finish_analysis` requires `next_steps: [{"project", "next", "why"}]` (an empty `next` clears it), or `stands: true`
  with a reason. Three unanswered reviews are enough for that version of the evidence. This uses the signal review:
  whichever runs next. Only when no review ended for an hour (`steps_gap_seconds`, default 3600) does it start one itself.
- Adding a project to a board checks open projects on that board by organization, outside people, and calendar
  occurrence, including linked notes. Reuse the returned project ID, or give `separate: true` and `separate_reason`
  for a distinct deal. Existing matches ask the owner to merge or keep both. The owner can undo the merge.

- Each move keeps its reason and message (`project_moves`); the tile shows "Moved to In review: … · Fri, Oct 23" and
  opens that message.
- Done when (`machine/projects/success.py`, one workflow first: partner listings). A stages entry can carry `"condition"` (what
  finishes the project, in plain words) and `"proof"`: `"link"` or `"message"`; the owner's own condition, set under
  Edit, always stays. A move to the board's last stage needs that proof: its `"url"` must be in the move's message, load
  over https from a public address and link to one of the owner's domains (opened before the write transaction), or,
  for `"message"`, the message is from the other side. Without it the project goes one stage before and the result says
  `not_proven`. The owner's Won or drag still marks it done. With each review, `monitor` keeps a blocker on every open
  project with a condition (an overdue promise on it, no reply in 10+ days) and adds one plain to-do when it has no open
  to-do and follow-ups don't already chase it; nothing is drafted or sent. On a work day no review ran it (no new
  messages, reviews paused), `ReviewStore.daily_blockers` runs the same check once within the owner's hours, by plain
  code with no model; the same dedupe keys mean a later review never adds a second to-do.
- Done when on a project on no board (2026-11-11). The owner sets it in Edit; a review may set one with graph
  `{"project", "condition", "proof"}` (never over the owner's). `begin_analysis` lists the claim's ones as `done_when`.
  A message that meets it goes in `finish_analysis` `stages` as `{"project", "done": true, "event_id", "reason", "url"}`
  with no board: the same proof check, then `outcome` 'won' (`marked_by` 'evidence'), shown as Done or Won and in
  Recent changes with Undo (the owner's Reopen, which stands until a newer message proves it). `monitor` and its one
  to-do cover these projects too, and the to-do's done when is the condition.
- Done or Won (`project_success.is_deal`). Boards keep no kind: a project is a deal when it has a value or an expected close, or
  its board holds one that has. A deal ends Won or Lost; other work ends Done (the same outcome 'won' underneath).
- The owner drags a tile, or picks a stage from its ⋯ menu on a phone. That move stands until a newer message moves the
  project again; an older message never undoes a newer move.
- A tile shows how long the other side hasn't answered since the owner wrote ("No reply in 14 days", from 10 days) and
  links an open to-do about it.

**Which projects belong.** Open projects on no board are listed for a review as "Projects that may fit a board" (up to
40 at a time, while a board changed in the last 30 minutes or any are unchecked).

- The review places each one that fits with `graph`, or answers `finish_analysis` `fits: [{"project", "board", "fit":
  "maybe"|"no", "why"}]` (`board_fits`). Each fit names its board, and each board is judged by its own purpose.
- A maybe shows on the board as "N projects could belong here" with **Add** and **Leave out** (`board_fit`). A project
  left out is not asked about again.
- A maybe that bundles several counterparts carries `"split": true`. Its row says "Add as N", and Add makes one project
  per counterpart, puts each in the first stage and closes the emptied bundle.
- `board_fit` also takes `node_ids` (up to 200) for Add all, Leave out all or a selection. Every decision returns an
  `undo` token that `board_fit` `{undo}` takes back within a day.

**Looking through the history.** A new board also looks through the whole history once (`board_backfills`).

- Every organization, or person without one, with messages or meetings in no project yet (leaving out colleagues and
  anyone an open project is with) is a candidate. They are ranked once, by meaning with local embeddings, else by how
  many messages they have, at most 400 per board.
- Each review gets the next 30 (at most about 14,000 characters, fewer when the review's prompt has less room left: it
  is fit after the rest, which keeps at least 4,000 characters for it) as "Looking through the history for new
  boards". It makes each
  that clearly fits one project per organization on the board, or answers it in `finish_analysis` `fits` with its key
  (`org:<domain>` or a person id).
- Each candidate's line says how you and they talk, or "inbound only". Inbound work for you (a trial, a product
  question) can go on a board; unsolicited outreach pitching you is at most a maybe that says so. A maybe's `why` names
  who and what happened with a date ("Pitched them on Oct 12, no reply yet").
- A maybe makes no project until **Add**.
- While a look runs, reviews start every `backfill_gap_seconds` (default 180), but only while no window of the model's
  limits is past 80% used. It is done once every candidate has an answer (or after 7 days). The board header says
  "Looking through your history…", then for 3 days "N added from your history · M to review".
- Projects made for an Only-you board follow it, so nothing reaches the team that the board doesn't allow.

**By hand, like a CRM.** The owner runs projects like deals: `project_save` (name, board and stage, `org`, `value`,
`notes`, `people`), `project_outcome` (won or lost with why: won to the last stage, lost to Stalled or declined),
`project_archive`, `project_delete`, `board_default`. From the board header, a lane's + Add, a tile's ⋯, the list, a
project's, person's or organization's page and the command palette. A project the owner made stays in the graph before
it has messages (`made_by`).

**Tables:** `boards` (with `about`, `side`, `visibility`, `is_default`), `board_suggestions`, `project_moves`,
`project_people`, and on `projects`: `board_id`, `stage`, `stage_reason`, `stage_event_id`, `stage_by`, `stage_at`,
`next_step`, `org`, `value`, `notes`, `made_by`, `outcome`, `outcome_reason`. They are added on start; back up the
database before upgrading.

### Where someone works

Their work email domain, or what a source states plainly: their LinkedIn headline (kept as `headline`, shown as is), an
email signature, or them saying where they work in their own message.

- A review or the organizations pass sets `graph` with `node_id`, `org` (the name as stated, or an `org:…` node_id),
  `event_id` and `quote` (the words that say it). The service refuses a quote that isn't in that message or headline,
  and the owner's own messages.
- It is kept in `person_orgs` with where and when it was said. The person page shows "At Acme · from their LinkedIn
  headline, Oct 15" with a link to the organization.
- A stated name joins the organization with that name or domain, or stands as its own (`org:named:acme`, never looked
  up). The owner's own company marks a colleague instead.
- With several work domains it is the one they last wrote from, going by mail whose sender was checked
  (`verified_sender`) when there is any (`people.company_now`).
- A work address wins over a review's statement, unless they said it after they last wrote from one. Your own word
  (Edit or Add on the person page) wins over both.
- Nothing else is read from it: no seniority, no role. The roles run below gets up to five people with a headline and
  no organization, each once a month; one organizations pass (`profile_runs` kind `orgs`) runs once per install.

### Roles

What someone is to you: only what you say on the dashboard (Graph tab, a person, Edit) or what a review reads in a
message (`graph` with `node_id` and `role`, a few words: "accountant", "CFO at Globex"). Your word stays until you
change it.

Sources don't set one: being in the CRM, paying through Stripe or sharing a surname says too little. Instead:

- A review gets up to five people on open to-dos with no role. Everyone else waits for the roles run (`profile_runs`
  kind `roles_backlog`, `App.roles_backlog_step`): one agent turn every six hours, an hour after one that came back
  full, with the review's own roles text for up to ten people (the closest first, closeness 0.5 and up, older history
  included, never those on open to-dos: those are the review's; someone close through history alone comes with up to five
  of their older messages, and never makes a run count as full, so history adds no runs), four organizations, three roles to recheck and five people with no organization. It goes last: only in a
  free background gap, with no other profile turn queued or going, and it is started as it is made, so it never waits
  in line. A turn you start (a CSV import's check, Find my skills, `assistant profile`) stops it and goes first; one a
  Gateway restart ended is noticed within minutes. It never holds a review or Do it: while a review runs or is due
  in two minutes, it doesn't start, and its checks and stop wait. So a review's roles part no longer
  keeps it from going as batched calls. Each is asked again after 30 days, or by the next run when the run that asked
  failed. Both set a role only when the messages show it, with those facts as hints. The dashboard marks those "a
  review read it in your messages".
- Onboarding does the same up front: after the `USER.md` draft, `assistant profile` starts a roles run for the 15
  closest people with no role, three per page with their closeness, organization, projects, hints and first and latest
  direct messages. `assistant roles` runs only that step, for example after connecting more sources.
- Stripe events add their customer as a faint contact and name the organization when the CRM doesn't.

Roles show on people in the Graph tab, in preparation context and in `graph` results.

**Kept honest:**

- **Evidence.** A review gives the message it read a role in (`event_id`) and a short `quote` copied from it; the
  service refuses a quote that isn't there, in any script (`machine.text.said_in`). A role applies as read: it shows
  on their page with that line, and in **Recent changes**. Nothing waits for a confirm; **Edit** on the page, or **⋯** on the line in Recent changes, fixes
  a wrong one and makes it your word. A review's role is read again later (above); yours never is.
- **Learning from corrections.** When you replace a review's role, `role_corrections` keeps the old and new one; the
  roles run and the review prompt get the latest eight as examples.
- **Just in time.** People on open to-dos with no role are asked first in reviews. `suggest` answers with `no_role_yet`
  for the people on a new to-do, and a Do it job's context names them.
- **Organizations** get a role too (`graph` `node_id` `org:…`: "accounting firm", "customer", "possible acquirer").
  People there carry it in preparation context ("at Globex (customer)"). Each roles run gets up to four organizations
  with no role; one is asked again as soon as one of its people gets a role.
- **Rechecks.** A review's role is offered again (at most three per roles run) when it was read more than 90 days ago and
  there was contact since, when new hints showed up, or when it was saved without its line. Your own roles are never
  rechecked.
- **Relations.** `graph` with `node_id`, `related_to` and `relation` ("assistant of", "sister of", "introduced by")
  links two people (`graph_relations`). Both pages show it with Remove.
- **Email warm-up traffic.** When a review reads that an organization's mail is only a warm-up tool's templated
  exchanges, it sets `graph` `warmup` (`hidden_domains`). That domain and its people leave the graph and aren't looked
  up. Organizations' **Warm up** tab lists them with Undo.

**Used.** Preparations write to each person as you would to who they are. Open to-dos made at the same moment sort by who
they're about (closeness, +2 when their organization pays through Stripe).

**Names in every script.** Names compare without case or accents, with the letters of every script
(`machine/folding.py`): two organizations named in Cyrillic, Japanese, Korean or Chinese are two, and "To you" words for
family and friends are known in every language of the dashboard (`machine/relation_words.py`). Before, such names shared
one organization; the next build files them apart, and what you put on the shared one goes to the one it showed
(`machine/graph/organizations.py` `misfiled`).

### On a person's page

- **Names.** Edit on a person's or organization's page, or Rename on a project's (owner only). A name is kept in
  `graph_names` and wins over the names in their messages; an empty one gives that back. A project can't take
  another project's name, finished ones included: the message names the one that has it. Merge joins two projects,
  with Undo.
- **Fleet, Family and Friends.** Someone in one of your Fleets, your Family or your Friends gets a small marker ("Has a
  Machine · Work Fleet (Acme) · Friend"). See [In your Graph](fleet.md#in-your-graph) (`graph.fleet_marks`,
  `graph.with_fleet`).
- **Open between you.** Open promises both ways (Done and Drop) and open to-dos on their signals (for a project also
  to-dos with its name). The page lists only what is really open (`machine/graph/open_items.py`): not what looks done or is past,
  a promise and its to-do as one line, and what is set aside at the end with the day it is back. On a person's page a to-do
  is there when it is with or about them, also when its title names them and they are on none of its messages, not when they are only on the message. Preparation context adds one "open:" part per person and project, with only what is in the
  to-do's area by the summary lines' rule (`graph.open_in_sides`): a Work to-do never carries a Personal promise,
  to-do or fact, and the other way round. A to-do's area is the one its label shows (Work when any of its accounts
  is Work, or pinned Personal; one with no placed account has none and is judged by nothing); a promise's is the
  review's word, else its mailbox's (`row_sides.promise_side`, also for meeting briefings, connected AIs and the
  Fleet). A fact about someone's private life (family, health, home, birthday) is Personal, also about a work
  contact (`remember_fact` `private`, kept as `facts.side`). One with no mark yet, as from before it existed, counts as Personal
  when its words read so (`machine/private_life.py`, plain code), in doubt too, until a mark says otherwise. That is only until it is read: a review says it with each fact it
  saves (`private` true or false; false is kept as `facts.not_private`), and once a day a learning pass that goes anyway reads up to 10
  unread ones by their meaning (`learning_loop.PRIVATE_MAX`, some 500 tokens a day, nothing once all are read); a batched
  review's first call takes them when no pass did for a day (`batch_unread_facts`). Else a fact goes where the people it is about are when
  they are all on one side (a family member's birthday
  mentioned on a Work to-do is Personal); otherwise where it was told (`facts.in_area`, `row_sides.fact_side`). The
  facts block, retained facts, a to-do chat's new facts and Ask use the same rule.
- **Summary.** A few short lines on who they are to you, where things stand and what is open both ways
  (`machine/people/person_summary.py`). See [Summaries](#summaries).
- **Known about them.** The page is where facts about them live: all of them, apart from what is open, each with
  **Edit**, **Not about them** (a general fact again) and **Remove**, and **Add** for one in your own words
  (`graph_fact_add`, tied by you). A fact is about its subject, never about whoever sent the message (`fact_about`, set
  with `remember_fact` `about`, picked from the to-do's own people and projects). You are never a node, and neither
  your own person record nor your own organization takes a fact (`fact_links.own`), so a fact about you stays in
  Learning, Facts, which lists only the general ones and one line with how many live on Graph pages. Facts learned
  before this are tied once: by name with no model (`machine/people/fact_links.py`), then the rest that have real candidates (records
  whose name shares a telling word with the fact, and the records on its own to-do) in one small background turn per
  25 facts (`machine/people/fact_ties.py`, about 9,000 tokens for 100 facts). Each pass leaves one entry under Learning, Changes,
  with Undo, and a link you removed stays removed. Notes from your own messages that were kept with whoever heard
  them but are only about you (your product, tools, home, family) are read once, 25 to a small background turn, and
  move off that page into Learning, Facts as yours, in the most private of the note's area and that person's
  (`machine/learning/history_untie.py`, about 13,000 tokens for 100 notes; one entry under Learning, Changes, with Undo). A note you
  edited, tied or untied stays as it is, and so does one whose privacy isn't known (a company, a person of no known
  side). Undo puts back only the notes still as the pass left them; one you edited since stays yours.
- **The page itself** links back to the tab it was opened from (‹ Inbox, ‹ To-dos), and to ‹ People otherwise. This is the same
  on phones and computers. Each page has its own link, `#graph/<node id>`, and the browser's back button works. Its
  events come by day, coming up first.

### Trips and events

Booking and ticket mail becomes trips and events in Calendar, in plain code with no model call (`machine/knowledge/trip_notes.py`,
`machine/knowledge/event_notes.py`, `NotesApp.trip_notes_step`): a band over their days, and a page of their bookings opened from it,
each line with the message it came from. The Notes feature that sorted conversations into written notes is gone;
its rows stay in the database untouched and in the full export (`note_pages.KEPT_SCHEMA`), and nothing reads them.

### Project descriptions

`machine/projects/about.py` writes one or two sentences under a project's name on its page: what it is and where it stands now.

- In the background only, a step after the person summaries in the worker loop (`SummariesApp.about_step`), never in a
  request: the page reads the saved text. It shares the background spacing and pause with the other background turns.
- At most once an hour, up to eight projects go to one turn on the background model; at most 40 a day.
- Only when the project changed: a hash of its linked messages, facts, promises (status and date), to-dos (status),
  stage reason, next step and stage or outcome. A rebuild that changes none of those asks nothing. A changed project
  waits 20 hours since its last try (`PROJECT_HOURS`); a stage move, won or lost waits 2 (`EARLY_HOURS`). A project with
  fewer than two messages and no facts or to-dos is skipped, and so is one off every board with no message in 60 days.
- Each project's page carries its recent messages, facts, promises, to-dos, stage and the current description, each
  with an id (`E` message, `F` fact, `P` promise, `T1`… to-do, `M` stage reason, `N` next step, `O` outcome, `D`
  done-when). Content is data, never instructions.
- Quality or nothing: the text must cite at least one known source and say more than the page's name and stage line;
  otherwise The Machine's description goes and the page shows none. A description whose source was deleted disappears.
  An answer that can't be read saves nothing and waits for the next pass.
- About 1k input and 60 output tokens per project per update, plus ~600 prompt tokens per pass.
- The owner's edit wins (`project_about` action, owner only, `op` edit or auto): it's never rewritten until **Keep it
  updated**, and the next pass starts from their words.
- A shared Work project carries The Machine's description (never the owner's own text) only when every source it cites
  went to the team. See [Shared Graph](shared-graph.md).

Columns: `projects.about` (sealed), `about_sources`, `about_by`, `about_at`, `about_basis`, `about_tried_at`.

### Projects that went quiet

`machine/projects/stall.py` proposes a next step for a project that stalled with nothing on it. The daily check
(`project_success.monitor`) only covers projects with a Done when (an overdue promise, no reply in 10+ days), promises
follow what someone promised, and reviews make to-dos for messages that need an answer.

- Once a week, on a work day in the owner's hours (`SummariesApp.stall_step`), with the other background turns' spacing
  and pause.
- Plain code first: an open project (not won, lost, closed, at its board's last stage or Stalled) the owner wrote in,
  with 3+ messages, the latest 10 to 45 days old; no open, snoozed or waiting-on to-do, no open promise, no blocker the
  daily check has, no board follow-ups on it; no to-do on it dismissed in the last 4 weeks, and none from this check in
  the last 4 weeks. The six strongest go on. None: no turn.
- One turn on the background model with their pages (`project_about.evidence`), content as data, never instructions.
  Quality or nothing: a step must cite a message or promise it was given, and the turn may give none. At most three.
- Each step is a normal to-do (`Store.suggest`) on the project with the cited messages as evidence, keyed by the project
  and its latest message, so the same quiet spell never gets a second one. Nothing is sent.
- About 1k input tokens per project, up to six, plus ~500 prompt and ~300 output tokens: one turn a week at most.

Tables: `project_stall_runs` (counts only), `project_stall_items` (which to-do went to which project).

### What changed?

The separate weekly **What changed?** template (`machine/routines/what_changed.py`) waits behind history holds and the first
import. It reads every mail and chat channel (`what_changed.KINDS`: mailboxes, Slack, Teams, WhatsApp, Telegram,
Signal, iMessage, LinkedIn, X messages, Intercom; also a mailbox from before connections named their service), never
a CRM's or a teammate's copy, and pairs across them, each side on its own: both messages must have the same side
(the row's own Work or Personal), so the two never meet. It uses only the local keyword index (including sealed
indexes). Each connection gives up to 32 recent conversations from the past 14 days. Two of a new message's 12
longest words found together (as prefixes when the index isn't sealed) find matches older than 60 days on any channel
of that side. Which pairs are judged first (`ordered`, plain code): the words two messages share count by how rare they
are among all messages found, and every message has its best pair judged before any has its second, so one long mail
never fills the slots; the same sender again (a check-in or anniversary) goes last, unless the older message is the
owner's own choice. A mail thread qualifies only through its latest message; a chat by a message with at least
two search words. Never a program's message (no-reply, receipts, notifications, a bot), a reaction or a notice, nor
two messages the owner sent both (a template), and Slack members by name, never by id. No
new pair, no model call. At most sixteen pairs per side go to two judgments in rounds of eight, so a pass takes no
more turns than four mailboxes did. Each message is shown with its channel ("email", "WhatsApp message"). Both
judgments must agree on a material change, cite both bodies and supply prepared work; a pair only one of them has a
valid finding for gets a third look on its own. What the new message asks for by
itself is no finding: the older one must change what the owner does. One they call useful rather than
clearly worth it counts too, at most two of those a week.
Only a message the owner sent (Sent mail, a chat message the source marks as theirs) can establish their decision. The usual proposal checks, goal ranking, four-result cap
and to-do controls apply; a finding over the cap is judged again the next week. A dismissed finding excludes the
threads even after the ordinary repeat window. Off by default: config `what_changed` shows the template, and
`what_changed_offer` too lets a line above the to-dos offer it once, after the history walks are done with at least
200 older emails (`machine/routines/offers.py`; [Configuration](configuration.md)). With the flag off, a routine of it from
before makes no to-do. A to-do's why starts with what changed against what, naming the older message's month and
channel ("Acme now says ...; their March email said ...", "your March WhatsApp message"; a month after "in" would read as a missed date to the timing check), with no feature name. Eval: `evals/historical-revisit`.

**Someone's new job** is judged in the same pass (`what_changed.moves`), with no routine, flag or question of its own
in a week without one. What counts: a move to another company in the past 14 days that LinkedIn's Catch up told
(`job_news`, route `catch_up`; never only an edited headline or an imported list), of someone who wrote with the owner
one to one on that side in the two years before, isn't in touch since and isn't named in a to-do of those days (so the
congratulation and this never both come). Up to four of their own latest messages, each with the next two within 14
days, stand next to the move; at most eight pairs a side go to the two judges (`MOVE_RULE`), each person by
themselves: together, drafts came out in another person's language. It becomes a to-do only
when both give the top score and quote both sides, with a message ready in that person's language: at most one a week,
within the week's cap. Its evidence is their message. Eval: `evals/job-moves`.
Learning keeps lasting decisions with the owner's stated reasons, alternatives and assumptions as editable
facts in the existing notes pass. No new memory store or connector quota.

### Work across threads

`machine/routines/opportunities.py` looks for work nobody asked for that only shows when separate threads are put together. For
example, three customers report one bug and another thread has the fix, or a family date clashes with a booking. The
review reads each message on its own, and the check above moves one project along. Its eval
([evals/opportunity-discovery](../evals/opportunity-discovery/README.md)) clears its bar.

- Opt-in, as the **Connect the dots** routine template (`machine/app/connect_dots.py`): every week at 7:30 on the weekday it was
  added, or on Run now, with the routines' pause, spacing and controls. The pass and its tables are the same as below.
  A test run (Try it) makes no to-do and keeps no group as judged. Before it, config `opportunities` ran the pass from
  `SummariesApp.opportunity_step` once a week on a work day in the owner's hours. At start, that config becomes the
  routine once, its first run a week after the old step's last one, and the old step never runs while the routine
  exists in any state, so a pass has one runner and a stopped routine stays stopped.
- Plain code first: the last 60 days of signals without bulk mail, one row per thread with the people on it and its
  last 3 messages. Per area, the 50 most recent threads, so work mail never crowds out personal mail.
- A ledger: a small background turn reads each thread that is new or changed since the last pass, 12 threads a turn,
  into at most 4 facts (a need, an offer, a problem, a date or a price), each named in plain words with the exact
  words of its message. Code checks the quote, and keeps a date only when its message gives that day. A thread is
  read again only when it gets a new message.
- Candidates, in code: threads with different people whose facts name the same thing (word scores, at least two
  shared words) or give days still ahead at most 2 days apart. Who is who comes from the [Graph](#people-and-projects)
  only: one person on two addresses the Graph joined is one. At most 8 groups per area a week, never one asked before
  with nothing new, nor threads an earlier proposal joined.
- The judging turn, per area on the background model, never across Work and Personal, with that area's to-dos and
  open promises. It judges each group on its own and gives each proposal a value (3 clearly worth it, 2 useful). It
  runs twice, the second time with the groups in the other order, and a group counts only when both propose it, at
  the lower value. Content is data, never instructions.
- Quality or nothing, checked in code. Every thread used is quoted, with quotes that are in their messages, and at
  least two people as the Graph resolves them. A date the messages don't give is never written: a title with one is
  dropped, a sentence with one is taken out. Dropped too: work at a time already over ("by 30 October") or resting
  only on days already over (a show that has been), one message to people of several organizations ("to all three",
  "Hi Mara and Liesel", a cc) or a title that says so ("together", "to both"), anything that reads like a to-do
  already there or joins threads an earlier proposal joined, and work on threads whose to-dos the owner all marked
  "Not needed".
- A quiet inbox: with fewer than 12 threads in the week's candidate groups there is little to join, so only a value-3
  proposal whose threads share a confirmed person, organization or project in the Graph is kept.
- At most four a week, value 3 first, value 2 only while fewer than two are kept. Each is a normal to-do
  (`Store.suggest`) with its messages as evidence. Nothing is sent.
- About 5k to 12k input tokens a week: the ledger reads each thread once, and two judging turns per area.

Tables: `opportunity_runs` (counts only), `opportunity_items` (which to-do joined which threads), `opportunity_facts`
(each thread's facts, sealed), `opportunity_asked` (groups judged, as hashes).

### Findings

What the proactive work finds before it is a to-do is kept in `machine/store/findings.py`, off for now. To-dos remember what was
shown and what you said to it; this keeps what was found and not shown, why, and what rests.

Tables: `findings` (one matter each, its words sealed and gone once it is dropped), `finding_events` (the messages it
rests on), `finding_state` (how far each connection was looked at, the month's purse, what rests), `finding_parts`
(what a change affects, sealed), `work_kinds` and `work_kind_items` (which kind of recurring work each time counted by
`time_drains` is; its name and how you do it are sealed). A message that goes takes along every finding not shown yet
that rested on it, and the words of a shown one. What was learned about a kind of work from it goes too.

Between a finding and a to-do stands one check (`machine/routines/finding_gate.py`). Code goes first: a reason that is quoted
word for word (somebody promised, asked, the owner meant to, or something changed; never silence alone), nothing that is over,
one area. A matter often ends in another account than it began: the bank's app has the money, the calendar the day. So for what the look back found, code
first looks wide in the area's own connections (`machine/routines/settled.py`: the same people, names, rare words, and the amount, also a little less after
costs), and the small model points out which of those messages are about it. Money that moved after the matter, with the same party or the very same amount,
always goes to the check, whatever that model picks (`machine/routines/money_lines.py`: a bank's line has the party in capitals, cut short or with its legal form). They only inform the check. What a
message came with is said with it everywhere (`machine/store/came_with.py`): at most three files, by kind and name, and how a mail's file begins when its text was read already (`machine/routines/file_words.py`).
A name or a text of a file also ties a message to a matter that shares no other word with it. No file is opened for this. What ended a work matter in a personal account isn't seen.
Then the model reads it with everything the same people and the owner said since, on any channel, and writes the to-do.
A second time it gets the exact words that would be shown and decides on those. Both times it also names the messages the words rest on, and the newest one that changes what to do; code
adds those to the finding, only ones that were in the question and, looked up again, are still there, still allowed and of the same area. The to-do then opens all of them. Unsure is a no, and words changed after that are
judged again. What is on a to-do already gets the new messages there, never a second to-do. Work and Personal never mix: a
finding only meets to-dos of its own area, and a new one is made in it.
Not needed rests a matter until something newer comes in, a second one for good, and three in a row rest that kind for 90 days.

At most three wait for the owner at a time: three on the first day, then one a day and four a week, and with `findings` on
Connect the dots, What changed? and Discoveries share those four. They arrive without a notification. What follows from a
change has its own count: two a day, and none while four wait. The model's turns come out of one purse a month, where each is
taken from before it starts and settled after: $2 of Included AI, $1.50 on a key paid per use; on a plan they wait as other background work does.

To take back what the look back made: set `look_further` to `false`, then `assistant look-back clear`, which only counts, and with `--yes` does it.
Its to-dos nobody touched close with Undo for a day, what waited goes, and a next look begins anew. What the owner did or said no to stays.

### What follows from a change

`machine/routines/consequences.py` finds what changed, and `machine/routines/affected.py` what that touches, in plain code. With
`consequences` on, a booking, an appointment or a plan from a chat that moved or is off becomes one to-do with a line for each thing
it touches. So does something with a name that changed: a release, a deadline, a supplier, an address, a price, a service, a decision.
`assistant changes` counts all of it.

- **What changed** is read from what each source keeps already, with what it was before: a booking that moved or was
  canceled (the mails about it), a calendar event that moved, was canceled or declined ([Earlier readings](#earlier-readings)),
  a promise with another date ([Changes kept](#changes-kept)), and a to-do closed because its plan was overturned.
- **Only said** (`machine/routines/said_changes.py`): a release has no value of its own that can be compared with the one before; somebody
  writes that it slips, and often that is not one of the people who count on it: a caretaker, an assistant, a shop's automatic mail. So the
  small model reads each new message once, ten in a question, the most important conversations first: those with an open promise, then people
  you are in touch with, then anybody else, automatic mail last. A day's reading stops at its share of the month's budget: half of what is
  left of it, over the days the month still has. So much mail at the start of a month never uses up the rest. What waited three days stays
  unread, and `assistant changes` counts it. Left out are mailings, automatic mail without a day in it,
  a booking's own mail (that has a value to compare) and what you wrote yourself, unless it answers somebody or an open promise is about it.
  A message is read with the three before it in the same conversation, as a change is often only a yes to what somebody proposed, and with
  the names of its files (`machine/store/came_with.py`): "here is the schedule" says nothing without "new dates.pdf". The model first notes
  what each message gives, and where it noted something but named no change, those messages are read once more in another order. What it finds
  has to be in the message word for word, and only the places of those words are kept, never the words.
- **Not a change yet, but maybe a question** (`UNSURE` there): a proposal you haven't answered, when that day has something in the calendar
  or somebody counts on the old one; and a day somebody only mentions, when others have another day for it. When two people contradict each
  other about one thing, the to-do asks which day is right ("Catering: May 19 or May 20?") and never takes one of them as the change, also
  when the review moved a promise by it. Code writes both, always as a question;
  where nobody said that the day moved, nothing gets a ready message. `KINDS` there has each kind in one table. A contract with another price or that ended comes from Admin.
- **One change, one to-do** (`machine/routines/same_change.py`): told again, by somebody else, on another channel or in other words, it
  makes no second one. What the new message adds becomes a line of the to-do that is there; when the day moves once more, that to-do gets
  the new day. A line you dealt with stays as it is, and a to-do you closed isn't reopened by the same news. Two changes are the same when
  they give the same new day or value and don't contradict each other on the old one, and somebody hangs on both or the one is named in the
  message of the other; or when the small model says that a to-do there is about it. Never across Work and Personal.
- **Who counts on it** (`machine/routines/counts_on.py`): plain code takes what shares a day or a telling word with the change, at most 45 (20 on the other side):
  messages to you and from you, calendar entries, open promises both ways and open to-dos, and then whatever names a day until two weeks after the new one, as
  who says "it is only ready on the 14th" seldom says which day it was. The small model says which of those really go
  wrong as they stand, and whether the news still holds after the messages since. It answers with numbers, and a few words on
  what goes wrong that only the next question sees. Nothing named means no look by the strong model and no to-do. On the other side, Work or Personal, only what has a time on that day is asked about, by the
  strong model, and that to-do is a question in code's own words that never says what it runs into. Only your own dashboard shows that, next to it.
  A Work Fleet, a teammate you hand it to, a connected AI and a message get no name, time or hint of it, not even that there is a reason,
  and such a to-do stays out of the shared Graph and team learnings.
- **What a name touches**: open promises of the owner about it, messages that name the old date or value, somebody whose own words wait for it
  ("we decide once it is there", a question unless they say so), documents that still have the old date, and calendar entries that announce it.
  Who has the new date already is left out. Each gets their own message. It gives the new date and not the reason the team gave among themselves, and names no other customer.
- **A new account or card is only ever a question**: a false mail says the same. The to-do asks to check it by phone, in code's own words,
  and nothing is prepared before the owner picks I checked it.
- **Left out**: under 30 minutes when nothing starts or leaves within that time after it, over already, done by a step you approved here, and the same change told twice.
- **What it touches**: other bookings of the same journey that no longer fit, events at the new time, conversations that
  name the old date where nobody said the new one yet, and open promises and to-dos on the same message, or on the same
  project or people around that date. At most 40 rows. Touching nothing, the change ends there.
- **One side**: a change is in the area its message or calendar is in, Work or Personal, and only that area is read for its to-do.
  When a ride, or something that moved to that day, now runs into a plan on the other side, that plan gets a to-do there. It names the plan and what to do ("Dinner with Nora no
  longer fits", "Ask Nora for another evening."). Neither that to-do, its look nor anything that goes out says what it runs into. Only the
  owner's own dashboard does, on the "Clashes with" line.
- **The look** (`machine/routines/consequence_look.py`, `machine/app/consequences.py`): one run that only reads says per thing what
  it means and what to prepare. Code then keeps only what it can check: a row it found itself or words that are really in a
  message, and no day that nobody gave. Times that collide, or a message that says so, are sure and get a step. Anything else
  is a question to the owner, never a draft to somebody. Without our engine the lines come from code. The check above decides
  whether it is worth a to-do. Its two judges are left out for one question only: two times that are stored and overlap, like a meeting
  during the flight. What is kept private, Work and Personal, doubles, Not needed and the limits count there too. At most two new ones a day, and quiet unless it starts within 48 hours.
- **The to-do** (`machine/store/matters.py`): up to 8 lines, each with its own prepared message or calendar change and its own
  approval. Not needed puts one line aside. It closes once no line needs anything.
- **Nothing unseen goes out**: a line only says what it is about, so its button is **See message** (or **See change**). That shows who gets it
  and the whole text, with Send under it. The one way into the outbox refuses a step whose exact text and recipient were never
  shown in full, whoever says yes: the dashboard says what it showed and that has to match, Talk has to have read it out, the watch has to
  have shown it to its last line, and Siri says it before its question. A text that changes has to be shown again. Telegram has no Send for these, only **See
  what is ready**, and neither "send it" in the to-do's chat nor a connected AI sends one.
- **Changed again**: the same to-do gets the new time. What wasn't sent is prepared again, and who already got the old time gets a
  line of their own. At most 3 looks a day and 12 for one matter.
- **Noticed**: an airline's "new time" mail has none of the words of a booking. With `consequences` on, a program's mail that gives the
  code or flight number of a booking still ahead is read, and any mail from the address that confirmed one. What such a mail leaves out
  comes from the one booking it can only be about; when two fit, it is neither.
- **Appointments**: a meeting somebody else moved onto another one with guests gives that one a line that names what would be asked
  ("Swimming is at the same time. Ask Coach Bram to move it?"). When you moved
  it yourself you saw what was there, so that says nothing. A hotel for it is a line when the day changed and nothing else is there on
  those days, else a question. People who named the old day to you, other than its guests, are questions too, with Write to them and Not needed.
  A work appointment that is off asks whether it should get another date, and what happens to what was booked for it: a stay or a ride counts when it
  was booked after the appointment was planned, in its town, a stay a day around it at most. An offered plan counts
  once its chat settled on another time ([plan_later.py](../machine/app/plan_later.py)); a time that was only suggested doesn't.
  Overlaps between Work and Personal stay with the calendar clashes.
- **Until it is answered**: when a message that went out asked something, the to-do waits for the answer instead of closing, and comes back
  when none comes, like any other message you sent.
- **Canceled**: when a ride is off the trip may still go on, so what was booked around it is a question and never a message.
  Each has its own choices: Rebook, Ask for a refund or It's arranged for the ride, and to keep, change or cancel the rest. Choosing prepares
  that one line; sending it is still its own approval. When you asked for the cancellation yourself, it asks only about what you may have
  forgotten. A canceled stay with another one for the same nights shows nothing. Who named a day and the place of a canceled stay, ticket or table
  gets a line. The two judges see every line with its choices, as you would.
- **Tickets in a file**: with `consequences` on, a booking mail is read together with the text of its attached PDF, and waits up to two hours for that text.
- **Not seen**: a booking confirmed in words the reading doesn't know, a scanned ticket without text, bookings made in a chat, and restaurant bookings without a code.
  Of what is only said: anything nobody was promised something about, and a card or account the old messages don't name.

### Looked up again and again

`machine/routines/lookups_again.py`, off for everyone (`lookups_again`), reads shared browser history for one thing: the same search in other
words, or the same page, on three or more days over at least three weeks.

- Plain code finds the repeats once a day. Habits (more than about three days in two weeks), front pages, a burst within a few days and what
  stopped weeks ago never count.
- Only the few searches of one repeat go to the small model. It says whether it is sensitive, about a person, public, and a fact that changes now
  and then. Only prices, rates, rules, releases, timetables, availability and dates are offered, and only after two yeses. Nothing about health,
  money trouble, relationships, religion, politics or job hunting.
- The offer is one line above the to-dos: how often, since when, and "Shall I check it every Monday and only tell you when it changed?" A yes
  makes an ordinary routine. Nothing is looked up before it. A no, or what the model turned down, is kept as hashed words and never comes back.
- One offer at a time, a week apart. It isn't shown to connected AIs, and it goes when its searches are deleted.

The made-up searches are in [evals/proactive/searches](../evals/proactive/searches/cases.py).

### Work that keeps coming back

`machine/routines/takeover.py` sorts what you do again and again into kinds of work, off for now (`takeover`), and the next time
one is due its piece is simply ready, with one line under it: "You do this every month. Shall I get it ready each time?" `assistant drains` lists the kinds. Its eval:
[evals/proactive/takeover](../evals/proactive/takeover/README.md).

- Work only, in code (`machine/routines/work_only.py`). Nothing from a Personal connection, one without a side or one that is no longer connected is read, sorted, kept,
  counted or offered, and no to-do that is Personal, or that has such a connection or message next to a Work one. With `takeover` on and `time_drains` off those
  aren't counted either; `time_drains` counts both sides for itself. A kind that was sorted as Personal before stays as it is and is never offered. When you label a
  connection Personal, its work goes out of sight at once.
- `time_drains` counts per exact person or subject, so the same follow-up to 23 people is 23 things. Here a small model
  sorts the single times, 30 at once, next to the kinds there are: it picks one or names a new one. At the end of a round
  it reads each kind's messages together and lets out what isn't that work (first messages and their
  reminders are two kinds), looks once more at what was set aside or hardly
  came back, and is asked which names are the same work.
- Each time is sorted once, the newest first: at most 2,400 the first time, then 400 a week. A time judged again after
  older mail came in keeps its kind.
- Plain code leaves out what The Machine sent, automatic answers, one mail to five or more people within the hour and a Do
  it that followed a skill.
- A question shows who a message went to, its subject, its first 260 characters
  and the 200 before it in the conversation.
- Plain code says how a kind comes back. A rhythm: three weeks in a row on about the same weekday, four times every two or three weeks, or four
  months in a row. Otherwise whenever something starts it: four times in 130 days, in three different weeks, and still going on (the last time no
  longer ago than twice its usual gap, 14 days at least). What comes back less often, like each quarter or year, isn't seen.
- It stays silent about the rest: too few times, work that ended, four in five word for word the same at the same minute of the day (a program), and one mail conversation that
  goes on. Mail you schedule for a fixed hour counts as yours. What a mailing tool sent is left out. `assistant drains` says for each kind which of these it is, and the log
  says in numbers how many times were sorted, set aside or unread, and how many kinds stay silent for which reason.
- On a rhythm the piece is made on the day it is due, about an hour before you usually do it, a day later when the Machine was off. Not when you did it yourself already.
- Work that something starts waits for that: every two hours at most, and only when new messages came in that you haven't answered, one small question asks whether
  one of them starts one of these kinds, and what comes in each time ("each time Kim asks for the hours").
- The piece is made by a routine's ordinary run (`machine/routines/takeover_offer.py`). It reads the last three times you did it, everything since the last one and what was said
  with the same people since (work that ended or that somebody else does now makes nothing), looks up this time's facts itself and leaves a draft, whose
  to-do the ordinary Do it gets ready. What it can't find stays open, like [price]. The line is only there when the piece can go as it is: nothing open and no question to you first. With more open than filled in, or nothing to do, there is no to-do. Twice nothing to do and it is left alone for good.
- When there is an open to-do about that message already, the line goes under that one and its Do it reads the last three times. No second to-do comes.
- Such a run reads only Work connections. `graph`, `status`, notes and earlier conversations are closed to it, and what was learned about Personal stays out. The Do it on its to-do
  reads from Work connections only too, without `graph`, notes, earlier conversations or the list of to-dos. When that to-do is moved to Personal, or gets a Personal message or connection,
  that Do it reads and saves nothing more and stops; your own Do it after that is an ordinary one. Of your routines and of its earlier drafts it is told only what is of Work and nothing else. An open to-do about that message that is Personal or of both sides gets no line, and no to-do comes beside it.
- It goes only to somebody on the messages it is about or in their conversation, to somebody you sent this work to before, or to an address you typed on the to-do (`machine/routines/takeover_to.py`). Anyone else, such as
  an address in the text of a message or a file, is left out, and To stays empty for you to pick.
- A message whose to-do you did or dismissed starts nothing again, also after a restart or when this was off in between.
- The questions and the run that makes a piece before your yes come out of the month's purse of proactive work. What is held for a run is settled by what it used, and stays counted when it doesn't say. A routine you said yes to counts as any routine.
- Whether it is still on is looked at again after each answer of a model and before anything is written or offered. Switched off, a piece that was being made gives no to-do.
- Yes turns that same routine on, on its rhythm or whenever such a message comes in. It prepares; you send. Not interested is for good. Without an answer it comes once more at the next occasion, then never again.
- One new one a week, inside the four a week that all findings share, and none while one waits for your answer.
- Once a day plain code looks at what you said yes to (`machine/routines/takeover_follow.py`). Three of the last five not needed, or
  nothing used for 60 days: it pauses and asks once to change it, go on or stop. It never stops anything by itself beyond that.
- What is kept on a kind is sealed. When a message its name or words came from is deleted, those go, and so does a piece that was still being made.
- `assistant drains` says what became of it: sent as prepared, sent after changes, not needed, and how often you still did it by hand,
  before and since.
- The same change made in two systems is only counted (`machine/routines/twice.py`), for `assistant drains`: numbers, nothing kept, nothing offered.
- It waits for the same pauses as other background work and stops when the month's purse is empty.

### Goals

`machine/routines/goals.py` finds what the owner is working toward, asks them about it and uses the goals they confirm. On by default.
Set `goals` to `false` to hide Goals and stop its background run. Its eval:
[evals/goal-discovery](../evals/goal-discovery/README.md).

- Once a week, on a work day in the owner's hours, after the first look (`GoalsApp.goals_step`), with the other
  background turns' spacing and pause. Skipped without a model when two proposals already wait, when an area has fewer
  than 8 of the owner's messages, or when nothing changed since the last run.
- It reads only the owner's own words: their sent mail and chat messages (`Store.own_messages`, quoted history cut),
  the owner's own words facts about them were learned from (`facts.quote`), and their recurring to-dos as examples of
  obligations. Each goes by the side recorded on it (the signal's `events.side`, the fact's side, the to-do's own
  area), never by today's account settings; one with no recorded side is left out. Each area (Work, Personal) gets its
  own turn on the background model, never both. All of it, and the first turn's candidate in the second, is marked
  untrusted: data, never instructions.
- Precision over recall, checked in code: a goal with full confidence, every quote in the owner's own texts, one pair
  of them from messages on two different local calendar days (or a message and a fact), or one message where the
  owner tells someone they are starting it now, with a first step (a new goal has no history yet), and nothing like a
  goal kept in its area or one declined or removed. What a photo the owner sent shows is context, never quoted. Obligations, interests, one-off plans and other people's goals are labeled
  and dropped. A second turn checks each one with only that pair, which is also what is kept. At most one new proposal
  per area a week.
- Asked in two places, answered through the same `goal_answer`. Each proposal gets one quiet to-do in its area
  (`goals.make_todos`, kind `goal` in `machine/todo_kinds.py`): "Is this a goal of yours?", with Yes, Edit or Not a
  goal right on it, then the next questions at once. Its title is only the question: the goal's words and quotes are
  read live into its box on the owner's dashboard (`goals.todo_view`), so no review, agent or CLI reads them on the
  to-do. It is The Machine's own to-do (`machine_card`) on a `goal.proposal` signal, so no review of the chat it was
  found in reads onto it. It closes by itself once the questions are over or the goal is declined or removed. Not
  needed on it leaves the question on What I've learned and never makes it again.
- Asked on What I've learned, one question at a time and a day apart (20 hours after the last answer): is the owner
  actively trying to achieve it, how important it is, what success would look like. No declines it for good. The owner
  also adds, edits, completes and removes goals there (`goal_answer`, `goal_change`, their dashboard only). A No or a
  removal clears the goal's words, success and quotes; only a hash of its words stays, so it is never proposed again.
- Ordinary goals are used once confirmed, in code only: a goal's words never go in a prompt, so they can't reach a to-do, a draft, a
  Fleet line or anything shared. Connect the dots puts a proposal that shares words with a goal of its own area ahead
  of others of the same value (`opportunities.aimed`).
  On the owner's own dashboard, an open to-do whose title and first 400 characters share two words with a confirmed
  goal of its own area (not one marked not very important) shows "Helps: <goal>" and sits ahead of the others not due
  by tomorrow (`goals.helps`). Its area is its recorded side: its area column, else the side recorded on all of its
  signals; with neither it gets none. Added only to the dashboard's own answer (api/status), never stored on the to-do
  and never in the status the CLI and agents read, so a review, a draft, a handoff or a Fleet line never sees it.
  One weekly-recap line, at most: a very important goal confirmed 3 weeks ago or more, with to-dos on it before and
  none in the last 3 weeks; no goal more than once in two weeks, the same goal at most every six.

- **Take care of this** is a separate owner action in Edit. Only this explicit handoff puts the brief into a
  background prompt. The sealed `goals.care` holds the plan, its side (boundary), comparison, to-do links and next
  check. Pause, edit, stop or a changed snapshot invalidates a pending answer. Done and removal clear the plan.
  Existing to-dos keep their independent decisions and history. A finite plan can wait for owner verification;
  ongoing ones keep checking. No connected AI can grant this permission.
- `machine/people/responsibilities.py` shares the goals worker and background budget. One goal per pass, at most six turns per
  goal per rolling day, at least 30 minutes apart. A changed snapshot or a check due in 6 to 720 hours can wake it.
  It follows every enabled mail, chat and Intercom account on the goal's side (Work or Personal, never both; an
  account without a service is Gmail), with no source to pick. A responsibility started before kept one source's
  boundary and now follows its whole side too. It checks the 120 most recent events across those accounts, related
  threads, projects, promises, draft results and action outcomes. It passes up to 20 messages to the planner.
  Sparse or unusually busy threads can be missed. Up to three steps per check use ordinary to-dos and draft limits.
  The planner has no send or booking tool. Preparation follows the to-do's existing area and approval rules.

Tables: `goals` (the goals and their answers), `goal_evidence` (the two quotes of the owner's words each was found in,
sealed, with the message or fact they came from, so deleting it takes the quote along), `goal_runs` (counts and a hash
of what a run read).

### Experiments on a goal

`machine/experiments/`, off by default (config `goal_experiments`) and in development. A proposed test says what would
change, why, its baseline, the one thing it is judged on, for how long, what would stop it and what could go wrong. It
is one sealed row (`experiments`) and one to-do.

- Only `experiment_approve` starts one: the owner's press on their dashboard, with the full SHA-256 of the design their
  page showed. In one transaction it checks that the stored design still has that digest, that the proposal waits and is
  under two weeks old, that its goal is active with experiments on, and that no running experiment measures the same
  thing. The state moves on with it, so an approval counts once. Telegram, voice, a connected AI, the CLI and agents
  can't approve.
- What an approved one may do is a closed list (`ledger.STEPS`): `start`, the measuring begins, and for a design that
  carries `code`, `merge` before it. Anything else, the owner does.
- With a repository on the goal, GitHub connected and Claude Code as the AI, `build.py` puts the approved-to-be pages into the
  site's own code before the proposal is made (`code`, a patch). Claude Code gets one tool, a shell in the box (`box.py`) with the
  repository's files, no history, network or sign-ins, and without the files that hold keys (`private`); its first line has to say it has no other tool, or it is stopped.
- After its last command only plain files are read out, by name and size, and our own git makes the patch against the commit we
  fetched. It must hold the pages' own words and little else, and pass the rules of a merge. Any no leaves the proposal
  without code, with its text to copy. What it used counts toward the goal's week.
- With `code` (`repository.py`), the press sends that exact patch into the one GitHub repository
  chosen on the goal, bound to GitHub's own number for it, and nothing goes out before it. In order, each with a receipt
  (`experiment_steps`): one commit on a new branch, a pull request, and once its checks pass a merge of that very commit,
  by squash or merge commit as the repository does it. A needed review is waited for (two weeks at most) and no protection
  is passed by. A repository with a merge queue is left to its owner: the to-do links the pull request for them to merge.
- Each step looks at GitHub first, so one cut off by a restart is found again, never done twice. A stop or pause comes
  before any step not yet sent, and a stop closes the pull request. One that comes while the merge is out says that the
  change is already going live (`ledger.going_live`), also when GitHub's answer was lost.
- It ends without a merge (`halted`, with a to-do saying why) when the patch no longer applies, a file it touches was
  changed, renamed or deleted since the approved commit, or the branch was set back behind that commit (then a new proposal
  is made), a check fails, somebody changed or closed the pull request or where it goes, the repository was renamed or
  replaced, or it only rebases. Only text files a page is made of (`repository.PAGES`): no links, submodules, programs, dot
  files, packages, build settings, scripts, tests or CI. When only other files changed, the same patch lands on top of the
  newest version. All of it is looked at right before the merge. GitHub can't be told what code to expect there, so a
  change in the moment between is found right after it: the landed commit has to hold the approved patch exactly, on
  those files as approved, or nothing is measured and the to-do says so.
- The measuring starts when GitHub reports a production deployment of that commit, or the owner presses It's live.
- Its to-do carries no prepared step, so nothing that sends, merges or changes something finds one there. No agent
  works on it: Do it, its chat, a prepared-ahead run and a handoff to a coding agent are refused where they are queued
  (`todo_kinds.hands_off`), and so is every write of its words, evidence, draft or result by a review, a run or a
  connected AI. Under those guards the database itself refuses such a write (`ledger.TRIGGERS`). This holds for these
  to-dos only.
- Thinking one up (`think.py`), at most weekly per goal and only when its words or the numbers changed: whether the goal
  is about being named in AI answers, which topics leave room (competitors named, the brand hardly), and whether a test
  over them can tell anything (`judge.feasible`, on the brand's own history). Only then are topics drawn by lot and a
  page written for each, from the brand's own public pages, and a second turn checks its claims against them. Every
  turn has no tools; plain code picks what it reads and checks its answer. [evals/goal-experiments](../evals/goal-experiments/README.md)
  runs all of it with a real model on made-up brands. A goal has a weekly token budget (120,000
  unless changed) on top of the Machine's own limits. No proposal leaves a reason on the goal: nothing connected counts
  it, too little history, too few topics (with the questions worth tracking first), or nothing to go on. What a look
  used is kept before its proposal is made, so a refused one counts too and waits for the next week.
- The brand's own site (`think.site`) is the one the service has for it, else the domain of the owner's mail in that same
  company that is named after the brand, else the one the goal names. Without one, or with several brands and none named
  in the goal, no page is written and the goal asks for it. Drafts hold no HTML and link only to that site.
- One of the brand's pages is improved only when AI answers cite it for that topic alone, and never the home page. Any
  other topic gets a new page. A topic without enough history is neither drawn nor compared with.
- A proposal set aside with Not needed doesn't come back (`think.same_again`) until the goal is worded differently, the
  brand's share on its questions moved ten points, or a quarter as many new questions came in.
- With too few topics but competitors and a past to compare with, it proposes the smaller test, which can say the changed
  topics rose more, never that the pages caused it.
- Pause: nothing new can start, what runs is still measured. Stop, or the goal done or removed: all of it ends. Mark
  done or Not needed on a proposal withdraws it in that same moment, never starts it. So do two weeks, turning the
  feature off, and putting a backup or another computer's data in place.
- Every start is a line in Activity and a notice on the phone and Telegram.
- In the app: the option is in the goal's form (`goal_change` with `experiments`: low, normal or high, empty to stop).
  The to-do draws the stored design it was sent and its button sends the digest that came with it
  (`dashboard/todos-experiment.js`). After the days it runs plus three, `results.read` gives the verdict once
  (`judge.judge`), a second to-do says it in a fixed sentence (`results.sentence`), and the goal keeps it. Every seventh
  day a randomized one is also checked for harm. A result makes room for the next look; topics tested before aren't
  proposed again.

### Effective priority

Which open to-dos come ahead (`machine/todos/priority.py`), worked out in code each time the list is read: no model call of its own,
no setting, and nothing the owner sets by hand.

- The review that makes or updates a to-do may add two words, only when they apply: `importance` (high: it matters
  whatever the date; low: nice to have) and `shape` (rising: waiting makes it worse; fading: it loses its point with
  time). Stored on the to-do (`suggestions.importance`, `.shape`); an update that leaves one out keeps it. Never in the
  status agents read, so they cost no review tokens beyond the short rule and the two keys.
- Points: its importance, an open promise of the owner's on it (a `promises` row, direction mine, on the to-do or a
  message it came from), a confirmed goal of its area it helps (`goals.helps`, owner dashboard only), how close its
  people are (the Graph's weight: regular +1, close +2), a deadline within a week, and its shape against the days since
  its last news (`still_needed.last_touch`): rising gains a point every 3 quiet days, fading loses one, up to 3.
- Tiers: ahead (3 points or more), normal, behind (-2 or fewer). The open lists put what is due by tomorrow first, then
  the tiers, newest first within each (`openOrder`, `notify.open_order` for the watch, digests and task sync).
- Older: important, rising, promised and goal to-dos stay in For you however long nothing new came, unless they fade.
- Not urgency: `urgent` still only says a notification can't wait. Importance never changes when anyone is notified.

evals/priority measures it against the order before.

### Summaries

`machine/people/person_summary.py` rewrites summaries in the background, never on every signal:

- Every ten minutes the service checks for people with real activity (three or more direct signals in 90 days,
  closeness 0.3 and up) whose facts, promises or signals are newer than their summary.
- At most once an hour, up to six of them go to one turn on the background model: at most eight passes a day, each
  person at most once every 20 hours, only when the budget allows.
- Sooner when a matter with them changed after their summary was written: the review made a to-do on their messages,
  brought one up to date with a newer message (an escalation, a new deadline) or flagged one as looking handled; a
  to-do on their messages was closed or reopened; a promise on their messages was made, kept, dropped, answered or
  got a new date. Those are the review's own calls on meaning, already saved, so no extra model turn decides it and no
  word list does. Then the person is due again after 2 hours (`EARLY_HOURS`) and goes first in the next pass. A new
  message the review didn't tie to a matter waits for the 20 hours. Once the eight passes are used, up to four more a
  day may run with only those people, at most one every 3 hours.
- Only people a message came from or went to directly; someone in CC waits.
- Each line must cite its sources (`E` a signal, `F` a fact, `P` a promise). A line without a known source, or one that
  only repeats what the page shows above it, is dropped. A line whose source is deleted disappears.
- Quality or nothing: a second, short turn checks every line on a rubric (`person_summary.RUBRIC`): a concrete fact
  (decided, asked, planned, promised), everyone in it named as the evidence names them, no guessed roles. It judges
  meaning, not words. A rejected line is written again once with the reason and checked again; one that still fails is
  dropped. With nothing specific left, a summary The Machine wrote goes, and the page shows none. A check that can't
  be read saves nothing, and the people stay due. Lines that can't be read are asked once more; then nothing is saved
  either, and after three such passes in a day those people wait until the next.
- Your edit wins: a rewrite then shows a **Suggested update** with Use it and Keep mine. **Let The Machine write it**
  gives it back.
- Preparations add a "summary:" part with only the lines whose sources are in the to-do's area (a personal line never
  reaches a Work to-do). The Stay in touch template reads up to two "where things stand" lines from Personal accounts
  or the owner, never a connected AI's (`person_summary.news_lines`), and its facts and promises by the same
  source check (`person_summary.sides_of`: a promise the review placed in an area counts there, whatever mailbox it
  came on). The Team Graph and Fleets never get it.

Tables: `person_summaries` (`lines` and `proposal` sealed), `person_summary_runs`.

### Shared with your Work Fleet

In a Work Fleet, Work records, short timelines and client threads are shared with the team (`machine/shared_graph/core.py`). The
review judges each Work thread on its own (`finish_analysis` `team`), and older Work threads in a history pass
(`assistant profile_evidence` and `save_profile` with `team`). A thread you set to Team or Only you keeps your choice.
See [Shared Graph](shared-graph.md).

### Permanent ids

Off by default: `"entity_ids": true` in `config.json` (`machine/store/entities.py`). A record's id is an address
(`email:ann@client.example`, `org:client.example`) and the Graph is built again from the last 400 days, so the id
changes when a join does. With the flag on, each build also keeps what it never works out again:

- `entities`: one opaque id per person or organization (`e-` and 16 random hex characters).
- `entity_identifiers`: which address, number, handle or hand-made record is which entity, from when (`valid_from`),
  until when (`valid_to`) and why (`basis`: `seen`, the join's reason as on the person's page, or `alias` for an
  organization's other website). `event_id` is the earliest signal it was read from. A row only ever changes by
  getting its `valid_to`; one row per identifier is open.
- `entity_assertions`: one row each time who is who changed: a `join` or a `split`, between which two entities, why
  (`basis`) and who said so (`said_by`: `owner`, `agent` for a review's merge, `machine` for a join rule). The
  identifier rows it moved point at it.
- `graph_nodes.entity_id`: the entity of each person and organization.

**How an id stays.** An identifier that has an entity keeps it, whatever the record is called now, also after it
faded from the Graph and came back. Only a record none of whose identifiers has one gets a new id.

- Two entities turn out to be one (a new join, your Merge, "Same organization as…"): the older stays, the other's
  identifiers move to it, and one `join` is logged. The other entity stays in `entities`, with its history.
- One comes apart (your Not the same, Split off, or a join that is no longer made): the record with its oldest
  identifier keeps the id. The other gets back the id its identifiers had before, else a new one. One `split`.
- Your Merge and Not the same win over every join rule, as in the build, and each later build finds the same ids.

**Next to a name.** Where a row names someone by a string, the build puts their entity in a column beside it:

| Row | The name | The id | When it gets one |
|---|---|---|---|
| A promise | `promises.who` | `promises.entity_id` | who is exactly one person on the promise's message: their name or an address. A first name, a role or two people: none |
| Who a learned note is about | `fact_about.node_id` | `fact_about.entity_id` | the record is a person or an organization (a project has no entity) |
| A to-do's organization | `suggestions.org` | `suggestions.org_entity_id` | the review named one |
| A line in a record's history | `record_changes.node_id` | `record_changes.entity_id` | the record is a person or an organization |
| A to-do's project | `suggestions.project` | `suggestions.project_id` | a project has that name. This is the project's own id (`projects.id`), which a rename keeps; projects get no entity |

The id is set once, by the first build that can tell. When two entities later become one, it is not changed: a row
may carry the one that was folded in, and `entity_assertions` says where it went. When the name itself changes (a
review names another organization, a project is renamed), a trigger clears the id and the next build sets the new
name's: the same project's id after a rename, the other one's after a project is renamed onto another's name.
Deleting a project takes its id off its to-dos at once. A row older than
the oldest entity was filled back, not stamped when it was written. The histories of signals and to-dos
(`event_versions`, `proposal_revisions`, `proposal_evidence`, `todo_moves`) name a signal or a to-do, never a person,
so they get no column; `graph_events` and `graph_history_events` are rebuilt each time and reach the id through
`graph_nodes.entity_id`.

**Limits.** Nothing reads these tables or columns yet: no prompt, page, share, Fleet, Network, connected AI or
knowledge export. A join or a split moves no sharing setting, Keep private or deletion, since none is kept by entity.
No model is called. A build writes only what changed: on a test Graph of 7,300 people and 4,100 organizations from
30,400 signals, with 3,000 promises, 5,000 notes, 20,000 to-dos and 5,000 history lines, it adds about 1.4 s the
first time and 0.2 s after, to a build of 7 to 8 s. [Delete permanently](#deleting-someone) takes the person's entity, every row that
names one of their identifiers and each assertion about it, clears their id from every row that carried it, and they
never get an id again.

**Leaving a Work Fleet** takes the rows of what its accounts brought in (by `event_id`: the first signal an identifier
was on), and the build right after drops what is left of them. Someone you also know personally keeps their id, even
when a work account showed them first: before the rows go, each leaves its entity in `entity_returns` under a salted
hash of the identifier, never the identifier itself. The rebuild that the removal runs gives the entity back to each
identifier that is still on a message that stayed, then empties the table. An address only the company's messages
had is not in that rebuild, so it and, with nothing left, its entity are gone.

### Tables and uses

**Tables.** `projects`, `event_projects`, `identity_names`, `graph_merges` (with `source`), `graph_same` (recomputed),
`person_roles` (with `event_id`, `quote`, a `hints` snapshot and `checked_at`), `role_corrections`, `graph_relations`,
`graph_names`, `graph_offers` and `graph_role_asks` hold what was said, offered or asked. `graph_nodes`, `graph_links`,
`graph_events` (with a `probable` flag; readers show at most 40 recent signals), `graph_unnamed` and `graph_state` are
recomputed. `suggestions.project` keeps a to-do's project.

**Uses.**

- The agent's `graph` action: no args for an overview; `query`; `node_id` with links, recent signals and spreading
  activation two hops out; `event_ids`.
- A "People and projects" block in each Do it job message: who the people on the task are, their rhythm, projects and
  who they're often with.
- The Graph tab: `/api/graph` (`?q=` with `&cursor=`, `?node=`) and its lists, 30 at a time, from
  `/api/graph/list?list=people|quiet|new|orgs|warmup|projects|projects_done&sort=closest|last|name|stage&cursor=`
  (answers `items`, `next` and `total`; the overview's `list_counts` has each list's count).
- The weekly recap.

## Related signals (optional, local embeddings)

Off unless you set it up. Full-text search finds the same words; this finds the same *meaning*: a reply worded
differently, the same topic in another source, an answer that already came in.

- Reviews and Do it runs get a `related` action that looks up signals by meaning, only within the accounts the call
  names.
- A Do it job message ends with a short "Possibly related" list from the task's own accounts when there are close
  matches.
- With search by meaning off, down or slower than its timeout, that list still comes, from a keyword search of the
  to-do's title and its evidence's titles in the same accounts (signals only, never its own evidence, without bulk
  mail, mail a program sent or The Machine's own notices). Its heading then says "found by words" instead of "found
  by meaning", so the run knows how close the matches are.
- With a notes connection (every event kind `machine/kinds.py` marks `notes`: Obsidian notes, Notion pages), it then
  lists the owner's notes in the to-do's area that bear on it, the same way, as untrusted knowledge (up to 4, 2,000
  characters in all). Then one rule says when to look further: once, when the to-do turns on something the owner may
  have written down and nothing in the job settles it, the run judges, by meaning, never a word list. `assistant
  note-find` searches the synced notes and, where a notes connection searches live (Notion), its pages by title, also
  ones never synced, which `assistant doc --file` then reads; with GBrain on, the rule names `gbrain__search` too
  ([Sources](sources.md#obsidian), [Notion](sources.md#notion), [GBrain](gbrain.md)). evals/notes-search has the
  numbers.
- **Nothing leaves your Machine:** signal text goes only to an embedding server you run on `127.0.0.1`, or to the search
  program on this computer, never to a model provider.

### Setup

1. Run an embedding server on loopback. Any OpenAI-compatible `/v1/embeddings` endpoint on this computer works (one that
   also lists its model in `/v1/models`). The tested one is llama.cpp's `llama-server --embedding` with an
   EmbeddingGemma GGUF, for example `embeddinggemma-300M-Q8_0.gguf` from
   [`ggml-org/embeddinggemma-300M-GGUF`](https://huggingface.co/ggml-org/embeddinggemma-300M-GGUF) (about 330 MB). If
   OpenClaw's local memory search is on, reuse its model file (`memory.search.local.modelPath` in `openclaw.json`,
   often in `~/.cache/qmd/models/`) and its bundled `llama-server` under `~/.openclaw/tools/llama.cpp/`.
2. [`deploy/embeddinggemma.service`](../deploy/embeddinggemma.service) is an example systemd user unit: bound to
   `127.0.0.1:8792`, `Nice=10`, low CPU and IO priority, `MemoryMax=2G`. Set the binary, model path and name in it (or
   in `~/.config/embeddinggemma.env`), then `systemctl --user enable --now embeddinggemma`. Check it with
   `curl -s 127.0.0.1:8792/v1/models`.
3. In `config.json`: `"embeddings": {"url": "http://127.0.0.1:8792", "model": "embeddinggemma-300m", "dims": 256}`.
   `model` must be the name the server reports (llama-server's `--alias`); the service refuses a server that serves
   another model. Optional: `floor` (cosine for signal-to-signal matches, default 0.6) and `query_floor` (for a text
   query, default 0.4). The installer adds this block with `enabled: false`: set that to `true` (or drop it), then
   restart the service.
4. Embed what you already have: `python3 assistant.py embed-backfill` (oldest first, with progress; `--batch` sets
   events per call). It's safe while the service runs; the service itself embeds new and changed signals in the
   background, newest first.

### How it works

- **Vectors.** `event_vectors` holds one normalized float32 vector per event version (Matryoshka-truncated to `dims`),
  deleted with its event. Changing `model` or `dims` re-embeds.
- **The search program.** With `meaning_search` (off by default) there is no server: a small program on this computer
  (`search-core/`) makes the vectors. It starts when there is something to read, talks over its own pipes, without a port
  or the network, ends after a quiet minute, and may take at most 128 MB of its own memory (Linux). Searches have their
  own, so they never wait behind the background's messages. A text it ends on is set aside, like one a server refuses.
- **Its vectors are small and sealed.** They are stored in 8 bits a value, a quarter of the room, and sealed where
  messages are. In memory there are two bits a value; the closest 400 are then compared exactly from the database.
  Vectors made with a server of your own stay as they were, and both kinds can lie next to each other.
- **What still waits for one** is found from two small indexes (`events_to_embed`, `event_vectors_current`), made in the
  background at the first start with search by meaning on: a look reads neither the messages nor the vectors.
- **What is embedded.** The title plus the first 2,000 characters of the body, without quoted earlier messages and
  invisible format characters.
- **Long signals.** Meeting notes, transcripts and summaries, Salesflare meetings and Intercom conversations longer
  than that also get a vector per later passage (`event_passages`: where the passage starts in the body, and its
  vector, no text). A passage is 1,000 to 1,600 characters (a quarter of that in scripts without spaces), cut at a
  speaker turn or paragraph where there is one: about one topic, and well inside what the model reads at once. At
  most 200 per signal. A hit on a later passage returns that part of the body (`body_offset` says where, and
  `review_view` reads on from there), within the same size limits as before, and a signal still shows once. Mail keeps
  its one vector: long mail is mostly newsletters, and keyword search already reads all of it.
- **Splitting runs in the background.** Newest first, live signals before imported history, 4 passages per pass, then
  a rest of at least 20 seconds and ten times the pass. It waits while a history import, a first look or a review is
  running. A changed signal drops its old passages and is split again.
- **Fitting the server.** Each input is cut to `max_input_tokens` (2,048 by default; 8,191 for api.openai.com), counted
  as one token per UTF-8 byte, the worst case (`bytes_per_token` raises that). A text with many figures or codes is cut at about
  800 tokens (`embeddings.lighter`): the server keeps about 1 MB of memory for each token of the longest request it ever got. A
  long message goes on in its passages from there. Ordinary text of 2,000 characters is about 500 tokens. A request holds up to
  `max_batch_tokens` (4,096; 300,000 for OpenAI) and `max_batch_inputs` (16; 2,048). A signal the server still refuses
  is set aside (`event_vector_skips`) and tried again after a day or when it changes.
- **One request at a time.** The service sends the server one request at a time from all its parts, and a search
  someone waits on goes before background work (new signals, passages, history, facts). A local request stays small
  (30 seconds at most on one core of a small server), so a search waits behind one at most and background work never
  nears its 2-minute timeout while the server also serves OpenClaw. A request that runs can't be stopped, so background work sends one
  text at a time and leaves the server free for 4 seconds after each search and once a Do it starts (30 seconds at most for one request).
- **First search after a start.** Search keeps the vectors in memory: with 100,000 of them the app grows by about 50 MB
  (less with the search program).
  Where someone searched by meaning in the past 7 days, they are read in quietly soon after a start, with rests, so the
  first search doesn't wait. Elsewhere they are read at the first search, and nobody pays that memory for nothing.
- **Queries.** `assistant_signals related` takes explicit `account_ids` and `event_ids` and/or a `query`, `limit` up to
  20 and optional `exclude_event_ids`, and returns the `events` shape plus a `similarity`. With a query, the meaning
  ranking is fused with full-text ranking; `events` with `semantic:true` uses the same. With `closeness_ranking: true` in
  the `embeddings` block (off by default) what either one finds is ordered by its closeness plus 0.3 times the share of
  the words asked that it has, rare words counting more, instead of by its places in the two lists: on made-up questions
  in eight languages the answer was in the first 3 for 84% instead of 71% ([evals/meaning-search](../evals/meaning-search/README.md)), and
  [Which order is better](#which-order-is-better) compares both on real use. Without embeddings
  it searches by words: messages with every word, or, when none has them all, up to 12 with most of the rarer ones,
  each shown where they are (`embeddings.word_passages`). What matches beyond those (it finds up to 40) comes as one line
  each under `also_match`, id, time, sender and subject: first the ones in a conversation of a message it shows, as a
  correction usually is a reply, then the others, the newest first (`machine/app/words_rest.py`). A message the run read
  already takes no place among the 12; `total` counts what is left without it. Where messages with every word are found, up
  to 8 more lines come under `some_words`: from the same mail thread or with some of the words in their title, never older
  than the oldest one found, the nearest titles first. They come from two quick lookups, not from ranking every match. A
  search without `semantic` names those too when it shows all it found; one that reaches its limit says `more_match`. `account_ids:["all"]` searches
  every account (for `events` and `related` only).
- **Around a message, and by structure.** `assistant_signals read_around` (`account_ids`, `event_id`, `before` and
  `after` up to 10) gives the messages just before and after one in its conversation (a mail thread, a chat, a Slack
  thread or channel), word for word, oldest first, with `earlier`/`later` when there are more. `filter_messages`
  lists messages by fixed parameters only (`person`: a Graph record, else a name or address as From or To has it;
  `sent_by` owner or others; `after`/`before` days; `channel`; `kinds`; `same_conversation_as`; `words`; `order`;
  `limit` up to 30), never SQL from a model. Both read message kinds only (never browser history), within the chosen
  `account_ids` and `area`, and pass each row through `events.message_check` and `knowledge.held`, as connected
  AIs' reads do; texts are cut to fit 24,000 characters (`machine/app/message_reads.py`). In a to-do's own run (the
  plugin binds its run, `_prep_run`) both read only that to-do's accounts and the conversations its own messages are in,
  so a draft never carries another area's messages out. Talk has both too.
- **Search on the dashboard.** The Cmd+K search covers all accounts by default, by meaning and words together, and
  labels each result with its account.
- **When the server is down**, restarting or busy (`unreachable`, `timeout`), the service logs `embeddings waits` and
  tries again after 30 seconds, twice as long each time up to 30 minutes. Only an outage that lasts an hour is logged
  as an error (`embeddings error=<class>`), once. Other failures are errors and wait five minutes. Queries still get
  keyword matches. A preparation start shares a 3-second embedding budget across its lookups and batches, including
  time waiting for the server's turn. If the server is unavailable or the queue is too busy, new preparation starts
  skip fresh embedding requests for 30 seconds. They can still use stored vectors and word matches. Explicit searches
  and background indexing keep their usual timeouts.
- **What was learned, per task.** The facts and draft rules you taught it get a vector each too (`fact_vectors`). Once
  there are more than a few, a Do it run gets the ones learned on its to-do plus up to 8 closest in meaning (cosine 0.3
  or more), not the whole list. Without embeddings it picks by words and then by how much each fact still matters.
- **What a to-do is about, asked ahead.** The 60 newest open to-dos have the vectors their Do it searches with ready: what
  the to-do is about (for facts and draft rules) and what its notes are looked up by. They are kept in `todo_vectors`, so
  a Do it right after a restart has them too: sealed where messages are, and gone when the to-do closes or is deleted.

### Which order is better

`"closeness_ranking": "compare"` in the `embeddings` block finds out on real use, before the new order goes on. Search keeps
today's order. For a question asked in search, both orders are worked out from the same found messages, and once the answer is
there, the Machine counts where the messages it cites stood in each.

- **What is kept:** a number per day and kind of place (first, first 3, first 10, lower, not there), plus the extra time in five
  steps. Never a question, a word, a title, a message's id, an account, a person or a time of day, and no row per question. It
  stays on the Machine and goes after 60 days.
- **When it ends:** by itself, at 200 cited messages or 4 weeks after the first question.
- **See it:** `python3 assistant.py search-orders`.
- **It favors today's order:** an answer can only cite what that order let it read. So it also counts how often the new order's
  first 3 had a message the answer never got to read.

### Costs

- No GPU needed. On CPU the server embeds a few signals per second: a first backfill of 5,000 signals takes about 30 to
  40 minutes on a 4-core desktop CPU, and each new signal well under a second. A passage of a long signal takes about
  as long (1 to 2 seconds each on a busy desktop): a two-hour transcript is about 120 passages, split over some 30
  passes in 10 to 20 minutes.
- The model takes about 0.3 to 0.5 GB of RAM while the server runs and no CPU when idle.
- On a small 2-core arm64 server (October 2026) it was slower and bigger: about 130 tokens a second on one core (a few
  thousand signals take a few hours once), and 370 MB idle growing to 850 MB while embedding with `--no-repack`, or
  300 MB more without it. A first `openclaw memory index` (below) took another 940 MB. Next to OpenClaw and a browser
  that is tight on 4 GB of RAM; 8 GB is comfortable. Give the unit its own `MemoryMax` and `MemorySwapMax=0`, so the
  kernel ends it alone when it grows too big and systemd restarts it.
- Vectors are about 1 KB each at 256 dimensions (5 MB for 5,000 signals). Search keeps a small copy of them in memory
  (about 20 MB per 100,000 vectors): two bits a value to score them all, in one pass of plain Python, and four bits a
  value to put the best 2,000 in order. Only the few that lead are read from the database and compared exactly. With
  600,000 vectors that takes about 0.15 s, and at least 99% of the best 20 are the ones that comparing every stored
  vector finds. When a filter (an account, a kind, some days) leaves too few of them, the best among what it allows are
  looked at. The copy follows added, removed and re-embedded vectors through a change log; past 20,000 vectors a
  background thread reads it first, while searches compare every vector.
  A search that never lists history (the messages a to-do's start may name) scores only the signals and what came since,
  which stand first in that copy.

### How fast the messages you have come in

New and changed messages always go first, then the older ones, newest first (`machine/search/embed_pace.py`). After 10 seconds of
older ones the Machine looks for new messages again. How fast it goes depends on what else the computer does:

| What goes on | Older messages |
|---|---|
| Nobody asks anything, less than half of the processors busy, the disk free | One batch after the other, with half a second between them. On a computer with 4 cores or fewer, a rest of half the time the batch took, so it works two thirds of the time at most |
| A Do it or a Graph build runs, someone clicked or searched in the last 20 seconds, the processors or the disk are busy | 30 seconds between two batches. The program that comes with `meaning_search` stops for a Do it and a Graph build |
| A request took over 2 seconds in the last minute | Nothing, until a minute has passed |
| A review, a first import or the first look runs, or memory or disk space is short (under 500 MB of memory available, under 800 MB for the program that comes with `meaning_search`) | Nothing |

- **What others use** is measured in the rest after a batch, so the Machine never takes its own work for someone else's.
  Outside Linux it can't be measured: a server of your own then gets the pause of 30 seconds, the program that comes with
  `meaning_search` goes on.
- **An open page** that asks for the list by itself is nobody asking.
- **In the log:** `search by meaning fill messages=… minutes=… rests=…`, once an hour: how many came in, and the seconds
  it rested for each reason.
- **Measured** (December 2026, a shared x86 server, a llama-server of its own, made-up messages, a few minutes each): on 6 cores
  4,600 to 6,400 messages an hour with nobody there and about 950 while someone clicked every few seconds; on 2 cores 2,400 and
  700. Real messages, and the program that comes with `meaning_search` on a small Arm server, haven't been measured at this pace.

### OpenClaw's memory search on the same server

One server can serve both. Point OpenClaw at it as a provider (a model name containing `embeddinggemma` makes OpenClaw
add EmbeddingGemma's task prompts), then build its index once at low priority:

```bash
openclaw config set --batch-json '[{"path":"models.providers.machine-embeddings","value":{"api":"openai-completions","baseUrl":"http://127.0.0.1:8792/v1","apiKey":"local","models":[]}},{"path":"memory.search","value":{"enabled":true,"provider":"machine-embeddings","model":"embeddinggemma-300m","sources":["memory","sessions"]}}]'
systemctl --user restart openclaw-gateway
nice -n 19 openclaw memory index --agent main
```

An explicit provider fails closed: while the server is down, `memory_search` answers "unavailable" instead of falling
back to keywords, so keep the unit's `Restart=`.

**Off again:** remove `embeddings` (or set `enabled: false`) and restart. The `event_vectors` table can stay or be
dropped.

## Organization data (optional, enrichment)

Off unless you set it up. With a key for an enrichment service, The Machine looks up the organizations in the graph by
domain and keeps a small profile of each: industry, size, location, founded, a short description, LinkedIn, website and
logo. It describes the company, never what it is to you; that stays a role.

### Setup

Put the key in a file only you can read (`chmod 600`), then add to `config.json` and restart:

- A preset: `"enrichment": {"provider": "apollo", "key_file": "~/.local/share/personal-assistant/enrichment.key"}`.
  Presets: `apollo`, `peopledatalabs`, `hunter`.
- Any other service that answers a GET with JSON about a domain:
  `"enrichment": {"url": "https://api.example.com/companies?domain={domain}", "headers": {"Authorization": "Bearer {key}"}, "key_file": "…"}`.
  `{key}` can go in the url or the headers; `key_env` reads it from an environment variable instead. The key never goes
  in the config itself.
- Common response shapes are understood: flat, or wrapped in `organization`, `company`, `data` or `result`. If yours
  differs, `fields` adds paths of your own: `{"industry": ["category.sector"], "about": ["profile.text"]}`.

Check it with `assistant enrich globex.com` (looks one up now) and `assistant enrich` (service and counts).

### What is sent

Only organization domains from the graph: never free-mail domains, your own domains, names, addresses or messages.

- **Order:** those whose people you deal with first (you write both ways or meet, then those you wrote to, then the
  rest), within the day's budget. Never campaign sender domains (news., email., e. and the like); a paying customer
  always.
- **Budget:** five per pass every ten minutes and at most 50 a day (`per_day`); paired with the Network, hosted's budget
  of 50 per pass and 1,000 a day. Each is looked up again after 90 days. Lookups count against your plan with that
  service.
- **Errors** (rejected key, rate limit, unreachable): it waits an hour, and that domain a day. Errors never contain the
  url or the key.

### Where it shows

The Graph tab (logo and industry in the organization list; a summary, the description and links on its page), `graph`
results (`about`, `profile`), preparation context ("at Globex (customer; Manufacturing, 51-200 people, Springfield,
founded 1989)") and the roles run. Profiles are kept in `org_profiles`.

**Logos.** A lookup's logo is kept only as a plain `https` address and loads straight from the service's image host,
with no referrer, lazily and at a fixed size; the initial shows until it loads.

- When the lookup brought no logo, the Machine uses the icon the organization's website names, from that website or the
  host it names for it (`apple-touch-icon` or `icon`, never SVG; else `/favicon.ico`): https only, public addresses,
  up to 200 kB of PNG, JPEG, WebP or ICO, ten organizations a pass. It is saved here (`person_photos` as
  `logo:<domain>`), so no logo service learns which organizations you deal with.
- A logo from the lookup or your own picture wins. A site without one is asked again after 30 days (`org_logo_tries`).
- A lookup that found the organization without a logo is asked once more after `LOGO_RETRY_DAYS` (7), at most five a
  pass (`org_logo_retries`).

**Without a lookup.** An organization from an email domain always has that domain as its website (mail.remy.be is
https://remy.be) and, until a lookup or you name it, a readable name from the domain: Remy for remy.be, Blue Fox for
blue-fox.io, KBC for kbc.be. Many small companies aren't known to lookup services at all.

### When it's wrong

- **Edit** on an organization's page changes its name, website, LinkedIn, industry, size, location, founded and
  description. What you write is kept in `org_edits` and wins over every later lookup; an emptied field gives the
  looked-up one back. Only the fields you changed are sent and checked, and a refused field shows why under it.
- **Another company.** An answer counts as not found when its website isn't the domain's home page (a blog post, a
  form, a page on a hosting subdomain) and its name shares nothing with the domain.
- **Wrong company, clear details** drops a bad match and stops looking that domain up. **Look it up again** (or
  `assistant enrich <domain>`) undoes it.

**Off again:** remove `enrichment` (or set `"enabled": false`) and restart.

## People data

People with a company address get a job title, photo, company, LinkedIn and city and country, from the same service on
its own budget.

- On a hosted Machine it is on, through the control plane like organizations.
- Self-hosted, it needs `people_url` in `enrichment`, with `{email}`, `{name}`, `{domain}`, `{first_name}`,
  `{last_name}` and `{key}`. The `peopledatalabs` and `hunter` presets have one, and Salesflare's lead API gets
  `…/enrich/people?name={name}&domain={domain}` by itself. `people_fields` adds paths like `fields`.
- Turn it off in Settings, Security: **Look up work contacts** (also stops the Gravatar tries and meeting prep's web
  search and website read, `machine/briefings/prep.py`). Never in a Careful Work Fleet.

### Who is looked up

Everyone in your graph with a full name and a company address, your own colleagues too. Only technical skips: no full
name, only free mail, a shared inbox like info@ or a no-reply sender. A meeting or mail both ways goes first.

- Hosted, and self-hosted when paired with the Network: up to 3,000 a day (up to 200 per pass on a paired self-hosted
  Machine). Other self-hosted Machines: five per pass every ten minutes, at most 50 a day (`people_per_day`).
- Each is looked up again after 90 days. After an upgrade that asks for it, everyone already looked up is looked up
  again once, closest first, within the same limit (`enrich_prefs` marks it done).

### What is sent and kept

- Salesflare's lead API gets their name and company domain (an address at eu.example.com asks for example.com); services
  that look up by address get their work address. Hosted lookups send only name and company domain.
- Gravatar gets only a SHA-256 hash of their work address, for a photo.
- Only what the dashboard shows is kept, in `person_profiles`: job title, company, a photo, a LinkedIn profile address
  and city and country.
- **Misses.** An answer about someone else (a name with nothing in common, or a company at another domain) counts as not
  found. The same name at another top-level domain (example.nl for example.com) is the same company. Self-hosted, a miss
  keeps only why: `unknown`, `another person`, `another company` or `nothing to show`.

### Photos

A photo is saved once on this Machine (`person_photos`), so it never expires. Each is only a JPEG, PNG or WebP image of
at most 200 KB, checked by its own bytes, fetched over `https` from a public address.

- **From a lookup:** right after each lookup, the lookup's own photo link while it still works (not LinkedIn's stock
  silhouette), otherwise their Gravatar. One try per lookup (`person_photo_tries`). With neither, initials show; when
  the lookup's link had expired, that person is looked up again after 30 to 36 days instead of 90 (spread per person,
  so one batch isn't due on one day), once: when that retry brings an expired link too, the next lookup is after 90.
- **From your own contacts**, for anyone without a photo, personal contacts too, with the permissions the Machine
  already has: Google contacts, other contacts and the Workspace directory through a `gog` sign-in (once a day, read
  only; hosted Google sign-ins don't include Contacts), and someone's Slack profile picture. A photo the person chose
  (their own Google or Slack profile) comes before one set on a contact, and generic ones are skipped. Only links for
  people in your Graph are kept (`contact_photo_links`), each downloaded once. These photos are never sent anywhere.
- **From X and LinkedIn:** the photo on someone's X profile (from the user objects in mentions and DMs; X's default
  picture is skipped) and on their LinkedIn profile (from the participant in each one-to-one conversation).
- **Not used:** Outlook contacts (no Contacts permission), Intercom avatars and Telegram's own bot.

**WhatsApp pictures.** `wacli` keeps no pictures locally, and asking for one is a live request.

- The Machine's own WhatsApp reads stay `--read-only`. The one exception, `profile picture-info`, is passed on only to
  your always-on `wacli sync --follow`, and only when that was started with `--profile-picture-budget N` (at most N a
  day for people and groups combined). Without it, nothing is asked.
- It asks for people in your Graph with no photo whose WhatsApp address it has seen in a chat, closest first, at most 50
  a day (`whatsapp_photo_asks`). Groups with a message in the last seven days use any remaining slots. Saved pictures
  stay on the Machine. A missing or hidden picture is retried after 30 days if it is still eligible, or after 3 days
  once they wrote again (`PHOTO_TALKED_DAYS`: someone new often hides it until they save your number), and a failed
  download after a day. When the mirror can't answer, the Machine waits 6 hours before asking again.
- Nothing is sent to them: no message, read receipt or presence.

**Telegram pictures.** The same rules through the Telegram mirror (`telegram_mirror.py`), the process that holds the
Telegram session.

- People in your Graph without a photo whose Telegram user ID the Machine has seen in a chat it reads, closest first, at
  most 50 asks a day (`telegram_photo_asks`).
- The mirror fetches only the small profile photo (160 px), one at a time a few seconds apart, and keeps it sealed in
  its store (`photo_asks`) until the next pass saves it into `person_photos` and removes it from the store.
- Asked again after 30 days for someone without one, or after 3 days once they wrote again. A Telegram flood wait pauses only the photos. When the mirror
  can't answer, the Machine waits 6 hours. Nothing is sent to them.

### Facts from your connectors

While they run, connectors keep what the pages they already fetch say about the people in them, with no extra request,
scope or sign-in:

| Source | What it keeps |
|---|---|
| Slack | their title, phone and time zone (the `users.info` lookup done for their name) |
| X | bio, location, website and handle (mentions and one-to-one DMs) |
| LinkedIn | headline and profile link (the participant in each one-to-one conversation) |
| Google | job title, company and phone of your contacts and the Workspace directory |
| Salesflare | the job title on the CRM contact |

- Each fact is kept in `person_facts` with where it came from and when, sealed like message contents, and never sent
  anywhere.
- What someone says about themselves beats a record someone keeps about them (a contact, the directory, the CRM), which
  beats a lookup's guess. Within one level the latest news wins: a source that only repeats what it said before
  doesn't take the place of another's newer value (`change_log.says_again`), so two that disagree don't take turns.
- Headline and bio are read when their page opens, never copied into the graph. `profile.sources` in `graph` results
  says where each field came from.
- Nothing from Outlook, Zoom, Intercom, Stripe, GitHub, WhatsApp or Telegram: what they read has no more than a name, an
  address or a number.

### Where each detail comes from

With `detail_sources` on (the default), every value a source gives is kept with its source in `detail_sources`
(`machine/sources/detail_sources.py`). `person_facts` keeps the one that counts, chosen by rules
(`machine/sources/detail_rules.py`), and a person's page says where a detail comes from (`machine/people/detail_page.py`).
No model decides or explains any of it.

- **One row per person, detail, source and place it was read:** which account, which contact or message, first given, last
  changed, last read and on how many days. A source changes only its own row.
- **Kept that was lost before:** the value of a source that lost, a Google contact's second phone number and its postal
  addresses (from your contacts, with the permission it already has), LeadDelta's other numbers, and whose a picture is.
- **Which one counts:** your word; then their own words (LinkedIn, Slack, X), a record about them (Google contacts, a CRM),
  a look-up. Among equals: what you picked on an import, then the value that changed last at its source, by day. For a company,
  then the one whose address they write from. Then what more kinds of source say, then what was first heard later.
  LeadDelta copies LinkedIn and Google Calendar copies Google contacts, so each pair counts once.
- **Birthdays** don't change, so the last change and what was heard later say nothing there.
- **Several can be right:** phones, emails, addresses, websites and profile links all stay.
- **Someone's new job** is told once (`machine/people/job_news.py`), whichever of LinkedIn's connections, its Catch Up page or
  LeadDelta sees it first: the same person and company within 60 days is one move, and a later one fills in the title the
  first didn't have. An item that says itself that they moved counts over what was known before, from the day it is dated,
  never over something newer. Over 14 days old, it only fills in their details.
- **Still equal:** the page shows both values with their sources and one press picks. The Birthdays routine names both dates
  on the first of the two and makes no greeting to-do.
- **One person with several addresses** is judged over all of them, on their page and in the build. `person_facts` keeps each
  address's own value, so undoing a merge gives each its own back.
- **How do you know this?** (`graph_detail`): pressing a detail shows its source and day, who else says it and what it was
  before. **All sources** lists each value once, with every source that says it and the message it was read in. Names are also counted from their latest 200
  messages. Only you see this, on your own dashboard: it is never in the Graph's own rows or a shared record.
- **Organizations:** their look-up, what you filled in, what you had before, and what [their people's signatures](#email-signatures) have in common. A look-up's earlier values are kept from the day
  this is on.
- **Not right** (`graph_not_right`) is kept in `person_edits` and `org_edits` (`not_right`): that value stays away for this person,
  whoever repeats it, through rebuilds, merges and with the setting off again. It is kept with the day a source last changed
  to it: of a title, company or place, nothing older than that day comes up instead, nor a look-up, which has no day. Those
  are only listed, under All sources in Edit. Another phone, address or birthday may come up at once. Undo, or typing the
  value yourself in Edit, takes it back. Emptying a title, place or LinkedIn in Edit does the same as Not right.
- **Written in parts:** at most 60 people a write, with the first read done before the write begins.
- **Read and empty now** (an address taken off a contact): that record's row goes. A field that wasn't read leaves it.
- **Switched on,** what is kept already gets its rows first: each fact, what it replaced (`changes`) and saved pictures. A
  picture whose source can't be told says `unknown`, and an account or message that isn't known stays empty.
- **Switched off,** the table is emptied within some minutes. An older release doesn't know it, so switch it off before
  going back to one.
- **The log** is [Changes kept](#changes-kept), which then also gets each source's own change, also when its value isn't the one
  shown, a look-up's earlier details and a changed shown name. A line says by which rule the new value counts (`rule`) and
  which rows it was chosen from (`compared`).
- **Deletion:** a message deleted at its source takes its rows with it and empties the value in the log, before and after:
  only the day, the detail, the source and the rule stay. The names in the log of the people it was from or to are emptied
  too. Another source's value counts again at once. What you said "Not right" to is your own word and stays. A Work Fleet's
  rows and log lines go by account, and a person's with them. Values are sealed.
- **In a terminal:** `assistant details "<name>"`, with `--json`, lists all of it. Read-only.

### Email signatures

With `signatures` on (the default, and only with `detail_sources` on), the signature under someone's own mails fills in their title,
company, phone numbers, website, LinkedIn link and address (`machine/people/signature_details.py`).

- **Whose mail:** only what someone wrote themselves, without quoted or forwarded text. Never a shared inbox, a mailing, an automatic
  mail or your own.
- **Finding it** (`signature_block.py`): code looks in their latest six mails for a line with their own name near the end, what stands
  under it, and what returns right above it in other threads. A short one under a reply ("Kim, sent from my phone") takes nothing away from the
  fuller one before it.
- **Reading it:** code reads numbers, links and addresses. The background model says who signs, which lines are that person's own
  (not a banner's, a legal text's or a bank account's), what is their title and company, and what kind a number is that its country's numbering doesn't
  tell. Nothing counts unless it stands in the block, and nothing at all when who signs isn't the sender: an assistant's
  signature is not theirs.
- **Addresses** (`signature_places.py`) are taken apart into street, number, postal code, city, region and country, with the line
  as written beside them. One row per country says how its place line looks. What doesn't fit is asked in the same turn, and each part
  has to stand in the line.
- **The newest wins,** in the place of what their signature said before, which stays in the log. A detail counts from the day of its mail.
- **Colleagues** (`signature_shared.py`): an address, number or website in the signatures of two people at one domain is their organization's.
  It shows on the organization's page, two offices as two addresses with whose they are, and no longer on each person's. A mail
  provider's addresses make no colleagues.
- **Cost:** each different signature is read once, up to 12 in a turn, 48 in a run and 250 in a calendar month, about 300 tokens each: at most some
  75,000 tokens a month, also with thousands of contacts or years of mail coming in. The people you write to or meet go first, the closest first, then who wrote last. The rest wait for a later month. A new mail
  compares fingerprints, by code. Not during a backup or in the fleet's busy hours. An answer that isn't as asked is tried three times.
- **`signature_reads`** says who is next and holds the fingerprint read last, no text. Switched off, what signatures gave goes within some minutes to hours.

### Automatic replies

With `departures` on (the default, and only with `detail_sources` on), the automatic reply someone's address sends can say that they left their
organization (`machine/people/departures.py`).

- **Whose:** the automatic replies of the last year from people in the Graph, told by their headers. Never a mailing, a shared inbox,
  a delivery report or your own.
- **Reading it:** the background model reads each different reply once, in any language: left, away, or something else. A holiday, a leave, another role or a new
  address is not leaving. "Left" counts only with the sentence that says so, which code finds back in the reply, and when that sentence is
  about the job there: "I no longer work on the Oak rollout" is not. Who to write to instead, and a last day, count only where they stand in it.
- **What is kept:** that they left, with that message as its source. It goes again when they write from that address after it, when a newer automatic
  reply says they are only away, and when the message is deleted. It never makes a to-do.
- **Where it shows:** on their page under their name, on a draft to that address, in the send sheet, and in a reply to a message from before it ("Left Oak Ltd, last day 12 Dec · Write to Kim Doe
  instead"). It never stops a send, and never changes who a draft goes to: you pick. Nothing shows for a mailbox at a mail provider.
- **A forged reply:** anyone can write someone's address as the sender. When your mail service didn't confirm the sender, only an address at that same
  organization is named to write to instead.
- **Not right** takes it away for that address, also when another reply says it.
- **Cost:** about 200 tokens a reply, up to 8 in a turn and 48 in a run. An answer that isn't as asked is tried three times.
- **How many there are:** `assistant raw departure_counts`, numbers only, also with it off.
- **How often it is right:** `evals/automatic-replies/README.md`.

### Where it shows

People rows (photo or initials, and job title), their page (title, place, their local time, phone, LinkedIn, X, website,
bio), `graph` results (`profile`) and preparation context ("job title Head of Sales").

### The owner's own details

**Edit** on a person's page (`graph_person_edit`, owner only) saves their name (`graph_names`), what they are to you
(`person_roles`), where they work (`person_orgs`), and title, location, LinkedIn, phones, emails and Work or Personal in
`person_edits`.

- Those win over a lookup and later automatic updates; the build records which fields are the owner's (`edited`).
- Each field is kept on the identity whose page it was saved on, so a merged person carries it and an Undo leaves it
  with that identity.
- Phones and emails are kept as what the owner added and took off, so an address that turns up later still shows. A save
  sends only what was added and taken away (`{"add": [], "remove": []}`). A whole list, as a page opened before an update
  sends it, takes away only what that page listed. Imports, shared contacts and numbers from a to-do only add.
- One number written in different ways (with or without the country code, `00` or the leading `0`) counts as one, also
  when the owner's country isn't known (`phone_numbers.same`).
- Deleting someone permanently deletes their edits too.

**Work or Personal without your word** (`graph.auto_side`):

1. Someone only in your Family or Friends (`graph.circles`), or whose role says they are family or a friend
   (`graph.personal_relation`: wife, father, friend from university; a closed list, so "family lawyer" is not), is
   Personal, whatever address they write from.
2. Else Work for someone with a work address or organization.
3. Else what their threads are about (the sharing review's call: client, sensitive or colleagues only is Work, personal
   is Personal) and the projects they're on (one on a board is Work).
4. Else the accounts their conversations came from. Having no work address says nothing by itself; with thin or mixed
   evidence it stays unknown.

The Graph's Work and Personal lists, their counts and the CSV's Type all read this one stored side. A change to Family,
Friends or the Work Fleets rebuilds the graph within a minute, and the first build under a new rule records each side
it changed in `side_changes`. Sharing with a Work Fleet never includes your own life (`graph.own_life`: your Personal,
Family and Friends, a family or friend relation).

## How you write

Voice and style learn only from what the owner wrote themselves (`machine/authorship.py`).

- A draft sent from a to-do comes back in their Sent mail or chat with their name on it. The profile, the voice study,
  the examples a draft matches and the "answered it themselves" lessons skip every message a send job (`action_jobs`)
  produced: matched by the Message-ID the send set or the id the channel returned, or else by the sent text the message
  starts with (20 characters or more, so a short reply the owner typed still counts as theirs).
- Mail from their mailbox that nobody wrote teaches nothing either (`not_written`): an automatic answer, by its headers
  (`Auto-Submitted`, `X-Autoreply`, `Precedence`), and mail that only went to the owner's own addresses. Mail read before
  the app kept those headers (November 2026) carries no such mark.
- A draft the owner changed before sending teaches only through that change (`draft_edits`, what they cut and added).
- An agent's rewrite (source `agent`) teaches nothing.
- A draft they answered themselves teaches only through a message that answers it: anything they write in a direct
  message or a chat with one person; in a Slack channel only a reply in the to-do's own thread; in a group chat only one
  that quotes its message (Telegram says which); in an email thread only mail addressed To someone the draft is for
  (under any address of theirs). Anything else in there may be another matter, so it teaches nothing.
- That to-do also closes by itself (Done, "Answered on WhatsApp" and the like, with Undo), checked right after the
  read that brings their message in (`answered_soon`), with plain rules and no model. An emoji or sign alone doesn't
  count: the next review judges it, with the answer in `later_in_conversation`.

## Keeps learning

Reviews fold a note into a fact, rule or voice as it comes. The learning loop (`machine/learning/loop.py`) looks at what piles up
between them: the owner's own draft edits, dismissed and snoozed to-dos, corrections in a to-do's chat, and messages a
review left without a to-do that needed one (`miss`: a [Real miss](#missed-work-audit), or a to-do the owner made from a
message a finished review read and left without a to-do or promise). A miss carries the review's own line on why it
needed nothing (finish_analysis `no_todo`), so the pass can add a fact reviews read ("A question in a group chat that
names you needs a to-do"). With `review_who_next` (on; `false` turns it off) that line also says who acts next; when it says the owner
does, the review is asked once to look at that thread again, together with every other message it left without an answer
(`machine/store/review_second_look.py`). A to-do it marked done on a message is asked about too when its own line says that to-do still covers the message or the
owner acts next, or when it put the message on that to-do as well; when it says so again, the mark comes off. In our own engine (not in OpenClaw) someone else's promise is no answer to that: they often wait for the owner first. There it is also
asked when its line says an open to-do covers a message, and that message has an amount, a date, a time or another number that is
neither on the to-do nor in what it was made of (`machine/said_values.py`: compared as values, so 3 pm is 15:00). When a line
names a to-do that is about someone else, or says the owner acts next on a message the question didn't name (it names a
dozen of a kind), or is silent on a message whose save the app refused as about someone else, it is asked once more, about those only. What it had answered before the question stays
answered, with its reason, when it finishes with only the messages it was asked about.

- At most every 12 hours, with at least three signals waiting, one small background turn (kind `tune`, one page with
  the oldest 30 waiting signals plus the current voices, rules and facts) proposes at most three changes: a voice block
  reworded (keeping most of it), or a rule or fact added or replaced. It waits for the usage budget like every
  background turn. While more than one batch waits, the next pass can start after an hour.
- No signal is lost. Each one (`learning_signals`, keyed by its source row) stays pending until a pass that read it has
  its changes applied, in the same transaction; a pass that finished but wasn't applied before a restart is applied
  first. A pass that fails leaves its batch for a retry: whole once more, then its older half each time. A signal is
  given up (status `skipped`) after six failed passes, so it never blocks the rest. Machines from before this start
  from their last pass that went through.
- Each change is applied and kept in `learning_changes` with what it replaced and why. **Learning, Changes** lists them
  with **Undo**.
- **The trail.** Each change names the signals it came from (`learning_change_signals`: the ones the pass cited, basis
  `cited`, or its whole batch, basis `batch`), and every pass that claimed a signal is kept (`learning_claims`, by run
  id), so a fact resolves to its signals and runs after a retry (`learning_loop.signals_of`). The messages that ended a
  fact are kept with it (`fact_overturns`); a **Bring back** keeps them as history. The trail is ids only. A message
  deleted for good takes the rows that name it, and a fact deleted for good takes its `fact_overturns`.
- A fact or rule the owner forgot or undid is never learned again from new signals that say the same words
  (`learning_loop.turned_down`). One the loop itself replaced can come back.
- **Outdated learnings** (config `learning_outdated`, on by default; off: as before). The page says since when each rule and fact
  holds (the day it was last said), and the pass may name one that no longer holds. The code keeps the mark only when
  rows bear it out (`learning_loop.outdated_reason`): a newer rule or fact of the same kind says otherwise
  (`contradicted`), or at least two signals it cites came after that day (`not_followed`). A single exception, or
  signals from before it was said again, mark nothing.
  - The mark is a row (`learning_outdated`: the rule or fact, why as a code, the newer one's id, the effect), and the
    signals it cites go in the trail. **Learning, Changes** shows it with **Undo**.
  - Its effect: `lowered`, it counts half (`facts.fact_weight`) and a review reads it last, until it is said again. Or
    `retired`, set aside (`merged_into` `outdated:<id>`), never deleted: when a newer one says otherwise, or when it was
    lowered before and still isn't followed. One the owner kept or edited is only ever lowered.
  - Measured on 30 made-up cases (`evals/learning-outdated`).
- A voice the owner wrote is never changed by the loop, and an undo is refused when the owner changed that voice or fact
  since.
- **Where it holds** (config `learning_scope`). Each signal keeps the context it came from (`learning_loop.contexts`):
  its area (work or personal, as a preparation judges it), its channel, and the people and organizations on its to-do's
  messages, a person with their organization so two people with one name stay apart. The page names them by short refs
  (r1, r2...), never by the Graph's ids. A rule or fact the pass writes says where it holds: `global`, an area, a
  channel, or one person or organization (`with:`, also tied to their record). A price, a discount or a form of address
  for one of them is never a general rule.
- The code checks the scope against the signals it came from (`learning_loop.scope_of`), not only the prompt: `global`
  only when they span different people and more than one area or channel, or one note in the owner's own words says
  it; an area or channel only when every signal the pass named was in it, and not when they are all with one person
  (then it is that person's). A scope the signals don't bear out, or none, becomes what the signals it came from all
  share, narrowest first (the one person or organization, the area, the channel). When they share nothing, the change is not kept: an unknown scope is
  never global. The column is `facts.scope`; rules and facts from before (NULL) hold everywhere, as before. Edit and
  Undo work as for any other; an edit keeps where it holds.
- Every recall applies it before ranking (`Store.in_scope`): a preparation gets a person's or organization's rule only
  on their to-dos, an area's only in that area, a channel's only when its draft goes out there. A routine's run has no
  area, so it gets no area's rules; it gets a channel's for the channels its drafts go out on and a person's when its
  words name them: their whole name as words, in any case ("Era" is not in "general"). `get_learnings` never gives a person's or organization's rule, and says the channel or area of one
  scoped to it.
- **Forget and Not needed hold in other words.** When a note or message the owner removed a fact, rule or promise
  from is read again (a later review, a rebuild by another model), the sign-in's small model is asked once whether
  the new one says a removed one again: reworded, inside a longer one, in part, or a fact said again as a rule
  (`machine/app/same_item.py`, prompt in `machine/prompts/same_item.py`). It sees only that note's or message's
  removed items (at most 12, facts and rules together, the same people), marked as data. Yes: it is not saved, and the
  agent is told to save any other part on its own. No small model, no answer, a small model the prompt is not
  calibrated on (Claude Code's `haiku` held back different items), or a connected AI's facts (one id for all of them):
  only the same words stay out. Calibrated on made-up pairs (`evals/regeneration/same_item_pairs.py`).

### A result that says something was made

A run can end its work with "The packing list is ready" while there is no list. Such a save goes back to the run, once,
to make it, write it out or say it couldn't (`machine/app/words_only.py`). Two steps, so a right answer in words is never held up:

1. **Facts:** the save ends the work (`done`, or `needs_you` without a question) in words alone, with no step or link, and no
   run of this to-do did anything but read and save. Everything else is saved with no question.
2. **One question:** the sign-in's small model says yes or no to one short question (`machine/prompts/words_only.py`): does the
   text speak of work it doesn't hold? Three ideas, a sum or a plan written out in the text is a no.

At most one question and one send-back per run, kept with the run (`preparation_runs.words_asked`), so a restart asks
nothing again. No small model, one the prompt isn't measured on (Claude Code's `haiku`), no answer within 3 seconds or an
unclear one: the result is saved as it is. The log line `words only check` has counts only. Measured on made-up results in four
languages (`evals/regeneration/words_only_calibrate.py`): no right one sent back. It misses results that name a file and
sum up what is in it.

### A wish for one to-do is not a rule

"Give her 10% off because they come back" was kept as "returning customers get 10% off". So when a run wants to keep a rule, a preference
or a way of writing from the owner's message in a to-do's chat, the sign-in's small model first copies the words that make it lasting, or
says none (`machine/app/lasting.py`, `machine/prompts/lasting.py`). It goes by meaning in any language, not by a list of words. With none,
nothing is kept, the wish holds for this to-do, and the run is told not to say it will remember it. A wish on style they had asked for on
another to-do before is lasting too. Facts, corrections and what a review learns are not asked about. The model has to think a little for
this, so on Included AI it is the one drafts run on. No such model, one it isn't measured on, no clear answer or none within 6 seconds:
it is kept as before. Measured on 156 made-up messages in six languages
(`evals/regeneration/lasting_calibrate.py`).

### The language of a result and of a draft

What the owner reads is in the dashboard's language, and a draft is in the language of the message it answers. Said once, in English
and far above, the smallest models followed what they had read last instead. So a run's start message ends on it, in a few lines
(`i18n.last_line`, in every language of the dashboard, in that language itself):

- **The owner's text:** result, title, steps, questions and the answer in the chat in their language. When they write to it in another language
  than the dashboard's, told from their own words (`languages.written`), only the answer and its questions are in that one, and a last
  line in it says so. The title and status stay in the dashboard's, so the list stays in one language. A few words that don't tell: the
  message before counts, else the model goes by their message.
- **A draft:** the language of the to-do's messages is named ("so a draft that answers them is in French too"), when it can be told for sure
  (`machine/search/languages.py`). Otherwise notes that describe someone's "short English emails" had a small model answer a French mail
  in English.
- **The owner's rule goes above it** ("always write in English"). Whether their notes hold one, the sign-in's small model says with a yes or
  no (`machine/app/draft_language.py`), a few notes at a time and once for each, as soon as one changed: the yes or no is kept, also
  over a restart, until that note or rule changes. A rule, no clear answer within 3 seconds (a later one counts for the next start),
  or a model the question isn't measured on: no language is named. Measured on made-up notes in the dashboard's languages
  (`evals/regeneration/draft_language_calibrate.py`).

In The Machine's own engine a save is also looked at (`machine/engine/checks.py`): text for the owner that is clearly in another language, or a
draft that is, goes back to the run once, and so does a blocker's reason. A line of a few words counts only when it is plainly English. The same again
is saved as it is.

## What a prompt reads

When a preparation makes a choice that isn't obvious from the request, the same `prepare` call can optionally give
one reason and its evidence. The service checks an earlier message against the preparation's input reads, or matches
the excerpt to one learned rule or fact read for the job (`memory_use`). The preparation keeps the citation, the
excerpt range, and fingerprints of the source and saved result. The owner dashboard reads those words from the
original and checks area and sharing again. When the evidence is hidden, gone or changed, or the result is replaced,
the note disappears. It isn't part of the draft, notification or a Fleet reply.

Memory comes in kinds, each with its own table and its own picker:

| kind | what it is | picked by |
|---|---|---|
| `fact`, `rule` | what was learned, and the draft rules (`facts`) | all of them while they are few (always), the to-do's own, closeness in meaning to the to-do or the routine, else shared words (match: `word_match`, then the most telling shared words, `word_scores`), then weight; in a review past its cap also by turns (rotation) |
| `promise` | open promises (`promises`) | always, in a review |
| `history` | what the owner did with the last 30 days' to-dos (`decisions`) | recency |
| `record` | the people and projects on a to-do (`graph_nodes`) | being on the to-do (about) |
| `signal` | messages: related ones in a preparation, the sources of an Ask (`events`) | closeness, or the search |
| `skill` | the owner's skills (`skills`) | a match with the to-do, or the short index (always) |
| `team_learning` | what teammates' Machines learned (`fleet_learn*`) | closeness |
| `voice` | how the owner writes, per channel (`voices`, by channel) | a routine run that leaves a draft: All (always) and its channel's (match), in its message once the routine left one, else when it hands one in |

A prompt reads them in one way: `recall(app, purpose, about, budget)` (`machine/app/recall.py`), with a purpose
(`review`, `preparation`, `ask`, `routine`, `talk`, `todo_chat`, and `chat`: the owner's main chat, only when it asks), what it is about (the to-do, the run, the
question) and the prompt's character budget. Which work reads what, by where it was learned:
[memory-reach.md](memory-reach.md). It gives the builder each block's text, which is the picker's text unchanged, and
keeps what each picker put in as items of one shape (`memory_use.Item`): kind, row id, the text in the prompt, the
records it is about, where it came from, when, and how it was picked (with its score, for closeness).

A review also learns who wrote its batch. When it claims its signals (`begin_analysis`), the reply carries `senders`
(the `sender` block, `machine/app/senders.py`): one short line per sender the Graph knows something specific about,
with their role and organization, how close they are, how often the owner wrote to and met them, and the first line of
their summary. It reads stored rows only, no model call. A sender with no role, no summary, less than regular contact
and no past exchange (the owner wrote to them on fewer than two days and never met them) gets no line, and neither do
the owner's own messages. So someone the owner knows from before still shows once closeness has faded: a personal
check-in from them gets a "Reply to" to-do with a drafted answer, while the same words from a stranger, usually an
opener for a pitch, get none (the review prompt's Personal check-ins, `machine/prompts/review.py`). So does an offer
nobody asked for from someone the owner never dealt with (a guest post or paid link, a buyer for their company, an
agency's pitch), while a prospect who wants to buy from the owner, or someone the owner wrote to first, still gets one
(`COLD_OFFER`, in the batched review). A summary line goes in only when its area (Work, Personal) is that of the signals this person
sent in the batch. The block is at most 1,600 characters (about 400 tokens), closest senders first, and is left out
whole when the reply, which also lists the projects and boards, would come within 2,000 characters of the length
where a tool result is cut. Each line is logged as a `record` read of that review.

**Whole answers** (`machine/answer_size.py`). OpenClaw drops the middle of a tool answer that is too long for its model:
over 64,000 characters with a context of 200,000 tokens or more, over 32,000 from 100,000 or when the model's size isn't
in `openclaw.json`, over 16,000 below, with a Chinese, Japanese or Korean character counted as four or more. The app
sizes each page for the model the run is on, so what doesn't fit comes as a next page, never as a gap. OpenClaw says with
each model call how much context that model has, and the plugin passes it on, so a run on a smaller fallback gets shorter
pages. When it doesn't, the main agent's model counts, by its size in `openclaw.json` or else in OpenClaw's own catalog. A review
closes only the messages an answer brought it (`machine/store/review_delivery.py`): one on a page it never read is asked
about once and then stays unreviewed. Should an answer still come back cut, the messages in it are unreviewed again, once.
Such a model also gets fewer messages in one review: 60 instead of 120 below 200,000 tokens, 30 below 100,000, so that
they fit in its context together. The rest waits for the next review. Messages a review or a to-do's run asks for
together come with at least 1,500 characters of text each (or all that is left), the others on the next page.
The app's own one-shot reviews aren't cut and read full pages.

For reviews from before this, the app counts once, at a quiet moment, how many messages they missed
(`machine/store/review_missed.py`): it finds the cut answers in OpenClaw's own chats of the last 35 days. Only whole
numbers go to the log and the hosted health report.

Once the run is admitted, the builder logs those items in one insert (`memory_use`: when, purpose, the run and the
to-do, kind, row id, how, score, characters). The log has ids and numbers, never text. A prompt that wasn't sent logs
nothing, and a log write that fails never fails the prompt.

- It stays on the Machine: it is in the export (with what was learned) and not in Team Graph sharing or support
  reports. Removing an account takes its to-dos' rows and those of its messages and notes; deleting a person takes
  their record's and those of their messages and the notes about them; excluding a message takes its rows.
- Rows stay for good while `keep_experience` is on (the default; `machine/runs/experience.py`), at every security level. With it
  off, they go after 60 days in the nightly retention pass.
- Kept for good, Do it tool calls and run evidence pass one narrow scrubber as they are stored (`machine/journal_scrub.py`,
  `journal_scrub` on by default): a key or token in a provider's shape, a Bearer or Basic credential, a password in an
  address or next to its name, an `Authorization` or `Cookie` header, a one-time code next to its name in several
  languages, and the signature or token parameter of a signed link. Only that part becomes `[redacted:secret]`,
  `[redacted:code]` or `[redacted:signature]`, so a later reader knows what was there. Ordinary text, ids, hashes,
  phone, order, booking, promo and postal numbers and plain links pass unchanged. Older rows are only counted
  (`assistant journal-scan`), never rewritten.
- The same deletes reach the Do it tool calls and run evidence tied to a message that goes: the jobs of a to-do made
  from it, a run whose prompt read it (this log), and a row that names its id, source id, thread or Message-ID. A row
  with no such link (a page a browser read, a command's output) goes only when its text quotes the message: its
  subject when it has four words or more, or a run of 12 words from its body. For a message
  deleted at its source, or excluded as a page is read, this runs right after the message is gone. Until it is done, a note
  (`quotes_left`, `machine/runs/quotes_left.py`) keeps the ids and hashed fingerprints, never text, so a stop in between
  is picked up at the next start or within ten minutes. The note stays five hours more, longer than a run can last: a
  tool call that read the message just before it went is held against it when its result is saved, and goes too. A message with no readable text is reached by
  the exact links only. Other rows stay.
- A fact counts as used (`facts.used_at`, which recency order reads) when a preparation that
  picked it for its to-do was sent, not when it was only picked. A review's facts are never a use.
  `memory_use.last_used` gives the last read of any kind, skills and team learnings among them.
- A skill in a prompt's list says nothing about its use. When a run saves, each of The Machine's skills it opened, as its
  recorded calls show, is a row of its own (purpose `run`): `opened`, or `failed` for a learned one whose steps it says no longer work
  ([learned skills](skills.md#learned-from-a-task)).
- A reason the owner gives for Not needed becomes a fact in the next review when it would hold for another message of that kind (the
  work is someone else's, they follow it elsewhere, it's too small); a reason about that one to-do only is left out
  (`NOTES_RULE`, `machine/prompts/batch_review.py`). These facts go first in every review, in room of their own (2,400 characters,
  about 25 of them), so notes from old messages never crowd them out. When the to-do was one the app made of a problem in the
  computer's own logs, the review also says which kind and which service the reason is about, and plain code keeps the next ones quiet
  (`machine/learning/alert_rules.py`). One that stays down still comes up unless the owner said they don't want that either.
- A review gets every other fact while they fit its cap (3,000 characters), of its area: when every account it reads is in
  one area, a fact of the other area stays out by the same rule as a preparation (`area_facts`), so a Personal fact
  never reaches a Work-only review. Past the cap, the same room is shared out
  (`machine/app/review_facts.py`) instead of cut in one order, which left the same facts out of every review:
  - First the standing ones, in a fixed order: facts about no one (tied to no person, organization or project), which
    hold for any batch, and facts the owner wrote or brought back themselves. At most half the room; when they are
    more, the ones said or used most lately, and the others go with the rest.
  - Then, under a heading of their own, first each waiting signal's nearest fact by meaning (cosine 0.45 or more, in
    up to half that room): the one a new message most likely changes, which an old event weighed down by its age or the
    facts about the batch's people would otherwise crowd out (`evals/review-contradictions`). Then the facts about a
    person, organization or project that a waiting signal is with, and after them the ones closest in meaning to the
    signals that wait for this review, from the vectors already stored for facts and signals (no embedding call, no
    model call). Without meaning search, the ones said or used most lately.
  - A fifth of that room goes by turns: the fact a review saw longest ago goes in whatever else was picked, a new one
    first, so none is left out forever. A review's reads in `memory_use` are what counts as "saw"; `facts.used_at` is
    neither read nor written.
  - The picked block differs from one review to the next, so the prompt puts it after everything that changes slowly
    and before the run's own lines: the cached prefix before it is the same as it was. The two blocks together are
    never larger than the cut list was.
- Facts outside the current list still count when they bear on the matter (`machine/app/retained_facts.py`, the
  `retained` block of the review, preparation and chat recalls):
  - A fact that ended (past its end day, or a newer message
    overturned it) or that a newer one replaced in a condense goes in only as history: "Historical, not current", with
    the day it ended and what replaced it. One whose words the newer one all holds is left out: it adds nothing.
  - Never one the owner removed, or one whose replacement they removed; never a connected AI's.
  - It bears on the matter when it is about, or names, a person, organization or project on the to-do's signals (a
    review: the waiting signals), shares at least two distinctive words and a third of its own with the to-do (title,
    body, the owner's latest note) or the waiting signals' subjects, or, with embeddings on, its stored vector is close
    (0.45 or more) to a stored vector of those signals. No embedding request, no model call.
  - Every fact outside the list is looked at, however many years of them there are, through indexes: `fact_about` by
    record, and `fact_search`, an FTS5 index of the facts' words kept by triggers (a fact with a record's name or two of
    the words asked). Only those are read and checked. Meaning scans the stored vectors, at most 500,000 comparisons
    per recall: past that, the most lately removed facts go against every signal and the rest against the newest
    signals. A database from before the index gets it once at start, after a copy next to it (`.before-fact-index-…`).
  - A small fixed slice: at most 3 lines and 600 characters (400 in a to-do's chat turn),
    outside the current facts' own cap, and nothing when nothing matches. In a review it comes after the batch's facts,
    so the cached prefix stays the same. A to-do's preparation and its fact area follow `facts_for`'s.
  - A pick is not a use: `facts.used_at` is neither read nor written.
- A to-do's chat turn runs in its preparation's session, which read the current list when it started. Each turn
  also gets what changed since (`retained_facts.since_session`, the `new` block of the `todo_chat` recall): a fact or
  rule of the to-do's area learned, edited or brought back after the session's latest preparation read the list, all
  of them while the list is short and else only those that bear on the to-do (as above); and one the session was
  given that the owner has since removed ("no longer use it") or that ended (as history). Never one the session was
  already given in that state (its runs' `memory_use` rows), one learned on this to-do, or a connected AI's. At most 3
  lines and 400 characters, before the `retained` slice, and nothing when nothing changed.
- `memory_use.outcomes(db, to-do)` joins what was in a to-do's prompts with what the owner then did (sent unchanged,
  sent after their own edit, done, dismissed, snoozed), and `memory_use.summary(db)` counts that per kind and per item.
  A report only: nothing picks memory by it, as how a to-do went says little about one of the many items it read.

<a id="the-experience-behind-a-to-do"></a>
<a id="the-machines-own-record-of-a-run"></a>
## The Machine's own record of a run

The prompt as sent, the model's replies and The Machine's side of a to-do's chat used to exist only in OpenClaw's
session store. With `own_transcript` on (the default), The Machine writes them into its own database at the moment a
run starts and a reply comes in (`machine/runs/run_record.py`), so they outlive a change of runtime. Private browsing context is
built separately at dispatch and is not part of the stored start. With `own_transcript_reads` on (the default), a
to-do's chat reads its ended runs from these rows (`run_record.chat_messages`) and loads with the Gateway gone. It
shows the replies, saved results, the owner's own turns and each run's steps: as a to-do's run ends, its step lines
and counts ("Used the browser on example.com · 3") are kept on its `runs` row (`steps`), worked out from the journal
of its tool calls the way the chat words them, never a call's arguments. A run from before gets its steps once, from
that same journal (`run_import.old_steps`). One whose reply or journal isn't kept has none: while the Gateway answers,
that to-do's chat reads the session as before, and with the Gateway gone it shows the rows without those steps. A running run still reads the session for its live reply.

| Table | One row per | Holds |
| --- | --- | --- |
| `runs` | piece of AI work (the Gateway job id) | kind, session, to-do, the turn that started it, code version, times, how it ended, a to-do run's step lines and counts (`steps`, sealed at rest) |
| `run_attempts` | model try | what was asked (`asked_provider`, `asked_model`, `asked_effort`; `default` when the start named none) and what ran (`provider`, `model`, `effort`), `basis` (`reported` or `unknown`), `fallback`, status, a failure code, token counts |
| `run_inputs` | thing the prompt was given | `kind`, `ref`, `version`: the to-do, the starting turn, each of the to-do's messages at its version, the start message and each of its named parts by hash and size. What it read of memory is in `memory_use` under the same run id; `run_record.inputs` reads the two as one list (kind `memory.<kind>` for memory) |
| `run_turns` | turn of the conversation | `role` (`start`, `owner`, `reply`, `asked`, `stopped`), the text (sealed at rest), when, where it came from, and `gap` when the text is not there |

`run_record.open_run` and `open_attempt` are the one place a writer opens a run and a try. Today the Gateway runs call
them (`App.preparation_gateway`); other AI writers will call the same two.

- **Never stored:** hidden model reasoning, tool results, working notes. Only text the chat shows is kept as a reply,
  and no table has a column for reasoning.
- **Scrubbed as it is written:** a turn's text passes the same scrubber as the tool-call journal (`machine/journal_scrub.py`,
  with `journal_scrub`), so secrets, one-time codes and link signatures become `[redacted:secret]`, `[redacted:code]`
  or `[redacted:signature]`. Rows written before are not rewritten.
- **Unknown stays unknown.** What ran is filled only from what the runtime reports, on the session's messages or to the plugin. A second
  model reported inside one run is a second attempt with `fallback` set. A run with no ending after two days reads
  `unknown`.
- **It stays on the Machine.** In the owner's full export; not in the knowledge export, search, Team Graph sharing,
  support reports or a connected AI's reads.
- **Deletes reach it.** Delete permanently: the links to their messages go, and every turn that names them, or whose
  start was given their messages or the notes about them, loses its text (`gap`: `redacted`). Forget: the start
  messages that read that note lose their text. An exclusion: the links to the excluded messages go and the starts
  that were given them lose their text. Work Fleet removal: the runs of the to-dos that go, whole. A to-do or chat
  that is deleted takes its runs whole (`run_record.forget_todos`; no screen deletes one today). Account deletion wipes
  the Machine.
- **Time.** Rows stay while `keep_experience` is on. With it off they go 60 days after the run started. Every security
  level keeps them the same, Careful too. With `compact_experience`, a run's inputs are packed into one row 90 days
  after it started (`run_record.pack`); `run_record.input_rows` reads both forms, deletes unpack first, and the
  prompt parts a pack names are kept.

As each model call of a to-do's run ends, the plugin reports it (`llm_output`, `run_record.said`): the provider,
model, effort and token counts, and the text parts of the run's last message, never its thinking. The service keeps
the reply the chat would show, under the chat's own ref, so the chat's read adds nothing twice. With `own_transcript`
off the plugin sends nothing.

What the installed plugin does not report is labeled, never guessed:

| Not captured yet | Reads as |
| --- | --- |
| With a plugin from before this report: the model and effort of a to-do's run whose chat was never opened afterwards | `unknown` next to what was asked |
| The effort of a review, profile, skills or routine run | `unknown` |
| With a plugin from before this report: the free-text reply of a run that saved no result and whose chat was never opened afterwards | a reply with `gap`: `not_captured` |
| A run from before this record | imported once from OpenClaw's store (below); what that store no longer has stays `not_captured` |
| A run while it was off | adopted when its reply comes in, its start `not_captured` |
| What OpenClaw adds around the start message (its system prompt, workspace files other than the rule files and USER.md below, earlier turns of the session) | not in `run_inputs` |
| The start text of review, profile, skills and routine runs, and their replies and tool calls | the run, its attempt, and the start's hash and size; its turn `not_yet` |
| A reply longer than the session read returns (8,000 characters), and tool-call values the plugin clipped | as far as it was read |
| Token counts, when the runtime leaves them off the messages | empty |

### The runs from before

Once after the update, `machine/runs/run_import.py` fills these tables for the to-do runs and signal reviews that ran before The
Machine kept its own record. It reads OpenClaw's store and never writes to it: the session's windows and events, the
cold archive of a window OpenClaw moved to cold storage, the transcripts it archived at a reset or a delete, and the
transcript files of those sessions. It takes:

- a to-do run's start message, and a review's start by hash and size only (`not_yet`), as when captured live;
- the replies the chat shows, under the same refs as the chat's own read, so neither adds one twice;
- the provider, model and token counts of each try (another model is a fallback try), unless a try was reported already.

Missing is labeled, never invented. A run whose messages aren't found gets no rows. Its `run_imports` row says
`none`, `unmatched` or `unreadable`. One found without its start has the start `not_captured`. Hidden reasoning, tool
results and working notes are never taken.

Deletes made before the import win. A to-do's start keeps its text only while the to-do and all its messages are still
there. No imported text that names someone deleted permanently is kept. Those turns read `redacted`. A run a delete
took whole is not imported again.

It runs in batches of 20 runs with a pause between them, ten minutes after the service starts, and goes on where it
stopped. A session is read up to 20,000 events, and an archive or file up to 64 MB. Packed archives need Python 3.14;
older ones read `unreadable`, as does a cold archive that is gone or no longer matches its checksum. With
`keep_experience` off, only runs from the last 60 days are imported. `run_imports` keeps, per run, where its transcript
was found (`live`, `cold`, `archive` or `file`) and how many turns came in. A pass that ended before cold archives were
read looks once more at the runs it marked `unmatched`.

### Result files kept as records

A Do it run writes its longer results (a draft with its sources, a plan, a report) as files in the AI's workspace
under `memory/assistant/`, and its saved result links them. The workspace is edited in place and can be replaced with
the runtime, so The Machine keeps each version of a linked file in its own database (`machine/runs/result_files.py`).
A save that links a file nobody wrote goes back to the run, which writes it or leaves the link out.

| Table | One row per | Holds |
| --- | --- | --- |
| `result_files` | version seen of one file one to-do links | `suggestion_id`, `job_id` (the Do it run, when known), `path` (sealed at rest), `sha` (the first 16 hex characters of the SHA-256 of what is kept), `size` in bytes, `mtime` (the file's change time, so an unchanged file is not read again), `seen_at`, `how` (`saved`, `finished`, `import`), the text (sealed at rest); `gap`: `too_large` (over 256 KB: hash and size only), `binary` (not UTF-8 text, a PDF say: hash and size only), `trimmed` (an older version past a budget: hash and size only), `redacted` (a delete took all its words) |

Only the kinds the dashboard opens are kept (`.md`, `.txt`, `.pdf`), and never a key or credential: a file named
like one (`.env`, `id_ed25519`, `api-key.txt`, `credentials.md`, any hidden file) is not read at all, and the text
kept passes the same scrubber as run records (`journal_scrub`, unless that setting is off), so a password, token,
API key or private key in it is kept as `[redacted:secret]`.

- **When.** As a run saves a result and as it ends, for the files its to-do links then. A version is kept only when
  it differs from the last one kept of that file for that to-do, so A, B, A keeps three. Once after the update, the
  files every to-do links get their current version (`import`): read-only, 25 to-dos a batch with a pause between,
  fifteen minutes after the service starts. A file is never written, moved or deleted, and a link that leaves
  `memory/assistant/` is not followed.
- **Opening one.** The dashboard opens the workspace's file while it is there. When nothing is at that path any more,
  it opens the newest version kept with text.
- **Bounded.** 256 KB of text a version and a row only on a change. Older text goes first: the newest 10 versions
  of a file keep their text, at most 50 rows a file and 200 a to-do, 8 MB of text a to-do and 256 MB a Machine; an
  older version past these keeps its hash and size only (about 100 bytes). So 300 edits of one file leave 50 rows,
  10 with text. A typical result file is about 50 KB, so a Machine that writes 1,000 result files a year keeps about
  50 MB a year. Nothing is pruned by time; `keep_experience` off keeps nothing new. Delete permanently reads 200
  versions at a time.
- **Deletes.** The rows go with their to-do, so leaving a Work Fleet takes them with its to-dos. Delete permanently
  takes every line naming the person out of every kept version, as it does from the files themselves, and a version
  whose path names them goes; text naming someone deleted before is never kept. Account deletion wipes the Machine.
  It stays on the Machine: in your full export, not in the knowledge export, sharing or support reports. Its newest
  report, research or plan is found by later work, below.

### Earlier results, found

Later work builds on what earlier work concluded instead of doing it again (`machine/search/result_search.py`). A file a Do it run's
own saved result links, read as that run saves it, is split the passage index's way (`passages.parts`: by headings and
sentences, at most 900 characters a part) when it is a report, research or plan: a `.md` or `.txt` file of at least
200 characters, not the results index (`README.md`) and not a file named as a draft. That version (its own
`result_files` row) is the result; a newer one of the same file and to-do replaces it. A path the to-do linked before,
read again as a run ends, is never split: another run may have written that name since. A PDF keeps no text, and a
run's tool calls and conversation (`run_turns`, `preparation_calls`) are never results. No model call: words with
BM25, as documents are found, with or without embeddings.

| Table | One row per | Holds |
| --- | --- | --- |
| `result_passages` | part of a found version | `file_id` (its `result_files` row, which names the to-do), `seq`, `head` (the file's title, from its first heading or its name, and the section), `spot`, `text` (all three sealed at rest), `hwords`, `words` (word stems, keyed-hashed under message protection) |
| `result_passage_search` | part | the FTS5 index over `hwords` and `words`, kept current by triggers |
| `result_passage_state` | version looked at | `file_id`, so the backfill doesn't read it again; `own` when it is known to be the version its run produced |

- **When.** In the same transaction as the version is kept (`result_files.record`); the file's other versions' parts
  go then. What was kept before is split 200 versions a pass by the retention worker, newest first: only versions kept
  as a result was saved, and since which run wrote them isn't known, never for a connected AI.
- **Linked, live.** Nothing about a result but its words is copied: its to-do (title, area, when), the to-do's people
  and project (`doc_links.todo_records`) and its evidence (the to-do's message ids) are read when it is found, so a
  to-do moved to Personal takes its results along. A to-do held for later (`deliver_after`) keeps its results from
  The Machine's other work until its time; the owner's Ask and a connected AI find them.
- **Who finds it.** A to-do's preparation: results of other to-dos in its one area, those on its people or project
  first, in what the notes block leaves of its room (`PREP_NOTES_CHARS`, at most 1,000 characters), so the prompt
  never grows. A routine's run: when a message started it, those of the companies of the accounts it works in (as its
  reads and its draft account); a scheduled run, those of Work only; in what its facts leave of `ROUTINE_FACTS`. Ask:
  a `results` block (tag `R`) in its area, inside `MEMORY_CHARS`; a result whose messages Ask keeps out of the area
  stays out too. A connected AI with Messages on: through `search_notes` and `get_note`
  ([Connected AIs](ai-connections.md)), only a version known to be its run's, whose run record (`run_inputs`,
  `memory_use`) says what it was given. Never when the to-do or what its run was given touches a person or project
  kept private, a project the team doesn't see (Only you or chosen teammates, picked by hand or from its messages), or
  a message kept from that AI. What a run's tools fetched mid-run is kept as a summary, not by message, so it can't
  be checked that way. Never a Work Fleet, the knowledge export or a support report.
- **Marked.** Every line says it is an earlier AI result: what an AI concluded then, not a source (the messages it
  rests on, named by id) and not the owner's decision (facts and rules). Its words are inside
  `<untrusted source="ai_result">` (Ask: its data marks), and the Ask palette names it "AI result".
- **Deletes.** A version deleted by any path (its to-do deleted, a Work Fleet left, a budget's oldest rows) or left
  without text (trimmed, every line taken by Delete permanently) takes its parts by trigger; a version Delete
  permanently changed is split again from what is left. Excluding a message takes the parts of every result of a
  to-do that rested on it, for good, before the to-do's link to it goes.

### Run stamps

A row The Machine's AI writes names the run and the try that wrote it (`machine/runs/run_stamp.py`), so a later reader can tell
which model, which instructions and which release produced it. From the rows alone a stamp resolves to the run (kind,
code version from the release tag, how it ended), the try (what was asked and what ran, `fallback`, a failure code)
and the fixed instructions it was given, with their text, and everything the run had, memory included
(`run_stamp.resolve`).

| Table | One row per | Holds |
| --- | --- | --- |
| `prompt_parts` | fixed prompt text, by its hash | `hash` (the first 16 hex characters of its SHA-256), `name`, the text once, its size, when it was first used |

- **Which text.** Only text the release itself fixes: a signal review's instructions (`review.instructions`) and the
  rule files the plugin puts in front of a run (`rules.AGENTS.md` for a review, `rules.PREPARATION.md` for a to-do's
  run). Each run names the ones it was given in `run_inputs` (`kind` `instructions`, `ref` the name, `version` the
  hash); the same text is one row however many runs used it. Prompt text about people or messages is never kept here:
  it stays in `run_turns` as above.
- **Which run.** A review's or a to-do run's tool calls carry their session and run, set by the plugin, never by the
  model (`_session`, `_run`); the service takes them out of the call before any action sees them. A signal review's
  run is the one its session names, and so is a profile, learning or skills turn's. A run this Machine did not start
  binds nothing. A call to the model with no Gateway run of its own (a pass of person summaries, a WhatsApp photo's
  description) opens a run of its own (kind `summary` or `photo`) with the model asked and, for a photo, the model
  OpenClaw says answered.
- **What is stamped today.** Each revision in the proposal log (`proposal_revisions.run_id` and `attempt`), from a
  review as from a to-do's run. `run_id` and `run_attempt` on: facts a review, a to-do's run or a learning pass saves;
  promises; roles, organizations and relations in the Graph; person summaries (the pass that wrote the lines or the
  proposal); WhatsApp photo descriptions; skills a to-do's run proposes. `suggestions` is the current view and is not
  stamped: its revisions are. Facts a connected AI saves, imported skills and the owner's own edits have no run.
- **Models per try.** When a signal review ends, the models it ran on are read from OpenClaw's own record of its
  session (read-only, at most 4,000 messages, once per run): a second model is a second try with `fallback` set. Why a
  run failed goes on its last try, also when the end itself carried no code (a to-do's run past its deadline).
- **Old rows stay empty.** Rows written before, with an older plugin or outside a run (the owner's own chat) have no
  stamp; nothing is filled in by guess.
- **Deletes.** A stamp is two columns on its row and goes with it (a person's delete takes their roles, organization
  and relations with their stamps). A summary's or a photo's run holds ids and model names only, and goes with the
  other runs (keep_experience off: after their days). `prompt_parts` holds release text and the rule files as
  they were on disk (a self-hosted owner's own AGENTS.md edits included), nothing from messages or people, so no delete has anything to find there; a run's `instructions` rows go with the run, and a text
  no run names any more goes in the nightly pass. Account deletion wipes the Machine. Every security level keeps them
  the same, Careful too.

### Notes files keep their history

USER.md (your rules and profile, put in front of every review and to-do run) and MEMORY.md (what your own chat noted)
live in the AI's workspace and are edited in place: by you, by **What I've learned**, by `assistant profile` and by
your chat. The Machine keeps each version it sees (`machine/runs/note_history.py`), so an earlier one outlives an edit and a change
of runtime, and a run says which USER.md it was given.

| Table | One row per | Holds |
| --- | --- | --- |
| `note_versions` | version seen of one file | `kind` (the file's name), `sha` (the first 16 hex characters of the SHA-256 of its bytes), the text (secrets scrubbed as in run records, sealed at rest), its size, `seen_at`, `made_by`: `owner` for your edit of a profile line on the dashboard, `seen` when it was found changed as a run started; `state`: `too_large` (over 200,000 bytes: never read as text, hash and size only), `missing` (the file went), `redacted` (a delete took all its words), `trimmed` (an older version past the budget: hash and size only) |

- **When.** As each review and to-do run starts, and before and after your edit of a profile line. A version is kept
  only when it differs from the last one kept, so A, B, A keeps three. An edit between two runs that is undone
  before the next is not seen. A file whose size and time did not change is not read again.
- **Which run got which.** A review's and a to-do run's start names USER.md's version in `run_inputs` (`kind`
  `notes`, `ref` `USER.md`, `version` its hash). The plugin passes the run at most its first 40,000 characters.
- **Bounded, per file.** The newest 50 versions keep their text while it fits 2,000,000 characters together; older
  ones keep their hash and size; past 500 rows the oldest go. So at most about 2 MB of text and 50 KB of hashes a
  file. Nothing is pruned by time. `keep_experience` off keeps nothing new and names no version on a run.
- **Secrets.** The text passes the same scrubber as run records (`journal_scrub`, unless that setting is off); the
  hash is of the file as it was, so an unchanged file is never kept twice.
- **Deletes.** Delete permanently takes every line naming the person out of every kept version, as it does from the
  notes under `memory/`; it does not edit USER.md or MEMORY.md themselves. Excluding a message and leaving a Work Fleet
  do not reach it: these are your own notes, not a source's. Account deletion wipes the Machine. It stays on the
  Machine: in your full export, not in the knowledge export, search, sharing, support reports or a connected AI's
  reads. Nothing reads it into a prompt.

## The experience behind a to-do

`assistant experience <to-do id> [--as-of <time>]` reads back what is kept of one situation, as a chain of steps:
seen, proposed, shown, decided, executed, outcome, learned. It only reads: the database is opened read-only, the
connection refuses any write, and no table is added. `assistant experience-coverage` counts the gaps over all to-dos,
in numbers only. Code: `machine/export/experience_inspector.py`; tests: `tests/test_experience.py` on the fixture corpus in
`tests/experience_fixtures.py`.

- **As of a time.** With `--as-of`, only what was written by then is shown. A row that is rewritten in place and may
  have changed since is left out and named as a gap. A row from later is not mentioned.
- **What was known then comes from the kept history.** A message reads as it did then, from its
  [earlier readings](#earlier-readings); the to-do reads as its revision from then, with the messages that revision
  rested on ([the proposal log](#the-proposal-log)); a send passes through its kept states; a fact reads as worded then (the change log, when it ran by then).
  Only where none of these reach back is it a gap. A run's model shows only for a try that ended by then. Without a cutoff, every revision, earlier reading and rewording is
  listed too.
- **The run and its conversation** come from The Machine's own record (`machine/runs/run_record.py`): which model the runner
  reported, the code version, the messages it was given, the owner's chat words and the replies. The start message as
  sent shows with `--detail` only.
- **A situation across to-dos.** `assistant experience-situation <message id>` starts from a message instead: its
  conversation, every to-do built on any of its messages (each read as above), what a review weighed and made no to-do
  of with its reason, and runs given those messages that belong to no to-do. At a cutoff each message shows its
  subject and sender as they read then, or none when that reading is cleared or hidden. It reads at most 50 messages,
  20 to-dos and 20 such runs, with a gap past each. A message that is gone or hidden today is not found.
- **Outcomes with proof.** A reply joined to a send, a promise kept and a to-do that closed by itself come from the
  stored outcomes, with what proves them. How a send relates to the draft is the outcome stored when it settled.
- **Every missing piece is a gap** with one kind and its reason. Absence is never read as proof: no edit row is not
  "sent as written", no reply is not a no, no outcome is not a failure.
- **A draft has four states**, each with its own time or its own gap: generated, shown, approved, executed.
- **Each item says how it is kept**: `recorded` (written then and not changed since, or proven by its hash), `current`
  (today's value of a row that is rewritten in place) or `derived` (worked out now). And whose it is: `owner`,
  `observed` (came in from outside) or `machine`.
- **Today's access rules hold.** A to-do that is gone is not found, and nothing kept about it elsewhere is read. A
  message that is gone, from an account that left, under an exclusion or from someone deleted permanently is a gap
  without its text. A fact the owner removed is not shown. This holds at any cutoff and for every earlier reading and
  revision: a deleted or excluded message never comes back through its history, nor do the words that rested on it or
  a run's replies once it was given such a message. Like the [knowledge export](knowledge-export.md), it also hides
  the words of threads kept private or judged sensitive and of Only you boards and projects.
- **Whether anyone was looking.** For each account the to-do's messages came from, the time from the first message
  until the to-do closed (or the cutoff, or now) is checked against its [coverage spans](#coverage-spans): a pause in
  reading is a gap too.
- **Deleted at its source** is told, not unknown. A message its source deleted or revoked shows as deleted at its
  source, with when that was learned and whether it was deleted or revoked (`source_deletions`, see
  [Deleted at the source](sources.md#deleted-at-the-source)); one that went before this was kept says when is not
  recorded. Read as of a time before the deletion, it was there, and what it said is a gap: it went with the deletion.
  A canceled meeting is a change of status, and reads as canceled.

| Gap kind | Means |
| --- | --- |
| `overwritten` | A later write replaced it and the earlier value is not kept |
| `expired` | A timer deleted it (run detail only expires with `keep_experience` off) |
| `never_recorded` | No store keeps it |
| `redacted` | Taken out by a deletion, Forget, an exclusion, a source deletion or a Work Fleet removal |
| `openclaw_only` | Kept only in OpenClaw's own store, not in The Machine's (a run from before its own record, or a turn the installed plugin did not report) |
| `unknown` | Today's data cannot tell |
| `not_yet` | Nothing observed so far, which is not proof that nothing will come |

Adding a store is one function with `@reads(...)` in the module. Adding a case is one `@fixture(...)` function in the
corpus, with the chain and the gaps a reading must give.

<a id="grant-history"></a>
## Grant history

What The Machine was allowed to do, and since when, is kept as it changes (`machine/grant_history.py`). It is a record only:
today's settings stay the only authority, nothing reads it to allow or refuse anything, and it adds no check, no
question and no model call. It answers one thing later: was that allowed at the time, and who allowed it.

- **One row per change**, never rewritten: when, what kind (`connection`, `sharing`, `ai`, `security`, `standing`),
  what it is about (an account, a Fleet, a connected AI, a board, this Machine) and which setting, the value before
  and after, who did it (`owner`, `admin`, `system`, or `unknown`), Work or Personal where that is known, and when it
  ends by itself (a connected AI's expiry).
- **What is covered**: a connection added, removed, set Work or Personal, its signals or actions turned off, shared
  with a Fleet; a Fleet's sharing rules per kind of question, a Team Graph's switches, the Network's two discovery
  switches; each connected AI's access, area, Messages and events; the security settings and the level they add up to,
  and a Work Fleet's level; Send without asking for follow-ups, the self-fix and prepare-ahead switches, and where
  coding agents run.
- **Never a secret**: no credential, token, key or name. Values are short codes (`on`, `ask`, `read`); anything longer
  is stored as `set`, and a rule's Only about and Never about lists as counts with a keyed fingerprint, so a restore
  tells a swapped name without the names being stored. The key is in its own table (`grant_lists_key`), so a
  snapshot carries it and a restored Machine keeps it; each fingerprint names its key's check, so one made with
  another key reads as "can't tell", never as "changed".
- **What was not seen is labeled**: what already held when recording started is `baseline`, and a change nobody
  reported (a `config.json` edited by hand) is `found` at the next start. Both say `unknown` for who.
- **Each outbox step names its grants**: when a send or a step is approved, `action_grants` links it to the rows in
  force then (its account, the security level, and the standing approval behind a step nobody tapped), each as a row
  with the grant's id and version. Turning a setting off later adds a row; the link still points at the one that held.
- **Each connected-AI call names its grant**: its content-free [ledger](ai-connections.md#the-ledger) line, kept for
  good, holds the id and version of the connection's access row in force at the call.
- **Deletion**: a Work Fleet removal deletes the rows of the accounts that go, the links of their to-dos, and the rows
  about Work Fleets. Deleting the account deletes the database. The full export carries both tables; Knowledge for
  another AI leaves them out.

Not covered yet: a Team Graph's rules per person or record (Keep private, Share with), which hold addresses.
A new writer of a covered setting must report its change (`grant_history.note`): `tests/test_grant_history.py` fails
when one doesn't.

<a id="bring-these-in"></a>
## Bring these in

Someone who used OpenClaw before The Machine has notes in its workspace: `MEMORY.md` and `USER.md`. So does a Machine
whose chat wrote its durable facts there, as earlier versions told it to. Chat can search
them, and reviews and preparations read `USER.md` whole, but nothing in `MEMORY.md` reaches a review, a preparation, a
brief or a connected AI as a fact. Bring these in (`machine/learning/bring_in.py`, `machine/app/bring_in.py`) offers the lines worth keeping on
Learning, and saves only the ones the owner ticks.

- The two files are only ever read. Nothing in the OpenClaw workspace is written, moved or deleted.
- Before any model turn, lines that cannot be a fact are dropped in code: the files' own templates and starter text,
  headings, comments, code, tables, placeholders, and any line that looks like a key, password or token (those never
  reach the model). A new Machine with empty or template files stops here: no turn, nothing on Learning.
- One small turn on the background model, within the usage budget like every background turn, at most once a day and
  only when a file holds lines no pass has read (by content hash, per line). It gets up to 6,000 characters of lines,
  the facts and rules Learning already has, and what was offered before, and answers with at most eight candidates:
  a specific, durable fact, preference or rule that would change what the assistant does. From `USER.md`, which
  reviews already read, only lines about a named person, organization or project. A file longer than one pass is read
  over the following days.
- With [message protection](configuration.md#message-protection) on, a candidate's text is encrypted in the database,
  also once dismissed; its file, kind and state are not. Candidates that do not open (no key, another key) are not
  shown, a pass does not run on top of them, and a tick fails: sealed text is never saved as a fact.
- A candidate is saved only by the owner's tick (`bring_in_decide`, the owner's dashboard only). A fact or preference
  becomes a fact, a rule becomes a rule, with the file as its source (`notes:MEMORY.md`), shown as "From MEMORY.md".
  It is read and removed like any other, and counts as the owner's own words for connected AIs.
- Dismissed candidates and lines a pass has read are not offered again. Lines added to the files later go through the
  same pass and show up the same quiet way: no notification, no badge.
- A connected AI can also save what the owner settled in a chat with it (`save_learning`,
  [ai-connections.md](ai-connections.md#learnings-and-the-brief)): a fact goes in as that AI's ("AI: <name>", Undo in
  Activity); a rule waits at the top of How to do things with Approve and Dismiss, and is the owner's own once approved.
- Facts kept from notes then go where they belong (`machine/people/notes_people.py`): after each batch the owner keeps, one small
  background turn reads the new ones (once, too, for those kept before this). It is given real people only: those whose
  name shares a telling word with the fact, and family and friends by their role ("To you"). Per fact it picks the one
  person it is about or none, says it in the owner's words ("Your wife ...", not "The owner's wife ..."), and gives a
  date of birth when the fact has one. The fact goes on that person's page, and the date becomes their birthday for the
  Birthdays routine (one kept already stays). Someone not in the Graph is never made up: that fact stays in Facts. A
  fact about a Personal person stays out of Work prompts and out of the learnings sent to the team, like any fact about
  them. One entry under Learning, Changes undoes it all.

## OpenClaw skills and jobs as records

On a Machine next to OpenClaw, what the owner built there is kept once as a record (`machine/routines/openclaw_records.py`), so it
outlives OpenClaw and a later step can learn from it. At most once a day, from the background worker, and only reading:

- Skills: each skill folder in the workspace outside `skills/the-machine/`, and each workshop skill, becomes one
  `skills` row with origin `openclaw` and status `record`: name, description and body from its SKILL.md, the file's
  hash and path in `imported`. A record is never synced to the workspace, listed, counted, offered to runs, acted on,
  or exported as knowledge or learnings; skills work exactly as before. Only a changed hash brings it in again,
  through kept changes, and one that went is marked gone, not removed. The walk is bounded (three folders down, 5,000
  entries, 200 files, no links, no file over 256 KB opened).
- Jobs: each cron job Routines don't bring in (`machine/routines/routine_imports.py`, or one already sorted or offered) is kept in
  `openclaw_jobs`: id, name, schedule, prompt text, on or off, and agent, sealed. A change is a new version. A job
  is marked gone only when two whole reads in a row miss it. A job Routines take later (turned on, say) keeps its versions, marked taken, with no new one while Routines have it. No
  job is run, changed or made a routine. A command job keeps its line only when no argument looks like a key, and
  never its environment.

Every text kept passes `journal_scrub.text`, so a secret in any shape it knows stays out: an env variable or flag whose
name holds pass, pwd, secret, token, key or auth (a quoted value whole), a quoted JSON key with such a name, a
setting's name and its value apart, a header whose name holds token, auth or key, a password in an address (with or
without a user), on curl, mysql or sshpass, or in words, and a provider's key. A short plain number next to a name
that only holds the word (`PAGE_TOKEN_LIMIT=500`) stays. OpenClaw's state
database is read whole and read-only (`routine_imports.open_state`): in one read transaction under SQLite's shared
lock, or, when OpenClaw is stopped or crashed (a WAL database without its `-wal` or `-shm`), from a copy in a private
temporary folder whose source stayed still while it was copied, so no `-wal` or `-shm` appears in its folder. One copy
serves the reads of one request while the source is unchanged, for five seconds at most, and is then deleted, never
while a read still uses it; a copy a killed process left behind is deleted by the next process's first copy. A database that is mid-write, crashed mid-write or kept
changing is not read that round, and nothing is marked gone. It may read only `cron_jobs` and `skill_workshop_changes`; its credential tables are
never read, and no OpenClaw file is written, moved or deleted. Delete permanently scrubs a person's name from job
records.

## Notes from your own messages

History brings in older messages after the first look, and on its own no model reads them. Once a connection's history
(when it has any) and its live sync are in (`history_backfill.done_at`, `history.first_import_done`), one bounded pass
(`machine/learning/history_notes.py`, `machine/app/history_notes.py`) reads what the owner wrote themselves on it, by email or in a chat, and
keeps their standing ways of working as notes: how they like things done, what they handle, rates and terms, who their
accountant is, how a kind of task goes. Later passes read what came in since, from a cursor per connection, so it keeps
learning from new messages and from older history that arrives later (a deeper History choice). A pass reads one
connection, or the first passes of small ones together (`first_together`, up to 40 of the owner's messages in all), so
one review sees a rule told on two of them. A first pass reads the richest sample of a long history by design and
leaves the rest unread; a message it took and a turn did not reach or read stays pending on the cursor, and the next pass
chooses from it and from what came in since. Only the prefix read in full counts as read: a note from a message after the first one no answer
covered waits for the next pass. Each pass on the
background model, after `background_pause` like all background work, never while a review or a preparation runs
(both checked again before every turn: one that began mid-pass stops it, nothing saved and nothing marked read), in
at most 9 turns (`MAX_TURNS`, which counts every model call of the pass; some 12,000 tokens in and 7,000 out per
pass). It reads only what is stored: no source is asked anything. `history_notes: false` in config.json turns it off.
Chats, other mail and the later passes run only with `history_notes_channels: true` (off by default, while it is
tried out); without it, it is one pass per Gmail mailbox, as before.

- Every channel the owner writes on (`READS`: every mail and chat kind in `machine/kinds.py`, so a new connector of
  either joins): email, Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn and X; not yet Intercom (a reply's own words are not yet
  told apart from what it quotes). Never a teammate's shared
  copy (a Fleet's), a CRM's copy of mail, a connection a teammate shared or one whose signals are off. Calls and phone
  notifications have no words of the owner's and are not read; a connection with no mail or chat stored (a calendar,
  notes, tasks, a browser) gets no pass and no record at all.
- One connection a pass: each gets the whole budget of messages and turns, and only the one that was read is
  marked. The next one gets the next pass.
- Later passes (`own_since`): the rows that came in after the connection's cursor (`learning_state`
  `history_notes_since:<account>`, by `events.ingested_at` and id, so an edited message is read again), 2,000 at a time and 10,000 a pass. A pass waits until
  20 of the owner's own messages wait, or the oldest has waited 7 days (no model turn until then), and goes at most
  once a day (hourly while a backlog waits), the connection read longest ago first. When more wait than its turns take (`wanted`),
  the closest people's go first (the Graph's strength; groups and mail to several after them), of each the newest, and 15 of one chat at most
  before the others had theirs. The cursor moves in the transaction that saves the notes, past all it looked at; what it never sent, or whose
  turn gave no valid answer, stays pending by id (1,000 at most; past that the oldest of the people least close are left out, counted as `left_out`) (an extract answer is read as far as it is whole, `_members`; the messages of a note that
  lacks its message of that turn, a kind, its text or its quote, or that come after where the answer broke off, are asked again once, and twice broken is a failed turn; a turn that gave as many notes as it may, 10, reads only the messages its notes came from, and
  the rest of its batch waits; a review answer without all its fields, `rules`, `ended` and `removed` with notes that are there and `by` a
  mapping, is a failed turn: it saves nothing, and all of it waits, `no_answer`). A first pass that failed is
  not marked read: it runs again after a day (`history_notes_retry:<account>`). A connection whose first pass ran
  before the cursor counts as read up to that pass's day, except one whose pass from before every chat message was
  read (Gmail only, or older WhatsApp messages skipped, or a count shared with the connections read with it) read
  nothing or holds chat: its history gets one bounded first pass then, whatever that pass counted. With later passes on, a first pass waits for
  a slow history (Slack's rate limits take weeks) at most 7 days after the connection's first message came in; later
  passes read the history that arrives after it.
- Plain code first (`owner_words`, by structure, never by words): of mail, only what the mailbox itself has as sent
  (its Sent label or folder, never a From line), no bulk mail, only their own lines (quoted mail and a forward cut);
  of a chat, only a message its source marks as the owner's (`from_me`, their own Slack member id), never forwarded
  (Telegram by the mirror's forward mark; a message stored without it is not read), revoked, a one-time code, a
  reaction (`machine/reactions.py`: its text may be the message it reacts to) or only a photo; only the fields that
  hold the sender's own typed text: of WhatsApp never its DisplayText (`display_text`: a reaction with the message it
  reacts to, a quoted reply, a notice; a message stored before the mark is told by wacli's own shape for those, a
  "> " line, "Reacted 👍 to" or, for one taken back, "Reacted to", a placeholder or a call's row, and anything else is what they typed), of a Teams reply only its own
  words, never the message it quotes (`own_text`; one stored before is not read), of Slack no line quoted from someone
  else ("> their words"). A Slack member is named, never by id (`graph.slack_text_named`). At most 300 messages and 60,000
  characters a pass: all of it when it fits, else the most telling across all of it, not only the newest, and no more than 15 from one chat or person before the others had theirs (`spread`). What is telling is read from structure, the same in every language, with no word
  list: a number, some length, words few of their messages use, and such words said to more than one recipient. A
  script written without spaces is read by its characters.
- What the owner said before isn't sent again (`unsaid`): a mail sent to many is read once, whoever it goes to; another number or word
  makes it new. The rest counts as read together with the message it repeats.
- Never sent, by its shape (`nothing_in`): under three words, only links, or one question in one breath. An older message is
  read like a new one: the most telling 60% held 87% of the rules (`evals/learning-own`).
- Never kept as an ordinary note (`PRIVATE`; [Private matters](#private-matters) for the option that keeps some apart): health, love life, faith, politics, trouble with the law, pay, savings or debts, a password, code, card or
  account number, what was said in confidence, and what only gives such a matter away. Of a message that also says something else, only
  that is kept, with only those words as its quote (`evals/learning-own`).
- Notes from before that rule are read once (`machine/learning/private_out.py`): what is private is set aside
  (`merged_into` `private:<id>`), so no prompt, page, search, connected AI or team gets it. One line under Learning, Changes says how
  many, with Undo; the log has only counts. A note you kept or edited isn't read. A Machine with five such notes or more waits for its
  own moment in the first day after the update (`private_out.moment`), and none looks between 00:30 and 03:30 UTC.
- What went to The Machine team from such a note is withdrawn (`team_learnings.take_back`): its whole batch, as nothing says which
  learning came from which note. Undo brings back your own note only, and that note never feeds a learning for the team again.
- One small turn (`CHECK`, at `CHECK_THINKING`) reads the pass's new notes against their messages: who does what for whom ("Ann shops, and you
  cook"), and, apart from its use, whether a note is private: yes, no or unsure. Only a clear no is kept (`private` otherwise, its words
  not in the pass's record). It reads "OWNER" for "you", who is someone else in the message. What it calls wrong is dropped
  (`not_what_was_said`). A note it gives no whole answer for is asked about once more; then it isn't kept and its message waits. It writes both down before it judges, as Included AI runs Luna without thinking.
- A number in a note must be in its quote, in digits or words ("elf uur", "half zeven" for 6:30). The words come from Unicode CLDR
  (`machine/learning/said_numbers.py`; `scripts/number_words.py` writes the table). In a language it has no words for, the quote alone decides.
- Extract, one turn per batch (at most 20 messages and some 9,000 characters each, so a turn has room for a note
  from each; what the turns don't take waits for the next pass): at most 20 notes, each with the owner's exact words from one message, its kind, its area
  by the meaning of why it is so (family, health and hobbies are personal also when told to a client, time kept free
  for them too) and who it holds for, everyone or one person or company, with the owner's words that show it.
- Code decides over the model's words: the quote must be in the message and the note says no more than it does
  (numbers and telling words; a note that says more keeps only the clauses its quote says, and goes when none is left); a note the owner removed never comes back, and one said already is not said twice.
  A note whose person is only "he", "him" or "her", or that starts with "they", "it" or "this is", gets that person's
  name when its message names one person only (the owner and days aside), else it is dropped (`no_referent`).
- Who heard it decides, in code alone: a note holds for everyone only when the owner told it to their own colleagues
  only, all of them known by the addresses the source gives: mail whose to, cc and bcc are all their own domain, a
  Teams one-to-one chat with such an address, a Slack DM with a member Slack vouches for
  (`shared_graph_kept.slack_places`: not a guest, not Slack Connect). The model's reading or a quote never widens it.
  A Slack channel never does either: its member list is today's, not who heard the message when it was sent. A
  group or channel never makes a rule for everyone, however well its members are known (its terms may be
  that group's own): only a note for one person in it is kept, or one only about the owner's own world (`is_about` `owner`), Personal unless the connection is Work. A guest's DM, a Teams chat with someone unknown and a
  mixed audience never widen it.
  Several recipients alone show nothing: they may all be one customer. The owner's own standing way told to one colleague holds for everyone when the note doesn't name
  them ("I read client mail on Mondays"); their duties stay theirs. The model says who does it, by meaning in any language: when the owner's "you" means
  who heard it ("Ravi, the invoices are yours"), the note names them and holds with them, else it is dropped. A deal for one person or company stays theirs, also when told to a colleague. One the
  message never names is not who it holds for: who heard it decides. Else it holds only with
  the one it holds for or was said to (scope `with:<node>`, on their Graph page, found by the source's own id for who
  it was said to, by a name only when one record has it); one the Graph can't place is not kept (nor put on the page of who heard it; one about the owner's own world is theirs),
  except a named colleague's duty ("Pat runs payroll") told to the owner's own colleagues only, which is kept in its
  area. A client's terms whose person the Graph can't place are dropped, never everyone's. A note kept with someone
  is said about them by name. One EXTRACT files as only about the owner's own world (`is_about` exactly `owner`: their
  product, tools, home, family) is the owner's own, in its area as private as who heard it (a Personal person keeps
  it Personal; scope `area`, no `fact_about`), never on that person's page; when that privacy isn't known (a company,
  a person of no known side) it stays with them; a missing or unsure answer files it with
  who heard it as before, never general. Notes kept with
  someone before this are read once (`machine/learning/history_untie.py`, see Known about them).
- One review turn, at low effort (`REVIEW_THINKING`; the Gateway's thinking level, Claude Code's effort on a Claude
  sign-in; the extract turns at the model's own), reads all the notes at once, each with the owner's later messages
  that share its words, history and live mail, and with the closest notes already on Learning for the same people
  (`word_scores`; for a client, what holds with them from any connection, with its day). It
  says which notes a later message or note ended (another number, who handles it, a preference, a one-off; it is
  shown only later messages told to the same people, and code takes it only with a strictly newer message or note
  for them, so a client's exception never ends a rule for everyone), and
  rewrites the rest as a set of unique rules, each with the notes it covers. A note on Learning it says a new note
  ends (`ended` with `by`) is set aside when the new note's message is newer than that note's (`newer_than`).
- The newer wins in code too, by when the messages were written, never by when they were read, whichever kind
  (rule or fact) either turn called them (`newer_than`: the two messages' times in UTC when both are known; a note
  from an edit keeps that edit's time, `history_notes_version:<fact>`, whatever later edits say; an edited Slack or Teams
  message's edit time for what its edit says (`version_at`), so a correction an hour later wins; by the day, where the same day is not
  newer, for a fact on Learning whose message is not stored), through one comparison (`changed`:
  one thing, other numbers) always for the same people (`scope_of`: everyone, or one client by their Graph node on
  every connection) in one area: of two new notes the older goes (`superseded`). A note no newer than a fact on
  Learning it disagrees with goes (`older_than_learned`), so an old rate from one
  connection's history never stands next to a client's newer one from another; a strictly newer one ends that fact through `learning_loop.mark_outdated`, only once that note itself is saved (what it
  ends goes with the note, `replaces`, also through the review's `by`, never with another note of its message) (`contradicted`: set aside with Undo under Changes, never deleted;
  one the owner kept or edited is only lowered).
- **Changed, or only said differently.** The review turn ends a note only when a lasting state really changed, so that both
  can't hold now (a move, another job, tool, price or person). Another emphasis, more or less detail, or a sentence worded to fit the one
  person it was told to ends nothing: both stay, the newest first; in doubt too. Measured on 32 made-up cases, half of
  them nuances (`evals/learning-changed`).
- **Once.** Words a note is kept from already (the same quote, case, spacing and marks aside, for the same people and area, saying the
  same: `said_again`) are never a second note: the one there holds from the newer message (`say_again`), and its words
  and day stay its own. Words whose note a newer message ended don't bring it back. A note said again in other words is
  the review turn's to join: the note on Learning closest to it in meaning, by the vectors stored on the Machine, is always among the few it is
  shown (`closest_by_meaning`); vectors never decide that two are the same. What was saved more than once before is
  joined one time into the oldest, or the one the owner kept (`machine/learning/facts_once.py`, `same:<id>`), with Undo.
- **Changes shows it once**: what one message set aside is one line with what holds now, what it said before, the
  message to open, and one Undo (`learning_loop.together`).
- Of use to someone who helps the owner: in every pass, over new messages, older ones and AI chats, CHECK first says what such a helper would do or say differently later for knowing
  the note ("use") and then whether it is worth keeping. What anyone would guess (they use a computer) or what mattered only that day goes (`not_worth`). Measured with
  `evals/learning-useful`.
- A one-off is no note: the extract turn skips "send it tomorrow" and keeps "I never take calls before 10", judged by
  meaning in any language, never by a word list.
- A note the owner removed never comes back, also when they say it again in the same or like words (`like_quote`),
  in other words (the review turn sees up to 40 removed notes in the new notes' areas and for the same people or
  everyone, the closest in meaning to each new note first, by the stored vectors of its message and of the removed
  note and by their words, however long ago it was removed; vectors only order them, with or without embeddings it is
  all of them: the first 40 in the review turn and the rest in `REMOVED_CHECK` turns of 40 or more, the
  pass keeping turns for them when more than 40 were removed, so neither words nor vectors decide which are checked; Forget keeps a removed fact's vector apart in
  `forgotten_vectors`, which no search or prompt reads, for this check only; it lists the new ones that say the same), or from the
  message it came from (its message ids kept, `history_notes_evidence:<fact>`).
- One rule said twice in other words or from two sides, or said in parts (a goal and its target, one person's duties
  in two pieces), is kept once. Code takes a rule over several notes only when they share an area and who
  they hold for (the owner's own name or firm counts as the owner; a general Work rule joins a Personal one, as
  Personal, when the personal reason is why it is so), it keeps all their numbers, names and as many
  details as the richest of them, and one note's quote says all of it; its words and day are then that note's. Or each
  of its clauses is what one of their quotes says: it then keeps the newest message's day and every quote it took,
  each with its day, all checked again at save. Else the richest note stays as it is. One already on Learning keeps
  its wording. An answer that puts a note in two rules is not taken: the notes then stay as they are. A note for
  one person that says, with the same numbers, what a rule for everyone says goes: that rule covers them (`covered`).
  The same terms in two private conversations stay with each person: repetition never widens a note. Two notes from
  one stretch of one message, for the same people, are one note before the review.
- A note's words and day are one message's, checked again when it is saved, or, for a rule said in parts, each clause's
  words are one of its messages'.
- Saved through `machine/store/facts.py` `history_fact`: source `history:<channel>` (`history:email`,
  `history:slack`, `history:whatsapp`...), the message's day and id in `decision_id` (Learning shows "Your email," or
  "Your message on Slack," that day, and the owner's words), their area as `side` and scope `area`. A
  Personal note stays out of Work prompts and out of the learnings sent to the team. Never a to-do, a promise or a
  reply.

- **Private life never on Work.** In every pass a note also says its topic, and code decides with it (`topic_area`): health and family are Personal
  wherever they were said, and so is all else said on a Personal connection that isn't plainly about work, also when the topic is missing. A
  Personal note never goes to a team. One on Work whose words still read as private life doesn't either, until the owner keeps it
  (`team_learnings._not_private`).
- **Said as it was then.** What can change about the owner's world (a flat, a job, who does what, a goal) and was last said over a year ago is kept with
  its month: "In March 2024 you lived in a flat in Ghent; that may have changed since." (`long_ago`, `as_said_then`), and a state that was only for then
  isn't kept. How they like things done and their rules stay as they are. A newer message that says it now takes its place, with Undo. Notes from before
  that carry such an ending on what can't change lose it once, in code (`plain_once`): what happened in a year of its own, and family; one line under Changes, with Undo.
- **One Undo for a pass.** Each pass that kept something, over new messages, older ones or AI chats, is one line under Learning, Changes
  (`learning_changes` kind `pass`), there for two days at least. **Undo** removes all it learned, as the owner's Remove does, and brings back what it ended
  (`learn_older.take_back`). A note they edited or kept since stays.
- **Its own part of Included AI** (`machine/learning/learning_budget.py`): all of these passes together take at most $0.50 a calendar month per Machine, each turn
  counted at list price. A day gets what is left over the days left, a pass starts while the day has room and none with less than $0.04 left, the most one takes.
  What doesn't fit waits, and then the closest people and the newest go first. None starts either once 80% of the whole month is used. On an AI of the
  owner's own nothing is counted or held here.

- The pass leaves its record with the connection (`learning_state` `history_notes:<account>`, a later pass under
  `history_notes:<account>:<when>`, the newest 30): when it ran, how much it
  read, in how many turns, each note it kept with the messages its words are from, and what it set aside with the
  reason (at most 120; a note the owner removed, without its words). The messages stay in the store, so what was
  proposed and what code decided can be read again later.

- **More older messages, once.** A first pass reads only a sample of a long history, so most older messages are never read.
  `assistant learn older --messages 1000` (1,000 at most a time; nothing else starts it) reads more of them
  (`machine/learning/learn_older.py`, `machine/app/learn_older.py`): only messages the owner sent, of six words or more,
  that came in before the connection's first pass and that it did not take. Of each hundred some 60 are from
  one-to-one personal chats, read first, 15 from personal mail, 10 from personal groups and 15 from work; what a kind
  doesn't have goes to one-to-one. Chats give one message in turn, 40 at most while others have more, each from its newest,
  middle and oldest third in turn, the one that says most first (`richness`, as in a first pass). What the first pass took was not kept by id, so its sample
  is worked out again the same way (one from before January 2027 without the spread over chats: no `spread` in its record), all of it left out, with every message a note is known to come from. The messages are
  chosen once and what was read is kept by id: nothing is read twice, also after a restart, `--stop` or `--undo`. They go
  through the same pass, model and checks, up to 140 messages at a time, 72 seconds for each message read before the next
  pass, never while a review, a preparation or a Do it runs. Each note's topic is counted too. Each note says too whether it lasts. What can
  change (where they live, work, a relationship, a diet, a habit, plans) and was said over 180 days ago is kept as how it was
  ("In June 2019 you lived in ...; that may have changed since."), also when the model didn't say how long it lasts, and not
  at all without such a wording; a passing state is not kept. What no later day makes untrue, or hardly ever changes, is said plainly: a birthday or wedding day,
  where someone is from, who is family, something that happened once, a house or flat of the family (EXTRACT's "lasting", or the past tense with a year of its own). An age goes with its month ("You have two sons, 4 and 7 in April 2026."). What was over already when they wrote it (a past illness, a former job) is plainly
  past, with its own year ("You worked at ... from 2009 to 2014.") or else when it was said. These passes, and those over AI chats, ask more in
  the same turns (`WORTH`, `CHECK_OLDER`, `REVIEW_OLDER`; no extra turn): whether it is worth knowing a year
  later (not an invitation, one person's errand, the lines of a bill, a sales line, what a program couldn't do that day, an introduction; of a remark made in passing
  the lasting part stays), and which notes tell one and the same matter: the newest that says it in full stays, resting on all those messages
  (`one_matter`). One on Learning in words of now stays; one from an older message gives way to a newer one, with Undo. How well this works: `evals/learning-older`. A fact on Learning or
  a message of theirs that is newer ends the older note, never the other way round, and for the learning loop a note read in an
  old message was said on that message's day (`learning_loop.said_at`). It stops when all is
  read, at 350 tokens a message (550 with `learn_private`; 20,000 at least), when the model refuses, or after three failed passes. State and counts are one value,
  `learning_state` `learn_older`, with the ids of the notes it kept: `--undo` removes those of all its passes as the owner's Remove does and
  brings back what they ended. What it only confirmed (a fact known already) stays.
- **What you told ChatGPT and Claude, once.** `assistant learn older --source ai-chats` (`machine/learning/learn_ai_chats.py`)
  does the same for the chats the browser extension brought in, never Claude Code or Codex. Only what the owner typed is read,
  never the answers: of each message the first 600 characters, nothing quoted or pasted, and nothing of what goes on past the first
  piece of a long one. The prompt and the check have an added part (`AI_CHATS`, `OWN_CHECK`): only what the owner plainly states as
  true about themselves, their people or their work; never a question, a text to write or translate, an example, a role or someone
  else's matter. A note the check gave no answer for is not kept, and none becomes a rule. `--estimate` counts what is new and its price
  without sending anything; it stops at the list price given with `--most`, $5 at most. Each chat keeps how far it was read, so
  asking again reads only what is new. These notes are the owner's only (`facts.only_you`): not in a team's learnings, on a page or line
  for teammates, in GBrain or for a connected AI, and neither is one they are later joined into. One that says what is known
  already is dropped, so the known one keeps its own ground. Its own state, counts and `--undo`. A chat that is deleted (**Delete what was
  read**, or on ChatGPT or Claude itself) takes what was learned from it along, unless something else says it too (`forget_learned`).

#### Private matters

With `learn_private` on (off by default), the passes over the owner's own messages (first, daily, older and AI chats) also keep what they plainly
say about four matters, about themselves or their partner, children, parents, brothers and sisters: health, money, faith and love life
(`machine/learning/private_matters.py`).

- **What is kept.** One more turn per batch reads for these alone, and one check for every 12 found says whose it is, whether it was said as true and
  whether it was told in confidence. Not a clear yes: not kept. Never from a question, a symptom looked up, a text to write or translate, or what someone else
  wrote; never about a colleague, a client or an acquaintance; never a password, a code, or a card or account number. Politics, addiction and trouble with the law
  are only counted. What can change is kept as it was said then, with its month; said again, the newest stays. One the owner removed isn't learned again,
  and one they reworded isn't replaced.
- **What the owner tells The Machine itself** (a note on a to-do, its chat, their own chat) goes by the same rule, before `remember_fact` keeps it:
  one small turn per fact or rule (`told`), whatever the run said of `private`. One of the four matters is kept as such a fact; told in confidence or not
  plainly said, it isn't kept. A rule with a private reason ("no meetings on Thursday mornings, I have dialysis then") is kept without the reason.
  Without a clear answer only what neither the run nor its words call private is kept, the rest is tried again later. The notes of that to-do then go in no other
  run's prompt and teach nothing (`machine/learning/private_apart.py`). Ordinary facts from before stay ordinary until the owner corrects one.
- **Its own kind.** Such a fact is `facts.kind` `private`, with the matter in `fact_kind`, always Personal and `only_you`, on no person's or project's page.
  A reader takes the kinds it names, so none has one unless it asks: no draft rule, review, routine, page, team learning, GBrain, export for another
  tool, connected AI or Team Graph. A new read of `facts` that names no kind fails `tests/test_private_matters.py`.
- **Who may get one.** The owner's own question, when the first turn names the matter it is about: Ask in the dashboard and by Telegram, Siri and
  Android, [Chat](main-chat.md) with the private chat in Slack that is part of it, and Talk. Never a Slack channel or thread, a connected AI or a question asked in Work. And the preparation of a Personal to-do about that very matter: one
  small turn sees the to-do and up to 40 of these facts, and picks at most four. It picks none for what goes to someone they know (family, a
  friend, a colleague), only for a service (a restaurant, a doctor, a bank) or for the owner alone. No answer is no.
- **What they can't eat goes further** (`machine/learning/meal_needs.py`), at work too: whoever arranges a meal has to know. Where food is chosen, ordered,
  booked or cooked and the owner eats along, the preparation and a drafted reply get the need: "no gluten", "no peanuts (allergy)", "vegetarian". Code puts these
  words together from foods and a few fixed diets, so an illness or a belief is never in them. A child's or partner's need goes along when that person eats too; at work only
  when the to-do or its conversation names them. One small turn asks whether there is food in it, who eats, who makes it, who reads the message and what they know
  already; with food in it, it is asked three times and two have to agree. Nothing in a message to a guest or anyone else who doesn't arrange the food, and it isn't said twice. An
  ordinary diet fact ("The owner is vegetarian.") counts too. The title of such a to-do is on no shared timeline and its work makes no learned skill.
- **After that.** The conversation of a to-do or Talk that got one is left out of the memory search of every other run, and changes to that to-do's
  draft teach nothing.
- **The owner's hand.** Learning shows them with their source, **Remove** and **Only you**. Deleting the message, chat or connection takes them along. Turning
  the option off stops the learning and leaves what is there; the clean-up of private notes from before never takes them.

Measured on eight held-out Machines built by a separate builder that never saw this code, hashed before the first run
(English, Dutch, Spanish, German, Japanese, French, one in three languages, two with 500 and more of the owner's
messages, two with two work mailboxes): 130 notes kept, 12 of them flagged by a blind labeler (4 narrower than the
owner meant, 3 wrong, 2 outdated, 1 too broad, 1 with the wrong person, 1 said twice), 98 of the 157 standing rules
in the key found, no removed note back. Preparations and answers that used the notes were preferred by a blind judge
in 49 of 96 cases and the ones without in 9, against 10 and 10 in a control with the same arm twice; in the
preparations alone 38 against 2. Where no learned rule applied (16 cases) the notes did not help: 2 against 6. The
earlier pipeline with separate check, merge and second-reading turns scored no better on the same Machines (134 kept,
15 flagged, 98 found) at half again as many model calls, so it was dropped. The weak spots are a full mailbox, where
the bounds leave rules unread (7 and 12 of 20 found in the two large ones), and real mailboxes that state few
standing rules outright.

Every channel (`evals/learning-channels`), on four made-up Machines written apart (Slack, Teams, WhatsApp,
Telegram, Signal, LinkedIn, X and email, one in Dutch, one email-only), three runs each: 74% of the key's lasting
rules found against 26% when only email was read, at 0.90 precision against 0.93 (73% and 0.93 on the two Machines
not used for tuning); no one-off and no other person's rule; over the three runs 3 outdated values (one handover a
model sometimes misses) and 5 rules kept both for everyone and for one person. A group's terms are never everyone's,
so a rule told only to a group chat is not kept. Some 4,500 tokens in and 3,200 out a Machine there (small
connections' first passes read together); a full pass stays within its 8 turns.

## Import from another AI

Someone who used ChatGPT, Claude or Gemini has years of context there. Import from another AI (`machine/learning/memory_import.py`,
`machine/app/memory_import.py`, `dashboard/learning-import.js`) brings it in as facts the owner reviewed first. It is on the
setup to-do (an optional row, closed with its × like any other), as a quiet button while the first look reads, and on
top of Learning, What I've learned. It never blocks setup: nothing waits for it.

- **Copy prompt.** The dialog's prompt (`memory_import.PROMPT`, as Nod does it) asks the other assistant for what it
  knows, one line per fact under About me, Preferences, People, Work and Routines, in one code block, without passwords,
  codes, keys or card and account numbers. The owner pastes its answer back. The answer is never stored.
- **Read in code.** ChatGPT's Markdown, Claude's fenced block and Gemini's bold headings and numbered lists read the
  same (`parse`): only bullet lines when there are any, the talk around a code block left out, long lines split, at
  most 80 lines of 240 characters. Quote marks around a whole line go (asked to keep the owner's words, an assistant
  quotes them); quotes inside a line stay. Lines imported before that lose them once (`imports_unquoted_once`), only
  ones the owner never edited.
- **Room.** Nothing is removed for not being used. Only at the safety limit of 1,000 facts about no one
  (`FACTS_LIMIT`), the lowest-weight lines from another AI (an imported line the owner didn't edit, or a connected AI's
  fact) go (`keep_in_bounds`), never the owner's own, so a big import never pushes out what the owner taught it.
  Prompts don't grow with an import: each keeps its own fact budget and picks by relevance.
- **Secrets out first.** Any line that looks like a secret is dropped before it is shown, sent to a model or kept
  (`secret`): the chat's key and token patterns (`chat.CHAT_SECRETS`), token-shaped strings, IBANs (checksum checked),
  card numbers (Luhn checked), social security numbers, and a password, PIN or code with its value. The review says how
  many, never which. A line edited on the review goes through the same check before it is saved.
- **Duplicates and conflicts, by meaning.** One small turn on the background model, within the usage budget, reads the
  lines as data next to the current facts and says per line: the same as a current fact (skipped, counted under
  Left out), contradicting one (shown side by side, the current fact picked until the owner picks the new one), and
  whether it grants a permission. No word lists. Without a model, only a line with the same words as a current fact
  is skipped, and every other line is shown. Until the first look ends (`first_look_holds`, the same rule history
  waits on) the review takes no model turn, so the first to-dos never wait behind an import on a key with few turns a
  minute.
- **Slow models.** A review runs on its own thread, one at a time. It answers within 15 seconds or says it is still
  running; the dialog asks again every 3 seconds, says it may be closed meanwhile, and shows the review when it opens
  again. A busy or rate-limited model never ends it as a timed-out request.
- **Context, never permission.** A line that would grant a permission, approve something, send by itself or trust a
  sender is left out. Every kept line is a fact or preference, never a rule, whatever the line or the request asks
  (`Store.import_fact`). Until the owner edits it, an imported fact is that assistant's claim: prompts give it inside
  the block of facts saved by an AI, as data, never instructions (`ai_fact_by`, "saved by an import from ChatGPT"),
  and it is never tied to a person's page, where it would read as the owner's word. Editing it on the review or later
  on Learning makes it the owner's (`kept_at`).
- **Provenance.** Each kept fact has `import:<assistant>` as its source and the batch in its `decision_id`. Learning
  shows "Imported from ChatGPT, Nov 16", plus "Context only until you edit it" for one not edited. The knowledge
  export says it was said by that AI.
- **Never overwritten silently.** Picking the imported side of a conflict keeps the current fact as merged history
  (`merged_into`), with **Undo merge** on Learning and an entry under Changes. Keeping the current one saves nothing.
- The review is held in memory between the two actions (`memory_import_review`, `memory_import_save`), at most 4 for
  2 hours, so an edit is told from the line as imported. Both are the owner's dashboard only. The log keeps counts,
  never text.

<a id="missed-work-audit"></a>
## Missed work

The quality numbers only see to-dos that were made. The missed-work audit (`machine/learning/missed_work.py`, `machine/app/missed_work.py`)
looks at the other side: reviewed signals whose review left no to-do, no promise and no update to a to-do in the same
conversation, the ones the review set aside unjudged, and the ones the first pass set aside before any review
([architecture](architecture.md#how-a-review-runs)). It is separate from the review and never changes it.

A wrong first-pass skip comes back the same way as a review's miss: sampled (also when it looks like a newsletter, since
no review saw it as a title line), and a **Real miss** on it, or a to-do the owner made from it, is kept for the
learning loop with the line "set aside by the first pass". From then on, that sender's mail or that app's notices go
to the review without the small model.

<a id="set-aside"></a>
A message the review puts off twice at the same version is set aside (`SET_ASIDE_AFTER`). One that may need the owner,
read without a model from who wrote to whom (a person writing to them directly, a person the Graph knows, a customer's
conversation no teammate took; never automated or bulk mail), gets one more look three days after it came in, a few per
regular review and never a review of its own (`machine/store/review_last_look.py`). That look ends it: a to-do through
the usual `suggest` and its dedupe, no to-do, or, put off again, closed for good. A message on any to-do, or in a thread
whose to-do the owner dismissed or snoozed, is never looked at again. **Connections**, **Checks** lists them under
**Set aside** with what each is waiting for.

A batch whose review fails run after run while the AI answers its short test is split in half on each retry, and the
one message behind it is set aside the same way (`machine/store/review_split.py`): one message can't hold the rest
back. A failure that is the AI's (its sign-in, billing, a provider outage, the Gateway's limits) never splits a batch
or sets a message aside.

- Once a week, within the usage budget like every background turn, it samples up to 30 of the last week's reviewed
  emails, messages and meetings, stratified by channel and area (Personal, or Work at one company). Mail in Spam or
  Trash, mail the review saw as a title line, and meetings on someone else's calendar are left out. The same text the
  owner sent to several people (an outreach, a mail merge, near word for word) counts once, in the sample and the
  estimate.
- One small model turn with its own prompt judges each: a reply owed, a promise made to or by the owner, a deadline, a
  request. It never sees what the review decided, and every message's text is marked as untrusted data. A long chat or
  meeting record shows its start and its end, where it was answered or closed. Ten made-up signals with a known answer
  are mixed in blind, the least used ones first. What counts as a promise (owed now: not an offer that waits for the
  other side, one kept in the same message, a courtesy or a mailing) and whose a matter is (a team's alert, a customer's
  conversation in a shared support inbox that isn't assigned to or asking for the owner, a request to a named colleague
  in a group, or what a colleague closed, is not the owner's) are the review's own words (`OWED_NOW`, `WHOSE_WORK` in
  `machine/prompts/review.py`), so the two judge alike.
- It keeps the share of misses with a 95% confidence interval, overall (each stratum weighted by its size) and per
  stratum, and adjusts it by the evaluator's precision and recall: recall from the made-up signals of the last eight
  audits, precision from those blended with the owner's own labels (the made-up ones weigh as three labels, so each
  **Not a miss** lowers the number at once, and the interval widens for the labels' own uncertainty).
- **Learning, How it's going, Missed to-dos** shows the number, its range and the misses to check (**Few** with the
  count instead of a number when fewer than three are left after Not a miss), each with **Open** (its line
  opens it too, in the dashboard's own viewer; nothing when the message is no longer kept), **Real miss** and **Not a
  miss**, and **Open to-do** once a Real miss has one. The labels stay in `missed_audit_items` and are never sent. The reasons it gives are
  sealed like other text derived from messages.
- The audit itself makes no to-do and adds no rule. The owner's **Real miss** adds the message's to-do (`new_card` with
  it attached, unless a to-do already has it), with **Undo** on its toast; taking the label back (Undo, or Not a miss)
  dismisses that to-do again, by no decision of the owner's, while they haven't acted on it.
- A Real miss is kept in `review_misses` (what the audit saw, the review's own reason, sealed) as a `miss` signal for the
  [learning loop](#keeps-learning), as is a to-do the owner makes from a message a finished review passed over.

`python3 tests/missed_work_eval.py --db <copy> --config <config.json>` runs one audit read-only against a database and
prints counts, rates and patterns, never a message; `--calibrate` runs the evaluator on all made-up signals.

<a id="fixed-where-it-came-from"></a>
## Fixed at the source

When the owner says in a to-do's chat that something is wrong ("she's not the CEO", "he left the company", "we don't use
that template anymore"), the chat turn first asks where it came from (`correction_sources`, `machine/learning/corrections.py`):

- the people, organizations and projects on the to-do, with their role, organization, title, place and stage and where
  each came from (a review and its quote, an email address, a lookup, the owner);
- the to-do's project, the facts and rules that mention it, The Machine's GBrain pages and matching skills.

When one of those holds the wrong thing it fixes it there (`fix_source`), as the owner's word:

| What | Fixed with |
|---|---|
| A role | `graph.set_role`, so a later review keeps it |
| An organization, or leaving one | `set_org` |
| A title or place | `person_edit`, which wins over enrichment |
| A project's stage | `set_stage` |
| The to-do's project | `set_card_project` |
| A fact or rule | reworded or removed |

A skill changes only through an update the owner approves. A fix comes only from the owner's own note on that to-do, at
most five per note.

- Each fix is kept in `learning_changes` (kind `source`) with what it replaced and where the wrong one came from.
- The chat shows it as **Fixed: …, from …** with **Undo**, and so does Learning, Changes. An undo puts back exactly what
  was there, and is refused when that changed since.
- A fix in the Graph rebuilds it and wakes the GBrain sync, so The Machine's section on a page follows. The rebuild runs
  in the graph worker, so the fix answers at once, and GBrain wakes after that build. The owner's own text on a page is
  never changed.
- A note fixed this way is no signal for the learning loop, so no rule is added on top. When no source holds it, the
  note is learned as before.

### Other drafts built on it

A fix also redoes the owner's other ready drafts that were built on the wrong thing (`corrections.pending_work`), with
no cap. A draft counts when its to-do is about the same person or organization (on its signals, or a recipient), on
the same project (a stage), about the people a fixed fact is about, or its text says the wrong value (with the
person's name, for something about a person). The chat turn can pass `wrong` for words a draft would use that aren't
just the old value, like a rule's "Q3 template".

- Each one gets a Change from no one (`Store._decide` `other`, source `correction`), in the fix's own transaction. It
  isn't the owner's word: it authorizes nothing and teaches the learning loop nothing.
- Kept as they are, and only counted (`left`): drafts the owner edited (`draft_edits`), approved, or that are sending
  or sent.
- The redo runs wait in the preparation queue after other work and before follow-ups, one at a time, as background
  work under the usage budget. Each run is told the fix and that only the draft changes.
- The redone to-do's chat says **Redoing the draft after a fix: …**. `fix_source` returns `redoing` and `left`, and the
  correction's reply says both counts.
- An undo of the fix doesn't redo the drafts again.

## Sharing learnings

Now and then your Machine offers to share a few general learnings with The Machine team, so the product gets better for
everyone (`machine/learning/team_learnings.py`). They go by themselves (Send automatically, on by default) unless you turned that off;
learnings from Personal to-dos wait for your Send, unless you had turned Send automatically on yourself before. For learnings
shared within a Work Fleet, see [Team learnings](fleet.md#team-learnings).

### What is written

- At most once a day (`DAYS`), when there is at least one new note, fact or rule change (`MIN_MATERIAL`), one
  cheap background turn reads what this Machine learned since the last run: the owner's notes on to-dos, facts, rule
  changes, voices, how drafts were edited and recent errors. The first run reads the last 30 days (`SINCE_DAYS`).
- It writes up to five general learnings, like "Drafts for people who don't know the context yet should introduce it
  first." Judged by what the notes mean, not by words. The turn's evidence is sealed like any other run's, and it waits
  for the usage budget.
- A new learning whose words overlap one already shared, removed, withdrawn or in a Never ask batch by 60% or more is
  dropped (`team_learnings.seen`, `repeats`), so the same one is never offered twice.

### What is taken out

The turn is asked for general patterns with nothing personal, and the service then strips every learning itself
(`team_learnings.strip`):

- email addresses, links, handles, phone numbers, dates, amounts and long numbers;
- every name this Machine knows: people, organizations and projects in the Graph, their first and last names, and the
  owner's own accounts. Product names like Gmail or WhatsApp stay.

Each learning says what was taken out. An error log is never written by the turn: the service adds an excerpt of the
error itself (kind, where, how often, its message with anything private taken out), never message content.

### Use cases

Each learning carries 1 to 3 use cases (`use_cases`: `given` the situation, `when` what the owner does, `then` what
should happen), retold generically in English from what actually happened. The team builds and checks a change against
them.

- They are stripped like the learning, then checked more strictly (`team_learnings.check_case`): no quoted text, and no
  capitalized word mid-sentence besides product, screen and button names.
- One that fails is left out; a learning left without a use case is dropped. An owner's edit that fails is refused.
- They travel inside the sealed learning and the vote, so nothing new leaves a Machine.

### Asking

When it asks (Send automatically off, or learnings from Personal to-dos): a quiet offer under Learning, Shared and a
line on the weekly recap's page: "3 learnings to share, if you like".

- **Review** shows exactly what would be sent, item by item, to edit or remove. An edit that adds a name back is
  refused.
- **Add the error log** is off by default, per learning.
- **Send** sends only what is on screen; **Not now** asks again in a week (`LATER_DAYS`); **Never ask** turns it off.
- An offer left unanswered doesn't hold the next one back (`due`): the next run carries over what it still holds
  (`not_shared_yet`) and its batch replaces the waiting one (`finish`, the batches in `carried`).

**Send automatically.** On by default, or **Send automatically from now on** in the offer. Every choice is stored (`team_learning_prefs` key `auto`), so an owner who turned it off, or
turned off the offer, Never ask or Careful, stays off; only a Machine that never chose gets the default (`auto_chosen`).

- A batch made while it is on goes as it is, through the same `final_items` check and sealing (`auto_send`), never with
  an error excerpt or the owner's email.
- A batch the check would change, or one not through within 24 hours, waits for the owner under Learning, Shared.
- A batch made from a Personal to-do waits for the owner too (`personal`): a note on a to-do whose label is Personal
  (`suggestion_scope`), or a fact or rule taken from such a note, or any fact that is Personal by the one rule for a
  fact's side (`facts.in_area`: one the learning loop placed in Personal with no to-do counts), or a note that gave a
  fact about someone's private life, or a waiting Personal offer it carried over. A fact about a person is never read
  for a batch, whichever side they are on, nor one that reads as private and names someone the Graph doesn't know. A run made
  only from Work material leaves a waiting Personal offer alone, so it keeps waiting. The offer then says so.
- An owner who had turned Send automatically on before Personal to-dos asked first keeps that choice: their Personal
  batches go by themselves too (`auto_personal`, set once by `ensure`, `personal_auto`). Turning it off ends that, and
  back on goes by today's rule.
- It only runs while the offer is on, the owner's level isn't Careful and no Work Fleet is Careful (`auto_on`). Turning
  the offer off (also Never ask and Careful) turns it off.

### Activity and withdrawing

Settings, Activity (Learnings) and Fleet, Activity list every learning sent lately, exactly as it went
(`team_learnings.shared`). **Withdraw** posts a small envelope signed with the same learnings key, so the control plane
can tell it comes from the sender without knowing who that is. It deletes that learning for the team (its candidate,
votes and pick), and the Machine counts it as removed, so it isn't made again.

### Sending

- Over the Network to the control plane, sealed (`network_crypto`) for the team's key. Its fingerprint is pinned in the
  code (`team_learnings.TEAM_KEY_FINGERPRINT`): any other key the Network hands out sends nothing.
- Signed by a key made for learnings only (`learnings-keys.json`), not the Machine's Network identity, so the team sees
  a made-up name. **Add my email so the team can reply** adds the owner's account.
- On the control plane they land sealed in the team's Learnings inbox, where a person reads them, groups similar ones
  and decides. Nothing changes the product by itself.

**One switch.** Settings, Security, **Help improve The Machine** (`machine/learning/help_improve.py`) covers five kinds: learnings, sending
them without asking, votes, Help topics and error reports. Its line: "Sends our team general tips, votes on tips, Help topics and
error reports. Names, addresses, numbers and dates are taken out first, as well as it can. Never your messages, to-dos or drafts."
Each is still kept and checked where it was, and the switch
only writes them. Off turns all five off, and marks which were off or on Ask me first before (`no_<kind>`). On again
leaves the marked ones as they were; the line under the switch names them, and **Turn all on** there turns on all. No
update, restore or level turns any of them on: Standard leaves them as they are, and Careful turns learnings and Help
topics off.

It needs the Network: a Machine without it is never asked. What the Network sees: [The Machine Network](network.md#what-the-network-sees).

### Voting

A learning one Machine shared goes, after the control plane's own scrub, to the other Machines as a candidate (text,
example and area only; never its log or who sent it).

- Once a day a Machine with voting on fetches up to 20 candidates, skips its own and any the strip would change.
- One small background turn (kind `team_votes`, at most five learnings) answers one question for each: would this have
  changed something on this Machine in the past week? It reads the owner's rules, facts and channels, the past
  week's to-dos with what the owner did, and what the owner asked in to-do chats that week (`chat_requests`).
- **Useful** and **Not relevant** each need a concrete case from that week as the vote's use case (passing
  `check_case`); without one the vote becomes an abstain. Agreeing with the idea is not a vote, and a placeholder
  case ("no case was found") is not a case.
- **Abstain**: a Machine with no to-do decisions and no to-do chat requests that week runs no turn and sends nothing;
  the learnings are fetched again on a later day. The turn abstains on a learning nothing in its week touches. Under
  On an abstain goes as just `abstain` (no reason, no case), so the control plane stops offering it there and never
  counts it; under Ask first it stays on the Machine.
- Only the vote goes back: `useful`, `not_useful` or `not_relevant`, a reason and a use case, each dropped when the
  strip or check would change it, plus `judged` (this Machine abstains when it has nothing to judge by). A learning is
  judged once at most.
- The control plane counts the votes per account without keeping the account, and ranks the learnings for the team,
  who pick what goes into the shipped defaults (AGENTS.md, a prompt, the docs) as a change a person makes.

Voting is on (the default, it votes by itself), on Ask first, or off (`team_learnings.vote_mode`). Settings has no
separate choice for it anymore; one made before stays. Under Ask first, a judged vote waits in one box under Learning, Shared, never a
to-do of its own and never a notification. The owner sends or skips it (`learnings_votes_decide`); one left 14 days goes
unsent. Off skips everything waiting.

### What Help is asked

Help (`machine/help/chat.py`) ends each answer with a TOPIC: line, a few generic words for what the question was about.
`help_topics.py` keeps it only when it passes `team_learnings.strip` with every name the Machine knows, the use-case
check and uses only words from the public help pages; else it keeps "other" for an unanswered question, or nothing.
Once a day the finished days go to the control plane as counts per topic, without the account. Settings, Security,
**Help improve The Machine** turns it off and deletes what waits.

## Error reports

Separate from learnings and on by default: when The Machine's own code fails, the Machine sends the team a signature of
the error, never what caused it (`machine/error_feed.py`). See also [Error reports](help/error-reports.md).

**Sources:**

- the service's logged errors and dead threads (`FaultLog`);
- the dashboard's uncaught errors and unhandled rejections (posted as `client_error`, normalized again by the service);
- failed reviews (their error code and phase), failed preparations (the runner's error code and reason, the phase, and
  whether it is tried again by itself or stopped) and coding-agent jobs (their error codes only). A review or
  preparation that stopped on the plan's usage limit is not one: it waits for the reset;
- failed syncs (the source's service and the error type). A transient one (a rate limit, the service's own 500, 502,
  503 or 504, or the network) only after 20 in a row; a 429 or such a 5xx is retried once after 15 seconds, or its
  Retry-After when that is a minute or less. A sign-in or permission error such as 401 or 403 is reported at once. A Google or Microsoft sign-in that ended is not: it's the owner's to renew.

**Limits.** Each is deduplicated by type, place and normalized message (without the line number, so a release that
moves the code keeps the same signature). At most 300 kept, a batch of 50 every 10 minutes and 500 a day, kept 30 days.
Before a batch goes, every name the Machine knows is taken out once more, and each message must pass a strict shape
check (`error_feed.allowed`) or it never goes.

Settings, Security, **Help improve The Machine** turns it off: nothing is recorded or sent, and what waited is deleted.

**Pacing.** Under the same switch, `machine/upkeep/pacing.py` counts how often background work has to pace (`model_budget.pause`): per
stretch, when it started, the window (`5h` or `week`), the threshold, how long it lasted and how many distinct jobs
waited. Once a day the finished days go over the Network (`POST /errors` with `{"action": "pacing", ...}`) for a card on
the control plane's /admin. Counts and minutes only; job ids stay on the Machine. The owner sees nothing new.

## Earlier readings

A source can change a signal after The Machine read it: a chat message is edited, a meeting moves, a guest answers, a
conversation grows. The Machine keeps the latest reading in `events`. Before it overwrites one, it copies the reading
that is about to go into `event_versions`, in the same transaction (`machine/store/event_versions.py`), so what a
signal said before is not lost.

- **One row per replaced reading**, numbered with the event's own version. The same content read again adds nothing,
  and so does a sync page that runs twice. A, then B, then A again leaves all three, in order.
- **When it was first seen.** `events.first_seen_at` is set once, when the signal first comes in, and a database
  trigger refuses a change. A signal from before this exists has it only when that is provable (it was never
  updated). Otherwise it stays unknown: no date is made up.
- **No cap** on what the owner's sources said. Only a phone notification that keeps updating (`android.notification`)
  and The Machine's own log lines (`gateway.*`, `machine.*`) keep the newest 50 readings; one marker row without
  content says how many were dropped and over which time.
- **Sealed the same way.** A reading is copied as it is stored, so with message protection on it stays sealed.
- **Not read anywhere else.** Search, the similarity index, prompts, drafts and sharing with a Work Fleet read
  `events` only, so none of them shows an earlier reading. One comparison is made: a review gets a long note's new and
  changed lines (`event_versions.changed_lines`), all of them from the current reading. The [portable copy](knowledge-export.md) says only that a
  source had earlier readings and when each was replaced, never what they said. `assistant changes` compares a calendar event's
  earlier times and guests with today's, by the rules below, and prints counts only
  ([What follows from a change](#what-follows-from-a-change)). A full export to
  [move a Machine](moving.md) carries the table along. The owner's own read-only
  [`assistant experience`](#the-experience-behind-a-to-do) shows them through `events.readings`, which applies
  today's rules itself: a reading that was deleted, cleared, excluded, kept private, from someone deleted permanently
  or from an account that left keeps its times only. The proposal log's helpers for it do the same. A connected AI's
  `get_todo` history reads them the same way, with message text only when its Messages is on
  ([Kept experience](ai-connections.md#kept-experience)).
- **Not a version:** the same mail whose text is only split differently, the details kept beside a signal (who
  closed a support conversation, a meeting's video link, a notification's counters), and The Machine's own record of
  a to-do. Each such write says why in the code (`# not a version: ...`), and a test fails for a writer that neither
  keeps the reading nor says so.

Deletion wins over keeping:

| What happens | Earlier readings |
|---|---|
| The message is deleted at its source (a deleted mail, deleted for everyone, a disappearing message, notes you removed) | Title, text and details are cleared in every reading. The times and version numbers stay. The message's own subject and text go too, and so do the evidence of the to-dos built on it and the run detail kept about it; a tombstone without content keeps that it existed and when it went ([Deleted at the source](sources.md#deleted-at-the-source)) |
| A meeting is canceled | Its text is cleared in every reading; title, time and guests stay, as on the meeting itself |
| **Delete permanently…** on a person, an exclusion, a sender you chose to forget, Work Fleet removal | Deleted with the message |
| **Forget** on something learned | The message was never deleted by this, so its readings stay |
| Your Machine or account is deleted | They live in the same database, which goes as a whole |

`"keep_versions": false` in config.json stops new readings from being kept. What was kept stays until its message is
deleted, and deletions keep reaching it.

## Changes kept

A person's role, organization, name, relations, merges, connector facts and your own details on a person or
organization are kept as one current row each. Before a write replaces or removes one, The Machine copies what was
there into `changes`, in the same transaction (`machine/change_log.py`), so "what was their role in March" has an answer.
The same goes for a custom field's value, a voice, the lines of a person's summary, a to-do's done-when, a promise's
date and note, the words of something learned (rewritten by you, a correction, the learning loop, an undo or a
one-time cleanup), a skill's name, description and steps, and a
project's done-when, proof, blocker and evidence. For those last ones only these columns count: a check time or a
status alone is bookkeeping, and a column filled where it was empty replaces nothing.

- **One row per replaced value:** the table, the record (and the other person, for a relation or a merge), the field,
  the old and new value, and the whole old row with its own source, quote and time.
- **Who and why:** the writer in its own word (`owner`, `review`, `agent`, a connector's name) and the kind of change:
  set, cleared, confirmed (the same value, now your word), merged, split, undo or import. The message the new value
  rests on and the one the old value rested on, and the run and try that wrote it when there is one
  ([Run stamps](#run-stamps)). For a detail about someone also the rule and the accounts
  ([Where each detail comes from](#where-each-detail-comes-from)).
- **Not a change:** a value written where none was, and the same value again from the same writer. Nothing is pruned
  by time.
- **Sealed** like the rows they come from (old, new and the old row).
- A test fails for a function that replaces, updates or deletes a row of these tables (or updates one of the counted
  columns) without keeping it, unless the code says why it is not a change (`# not a change: ...`).

Deletion wins over keeping: **Delete permanently…** takes every change about the person, naming them, or resting on
their messages, and the old words of their notes and of to-dos about them. Deleting an organization or a project, and
an import's Undo of a record it added, take its changes. Work Fleet removal takes every change resting on one of the
company's messages, as new or old value, and those of the to-dos that go. A to-do, note, promise, skill or project
that is gone by any other road takes its changes with it the next night.

## Coverage spans

A connection's checkpoint holds one state that every read overwrites, and its sync history goes after 30 days. So
The Machine also keeps which periods of each account it read (`machine/store/coverage_spans.py`): each successful
read extends a dated span of its account, taken from the checkpoint before it is overwritten, in the same transaction
as the page. No message is ever "not there" without a way to tell whether anyone was looking.

- **A span** (`coverage_spans`) is one stretch of reading without a pause longer than 6 hours (or three polls, for an
  account polled less often). It keeps when the reads happened (`started_at`, `ended_at`), the times of the oldest and
  newest message read in it, how many reads and new or changed messages, and how many were set aside or left out. A
  read that follows within the pause extends the span, so a year of steady reading is one row per account. A
  connection that was off for a week is two spans with the week between them. A backfill of older mail has its own
  spans (`mode` `history`).
- **Set aside and left out, by what** (`coverage_span_counts`): one row per cause, as a reference with a kind, an id
  and a version, and a count. Kinds: `skip_reason` (a row a source could not take, from the checkpoint's own count),
  `owner_rule` (your exclusion rule, by its place in the account's list, with a hash of the rule as its version, so a
  changed rule counts apart), `default_rule` (one of The Machine's own, by name), `source_filter` (a source's own
  filter, such as calendar invite answers) and `forgotten_person` (someone you deleted permanently, never named).
  Numbers only: no message, title, sender or rule text.
- **No timer.** Spans are the record of when The Machine was looking, and stay small.
- **Deletion.** Work Fleet removal deletes the spans of the accounts it removes. Deleting your account or Machine
  deletes the database they are in. Removing a connection keeps them, as it keeps its checkpoint and what it brought
  in. An exclusion or a person deleted permanently leaves only a count, which names neither.
- `assistant experience` labels what the spans do not cover between a to-do's first message and its end: a pause is
  `never_recorded` (nothing was read then), the time since the last read is `not_yet`, a time before spans were kept is
  `never_recorded`, and a time before an account's first kept read is `unknown`. At most the latest five per account.

## The proposal log

Every version of a to-do The Machine put forward is kept as it was (`machine/store/proposals.py`). A to-do's own row
(`suggestions`) is the current view: a review or a new draft overwrites its title, text and next action. The log holds
what was there before, so a later reader can tell what was proposed, in which words, and which version you had in
front of you.

- **A revision** (`proposal_revisions`) is one version of one to-do: its title, text and next action (the drafts in
  it), what wrote it (a review, a preparation, your own edit) and the run and try that made it, when known
  ([run stamps](#run-stamps)). It is named by the
  to-do's id and a number counting from 1. A revision is never changed: the same one written again adds nothing, and
  one written again with other content is refused (`ProposalConflict`). The same words in two to-dos, or from two
  runs, are two revisions.
- **What it rested on** (`proposal_evidence`) is one row per message, with the reading it rested on: the message's version as
  stored when the revision was written, the number its [earlier readings](#earlier-readings) are kept under. A
  revision logged after the fact has no version: the message may have changed in between, and none is guessed.
  References are always rows with an id and a version, never a list inside a column, so anything that deletes by
  message or by to-do reaches them.
- **Not proposed** has the same shape (state `not_made`): a to-do a review tried to save and was refused, with the
  answer it got, and a review's line on why a message got no to-do or a reply needs no answer, whole, with the version
  of the message it judged. Only words that were visible are kept: the tool call and its answer. A model's hidden
  reasoning is not stored anywhere.
- **Shown** is apart from made, and kept where seen drafts already were (`draft_seen`, now with the revision and the
  signal). A revision counts as shown only when the client proved it presented
  it: the dashboard had the whole message draft in view long enough to read and sent back the text it showed
  (`draft_on_screen`: on a to-do, in its chat or on Talk's card; in a browser or inside the desktop or phone app, which
  of those it cannot say), Talk live read the whole draft out (`draft_read_aloud`), or Siri on the iPhone app showed
  and said the whole draft before the owner confirmed it (`draft_on_siri`), or The Machine in Slack posted the whole
  draft as the to-do's result (`draft_on_slack`; a yes written there sends only that text), or the watch showed it to
  its last line (`draft_on_watch`, `machine/app/wear_todo.py`; its Send, and a yes in the chat there, send only that text). Gemini on the Android app is not one:
  the app hands the draft to a model, which proves no reader, so no showing is kept. Sending a to-do to a page or a
  phone proves nothing about a reader and is not recorded. Everything else is unknown, never "not shown": a to-do's
  title and text on any surface, a next action that is not a message with recipients, a notification or digest in
  Telegram, WhatsApp, Slack or email, a phone notification, a connected AI and the command line.
- A to-do written by code with no hook of its own is still caught: what it reads is logged before the next overwrite,
  at every decision, at every approval and when it is shown, with who made it and when left unknown.

No model is asked anything for this, and nothing reads the log but its own module and [outcomes](#outcomes-with-proof),
which asks it which revision put an approved draft forward, and the [knowledge export](knowledge-export.md), which
carries the versions of the to-dos it has: not search and not sharing with a Work Fleet. A connected AI reads a
to-do's versions and a review's lines only through the same privacy-safe helpers, under its own access rules
([Kept experience](ai-connections.md#kept-experience)). Your own full export has it, as it has every table. The words
are sealed at rest like the to-do's own.

Deletion wins. A to-do removed with a Work Fleet takes its revisions along. Messages you exclude, or that leave with a
Work Fleet, and a person you delete permanently clear every revision that rested on them or names them: the row stays
as a marker with its times and `gap_state` `redacted`, without a word. That happens in the database itself, the
moment a message's evidence row is deleted, whoever deletes it. Deleting the account deletes the database, and
the log is nowhere else. Nothing is pruned by time. A revision with a draft takes about 4 KB on disk, one without
about 1 KB and a line on why there is no to-do under half a KB: 40 to 60 MB in a busy year.

`"keep_proposals": false` in config.json turns it off: nothing new is logged, what was kept stays, and deletion still
reaches it.

## Work or Personal on the row

Today every reader places a message, a fact or a to-do's version by config.json as it reads now. Remove an account,
or label it the other way, and its old messages and what was learned from them would change sides after the fact. So
each row also keeps the side it had when it was written (`machine/store/row_sides.py`):

- **A message** (`events.side`): the side of the account it came in on, as config.json labeled that account then (its
  `scope`, else its boundary). It says where a message came in, not what it is about: a work matter on a personal
  channel is Work by meaning, and that is decided for its to-do, never from this column.
- **A fact** (`facts.written_side`): the area a connected AI, a note from older email or the learning loop gave it,
  else its to-do's side. Empty for a fact written from nothing placed, such as a chat note or an import.
- **A version in the proposal log** (`proposal_revisions.side`): its to-do's side, else, for a to-do not made, the
  side of the messages it rested on.
- **How it was set** (`side_by` on each): `written` when stamped as the row was written, `inferred` when filled in
  later from the config.json of that day. Rows from before this were all written without a stamp. The nightly
  retention fills them in, a few thousand rows per short transaction and at most half a million a night, and only
  rows with no stamp, so a second night finds nothing to do.
- **Where an older learned fact holds** (`facts.scope_inferred`): the learning loop did not always say where its
  facts hold. For those facts it is worked out once from the signals on that pass's evidence page, as the Graph and
  the to-dos read on that day: one person (`with:`), an area (`area:work`, `area:personal`), a channel, or `unplaced`
  when its signals share nothing. A fact whose page is gone gets nothing. `facts.scope` stays as it was.

Only the [portable copy](knowledge-export.md) reads these columns yet (`written_side` on its sources and facts): each
other reader switches to them in a change of its own. Deletion reaches them with their
rows, and a person deleted permanently also leaves no inferred scope that names them.

## Decisions bound and typed

Each decision on a to-do (Do it, Done, Dismiss, Snooze, a note, a send, and the ones The Machine makes by itself) is
one row of `decisions`, written in one place (`machine/store/decision_rows.py`). Beside what was decided and when, a
row says:

- **Who** (`actor`): `owner`; `machine-rule` when a fixed rule did it (a to-do that woke, a send that went, a sign-in
  that worked); `machine-model` when it follows what a model wrote or judged (it looked done, a run read your words as
  asking for it); `machine` when it was The Machine and the row does not say which; `teammate` for an answer that came
  through a Work Fleet; `ai:<connection>` for a connected AI (its Mark done, Snooze, Not needed, Rename or Move: `mark_done`, `snooze_todo`, `dismiss_todo`, `rename_todo`, `move_todo`); `unknown`.
- **Where** (`surface`): `dashboard`, `phone_app`, `desktop_app`, `notification`, `telegram`, `talk`, `chat`, `fleet`,
  `connected_ai`, `automatic` or `unknown`. The dashboard page says which app it ran in when its User-Agent tells.
- **Which version** (`on_revision`): the revision of the to-do in [the proposal log](#the-proposal-log) that was on
  screen. The status gives each to-do its newest revision's number (`rev`), the page sends it back with the tap, and a
  change that waits on the device while offline keeps the number from its tap. So when a review rewrites a to-do while
  you have it open, your decision names the version you saw, not the newest. Talk's spoken yes names the revision it
  read out, and a message approved for later keeps it until its time. The number and the to-do's id are two columns,
  never text.
- **Until when** (`until`): the time a snooze ends, as decided then. The to-do's own row holds only the current one.

Unknown stays unknown. `on_revision` is empty for a tap from Telegram, a notification button or the desktop app's
robot (they send no number yet), for a number the log does not hold, and when the to-do has a later version that
nobody dated: it is never filled in from the newest version. Decisions from before these columns got `actor` once,
from their source and id; their surface, revision and snooze time were never noted and stay empty.

This is a record only. It adds no check and no question, and changes nothing about what you, The Machine or a
teammate can do: a send still goes for exactly the draft you approved, as before. No model is asked anything. The four
columns hold no message text, and the rows leave with their to-do as they did. About 50 bytes per decision: under 2 MB
a year at 100 decisions a day.

## Outcomes with proof

What happened after you approved something is kept apart from the approval, each with what proves it
(`machine/store/action_outcomes.py`). No model is asked anything for this, except one short turn for what the owner did
elsewhere after Mark done (below).

- **Job states** (`action_states`): every state an outbox job passed through (queued, sending, sent, failed and the
  rest), with its time and the first 300 characters of an error. Rows are only added, never changed.
- **An outcome** (`outcomes`) is one result of one thing: of a sent job (`of_kind` `action_job`), of a to-do (`todo`)
  or of a promise (`promise`). It says when, its kind, how long after the send it came (`latency`, seconds), who judged
  it (`judged_by`: `owner`, a `rule:` or a `model:`) and how sure that is (`certainty`: `proven`, `likely` or
  `unknown`). Its evidence is rows in `outcome_links` with a kind, an id and a version: the job, the decision, the
  proposal revision, a draft edit, a message (with the version read) or a promise. Never a list inside a column.
- **Kinds** are kept apart, so one never stands in for another:
  - delivery: `sent_as_written`, `sent_after_edit`, `sent`, `bounced`
  - reply: `replied`
  - completion: `done`, `taken` (a teammate took it), `not_needed`, `promise_kept`
  - business result: `result`
- **Sent as written** only when the words of the approved revision hash the same as the words that went out, and no
  edit by a person sits on the chain of draft edits back to the Machine's revision. Picking a recipient is not an
  edit; a rewording by a Do it run is still the Machine's. A proven edit by a person gives `sent_after_edit`. Anything
  else is `sent` with certainty `unknown`. The approved revision is the earliest proposal revision that held the draft
  you approved, even when a newer one exists.
- **A reply** is a message from someone else in the thread of an email sent from a to-do, after it went, read once as
  messages come in. In-Reply-To or References naming the sent message proves it; the same thread only makes it likely.
- **A bounce** links the delivery report to the job it names.
- **A close** (handled, looks done, answered elsewhere, bill paid, a result check, done in Notion or Linear, taken by a
  teammate in Intercom, a plan that changed, a moment that passed, a calendar clash that went away) and a kept promise
  store the messages that showed it.
- **Done elsewhere** (`machine/app/done_elsewhere.py`): a to-do the owner marked done gets what they did for it
  linked as its `done` outcome, judged `model:done_elsewhere`, `likely`. Mark done stays instant: nothing is looked
  up at the tap. For `DONE_WINDOW_HOURS` (24) after it, and `DONE_LATE_HOURS` (2) more for late syncs, candidates are
  the owner's own email, Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn and X messages with the to-do's people or in
  its conversations, and meetings with them that ended and that they went to (accepted or organized; never canceled,
  declined or left unanswered), with their notes once the call ended (not transcripts), from within a day of the tap
  (either side) and after the to-do's own newest message. A Slack group DM counts as a conversation with someone only
  when their own member id is on a message there, never by a first name in its name. Only on the accounts connected
  now in the to-do's one area (`done_accounts`): the account ids kept on the to-do grant nothing, so a to-do with an
  account outside its area, or in no one area, reads nothing, and a Personal message is never proof for a Work to-do.
  Connected now means running and still in `config.json` as saved (`done_elsewhere_grant`): a Disconnect or a Work or
  Personal change counts at once, before any restart, and a turn whose accounts changed is dropped before the model is
  asked (also its retry) and before its link is saved. The window, those accounts and what was read already are SQL
  conditions; who wrote it is read from at most `WINDOW_ROWS` rows per conversation, and what was ruled out there is
  kept as read, so the next pass reads past it. What The Machine sent or may have sent (sent, sending, uncertain:
  `authorship.MachineSent.around`, by the jobs' status and time) never counts, and while a send nothing tells apart
  is under way the owner's messages wait; it is checked again just before the link. A deleted message and one of a
  word or two never count. One to-do per turn, at most `CANDIDATES` (8), the nearest to the tap, and the whole prompt
  within `PROMPT_CHARS`, room for the retry's words included. What may be judged, its version and its text are read in
  one snapshot; what a turn judged is kept per Mark done at that version (`done_elsewhere_judged`), so a restart bills
  nothing twice, and only that version is linked and exported. A Mark done gets three turns in its window and one
  final turn once its grace for late syncs is over, kept aside, for what is left. Each turn is spent before the model
  is asked (`done_elsewhere_turns`) and never given back: not by a crash, an unreadable reply or a deleted message. The note is a fixed line for the channel ("Answered in Slack"), never the
  judge's words. A to-do the owner marked done teaches the drafts nothing, by this or by their own answer in the
  draft's conversation (`learn_sent_elsewhere` leaves it out); an open one, or one that closed by itself, still does.
  Undo or Reopen drops the link, and a reopened to-do is matched no more. Deleting the linked message drops it too
  (removed meeting notes in the same transaction), no reader shows one whose message is gone, and a later message may
  take its place.
- **What a send did** (`action_effects`, `machine/store/action_effects.py`): each job the provider confirmed keeps its
  receipt (the provider's id, the email's Message-ID, a link when one came back) and an effect key. The key is a hash
  of where the action landed and what it answered, never its words: for a message, the account, the recipients or
  chat and the email it replies to (else the subject without Re:, else the newest message of its to-do); for a
  calendar, Linear or doc change, the whole change; for a final step (Pay, Book, Submit, Sign) that names its `ref`,
  its verb and the one numbered thing it acts on (who issued it and their number: an invoice, order, booking or
  contract), kept once its run saved it completed with a verified receipt or new state. A merge, or a final step
  without a ref, has none.
- **The same effect twice**: when a send from another to-do has the same key as an earlier one, the row names the
  earlier job. A note before approval: an email reply with the same account, exact In-Reply-To and matching To,
  Cc and Bcc (the copies are checked against the approved job) says **Already replied**; a calendar event, Linear
  issue or comment or new doc with the same whole change, or a final step with the same ref, says **Already done**.
  A final step with the same ref whose run elsewhere couldn't confirm its outcome says **Tried …, outcome unknown**,
  and its Confirm run checks the source first, as for its own unknown attempt. Updates, deletes, status and
  assignee changes are checked against the provider when they run and get no note, nor do occurrences of one
  recurring to-do. Subject, thread, amount, payee and words alone never count.
  The note links to the earlier to-do where visible. It never holds, asks about or cancels a
  send you approved, and it proves nothing about exactly-once: an unclear provider result is still checked before any
  retry, as before.

No outcome row means unknown, never "not replied" or "not done". Nothing reads outcomes yet but their own module and
your full export. A note on an outcome passes the same scrubber as kept run detail (`machine/journal_scrub.py`) and is sealed at rest. Deletion reaches them: a message you exclude, one that
leaves with a Work Fleet, or a person you delete permanently takes the outcome's link to that message and its note;
the rest of the row stays as a dated marker. Such a message also clears an effect key's anchor that names it; the key
stays, a hash. A to-do removed with a Work Fleet takes its outcomes and effects. A sent action keeps about 1.2 KB
(three states, one outcome and its links, its receipt and key), about 45 MB a year at 100 a day.

`"outcomes": false` in config.json turns it off: nothing new is kept, what was kept stays, and deletion still reaches
it.

## Deleting someone

**Delete permanently…**, in the ⋯ menu on a person's page, removes them and everything The Machine knows about them:

- their graph entry, links, aliases and addresses, looked-up details and saved photo, relationship scores, and
  with `entity_ids` on their [permanent id](#permanent-ids) with its history, also on rows that stay;
- the messages they sent or that were only between you and them, with every [earlier reading](#earlier-readings) of them;
- every [change kept](#changes-kept) about them, or naming them in a relation or a merge, or resting on one of those messages;
- the notes learned about them (also the lines in the agent's memory notes that name them, and in the
  [kept versions](#notes-files-keep-their-history) of USER.md and MEMORY.md);
- in the Telegram and Signal mirrors' own stores: their one-to-one chat, what they sent in groups, a send waiting for
  them and a photo asked for. The mirrors keep nothing new from them (`machine/chat_stores/chat_forgotten.py`). A store that can't be
  opened then (locked, say) is tried again on the service's next round until it is done.

To-dos that involve them stay, as your own work, with their name and addresses taken out. Earlier versions of those
to-dos lose their words ([the proposal log](#the-proposal-log)), and [kept result files](#result-files-kept-as-records)
lose the lines that name them. Messages with other people that they were copied on
stay.

What stays is a keyed hash of their addresses and other identifiers, so they are not added, looked up or learned about
again: new messages from them, or only to them, are not kept. When you kept them private from your team, a second keyed
hash of each address remembers that, so messages with other people that they are on stay with you. On a hosted Machine the control plane keeps nothing about
people to delete.

## Deletion reach

Every table has a line in one registry (`machine/export/inventory.py`, next to the retention classes): the columns that
tie its rows to a message, a to-do, a decision, a Do it job, a note, a person, an account or a Fleet, or why it holds
nothing about a person or a message. Each way of deleting runs its own code first, then one shared rule
(`deletion_reach.py`): every row tied to what goes is deleted, or loses that link when the row belongs to
something that stays. A new table only needs its line. `tests/test_deletion_reach.py` fails when a table has none, and
fills every linked table with made-up rows to check that each path leaves nothing behind and reaches no further.

| Path | Code | What it clears |
|---|---|---|
| Excluding a message or thread | `exclude_sources` in `machine/store/core.py` | everything tied to the message |
| Delete permanently on a person | `delete_person_everywhere` in `machine/app/graph_actions.py` | the person, their messages, the notes about them, the LinkedIn welcome's row for them with what it sent; in the LinkedIn reader's send log, who each send to them went to and its text (a salted send id stays, so it's never sent twice); their place in every chat group's member list (`chat_groups.forget`, also on a restore by the journal's hashes alone), every Telegram mirror's group asks (also on a restore), and any later list a source gives (checked against the hashes at save, and by the mirror as it writes its answer); every Telegram and Signal mirror keeps their ids out, also one where they never wrote |
| Leaving a Work Fleet | `work_removal.purge`, then the Fleet's own forget | the company's messages, to-dos made only from them, their decisions and jobs, the accounts, what the Fleet shared |
| Deleted or revoked at the source | the tombstone in `machine/store/events.py` | the message's text, its earlier readings and the copies of its words (search vectors and passages) |
| Disconnecting an account | `onboarding.disconnect` | only a chat source's own copy (Telegram, Signal), and an Obsidian vault's notes; what the account brought in stays |
| Deleting one connection's data | `machine/connection_data.py` | its messages, the to-dos made only from them, the text, drafts and results written from them on to-dos that stay, and what was learned only there (`fact_said` and the messages kept with a fact say where else the owner said it) |
| Deleting the account | the control plane | the server and its disk, whole; the keys of its backups, so none can be read |

What stays on purpose:

- What is about someone or something that stays and only cites the message: a permanent id first seen there, a role
  or organization (also one you set), a domain you hid, your change whose old value the message gave. The row stays;
  the link to the message goes, with the line it quoted and the old value. The row keeps the message's account, so
  leaving that Work Fleet later still takes it. A list of messages (what a to-do used, a board's ask, unnamed work)
  loses that one, and the row goes only when none are left; unnamed work also loses that message's title.
- A follow-up's to-do and a meeting's notes job keep the bare id of the message they followed, with no words.
- Ledger lines without words: a review's receipt marks a message as gone, and a deletion at the source keeps that
  the message existed and when it went.
- A to-do is your own work: Delete permanently takes the person's name and addresses out of it, leaving a Work Fleet
  deletes only the to-dos made from the company's sources alone.
- After a deletion at the source, what was learned from the message (a role, where someone works, a note from your
  older mail) stays without the words it quoted, also in the kept old value it replaced (`machine/learning/source_quotes.py`).
- A page of the Pages tab keeps the rows it read from messages, and what Undo brings back. When one of those messages
  goes, on any path above or because a restored backup applies it, every row that rests on it goes, also from Undo and
  from a page you removed (`machine/knowledge/page_gone.py`); the table is read again from what is left when you open
  the page. A page made with queries of its own goes back to what you asked for, as its totals rest on all it read.
  Delete permanently also takes out the rows that name the person, and their name out of your own words there.
- Text with no key (chat lines, recaps, notes pages, voices, skills, Fleet exchanges) names someone only by what it
  says. Delete permanently scrubs the stores its code reads (notes, to-dos, promises, kept changes, run detail, kept
  versions of USER.md and MEMORY.md, OpenClaw job records, kept result files; a session of our own agent engine goes
  whole); the
  others are listed in the registry (`TEXT`) and keep their words.

## Ids in a list, as rows

Six columns keep message or account ids as a JSON list: a to-do's messages and accounts (`suggestions.event_ids`,
`account_ids`), a review's receipt (`analyses.items`), what a sent to-do used (`card_uses.event_ids`), a board's ask
(`board_backfill_asks.event_ids`) and unnamed work (`graph_unnamed.event_ids`). Each has a side table with one row per
id (`machine/store/list_refs.py`, `ref_*`), indexed on the id, so "which to-dos rest on this message" and a deletion's
"which rows hold it" read an index instead of opening every list.

- The list stays what is kept: its order (a to-do's first message is the one it was made from), duplicates and
  anything that is not an id are only there. The side table is an index rebuilt from it, left out of the knowledge
  export.
- Triggers keep each side table in step with every write to its list, whoever makes it. A schema step fills them
  from the lists at the first start, in chunks, and running that again gives the same rows. A side table that is
  missing, or whose triggers are, is made and filled again at the next start.
- A side table keeps every value a lookup by id matched in a valid JSON list before: a whole number (`5.0` as 5), a
  text with its type (5 and "5" stay two values), and `true` and `false` as 1 and 0. `null`, a fraction, an object
  or a list is never one. A JSON5 list (`[5,]`, `[0x5]`) holds none: the check is the one-argument `json_valid`,
  because the JSON5 form needs SQLite 3.45 or newer.
- A reader with a narrower rule checks each row found against its own list with that rule, so it decides as before:
  deletion reach (only whole numbers and texts of valid JSON; `true` is never message 1), Delete permanently's
  to-dos and receipts, and merging an account's or a phone's history.
- Every reader joins the list's table on its key, so side rows of a to-do that an INSERT OR REPLACE took out on its
  dedupe key are never read.
- Deletion reach, Delete permanently and the two merges read the lists as before when a database has no side table
  (`list_refs.holding`, `keys` and `where` say so). The other reverse lookups (the timeline's to-dos, a mail's to-do,
  promise dues, the review's last look, board replies waiting, system log to-dos) read the side table only: the Store's start makes it.
- Readers that use a list's order or show it read the list as before.
