# Coding agents

A to-do can go to Claude Code or Codex. A job never sends anything for you, and the CLIs keep their own sign-ins: The
Machine never reads, copies or stores a Claude or ChatGPT credential.

## Handing off

**Hand to Claude Code** and **Hand to Codex** sit with the to-do's other actions when that tool is there. A small sheet
opens in the to-do's chat, in the message box's place:

- **Hand to**, with a switch between the tools, and one line of what it will do.
- Chips for what it gets: the emails, the draft, `messages.md`, links counted (never shown raw).
- An optional note for the agent.
- **See the full job** shows the whole brief to read or edit: the task, the to-do's next step (its Needs you line), your
  note word for word, who it's about, what happened so far, the to-do's drafts and files, what done looks like, and the
  limits. The default brief shortens background first to leave room for your instructions, the task, the expected
  result, and the limits.

Nothing goes without your **Hand off**.

## The job

- **Its folder.** The job runs in its own folder under the Machine's data folder (`agent-jobs/<job>/work`), with the
  to-do's messages in `card/messages.md`, full text included, so it needs no mailbox of its own. A job that runs away
  from this computer (a Claude Code session at claude.ai/code, Codex on your paired computer, or Codex cloud) doesn't get that folder, so the messages are in the brief
  itself, newest first, shortened to fit with a note where something is cut.
- **When it is over.** A job's folder stays while the job runs, while its to-do is open (Try again and Ask for changes
  carry on there) and for 7 days after it ended or its to-do closed, for the 3 newest such jobs. Then the nightly
  cleanup removes what is in it, apart from the files its answers list (what the to-do links to keeps opening) and its
  brief. Its transcripts stay, so its answers still show. Picked up again later, it carries on in the same folder.
- **Progress and result.** The to-do shows its progress, then a short result with up to three of the files it made: the
  ones its answer names, never logs or `.pid` files. The rest stay folded under Details. The chat shows the same block.
- **Ask for changes** sends a follow-up to the same job. **Cancel** stops it.
- **Drafts.** If the job rewrites a message (`draft.md`), that text becomes the to-do's draft, and you still send it with
  the to-do's own Send. If the description no longer matches, the same result can start with a `To-do description:`
  line (up to 1,000 characters) to save the revised description with the draft. An omitted line keeps the description.

## On your own computer

- **Claude Code** runs as a background session (`claude --bg`, named after the to-do) with Remote Control on. It is in
  `claude agents`, at claude.ai/code and in the Claude apps, where you can read it and keep talking to it. **Open in
  Claude** goes there. Claude Code asks once whether to trust the jobs folder: run `claude` in it and accept. Until
  then, jobs run as `claude -p` and only show on the to-do.
- **Codex** runs through the Codex app's own app server, so the job is a thread in the Codex app (named after the
  to-do), also from your phone through the app's remote access. **Open in Codex** opens it. Without the Codex app it
  uses `codex exec`, and the job only shows on the to-do. Nothing is approved for you: a command that needs approval is
  declined. If the job's thread is open in the Codex app, a follow-up from the to-do is queued there (`codex queue`),
  so the app runs it in the same conversation and the to-do follows that turn (`thread/turns/list`). An older Codex
  without `codex queue` goes on in a copy of the thread (`thread/fork`); if even that is refused, the to-do says to
  carry on in Codex. While The Machine runs a turn itself, the app can't open the thread yet, so **Open in Codex**
  says it opens when the turn is done.
- **On your other devices**: with remote connections on in the Codex app on this computer, **Open in Codex** from
  another device opens the thread on this computer through that connection (`codex://threads/<id>?hostId=...`). The
  job keeps running here. A plain thread link would look for it on the device you clicked it on.
- **Restarts**: on Linux, Codex's app server runs in a systemd user unit of its own. It keeps The Machine's own
  hardening (NoNewPrivileges, PrivateTmp, UMask) and environment, and it listens on loopback behind a token that only
  the job folder holds. An update that restarts The Machine doesn't stop the job: The Machine picks it up again when
  it is back, also for a follow-up the Codex app is running. Claude Code background sessions run on by themselves too.
- **Limits**: `timeout_minutes` is how long a Codex turn may go without any activity before it is stopped. A turn
  that keeps working runs on, up to 6 hours in all, counted from when the job started, across restarts.
