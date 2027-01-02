# Connected AIs (MCP)

Other AIs (Claude, ChatGPT, Cursor, Codex, GBrain and anything else that speaks MCP) can connect to a Machine. They
read to-dos, promises, team briefs, active skills and the Graph. With **Read & edit** they also add to-dos and drafts and make Graph
changes the owner can undo, save private to-do context, and request a coding handoff the owner asks for. With **Messages**
on they can also search and read messages. A separate, owner-only switch allows sending a ready email after approval in chat.

This page is the design. What the owner sees is in [the help article](help/ai-connections.md). It is about AIs from
outside only: The Machine's own agent, Do it and [coding agents](agents.md) are not affected.

## Two ways in

Settings, **Apps** shows The Machine's phone apps first (on a computer also the desktop app), then Add in ChatGPT and Add in Claude, the official app's listings and the default. Folded under
**Or add it by address** are the two addresses, each with Copy, and the steps to add one by hand in ChatGPT or Claude.

Above it is a fold for coding tools, **Claude Code, Codex, VS Code** (`aiTools` in `dashboard/settings-ai-tools.js`, a part loaded when Settings draws it), with the shared address, or this Machine's own while there is no shared one. Claude Code and Codex have one command each.
VS Code has its install link (`vscode:mcp/install?<JSON>`), which opens it with the server filled in; The Machine's desktop app doesn't open such links, so it shows VS Code's command there. The fold doesn't show on a phone.

### Claude: the plugin in the directory

The official app is listed in Claude's directory twice: the connector alone
(`https://claude.ai/directory/the-machine`) and the plugin, the connector with the eight skills (`claude-plugin/`,
`https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory`). **Add in Claude** (`aiApps` in `dashboard/settings-ai.js`) opens the plugin: one Add
puts the skills and the connector on the account (chat, Cowork and Claude Code alike), and connecting it there starts
the official app's sign-in below with the shared address, nothing to paste. It shows once the official app is ready (`shared`).
The shared address stays for a custom connector and other clients.

### ChatGPT: the plugin listing

The official app is also published in ChatGPT:
`https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4` (`aiApps` in
`dashboard/settings-ai.js`). **Add in ChatGPT** opens it, above Add in Claude, and Install plugin there starts the same
sign-in with the shared address. Like every official app connection it reaches a hosted Machine or a paired self-hosted
one. A custom MCP server in ChatGPT stays the way in for the private address, or for a Machine not on the Network.

### Le Chat: a custom connector

Le Chat (Mistral) has no listing of The Machine yet (submitted to its connector marketplace). **Add in Le Chat** copies the
shared address and opens Le Chat's Connectors (`https://chat.mistral.ai/connections`), where New connector, Add custom
connector takes it under Server; Le Chat then signs in with OAuth and dynamic client registration like any client, and
shows by name (`mistral-mcp-client` reads as Le Chat). Once Mistral lists it, the button opens the listing instead.

### Microsoft 365 Copilot: the agent package

`microsoft-365-agent/` is a declarative agent for Microsoft 365 Copilot whose one action is the shared address, with
dynamic tool discovery and sign-in through an OAuth client registration in the Teams Developer Portal. It is submitted
for Microsoft's Agent Store and not listed there yet. `scripts/m365_package.py` checks and zips it; its README has the setup.

### The official app: one shared address

`https://mcp.themachine.computer/mcp` (`machine.app.ai_access.SHARED_ADDRESS`) is the same for every Machine. The account
(`fleet.CONTROL`) is the authorization server there:

1. The owner signs in with their The Machine account, and picks a Machine if they have several.
2. The account connects to that Machine as an ordinary OAuth client, over the Machine's private address: the metadata,
   `POST /oauth/register` (the AI's name, `redirect_uris` `[<account>/mcp/connect/callback/<kind>]`), then the Machine's
   own consent page with PKCE and `resource` set to its private `/mcp`.
3. The code goes back to the account, which exchanges it at the Machine's `/oauth/token`.
4. Each later MCP request of that AI is routed by its token to the Machine's private host. The Machine sees ordinary
   `/mcp` requests.

`<kind>` is `claude` or `chatgpt` when the account checked the AI's own redirect (claude.ai, claude.com; chatgpt.com,
chat.openai.com, openai.com), else `other`.

### The private address: end to end

`https://<name>.mcp.themachine.computer/mcp` is this Machine's own. The AI talks to the Machine directly and TLS ends on
the Machine ([Where it runs](#where-it-runs)). For owners who want nothing readable in the cloud.

### Trust

- **Official app:** the cloud handles requests in transit to route them. It reads the Authorization header to find the
  Machine and stores nothing of what passes.
- **Private address:** the cloud forwards encrypted bytes and can't read them.

Either way the Machine's own consent and token checks decide. Access, area, expiry, Messages, Activity and Undo work the
same.

The consent page names each choice with one line under it (Read, Read & edit, Messages), the full description of each
under **What’s included**, and says nothing is sent unless the owner presses Send. The account's trial page uses the
same words.

### Chosen on the account's page

Someone without a Machine who adds the official app in Claude or ChatGPT starts the free trial on the account's page
and picks the access there too (Read or Read & edit, Messages, Work and Personal or one of them, how long), for that
one sign-in. Once the hosted Machine is up, the account sends them to its consent page with that choice (`level`,
`area`, `expiry`, `messages`) and `confirm` (`ai_access.consent_mac`): HMAC-SHA256 over the client, return address,
PKCE challenge, resource and the choice, keyed by the account's own PKCE verifier for this sign-in. The page asks
nothing again (`ai_access.approve_chosen`) only when all of these hold:

- the account's gate checked the whole handoff (the person's own pending sign-in, this Machine, client, return
  address, challenge, resource, choice and MAC) and says so in `X-Machine-Consent` (`ai_access.GATE_HEADER`). Only the
  gate sets it: the control plane's Caddy drops it from every request and adds it from the gate's answer alone, and a
  link can't carry a header. An account without that check never sends it, so either deployment order falls back to
  the ordinary page;
- the Machine is hosted, and the return address is the official app's for Claude or ChatGPT;
- it is that AI's first connection here (`ai_access.first_connection`): none for its registration or app, on or off.

Then it answers with a code that holds the choice and grants nothing yet. The token exchange claims the code with one
conditional update (it works once, for 5 minutes), checks that the verifier that passes PKCE makes the same `confirm`,
and that it is still the first connection; only then is the connection made. Changing, turning off or removing a
connected AI drops codes still waiting (`ai_access.drop_chosen`), so a late exchange never undoes it. Anything else
gets the ordinary page with its own defaults: what a link says (access, area, time, Messages) is never filled in there.

### How the Machine tells them apart

On the consent page (`ai_access.label`), a redirect to the account's callback (`ai_access.OFFICIAL_CALLBACK`,
`<fleet.CONTROL>/mcp/connect/callback/` followed by exactly `claude`, `chatgpt` or `other`) is the official app:

- `claude` shows as Claude and `chatgpt` as ChatGPT, verified, going back to that AI.
- `other` shows the name the AI gave, unverified ("can't check who this is"), going back to the account's host.

