# Submitting a connector

This guide takes a new connector from idea to merged pull request. How to write one is in
[Adding a source](adding-a-source.md); this page covers the rest: what fits, how it signs in, what CI checks and what
review looks like.

## 1. Before you start

**Check it isn't there already.** Look in `connectors/`, in [Sources](sources.md), on
[themachine.computer/works-with](https://themachine.computer/works-with), and search open
[issues](https://github.com/Salesflare/TheMachine/issues) and
[pull requests](https://github.com/Salesflare/TheMachine/pulls) for the service's name.

**Open an issue first.** Name the service, what it would read, how it signs in (OAuth and which scopes, or a key) and
whether its API terms allow it. A maintainer says whether it fits before you spend time on it.

**What fits.** Read the [product vision](vision.md) first. A good connector:

- reads one person's own account, through the service's official API;
- brings in what can need that person: messages, mentions, tasks, issues, meetings, deals, comments;
- is useful to many people, not just one company's internal tool. On your own computer, a connector just for you
  can stay in your install's `connectors/` folder without a pull request.

**What won't be accepted:**

- Writes of any kind: replies, marking as read, edits, deletes. The few writes The Machine has are built by
  maintainers, behind the owner's approval.
- AI in the connector: no model calls, summaries or classification. It stores what the source says; reviews decide
  what matters.
- Scraping that the service's terms forbid, reading while signed out, or working around rate limits. Reading through
  the owner's signed-in browser only when there is no usable API, and only once agreed in the issue.
- Restricted Google scopes, or new scopes on The Machine's Google sign-in. Ask in the issue.
- Secrets in `config.json`, fixtures, logs or error labels. Real people's data anywhere, fixtures included.
- New runtime dependencies. The app uses Python's standard library.

## 2. Signing in

**OAuth when the service has it,** with the narrowest read-only scopes that do the job. Nobody pastes a token for a
service that has OAuth, and nobody is sent to a developer console.

**Maintainers register the OAuth apps.** The Machine's apps keep their client secret in its hosted service, which runs
the sign-in and hands the Machine the result as the account's credential (JSON: `access_token`, `refresh_token`,
`expires_at`, `scope`). Refreshes go back through it. A self-hosted Machine uses the same sign-in once it's paired with
an account ([Getting started](getting-started.md)). You can't use those apps from a fork, and you don't need to:

1. Write the connector to read with an access token from `helpers.credential`. Accept both a pasted token and the
   sign-in's JSON, as `signin()` in [`todoist.py`](../connectors/todoist.py) does.
2. Test it with a token from your own developer app or a personal token, in a credential file outside the repository.
3. Set `SETUP['account_page']` to `source-<service>`, and list the scopes and API calls in the pull request. After
   merge, a maintainer registers the app and adds the hosted sign-in.

Google and Microsoft reuse the sign-ins The Machine already has ([`machine/sources/google_api.py`](../google_api.py),
[`machine/sources/ms_graph.py`](../ms_graph.py)). Ask in the issue before needing a scope they don't have.

**A sign-in comes back by itself.** Its return address is https: the Machine's own dashboard address
(`machine/credentials/tool_sign_in.py`, for a service where apps register themselves) or The Machine's hosted service.
Never `localhost` or `127.0.0.1`, never as a silent fallback, and never an address to copy and paste. Try it from a phone's
browser and from a computer that isn't the Machine. When the service allows only `localhost`, say so in the issue first.
`tests/test_sign_in_returns.py` holds the few exceptions, each with its reason.

**A key or token only when there's no OAuth.** `SETUP['secret']` asks for it on the connect screen or in
`assistant connect`, and it's saved in a private credential file. It's never asked for in a chat and never stored in
`config.json`. Say why there's no OAuth in `SETUP['no_oauth']`.

**Allow only the read routes.** When the token could also write, the connector refuses every route it doesn't read,
before it reads the token. See `request` in [`intercom.py`](../connectors/intercom.py) and its test,
`test_only_read_routes_are_admitted_before_the_token_is_read` in `tests/test_connector_intercom.py`.

## 3. Build it

Start from the template:

```sh
python3 scripts/new_connector.py acme --name "Acme"
```

It writes `connectors/acme.py`, `tests/test_connector_acme.py` and `docs/help/acme.md`, and lists what's left.

The smallest complete example is [`rss.py`](../connectors/rss.py), top to bottom:

- `KINDS`, `VIEWS` and `APP`: the kinds of event it stores, how each one reads in the message viewer, and the app its
  links open in.
- `SETUP`: what `assistant connect rss` and the connect screen ask, and the one-line `what`.
- `fetch`: one read, with every failure raised as `SourceError` and a short label, never content.
- `item_event`: one item as an event, with a stable hashed `source_id`, plain text and a `source_url`.
- `sync`: reads from the checkpoint, counts bad items with `helpers.Skips`, then saves events and checkpoint together
  with one `commit_page`.
- `check`: a read-only probe for setup, which saves nothing.

Its tests, in `tests/test_connectors.py`, fake the HTTP read: items stored once, a second read adds nothing,
`304 Not Modified` keeps the checkpoint, failures have safe labels.

## 4. What CI checks

Each line is enforced by the test next to it.

| What | Where | Test |
|---|---|---|
| Fixture tests of its own, no live calls | `tests/test_connector_<service>.py` | `test_message_seal.py` |
| One-line `what`; OAuth, or a `no_oauth` reason; no developer console | `SETUP` | `test_connectors.py` |
| A service row | `machine/services.py` | `test_services.py` |
| A row per kind | `machine/kinds.py` | `test_kinds.py` |
| `VIEWS`, `APP` and a made-up message per kind, read by the viewer's rules | `tests/test_message_view.py` `SAMPLES` | `test_message_view.py`, `test_message_view_dashboard.mjs` |
| Its connection card has a person's name for the account: no ids, no repeated provider | | `test_card_names.py` |
| A thin one-color mark | `dashboard/logos/mono/<service>.svg`, `MONO`, `NOTICE.md` | `test_source_icons.py` |
| Message text only in title, body and metadata, stored only through `commit_page` | | `test_message_seal.py` |
| Error labels without content, the service in `error_words.py` | `error_words.py` | `test_error_codes.py`, `test_error_feed.py` |
| Reading notes, if any, for a known service | `source-notes/<service>.md`, `SERVICES` in its test | `test_source_notes.py` |
| A row and a section in Sources, a place in the diagram | `docs/sources.md`, `docs/architecture.md` | `test_docs_match_code.py` |
| A help article, in English | `docs/help/<service>.md` | `test_help.py`, `scripts/help_check.py` |
| Every text it shows, in English | `i18n/en.json` | `test_i18n.py`, `test_us_english.py` |
| No secrets in the history | | Gitleaks |

Translations into other languages and the site's Works with page are done by maintainers and the daily translator.

### Run the checks

```sh
python3 scripts/test.py test_connector_<service>.py test_connectors.py test_services.py test_kinds.py \
  test_message_view.py test_message_view_dashboard.mjs test_card_names.py test_source_icons.py test_message_seal.py \
  test_error_codes.py test_error_feed.py test_source_notes.py test_docs_match_code.py test_help.py test_i18n.py \
  test_us_english.py
python3 scripts/help_check.py
```

`python3 scripts/test.py --changed` adds the tests of anything else you touched. Fill in the pull request template's
`Docs:` and `Changelog:` lines.

## 5. Review

- A pull request from a fork runs its checks once a maintainer approves them. They get no secrets.
- We aim to answer within a week. Review checks fit with the vision, read-only access, scopes, privacy and the tests.
  Expect a round of changes.
- After merge, maintainers set up the hosted sign-in, add the site page, and ship it in the next signed release.
- Once its sign-in is open to everyone, maintainers may list The Machine in the service's marketplace or
  integrations directory.

Built a connector on a hosted Machine? Its pull request comes in through The Machine's contributions fork
([Contributing](../CONTRIBUTING.md#contributions-from-a-hosted-machine)).