- **Try again** carries on in the job's own thread or session, where it left off. It starts again from the brief only
  when that thread is gone. The to-do says in plain words why a job stopped.

## On a hosted Machine

A hosted Machine has no Claude Code or Codex of yours, so it hands the job on. Set it up in **Settings > Model >
Codex and Claude Code**.

- **Claude Code**: paste the link of a Claude Code session from claude.ai/code. The job goes to that session as a
  message (`claude -p <message> --cloud <session>`). That session can't reach your Machine, so it sends its result
  back through The Machine connector. Add it once in claude.ai: Settings, Connectors, Add custom connector,
  `https://app.themachine.computer/mcp`. It has one tool, `report_result` (this connector is only for job results; connecting
  an AI to your Machine is [Connected AIs](ai-connections.md)). Each job gets its own ticket, and the
  Network keeps only the ticket's hash and the sealed result until your Machine picks it up. A result that hasn't come
  back after two days shows as stopped.
- **Codex**: pick where it runs on the setup page (step **Codex**, **Where Codex runs**).
- **Codex, On your Machine** (the default): press **Connect Codex** on the setup page, or **Codex** under
  Connections, **Code** on the dashboard. Your server runs `codex login --device-auth` and the page shows
  the code to enter on OpenAI's page. Nobody types a command. Jobs then run on your hosted Machine as ordinary local
  Codex jobs. A self-hosted Machine runs the same sign-in itself from Connections (`machine/agents/codex_signin.py`).
- **Codex, On my computer** (under **Other ways**): the job runs on your own computer, which needs The Machine installed
  and paired with your account (Account page, Fleet, pair a Machine) and `codex login` done there.
  - Your hosted Machine hands the brief to the Network with only a ticket's sha256 (`dispatch`). The brief is end to end:
    sealed for that one computer's Network keys and signed by your hosted Machine (`network_crypto.seal`, bound to both
    Machines and the ticket). The Network passes on an envelope it can't read and deletes it once your computer takes it.
  - Your computer asks for work every 30 seconds with its own device token, opens the brief with its private key
    (`network-keys.json`, which never leaves it), checks the signature, and runs it as an ordinary local Codex job. It
    reports progress and the result into that ticket, and your hosted Machine fetches it like a Claude result.
  - Only your own paired computer can take the job, and no sign-in or token moves between the two. Both pin each other's
    keys the first time; if either one's keys change, nothing is sealed or opened until you pair the computer again.
  - A computer that isn't signed in to Codex takes no jobs; `"codex": {"serve": false}` in its config.json makes it
    never take any. A job waiting for a computer that is off stops after two days.
- **Codex cloud** (under **Other ways**): sign in to Codex first on the setup page (step **Codex**), the same device
  sign-in as above. Then enter a Codex cloud environment id (and a branch, if not the default). The job runs as a Codex
  cloud task (`codex cloud exec`). The to-do shows its status and then its changes, and **Open in Codex cloud** goes to the task.

## Settings

`agents` in config.json, all optional:

```json
{"agents": {"claude": {"command": "claude", "config_dir": "~/.claude-other", "background": true},
            "codex": {"command": "codex", "app_server": true, "detach": true},
            "max_parallel": 2, "timeout_minutes": 30}}
```

`config_dir` points the jobs' Claude Code at another config folder, such as another account, and only for jobs.
`"detach": false` keeps Codex's app server a child of The Machine, so a restart stops the job.
`"claude": false` or `"codex": false` hides that action. `"agents": false` turns both off.

## Result recovery

- **Receipts.** Remote results carry a numbered receipt. The Machine saves the result and receipt before acknowledging
  that exact version. A failed acknowledgment is retried after a restart without applying the draft twice, and an older
  acknowledgment never erases a newer report.
- **Retention.** The Network keeps results encrypted at rest (not end to end) for at most seven days; its recovery
  backups expire within 30 days.
- **Draft changes.** A job may replace the draft only while that same turn is still active and the draft still has the
  revision handed to it. A cancel, a newer turn or the owner's edit wins; the result then stays available without
  replacing the owner's draft. Send and execution permissions are unchanged.

## Maintainers: local coding conversations