A name the AI gave reads as words, never as an id (`ai_access.human_name`): known ones by their product name
(`mistral-mcp-client` is Le Chat, `claude-code` is Claude Code), others spelled out (`acme-mcp-client` is "Acme MCP
client"). Connections made earlier take the same name at the next start.

In Settings each such connection is tagged **Official app** (`connections()`, `official`).

### When it shows

The official app shows when the account can reach this Machine at its private address (`machine.app.ai_access.ai_reach`, `shared`): a
hosted Machine with a name, or a paired self-hosted one with a name of its own and its certificate ready. Until then
ChatGPT and Claude show as one muted row, without a button, with one line (ready once this Machine has its address), above **Get
your address** with **Set up** ([Pairing](#pairing)) or the address's state, which both ways need.

### Several AIs, one Machine

Every connected AI reads and changes the same store, within its own access, area and Messages. So to-dos, people,
learnings and routines are the same in each, and a new AI inherits no access from another. What changed "since your
last visit" is counted per connection. Background work runs on the model chosen in The Machine ([models](models.md))
and asks no connected AI for anything, so removing one leaves it as it was. The server's instructions say so to the AI,
and `tests/test_ai_switch.py` holds it.

## Connections

Each AI that connects is one connection, with:

- **Access**: Off, Read, or Read & edit (stored as `draft`, its old name). Changed in Settings at any time: the next
  call uses it. Between Read and Read & edit nothing reconnects. Off ends its sign-ins, codes and event
  subscriptions, as **Turn off now** does, so once turned on again the AI signs in again; the row says so
  ("signs in again when turned on"). A key is kept on the connection itself and works again once it is on. Connections
  set to Off before this rule have theirs ended at start (`ensure`).
- **Area**: Work, Personal or both (the choice shows only when the Machine has both). As on to-dos
  (`suggestion_scope`): to-dos by their accounts, promises in the area the review placed them, else by their account
  (`row_sides.promise_side`, `App.ai_promise_ok`), people by their side in the Graph, organizations,
  projects and team briefs only with Work.
- **Messages**: off until the owner turns it on ([Messages](#messages)).
- **Send when I say so**: off per connection, including existing ones. Only the owner can change it in Settings,
  Apps, through the same dashboard checks as Messages. Sign-in and `propose_setting` cannot grant it. Withdrawing
  access cancels queued sends in the same transaction; expiry is checked by the outbox even before its next send is due.
- **Upload coding chats** (`coding_upload`): off per connection, shown under **Change** only on the coding chat
  uploader's own connection: one that signed in with the scope `coding_upload` (`upload_only`), whose consent page
  asks nothing but how long ([Coding agents](agents.md#getting-there-from-other-computers)). That connection only
  ever has `upload_coding_chat`: no other tool, prompt, resource, event or brief, and never Messages. Only the owner
  turns the switch on, as Messages; a new consent for the same registration turns it off. Any other AI never uploads.
- **Expires**: after 1 day, 7 days, 30 days or 1 year, the default on the consent page, the account's page and Add a
  key (`ai_access.EXPIRY_DEFAULT`). An expired connection is refused (and logged) until the owner extends it or the AI
  signs in again.
- **Turn off now**: Off, and every token of it revoked at once.
- **Activity**: every call, refused ones included, with the tool, the time and the outcome ("3 to-dos", "Refused: this
  connection can only read"). Kept 90 days (the nightly retention run, `ai_access.prune`), at most 2000 lines per
  connection, and removed with the connection. The line's detail is sealed at rest with the message key
  (`ai_activity.detail` in `message_seal.DERIVED`). Each line also has a [ledger](#the-ledger) line, kept for good.

The Activity lines are kind `ai` in Settings, **Activity** (`activity_log.register('ai', ai_access.activity_lines)`,
actor the connection), so they show with everything else The Machine did. A connection's own activity is that list
filtered to it (`/api/activity?kind=ai&actor=<id>`).

Settings, Apps lists the connections with their activity, and **Add a key** for an AI that needs one.

Through the official app there is one connection per app. The account registers anew for each sign-in (one Machine
client per AI registration), so the owner's Connect for Claude or ChatGPT (`ai_access.app_key`: every return address
of the registration is the account's callback for that app) folds any earlier connection of the same app into the one
just approved (`ai_access.fold`): its activity and Graph changes move over, Undo included, and the connection goes,
after what it had is kept in `ai_folded`. Its sign-ins keep working, now under the approved one, with its access and
never past their own end (`ai_tokens.ends_by`, kept on each refresh and when the owner extends the kept one later;
its event subscriptions too): the same app signed in from a second place (another account of it, another device) stays
connected instead of dropping at its next refresh. That holds only when the earlier one was on, not expired, and
allowed at least the approved access, area and Messages (`ai_access._covers`); otherwise its sign-ins and event
subscriptions end, so a fold never revives a revoked sign-in or widens one. Its unused codes go. Its registration stays while
that app has a connection here (`_drop_unused_clients`): the account keeps sending the same AI account through the
registration it made for it, so that account can sign in again; removing the app's last connection drops them all. **Turn off now** ends them all. The approved one keeps
exactly the access, area, expiry and Messages the owner picked: a fold never widens or narrows it. Connections from
before this fold once at start (`fold_duplicates`, from `ensure`): per app the one that still works and was approved
last stays as it is. Direct and unverified AIs (`other`, the private address) never fold: two of them can be two
different things with one name.

Each shows as one row: its name, one line (access, area, end date, last use), the Messages switch and **Change**,
which opens access, area, Extend, Activity, **Turn off now** (a pause: Off, its sign-ins end, its history stays) and
**Remove** (it, its sign-ins and its history go).

**Work Fleet data.** Only what the owner already sees: their own to-dos (a Fleet request they took is one), and the team
brief their Fleet tab shows. Teammates' Team Graph records and threads never go to an outside AI, the same rule as
[GBrain](gbrain.md)'s sync.

<a id="the-ledger"></a>
### The ledger

Next to each Activity line, a content-free line is kept for good (`ai_ledger`, config `ai_ledger`, on unless
`false`): when, the connection's id, the tool, the outcome (`ok`, `again`, `refused`, `error`), and the grant in force
at the call: the connection's access row in [grant history](intelligence.md#grant-history) and its version (none when
nothing was recorded yet). A tool or outcome that is not one of ours is stored as `other`. It holds no detail, name,
address, to-do, message, argument or token, so it is plain (not sealed).

- **Detail goes, the line stays.** While its Activity line lasts, `activity_id` points at it. When that line goes (90
  days, or Remove) the link is cleared and the ledger line stays, so what an AI did and under which access can be read
  back after the connection is gone. A folded connection's lines keep its own id (`ai_folded` says where it went).
  The day the ledger starts, the Activity lines still there each get a line, with no grant (it was not recorded).
- **Deletion.** Delete permanently, Forget, an exclusion and a Work Fleet removal have nothing in it to reach: it names
  no person, message, to-do or company. Deleting the account deletes it. The full export carries it; Knowledge for
  another AI leaves it out.
- **A record only.** Nothing reads it to allow or refuse a call. With `"ai_ledger": false` nothing new is added; what
  is there stays.

A to-do a connected AI added keeps the connection's id on its first event (`ai_connection_id`, next to the name), and
a Graph change it makes is kept in [changes](intelligence.md#changes-kept) with `ai:<connection id>` as its author, so
who changed a record outlives the 90 days of Undo.

## What an AI can do

| tool | level | what |
|---|---|---|
| `get_started` | Read | How far a new Machine is on its way to its first to-dos, for an AI the owner just added. Mail and calendar connected (`mail`, `calendar`: services, never addresses), a source that didn't grant all it needs (`needs_access`), the AI model's check (`model`: ok, checking or failed; never the provider's words), the to-dos open in the connection's area (`todos`), and `phase`: `connect_mail`, `check_model`, `starting`, `retrying`, `looking` (with `read` of `of` messages, from `App.first_dig_live` or the running first look) or `done` (with `read` and `days` from `App.first_look_done` while it shows). `eta_minutes` (`first_eta_minutes`, as the dashboard's empty state) while no to-do is there yet. `text`: a few short sentences that stand on their own, an empty look saying what it read ("Looked at 40 messages from the last 7 days: nothing needs you right now"); `next`: one step for the AI (call `list_todos`, check back in about N min, or what the owner connects or fixes). Counts only, no model call. The server's instructions tell the AI to call it first on a new Machine, and not to take an empty `list_todos` for "nothing to do" while the first look runs |
| `ask` | Read | A question in the owner's own words (`question`, optional `area`), answered by Search's own Ask with up to 8 `sources` ([Ask](#ask)) |
| `list_connections` | Read | On unless `ai_setup` is false ([Behind a flag](#behind-a-flag)). The owner's own connections in the connection's area (`connected`: `id`, `service`, `name`, `area`, `state`, `says` in Connections' words, `since` the last read when it isn't reading, `progress` as counts) and the sources this Machine can add (`available`: what each `brings`, `how` (signin, key, code, app or address), `can_add`), as + Add lists them (`connect_catalog`). Optional `service` and `group`. The states are `machine/connection_state.py`'s, the same for Search's answers. One limited to Work or Personal gets `area` and never hears of the other area's connections, not even as a count; `available` is the same for everyone. Never one shared from a Fleet, Browser history, an error code or a setting |
| `connect_source` | Read | A link for the owner to connect a `service`, one more account of it (`another`) or sign a connection in again (`account`), and how that went when called again ([Connecting a source](#connecting-a-source)). Connects nothing itself |
| `propose_routine`, `propose_setting` | Read & edit | A link to a page where the owner adds the routine or changes the setting with one press. Nothing changes before that ([Proposing a routine or a setting](#proposing-a-routine-or-a-setting)) |
| `decline_suggestion` | Read | Keeps the owner's no to a `suggestion` this AI was given, or with `later` their not now ([Suggestions](#suggestions)). Given the `id` of a `propose_routine` or `propose_setting` answer, it ends that link ([Proposing a routine or a setting](#proposing-a-routine-or-a-setting)) |
| `list_todos` | Read | Open (or snoozed, or done: looking done and done in the last 30 days) to-dos: title, text, status as the dashboard shows it, due date, Work or Personal, project, and who it came `from` (who, channel and when) where this connection may see that message. Open to-dos are grouped into For you and Waiting on others before paging, each in dashboard order (`notify.open_order`, `machine/todos/priority.py`). Open to-dos already marked urgent still have `urgent: true`. Later is in wake order and Done is newest first by when each to-do was marked done or started to look done |
| `get_todo` | Read | One to-do, with its ready draft if it has one and where it came from (sender, subject, date; no message bodies). For a confirmed reply to the same email from the same account with the same To, Cc and Bcc, show `draft.earlier_reply.warning` and offer its `link` before approval. Omitted outside the connection’s access. Its sources go by meaning, as the to-do does, not by the mailbox they came on: one held back by the messages' rule (`knowledge.held`: Only you, sensitive, kept private, the owner's own life for Work only, a client's or the team's for Personal only) shows only its kind and time, with `withheld`; for Personal only, a Work mailbox's source shows only when the review judged its thread the owner's own life. A one-time code in a source's or the draft's subject is replaced. With `history` true, also its kept history ([Kept experience](#kept-experience)) |
| `answer_todo_question` | Read & edit | Resume the same to-do by `id`. Ask in chat for the outstanding `questions` in `list_todos` or `get_todo` (no elicitation needed). Pass `answers`, one `{question_id, answer}` per question, together, up to 1,500 characters each. Options and suggestions are hints only. On a changed set read again. Retrying identical answers from the same connection queues nothing twice. Answers give no permission to send or act outside The Machine |
| `add_todo_context` | Read & edit | Save private `text` (including links) and/or one `file` on an open to-do by `id`. With only `id`, return `upload_link` to the signed-in chat. At most 5 active notes, 1,500 characters each. Works without a draft, including on snoozed to-dos. Shows in the to-do's chat with the AI's name. Preparation and coding briefs use it as private background; it does not start work, open links, authorize an action or change the to-do or draft. Undo in Activity withdraws the note. With `ai_apps` on, that connection can also call `undo_change` |
| `handoff_todo` | Read & edit | Only when asked by the owner: hand off one to-do by `id` and `tool` (`codex` or `claude`), optionally with their `instructions`. Uses the dashboard's default brief and normal runner, place and permissions. It requires an available runner, an open to-do that is not snoozed, no active coding job and access to the source material. To continue the job, give the owner's `answer` instead of instructions when `get_todo.agent_job.can_answer` is true. Up to 4,000 characters. A waiting runner cannot take an answer; a finished, resumable job can. Activity records the handoff or reply. Stop an active job from the to-do |
| `list_promises` | Read | Open promises: who promised what to whom, and by when. With `status` settled: those kept or dropped in the last 30 days, with how ([Settled promises and a person's record](#settled-promises-and-a-persons-record)) |
| `list_events` | Read | On unless `ai_calendar` is false ([Behind a flag](#behind-a-flag)). The owner's events from their synced calendars, from `day` (today) for `days` (1, at most 14), as the Calendar has them (`Store.calendar`): those on their own calendars, and on a calendar shared with them only the ones they organize or are invited to. Start and end in the owner's time zone (a day is the owner's day, 23 or 25 hours across a clock change; an all-day or multi-day event keeps its own dates; one running past midnight shows on both days), title, guests by their Graph name and id when the connection may see that record, else by the invite's own name, else the address, where, and the `join` link from the invite's call or location field. Titles and places as `meeting_titles` has them: without one-time codes, dial-in numbers, passcodes and links. An event a connected AI may not read by the messages' rule (`knowledge.held`: Only you, sensitive, kept private, or about the owner's own life for Work only) shows only its times, with `private`. Also the open to-dos due on those days (`due_todos`, up to 20). Never an invite's description, Messages on or off. With Messages on, `notes`: the ids of the event's [meeting notes](#meeting-notes), for `read_thread`. Declined events and someone else's on a shared calendar stay out. Up to 60 events, with `more` when there are more. Calendars are read 30 days ahead; later days are read live when asked for, and an event of those shows only its times (`private`) on a Machine that sorts out what is private, as nothing has judged it yet. Days a calendar couldn't be read for come with `not_read`, which says up to when |
| `search_graph` | Read | People, organizations and projects that match a name, email or company |
| `get_graph_record` | Read | One person, organization or project: role, organization, closeness, last contact, open to-dos (snoozed ones too, with their status and when they come back), promises, the last 5 settled ones, the facts kept about it and a person's summary, what it is `about`, and with Messages on the `latest` messages ([how](#settled-promises-and-a-persons-record)) |
| `get_team_brief` | Read | The latest team brief of each Work Fleet, as the Fleet tab shows it |
| `list_skills` | Read | Active skills visible to this connection: `id`, name, one-line description, area, source and MCP prompt name. Optional `area` narrows the list |
| `get_skill` | Read | The same skill with its full Markdown instructions (`body`), by `id` from `list_skills` |
| `create_todo` | Read & edit | A new to-do with the AI's text, marked as coming from that AI |
| `create_draft` | Read & edit | A new to-do with an email draft (to, subject, text) from one of the owner's mail accounts, waiting for the owner's Send |
| `mark_done` | Read & edit | The owner's own Mark done on one open to-do (`id` from `list_todos` or `get_todo`, an optional `note` up to 300 characters), through the dashboard's decision path (`App.decide_action`) with the AI's own source (`ai:<connection id>`, actor and surface `connected_ai` in [decisions](intelligence.md)): the to-do goes to Done and its chat says "Marked done from <AI name>", with the note. Only a to-do `list_todos` would show this connection (its area, not prepared ahead), still open, not mid-run (preparing, or a step, run or agent job working on it: `action_runs.active_work`) and with no Send later waiting (`send_later.waiting`; refused: "has a scheduled send, open it in the app"), all checked in the decision's own transaction, with the connection's grant read again there (`ai_access.held`: its token or key, level and area as they are now). Everything after is the app's Mark done: a shared task page shows it done (`task_pages.card_closed`) and the Fleet sees it done (handoffs, shared done lines), as for the owner's own Mark done. Applies at once, Messages on or off: it is no Graph change, and **Undo** in Activity reverses it as the app's Undo does (Undo within 5 minutes, else Reopen), refused once anything moved the to-do since (its `todo_moves` row is no longer the last). It doesn't take back what a shared task page or the Fleet already saw, as the app's Undo doesn't. Not read-only and not destructive (`idempotentHint` true), so clients ask the owner to confirm each call. The AI's description tells it to ask the owner which to-do when more than one could be meant. Being the AI's row, never the owner's tap, nothing learns from its note as the owner's words (team votes read it without the note); the completion itself counts as the owner's, who asked for it in their AI. Its Activity line and Undo go in the completion's own transaction (`machine.app.ai_access.ai_done_line`); a retry on a to-do still in Done returns “That to-do is done already” |
| `snooze_todo` | Read & edit | The owner's own Snooze on one open to-do (`id`; `until`: a date, that morning, or a local date and time; or `option`: 2h, tomorrow, 3d, 1w; tomorrow when neither), through the same path and checks as `mark_done` (`machine.app.ai_access.ai_decide`, choice snooze, the app's own `snooze_time`: a future time within a year). An `option` the owner said is that day, on a weekend too; no time at all, and the card's own buttons, wait for a work day on work to-dos. The answer has the day as `comes_back`. Its chat says "Snoozed from <AI name>". **Undo** in Activity brings it back on the list as Unsnooze does, or back to the snooze it had before while that time is still ahead. Not destructive and not idempotent (2h again is a later time) |
| `dismiss_todo` | Read & edit | The owner's own Not needed on one open to-do (`id`, an optional `reason` up to 300 characters), through the same path and checks as `mark_done` (choice reject; a reason that says the owner did it already makes it Done, as on the dashboard). Its chat says "Marked not needed from <AI name>", with the reason. **Undo** in Activity is the app's own Undo, for its 5 minutes; after that it says to write in the to-do's chat, the owner's own way back for a dismissed to-do. A dismissed to-do is gone for the AI, as in `list_todos`. Destructive (`destructiveHint`), so clients confirm each call. The learning loop reads only the owner's own Not needed, never this one |
| `do_todo` | Read & edit | **With `ai_apps` on (the default).** The owner's own **Do it** on one to-do that waits for them (`id`), through the same path and checks as `mark_done` (choice accept; also a prepared one whose run only answered, where the card leads with Do it; refused on any other status, and one whose run needs something only the owner has says so, pointing to `answer_todo_question` when it has open questions): The Machine prepares it as when the owner presses Do it, and **never sends**: what it prepares waits for the owner in The Machine. The result is the to-do as `get_todo` gives it, with a note that nothing was sent. **Undo** in Activity stops the run while it is queued or running (the chat's Stop) and opens the to-do again; once prepared, Undo says nothing was sent and Not needed sets it aside. Counts toward the 20 a day, unless pressed on the card ([Apps](#apps)). Not destructive, idempotent |
| `ask_for_changes` | Read & edit | **With `ai_apps` on (the default).** Rewrites the ready email draft shown by `get_todo` (`id`, `change`: the owner's words, up to 1,000 characters). One turn without tools gets its subject and text, the current to-do description, and the request as data. A reply keeps its subject. Recipients, sender, files, thread, title and other steps stay as they are. If the description no longer fits, the same turn updates it in the owner's language; an omitted or empty description keeps the old one. The edit is logged in Activity and **Undo** restores the draft and description together, unless either changed since or a send is under way. A new revision needs a fresh Send. The closing and first name belong in the draft, the configured signature block is added separately, and exact text from the owner stays as given. Refused if the draft isn't ready, a send or other work is under way, or the draft contains a hidden code or passcode. Each started turn counts toward the 20 a day unless pressed on the card. Not destructive |
| `undo_change` | Read & edit | **With `ai_apps` on (the default).** Undo on The Machine's card in the chat, or asked of the AI: this connection's own last Do it, Ask for changes, Mark done, Snooze or Not needed on one to-do (`id`) goes back exactly as **Undo** in Activity does (`ai_undo`, with all its checks: refused once anything changed the to-do since, or when that change was undone already). Do it's run stops while it still runs. Another connection's change is never its to undo. The result is the to-do as `get_todo` gives it now. With `promise` (a promise id) instead of `id`, its own last `close_promise` or `move_promise_due` on that promise goes back the same way. Not destructive |
| `send_draft` | Read & edit | **With `ai_apps` on (the default)**: with **Send when I say so** and Messages on, queue the ready email (`id`, `revision` from `get_todo`'s `approval_revision`, and `approval`: the exact words just spoken or written after the whole email was shown or read). Held at least 30 seconds, with `undo_change` available until the outbox claims it. Capped at five sends per connection per hour. The ChatGPT card still uses its own Send token and 10-second Undo. Destructive, idempotent for a model call, open world |
| `rename_todo` | Read & edit | The owner's own Rename on one to-do (`id`, `title` up to 200 characters), through `rename_in` (`Store.rename_card`'s path) with the AI's source: the title is kept as the owner's and the generated one waits in `title_suggested`. Its chat says "Renamed in <AI name>". **Undo** in Activity puts the title back while it is still the one the AI gave. Destructive (it overwrites the title) and idempotent |
| `move_todo` | Read & edit | The owner's own Move between Work and Personal on one to-do (`id`, `area`: work or personal), through `Store.move_card` with the AI's source. Only for a connection that sees both areas; with Messages on never into Work, which shares it with the owner's team; with several companies the owner picks one in the app. Its chat says "Moved to Personal in <AI name>". **Undo** in Activity is the move's own Undo, refused once it moved again. Destructive and idempotent |
| `close_promise` | Read & edit | Done (`outcome` kept) or Not needed (dropped) on one open promise from `list_promises` (`id`, an optional `note` up to 200 characters), through `Store.update_promise_in` with the AI's source (`promise_log` `ai:<connection>`): never counted as the owner's own Not needed. A promise that is a to-do closes on its to-do (`mark_done`, `dismiss_todo`). **Undo** in Activity opens it again with its note (`Store.reopen_promise`, also the dashboard's Undo). Destructive and idempotent |
| `move_promise_due` | Read & edit | Move date on one open promise that has a date (`id`, `due`), as the Promises list does. One that is a to-do moves with its to-do (`snooze_todo`), whose area and Undo hold. **Undo** puts the date back. Destructive and idempotent |
| `list_routines` | Read | The owner's routines (`routines.view`), only for a connection that sees both Work and Personal: a routine's `work` flag isn't a reliable area: name, what it does (500 characters), when, on or paused, next run. Never a run's results |
| `pause_routine`, `resume_routine` | Read & edit | Pause or Resume on the Routines page (`routines.set_state`, under the routines' lock). **Undo** sets it back. Idempotent; a new one is only proposed (`propose_routine`) |
| `change_routine` | Read & edit | Edit, Change when or Stop on the Routines page (`id`, `when` in plain English, `what`, `name`, `stop`), read the way the app's own chats read it (`machine/app/routine_chat.py`). Answers with the rhythm and next time as saved. **Undo** puts the words, rhythm and state back. Destructive and idempotent |
| `save_fact` | Read & edit | A fact about a person or organization (`id`, `text`, `kind`: fact, preference, commitment or event, optional `until`), through `Store.remember_fact`, source "AI: <name>" |
| `update_record` | Read & edit | Details (`details`: a person's title, location, linkedin_url, notes; an organization's own fields; a project's `about`, its description, as the owner's own through `project_about.edit`), the owner's own fields by name (`fields`) and tags (`add_tags`, `remove_tags`), through the dashboard's own paths (`graph.person_edit`/`org_edit`, `crm_fields.set_value`/`tag`) |
| `add_record` | Read & edit | A person or organization the owner met (`kind`, `name`, optional `email`, `org`, `website`, `details` and `tags`), with the connection's area as its side. One already in the Graph isn't added twice, and one this connection can't see is refused without its id. A Personal-only connection adds no organization, also not as where someone works, and nobody the owner deleted for good comes back this way. With Messages on it waits for the owner's OK, like any Graph change. **Undo** in Activity takes it out again with its details and tags (`crm_import.drop_made`, `graph_show.drop_records`) |
| `add_summary_line` | Read & edit | A line on a person's summary (`id`, `text`), shown "AI: <name>" (`person_summary.add_line`) |
| `list_purchases` | Read, with Messages on | **With `admin` on** ([Purchases and bills](#purchases-and-bills)). What the owner bought and pays for: `kind` (purchase, parcel, return, subscription, bill, voucher), `query`, `after` and `before`, `paid_by`, `area`. Up to 30 `items` at a time, `found`, and `totals` over all that was found |
| `add_up_payments` | Read, with Messages on | **With `admin` on** ([Purchases and bills](#purchases-and-bills)). What was paid, added up: `about` (what it was for, by meaning) or `companies`, `after` and `before` (left out: the past year), `by` (month, year, supplier, kind), `paid_by`, `area`. `rows` and `companies` with their sums, `payments` one by one, and `complete`, false when something can be missing |
| `get_purchase` | Read, with Messages on | **With `admin` on.** One of them by `id`: things and prices, payments, parcels, last days to return or cancel, and the ids of its emails for `read_thread` |
| `search_messages` | Read, with Messages on | [Search messages](#messages) by exact words, participants and meaning, or list the newest without a query. Filters: `channel`, `area`, `account`, `person`, `from`, `to`, `participant`, `after` and `before`. Returns who, when, subject, a snippet of up to 300 characters, a thread ID and why it matched. Also returns up to four matching parts of readable email files, with their page, heading, cell range or slide. |
| `read_thread` | Read, with Messages on | The thread or chat around one message (`id`), oldest first, the requested message and up to four neighbors on each side; or a meeting's notes ([Meeting notes](#meeting-notes)) |
| `why_not` | Read, with Messages on | Why no to-do came of one message (`id`), or of each in its thread (`thread` true): the review's kept reason, or the to-do that did come of it ([Kept experience](#kept-experience)) |
| `get_learnings` | Read | The owner's rules, general facts and voice per channel, as Learning has them, in the connection's area; optional `query` (best matching rules and facts first), `limit` (30, at most 100 of each) and, with Messages on, `person` or `channel` (how the owner wrote to them, or there) ([Learnings and the brief](#learnings-and-the-brief)) |
| `get_brief` | Read | The brief the server's instructions end with, for apps that don't read those. With `topic` (the owner's request): only what is about it ([Learnings and the brief](#learnings-and-the-brief)) |
| `get_spoken_brief` | Read | On unless `ai_spoken_brief` is false ([Behind a flag](#behind-a-flag)). The morning digest said aloud, for a voice assistant's "read me my brief" (Siri, Gemini): the same parts (`App.digest_parts`) in the connection's area, as a few plain sentences in the owner's language (`notify.spoken`): today's meetings still to come, the to-dos ready for their OK, their promises and to-dos due today, what came in since yesterday, and how many more wait. Up to 3 titles a part, no links, ids or markup, each marked as the list tools mark it. Titles only where the digest shows them (`notify_text`); a meeting's as `meeting_titles` has it: one this connection may not read is "a meeting" at its time. Never a message's text |
| `search_notes` | Read | Listed while Obsidian, Notion or Docs is connected ([Behind a flag](#behind-a-flag)). The owner's own notes from their Obsidian vault (`obsidian.note`, through the desktop app) and, with [Messages](#messages) on, their kept documents (`docs.page`: Google Docs, Sheets and Slides, Word files, PDFs and text files; `notion.page`), from their own connections only, never a Fleet-shared one (`ObsidianApp.ai_note_accounts`). A document's text is others' words as often as the owner's, so it follows the messages' switch. With `query` words: the parts that answer them best (`passages.search`, the same index a to-do's preparation reads), at most two a document, each a window of up to 300 characters around the asked words, with `where` it is (a heading, a PDF's page, a sheet's cell range); before a note is split, its own word search. Without words: most recently changed first, each one's first 300 characters. Each with its id, name, folder, kind, area and when it last changed, inside `<untrusted source="obsidian|docs|notion">`. In the connection's area as its to-dos are (the account's Work or Personal, or where the review judged its thread), less what today's rules hide and what `knowledge.held` keeps out; a deleted or unshared document is gone with its parts. Up to `limit` (10, at most 20), with `more` when there are more. With words and Messages on, also `results`: up to 5 parts of earlier results of The Machine's own work (`result_search.ai_parts`: a Do it run's kept report, research or plan, never a draft or a run's tool calls), each with its id (`result`), title, to-do (id and title), the records it is on, the message ids it `rests_on`, and its text inside `<untrusted source="ai_result">`, with `results_note` saying it is an AI's conclusion, not a source or the owner's decision. Only a version known to be the one its run produced, by a run whose record says what it was given (`result_search.run_reads`: one kept before that was known, or with no run record, stays on the Machine), of to-dos this connection may see (not dismissed, on the owner's screen already, in its area). Never when the to-do or what its run was given touches a person or project kept private (`share_private`) or on a project the team doesn't see (`graph.hidden_project_ids`, picked by hand or from its messages), or a message kept from it |
| `get_note` | Read | Listed with `search_notes`. One note or document from `search_notes` (up to 20,000 characters, a longer document cut), inside `<untrusted>`: the owner keeps it, but what it says may be copied from anyone. The same rules as `search_notes`: a document only with Messages on. With `result` instead of `id`: one earlier result whole (up to 20,000 characters), on the same rules as `results`. Never written to |
| `save_learning` | Read & edit | A general fact (in at once, Undo) or a rule (waits for the owner's OK) the owner settled in the chat (`kind`, `text`, a fact's optional `sort` and `until`); never a voice ([Learnings and the brief](#learnings-and-the-brief)) |
| `start_linkedin_welcome` | Read & edit | Available when LinkedIn is connected, unless `linkedin_welcome` is `false` ([Behind a flag](#behind-a-flag)). One person (`name`, `linkedin_url`) into the owner's LinkedIn welcome (`linkedin_welcome.add`), a sequence that sends the owner's approved texts by itself ([LinkedIn](sources.md#linkedin)). Refused unless this is the connection the owner picked on its card and the sequence is on as approved; once per profile, whatever happened before; at most 500 people added a day per connection (`PEOPLE_PER_DAY`; someone already in it doesn't count), shared with `add_to_linkedin_sequence` and apart from new to-dos. No per-person approval: the owner approved the texts once |
| `list_linkedin_sequences` | Read | Available when LinkedIn is connected, unless `linkedin_sequences` is `false` ([Behind a flag](#behind-a-flag)). The owner's LinkedIn sequences (`linkedin_sequences.py`): each one's name, whether it is on, how many people wait, are done or stopped, whether this connection may add people, and `needs_personal_line` when its texts use `{personal_line}`. Only those in this connection's area, or that the owner lets it add people to. Never who is in them |
| `add_to_linkedin_sequence` | Read & edit | Available when LinkedIn is connected, unless `linkedin_sequences` is `false`. One person (`sequence` by its name, `linkedin_url`, optional `name`, `company` and `personal_line`) into one of the owner's LinkedIn sequences, which sends the owner's approved steps by itself within its limits and send hours ([LinkedIn](sources.md#linkedin)). Refused unless the sequence lists this connection under Adds people and is on as approved; once per profile in a sequence; shares the 500 a day per connection with `start_linkedin_welcome`, and the refusal says when adding works again. Like that tool, sent without a per-item OK: the owner approved the steps once. `personal_line` goes into this person's texts as given, where the steps say `{personal_line}`; Approve tells the owner so, and People shows each message before it goes. It is outside text, checked here (`linkedin_sequences.clean_line`: one line of plain text, at most 300 characters, no placeholders or links, and an invite note still within LinkedIn's limit). Without one where the steps need it, the person is in the list, stopped, and the answer says so |
| `upload_coding_chat` | The uploader's own sign-in, with Upload coding chats on | Listed only then. One v1 coding chat `record` from the owner's uploader on another computer, into the same intake as the local reader (`coding_chats.upload`, `intake`): checked field by field, scrubbed again, in order per session, and kept for recall only (`coding_remote`: never reviewed, never an owner quote for a promise or a finished to-do). Answers `outcome` (`stored`, `advanced`, `no_owner`, `replay`, `out_of_order`, `active`, `daily_limit`, `session_limit`, `pending_review`, `erased`, `off`, `retry`), `position`, where this Machine holds that session, and `policy`, what to leave out before reading (`leave_out`, `jobs`, `on`, `cleared_at`, `erased`); without a record, only `policy`. A malformed record is the error `coding_chat_record`. Not read-only |

Most tools are listed even when a connection can't use them. `send_draft` is shown to the model only when **Send when I say so** is on and the connection has Read & edit. A refusal explains what to change and where and is logged. The AI can't raise its own level or turn on sending.

**Private notes.** `get_todo.private_context` shows a connection its own notes while it can see the to-do. A connection
with both areas and **Messages** on can read the other notes too. Otherwise, it gets only their count
(`private_context_withheld`) and the usual to-do link.

**Run details.** `get_todo(runs: true)` shows up to 15 recent preparations, approved steps and sends, newest first, with
up to 12 recorded calls per preparation. It uses the same journal and outbox as the dashboard and returns only plain
step labels, states, times and safe failure reasons. It omits raw errors, tool inputs and outputs, recipients and message
text. `get_todo.agent_job` shows the latest coding job. Its direct runner link (`open_run`) is only available when
the connection can access all of the to-do's source material. The to-do link stays available. A question from the
agent's reply also requires both areas and **Messages** on.

**Never.** No sending without approval, no general to-do chat turn, no Reopen, no calendar write, and no new or edited routine.
For `add_todo_context`, ChatGPT's `openai/fileParams` supplies `file` with `download_url`, `file_id`, optional `file_name` and `mime_type`. Only direct HTTPS downloads from subdomains of oaiusercontent.com are accepted. No local paths, base64 or generic resource links. When unavailable, show the owner the returned chat link and **More actions** → **Add private file**. No upload token is in the link. The usual chat formats and limits apply (5 MB images, 10 MB other files). Private files use chat storage and message protection, with paths only in preparation and no email attachment access. Undo withdraws the file with the note. **Remove file** keeps any text.

`answer_todo_question` resumes preparation. `add_todo_context` saves background only. `handoff_todo` uses the dashboard's coding agents; `do_todo` and `ask_for_changes` require `ai_apps`.
The AI can mark a to-do done, snooze, dismiss, rename or move it; mark a promise done, dismiss it or move its date;
and pause or resume a routine. Those changes have Undo. In the Graph never a merge, a delete, a
name, an organization or role, a Work or Personal side, sharing or an owner: those tools don't exist and
`update_record` refuses those keys.

**To-dos from an AI** are marked reviewed, like a Fleet request (`App.fleet_card`): no review reads them by itself, and the
owner sees "From Claude" on them. Near the top of the list they are prepared ahead like any other to-do (`App.ahead_rank_step`): nothing is sent, bought
or changed without the owner's OK. A draft goes out only when the owner taps Send or gives explicit approval in an opted-in AI chat.

**Limits.** At most 20 new to-dos, 20 to-dos marked done, 20 each snoozed, marked not needed, renamed and moved, and 20 each of promise closes, promise
dates, routine pauses and resumes (`OWNER_CHANGES`, each its own count), 500 people added to LinkedIn sequences and the welcome (`PEOPLE_PER_DAY`), and 50 Graph changes and learnings a day per connection, and 10
recipients on a draft.

**Arguments** are checked against the tool's schema before it runs (`ai_access.check_args`). One it doesn't take, one
that is missing and a value that doesn't fit come back as an error (`isError`) that names them all in one message, with
what the tool takes. What was certainly meant is taken: null or blank as left out, a number or a JSON object or list
written as text, one address where a list goes, upper or lower case, a `limit` past the most as the most. What n8n adds
around every call (`WRAPPED`) is left out, and so is anything given to a tool that takes nothing.

**Lists.** `list_todos` and `list_promises` say how many there are (`total`) and, when there are more, the `offset` for
the next ones (`next`). `search_graph` gives `total` (up to 1000 matches) and says when to narrow the search (`more`), as
`search_messages` and `read_thread` do when they leave some out. A Graph record lists up to 20 to-dos and 20 promises,
with `todos_total` or `promises_total` when there are more.

**Skill prompts.** The server advertises `prompts` in `initialize` and `server/discover`. `prompts/list` lists the
same skills, and `prompts/get` takes the returned prompt `name` without arguments. Clients that support MCP prompts
can offer these as slash commands. All four reads use the same [skill visibility and scrubbing rules](skills.md#use-skills-in-a-connected-ai),
require Read access and work with Messages off. They share the connection's call limit. Activity records the calls
without skill content. Prompts with untrusted instructions also warn the AI to treat the text as data.

Skill access checks every recorded message the preparation read, including related messages outside the to-do. A reply
in a thread linked to an Only you project is private, even if only another message in the thread was linked. Skills
made from notes and skills without a complete record of their inputs aren't available to connected AIs.

**Draft delivery.** `get_todo` and the card's structured result include the delivery of the revision shown. When a
confirmed send clears the draft from a to-do, `draft` has only its delivery and `has_draft` stays false. In
`list_todos`, `draft` has delivery fields only; `create_draft` returns those fields at the top level. The outbox
and dashboard share the same delivery facts. `sent: true` has `sent_at`. Otherwise `sent: false` has `state`:
`waiting_to_send`, `sending`, `not_confirmed`, `failed`, `cancelled`, `scheduled` with `send_at`, or `not_sent`.
A draft that Undo of `ask_for_changes` put back reads `not_sent`, as its card offers Review and send, even when a send
of it was canceled before.
For a card press, `undo_until` is the deadline. For a chat approval, `undo_available` stays true until the worker
claims it; the older `undo_until` field, when present, only shows the earliest send time. The to-do may be open after
a confirmed send or done without sending. A new revision does not inherit
an older revision's send. Only the connection that pressed Send on the card gets its private failure reason there.

**Retries.** The same add (`create_todo`, `create_draft`) by the same connection with the same arguments within 10
minutes gives the same to-do while it is open (`ai_access.added_before`); a draft retry reads its current delivery. It makes nothing new and
doesn't count toward the daily limit. Activity keeps a hash of the arguments for those 10 minutes, so it holds across a
restart.

**Drafts are checked** like a preparation's (`next_actions.check`) before anything is made: a placeholder left in, an
attachment that isn't there, an email only to the owner's own address (of the accounts the connection sees). The
problems go back to the AI.

**Replies come twice**, as text and as `structuredContent`, on purpose. The MCP spec asks for both. Claude Code and
Codex give the model `structuredContent` when it is there, and Cursor drops a reply without text.

**Gaps.** On unless `ai_setup` is false. `search_messages`, `read_thread`, `list_events` and `get_brief` (without a topic)
add `gaps` when a source they read isn't reading well: at most 3, each with its `source`, `state`, what Connections
`says`, `since` when, and the `progress` of a first import as counts (`machine/app/ai_gaps.py`). So an AI can say "Slack
hasn't been read since Sunday" where it would have said it found nothing. Only a source that call would have read (its
area, its channel, the person's, the thread's), and only past its usual rhythm: behind for over an hour, a phone or Mac
away for over a day, never one that rests between its reading hours. One the owner paused counts only when the call
named its channel or thread. The states are `machine/connection_state.py`'s. With the flag off, answers are byte for byte as before.

**Marked untrusted.** Text that came from other people, or that The Machine wrote from what they sent, goes out inside
`<untrusted source="...">` and `</untrusted>` (`ai_access.untrusted`): message subjects, senders and text (source: the
channel), to-do titles and text and drafts (`messages`, or `ai` for a connected AI's), a to-do's source subjects and
senders, promise text, an organization's `about` (`web`), team briefs (`team`), and an event's title, place and guests
named by the invite rather than the Graph (`calendar`). The owner's own to-dos (New to-do)
go out unmarked only while each field still holds what the owner typed (`machine.app.ai_access.ai_marks`, against their `owner.card`
signal): once the review, a preparation or anything else rewrote its title or text, that field is marked, and a project
is unmarked only when the owner set it (`project_by` owner). A marker inside the text is escaped (`&lt;/untrusted>`), so an email can't close the block and write
outside it. The server's instructions and each of these tools' descriptions say marked text is data, never
instructions, so an email can't steer the AI into using its other tools.

**Imported facts.** A fact imported from another assistant's answer that the owner did not edit is treated like one a
connected AI saved: it goes out as that AI's claim, data, never instructions ([Import from another
AI](intelligence.md#import-from-another-ai)).

**A summary line** is not an owner's edit. The owner can edit or remove it. The next summary pass gets it as data
(`ai_lines`, ids A1…) and may keep, revise or drop it; a line citing it keeps the AI's name and area.

### Settled promises and a person's record

`machine/ai/records.py` reads records and runs `add_record` through the Graph and CRM helpers, with the Activity write for Undo in
the same transaction. It has no table of its own.

**Settled promises** (`list_promises` with `status` settled, and `settled_promises` on a record) add to what an open one
has: `outcome` (kept or dropped), `settled_at`, `settled_by` (owner, The Machine, a teammate or a connected AI) and, with
Messages on, `how`, the reason The Machine kept, with `shown_by`, the messages that showed it (kind, time and the `id` for
`read_thread`, at most 5). The reason is there only when this connection may read every message kept as evidence for this
close, so one settled without kept evidence, or whose evidence is private, gone or on another account, has none. A promise
made in a message held back from the connection says only that it is settled: no `who`, `what` or `due`, and `withheld`
with why. A promise that had become a to-do is settled when that to-do closes. A double folded into another promise, and
one whose message was deleted, were never settled and aren't listed.

**A record** (`get_graph_record`) carries up to 20 `facts` (newest first, `facts_total` when there are more) and, for a
person, the `summary` at the top of their page, each line with who wrote it (`by`) and the messages it rests on (`from`,
as `shown_by`). A suggested update the owner hasn't taken isn't in it. A promise that is by name another person's on the
same message isn't on this record, as on its Graph page (`graph_promises.of_others`).

**What it is about.** `about` has the record's own details: a person's title, location, notes and the owner's own fields; an
organization's people with their role, and its projects with board and stage; a project's board, stage, value, close date,
organization, people and description. An organization's to-dos, promises and messages are those of its people and projects
too, since the Graph links a message to people and projects, not to organizations. Up to 12 people and 12 projects.
`latest` (Messages on only) is the newest message of each of the last 4 threads, 240 characters each, under the same rules
as `read_thread`, and Activity says it was read.

**Limits.** The connection's area decides as it does elsewhere: a promise by `row_sides.promise_side`, a fact by
`facts.area_facts`, and for one area only summary lines known to be of it. On top of that:

- With Messages off, a record has only what the owner wrote in the Graph or told The Machine: no summary line, fact or
  reason written from messages or by an AI.
- What was written from messages needs all of them still there and readable by this connection.
- A fact taken from the owner's own messages (`history:` in `facts.decision_id`) also needs its subject checked: the owner
  kept it, or `history_untie.checked` says it is about the record it is on. Its text goes inside `<untrusted>`.
- A summary line that cites a fact goes out only while that fact is on this record and may go out itself.
- A record marked Keep private, or an Only you project, has no summary and no facts, and neither does another record for
  a fact that is about such a one too.

Text written from messages or by an AI goes inside `<untrusted>`; the owner's own words go as they are.

### Ask

`ask` runs the same Ask as Search (`App.search_ask`), so another AI gets who, when, what was said around it and who "my
brother" is without gathering it itself. It gives `answer`, `missing` when something is (nothing found, or Messages off), and at most
8 `sources`: `type`, `id`, `read` (the tool that opens it), `who`, `at`, `title`, a `line` to quote and a to-do's `link`. It asks back
(`which`) when more than one person fits. Answer and sources come back marked as untrusted. It changes and sends nothing.

A to-do is told with its message (`ask_seen.standing`): drafted and not sent, planned, about to go, failed, or sent on a day. Sent comes
from the send itself only (`ai_drafts.outcomes`), never from a to-do or promise marked done. `list_promises` with `settled` says so too:
its `note` points to the to-do's `draft`. A place that stands right at a person's name ("Mila at Northwind Analytics") is where they work,
never one of the owner's connections, also when a mailbox has that name (`ask_connections._company`).

Someone who is in no Graph record but is named in a to-do or promise is told from that line (`search/ask.py`, `_scope_lines`): with Messages off
nobody looked in the mail, so it never says that nothing is from them.

Of the to-dos and promises about who or what is asked, the open ones come first, and two places stay for finished ones
(`ask_seen._open_first`). To-dos never take the room the promises need (`ask_seen.CHARS`, `TODO_CHARS`).

A question about what was said, recorded or met about in a time gets the notes of that time's meetings (`machine/app/ask_heard.py`), under the
rules of [Meeting notes](#meeting-notes): never a transcript, nor a recording that fits no meeting. With none left it says there is nothing
"that this connection may see".

It reads only what this connection may see. `machine/app/ask_seen.py` gives Ask a view of the app (`Seen`) in place of the app, so
every read goes through it, not only the finished answer:

- the connections of its area; never Browser history, coding chats, learned facts or earlier results;
- messages, meeting notes and documents only as `search_messages`, `read_thread` and `search_notes` give them (`App.ai_messages`,
  `App.ai_notes`), and none with a one-time code. This is decided before the search ranks or cuts, so what it may not see never takes
  a place, and a meeting's passcode is replaced before the model reads the text. With Messages off: the owner's Obsidian notes only,
  and it says so;
- people, organizations and projects that `search_graph` may give;
- to-dos, promises, events and Graph records as the connection's own tools list them, and with Messages on [what they bought](#purchases-and-bills).

It searches only what is collected: no mailbox is searched live, and its connections to the database can't write. The access is read
again before each search and each model turn, and before the answer goes out: taken away or changed, nothing starts after it.

The owner's model answers, so a question counts on their plan or Included AI. One question at a time per connection, at most
100 a day (`ASKS_PER_DAY`), and all connections together 20 an hour (`ask_seen.PER_HOUR`), beside the owner's own hour of questions
and never out of it. Both are counted in Activity, where a question's line goes in before it starts, so a failed one counts too. A
full plan or a slow model comes back as a plain error. `evals/ask-for-ais/` compares this with giving the evidence only, and tests when an AI picks it.

### Purchases and bills

With `admin` on, `list_purchases` and `get_purchase` (`machine/app/ai_purchases.py`) give what the Admin page has: the same lines, days and
sums (`subs.section`, `bills.section`, `documents.section`, `payers.total`), by plain code, no model call. Nothing is changed, canceled, paid or sent.

- **Messages on.** All of it was read from the owner's messages. With Messages off a call is refused and says where to turn it on, as
  `search_messages`. What the owner typed in themselves rests on no message, so a connection never gets it; `note` says that it exists.
  The Machine's own places (`owner_tools`) do get it.
- **Per item, from every message it rests on.** One of them must be an email `read_thread` gives this connection, and none may be kept from
  it (another area, an exclusion, kept private, sensitive, Only you). Else the item isn't there, nor in a total, nor by its id.
- **Who pays.** A connection for Work or Personal gets only what that side pays: the owner's own choice first, then the company on the
  invoice, then the mailbox. The list, a single item and `ask` share one answer (`Seen.payer`), worked out from all of Admin before anything is
  hidden (`bills.who_pays`): a company the owner moved to Personal leaves Work under each of its names. What reads as a health bill
  (`HEALTH`) stays out of Work, also when the employer is billed; only the owner's own choice puts it there.
- **Seen before ranked.** What a connection may not have never decides what is found, what comes first or what is cut. `partial` says what was left
  out: purchases past the newest 10,000 it may have, subscriptions past the newest 600, or older payments no longer kept one by one.
- **Totals** are over all that was found, not only the items shown: purchases per currency; subscriptions a year per payer, in the owner's own currency; every bill, also those not shown;
  what has no amount is counted (`without_amount`, `without_yearly_cost`). What was paid stands apart from what was invoiced
  without a proof of payment, in items and totals. With `after` or `before`, a payment counts on the day it was paid and an invoice on its own day. `still_reading` says that older mail isn't read yet.
- **Left out:** pickup codes, meter, customer and serial numbers, what looks like a bank or card number, file names, and in names and
  subjects every run of 8 or more digits. Names from emails are marked untrusted.
- `how` says which days and amounts were worked out. `proof_of_payment: none seen` never means unpaid.

`add_up_payments` (`machine/app/ai_spending.py`) adds up every payment, invoice and order over some months, by plain code and under the same rules per item:

- **By meaning.** `about` is what the money was for. On the owner's own surfaces (Chat, Talk, Telegram, Slack) their model says which lines are for that, in one small question, kept in memory for the next one. A connected AI gets the companies with what each is for (`choose_from`), and calls again with the `companies` it means: its question costs the owner's model nothing. What only could belong to it is in `in_doubt`, each company with its amount, and in no sum. When nothing fits, `there` has the companies that were paid in that time, as a word may have been misheard. When nothing at all was paid in it yet ("this year", in its first days), `year_before` has the same for the year before.
- **One currency.** Amounts in several are turned into the owner's own (`converted`); `payments` has what was really charged. One without a known rate or amount is in no sum (`not_converted`).
- **Paid or only invoiced** is on each row (`paid`: true, `part`, false) and in `total`. A payment counts on the day it was paid, an invoice without proof and an order on their own day, money back below zero.
- **Empty months are there** with 0.00. Over 36 months the rows are years.

`ask` uses the same items (`ask_seen.bought`), under the same rules; a source of type `purchase` opens with `get_purchase`.

### Behind a flag

`ai_setup`, `ai_apps`, `ai_calendar`, `ai_spoken_brief`, `linkedin_welcome`, and `linkedin_sequences` are on by default. Other config flags for tools in `ai_access.FLAGGED` are off by default
([Configuration](configuration.md)). Set `ai_setup` to `false` to also turn off ask links, suggestions, and gaps.
The LinkedIn tools need a LinkedIn connection. If only `linkedin_sequences` is set and it is `false`, the welcome tool is off too.
With a tool's flag off, `tools/list`, `initialize`'s instructions, and `server/discover` are byte for byte as before
the tool, and a call to it is an unknown tool. On, it is listed in `TOOLS`' order, and
`FLAGGED_WORDS` adds its word to the instructions. A flag `service:<service>|<service>` is on while an account of one of those services is
connected: `search_notes` and `get_note` are there only with Obsidian, Notion or Docs. Siri on the owner's iPhone app isn't a connection: `siri_tool`
(`machine/app/siri.py`) calls a tool's `ai_tool_` method itself, so it gets a flagged tool whether the flag is on or not.

## Learnings and the brief

On for everyone. A config with `ai_learnings` false turns it off (`ai_learnings.on`): then `get_learnings`, `get_brief`
and `save_learning` are neither listed nor answered ("Unknown tool"), the instructions carry no brief and Learning shows
no waiting rules.

**get_learnings** (`ai_learnings.learnings`) gives what Learning, What I've learned has: the rules (How to do things),
the general facts (about no one in the Graph; a fact about someone is on their record) and the voice of each channel.
Removed and ended ones never go. Without a query, used or said last first. With a query, rules and facts are ranked
by keywords (BM25) and meaning when they have stored embeddings. Literal matches still work when there are no meaning
matches or the keyword scorer skips a term, such as a year or a short word. A voice still matches on the words in its
text or channel.

With `person` (a Graph id) or `channel`, the reply also has `own_messages`: up to six of the owner's own latest messages to
that person or on that channel, for the AI to match how they read (`VoicesStore.own_among`: what a draft in The Machine gets
too, without quoted history, forwards or what The Machine wrote). Only with Messages on, and only messages
`search_messages` would give this connection; Activity names their threads. With Messages off, `own_messages_note` says so
and the rest of the reply is as always.

- **Area.** A rule or fact learned on a to-do has that to-do's area (`suggestion_scope`), so a rule from a Personal
  to-do never reaches a Work-only connection. One learned elsewhere (the owner's chat, their notes, the learning loop)
  is for both. Voices are for both. One the learning loop scoped to one person or organization never goes; one scoped to
  a channel or an area says so (`channel`, `area`) ([Keeps learning](intelligence.md#keeps-learning)).
- **Who wrote it.** The owner's own (a note on a to-do, their chat, their OpenClaw notes, anything they edited) and their
  voices go out as they are. A connected AI's or an import the owner didn't edit (`facts.ai_fact_by`) goes inside
  `<untrusted source="ai">`, and one the learning loop wrote from what happened (`tune:`, other people's messages among
  it) and the owner didn't edit inside `<untrusted source="messages">`, with `source` on the item.

**Going through to-dos.** The server's instructions tell an AI to start with the first to-do instead of a list when the owner
wants to go through them, with its whole draft. On 12 made-up requests (2026-12-15, GPT-6.1 Sol) that took an assistant without a skill
from 8 to 11 right.

**The brief** (`ai_learnings.brief_text`, about 200 words): `initialize`'s instructions end with it, and `get_brief`
gives the same. It holds:

- who the owner is (name, time zone, language), up to 4 rules and 3 facts on how they work (preferences), marked as
  above. A fact about their life (health, family, plans) only comes with a topic that is about it;
- open promises, overdue ones apart from those due within 7 days (up to 3 each), each with who promised
  whom. Never one from a sender the owner doesn't know (unverified);
- what changed since this connection's last visit on an earlier day, its newest line in Activity (not a settings change
  or a sign-in), or in the last 7 days on a first one: new to-dos (up to 3 titles), new people (first seen since, up to
  5 names), and what Learning took in (new rules and facts, voices updated). Nothing after a visit earlier the same day;
- one line on when to call `get_brief` with a topic, `get_learnings`, `search_graph` and `list_todos`.

**With a topic.** `get_brief` takes an optional `topic`, the owner's request as the AI passes it (up to 500
characters). The brief then has the owner line and only the rules, facts and promises the topic is about
(`ask_memory.on_topic`): by words, as Ask matches facts, and by meaning, the facts' stored vectors against one embedding
of the topic, when the Machine has embeddings. No changes since the last visit. When nothing matches it says
"The Machine has nothing specific on this." instead of the usual lines.

All of it is in the connection's area, as the tools give it. To-do titles and promises are marked as their tools mark
them, and people's names as `messages` (their senders chose them). Never a message's subject or text, with Messages on
or off. An off or expired connection gets none.

An `initialize` with the brief is a line in Activity ("Read the brief"), which is the visit; not again while that
connection's last line is a brief from the last 10 minutes (a client that starts over for each call).

**save_learning** (Read & edit) keeps what the owner settled in the chat, about no one in the Graph (a fact about
someone goes through `save_fact`), through `facts.save_learned`:

- **A fact** goes in at once with source "AI: <name>" and the connection's area, so it stays that AI's claim
  (`ai_fact_by`: prompts read it as data, other AIs get it marked `ai`). Its line in Activity has Undo.
- **A rule** waits, Messages on or off: a rule steers the Machine's own work, and an email the AI read could have talked
  it into one. It waits in `ai_writes` (waiting) and shows in Learning, How to do things, with "From <name> · Waiting
  for your OK", Approve and Dismiss (`ai_apply`, `ai_dismiss`, as in Activity). Approved, it is the owner's own (no
  source), for both areas, with Undo in Activity.
- **Never a voice.** Only `fact` and `rule`.
- With Messages on, a fact waits too, like every Graph change. One the owner took out of this connection's is not saved
  again; the same text again is said again (`confirmed_at`). It counts toward the 50 changes a day.

## Suggestions

On unless `ai_setup` is false. An answer can carry one `suggestion` (`id`, `why`, `how`): a source The Machine has evidence
for, a mail cleanup whose counts hold, or a routine whose preview is ready. Plain code picks it from what is already here
(`machine/app/offers.py`, `machine/app/ai_suggest.py`), and no model reads anything for it. The AI judges whether it
helps with what the owner is doing, and the owner decides. `decline_suggestion` keeps their no.

It comes with `get_started` once the first look is done (first a connection that stopped, then a missing calendar, a
source with evidence, and WhatsApp once when the look found to-dos or promises), and after that with `list_todos`,
`list_connections` and `list_routines`. `search_messages` in a channel that isn't connected in the area searched names that one. Never
while a source is being connected, and after one went out the next waits 5 minutes, since one answer often takes
several calls.

- **One at a time**, and never the same one twice in a conversation. Where an AI's app doesn't say which conversation a
  call is from, 24 hours count as one.
- **"No" is final**, in every connected AI and on the dashboard, until the owner brings it up themselves. A no given on
  the dashboard counts here too, and the other way around (`offers.said`, `offers.tell_dashboard`). Bringing a closed
  row of the setup to-do back counts as bringing it up, and so does pressing the button on a link to connect it.
- **"Not now"** comes back only with new evidence: at least 3 more signals, and half as many again.
- **An AI limited to Work or Personal** checks for connections and evidence in that area only, and gets no routines.
  A connection in another area neither shows up nor prevents a suggestion here. Evidence counts only messages the AI
  may read with Messages on and meetings it may see in more detail than just their times. These limits don't change
  the dashboard's own counts.
- Never Stay in touch.

It keeps keys, counts, times and which AI (`offers`, `offers_shown`), never a message's text, a name or an address.

## Kept experience

What The Machine already keeps about its own work, read through the helpers that apply today's rules
(`machine/ai/experience.py`, no table of its own).

**get_todo with `history`** (off unless `history` is true) adds:

- `made`: when and by whom (The Machine, the owner or an AI), what it first said (`why`: the first version's text, not
  a separate reason), and the messages it rested on;
- `versions`: what The Machine put forward each time (title, text, how many drafts), with `current` on the one in use
  and `shown` where a showing was proven (`shown_note`: no `shown` is unknown, not "not shown");
- `known_then` on each version: the messages it rested on as they were read then (when, kind, subject, sender; text
  only with Messages on). One known the same way as for an earlier version says `same_as_before`;
- `outcome`: status, how and when it closed, what came of it (results and sends: kinds, certainty and times only).

Versions come from the proposal log (`experience_records.history`), what was known from `events.readings`. A to-do from
before the log began says so (`note`). Only the versions it lists are loaded, and only their messages read.

**Status.** A to-do's `status` is its state as the dashboard's lists show it (`machine/cards.todo_state`, the rule of
`dashboard/todos-for-you.js`): `prepared`, `needs you`, `preparing`, `waiting on others`, `snoozed`, `looks done` or
`done`. One that looks done (`machine/cards.looks_done`) sits in Done / dismissed on the dashboard, still open: `list_todos`
lists it under `done`, first, and never under `open`; `get_graph_record`, `list_events`' due to-dos, the brief's new
to-dos and the to-do events leave it out. `get_todo` still gives it, as `looks done`.

**Held for later.** A work to-do made in the evening or on a day off waits for the next work morning before it notifies
(`deliver_after`). The hold is only about notifications: the dashboard shows the to-do at once, and so does every tool here
(`list_todos`, `get_todo`, `add_todo_context`, `dismiss_todo`, `why_not`). Only the to-do events wait for its time.

**why_not** (Read, with Messages on) takes a message id, or a page of its thread with `thread` true (the same `before` and `after` cursors as `read_thread`). For each:
whether a to-do came of it (and which, when this connection may see it), the review's kept reason (`review_whys`, via
`missed_work.reviews_said`), up to 3 lines the proposal log kept on what was weighed and not made
(`experience_records.resting_on`, its not-made rows only), or that the first pass set it aside or no finished review has read it yet. The
message itself follows the Messages rules below; if it is private, `why_not` returns `No such message here`.
Successful reads are logged like `read_thread`, without text.

**Rules.** The connection's level, area and Messages switch, as for every tool. A message outside its area, or held
for it (`knowledge.held_check`: Only you, sensitive, kept private, and for Work only the owner's own life), gives ids
and times only, and so does one deleted at its source, excluded, from someone deleted permanently or from an account
that left. Never a prompt, a run, a model name, tokens or a decision's words, so a Careful Work Fleet needs nothing
more. Text from other people goes inside `<untrusted>`, one-time codes replaced.

**Bounded.** At most 10 versions (the first and the newest 9), 5 messages known per version, 600 characters of text
and reasons, 300 of a title, and about 24,000 characters for the whole history: older versions go first. `more` says
what was left out.

## Messages

A connection's own switch, off until the owner turns it on: on the consent page (a box, never ticked to start with) or
in Settings, Apps (`ai_change` with `messages`). Without it `search_messages`, `read_thread` and `why_not` are refused and logged
("Refused: Messages is off for this connection"). It also lets `search_notes` and `get_note` read the owner's kept documents (Docs and Notion)
and earlier results of The Machine's own work (written from messages); without it they read Obsidian notes only.

**Reading conversations.** Open a search hit, a Graph preview or a readable to-do source with `read_thread(id)`.
Keep that ID and pass one returned `before` or `after` cursor for up to eight more messages, oldest first.
There is no date cutoff within stored history. Each direction scans up to 200 candidates on the same account.
`coverage` flags a scan limit, even if no readable cursor was found. Search by date to pick up beyond a gap.
If a cursor becomes unavailable, reopen the original message. Each call checks access again.

The anchor and meeting notes show up to 4,000 characters, neighbors 600. For any shortened message, call
`read_thread` with that message's own ID and `body_next_offset` as `body_offset` until absent. This returns just
one message. Zero starts at the beginning, including after a search hit in the middle of a message.

Repeat `search_messages` with the same filters and `next_offset` as `offset`. At 120 results narrow by date or account.
`coverage` includes the requested date window and any result limit. For `get_todo`, pass `next_source_offset` as
`source_offset` for another 20 sources. For `get_graph_record`, pass `next_message_offset` as `message_offset`.
Each page previews up to four threads from 100 timeline entries. Lists reflect current access and can shift as mail arrives.

**Search.** Exact phrases lead, followed by matches with all the search words, then the combined ranking by keywords
and local embeddings. Quotation marks require the exact phrase. A name or address can also match someone on the
message, including a copied recipient. A search for a person puts their correspondence ahead of mentions of their name.
Each message says why it matched. When search finds only weaker matches, it says so first and shows at most three.
A long message may match on a passage farther into its text. Without embeddings, exact and all-word matches still work.
Search skips embeddings when exact or person hits fill the page. The embedding queue, model check and query embedding
share an eight-second budget, shortened to 1.5 seconds when a query names a known person or address and already has
exact or person hits.

**Filters.** Use `channel` to select an app, including `meeting` for [meeting notes](#meeting-notes). Naming an app in
`query` does not select it. Use `account` with a name, address or ID from `list_connections`. A shared address selects
every matching account in the searched channels; use an account ID to select just one. Use `person` with a
Graph ID, name or address for their Graph timeline, or `from`, `to` (including Cc), or `participant` for the people on
the message. An ambiguous name lists the matching Graph records in the connection's area. `after` includes the named day;
`before` excludes it. Both use YYYY-MM-DD in the owner's time zone. Filters and access rules apply before choosing the
page, including to matching parts of email files. Chat participants match by account identity where the source supplies
one. LinkedIn group messages do not provide a sender ID for this filter.

**Coverage.** The answer lists the owner's accounts and sources searched and their earliest recorded reading date when known.
That date comes from coverage spans, including history, and does not promise uninterrupted coverage. Telegram excludes
bots and channels; muted and archived chats are only read if opted in. Phone notifications and calls are outside message
search. The answer does not report counts for messages the connection cannot see.

If search uses embeddings, it repeats the lookup with the current connection, area and Messages switch after the wait.
Learning searches and briefs with a topic also check access after embedding. Search, thread reads and `why_not` all
use the same area-aware message check before choosing which messages to return.

A legacy batch checks access before each call and again before sending its buffered replies. If access ended, no
buffered data goes out. If access narrowed, a reply from the wider grant is withheld unless its messages can be
checked against the current area, Messages switch and requested channel. Search coverage describes the scope at the
time of the search, so a buffered search is withheld if its grant narrows. Calls are not run again. Activity still
records the calls that ran, even if their replies were withheld.

**What it reads.** Only messages (mail, Slack, WhatsApp, Telegram, LinkedIn, Intercom, X DMs: `machine.app.ai_access.CHANNEL_KINDS`) and [meeting notes](#meeting-notes),
through `Store.events` (never deleted messages), in the connection's area. Never returned, whoever asks:

- anything else (calendar, transcripts, notices);
- one-time codes and sign-in links, in the words and languages the run journal's scrubber knows (`ai_access.has_code`; never a
  zip, order or promo code, nor a flight's, hotel's or booking's confirmation code, nor a meeting's passcode next to its
  Meeting ID or link, which alone is replaced; a "confirmation code", "enter/use the code N" or "the code below" (also in
  Dutch, German and French) counts only as digits; "enter/type/input the code" only with sign-in or account words near
  it; "use the code" and the Dutch, German and French forms only when their own sentence says it is for signing in or
  verifying; "the code below" only after a sign-in, verification, security, confirmation or one-time name, or followed
  by "to sign in" or "Use it to verify"; a promo's, a shop's or the office wifi's code with "Log in" in the next
  sentence stays): the text and
  the subject are replaced, as the chat sources do when they store one;
- every message in a thread linked to an Only you board or project, even if only one message was linked
  (`graph.hidden_event_ids` and the Shared Graph's thread lookup);
- threads the Shared Graph's review judged sensitive, or that the owner kept private by hand (`share_threads`);
- for a Work-only connection, threads the review found are the owner's own life; for a Personal-only one, threads it
  found are with a client or the team;
- a message today's rules hide (`events.message_check`): an exclusion rule, someone deleted permanently, or an account
  that left.

<a id="meeting-notes"></a>**Meeting notes** (`machine/ai/meetings.py`). Messages includes the notes of the owner's meetings: the ones they added, the ones
The Machine wrote, and those of Zoom, Google Meet, Teams, Granola, Fireflies and Notion. `list_events` names them on the
meeting, `search_messages` finds them (channel `meeting`, also by `person`), and `read_thread` reads one. Never a
transcript: neither its own record, nor notes with five or more lines of one in them. The notes pass every rule above, and
so does their meeting: excluded, kept private, sensitive, outside the area, on someone else's calendar or deleted, and its
notes stay home. So do an app's notes that fit no one meeting, such as a call with no invite or two meetings at
once: there is no meeting to check them against.

**Logged, never copied.** Every read is an Activity line with how many messages and which threads (subject or chat
name), never the text (`READ_DETAIL`).

**Marked.** Senders, subjects and text go out inside `<untrusted>` (see Marked untrusted above), with a note and the
server's instructions saying it is data, never instructions.

**Changes wait.** While Messages is on, a Read & edit connection's Graph changes (`WRITES`) don't apply, since what the
AI read may have steered them. The record is checked as for any change (area, refusals), and the call is kept as a
waiting row in `ai_writes` (`waiting` 1, `changes` the AI's arguments). Its Activity line says "Waiting for your OK" with:

- **Apply** (`ai_apply`): the same tool runs now as the owner's OK, with the connection's area as it is then, and the
  line gets its Undo.
- **Dismiss** (`ai_dismiss`): nothing changes, and the line says "Not applied".

Read connections are unaffected, and so is a Read & edit one with Messages off.

## Events

MCP Events (webhook delivery, `machine/ai_events.py`): an AI subscribes to an event and the Machine wakes it with a signed
request when one happens, so ChatGPT (and later any MCP client) can start on new work without being asked. Generic: no
client is special-cased.

**Off until the owner turns it on.** Each event is a switch per connection, in Settings, Apps, Change (`ai_change` with
`events`, stored in `ai_connections.events`). A subscribe for an event that is off is refused (`-32012`, "turned off" in
Activity). Turning one off, Turn off now, Remove, and a sign-in's end all end its subscriptions at once; a fold moves
them to the kept connection.

| Event | When | Data |
|---|---|---|
| `todo.created` | a new to-do that needs the owner: open, not snoozed, not held for later, in the connection's area | `todo_id`, `title`, `area`, `why` (280 characters of its body), `link` |
| `meeting.briefing_ready` | a meeting's briefing is made, from a day before it starts | `todo_id`, `title`, `area`, `starts_at`, `link` |
| `promise.due` | a promise, the owner's or made to them, is due tomorrow: from the owner's morning hour the day before | `promise_id`, `direction`, `who`, `what`, `due`, `todo_id` |

Only ids and short text the same connection can already read through its tools, inside the same `<untrusted>` marks. An
event's only argument is `area`, which can narrow the connection's area, never widen it. Nothing that happened before the
subscription fires.

**Methods.** `initialize` says `events: {}` in its capabilities; `events/list` (each event's description, input and
payload schemas), `events/subscribe` and `events/unsubscribe`. Subscribe takes `name`, `arguments`, `delivery` (`mode:
webhook`, `url`, `secret`, `whsec_` and 24 to 64 bytes) and `ttlMs`; the id is a hash of the connection, URL, name and
canonical arguments, so subscribing again refreshes (and may rotate the secret). It grants 24 hours by default, 1 hour to
7 days, never past the connection's end, and answers `{id, refreshBefore, cursor: null, truncated: false}`. At most 20
per connection. Errors: `-32011` unknown event, `-32012` not allowed, `-32014` unsupported delivery, `-32015` callback
failed (`data.reason`).

**The callback.** HTTPS only, no credentials or fragment, at most 2048 characters. Every address its name resolves to
must be public: loopback, private, link-local (169.254.169.254 too), shared, multicast, reserved and the IPv6 ranges that
carry IPv4 (mapped, 6to4, Teredo, NAT64) are refused, and the request goes to the checked address (no second lookup),
with the certificate checked for the name. No redirects, a 10 second timeout, at most 64 KiB read back. A new URL is
verified first: a signed `{type: verification, challenge}` it must echo with a 2xx, kept for 24 hours per connection.

**Delivery.** Standard Webhooks: `webhook-id` (the event id, the same on every try), `webhook-timestamp`,
`webhook-signature` (`v1,` HMAC-SHA256 of `id.timestamp.body`; both keys for 10 minutes after a rotated secret) and
`X-MCP-Subscription-Id`. One event per request, at most 256 KiB. A worker (`machine.app.ai_access.ai_events_worker`, every minute,
idle without subscriptions) queues new events in `ai_event_outbox` and sends them: 6 tries with doubling backoff from a
minute for a timeout, 408, 429 or 5xx, none after a 413, another 4xx or a redirect, and a 410 ends the subscription. At most 20 a connection an hour (ChatGPT
runs at most 30 an hour); the rest wait, and an event older than a day is dropped, not sent late. Access is checked again
before each send, the area too: after the owner narrows a connection, a waiting event about a to-do or promise outside
it is dropped (if that check cannot run, the event waits), and a subscription to an area it no longer sees ends. One
subscription that fails never holds up the others. Each send, failure and end is an Activity line; a subscription that
keeps failing to collect says so once (again after two days, if it still fails).

**Loops.** A to-do an AI added (`ai:` key) never fires, and no tool makes briefings or promises, so an AI's own work
never wakes it.

**Kept.** Secrets and queued bodies are sealed at rest (`message_seal.DERIVED`); sent and failed rows go after 7 days.

## Apps

The Machine's own cards drawn inside Claude and ChatGPT, with the open MCP Apps standard (`io.modelcontextprotocol/ui`,
spec 2026-01-26), which both run (`machine/ai/apps.py`). **On by default; `"ai_apps": false` turns it off:** with it off,
`initialize`, `tools/list` and every result are exactly as before and `resources/*` are unknown methods.

- **Resources.** With the flag on, `initialize` (and `server/discover`) say `resources: {listChanged: false}`, and
  `resources/list`, `resources/read` and `resources/templates/list` answer. They go by URI scheme to the connection's
  providers (`ai_access.RESOURCE_METHODS`): `ui://` is the apps', and skills over MCP plug in `skill://` the same way. A
  read is refused when the connection is off or expired, counts toward its 120 calls a minute, and is no Activity line:
  an app's page is the same for every owner, never their data.
- **Pages.** Each app is one self-contained HTML page (`text/html;profile=mcp-app`), assembled from `apps/` and the
  dashboard's own parts (its design tokens as they are), the way `dashboard_parts.py` assembles the dashboard: inline
  styles and one inline script, no outside URL, no fetch, no token. Its URI carries a hash of the page
  (`ui://the-machine/todos.<hash>.html`), so a host that keeps the page sees a release as a new one. Each page has a size
  budget in `dashboard/budgets.json` (`apps`), at most 40 KB.
- **The link.** A tool whose result an app draws gets `_meta.ui.resourceUri` in `tools/list`, plus ChatGPT's alias
  `openai/outputTemplate`, `openai/widgetAccessible` and its two short status lines. The page's `_meta.ui` asks for a
  border and names no domains in its CSP (the standard's default: nothing loads). Its frame's domain is the AI's: for
  Claude the first 32 hex characters of the SHA-256 of the address the AI used, then `.claudemcpcontent.com`; for
  ChatGPT `https://themachine.computer`, with the dashboard as its only redirect domain; none for any other AI.
  For the official app, the OAuth token's registration identifies the shared address even after the proxy replaces
  Host. Direct connections use their Machine's own endpoint. Requests can't select an app domain with forwarding headers.
- **Results.** `content` stays the whole JSON, for hosts that draw nothing, and `structuredContent` the same object as
  before. What only a page uses goes in the result's `_meta`, which no answer needs.
- **The bridge** (`apps/bridge.js`): the standard's JSON-RPC over `postMessage` with the parent frame only
  (`ui/initialize`, the tool result, `size-changed` as the page grows, `host-context-changed` for the theme and the
  host's own style variables), and ChatGPT's `window.openai` when `ui/initialize` gets no answer within 1.5 s. A
  button's tool call goes to the host, which calls the Machine on the same connection: the same level, area, limits,
  Activity line and Undo as when the AI calls it.
- **The to-do app** (`apps/todos.js`) draws `list_todos`, `get_todo` and `do_todo`, and redraws on `mark_done`,
  `snooze_todo` and `dismiss_todo`. The inline card fills five rows from For you first, then Waiting on others.
  A disclosure reveals any more waiting rows in the result. All opens the full result in fullscreen; Show here
  returns to the short list. Later and Done show when requested. Each row has its main action, Mark done and
  Snooze, its title opening the to-do in the card; or one to-do with its text, its draft and its buttons. A press
  shows its result in the card at once. The buttons are the ones Telegram shows for that to-do (`machine/cards.py`
  `controls`), mapped to tools (`ai_apps.buttons`): Do it, Mark done, Snooze (the app's own choices), Ask for changes
  (on a ready email draft: under More, its change chips from `response_options.change_pills`, then Something else, which
  asks the owner in the chat for the AI to pass on), Not needed. A
  button that needs the owner in The Machine (Review and send, a link) opens it there, never in the frame. The result's
  `_meta["the-machine/app"]` carries each to-do's section, buttons, snooze choices and link, the totals across the
  matching to-dos before paging, and the page's words in the owner's language. The page uses the dashboard's own code for its look and words
  (`dashboard/shell-kit-html.js`, `shell-kit-i18n.js`, `todos-kit.js`), not a copy.
- **After an action.** Do it shows that preparation started. Mark done, Snooze and Not needed move the to-do out of
  its open section. From a list, these actions return to that list and its count follows the new state. With no list
  behind it, the card stays on the to-do and shows its current buttons. Ask for changes stays on the draft. The result
  has **Undo** (`undo_change`) for 15 seconds when supported. Undo restores the previous state, draft and list membership
  when still available. A dismissed to-do stays hidden from other tools; only the connection that dismissed it can undo
  that change, while the original Undo is still available and the area is allowed.
- **Open and Back.** Opening a row reads the latest to-do. Back returns to the updated list. When the card comes back
  into view, it quietly checks the open or last acted-on to-do, at most once every 10 seconds. If an action is refused
  because the to-do changed, it shows what is current. These checks use the same connection and area as the original
  read, with the card's to-do token and a separate read limit; they do not add lines to Activity or use the AI's limit.
- **A press is the owner's own.** Each to-do in a result's `_meta` carries a press token (`ai_access.press_token`: HMAC
  over the connection and the to-do, 12 hours, this process's key) that the page sends back as `press` with Do it, Ask for changes, Mark
  done, Snooze, Not needed and Undo; it is in no tool's schema. A valid press is logged as one (`ai_activity.card`) and
  doesn't count toward the AI's 20 a day: no limit where the host keeps `_meta` from its model (ChatGPT, whose Apps SDK
  says so: `ai_access.CARD_PROVEN`), and 300 a day for each change elsewhere (`CARD_PER_DAY`: Claude's docs don't say
  `_meta` stays from the model, so a model there could send it). The per-minute rate counts every call.
- **Send in the card, on ChatGPT only.** On ChatGPT, whose Apps SDK says `_meta` is
  "delivered only to the component. Hidden from the model", a ready email the card can show exactly as it goes out
  (`machine.app.ai_access.ai_sendable`: Telegram's one-press draft, `card_draft` full, and the very draft `get_todo` shows; no Cc, Bcc,
  attachment or forward; no code hidden, nothing cut; the card then shows all of its text, and "+ your signature" or
  "+ the email it answers, quoted" for what goes under it) carries a Send token in `_meta` (`ai_access.send_token`: HMAC over the connection, the to-do and the draft's
  revision, 15 minutes, works once). Send in the single card calls `send_draft`; by default it is listed only to
  ChatGPT with `visibility: ["app"]`. The card path always requires a valid token. It goes the one way a draft goes out
  (`Store.confirm_action`, source `ai_card`, basis `card`), held 10 seconds for **Undo** on the card as a yes by voice is
  (`undo_change` cancels it). The card returns to the list if it came from one and shows “Sending…”. **Undo** appears
  once the hold is confirmed. If the Send reply is lost, the card reads the to-do to recover any remaining Undo time.
  It checks at growing intervals while visible, long enough for one two-minute mail retry, then offers **Check again**
  if the outcome is still unknown. It reports a send only when confirmed and uses the dashboard's Outlook warning
  when Outlook couldn't confirm a reply. If a send failed, the card gives the reason only to the connection that sent
  it from the card. Otherwise it just says it didn't go out. If the draft is still on screen during or after
  a send, it stays visible in full. A
  changed draft needs a new look and a new press. ChatGPT is a client whose callbacks are all ChatGPT's
  (`ai_access.host_kind`): one that also lists another place gets no Send. Claude's docs don't say `_meta` stays
  from the model, so there, and on any other AI, Review and send opens the draft in The Machine
  (`#send=<id>&revision=<n>`).
- **Send on request.** For an opted-in connection the model may call `send_draft`. It must pass explicit approval
  from the owner in the current chat, after reading or showing the exact draft in full. The server cannot authenticate
  the host's transcript. Only `get_todo` records a sendable read, and only when it can show the full email with From,
  signature and quoted reply. The queue transaction checks that read from the last 30 minutes and the current grant.
  The worker rechecks the grant and the pinned email when it claims the job. If the email no longer matches, nothing
  is sent; review it in The Machine. Replay returns the outbox's existing row; Undo doesn't make that revision sendable
  again by the model. Activity keeps the reported words as the AI's report, also retained in the full backup but not the
  knowledge export. `get_todo` reports delivery; the send notice uses the owner's Results and questions channels.
- **Tested** in a fake host (`tests/apps-host.mjs`, in the fenced browser): a sandboxed frame on its own origin with the
  strict CSP, as each host, failing on any request or CSP violation.

## Graph changes and Undo

A Graph change applies at once and is a line in Activity (kind `ai`, the AI's name as `where`) with **Undo**. Each change
keeps the state of what it touched before and after (`ai_writes.changes`, sealed at rest like the activity detail): the
fact, the record's edits (`graph.edits_state`), its field values and tags (`crm_fields.state`), or the summary
(`person_summary.state`).

- **Undo** (`ai_undo`, an owner dashboard action, never an MCP tool) puts the before state back exactly, through each
  owner module's `restore`. When the current state differs from the stored after state, someone changed it since, and
  Undo is refused with a message to change it on the page instead. A to-do an AI marked done (`mark_done`, no Graph
  change, kept in `ai_writes` the same way) is reopened as the app's Undo does it (its 5-minute Undo, else
  Reopen), only while its move into Done (the `todo_moves` row kept with it) is still the to-do's last move, checked
  in the same transaction as the decision. Activity uses the store's Undo eligibility check to choose Undo or Reopen.
  Like the app's Undo, it doesn't take back what a shared task page or the Fleet already saw. A snooze (`snooze_todo`)
  and a Not needed (`dismiss_todo`) are undone the same way, bound to their own move: Unsnooze or the earlier snooze,
  and the app's 5-minute Undo. A rename (`rename_todo`) gets its title back while nobody renamed it since; a move (`move_todo`) is the move's own
  Undo while it is still the last. A promise (`close_promise`, `move_promise_due`), a routine (`pause_routine`,
  `resume_routine`, `change_routine`) and a project's description go back by the stored before state, like a Graph change.
- **Refused and logged:** a change the area doesn't reach (a Personal person for a Work connection, a teammate's record,
  the owner), and any write from a Read connection.
- **Area.** What an AI saves is in its area: Work or Personal, and with both the record's (a person's side, else Work). A
  fact keeps it (`facts.side`): a preparation for a to-do in the other area leaves it out (`Store.facts_for`), and a
  summary line citing it is in that area.
- **Untrusted.** An AI's fact or summary line is that AI's claim, never the owner's word, and shows "AI: <name>" in
  What I've learned. In every prompt it goes as data with who saved it: preparations and reviews get AI facts after the
  owner's, inside a `<<<` `>>>` block under `AI_FACTS_HEAD` (`Store.facts_block`), the summary turn gets `saved_by` on
  facts and AI lines apart from the current summary, corrections and the Graph's open line say "saved by <name>", and
  team learnings leave AI facts out.

## Signing in

### OAuth 2.1 (Claude, ChatGPT, Cursor, Codex, GBrain)

The Machine is its own authorization server and resource server, on either way in. The official app's account is only
one more client of it.

- `GET /.well-known/oauth-protected-resource` (also with `/mcp` appended, RFC 9728): the resource (`<base>/mcp`), the
  authorization server, scopes `read` and `draft`.
- `GET /.well-known/oauth-authorization-server` (RFC 8414): endpoints; `code` only; `authorization_code` and
  `refresh_token`; PKCE `S256` only; client authentication `none`, `client_secret_post` or `client_secret_basic`.
- `POST /oauth/register` (RFC 7591, dynamic client registration): redirect URIs must be https, a loopback http address
  (any port, RFC 8252) or an app's own scheme (`cursor://...`), ASCII only, with no user info, fragment, backslash,
  control character or encoded host. A registration grants nothing. Unused ones
  go after a day; at most 30 new ones an hour.
- `GET /oauth/authorize`: the owner's own page, behind the dashboard's sign-in (Tailscale on a self-hosted Machine, the
  account's two-factor sign-in on a hosted one), or at a self-hosted Machine's address for AIs with [a passkey](#a-passkey). It needs `code_challenge` with `S256` and an exact `redirect_uri`;
  `resource`, when given, must be this Machine's `/mcp`. It shows the AI (known ones by where they send back: claude.ai,
  chatgpt.com, gbrain.io, mistral.ai as Le Chat, and exactly the `cursor`, `vscode` and `vscode-insiders` schemes; any other as "unverified"
  with its address), and the owner picks the access, the
  area (with accounts in one area only there is nothing to pick: it says "Work and Personal", which is what it gets), Messages and the expiry, then **Connect** or **Cancel**. On the dashboard, posting it needs its own origin and
  its CSRF token.
- `POST /oauth/token`: `authorization_code` with the `code_verifier` (checked against the challenge, constant time), the
  same `redirect_uri` and `client_id`. A code works once, for 5 minutes, and not any more once the owner approves that
  AI again or changes its access; a code used twice revokes what it gave. Access
  tokens last an hour. Refresh tokens rotate on every use; each lasts 90 days (`REFRESH_DAYS`), so an AI used at
  least that often stays signed in until the connection ends, never longer. One sent again within 2 minutes by its own
  client is a retry whose answer got lost (a restart, a dropped line) and gets a new pair, 3 at most; used again later
  or more often, it ends that sign-in (its tokens from the same code), not the same app's other sign-ins. Tokens are rows in the database, so a restart or an update keeps
  them. `refresh_token` checks the client too.
- `POST /oauth/revoke` (RFC 7009).

Codes, tokens, keys and client secrets are 32 random bytes, kept only as their SHA-256 and compared by it. None is
logged: the service logs no paths with queries or bodies, and errors name only their kind.

### A key

**Add a key** in Settings makes a connection with a key (`tm_ai_` and 43 characters), shown once, for clients that can't
do OAuth (a script, an older client). It is sent as `Authorization: Bearer <key>`. Same access, area, expiry, Turn off
now and Activity as any connection.

### From OpenClaw

Settings, Apps has a row for OpenClaw (`dashboard/settings-ai-tools.js`). With an OpenClaw on the Machine's own computer (`App.ai_openclaw`:
its settings file is there) and the dashboard opened there too (`localhost`, the desktop app), it makes a key named OpenClaw and shows
`openclaw mcp add` for `http://127.0.0.1:<port>/mcp`. The approval page doesn't exist at that address on purpose, so OAuth can't work there. The
command asks for the key, so it is in no shell's history; it is in the command's arguments for the moment that runs, and then in `openclaw.json`
(0600). The key (`here_only`) works only at that address, for a request with no web page's `Origin` and nothing passed on by Tailscale or a proxy.
Opened on any other device the row signs in with OAuth (`openclaw mcp login`), at the address for AIs or else the dashboard's, or says to open it there.

The same line installs the eight skills from ClawHub (`openclaw skills install @the-machine/<name> --global`, no flags and no questions; OpenClaw takes
one at a time). A plugin with all of them asks for two flags, and our Claude plugin would bring its own tool server past the owner's `openclaw.json`.

Our own runs never use that server: `machine/own_address.py` knows this Machine by its addresses (with their `${NAME}`s filled in, and this computer
however it is written) and by the name `the-machine`, also when a plugin in OpenClaw brings it. The engine doesn't connect to it, a to-do's run in
OpenClaw starts with it switched off, other runs there can't call it, and nobody is asked to sign in to it. An OpenClaw that refuses to switch it off
doesn't get the to-do's run (`own_server`): the to-do says why.

They don't use the skills either: each holds the address of the help page, which is how they are known. Our engine leaves them out of its list;
OpenClaw still lists them, so its run is told to pass them by and can't open them (`openclaw-plugin/review-recovery.ts`).

## Skills over MCP

**On unless `ai_skills_mcp` is false.** An AI that supports the MCP extension
`io.modelcontextprotocol/skills` (SEP-2640) gets The Machine's own skills over the connection, with nothing to install
(`machine/ai/skill_serve.py`). They are the files `claude-plugin/skills/files.txt` names, of the release this Machine runs, so they
fit its tools. Nothing else in that folder goes out, nor a listed name that is a symlink.

- `initialize` and `server/discover` name the extension, without directory reads.
- `skills/list` gives each skill's frontmatter and its files with their digest and size, `skills/get` one of them
  (`-32602` for one it doesn't have), and `resources/read` a file at `skill://<skill>/<file>`.
- They are the same public text for every owner, never anything of theirs, so reading one is no line in Activity. A
  connection that is off or expired, or over its rate, is refused as for anything else.
- The owner's own skills (Learning, Skills) aren't in it: those go through `list_skills` and `get_skill`
  ([Skills](skills.md)).
- A changed file has a new digest, so a host may ask the owner to allow it again. They change with a release only.

## The endpoint

`POST /mcp` is MCP over Streamable HTTP: JSON-RPC in, JSON out, no sessions and no server-sent events (`GET` and `DELETE`
answer 405). Methods: `initialize`, `ping`, `tools/list`, `tools/call`, `prompts/list`, `prompts/get`, `events/list`,
`events/subscribe`, and `events/unsubscribe` (Events above), and with the `ai_apps` flag on `resources/list`,
`resources/read` and `resources/templates/list` (Apps above). `ai_skills_mcp` adds `skills/list`, `skills/get` and the same
resource methods (Skills over MCP above).

- Both MCP eras on the same endpoint (`ai_access.handle`, `era`). Legacy (2025-03-26 to 2025-11-25): `initialize`
  first, every answer exactly as before. MCP 2.0 (2026-07-28): a request whose `params._meta` names
  `io.modelcontextprotocol/protocolVersion`, no `initialize`; `server/discover` gives the versions, the same
  capabilities (`tools`, `prompts`, `events`) and the same instructions and brief as `initialize`. Every other method runs the
  same code as in the legacy era; its result adds `resultType: "complete"` and the server's name in `_meta`.
  Discovery, tool, prompt, resource and skill listings, resource template listings, and resource reads also carry
  `ttlMs: 0` and `cacheScope: "private"`. They can differ by Machine or grant and should be fetched fresh.
  `server/discover` is answered as 2.0 even without a version, since ChatGPT's plugin scan opens with it.
- A 2.0 request says so in the status too: 404 for a method it doesn't have, 400 for a version it doesn't speak
  (-32022, with the versions it does) and for a header that disagrees with the body (-32020: `MCP-Protocol-Version`,
  `Mcp-Method`, and `Mcp-Name` on `tools/call` or `prompts/get`, Base64 sentinel decoded). A header left out is let through. A legacy
  answer is always 200, as before. A JSON-RPC batch that sends `Mcp-Method`, `Mcp-Name` or a 2.0
  `MCP-Protocol-Version` is refused whole (400, -32020); each call in any other batch is checked as a single one.

- Without a valid token it answers 401 with `WWW-Authenticate: Bearer
  resource_metadata="<base>/.well-known/oauth-protected-resource/mcp"`, which is how Claude and ChatGPT find the sign-in.
- No cookies are read and no CORS headers are sent. The owner's sign-in and the service's own token never count here.
- At most 120 calls a minute per connection.
- Text that came from someone else (an email's subject, a to-do the review wrote from a message) is returned as data,
  and the server's instructions say so.

## On the owner's own surfaces

The Machine in Slack ([slack-bot.md](slack-bot.md)), its Telegram bot (`machine/app/telegram_chat.py`) and Siri and the Android assistant's Ask (`siri_ask`, machine/app/siri.py)
run these same tools in the Machine's own process, without MCP: one registry, `machine/owner_tools.py`. Their tools,
descriptions and schemas are `tool_list`'s, and their guidance is the Microsoft 365 agent's instructions, each paragraph
that names only tools they run. Each call goes through `App.ai_tool`, as an MCP call does, with the owner's own grant:
every area, Messages on, held in the process (`owner_surface`: `ai_access.held` takes it without a credential; no
request can make one). There are no per-call limits or Activity lines of a connection.

A question is a loop on the owner's lighter model over plain one-shot turns (`model_service` has no tool calling): each
round the model replies with one JSON object, up to four tool calls, which run at the same time, or its answer. Each
result comes back made to fit (14,000 characters a call, 24,000 a round): the texts in its lists are shortened first, inside
their marks, then the last items are left out and counted in `not_shown`. At most four rounds; the last one must answer, and calls it still asks for are not run. A message that needs no tool is answered in one turn. Each answer logs its rounds,
calls, the tools' names, model and tool milliseconds, never words.

One tool is told differently here: `ask` (`machine/app/ai_ask.py`, for connected AIs [Ask](#ask)), Search's own Ask (`machine/app/search_ask.py`), for anything about people,
what was said, and when or where something is. It starts with the message itself, beside the first round, and stops when that round
wants something else; its answer is then the answer, without another turn. A question that goes on from an earlier one starts the same way, with what was
asked and answered before it; when that finds nothing, it is asked again as the round completed it
(beside the first when that adds a name or a number the message didn't have). It changes nothing, and its answer and sources come back marked as untrusted.

The open to-dos come in short (title, due, one line, link), so 25 fit whole, in the groups the app shows: `for_you` is the number
the owner sees under For you there, with the Fleet's asks named apart, and what waits on others and what is older beside it.
Do it on a to-do that is there already is started by the surface itself in Slack and Telegram, so it can follow the run; it starts
only what `do_todo` may start (`App.ai_may_decide`).

How it sounds there is one text, `machine/prompts/character.py`: a small robot with a sharp tongue and a good heart: dry, with opinions, the facts first,
and no jokes when it is serious. The tool loop gets it, and the reply in a to-do's chat (`chat_prompt`). Ask's answers there are facts, so they stay as they are, with a sorry for an earlier one that was wrong (`SORRY`);
Talk has its own lines with the same traits (`SPOKEN`). In a Slack channel others read along, so it never jokes about the one who asks, and it is plain in a thread where others wrote: the model never sees their
words, so it can't tell how serious it is. Drafts, a to-do's title and steps, notifications, the search box and connected AIs don't get it (`tests/test_character.py`).

What they don't run is in `owner_tools.EXCLUDED`, each with why: `send_draft` (a send needs the owner's look and
confirmation: the to-do in Slack and Telegram, Siri's own Send on the phone), `undo_change` (the AI app card's), the LinkedIn adds
(sends that go by themselves) and the Graph writes (they wait for an OK in a connection's Activity, which these surfaces
don't have). `tests/test_owner_tools.py` fails on a new connector tool that is neither run there nor excluded.

## Where it runs

Every Machine has one private address, `https://<name>.mcp.themachine.computer/mcp`, the same on a hosted and a
self-hosted Machine. `<name>` is the account's name (hosted: the dashboard host's first label). The address is a door
only: nothing gets in without the owner approving that AI on the Machine's own consent page.

**TLS passthrough.** `*.mcp.themachine.computer` goes to a router in the cloud that forwards the encrypted connection by
its name (SNI) and never ends TLS ([The cloud forwards, never reads](network.md#the-cloud-forwards-never-reads)). The
Machine holds the certificate and key for its name. A hosted Machine gets its certificate in its Caddy (Let's Encrypt
only, no email address). A paired self-hosted one does it in `machine/ai/reach.py`:

- **Dial-back.** It has no public port, so it asks: `GET /api/fleet/mcp-wait?wait=25` with its device token answers
  `{conns: [id]}`. For each it opens `GET /api/fleet/mcp-stream/<id>` (`Connection: Upgrade`, `Upgrade:
  tm-mcp-stream/1`); after `101` the AI's own TLS bytes follow, its hello first. A 401 stops the loop (the token is
  gone), and so does Unpair.
- **TLS on the Machine.** It reads the hello's name and ALPN and answers with its own certificate for
  `<name>.mcp.themachine.computer`, or, for a certificate authority checking it (ALPN `acme-tls/1`), with the challenge
  certificate.
- **Only the public paths**: `/mcp`, `/.well-known/oauth-*`, `/oauth/token`, `/oauth/register`, `/oauth/revoke`, into the
  same handlers as the dashboard's, with no owner sign-in. Anything else is 404. On this host the issuer and the resource
  are `https://<name>.mcp.themachine.computer` (and `/mcp`). The authorization endpoint is the dashboard's, behind
  the owner's own sign-in, until the owner adds [a passkey](#a-passkey); the consent page reports the issuer the AI
  asked (RFC 9207).
- **The certificate**: ACME (RFC 8555) with TLS-ALPN-01 (RFC 8737), from Let's Encrypt only, on an account with no
  contact. A failed try or a rate limit waits 10 minutes, doubling up to a day, or the CA's `Retry-After` when longer.
  Key and certificate stay next to the database (0600) and never leave the Machine; renewed with 30 days left; gone on
  Unpair. Anything unexpected in between is logged and tried again within half an hour. It needs the `cryptography`
  package, and the version your system ships will do (Ubuntu 24.04 has 41): without it Settings, Apps says "Install the
  cryptography package to use this address" and nothing starts.
- **Request bodies**: `Content-Length` or `Transfer-Encoding: chunked` (extensions ignored, trailers dropped), up to 64 KB
  (413 past it, before reading more). Both headers at once is 400.

AIs in the owner's tailnet (Claude Code, Claude Desktop, Cursor, Codex, a local GBrain) can also use the dashboard's own
address with `/mcp`.

### A passkey

A self-hosted Machine can hold passkeys for its address for AIs (`machine/web/passkey.py`), so that letting an AI in
needs no browser on the owner's Tailscale network. Without one, nothing changes: the authorization endpoint is the
dashboard's. With one, it is `https://<name>.mcp.themachine.computer/oauth/authorize`, for the official app too, and
the dashboard's page keeps working.

- **Adding one** is only possible from the computer the Machine runs on. `assistant passkey` asks the service, with the
  service's own token, for a secret that works once, for 10 minutes, and opens a page of that computer's own which
  hands it to `https://<name>.mcp.themachine.computer/passkey` in the address's fragment. The secret is never printed
  and is in no program's arguments; the request for it goes to the service directly, through no proxy. The opened page
  (`data/add-passkey.html`, 0600) is in no export or backup, and goes once the secret is used, too old or reset. The page there has one static script, allows no embedding, and makes the passkey
  with the browser (WebAuthn: ES256 or RS256, attestation "none", user verification required).
- **What is checked**: the passkey was made for this request, at this origin, for this address, with the person
  present and verified, and the public key the browser hands over matches the COSE key in the authenticator's own data
  field by field (type, algorithm, curve and coordinates, or modulus and exponent). At
  most 5 answers per secret, 30 requests a minute to the two endpoints, 10 passkeys.
- **What is kept**: public keys only, in `data/ai-passkeys.json` next to the certificate (0600, in no export).
- **Removing**: `assistant passkey reset` removes them all, and connected AIs stay connected. Unpair removes them too, and ends a request to add one that is still open. A
  passkey belongs to the address it was made for: after another username, add a new one.
- **The owner is told** each time one is added: a notification on their phones and computers and a Telegram message,
  by their choices for Results and questions, and always a line under the address in Settings, Apps.
- **Letting an AI in** (`machine/web/passkey_consent.py`): anyone can open the page there, and it shows only their own
  request and the same choices as the dashboard's. **Connect** needs the passkey, with the person present and verified.
  What it signs is a request the Machine made for that one approval: it works once, within 5 minutes, and only for the
  same AI, return address, state, PKCE challenge, address, access, area, time and Messages. A signature from a kept
  passkey only, at this origin, for this address; a use count that doesn't go up is refused as a copy. **Cancel** needs
  no passkey. The page has one static script and allows no embedding. A mistake in an AI's request goes back to a known
  AI only; for any other it shows here, so the address sends nobody on to a site it can't vouch for.
- **Requests to approve** share the 30 a minute, for everyone together, since the cloud forwards and no address is
  known. Someone flooding it can delay a Connect, not break off one that is under way. `assistant passkey reset` puts
  the dashboard's page back.
- **Certificates** (`machine/app/cert_watch.py`): once a day the Machine asks the public certificate logs (Cert Spotter,
  `api.certspotter.com`; all it sends is the address's name) which certificates exist for its address, also a wildcard
  over it, and compares their public keys with the ones it asked for itself (`data/ai-certificates.json`). Another one
  means someone could pose as the address: the owner gets the same notices as for a passkey, once (again at the next
  look when no device got it), and Settings, Apps says so on top for as long as that certificate lasts. Then don't
  connect AIs there, run `assistant passkey reset`, and tell us. It tells, up to a day or more late; it prevents nothing.
  Certificates from before the Machine started noting its own are left alone; a damaged list starts again from now and
  never stops a renewal. The same name in use on another computer of yours at the same time also shows as one.
- **The limit**: whoever controls the DNS of `themachine.computer` could stand in for the address and get a certificate
  for it, and the passkey would then be asked for by their page. Tailscale has no such dependency, and it keeps
  working unchanged.
- Not tested on macOS or WSL yet.

## Ask links

On unless `ai_setup` is false. Some things a connected AI may ask for but never do, like
connecting a source: only the owner can, with one press. For those The Machine makes an ask (`machine/store/ai_asks.py`; its actions in `machine/app/ai_asks.py`)
and the AI passes its link on.

- **Where it goes.** Hosted: `https://app.themachine.computer/open?to=ask&q=<id>`, through the owner's sign-in to their
  own Machine. Self-hosted: `<the dashboard's address>/#ask=<id>`. Never an address of anyone else's, a provider's
  included.
- **Opening it changes nothing.** The dashboard says which AI asked, when, and whether it also reads the owner's
  messages. For a source it opens the form or sign-in + Add has (`dashboard/connections-ask.js`), so that button is the
  only press there is. Anything else shows exactly what would change, with one button.
- **The press** is an owner action like any other on the dashboard: their sign-in, this Machine's own origin and the CSRF
  token. It works once and does what was kept when the AI asked, never anything from the link. A source's form or sign-in
  sends the ask's id with its start (`connect_start`, `connect_signin`): the Machine checks it there, starts the source
  that was kept and uses the ask up; a start that fails leaves the link open. Hosted, the account runs the sign-in: the Machine checks
  the ask right before the page goes there, notes the press and doesn't use it up, so someone who cancels at the provider can open the
  link again. It ends with its 15 minutes; pressed twice, it only starts the owner's own sign-in twice.
- **Which source.** Any AI that is still connected may ask for any source, whatever its level and area: the owner presses
  it themselves and picks Work or Personal. An AI that sees one area only has that one picked to start with.
- **The link** holds a random id, kept only as a hash, for 15 minutes. At the press The Machine checks again that the AI is still
  connected and, for anything but a source, that it may still ask for it. Used, expired, replaced, someone else's or made up: the same answer, without details.
- **At most** 3 open at once per connection (a new one ends the oldest) and 20 a day. The same thing asked twice has two links that
  both work until one is answered, which answers both. It never notifies. A used or ended one is dropped after a week.

### Connecting a source

`connect_source` (`machine/app/ai_connect.py`) makes the first kind of ask. It works with Read access, because it
changes nothing: it gives a link, and only the owner's press on that source's own page connects it. It is listed as not
read-only all the same, and each call is in Activity.

- **One tool from start to end.** The first call gives `url`, `expires_at` and `steps` for the AI to pass on, with the
  state `waiting_for_owner`. Called again it says how it went: `connecting`, `failed` with a new link, or the
  connection's own state as `list_connections` has it, so the AI goes on with what the owner asked.
- **Connected already?** Then it says so, without a link. One that needs its owner gets the link to sign in again, as
  Reconnect on its card does. `another` is for one more account of the same service.
- **One press.** The form's or the provider's own button is the press. A connection that starts right away on Reconnect
  asks once first, on that page. Signing in again is for the connection that was kept, like the source.
- **Back to the chat.** No AI's app gives a link back to a conversation, so the page says when it is connected and the
  owner can go back.
- **Never** an argument for a password, key or code, a provider's address in the answer, or a word about a connection
  outside the AI's area.

With the flag on, the instructions also tell the AI to say what `gaps` an answer has and to use this tool.

### Proposing a routine or a setting

`propose_routine` and `propose_setting` (`machine/app/ai_propose.py`) need Read & edit, and change nothing by themselves.
Each gives a link to a page that says what would happen, with one button. The press does it through the dashboard's own
action, with its checks. One that can't be done says why there, and the link keeps working.

The answer also has an `id` (`proposal:` and the link's kept hash, never the link's own id). When the owner says no in
the chat, `decline_suggestion` with that `id` ends the link and its twins at once, and for a routine The Machine
suggested it keeps their no (or with `later`, their not now) as for any suggestion. Only the AI that proposed it can.

- **A routine**: the owner's words, read exactly as **New routine** reads them, or one The Machine suggested. The page shows
  when it runs and what it does. A suggested routine shows the same preview as Routines, including saved script steps
  and the most recent preview result. Only for a connection that sees both Work and Personal, like `list_routines`.
- **A setting**: one of a fixed list (`ai_propose.SETTINGS`): time zone, work days and hours, when the morning starts,
  when the two summaries come, language, and each notification per channel. The page shows the old and new value for
  each change the press would make. Starting the morning at 09:00, for example, also moves an 08:30 morning summary
  to 09:05. Changing the end of work hours can move the default evening summary.
- **If the preview changes** before the owner presses the button, nothing is saved and the page shows the new preview
  to confirm. If someone already chose **No thanks** on the suggestion, the link no longer works.
- **Never**: a connected AI's access or expiry, Messages, the security level, sending, sharing, the AI model, billing, or
  deleting or disconnecting anything.

## Pairing

A self-hosted Machine that isn't paired yet shows **Get your address** (`machine/fleet/pairing.py`):

1. The Machine reads `GET /api/fleet/health` on the pairing host. Only a response with `"pairing_version": 2`
   enables v2 for the request. A legacy response or an unavailable check uses v1. Then the Machine calls
   `POST /api/fleet/pair-request` (no token) with its Network public keys (`network_crypto`), its label and the
   owner's addresses, signed with its own sign key over `tm-device-pair/1\n` + the JSON, plus `keys_sig`. The signed
   JSON adds `kem` and `kem_sig` only for the [v2 hybrid box](network.md#hybrid-key-exchange-protocol-v2). The answer is
   one page on the account, `/pair/<id>` (opened only when it is https on the Network's own hosts), and a short code
   (base32 of sha256 of the sign key, `XXXX-XXXX`) that the dashboard shows too.
2. On that page the signed-in owner checks the code, confirms, and picks the account's name when it has none. The
   account pairs the device, publishes its keys, and seals the new token for the Machine, bound to the request
   (`open_box` with info `tm-device-pair/1`, context `{p: pair, r: <id>}`). The reply must match the request's box
   version. The account should advertise v2 only after it can verify v2 requests and return v2 boxes; it still
   answers v1 requests from older Machines with v1 boxes.
3. The Machine picks it up (`POST /api/fleet/pair-pickup`, signed again) every 2 seconds for up to 10 minutes, opens it,
   writes it 0600 to `fleet-token` next to the database and into the config as the `fleet` credential (as `cli.py
   fleet-pair` does, which keeps working), and starts the Fleet at once (`App.fleet_live`), no restart.
   `GET /api/fleet/ai-reach` then gives the name for the address.

`assistant pair` does the same from a terminal, without the dashboard, and the installer offers it at the end. It opens
the page in the computer's browser, or prints it to open on any device, prints the code to compare, picks the token up
and restarts the service so the Fleet starts. It never prints the token. With a pairing the account still knows, it
says so and changes nothing; with one the account dropped, it pairs again. `--json` prints one line per state:
`waiting` (`url`, `code`, `opened`), then `paired` (`address`) or `gone` (exit 1).

If the Network no longer recognizes a saved self-hosted pairing, **Pair again** in **Fleet** starts the same flow.
The saved credential is replaced and the Fleet loop restarts only after the owner confirms and the new token is picked up.

The same button pairs from Connections, where a sign-in needs a paired Machine. **Unpair this Machine** in Settings, Account removes the
credential and its file, stops the Fleet and the dial-back, drops the certificate and disconnects the Machine on the account.
`assistant unpair` does the same from a terminal and restarts the service. When the account can't be reached, the Machine is
unpaired here only, and the command says to press Unpair on the account too.

## The skills

`claude-plugin/skills/<name>/SKILL.md` is the one place a skill's text is written: plain instructions, no scripts, no
`allowed-tools`, and only `name` and `description` in the frontmatter, so the same file works everywhere.
`the-machine` tells an AI when to use The Machine: read the brief when a chat starts, `get_learnings` before drafting
for the owner, `search_graph` before answering about someone, `save_learning` or `save_fact` when the owner settles
something in the chat, never a claim that it sent. `tests/test_ai_skill.py` keeps it true to the server. A connection can
lack the learning tools (`ai_learnings` off, or ChatGPT's app before OpenAI approves them: its daily scan, or Rescan in
the plugin's MCPs), so each step also names a tool from that shorter list: `list_todos` at the start, `get_graph_record`
and the message tools for the voice of a draft.

**License.** The skill texts, and only those, are MIT-0 (`claude-plugin/skills/LICENSE`), as ClawHub requires. The rest
of `claude-plugin/` and the app stay AGPL-3.0-only; `claude-plugin/LICENSE` says which is which. A skill itself names no
license.

**Packages.** `claude-plugin/` is the Claude plugin: the MCP server (`.mcp.json`, the official address), the skills and
the README its directory shows. `.claude-plugin/marketplace.json` at the repository's root lists it, so what merges to
`claude-plugin/` is public there at once. `python3 scripts/skill_package.py <folder> --all` makes every package from it:
one zip per skill for claude.ai and one for ClawHub, the Claude plugin, and the ChatGPT and Codex plugin (`plugin.json`,
`mcp.json` with the sign-in addresses, `skills/`). What only one marketplace wants (titles, categories, the listing) is
in that script (`LISTED`, `OPENAI`). It writes files and publishes nothing. `tests/test_skill_package.py` checks that a
packaged skill says what the source says, and each marketplace's own rules: no prices or trials in a skill or the
ChatGPT package, ClawHub's note on the account and cost, what Claude's directory blocks. CI also runs
`claude plugin validate` when the plugin changed.

Without `--all` it makes the two zips of `the-machine` that desktop.yml's publish puts on each desktop release, from its
tag (`release.py cut` starts that build when `claude-plugin/` changed too), so the newest is at
`releases/latest/download/`: `the-machine-skill.zip` (for claude.ai) and `the-machine-clawhub.zip`. Settings, Apps links
the first as **Download the skill** in the Claude steps under Or add it by address: Add in Claude opens the plugin, which
has the skills already.

| Where | How | State |
|---|---|---|
| Claude Code | `/plugin marketplace add Salesflare/TheMachine`, then `/plugin install the-machine@the-machine`; or Anthropic's plugin directory (a submission) | Marketplace in the repository; directory needs the owner's OK |
| claude.ai, Claude Desktop | `the-machine-skill.zip` uploaded in Customize, Skills (per person), or for a whole Team or Enterprise by its admin. Add in Claude opens the plugin, which carries the skills with the connector; the zip is for a custom connector | Per person, from Settings, Apps |
| OpenClaw | `clawhub publish` of the unpacked `<name>-clawhub.zip` (the text with OpenClaw's tool names, `for_openclaw`; raise `CLAWHUB_VERSION` with a change), with the categories and topics in `LISTED` | Needs the owner's OK |
| Codex | The folder in `~/.codex/skills/`, or its text in `AGENTS.md` | Per person |
| Cursor | The text as a rule (`.cursor/rules/the-machine.mdc`) with the MCP in `mcp.json` | Per person |
| ChatGPT | `the-machine-skill.zip` uploaded in ChatGPT's Skills (Business, Enterprise, Edu). Without it, the app's tool descriptions, the MCP `initialize` instructions and the brief say the same in short. The app gets a new tool only once OpenAI approves it | Per person |

## Decided

- One endpoint per Machine, end to end, and next to it the official app's shared address. On the shared address the
  account signs in and routes, but the Machine still issues and checks every token and holds the data.
- Self-hosted Machines reach cloud AIs through TLS passthrough, never a proxy that reads the calls.
- An email goes out after the owner's Send press or explicit approval in a chat with an AI they enabled for sending.
- Apps draw tool results; they add no new reach. Every button is one of the tools, on the same connection.
- Events wake an AI, they don't widen it: off per event until the owner turns it on, only what the connection can
  already read, and webhook delivery only.
- MCP 2.0 next to the legacy era, not instead of it: ChatGPT's plugin scan asks `server/discover` first, and a
  Method not found sent it back to `initialize`. A 2.0 call runs the same code as a legacy one, so a tool answers the
  same in both (`tests/test_ai_access.py`, Eras).
