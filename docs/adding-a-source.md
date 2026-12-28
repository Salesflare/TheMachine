# Adding a source

A source (connector) reads one account of one service and stores what it finds as **events**. Reviews then decide what deserves a to-do.

A connector only reads. It adds no AI interpretation and no writes nobody asked for: no replies, no marking as read. (The opt-in Salesflare account join and Salesforce's opt-in Update contact details, which shows what would change first, are the exceptions, and not a reason to add writes to another source.)

There are two ways to add one:

- **A connector plugin**: one Python file in `connectors/`, named after its service. No changes to `assistant.py`. This is the way for most sources. Examples:
  - [`rss.py`](../connectors/rss.py): a complete, small example.
  - [`github.py`](../connectors/github.py): reads through a CLI.
  - [`stripe.py`](../connectors/stripe.py): an API, filtering what's worth storing.
  - [`trello.py`](../connectors/trello.py): pages an API with cursors and an overlap window.
  - [`intercom.py`](../connectors/intercom.py): reads a search API in frozen windows and allows only its read routes.
  - [`x.py`](../connectors/x.py) and [`linkedin.py`](../connectors/linkedin.py): read through the signed-in browser.
- **A built-in source**: a branch in `sync_source` in `assistant.py`, for sources that need deeper integration (realtime threads, special review handling).

This guide covers the plugin. Submitting one to this repository? Start with
[Submitting a connector](submitting-a-connector.md): what fits, how it signs in and what review checks.

## 1. The account in `config.json`

```json
{"id": "work-feed", "service": "rss", "transport": "http", "boundary": "work:Acme",
 "url": "https://example.com/feed.xml", "poll_seconds": 1800}
```

- `id` is the account's own ID. Its checkpoint, health and events are keyed by it.
- `service` picks the connector: `rss` loads `connectors/rss.py`.
- `boundary` (`work:<Company>` or `personal:<name>`) keeps signals apart in reviews and on the dashboard; only `work:` ones count as work (work to-dos wait for a work day). In `SETUP`, a bare `work` makes `assistant connect` ask which company.
- Any other keys (`url` here) are yours to read in the connector. Keep secrets out of `config.json`: name a credential (`"credential": "stripe"`) and read it with `helpers.credential`.

## 2. The module

```python
KINDS = {'rss.item': 'feed'}          # event kind -> short label for to-dos and reviews

def sync(store, config, account, helpers):
    state = store.checkpoint(account['id']) or {}
    ...                                # read new items since state
    state.update(mode='incremental', coverage_complete=True)
    count = store.commit_page(account['id'], state, events)
    return {'mode': 'incremental', 'events': count}
```

Each kind also gets a row in [`machine/kinds.py`](../machine/kinds.py) (see [The kind registry](#the-kind-registry)).

The service itself gets a row in [`machine/services.py`](../machine/services.py): its `name` on screen ("Web page"),
its `short` name on the dashboard's status and error lines, what its connection card counts (`unit`, else messages),
its + Add `group` when `SETUP` doesn't say it, the control plane `signin` that connects it, if any, and the `transports`
that mean it. Start from `**_NO`, as the other rows do. The dashboard gets the rows with the page (`SERVICE_ROWS`). Code asks this table (`services.of(group=services.MAIL)`,
`services.field('name')`) instead of keeping a map of services of its own; [`tests/test_services.py`](../tests/test_services.py)
checks each row, and counts the hand-written lists and maps of services still in the code, per file (`SERVICE_LISTS`):
a file with more than its count fails. A video call service also says its `video` key and `video_links`.

The collector calls `sync` in the account's own thread. When a read finishes, it waits `poll_seconds` (default 300).
Return `mode: 'incremental'` and use the same mode in the checkpoint when caught up, even if the API sends a full
snapshot each time. For a connector built on a Machine, a mode name alone never asks for a quick follow-up. If another
page is needed now, return `more: True` and save `page_token` or `coverage_complete: False` in the checkpoint so it
can resume after a restart. When done, clear the page token, set `coverage_complete: True`, and omit `more` or set
it to `False`. A connector built on a Machine gets at least a minute between ordinary reads. If three consecutive
reads ask to continue without storing any new or changed signals, it tries again at its normal poll interval.

A failed read waits `poll_seconds` too, unless the error says otherwise (`retry_after`). A new account that never read
successfully is tried again sooner: after 5 minutes, 30 minutes and 2 hours (`FIRST_TRIES` in `machine/app/sync.py`),
never later than its own poll, and not after a rate limit or a security check. Its card also has **Try now**.

`helpers` has:

| Helper | Use |
|---|---|
| `helpers.SourceError(category, status=None, retry_after=None)` | Raise on any failure. `category` is a short label like `rss_http`; it's shown on the dashboard, so never put message content or secrets in it. `retry_after` (seconds) delays the next try. A connector without a row in `machine/services.py` is the owner's own: its error reports carry only its service name and this label (when it is lowercase letters, digits and `_`, up to 40), plus the HTTP status, as `sync:own:<service>`. When the file itself doesn't load (a missing import, a syntax error), or an import inside `sync` is missing, only that connector stops: its card says its code needs an update, the error reports get `connector_code` once, and the log names the error's type and the missing module or the line. It reads again at its next round once the file is fixed, without a restart. |
| `helpers.Skips(malformed=None)` | Counts the rows a page can't take instead of failing the whole page: `skipped.every(rows, convert)` gives `[(event, row)]` for the rows `convert` took and counts each one it refused with `SourceError` (or, given `malformed`, with a missing field or wrong type) by its label. `skipped.check()` still fails when every row of a page of 10 or more was refused, and `skipped.note(state)` keeps the counts in the checkpoint (`skipped_rows`). Return `'skipped': sum(skipped.values())` so the sync log shows them. A failed read (a network error, an HTTP status) still raises. For the read of one item (a document, an issue, a thread's history) use `skipped.read(get, *args)`: it gives `skipped.SKIPPED`, counted, when the service answers 403, 404 or 410 for that item, so one deleted item never stops the source. |
| `helpers.iso(timestamp)` | A Unix timestamp as the UTC ISO string `occurred_at` expects. |
| `helpers.now()` | The current time as that string. |
| `helpers.local_tz()` | The owner's time zone (config `timezone`), for things like active hours. |
| `helpers.credential(config, name)` | The secret named `name` in `config['credentials']` (or systemd's `LoadCredential`), as text. Use it for API keys instead of reading files yourself. |

### Signing in: OAuth first

When the service offers OAuth, the connector signs in with it. Nobody pastes a token or key, and nobody is sent to a developer console, an API explorer or an OAuth playground.

- Reuse The Machine's own sign-ins instead of registering a new app: Google through the token broker ([`machine/sources/google_api.py`](../google_api.py), `transport: broker`), Microsoft through [`machine/sources/ms_graph.py`](../ms_graph.py), Zoom, Slack, Intercom and Stripe through the hosted account pages (`broker`, `account_page`), GitHub through `gh auth login`.
- The sign-in comes back by itself to an https address: the dashboard's own (`machine/credentials/tool_sign_in.py`) or the hosted service's. Never `localhost`, also not as a fallback, and never an address to paste ([the rule](submitting-a-connector.md#2-signing-in), kept by `tests/test_sign_in_returns.py`).
- Ask for the narrowest read-only scopes that do the job. For Google, prefer scopes that aren't restricted or sensitive (`drive.file` over `drive.readonly`), since restricted ones need a security assessment.
- A scope or API call the shared sign-in doesn't allow yet: write the connector for it anyway, and name the scope and calls in the pull request; a maintainer adds them to that sign-in.
- A token or key only when the service has no OAuth, or has OAuth but The Machine has no app for it yet. Say why in `SETUP['no_oauth']` and in the pull request. `tests/test_connectors.py` fails a connector for a known OAuth service that asks for a key or links a developer console without that reason.

### Setup: `assistant connect <service>`

Setup verifies a real read before it saves the account:

- A plugin can define `check(config, account, helpers)`, returning `None` on success or raising `helpers.SourceError` with a content-free label. The check must not write source data or move checkpoints. `Source.verify()` or `Source.profile()` work too.
- Without a read check, setup says verification is unavailable instead of calling the account connected.
- A source that answers it is busy or rate limited (`x_browser_busy`, `linkedin_browser_busy`, `x_rate_limited`) is saved anyway with a note; the first sync reads it.

Declare `SETUP` so the owner can add an account without editing JSON:

```python
SETUP = {'label': 'RSS feed',                          # name in prompts, doctor and next steps
         'account': {'id': 'feed', 'service': 'rss', 'transport': 'http', 'boundary': 'work', 'poll_seconds': 1800},
         'what': 'Posts from the feeds you follow.',     # one line: what it reads, shown next to the source in setup screens
         'note': 'Shown before the questions. Give full https:// links; setup pages make them clickable.',
         'ask': [('url', 'Feed URL (RSS or Atom)')],     # (key, prompt[, default]); defaults can use '{other_key}'
         'detect': {},                                   # key -> command whose output is the default, e.g. ['gh', 'api', 'user', '--jq', '.login']
         'secret': None,                                 # a prompt here asks for a key without echo into the `credential` file (mode 600)
         'no_oauth': None,                               # with a key for a service that has OAuth: why it can't sign in with OAuth (see above)
         'hints': {},                                    # error prefix -> plain fix, e.g. {'myapi:HTTP_401': 'MyAPI rejected the key'}
         'browser': None,                                # for sources read through the shared browser: its site ('linkedin', 'x'); an error ending in _signed_out then shows 'Signed out' with a way to sign in again
         'broker': False,                                # True when a hosting control plane signs it in (Zoom): the Add tab links to that page instead
         'family': None}                                 # e.g. 'MYAPI_': offer keys named MYAPI_…KEY/TOKEN the owner already saved
```

`assistant connect` then:

1. adds the account from `account` and asks each `ask` key (an empty answer stops it);
2. stores the secret (with `credential_variable` in `account`, as `VARIABLE=value`, leaving other lines in that file as they were);
3. verifies a real read, saves `config.json` and shows the first sync. The running service takes a new account at once (`App.follow_config`), and a changed or removed one too (`live_changes`, `App.swap_accounts`: every read under way finishes first, within one deadline, then all of them swap in one turn and the new ones read at once). A sign-in again names its account (`accounts_follow` `signed_in`), so it reads now and drops its error's wait even when `config.json` did not change. A source in `LIVE_SKIP` (a bridge process), a changed setting, or a Fleet share that starts or stops resting behind the owner's own connection still restarts it. **Disconnect** stops one the same way (`App.retire_account`): its collector ends at its next look, with no restart. Other work that reads for an account and writes after it (history, bookings, ability checks, a run's mailbox search, a read's error) writes inside `App.account_fence` or the account's sync lock, and lighter passes ask `App.account_live` first, so nothing is kept for an account disconnected meanwhile. A source that keeps state of its own per account (a cached access token, a connection) drops it when Disconnect calls it (`App.forget_device_grant`, `imap_mail.forget`), since no restart clears it any more.

**Any number of choices.** A setup step of its own (`STEPS` in `onboarding.py`, like `machine/sources/search_console_setup.py`) can ask for a list with ticks: `ui.choose_many(prompt, rows, button=('Follow {} site', 'Follow {} sites'), count='Clicks, last 28 days', note='')`. A row has `value` and `name`, and optionally `about`, `at` (its exact address), `part_of` (the name of the row above that holds it), `n` (its number: `None` while it is still being read, `False` when it can't be) and `on` (ticked at first). The dashboard shows checkboxes, Select all and none, a search field above 12 rows and one button with the count; a terminal takes `1 3 5`, `all` or Enter. The rows may fill in from another thread while they show. It returns the picked values, at least one.

Save them as a list on the account and name it in `SETUP['picks']`, like `('sites', 'Sites')`: the card's Details then show how many, with **Change**. That runs the same step with `ui.changing` true, which should ask only this question and leave the sign-in alone.

When the owner already has an account of this service, the new one starts from it instead of `account`, without the identity keys (`id`, `email`, `handle`, `login`, `url`, `connection_id`, … and your first `ask` key). `assistant doctor` treats a missing `ask` key or credential file as not set up.

A test checks every connector has a complete `SETUP`, including its one-line `what` (short enough to fit a tile in two lines). A built-in source's line is in `WHAT` in `onboarding.py`. The dashboard's Add tab and a hosted setup page show the line under the name.

## 3. Events

Use this common event shape; optional metadata is source-specific. Check parsing/validation in the store rather than assuming every provider payload already has this shape:

| Field | Meaning |
|---|---|
| `account_id` | `account['id']`. `commit_page` refuses events for another account. |
| `source_id` | Stable ID of the item in the source. The same item must always get the same ID; hash it if it's long or contains personal data. |
| `kind` | `<service>.<type>`, e.g. `rss.item`. Add it to `KINDS` and give it a row in `machine/kinds.py`. |
| `occurred_at` | When it happened, UTC ISO. |
| `title` | A short line (max 1000 chars): subject, chat name, item title. |
| `body` | The text (max 40000 chars). Plain text; strip HTML. Omit one-time codes and passwords. |
| `metadata` | JSON with what reviews need: `source_url` (an https link to open the original, shown as Open), sender, `to` for who it went to (a header, or a list; `mail_senders.recipients` reads either, so never print the field yourself), `chat_name` for a chat, thread or conversation IDs, `from_me` for the owner's own messages. |
| `deleted` | `True` when the item was removed at the source, or has nothing to read. |
| `gone` | Optional, with `deleted`: `'deleted'` or `'revoked'` when the source deleted or revoked the item (not for a row with nothing to read, or a canceled meeting). `commit_page` clears its title and text and keeps a tombstone without content; `store.tombstone(account, source_id)` gives one already marked. See [Deleted at the source](sources.md#deleted-at-the-source). |
| `reviewed` | Optional. `True` keeps this version as already reviewed: context, never news (a watched page's first read, its baseline). A later version of the item is reviewed as usual. |

Message text goes in `title`, `body` and metadata only. With [message protection](configuration.md#message-protection) on, `commit_page` seals all three; only the lookup keys `thread_id`, `from`, `to`, `labels`, `from_me`, `user_id`, `channel_id`, `chat_id`, `conversation_id` and `notification_key_hash` and the routing keys `end_at` (a time), `status` (a calendar event's `confirmed`, `tentative` or `cancelled`), `recurring_event_id` (an id) and `chat_kind` (dm, group and the like) stay readable, so keep text out of those (a status in the source's own words gets a name of its own, as Salesforce's `task_status`), `source_id`, `kind` and your cursor. `MESSAGE_SEAL_AUDIT=1` makes `commit_page` refuse an event that does (`test_message_seal.py` runs every connector suite that way). Store only through `commit_page`, never with your own SQL.

When an item changes, send it again with the same `source_id`: the service stores a new version and reviews see it again. Unchanged items are skipped by content hash, so rereading is cheap and safe.

### The kind registry

[`machine/kinds.py`](../machine/kinds.py) has a row for every event kind. Code asks it what a kind is instead of spelling kinds out in a tuple of its own. It imports nothing, and the dashboard gets it as JSON in the page (`SOURCE_KINDS`). A row says:

| Field | Meaning |
|---|---|
| `service` | The service that reads it: your connector's file name, a key of `SERVICES` in `machine/services.py`. |
| `name` | What a to-do's source line calls it ("Slack"): your `KINDS` label. `None` when nothing names it. |
| `via` | The Graph's word for where someone was in touch ("last talked via GitHub"), or `None`. |
| `view` | `email`, `chat`, `notification` or `card`: the same as in `VIEWS`. |
| `family` | What it is: `mail`, `chat`, `meeting`, `notification` or `card`. |
| `timeline` | Its group on a person's Graph timeline: `email`, `meetings`, `intercom`, `chats` or `other`. |
| `send` | The kind of message a reply to it goes out as (a key of `SENDS`), or `None`. |
| `mark` | Its one-color mark (see below). |
| `markdown`, `media`, `messenger` | Its body renders as markdown; a caption-less photo or file shows as a chip; it reads like its messenger app. |
| `notes` | It is the owner's own notes or knowledge pages (a second brain): a to-do's run gets the ones that bear on it and searches them with `assistant note-find`, in the to-do's area. A connector whose `find` searches live (as a Docs connection does) is searched by note-find too. |
| `figures` | It holds the service's own numbers, which a [page](help/pages.md) about numbers is made from first. `summary`: a row that says them in lines (`Label: 12%`, `Label: Name 12%, Name 8%`, `Label: 2026-01-01 12%, 2026-01-02 14%`), with `brand` in its metadata, and `from` on one that covers a period. `records`: one payment or deal per row. `None` for the rest. |

Start from `**_NO` for the defaults, as the other rows do. Code reads the registry by field: `of(family=CHAT)`, `of(timeline='meetings')`, `of(service='docs')`, `of(flag='markdown')`; the send kinds through `SEND`, `TEXT_ONLY`, `TO_PERSON` and `SEND_NOW`. [`tests/test_kinds.py`](../tests/test_kinds.py) checks each row is complete, that it says what the code around it says (your `KINDS` label, your `VIEWS`), and that every connector kind has one. It also counts the hand-written lists of kinds still in the code, per file, and fails when a file has more than its count: ask the registry instead. Moving code to another file moves its count with it.

## 4. Checkpoints

`store.commit_page(account_id, state, events)` stores the events **and** the new `state` in one transaction. If the process dies mid-read, the next run starts from the old state and rereads the same page; nothing is lost or doubled.

- Put your cursor in `state`: a page token, a `since` time, an ETag. It's JSON, read back with `store.checkpoint(account_id)`.
- For a long backlog, commit page by page, each with the cursor of the next page.
- When the provider explicitly rejects an expired cursor, record that expiry and replay the supported bounded window (`config.get('bootstrap_days', 7)`) with deduplication. Do not clear a valid retained continuation because a request timed out or was rate limited; disclose any unrecoverable coverage gap.
- On the first run, read only that recent window, not years of history.
- Older messages or pages come in through History instead: write `history_page(config, account, helpers, state, upper, target)` (one small page a step, newest first, from `upper` back to `target`; returns `(events, done)`) and set `history` in the service's `machine/services.py` row. `HISTORY_UPPER_DAYS` in the connector moves `upper` to the end of a window its sync reads itself. See `connectors/teams.py` and `connectors/notion.py`, and [History](sources.md#history).

## 5. Dashboard and noise rules

- The account appears under Connections with its health, last read and errors.
- Every source has a one-color mark for the small icons in rows (the last check above the to-dos, a to-do's source, search, a record's timeline, chat, learned styles): `dashboard/logos/mono/<service>.svg`, its key in `MONO` in [`dashboard/todos-logos.js`](../dashboard/todos-logos.js) and its source and terms in `dashboard/logos/mono/NOTICE.md`. Take it from the same mark as the colored logo (Simple Icons, CC0, when it has one; else a simplified one-color version), one color with no fill of its own, so it masks in the text's color. [`tests/test_source_icons.py`](../tests/test_source_icons.py) fails for a connector without one. The colored logo for + Add is separate (`dashboard/logos/`).
- `exclude` rules (`senders`, `titles`, `text`) work on plugin events too. See Noise rules in [Configuration](configuration.md).
- Every event opens in the dashboard's message viewer with its title, sender (`sender_display` or `from`, "You" when `from_me`) and body. How it reads there is up to you; see How a message reads below.

### How a message reads

Every kind reads in one of four views ([`machine/store/message_view.py`](../machine/store/message_view.py)). Declare each kind's view and the app its link opens in next to `KINDS`:

```python
VIEWS = {'rss.item': 'card'}   # email, chat, notification or card
APP = 'GitHub'                 # "Open in GitHub"; '' for "Open original"; or {'host.example': 'Name'} by the link's host
```

- **email**: mail. The subject is the title; the sender by name with the address quiet, To and Cc as their own lines. Details only when it adds something the header doesn't say (full addresses behind names, Bcc, a Reply-To elsewhere, the service it was sent through), never a To that is just the address on the line. A body that starts with `From:`/`To:` lines has them moved to the header.
- **chat**: a conversation. Turns by who said them, the owner's side (and a support team's) on the right, a bot marked as one. A messenger kind (`messenger` in its `machine/kinds.py` row) reads like its app, bubbles with their times. A photo stands above its caption, as in WhatsApp. Set `media` in its row, list it in `MEDIA_KINDS` and set `media_type` in metadata, and `media_shown` turns a caption-less "Sent image" into a chip.
- **notification**: an Android notification or alert. The app, the time, its title and text, once each.
- **card**: an item with a state (an issue, a task, a deal, a payment, a doc comment, meeting notes). Its title, where it is, a state, who made it, why it reached the owner, the text rendered.

The rules every view keeps, whatever the source sends:

1. No raw ids, Unix timestamps, codes (`subscription_create`, `updateCard`) or internal type names on screen. Put a code in plain words where you build the event. For codes that are already stored, or that a review reads better raw, a card kind can have a `read_as(kind, title, body, metadata)` next to `VIEWS` that returns the `title`, `from`, `body` or `card` to show instead, in the owner's language ([`stripe.py`](../connectors/stripe.py), [`trello.py`](../connectors/trello.py)); the stored event stays as it is. Amounts go through `locale_prefs.money_text`, days through `day_text`. An app's package id (`com.acme.shop`) is never a title, a subject or a sender: the app by its name, or nothing.
2. Nothing said twice across the title, the header, Details and the body.
3. Markup renders (markdown, Slack mrkdwn, sanitized HTML): no literal `**`, backticks or `<url|label>` brackets. An email's text that is HTML (a sender that puts its HTML in the text part, as is or escaped) reads in the sandboxed email frame like an HTML part, never as tags (`markup_html` in [`machine/text.py`](../machine/text.py)). Name a markdown kind in `MARKDOWN_KINDS` and set `markdown` in its `machine/kinds.py` row.
4. People by name where a name exists, and the real author rather than the bot that sent the notification. An address the source sends without a name shows by the name the Graph knows for it. If there is no known name, show the entire address, not just the part before the @. When your `from` is an address, put the name the service gives next to it (`from_name`, `sender_display`, `contact_name` or `customer_name`; `NAME_KEYS`), never the address or its local part as that name: `sender_name` in [`machine/store/message_view.py`](../machine/store/message_view.py) reads it. A relay or bot address (Intercom's `operator+…@intercom.io`, a noreply) never shows outside email: the customer by name when the source names one, else the bot or teammate by the name the service gives.
5. A short title, whole: no `[repo]` prefixes, never cut mid-word.
6. Long bodies fold behind Show more.
7. "Open in …" sits left, under the content, for every kind, in the viewer and on its row in Messages. Set `source_url` (https) on every event that has a page of its own; a kind with none (an Android notification, a WhatsApp message) shows no link.
8. A kind ending in `.transcript` reads as speaker turns at their time of day, never with raw `[0:00:00]` stamps.

A row in Messages follows the same rules (`message_view.list_row`): who it's from by name, its words without ids, stamps or markup, and the account by its Connections name.

[`tests/test_message_view.py`](../tests/test_message_view.py) fails a connector without `VIEWS` and `APP`, and a kind without a made-up message in its `SAMPLES`, which it then checks against these rules, in the viewer and as a Messages row; [`tests/test_message_view_dashboard.mjs`](../tests/test_message_view_dashboard.mjs) opens each one in the viewer and checks what shows.
- To tell reviews how to read your source (what is noise, when it needs the owner, how a reply goes out), add `source-notes/<service>.md`: one bullet like the others there. Reviews and Do it runs get it only on Machines that have that source connected; `AGENTS.md` keeps the rules for every source.
- To put the people in your events on the Graph tab, add a branch for your `kind` to `touches()` in [`machine/graph/core.py`](../graph.py): it returns who took part, with a stable identifier (`email:`, `wa:`, or your own prefix), a name and their role (you wrote to them, they wrote to you, a meeting, or just present). Without it the source works as before; it just adds no people.

## 6. Tests

Test with saved fixtures, not live accounts, in `tests/test_connector_<service>.py`; the test runner runs every file by that name with `MESSAGE_SEAL_AUDIT=1`. [`tests/test_connectors.py`](../tests/test_connectors.py) shows the pattern for `rss.py`: it fakes the HTTP response and checks

- the events and their fields,
- that a second run with the same feed adds nothing,
- that `304 Not Modified` keeps the checkpoint,
- that errors raise `SourceError` with a safe label.

For a connector built on a Machine, its own acceptance test must also check the pace with fixtures: a completed
snapshot returns `incremental` with no continuation markers and waits its configured poll; a page with more work
goes again soon; repeated empty or duplicate pages return to the normal poll. The hosted builder already runs
`test_connectors.py`; its `ConnectorPace` tests show how to run the real collector with a fake clock and no live API.

After fixture tests, the owner can run `assistant connect <service>`: setup verifies the account, the running service starts reading it, also a changed account, without a restart, and setup shows its first read. A busy source remains explicitly unverified until that read succeeds. Check it later with `assistant sources`, `assistant doctor` or on the dashboard.

## 7. Help article and translations

A connector is a feature people see, so it ships with what every feature ships with (see [CONTRIBUTING](../CONTRIBUTING.md#pull-requests)):

- A help article, `docs/help/<service>.md` (dashes for underscores), in the form of [`docs/help/rss.md`](help/rss.md): `covers: connector:<service>` and `code: connectors/<service>.py` in its front matter, then what it reads, what it can do, how to connect it and how to remove it. In English only: the daily translator writes the other languages (`docs/help/<language>/`).
- Every text it shows (`SETUP` and `KINDS`) in `i18n/en.json`: `python3 scripts/i18n_extract.py --add` adds the English, then run `python3 scripts/i18n_extract.py --sort`. The daily translator (`scripts/translate.py`) writes the other catalogs; a new product term goes in `i18n/glossary.md` in the same pull request.

Before you open the pull request, run the checks it would fail on, not only your own tests: the command is in
[Submitting a connector](submitting-a-connector.md#run-the-checks).

## Checklist

- [ ] OAuth through The Machine's existing sign-ins when the service has it, with the narrowest scopes; a key only with `no_oauth` saying why.
- [ ] The sign-in comes back by itself on a phone and on another computer, never to `localhost`.
- [ ] Read-only credential for exactly this account, with the least access that works.
- [ ] Stable `source_id`; `kind` listed in `KINDS`, its view in `VIEWS`, its app in `APP`, and a made-up message of it in `tests/test_message_view.py`.
- [ ] The service has its row in `machine/services.py`, and no new hand-written list or map of services (`test_services.py`).
- [ ] Each kind has its row in `machine/kinds.py`, and no new hand-written list of kinds (`test_kinds.py`).
- [ ] Message text only in `title`, `body` and metadata, never in ids, lookup keys or the cursor.
- [ ] Events and cursor committed together; replays don't duplicate.
- [ ] Failures raise `SourceError` with a content-free label, readable in the error reports (`test_error_codes.py` says which to add to `error_words.py`).
- [ ] Fixture tests for parsing, replays, expired cursors and errors.
- [ ] For a connector built on a Machine, fixture tests for the finished poll, continuation and empty replays.
- [ ] `SETUP` with what `assistant connect` should ask, plus a supported read-only setup check.
- [ ] Reading notes in `source-notes/<service>.md` when reviews need to know more than the event says.
- [ ] A one-color mark in `dashboard/logos/mono/` and `MONO` (`test_source_icons.py`).
- [ ] A help article and every text it shows in `i18n/en.json`, with `test_i18n.py` and `test_help.py` passing.
- [ ] The service's app marketplace or integrations directory, if it has one: list The Machine there once its sign-in is open to everyone, or say in the pull request why not.