`coding_chats` is an opt-in local reader for the owner's interactive Claude Code and Codex conversations in the
terminal, desktop apps, and recognized editor extensions. It reads Claude Code's default and configured project
folders, other Claude Code config folders in the home folder (such as `~/.claude-work`, for a `CLAUDE_CONFIG_DIR` set
only in your shell; symlinks are not followed), folders listed in `claude_dirs`, and the `sessions` folder under
`CODEX_HOME` (default `~/.codex`). It skips program runs, sidechains, subagent transcripts,
Machine jobs, sessions it cannot identify as interactive, and folders in `leave_out`. A Claude Code session counts as
interactive once one of its turns came from the terminal, desktop app or editor, so Remote Control prompts and
older rows without an entry point in that session count too. A session with no such turn is left out after 30
quiet minutes.

Only interactive owner prompts count as owner turns. System messages, injected context, attachments, and text
marked as pasted are excluded. An unmarked quote or forwarded message inside a prompt is not proof of anything
the owner promised or confirmed. Credentials, including multiline values and credential dumps, are removed from
excerpts and titles before clipping. Codex replies contribute their final answer, as AI text.

What the owner sends while Claude Code is working is not a user row in its session file but an attachment row
(`queued_command`). It counts only when the program marks it as a person's prompt (`commandMode` `prompt`, `origin`
`human`): task notifications, messages of other agents and scheduled prompts are written the same way. What the AI answers
to those is left out too, until the owner's next turn. A message with pictures (a row of up to 8 MiB) keeps its words.

A private note becomes eligible when the owner has been quiet for 30 minutes, has kept talking for three hours, or has
said enough to fill one (12 turns or 1,800 bytes). Background file writes do not reset the quiet period.

A session file that changed in the last seven days is read whole once, from its beginning, and after that only what was
added. It goes in pages of 2 MiB with a rest after each, at most 64 MiB every five minutes per tool, so memory stays small and
a file of 3 GB takes about four hours. A long session becomes several notes: the first has the session's ID, the
next ones `<id>:2`, `<id>:3` and so on, so none of the owner's words has to make room for later ones. A turn cut at 3,600
characters, or AI answers that didn't fit, show as "Earlier parts were shortened".

Claude Code takes rows out of a long session's file and writes it again, shorter. The checkpoint keeps a hash of the bytes
before its place. When those changed, the reader finds its place back by time with a few small reads, and positions go on
from the last one stored.

Notes that are updated while the owner talks: up to 12 per tool per UTC day, newest first, at least three hours apart
in one session. The rest waits. The service log reports counts by skip reason when they change.

**What it costs.** Finding, cutting, cleaning, storing and searching use no AI model (search by meaning runs on this
computer). A note whose newest turn is over a day old is stored as history: for search, never reviewed. A newer one goes along
with a review of other signals. It never starts a review and never gets one of its own. The review reads at most 1,400
characters of it: the owner's new words and the start of the AI's last answer. All notes together get at most 8,000
tokens of review input a day (`REVIEW_DAY`), newest first; what doesn't fit stays search-only. The service log says what
they added, next to the review's own usage line: `review part purpose=coding_chats notes= input= today= most=`. The count is an
estimate at three characters a token, for one reading: a review with lookups sends its messages again with every step, mostly
from the cache.

All search and Ask use retained notes. Switching the reader off stops collection; it does not erase what is saved.
For completion and promises, review needs the owner's own words. Fleet, Team Graph and Connected AIs do not read these notes;
the existing Only you gate holds them out of knowledge exports unless the owner includes private material.
Events and earlier versions use normal export, source deletion, and version retention. Maintainers can erase selected
sessions with `Store.exclude_sources` and their session IDs (all notes of the session), or clear a reader with `Store.clear_coding_chats`
using `coding-claude` or `coding-codex`. Erasure removes saved notes, earlier versions, and pending work together.
The reader does not import an erased session again after it is turned off and on. A source clear also excludes
sessions started at or before the clear, even if they have not been scanned.

Checkpoints contain only byte positions, times, hashes, and fixed codes. The reader rereads uncommitted excerpts and
labels from the original session file within its read limits. The next checkpoint write drops text from older
checkpoints. The seven days say which files are read, not how long notes are kept.

## Maintainers: ChatGPT and Claude chats

