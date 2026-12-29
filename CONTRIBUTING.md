# Contributing

The Machine is an early release: one owner per installation, on Linux, with macOS and Windows in beta.
Small fixes, clearer setup instructions and new general-purpose sources are welcome. For a new source, start with
[Submitting a connector](docs/submitting-a-connector.md).

Read the [product vision](docs/vision.md) first, people and coding agents alike: every change is judged against what
it believes, in that order, starting with "It's yours, and only yours" (your AI works for you, not its creator, and its data stays under your control).
Ideas that would reshuffle the product go to the owner as a proposal, not a pull request.

## Development

1. Clone the repository. Use Python 3.12+ and a supported Node version ([README](README.md#requirements)).
2. Install the pinned OpenClaw: `npm install -g openclaw@2026.11.33` (the version in `pins/openclaw-pin.json`).
3. Install Chromium, or set `CHROMIUM_PATH` to an existing Chromium executable.
4. Run `python3 scripts/test.py`. No real accounts or Gateway are needed.

About the test runner:

- It runs every Python and Node suite, each test file in its own process with a throwaway HOME, several at once.
  `THE_MACHINE_TEST_JOBS=1` runs them one by one.
- It returns a failing exit code if any suite fails.
- Name files to run only those: `python3 scripts/test.py test_moving.py`.
  Each file gets an empty home folder. One started by hand (`python3 -m unittest`) has yours, and fails when it finds your Machine's sign-ins there.
- To run what your change needs, as CI does on a pull request: `python3 scripts/test.py --changed`. It compares the
  worktree (commits, edits and new files) with where it left `origin/main` and picks the tests that ran the functions
  you changed, from the test-impact map main's last full run made (`scripts/test_impact.py`, fetched with `gh`): for a
  dashboard part, the page tests that ran the functions it changed; for a stylesheet, the ones that ran the code drawing
  what the changed rules style; for a catalog, the tests that assert a changed text and ran the code that shows it.
  A function counts for the tests that ran it past their setUp, or after their page loaded (up to their first action),
  plus the three quickest that ran it only then; one that runs only at start counts for every test that ran it. A new
  dashboard part runs the tests that name it and a few page tests; a markup part's change inside a hidden panel or
  closed dialog runs the tests of the code that opens it. A rule with only a tag (`option`) goes by where code makes
  that element; an entry of a name-to-method table (`ACTIONS`) by the tests that send that name or ran that method; a
  change inside a page function no test ran, by the quickest page tests (it still has to parse).
  A function more than 30 tests run past their start (a render every page does) runs, on a pull request, the 12
  quickest of them and those that name it; a push to main (`--wide`) runs them all.
  Whatever the map can't place runs as without it: every test that imports or names a changed file. A Python import
  counts for its package initializers too, including when a Node test runs the import in a subprocess.
  `scripts/test_select.py --why test_x.py changed.txt` says why a test was picked. A push to main runs the tests needed
  by every change since the newest commit whose full run passed (`scripts/ci_runs.py`). Every test runs nightly, and a
  red nightly run opens an issue. On CI the files are split into shards of about equal time (`scripts/test_shards.py`,
  by each file's time in main's last full run) that run side by side.
- `THE_MACHINE_TEST_MAX_FAILURES=5` stops starting files after 5 failed ones. Each file's line shows its CPU time,
  and the summary how many cores the run kept busy and the computer's load.
- `THE_MACHINE_TEST_LOAD=2` starts a file only while the computer's load is under 2 per core, with at least one
  file going. CI sets it on the shared runner, so runs that overlap slow down instead of timing out.
- If OpenClaw is installed outside the Node prefix, set `OPENCLAW_PACKAGE_DIR` to its package directory.
  `PLAYWRIGHT_CORE` may point to another `playwright-core/index.mjs`.

The tests live in `tests/` (`test_*.py`, `test_*.mjs` and helpers such as `test-env.mjs`). They run from the
repository root, so they import the app's modules directly and open files like `sw.js` by their root path. The
dashboard's page is read assembled, through `dashboardPage()` (`tests/dashboard-page.mjs`) or
`dashboard_parts.assemble()` ([Code map](docs/code-map.md)). Tests get Chromium from `tests/browser.mjs`, never from
`playwright-core` directly: it runs the browser cut off from the desktop, so a clicked `mailto:` or other external
link never opens an app on your computer (`tests/test_browser_guard.mjs` checks both). The LinkedIn reply test uses
the same browser fence but drives tabs only through DevTools. It needs OpenSSL to make a temporary certificate for
its loopback HTTPS fixture, which keeps the real origin and cookie checks without contacting LinkedIn. Its direct
Chromium launch uses a mock keychain so opening the fixture doesn't ask to unlock the macOS login keychain.

A browser test waits for what it expects, never a fixed time: the call the page makes
(`waitForAction`, `callAfter` in `tests/page-calls.mjs`) or
what the page shows (a locator's `waitFor`, `page.waitForFunction`), or, before measuring where things are, for the
page to settle (`quiet`). `tests/test_fixed_waits.py` counts the
`page.waitForTimeout` calls left per file, and the counts only come down. It also fails on code in a trailing
`//` comment, which takes the rest of its line with it.
A test that names days ("yesterday", "3 days ago") starts with `import './noon.mjs'`: its clock and its pages' start at
noon, so a run over midnight keeps its days.
When a test checks localized UI copy, look up the expected wording by its English key in the catalog (see
`tests/i18n-catalog.mjs`). Use fixture text when the test needs wording or string lengths that stay fixed.
For calendar dates relative to today, set Node's `TZ` and the browser's `timezoneId` to the same zone, and
derive the fixtures and expectations from the same instant passed to `context.clock.setFixedTime`.
To check a different instant and zone in the calendar write test, run, for example:
`CALENDAR_TEST_NOW=2026-12-10T23:59:00Z CALENDAR_TEST_TZ=Pacific/Auckland python3 scripts/test.py test_calendar_write_dashboard.mjs`.

CI runs the selected tests on every pull request and merge group with the pinned Python, Node and OpenClaw. A
weekly run adds a newer combination (the latest OpenClaw) and macOS and Windows. See
[Continuous integration](docs/development.md#continuous-integration) for how main, releases and the runner pools work.

The Python runtime uses the standard library. Keep extra runtime dependencies small and explain why they are needed.
The dashboard is plain HTML, CSS and JavaScript.

To preview a daily To-dos celebration, run `python3 sandbox/run.py --state busy --cheer streamers` and mark a
to-do done in that sandbox. Restart the sandbox and use a fresh browser context to replay it.
Run `python3 sandbox/run.py --help` for the other variants.

Run `python3 sandbox/run.py --state busy --reply-demo` to try a typed Telegram reply without sending anything outside
the sandbox. Open **Answer whether the sample worked** and send **Yes, the sample worked.** to see it move to Done.
Try other text to see the to-do stay open.

## Pull requests

What every pull request needs:

- Explain the user-visible problem, the change and how it was checked.
- Add a regression test for a concrete behavior or failure boundary. Cosmetic changes don't need tests that merely
  repeat their implementation.
- Run your own tests and the checks every change ships with, before you open it:
  `python3 scripts/test.py test_i18n.py test_help.py test_us_english.py` plus the suites of the code you touched.
  A red pull request waits until it is fixed.
- Check `git diff --check`. CI also scans the whole reachable Git history with Gitleaks. A passing secret scan
  doesn't prove a text is free of private information: review every added fixture and attachment yourself.

### Help articles and translations

- Every feature change updates its help article in `docs/help/` in the same pull request (the articles are the help
  at themachine.computer/help). `python3 scripts/help_check.py` names the article a new connector, dashboard tab or
  Settings tab needs, and any button text, route or command an article names that the code no longer has.
- New UI strings and help articles are English only: add the strings to `i18n/en.json`
  (`python3 scripts/i18n_extract.py --add`), and a new product term to `i18n/glossary.md` with a form for every
  language. Don't edit the other catalogs or `docs/help/<language>/`: the daily translator
  (`.github/workflows/translate.yml`, `scripts/translate.py`) writes them in one pull request, daily and soon after a
  merge changes English, so main may show English for a while, and `scripts/release.py cut` refuses a release with anything left. A run waits for the last
  run's pull request to merge, and builds on main as it is when it pushes (translating again where main changed the
  same files), since GitHub runs no tests for a pull request that conflicts with main. A wrong translation is fixed
  by editing that one entry. `tests/test_translate.py` holds every catalog and current help article to its English:
  values the code reads stay as written, an owner's Machine is Machine, Signal is the app, dates read the language's
  way, and bold labels and article links read as the app and the linked article's title do. Never change a help translation's `translated:` stamp by hand: it says which English the
  translation was made from, and only the translator writes it. A string with a count (`{} tickets`) is a plural entry in `en.json`
  (`{"one": "{} ticket", "other": "{} tickets"}`): Russian needs more count forms, and a plain string gets one form
  in every language. `python3 scripts/i18n_extract.py --stale` lists keys no code reads any more, to prune.
- The catalogs are kept sorted by key, so pull requests that add different strings merge without conflicts.
- Run `python3 scripts/i18n_extract.py --sort` before pushing; `tests/test_i18n.py` fails on a catalog that isn't
  sorted. When merging main still leaves a catalog conflict, `python3 scripts/i18n_extract.py --merge` settles it key
  by key.

### What's new

- A feature or improvement a person would want to be told about adds a candidate at the top of `ENTRIES` in
  `machine/store/whats_new.py`, in the pull request that ships it: a new id, the day it merges, a `weight` (how much a
  person would care: 3 a new thing most people will use, 2 a clear improvement to something they use, 1 a small change
  worth a line; set it honestly, it decides what gets shown), a short title, one or two short sentences on what changed
  and what they can do now, `who: 'team'` when only a Work Fleet can use it or `who: 'own-ai'` when it doesn't apply
  to Included AI, and optionally a button that opens it (a
  palette command id). Fixes, polish and internal work get none. Add its strings to `i18n/en.json`.
- Give it a picture (every new candidate needs one; `scripts/release.py cut` refuses one without): a small drawing of the feature in `WN_ART` (`dashboard/shell-whats-new.js`), named by the entry's
  `art`. Draw it as inline SVG on the 440 by 180 canvas with the classes listed there (they use the theme's colors, so
  it is right in light and dark), no words in it, placeholder bars for text. It should read as its feature without
  the title. Check it at 390 and 1440 wide in both themes; `tests/test_whats_new.py` checks the name exists.
- Where the real thing shows more than a drawing, add a screenshot too: how to get there in `SHOTS`
  (`sandbox/whats_new_shots.mjs`), run it against a sandbox, look at both pictures, and give the entry `shot`, one plain
  line that says what it shows. One highlight, made-up data only, at most 40 KB each. Its button says **Try it** and goes
  straight to the feature. English shows it; other languages keep the drawing, so `art` stays required. Remove both
  when the feature's look changes or the entry is over 21 days old.
- ENTRIES is a pool, not a feed: a release never pushes a notice. Each morning a Machine picks at most five unseen
  candidates for its person (weight, then the newest; only ones dated after they got started and at most 21 days old),
  and the dashboard shows that pick once that day ([Code map](docs/code-map.md)). What isn't picked waits for a later
  morning or expires. `scripts/release.py cut` refuses a release whose new candidates aren't valid.
- Weight 3 entries with a button also feed Try next (`machine/app/try_next.py`): someone who never saw one can get it
  later as their one suggestion, once it names its feature from Try next's `CATALOG` in `feature` (add a
  used-check row there if it has none), so people who already use it never get it. A feature or surface with a clear local signal of fit (a count the Machine
  already has, never a message's text) can get its own catalog row.

### Changelog

- Every pull request ends with a `Changelog:` line (the pull request template has it): one plain line a person who
  uses the app understands, starting with `Added:`, `Improved:` or `Fixed:`, or `Changelog: none` for internal work
  (tests, CI, refactors, docs only). No names, emails or other personal data. The daily run uses the line as written;
  without one, the model writes it from the title and description.
- An added or improved line can name a specific place at the end, for example:
  `Changelog: Added: connect other AIs [app:settings/apps] [help:ai-connections]`. Either pointer can be left out.
  Use an address from [the app list](scripts/changelog_places.json), without `#`, or an English help filename
  from [docs/help](docs/help/) without `.md`. Unknown pointers are ignored.
- **The changelog tells only what people have.** For something behind a flag that is off, for the owner or testers only, or
  waiting for a store, end the line with `[off:flag_name]` (or a word like `[off:store]`). It is kept, not published.
- **When it goes on, say so** in [scripts/changelog_turned_on.json](scripts/changelog_turned_on.json), in the same pull request:
  the `date` people get it, the `flag`, `who` (`everyone`, `hosted`, `own-computer`, `team`, or `some`: with one device, store or
  other app), and the `line` people read, with `refs`, `app` and `help`. For hosted or own-computer the line says so. Has a day
  line told it already, give `told` with its pull request. Nobody would notice? Its name goes in `nothing_to_tell`. A test
  fails when a flag's default is on and the file doesn't know it. A flag that goes on for hosted Machines through the
  control plane has no test: add the moment by hand.
- **An app version or listing that goes live in a store** is in no pull request, so add it under `launched` on the day people
  can get it (not the day it was submitted). `waiting` keeps texts for what is coming, with the `week` they are for and what has to be true first (`after`); nothing there is published.
- A round of many changes needs a line per change: `Changelog: Added: …`, `Changelog: Fixed: …`, as many as there are, each with
  its own pointers and `[off:…]`. Two or more are published exactly as written, and the rest of the description isn't used.
- The daily workflow groups finished days into Monday-to-Sunday weeks in Europe/Brussels. It writes the
  [GitHub changelog](docs/changelog.md), with two recent weeks and links to older ones, and the site's
  [JSON feed](docs/changelog.json). Each week has a short summary, three to five highlights
  (six in a very full week) and an "also new" line for what is true but small.
- Highlights are for people, biggest for most people first. Something much faster counts as much as something new, and
  what only a few can use never comes first. Each has a title of two to nine words that says what is new for the reader, and a
  few short sentences with an example, in the robot's own voice ("Watch me work"). Each cites the day lines it rests on, and
  no two tell the same thing. A What's new entry can be used as it is written.
- Added, Improved and Fixed show the most useful lines first. Fixes nobody noticed go last; none are left out.
- To write a week yourself, put it in `scripts/changelog_weeks.json` with `"by": "hand"`: the daily run leaves it alone. A highlight
  can then have a picture: `image`, a `.webp` name, and `alt`, what it shows. The file is `static/changelog-<name>` in the site's repository. Made-up data only.
- `python3 scripts/changelog.py update --dry-run` prints the pending weekly requests without calling services.
  `python3 scripts/changelog.py render --check` checks the generated feed and Markdown against the caches.

### Where code goes

- Put code in the module that owns its domain and tables ([Code map](docs/code-map.md)). `tests/test_architecture.py`
  fails on a name a module uses but never imports, a new module that loads `assistant.py`, and a write to a table
  from outside its owner.
- Keep changes where they belong, so parallel pull requests merge cleanly:
  - a new dashboard function goes next to the functions of its area, not at the end of the script, and new styles
    and markup go in their area's part too (`dashboard/<area>-<what>.css` and `.html`, [Code map](docs/code-map.md));
  - the dashboard's static markup has one element with an id per line (break inside the tag before it,
    `</div` newline `><div id=…>`, so the page stays the same);
  - the action lists in `machine/actions.py` (`*_ACTIONS`) have one name per line, sorted (`tests/test_owner_boundary.py`
    checks).

### Sources and sends

- Source adapters verify the account's identity and save each page with its checkpoint atomically. Use fixtures to
  check pagination, replay and failures. See [Adding a source](docs/adding-a-source.md).
- Connectors sign in with OAuth when the service offers it, reusing The Machine's existing sign-ins with the narrowest
  scopes. A pasted token or key only when there's no OAuth, with the reason in `SETUP['no_oauth']` and the pull
  request ([Signing in: OAuth first](docs/adding-a-source.md#signing-in-oauth-first)).
- Keep collected evidence, owner decisions and approved sends apart. An unknown send outcome must never cause a blind
  resend.

### Data in the repository

- Use reserved example addresses and made-up content in fixtures and screenshots.
- Never include real emails, chats, credentials, task exports, browser sessions or databases.
- Keep personal preferences in the OpenClaw workspace's `USER.md`, outside the checkout.

### Changes built from a team learning

A change built from a team learning (the hosted service's Learnings inbox, a picked learning's **Build brief**) treats
its use cases as the reference for what was meant:

- Add a test per use case where one fits, and check the result against each.
- The PR body lists every use case with the test that covers it, or says plainly where it falls short:
  "Use case 2: only partly covered, because …", "Use case 3: not covered, because …", or "doesn't hold up, because …".
- Never reword a use case to fit what was built, and never drop one quietly.

## Contributions from a hosted Machine

A connector built and shared from a hosted Machine arrives as a pull request from The Machine's contributions fork, on
a `contrib/` branch. The Machine's hosted service opens it for its owner: their own GitHub account gets no fork, and
their Machine holds no GitHub credential for it.

Like any fork's pull request, its checks wait for a maintainer's approval, get no secrets and run on GitHub's own
runners. Review it like any outside contribution before approving its checks.

On your own computer, contribute the usual way: fork the repository and open a pull request from your fork.

## Releases

Merged changes reach installs only through a signed release (`python3 scripts/release.py cut`, by the release key
holder). See [Operations](docs/operations.md#releases).

## Issues and security

For ordinary bugs, include the version, a redacted error category and steps to reproduce with made-up data. Don't
attach a raw database, environment dump or full service logs. Follow [SECURITY.md](SECURITY.md) for vulnerabilities.

Contributions are accepted under the project license, AGPL-3.0-only (see [LICENSE](LICENSE)), and those to the skill texts
in `claude-plugin/skills/` under theirs, MIT-0 (see [their license](claude-plugin/skills/LICENSE)).
