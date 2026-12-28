# Shared Graph

A Work Fleet shares its Graph. People, organizations, projects, boards and client email that one Machine knows show up on
every teammate's Machine, sealed Machine to Machine. The Network (the control plane) carries sealed blobs it can't read.
Nothing syncs with an outside CRM: everything lives in The Machine.

Code: `machine/shared_graph/core.py`, `machine/shared_graph/app.py`, `machine/fleet/trust.py`; on the control plane, `cloud/fleet_graph.py`. How the
Network seals and carries messages in general: [The Machine Network](network.md).

## Turning it on

The Shared Graph is **experimental** and off by default. Nothing goes until an admin turns on **Share the Graph in this
Fleet** (a signed `pause` statement; with no statement at all, sharing is off). Turning it on asks the admin to confirm
that the company may share this mail and has told its people.

A Fleet that shared before the switch existed stays on ([Migration](#migration)).

## What feeds it

**Per connection.** Each owner picks per connection (**Your connections**, `graph_connections`, kept in
`graph_conn:<fleet>`). The domain decides where each starts:

- A Work connection whose address is on one of the Fleet's own domains (`fleet_domains`, `machine/fleet/companies.py`)
  starts on: its owner's company domain, one at least two others in it share, and the ones you added as your company's
  too. The address you signed up with doesn't count by itself: in another company's Fleet, your own company's mailbox
  starts off.
- One at another company's domain starts off and says "Other company, not shared", whatever it is named. The owner can
  turn it on.
- One without an address (a code host, a social account) starts on only when it is named for the Fleet (`work:<Fleet
  name>`).
- Personal connections never go and have no switch.

Turning a connection off takes back what it shared, like an unshare.

**Required connections.** An admin can require every member's **Work email** and **Work calendar** (a signed `policy`
statement, `{t: policy, fleet, member, key, by, require: [mail, calendar], at}`; the newest from a confirmed admin wins,
so the Network can't make one up). Only connections on the Fleet's own domains can be required, and the admin first
confirms that the company has told its people. A required connection is on whatever the owner chose before, and shows
"Required by <Fleet>". With no `pause` statement yet, a `policy` that requires something turns sharing on
(`graph_paused`); an admin's Off still wins.

**Only what the owner took part in.** Mail and meeting notes a Machine sees through a shared CRM (a teammate's mailbox,
a meeting a teammate logged) never go from it (`secondhand`). They go from their owner's Machine, under that owner's own
choices, and never come back to them as a teammate's. A teammate's thread the owner is on themselves isn't shown among
the team's items in a page's Timeline (Mine · Team). Matching source identities count once before the Timeline is
filtered or paged. The owner's row keeps its actions and shows which teammates shared a copy. The sealed payload
carries a Fleet-keyed hash, never a raw source ID. Older shared copies without the hash stay separate until republished.
The hash helps match copies on read; it does not change who owns a copy or trigger a thread resend when the Fleet key
rotates after someone leaves. Remaining members keep the copies they already had.

**One line per event** (`machine/shared_graph/lines.py`). The same email reaches several teammates, and each Machine writes
its own line about it, in its owner's language. Each line goes with `k`, the message's own id hashed with the Fleet's
graph key inside the sealed record (teammates' Machines can match it, the Network can't; nothing new is in the clear),
and `lang`. The viewer's Machine shows one line per event: lines with the same `k`, or, from a Machine that sends no
`k`, lines from different teammates within three minutes on the same record. It picks the line in the viewer's
language, then one that says who did what, and names every teammate it came from ("via Sam, Kim, and Lee"). The
review writes each line as who did what, by first name: the whole thread goes to the team, so there is nothing to
hide behind a vague line.

Inside a connection that is on, each thread is still sorted ([Threads](#threads)), and **Keep private** on a thread or
record still wins.

## Threads

Each thread is judged on its own by the review, by what it is about anywhere in it (quoted earlier mail too), never by
word lists and never a whole company at once. Every verdict counts the same, whatever model made it. Classification is
best effort: the owner reviews the preview and corrects mistakes with Keep private. When unsure, nothing goes.

| Thread | Who reads it | What the team sees |
|---|---|---|
| **Client**: at least one person outside the company, at an organization on the Graph or with a work domain; also everyday work with a partner company, even one in the same market (an integration, a listing or link exchange, co-marketing) | The Fleet | The full email: body, from, to, date, and its attachments (up to 2.5 MB each; bigger ones show as "too large to share") |
| **Sensitive**: buying or selling a company, a merger, talks with a possible buyer, acquirer or investor (a first approach too), fundraising, board matters and investor updates, a valuation, a term sheet or LOI, a deal NDA, HR, hiring or recruiting about one person (the owner too), legal, health, own money, security (access, keys, tokens, vulnerabilities, incidents) | Only the people on it | Nothing in automatic sharing, not even that it exists. Sticky across reviews. A board or thread shared by name may include it |
| **Unsure**: probably client work, but not clear; a peer or competitor where what the two do together is unclear | The owner first | Nothing until the owner picks **Share with team** or **Share with…** in **Share these?** |
| **Internal**: colleagues only; everything in the company's own Slack, whatever the review said. Only Slack Connect (another company's member or a guest, from Slack's `is_ext_shared`, `team_id` and guest flags in `slack_members`) goes through the client checks | Only the people on it | Nothing. Never shared, also not by hand |
| **Other**: notifications, receipts, invoices, the company's own bills and support tickets with its suppliers, newsletters, cold pitches | The owner | Nothing |
| **Personal**: a personal account, or the review says it is personal | The owner | Nothing, not even that it exists. Sticky, and never by hand either |

**Labels.**

- Every thread on the dashboard has a small label, **Team** or **Only you**. One tap changes it. In chat the owner can say
  "keep the Globex thread private" and the assistant sets the same thing. A review never sets a hand choice.
- A thread no review has judged yet is **Only you** until one does. **Only you** by hand shares nothing about that thread.
- **Only you** by hand covers the whole conversation, also what arrives in it later: a mail thread, a Slack thread, a
  WhatsApp or Telegram chat, a LinkedIn or X conversation. A Slack direct message and a Teams one-on-one chat or channel
  thread are one conversation (`conversation_of`), though each message there is a thread of its own. It holds
  after the message it was set on is deleted. **Team** by hand on one of them ends it for all of it.
- A new client thread waits an hour (`HOLD`) before it goes, so the owner can still change their mind.
- **Unshare** on a shared thread takes it back ([Unsharing](#unsharing)). The copy says honestly that someone may have
  read it already.
- Two hand choices for the same organization ask once: "Always keep threads with X private?" (a rule).

**Rules before the review.** These come before the review's call and before a hand choice:

- Only accounts with a Work boundary for this Fleet. A personal account is never read for this.
- A thread with nobody outside the company is internal.
- Automated mail is never client: a thread where nobody on the owner's side wrote and every message comes from a system
  sender (bulk, no-reply, notifications, receipts, invoices, billing, relays) or was filed by the mailbox as an update,
  promotion, social, forum or spam message is **Other** (`automated_message`, `Scope.automated`), and isn't sent to the
  review. Once someone on the owner's side replies, the review judges it.
- People of the owner's own life never go: someone only in their Family or Friends, or someone they marked Personal. No
  record of them, and a thread with them on it stays Only you. A project they are on still goes when its board is shared
  (with its work lines only); they stay off it. Someone kept private by hand still keeps their projects home.

## Records

Work records are shared by default:

| Layer | What | Shared |
|---|---|---|
| Exists | "Sam knows Lee at Globex, strong, last contact 3d" | Already, through "who knows someone" |
| Record | Name, role, company, owner, project stage, next step | Yes, for Work people, organizations and projects |
| Picture | A small re-drawn logo or a person's work photo ([Person photos](#person-photos)) | With a record that goes |
| Timeline | One short line per message or meeting, written by the review | Yes, for client threads and meetings only |
| Raw mail | The email itself and its attachments | Client threads only |

- **A role** the owner said goes with the record. One the review read in a message goes only when that message is itself
  shared with that Fleet (`role` in `collect`): the same person can be another company's contact too. A role with no
  message on record goes with the record.

- **Who is on a meeting** (a calendar event, its notes or transcript) is its organizer, guests and host
  (`item_people`), on a board or not: they are in no from, to or cc. A client meeting on no board goes as its line on
  the Timeline only, never the meeting itself; one with someone kept private, only colleagues, or judged sensitive
  stays, and so does one that was canceled or the owner declined. A meeting room is no one (`graph.room_like`), so an
  outside room address doesn't make a colleagues-only meeting a client's. Nothing said in such a meeting is drawn on
  for the team either (`whole`, in `Fleet.team_gate`): no brief facts, promises in meeting context or learnings from
  it. It never makes a project go, nor gives one its next step, stage reason, to-dos, moves or description (`deep` in
  `collect`), nor a hand-off its team context (`line_only`). The history pass judges meetings the review never did, with their guests.

- **The record's owner** is the one picked by hand (`owner_pick`, a Work Fleet member id; `machine/people/crm.py`), else whoever in the
  team is closest. It travels only with a record that is shared anyway, and so do its own fields and tags
  (`machine/people/crm_fields.py`). For a record several members share, the closest one's field values win and the tags add up.
- **Keep private** on a person, organization or project shares nothing about it: no record, no timeline, none of their
  threads. It needs nobody's OK. Someone kept private on any message of a conversation keeps all of it with the owner,
  also the replies they are no longer on. A reply that went before this rule is taken back at the next share.
  Who is on a message is read from the message as opened, never from what SQLite sees of a sealed one (cc, a
  meeting's guests and the kind of chat are sealed), so this holds with message protection on. The choice
  outlives the record: someone who left the Graph (silent for over 400 days) stays private by every address they had.
  The same holds for people of your own life (Personal, Family, Friends). So does someone deleted permanently, by a [keyed hash](intelligence.md#deleting-someone) of those addresses, for mail from others that they are on.
  A to-do shared with a teammate or the family follows the same rule: it lists no message of such a conversation.
- **Held back:** colleagues (people at the Fleet's own domains) are never shared as records, and neither is a person
  whose reviewed threads are all sensitive.

**Only-you boards.** A board set to Only you (`boards.visibility`), and every project on it, is held back like Keep
private: no board, no record, no timeline, none of its threads, and no teammate's Team view shows it. A project can
differ from its board (`projects.visibility`; empty follows the board). Projects in an Only-you board suggestion are held
back while it waits to be saved. Switching a board or project to Only you takes back what was shared, at the next
publish. Each record passes one check before it is sealed (`Scope.shareable`). Code that shares anything asks
`graph.visible_to_team(db, node_id)` or `graph.hidden_project_ids(db)`.

**A project on a Team board** shares its record (name, board, stage, why, next step, organization, people) even before a
review has judged one of its threads, so the team pipeline shows every project on it. Its threads still go only as they
are judged.

- Its meetings, Zoom notes, Intercom conversations and chats (`Scope.team_items`) go by being on the board, whatever the
  review called them, except sensitive ones and chats judged internal (`CHAT_KINDS`). Only a board shared by name, or
  Team by hand, takes those.
- Each waits until the review has looked, and one just called client waits out `HOLD` like mail.
- Never one of a personal account or another company's, with someone of the owner's own life, called personal or
  automated, kept private, of an Only you project, or with only colleagues on it.
- A why or next step that came from a signal that never goes doesn't go either.
- Its description (`machine/projects/about.py`) goes only when The Machine wrote it and every message, to-do, promise or fact
  it cites went to the team, and each cited fact is Work by the one rule for a fact's side (`facts.in_area`) and
  about no person (one also about a person stays here, a work contact too, whatever to-do it was told on). The owner's own edit never goes.
- Its organization (`projects.org`) goes as a name and hashed domain only when that organization could go itself: one
  with a website, outside the Fleet's domains, not personal mail and not kept private. Linking a project to an
  organization never adds people, threads or timeline lines.
- An organization's logo goes with its record (and a project's organization) only when it is a LinkedIn company logo
  (`media.licdn.com`), where lookups find them. A teammate's dashboard shows it, or its own logo when it knows the
  organization, and drops any other address (`shared_graph_logos.team_logo`).
- A logo the Machine saved as the icon the organization's website names (a file here, never an address) goes with the
  organization's record as a small picture instead ([Logos from an organization's own site](#logos-from-an-organizations-own-site)).

### Logos from an organization's own site

Only for an organization record that goes anyway, by the rules above (`machine/shared_graph/logos.py`, `machine/people/logo_image.py`).

- **Pixels only.** The saved logo (PNG, or an `.ico` with PNG or BMP pictures) is decoded and drawn again as a new PNG of
  at most 64 by 64 pixels and 8 KB, so no metadata, text or anything hidden in the file goes. JPEG and WebP logos
  and SVG (can hold script) never go. A picture the owner set never goes.
- **No address.** The record carries the picture's hash (`logo_h`), never the site's address or domain; the domain
  stays hashed as before.
- **Once.** The picture itself (`logo_img`) goes only in the blob that first brings it to the recipients, or after it
  changed; the record's hash leaves it out, so a picture alone never makes a delta. All go again when the recipients or
  the key change, and weekly, so a teammate who caught up from a later snapshot gets them. At most 200 KB of pictures go
  in a blob; the rest go in the next rounds. A typical one is 0.5 to 6 KB.
- **Checked on arrival.** The receiving Machine accepts only an 8-bit RGB or RGBA PNG of at most 64 by 64 pixels and 8 KB
  with nothing but its image chunks and nothing after its end, within an exact amount of image data, and draws it again
  from its pixels before it keeps it in the teammate's record (sealed at rest, gone with the record). A record that comes
  again without its picture keeps the one the Machine has.
- **Served from the Machine.** The dashboard loads it from the Machine's own address (`api/person-photo`), never from
  anywhere else. Its own logo for an organization it knows comes first, then a teammate's LinkedIn logo, then this
  picture.

### Person photos

Only for a person record that goes anyway, by the rules above (Work only, never Personal), and the same way as a logo
from an organization's own site: pixels only, at most 64 by 64 pixels and 8 KB, the hash in the record (`photo_h`), the
picture (`photo_img`) once, after a change and weekly, within the same 200 KB per blob, checked and drawn again on
arrival (`machine/shared_graph/photos.py`).

- **Only from work sources.** A photo goes only when the Machine can tell it came from a work contact's look-up
  (`person_profiles`, tried when the photo was saved) or a contact photo from Slack, LinkedIn, X, Salesflare or
  Microsoft (`contact_photo_links.source`, saved when it was tried). A photo from WhatsApp or Telegram (`wa:`, `tg:`),
  from the Facebook birthdays import, or one whose source can't be told never goes.
- **Nothing from Google contacts.** Google's user data policy (Limited Use) doesn't allow handing what its APIs give to
  other people. A photo from Google contacts, other contacts or the directory stays on the owner's Machine, and so do
  the job title, company, phone and birthday read there (`person_facts`, which no shared record carries).
- **The owner's choice stays theirs.** When the owner took a person's picture off, or set one of their own, no photo
  of that person goes, neither theirs nor a found one.
- **JPEG and PNG.** A JPEG is read by a small decoder of its own (`machine/people/jpeg_image.py`: baseline and progressive, standard
  library only), at a reduced size straight away; pictures over 800 by 800 pixels are skipped. WebP doesn't go.
  Reading pictures has a time budget per round; one that waits goes in a later round without changing its record
  (the hash names the saved photo, keyed with the graph secret).
- **Shown here.** A teammate's photo shows for a person only teammates have (the Team view and their page). For a
  person this Machine knows, its own photo comes first; a teammate's fills in only when it has none and the owner
  didn't take it off.

## Shared by name

The owner can share a board with chosen teammates (**Share board…** on its ⋯ menu, `graph_board_share`;
`boards.visibility` `people`, the people in `share_people`), or one thread (**Share with…** on its label,
`graph_thread_share`).

**What they get** (`grants`, `Scope.granted`): the board's open projects with their full timelines. That is every thread
linked to them, sensitive ones (deals, M&A) too, and their meetings, notes, Intercom conversations and chats
(`ITEM_KINDS`, `Scope.board_items`), which count as shared by being on the board, without a review. Each project carries
its timeline (`TIMELINE_PROJECT` lines: a line per signal, its moves and its to-dos; a move or to-do only when every
signal it came from goes). A thread shared by hand goes whatever the review said.

**Never:** personal threads, people kept private or marked Personal, threads with only colleagues, or accounts the owner
hasn't selected in `graph_accounts`. Automated mail stays out when only its board is shared; an explicit thread share or
Team choice can override that.

**How it travels.** Teammates with the same grants get their own chain of records: a snapshot and deltas whose header
says `only` and carries the chain as `tag`. A thread only some get is sealed to them alone, also marked `only`.

- A Machine passes an `only` blob to nobody outside its `to` (`_graph_serve`), and refuses one passed on to it when it
  isn't in `to` (`graph_take`).
- A snapshot for the whole team goes first in each round and ends every older chain; the chains follow in the same round,
  so the newest snapshot for anyone is the one meant for them.
- Taking someone off, the board back to Only you, or a project moved off the board changes their chain: their next
  snapshot no longer lists it, and their Machine deletes it. A thread nobody gets any more gets the usual empty blob.

## The first share

There's no Start button: being in a Work Fleet where sharing is on is the choice.

- A Machine's first share goes `LOOK_OVER` (an hour) after it tells its owner once, on their phone or Telegram
  (`_start_notice`).
- In that hour every verdict not made by hand is sorted again with the current rules, and **What's shared** lists the
  client threads that would go, by organization, each with **Keep private**. **Share now** sends it at once.
- Admins see each teammate's state: sharing, not started, off, or taken out. A Machine that shared before goes on.

## History and limits

At the start a Machine shares all the Work history it has, not only recent mail, through the same labels: a history pass
(one model turn at a time, a batch of threads per turn) judges older Work threads no review saw.

- Threads go newest first, at most 1,000 blobs an hour and 18,000 a day per Machine (`PER_HOUR`, `PER_DAY`, under the
  Network's 1,200 and 20,000).
- Taking a thread or file back goes first in each round and has its own count (`GONE_HOUR`, `GONE_DAY`), so it never
  waits behind new shares.
- `share_out` keeps what went, so a backfill that stopped (a limit, the Machine off) goes on from there next round.
- Someone who joins later gets what went before by [catching up](#catching-up).

The weekly recap's page says, in one line: "214 threads shared with your team, 4 held back", which opens **What's
shared**.

## Who sees what

| | Member | Admin | Network |
|---|---|---|---|
| Records and timelines of Work | Yes | Yes | No (sealed) |
| Client threads | Yes | Yes | No (sealed) |
| Sensitive threads | No | No | No |
| Internal, Personal, Keep private, Only-you boards | No | No | No |
| Boards and threads shared by name | Only the people chosen | Only the people chosen | No (sealed) |
| Who publishes, when, how much | Yes | Yes | Yes (metadata) |
| A leaver's shared work | Yes, stays | Yes, stays | No |
| A leaver's other work mail | No | No | No |

## Dashboard

- **Mine / Team** on People, Organizations and Projects. Mine is the owner's own Graph; Team adds teammates' records.
  The Machine works the Team view out on each ask and keeps no finished answer, so what is no longer shared here is in none
  after that. People and Organizations ask for it without the boards (`part=lists`).
- A quiet **via Sam** under a record a teammate shared ("via Sam and Kim", "via Sam (left)").
- **Ask Sam** on a teammate's record or tile.
- **Team / Only you** on each thread on a record's page. Tapping it shows why it went (or didn't), **Unshare** or
  **Share with the team**, **Share with…**, and a link to **What's shared**. **Keep private** on a record.
- **Share board…** on a board's ⋯ menu: the Fleet's confirmed teammates, one line on what they get ("Robin gets these 12
  projects with their full timelines, deals too. Personal and other companies never go."), and **Share** or **Stop
  sharing**. The board's header says "Shared with Robin".
- **"Ada emailed them yesterday"** over the box of an Inbox reply, a to-do's draft and a new email
  (`machine/app/teammate_line.py`, `dashboard/events-teammate.js`): the last of the company to write to or meet that person
  was a teammate, in the last 7 days, in a conversation the owner isn't in. Only from what went to the whole team (never a
  blob marked `only`, which can be sensitive), from a confirmed member who still shares, on a Work account of that Fleet's
  company, with sharing on and data fetched in the last hour. Two Fleets at one
  domain: only the one the owner placed the account in (`_fleet_of`). A meeting only from its shared record with the
  teammate among its guests, never from a line alone. The dashboard asks again when `fleet.stamp` changes. Read on this Machine at the moment it is shown: no call, no
  model, no copy kept. Why there is no line is never said.
- On a teammate's client thread, its attachments open from the dashboard (served as downloads, never run).

**What's shared**, a pane per Work Fleet on the Fleet tab (also in Settings):

- with sharing off, only that nothing is shared (and how many threads the team still has, if it was on before), the
  connections and what is kept private: no counts or lists of what would go;
- counts per kind;
- the first-share look, with **Keep private** and **Share now**;
- **Share these?**: the review's unsure threads in groups of one kind, named by the review with a suggested choice
  (**Share with team**, **Share with…** chosen teammates, or **Keep private**), one tap per group, opened to untick
  threads;
- every shared thread with its why-line and **Unshare**, and what is kept private;
- for admins, **Teammates** (who shares, who hasn't yet, **Take out**, **Share again**) and the switch **Share the Graph
  in this Fleet**, which everyone sees.

**The Fleet tab's Team Graph box:** for admins, "<name> joined <Fleet>. Share the team's Graph with them?" and new devices
with **Not theirs**; for everyone, their own sharing state with **Choose connections**.

## Unsharing

Nothing a teammate holds is copied anywhere else: records, threads and files stay in `team_records`, `team_mail` and
`team_files` and are read from there when shown, never into the owner's events, search index or to-dos. Deleting those
rows deletes all of it. Taking back works these ways:

- **Unshare a thread** (by hand, a rule, Keep private on a record, or a later review that makes it sensitive): the
  owner's Machine sends an empty `mail` blob for its tag and one per file, sealed and signed per recipient, plus a delta
  whose thread list no longer has it. Each receiver deletes the thread, its files and the copies it keeps to pass on. The
  records' timelines are rebuilt without its lines. This also goes while sharing is paused or this Machine's sharing
  is off (`graph_take_back`): the empty blobs, and a delta that only takes away from the records as they were sent.
  Nothing new goes in those states.
- **A Machine that was away**: the mailbox keeps blobs 30 days, and each Machine sends a snapshot of what it shares daily.
  A Machine back after longer gets the newest list and drops every thread not on it. A copy passed on late by a teammate
  is dropped when it is older than the publisher's newest list and not on it.
- **Deleted at its source** (a mail deleted, a page no longer shared with The Machine; any source): the next round that
  changes or takes back records is a snapshot, not a delta, at most one every 15 minutes (deltas take the records back
  in between; later deletions go with the next snapshot). Teammates drop the older snapshot and deltas, so what the
  deleted signal said is never passed on to someone catching up later.
- **Turn off and remove shared data**: an admin's signed `pause` with `purged`. Every Machine deletes all it got from the
  Fleet, forgets what it sent and drops any older blob that still arrives. It is a trust statement, not a mailbox blob,
  so it reaches Machines that come back after any time. Once back on, each owner gets an hour to look it over again.

**Not taken back:** a member who stops sharing, or someone leaving, only stops what's new. What went stays with the
Fleet. Someone may already have read what was taken back.

**Someone taken out of the team's Graph** loses what the team shared with them, and only that. Their Machine does it
itself when it sees the admin's signed `remove` (`graph_taken_out`): the records, timeline lines, threads, files and
boards shared by name that came from teammates go, and so does anything still on its way. Their own mail, people,
organizations, projects and to-dos stay, also about the same people: what came from the team was never mixed into
them. A person or organization they only knew through the team disappears; one they also know themselves stays, as
their own data has it. To-dos already made from a shared item stay, as with any take-back. The `remove` is a trust
statement, not a mailbox blob, so it works while sharing is paused or off and reaches a Machine that was off whenever it
is back. To make it quick, the admin's Machine also sends theirs one empty blob (`graph_nudge`): the Network rings
their Machine, which reads the directory at once, so it is done within seconds when it is on. The blob carries nothing
and decides nothing: without a signed `remove` in the directory it does nothing, and if it is lost the next round
does it, within five minutes, since every round reads the directory again. They see one line in Activity. What they
shared stays with the team. Let back in, they get what the team shares now, each record and thread once.

## Someone leaving

- The directory drops them at once and every Machine stops sealing for them.
- An admin's Machine signs a `remove` for them, so a Network that later lists them again can't get anything sealed to
  them.
- Within a round the Fleet graph key rotates, so later blobs are sealed and hashed with a key they never had.
- What they shared stays with the Fleet, shown as "via Sam (left)". No other mail of theirs is kept for the company or
  sealed to admins.
- What they got from the Fleet is removed from their Machine once it sees it's no longer in the Fleet (`_graph_forget`,
  as `machine/work_removal.py` does for company data). What they already read can't be unread.
- Someone taken out but still in the Fleet loses what the team shared with them too, and keeps their own data (see
  Taking back). Nothing is sealed to them any more: their Machine removes it on the admin's signed `remove`.

## Threat model

**A compromised Network.** It can drop, delay or reorder what it carries, and see metadata: who is in the Fleet, who
publishes, when, how big, to whom, and how many threads each Machine shares. It can't:

- read: every blob is encrypted with a fresh key sealed (X25519) to each recipient Machine's pinned key;
- forge or change: every blob is signed (Ed25519) by the publishing Machine, and the seal binds the sender, the
  recipient, the kind and the blob id;
- replay an old blob as new: sequence numbers per publisher, checked by every receiver;
- add a member or a device: a Machine seals only to members confirmed by admin keys ([Trust](#trust-confirmed-members));
- bring back someone an admin took out: removal is a signed statement each Machine keeps;
- enumerate contacts: addresses inside records are keyed hashes (HMAC-SHA256 with the Fleet graph key, which the Network
  never has).

**A malicious member** can read what the Fleet shares with them: that's the point. They can't:

- write as someone else: a record carries its publisher, checked against the signature;
- overwrite others' fields: each Machine publishes only its own records; conflicts are resolved on each receiver
  ([Matching](#matching-and-conflicts));
- move a teammate's tile on that teammate's Machine: a stage move from a teammate shows as theirs on the Team board and
  never changes the receiver's own Mine board;
- get unselected Personal data, Keep private records or internal-only threads: those never go in a blob. Classification
  can be wrong, so this filter is not a cryptographic guarantee about what a message means;
- ask for more: there is no query; every Machine pushes what it shares.

**A malicious admin** can confirm a fake member. That is the trust root: admins are trusted, as in
[shared connectors](network.md#shared-connectors).

Out of scope: a compromised Machine of a member (it sees what that member sees), a compromised admin, traffic analysis.

## Trust: confirmed members

Shared connectors confirm admins by Machine keys: the owner's root, then admins vouched for by a confirmed admin. The
Shared Graph adds these statement kinds to `machine/fleet/trust.py`, each signed by a confirmed admin's Machine:

- `member`: `{t: member, fleet, member, key, by}`, after their owner's OK ("Share the team's Graph with <name>'s
  Machine?", with their key's fingerprint). Confirmed admins are confirmed members.
- `remove`: `{t: remove, fleet, member, by, at}`, when someone leaves the directory or an admin taps **Take out**. Each
  Machine keeps the newest per member. A removed member counts again only with a `member` statement dated at or after
  the removal (**Share again**).
- `pause`: `{t: pause, fleet, member, key, by, on, at, purged?}`: the **Share the Graph in this Fleet** switch. The
  newest wins. `purged` is when an admin last picked **Turn off and remove shared data**; every later statement carries
  it, so turning sharing back on can't hide a removal from a Machine that was away.
- `policy`: required connections ([What feeds it](#what-feeds-it)).
- `optout`: `{t: optout, fleet, member, key, by, asked, at}`, an admin's OK on a member's ask to stop sharing. It counts
  only from an admin other than that member, for their current key and that very ask. Members now stop by turning their
  connections off; old asks are still honored, and admins still see them ("<name> asks to stop sharing their Work with
  the team.").

**One decision per person.** An admin OKs a person when they join ("<name> joined <Fleet>. Share the team's Graph with
them?", or **Share with all**). After that there is no OK per device: a new key of a person already admitted is vouched
for by an admin's Machine by itself after 24 hours (`REKEY_HOLD`). During that time admins see "<name> has a new
Machine" with its safety number and can tap **Not theirs**, which keeps the key out.

An OK returns as soon as its statements are signed and sent. Sealing the team's Graph for them follows in the next graph
round; until then the Team Graph box says "Sharing with <n>…" (`sending`).

**Confirmed** means: in the directory now, with a key a confirmed admin vouched for, and not removed since. Pins are kept
between rounds, so a member vouched for by an admin who later left stays confirmed. A Machine seals only to confirmed
members and opens only blobs from them.

Residual risk: a Network that hides a `remove` from the start can keep other Machines sealing to that person for as long
as it also keeps them in the directory. The removing admin's own Machine stops at once, and once any Machine has seen the
`remove` the Network can't undo it there.

## Data model

On each Machine, next to the Graph:

- `share_threads(thread, verdict, line, with_name, hand, hand_at, event_id, account_id, at)`: the review's verdict per
  thread, its one line, and the owner's hand choice (team or private).
- `share_private(node_id, at, identifiers, by)`: Keep private, with every identifier the person has had since (a JSON list,
  written with the choice and after each build). `by` is set for someone who wasn't kept private by hand and
  whose record left the Graph: `side` for your own life, or the id of the organization you keep private. The line goes when they
  are back, or when you switch that organization's Keep private off.
- `team_records(fleet, member, rid, kind, body, at)`: what teammates shared, opened, one row per record.
- `team_mail(fleet, member, tag, body, at)`: client threads teammates shared, opened.
- `team_files(fleet, member, tag, name, mime, size, data, at)`: their attachments.
- `team_asks(fleet, member, off, asked, at)`: members' asks to stop sharing.
- `team_blobs`, `team_pending`, `team_wants`: blobs kept to pass on, blobs waiting for their sender's confirmation, and
  catch-up asks.
- `share_out(fleet, kind, key, hash)`: what this Machine published, to send only changes and to go on where a backfill
  stopped.
- `fleet_meta` keys: graph keys by version, sequence numbers, cursors.

With message protection on, teammates' records, mail, files and the review's lines are sealed at rest with the message
key, like the owner's own mail (`message_seal.DERIVED`).

A record (JSON, inside a blob):

```
person:  {r, t: person, name, name_hand, role, role_hand, org: {name, d}, ids: [hash], d, photo_h + photo_img?, score, last, timeline: [{at, line}]}
org:     {r, t: org, name, role, role_hand, d, logo | logo_h + logo_img?, score, last}
project: {r, t: project, name, board, board_seen, stages, stage, stage_hand, stage_at, why, next, about, org: {name, d, logo}, people: [hash], score, last, timeline}
mail:    {tag, subject, messages: [{at, from, to, cc, body, attachments: [{name, size, mime, file | too_large | unavailable}]}]}
file:    {name, mime, data}                                   (one attachment; `file` above is its tag)
ask:     {off, asked}                                         (a member asks to stop sharing, or not any more)
```

`r` and `tag` are HMAC(publisher secret, local id): stable per publisher, meaningless to others. `ids` and `d` are
HMAC(Fleet graph key, address or domain), under each of the newest few key versions the publisher holds, so two
teammates still match while a new key version reaches everyone. `score` is the publisher's closeness by the shared messages alone: a private chat never moves it. `board_seen` is
`team` when the project's board is the whole team's and `people` when it was shared with chosen teammates by name (never
who else has it): the board's header says so on a teammate's Machine.

## Sync protocol

A **blob** has a header in the clear and an encrypted body:

```
header = {v: 1, fleet, from, id, seq, kind, at, to: [member ids], kv, tag?}
kind   = key | snapshot | delta | mail | file | ask
body   = AEAD(DK, json)                  DK: 32 fresh random bytes per blob
         HKDF-SHA256 -> encryption and MAC keys, HMAC-SHA256 counter stream, MAC over header + nonce + ciphertext
sig    = Ed25519(publisher, "tm-shared-graph/1" + header + sha256(ciphertext))
wraps  = {member: seal({dk, h}, publisher, member, {p: graph, k: kind, f: from, t: member, r: id})}
```

The seal is the Network's own (`network_crypto.seal`). `h` is the hash of header and ciphertext, so a wrap can't be moved
onto another blob.

### Kinds

- **key**: from a confirmed admin, the Fleet graph key `{kv, key, at}`. The first confirmed admin Machine that finds none
  makes one. Any confirmed admin seals it again for a newly confirmed member and makes a new version when someone it was
  sealed for left. Receivers keep every version and match with all of them; publishers use the newest. Each version is
  dated when its admin made it (`at`, never later than the blob), so when two admins made one at once every Machine
  takes the same newest (then the higher `kv`) and hashes the same message the same way.
- **snapshot**: all of a Machine's shared records and the tags of its shared threads. Replaces what came before from that
  Machine. Sent when the recipients or the key change, and daily.
- **delta**: changed and removed records since the last blob, with `prev` (the previous seq). A receiver that missed one
  waits for the next snapshot.
- **mail**: one client thread, by `tag`. A newer blob with the same tag replaces it; an empty one removes it. A receiver
  drops mail whose tag isn't in the publisher's latest snapshot.
- **file**: one attachment of a shared client thread, by `tag`, up to 2.5 MB. A sensitive or private thread's files are
  never even read. Removed (an empty blob) when its thread stops being shared.
- **ask**: a member's ask to stop sharing, or that they withdrew it. Only admins' Machines act on it.
- **want**: a Machine asks its teammates for what it missed ([Catching up](#catching-up)).

### Publishing and receiving

A round runs every 5 minutes (`ROUND_EVERY`): the directory, keys, an admin's remove or pause, and fetching what
teammates sent. Reading every shared thread and publishing runs every 30 minutes (`PUBLISH_EVERY`,
`shared_graph_since.publish`), since a new client thread waits out its hour anyway. It runs at the next round instead
when:

- the round is forced: a member OK, **Share now**, an admin's remove, an opt-out;
- the owner chose something: a thread's Team or Only you, **Keep private**, a sharing rule, who a board or thread is
  shared with, an Only-you board or project and its messages, a connection, who is Personal, Family or Friends. A round
  that is still sending threads (a first history) looks for this every 15 seconds and ends, and records have room of
  their own on top of the hour's and day's budget, so what is kept private never waits for that history;
- a thread that went is now kept back: Only you by hand, or the review's call is no longer client.

So taking something back still reaches teammates within a round. Each Machine fetches with a cursor. The Network's
inbox reports the newest wrap cursor (`graph=`), so a Machine fetches only when there is something new for it.

A round reads its messages and graph again only when something it reads could have changed since a round that sent
everything (`machine/shared_graph/since.py`):

- Nothing changed: it reads and sends nothing. It checks change counters on the tables the last read used
  (`machine/stamps.py`). For messages, people and links, the counters skip what a publish never reads: the review's
  bookkeeping, a person's live status, a link's strength. The check also covers the hour, the threads still in the hold,
  keys, grants and recipients.
- Only strength moved in your own Graph (it fades with time): the records from the last read stand. At most 3,000 people go,
  the closest by what the team may see.
- Anything else, the daily snapshot, a round that couldn't send everything, or a restart: it reads everything. Who gets
  what is decided by the same rules either way.

Which threads are automated mail, and which have someone kept private on them, comes from every message of the Work
Fleet's accounts. What's shared and a publish compare each message's stored text with a digest kept in memory and open
only the stretches of messages where something changed (`machine/shared_graph/messages.py`). A change to who is private,
the accounts, the company's domains, your addresses or the rules themselves, or a restart, opens all of them again.
At most 4 MB is kept, for a million messages or so. For a larger mailbox nothing is kept, and each read opens every message.

Passing blobs on to a teammate who [asked](#catching-up) lists this Machine's copies again only when one came or went.

A receiver opens a blob only when:

- the sender is a confirmed member and the signature checks with their pinned key;
- the wrap opens and its `h` matches;
- the seq is newer than the last one taken from them;
- the header's fleet and `to` include it (or a confirmed teammate passed it on, for a catch-up).

A blob from someone not confirmed yet waits in `team_pending` and is tried again each round for 7 days.
The receiver prepares one blob at a time before taking the SQLite write lock. At commit it checks the Fleet's
membership and purge state and the publisher's sequence and mail it used. Another publisher's records and mail don't
interrupt it. If preparation is stale, the fetch stops before that blob without acknowledging it or later blobs.
The next fetch starts there again so a withdrawal still has its predecessor. Each blob commits with its sequence and
the visible rows it changes, so an interrupted page can replay without adding a second copy.

### The Network as a mailbox

Everything stays on the Machines; the Network only passes blobs on. A receiver acks what it took and the Network deletes
its wrap. A blob goes once every Machine it was sealed for took it; anything nobody took goes after 30 days.

There is no storage cap, only a limit per blob (4 MB) and on what a Fleet has in flight (500 MB). At that limit the
oldest of whoever has the most waiting goes first. The Network checks what it can without reading: the sender is a Work
member, `to` and the wraps name current members, `key` blobs come from an admin, sizes and rates are within limits.

### Catching up

Each Machine keeps the blobs it has as their publishers signed them (`team_blobs`: the last snapshot and the deltas
since, and the newest of each thread and file), so it can pass them on.

- A Machine that was away longer than 30 days, or one just confirmed, sends a sealed `want`: which records it has of each
  teammate and how far back it got their threads.
- Any online teammate's Machine answers from its own copies: each publisher's records first, then threads and files,
  newest first, a batch a round, going on where it stopped. A long snapshot and delta chain goes in ordered parts within
  each round's budget.
- A blob passed on is the publisher's original, still checked against their signature; only its key is sealed again, for
  the one who asked. What someone who left shared is passed on only by an admin's Machine.
- Signed empty mail and file blobs are kept as removal markers, so an older copy passed on later can't bring a removed
  one back, and an offline teammate gets the removal when catching up.
- Two teammates answering the same want is fine: the Network skips a blob already waiting for that Machine, and the
  receiver drops what it has.
- **One bad item never holds up the rest** (`machine/fleet/graph_parts.py`). When a mailbox doesn't give a thread's
  attachments, the older threads go on. That thread is tried again on the next rounds, and after 3 tries (at once when
  the message is gone from its folder) goes without them, marked "not available". It is tried again each day until they
  are there; files already shared aren't downloaded twice. A thread the Network refuses as too large is skipped and
  tried again after a day. What's shared counts both.
- **Records of any number arrive**: a snapshot or delta over one blob's 4 MB goes in parts, the rest as deltas in order,
  which a Machine from before takes too.

### Matching and conflicts

A receiver matches teammates' people by hashed address, organizations by hashed domain, projects by board and name. For
each field of a matched record the value set by hand wins; otherwise the value from whoever is closest (highest score).
Stages are facts with dates: the newest move by hand wins, else the newest move a message showed. The Mine view never
changes: Team is a view over Mine plus what teammates shared.

## Shared boards

Boards with the same name become one team pipeline. A tile is a project; its stage moves come from anyone's mail (the
review on each Machine moves its own copy, which it publishes). Each tile has an **owner**: the teammate closest to it.
**Ask <name>** on a tile, person or organization starts a handoff to that teammate (`machine/fleet/requests.py`), never anything
to someone outside the Fleet.

- A tile on a teammate's Machine says what happened last: the newest line of the project's shared timeline, else why it
  moved, else its stage and date. The owner's name shows only when a column has more than one.
- **Mine / Needs me / All** filter a shared board from what reached this Machine only. Mine is a shared thread the owner
  is on, a project they own or have in their own Graph, or an open to-do of theirs for it. Needs me is that to-do, or a
  thread whose newest message is to them from someone else.
- Each project is its own card, as on the owner's own board, and the rest of a stage folds into "Show N more".

Nothing more is shared for any of it (`SharedGraph.team_boards`).

## Migration

1. Machines on this version publish their root (owner) and their keys, as with shared connectors.
2. An admin's Machine asks once per person: "<name> joined <Fleet>. Share the team's Graph with them?". Until then
   nothing goes to them.
3. Every thread no hand choice covers is sorted again with the current rules (sorter v2); sensitive stays sensitive.
   Threads that went before are sorted first and stay with the team until then; after that they stay or are taken back.
   Anything a rule already says no to (another company's connection, automated mail, personal, kept private) is taken
   back at once.
4. A Fleet that shared before the switch existed stays on: a Machine that sent to it before treats it as on until an
   admin says otherwise, and the first admin Machine on this version signs the switch on once (`_was_sharing`). A
   Machine that never shared gets its hour to look it over first.
5. Past threads: all the Work history the Machine has, judged by the history pass, in batches.
6. Machines that haven't updated publish nothing and get nothing; "who knows someone" keeps working.
7. Nothing is imported from or written to another CRM.

## Decided

1. No admin escrow. When someone leaves, the Fleet keeps exactly what they shared, nothing more.
2. A member stops by turning their connections off. Keep private on a record needs nobody's OK.
3. Attachments go with a shared client thread, sealed the same way, up to 2.5 MB each. In a Careful Fleet (security
   level) they don't: the thread lists them as not shared.
4. History: as far back as the Machine has Work mail, through the same labels, in batches that resume.
5. A look first: the first share goes an hour after the owner is told, and each new client thread waits an hour.
6. One trust decision per person, when they join; no OK per device. Removal is signed.
7. Everything stays on the Machines. The Network is a mailbox: a blob goes once every Machine took it, or after 30 days.
   Machines catch each other up.