`ai_chats` (a flag, off by default) takes in the owner's ordinary ChatGPT and Claude conversations from a small browser
extension of its own, `extension/ai-chats/`. It is in no store: `python3 extension/ai-chats/package.py` makes a zip to unpack
and load by hand in Chrome or Edge.

**By itself it only watches.** When the owner opens a conversation, the site's page asks its own server for it, and the extension
keeps a copy of that answer (`page.js`). It makes no request to either site and reads no cookie or sign-in. It opens no tab,
doesn't click and doesn't scroll. What the page fetched ahead, without the owner opening it, is left out: the conversation has to be
the one in the address bar (`relay.js`). So older conversations come in as they are opened, or with the switch below, and what is written in an
open chat comes in the next time the page loads that chat.

**ChatGPT gives its page a long chat in parts** (seen December 30, 2026; an account without it still gets it whole): first the newest
10 messages (`/backend-api/conversations/<id>`), and the ones above only as the person scrolls up (`…/messages?before=`). `relay.js`
puts the parts together (`sites.js` `join`). A chat of which only the newest messages came waits 5 minutes for more, then goes to the Machine
with `partial`, and its note begins with "Earlier parts were shortened." What stands above is not added later.

**Claude gives its page a chat as a stream** (`ConversationService/StreamTimeline`, protobuf, seen December 30, 2026) that stays open. `page.js`
passes on only its first full part, the whole chat as it is then, and reads one header of the page's own request: which account it is about.
`sites.js` `stream` takes the words, who wrote them, when, and file names out of it by field number and drops the rest. `relay.js` holds that
against the messages the page shows (`fits`): which ones, in which place, by whom. If it doesn't fit, or a field isn't as expected, it stops with
"Claude changed how it loads chats". A page that shows none within 10 seconds isn't held against anything.

**The terms of both services restrict this**, also when it only keeps what the owner opens. OpenAI's bar extracting data by
a program, Anthropic's bar scraping and automated access, and both companies may suspend an account. The switch of each
site says so next to it. A suspended Claude account also stops Claude Code on that account.

- **One switch per site**, off at first. It asks the browser for that one site (`permissions.request`). Off removes the
  scripts, the permission and the chats that still waited; a deletion that waited still goes. A page that was open already
  stops being read at once: `page.js` asks `relay.js` for a yes each time, and the background right before it reads, and gets
  none once the switch is off or the extension was removed or loaded again. Off counts from the press: a chat already on its
  way to the Machine arrives, nothing after it is sent (`leaving`, `background.js`). Delete what was read erases that site's notes here with what was learned from them, and a chat that
  began before that moment never comes in again.
- **Pairing** goes over the owner's sign-in to their Machine, as the Tasks extension's (`POST /api/ai-chats/extension`, header
  `X-Ai-Chats-Key`). The site's pages can't reach the key or what waits. A hosted Machine's own host is remembered at the
  pairing, and before every request the cloud's gate is asked whether the address still is that Machine
  (`GET /_machine/upload-host`): an address that passed to someone else gets nothing. The requests don't go to that own host
  itself, as the Browser history extension's do: the gate passes only that extension's path there.
- **What is kept** (`sites.js`, `machine/sources/ai_chats.py`): title, time, the owner's words and the AI's final answers of the
  branch the page shows, files by name only. Thinking, tool steps, hidden messages, temporary chats and
  conversations that used The Machine's own app stay out. Recognized secrets are removed before anything is stored.
- **The same notes as coding chats** (`coding-chatgpt`, `coding-claude_ai`), so everything above holds: Only you, never in
  Fleet, Team Graph or Connected AIs, the AI's text never the owner's word. A message older than a day is for search
  only. Newer ones share the 8,000 tokens a day.
- **Waiting.** A conversation goes to the Machine once it was quiet for half an hour. Until the Machine took it, it waits in
  the browser's own storage for extensions, at most 8 MB, oldest out first.
- **Stopping.** A refusal (401, 403 or 429) or a sign-in page turns that site's switch off, throws away the chats that
  waited, and only the owner turns it on again. Neither site documents its answers: one it can't read stops the site for a
  day, then for a week at a time. The settings page says which.
- **Another account.** Claude's page says which organization it asks for, so the extension keeps a salted
  hash of the first one it sees after the switch went on. Another one turns the switch off. That is also another
  workspace of the same person, and two people in one shared workspace look the same. ChatGPT's conversation addresses and
  answers don't say whose they are, so there it can't tell, and its switch says so.
- **Deleting.** A conversation the owner deletes on the site while its switch is on is erased here too. One deleted elsewhere,
  such as on a phone, stays here.

**Opening older chats by itself** (`older.js`, `older-page.js`) needs a flag of its own on the Machine, `ai_chats_older`, off by
default, and then a second switch per site, off too. Only the owner's press on the extension's page turns it on, next to the
words that the terms forbid it and that the account may be suspended. Nothing on the Machine can turn it on.

- **The list, once, in its own window.** The press opens the site's own list of chats in a small window and scrolls it until
  nothing more appears, then the window closes. A tab behind another one loads no more of its list; hidden, it waits. It takes the addresses of the chats, not
  their titles, up to 10,000, in the list's order: newest first, except that pinned ones come where the site puts them.
- **A year back, no further.** A chat whose last message is older than a year stays out. The list is newest first, except
  for pinned ones, so five of those in a row end it.
- **Then one chat every 3 minutes per site**, in a tab in the background, closed about 5 seconds after its text was there. 1,000 chats
  take about 50 hours of an open browser. In a tab behind another one ChatGPT's page loads nothing above the newest
  messages, so a long chat comes in without its beginning, and the extension's page counts those. Only when that tab happens to be in
  front does it scroll up, at most 9 parts of 10 messages. The site's page asks its own server as always, and `page.js` copies the answer.
  The extension presses nothing, types nothing and sends the sites nothing.
- **It stops for good** at the first refusal (400 or higher), check for a person, other page such as a
  sign-in, chat that doesn't load, or answer it can't read. A refusal or a sign-in page ends the ordinary reading too. A chat
  that was deleted (404) is skipped. A message of the site's own over the page, such as an advert, is never pressed away: the chat comes
  in if the page has it anyway, or is tried again at the end, and the third in a row stops it. It switches itself off, throws away what the Machine didn't take yet, says why on the extension's page and puts
  "!" on its icon. A page that got answers about the chat, but from addresses `page.js` doesn't know, ends as "changed how it loads
  chats", not as a chat that didn't load. There is no retry: only the owner turns it on again. A computer that slept or a tab the owner closed isn't a stop:
  the same chat comes again later.
- **It waits** while it is paused (chats it already read stay in the browser until it goes on), while the computer is offline, while the Machine can't be reached or its flag is off, and while three chats of that site
  wait to be taken in.
- **Never twice.** A chat it opened, or one the owner opened while the extension was on, isn't opened again. Turning the
  switch off and on reads the list again for what is new. A chat that went on elsewhere comes in when the owner opens it.
- **No review tokens.** A message older than a day is for search only, so old chats take nothing from the 8,000 a day.
- **Delete what was read** erases all of that site's notes here, also of chats the owner opened, and the extension's own list, and what was learned from them, unless another message or the owner's own word on Learning says it too.
  Older chats then stay out, so the switch can't be turned on again.

ChatGPT's format in parts was seen on the real site: on December 30, 2026 these scripts read a made-up chat of 24 messages whole in a test
account, with a stand-in for the extension's background. The older formats come from what other public exporters describe. Claude's stream was read
the same way that day: made-up chats of 24 messages, with a file, with thinking and with The Machine's own app (left out). Not seen yet: a Claude chat
long enough to come in parts, and an edited message there. All of them are
tested on made-up pages (`extension/ai-chats/tests/`, `tests/test_ai_chats.py`, `tests/test_ai_chats_extension.mjs`).

## Getting there from other computers

1. **The Connected AIs route, built.** The Claude plugin carries the uploader (`claude-plugin/uploader/upload.py`,
   Python 3 standard library only) and its hook (`claude-plugin/hooks/hooks.json`: Stop and SessionEnd, async).
   - **Sign-in.** `upload.py sign-in` signs in as a connected AI of its own ("Coding chat upload on <computer>"):
     OAuth 2.1 with registration, PKCE and a loopback return, at the shared address by default, with the scope
     `coding_upload`. The consent page then only says what it adds and asks how long; the connection is upload-only
     (`upload_only`): it can't read anything, whatever its access says. Its sign-in stays in
     `~/.the-machine/coding-upload.json` (owner-only file). Nothing is taken from Claude's or Codex's sign-ins. The
     owner then turns on **Upload coding chats** for that connection ([Connected AIs](ai-connections.md#connections)).
     Until `sign-in` ran, the hook exits at once (`uploader/hook.sh`), so the plugin runs nothing for anyone else.
     One run uses one sign-in: a refreshed one replaces it at once, for every record after it.
   - **Reading.** The hook only wakes `upload.py run` in the background. It reads Claude Code's and Codex's session
     folders on that computer with a copy of this Machine's reader (`coding_chat_reader.py` and `journal_scrub.py`,
     held identical by `tests/test_coding_upload.py`), so the same exclusions and redaction apply before anything
     leaves the computer. Before it reads, it asks the Machine for its policy (`coding_chats.policy`: `leave_out`,
     this Machine's own job sessions, which readers are on, when chats were cleared and which sessions were erased)
     and leaves those out there too: a reader turned off or an erased session is never read; titles and project
     names are scrubbed as here. It sends a session only once it is quiet or a part is due, as here, and rechecks
     every 5 minutes for 40 minutes after the last hook. It sends turns of the last seven days only. What still waits (a limit, a busy session) goes with the
     next hook after its time, and `upload.py status` shows it. While Upload coding chats is off it asks once an hour.
   - **Sending.** One record per session at a time through `upload_coding_chat`, each within 56 KB (the oldest turns
     go first, marked shortened). The Machine answers the outcome and the position it holds. The uploader keeps its
     cursor until that position is acknowledged, reads again from the Machine's position after `out_of_order`, and
     retries later after a limit, `off` or a refusal. An erased session is never sent again.
   - **Recall only.** The uploader says which turns are the owner's, so its notes (`coding_remote`) are never
     reviewed: they are stored as reviewed, `Store.begin_analysis` never claims them, a review's own lookups
     (`events` and `related` with `_review_read`, `coding_chats.reviewable`) never return them, their turns read "Uploaded chat
     (unverified)" instead of "Owner", and `coding_chats.owner_quote` refuses them, so they can't make a to-do, close
     one or record a promise. They help recall and search, as private notes.
   - **Switching kinds.** Signing the same registration in again as the other kind (upload-only or ordinary) ends
     its earlier sign-ins, so an uploader's credential never gains wider access. The Upload coding chats switch shows
     only while a coding chat reader is on.
   - **Codex.** `upload.py codex` copies the uploader to `~/.the-machine/uploader` and adds a Stop hook to
     `$CODEX_HOME/hooks.json`. Trust it once with `/hooks` in Codex. The Claude hook keeps that copy current.
   - **Cloud sessions are not covered.** Sessions run only at claude.ai/code or in Codex cloud have no file on the
     owner's computer. A cloud container has no uploader sign-in, and a key placed there would be readable by the
     model in that session. Remote Control sessions run on the owner's computer and are covered.
2. **The paired computer.** Pair a Machine on the computer with the hosted owner's account, verify the key pairing,
   and enable an upload-only grant on both. Reuse the paired device identity, pinned keys and signed, sealed
   envelopes in `machine/agents/jobs.py` and `machine/fleet/network_crypto.py`, with the hosted Machine as recipient. Add a dedicated
   relay operation and acknowledgments in that direction; the current tickets are for jobs and results. It only
   reads files on an awake paired computer; it cannot reach Claude or Codex cloud transcripts.
3. **The desktop app, only if needed.** Sign in to The Machine's desktop app on each computer, grant local folder
   access and enable upload. The app would run the same reader and post through an owner-only endpoint, much like
   Obsidian's uploader. This adds platform packaging and permission work and requires the app to run. It cannot
   reach transcripts that exist only in Claude or Codex cloud.

All three carry the same bounded v1 JSON records, with the tool and session ID, byte range, metadata, and role-marked
turns. Send each session's ranges in order and keep the local cursor until the receiver acknowledges that position.
The intake validates every record independently of transport. Uploaded notes are the same private coding chat
notes as local ones (`coding-claude`, `coding-codex`), Only you, and need the reader on here (`coding_chats`).
