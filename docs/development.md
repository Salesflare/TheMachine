# Development

Run the tests with `python3 scripts/test.py` (see [CONTRIBUTING.md](../CONTRIBUTING.md)). To look at the dashboard and click through it without a real install, use the sandbox. The look (colors, type, components) is described in [design.md](design.md).

## Continuous integration

- A pull request tests its changes and cancels any older run for that PR. A `merge_group` run tests the combined
  changes from the queue's base to its proposed head, including the repository checks. It has its own concurrency
  group. The plan and all Linux shards must pass for `tests (3.12, 24.22.1, 2026.11.2)` to pass. The check name stays
  fixed when the tool versions change. The Aikido GitHub App reports `Aikido Security: check code` separately.
- A merge group doesn't repeat a pull request's run that just passed on the very same content. That needs the same git
  tree on the same main, the same test files (or all of them), every shard passed on our own runners, and less than a
  day in between. A `contrib/` branch or a fork never counts, nor does a change to the workflows or the test scripts.
  Any doubt runs the tests (`scripts/ci_runs.py reuse`). It never counts for main or a release.
- On our own runners the tests split into at most 12 shards, on GitHub's 4. The repository variable `CI_SHARDS` changes
  the 12.
- On our own runners the tests' temporary files are in memory (`scripts/ci_memory_tmp.py`): on disk, six shards wait for
  each other's database writes. More than 1 GB in one job stops it with an error that says so; with less than 4 GB
  free on the server when a job starts, its files go on disk.
- A slot has 5 GB for its programs and those files together. `scripts/test.py` runs files side by side only while the
  peaks they are expected to have stay under 3.5 GB together: a heavy file waits and lighter ones go on, at most six
  before it gets its turn. The peaks of the heavy files were measured on CI (`scripts/test_memory.json`); any other file
  counts as 300 MB, a dashboard one as 500. Each run measures again and names the files that took more than expected, and
  `scripts/test_memory.py` writes the numbers down from a full run's map. With over 60% of the slot in use no new test
  file starts either. Within 256 MB of the limit the job stops with an error that names the biggest programs and their
  test files; at the limit itself the kernel would end the slot and GitHub would only say it lost the runner.
- "Try tests on a branch" (`try.yml`) uses the shared slots. Its `any_slot` option also takes the ones kept for merges
  and releases: only for when none of those waits, as at night.
- On a push to main, the active run finishes and GitHub keeps just the newest push pending. That run tests all
  changes since the last full pass, or runs every test if there is no such pass. A merge group does not replace that
  coverage: it tests from a different base and can select fewer tests. A release still requires a full pass on the
  exact commit. `scripts/release.py cut --full-run` starts one with `own_runner` when needed.
- Set the Actions repository variable `CI_PRIORITY_RUNNER` to `["self-hosted","linux","themachine-ci-main"]`
  after those slots are online. It routes the plan, Linux shards, gate and map job for main and release tag pushes,
  merge groups and a release's own full run (`full-run/*`). Reserved slots carry `themachine-ci-main`
  instead of `themachine-ci`, so ordinary PR jobs cannot use them. Priority runs can still wait for each other.
- Any other manual run with `own_runner` is a trial and takes the shared slots only. It never holds a reserved slot,
  but a job it has started runs to its end: cancel the run when a merge or release needs the shared slots too.
- A round's pull request (a `batch/` branch) takes any free slot, reserved ones too, and so does the short closing
  check of every pull request, except from `contrib/`. Both only when the branch is in this repository, never for a
  fork. GitHub has no priority between waiting jobs and stops no running one, so a merge group or release that comes
  after a round can wait for the round's shards: up to about 13 minutes for each time they fill the reserved slots.
  Start a round when no merge or release is waiting.
- With `CI_PRIORITY_RUNNER` unset, these runs use `CI_PR_RUNNER` or the shared `themachine-ci` labels as before.
  Other PRs and the nightly run keep using the shared pool; `contrib/` PRs, weekly tests and ordinary manual tests
  stay on GitHub's runners. To send both pools to GitHub during an outage, unset `CI_PRIORITY_RUNNER` and set
  `CI_PR_RUNNER` to `"ubuntu-24.04"` (including the quotes).

## The sandbox

The sandbox runs the real app and dashboard from your checkout on made-up data, with a stand-in Network. It is meant for people and agents who want to see the interface, try interactions and catch layout problems.

```bash
scripts/sandbox.sh busy            # open http://127.0.0.1:8870; Ctrl-C stops it
scripts/sandbox.sh fleet,expired   # states combine
scripts/sandbox.sh all 8880        # another port, so two can run side by side
```

The sandbox uses three ports: the dashboard on the given port, the Network on port+1 and the app on port+2. Its data goes to `/tmp/machine-sandbox-<port>`, which is emptied on every start, so each run begins from the same state.

### States

| State | What you see |
|---|---|
| `fresh` | Just installed: two accounts, the first signals, no to-dos and no review yet |
| `reviews-off` | A normal day with reviews switched off |
| `busy` | A full day: every source, open, prepared and snoozed to-dos, promises, decisions and finished reviews |
| `fleet` | `busy`, in a work Fleet with three teammates (one without a Machine), their questions, a handoff, an intro, a seat request and an answered question of yours |
| `friends` | `busy`, with two friends, a request in and one out |
| `family` | `busy`, in a Family Fleet |
| `expired` | `busy`, with the work Google sign-in expired for Gmail and Calendar |
| `notes` | `busy`, with made-up OpenClaw notes (`MEMORY.md`, `USER.md`) and Bring these in on Learning. Not part of `all` |
| `goals` | Goals on (config `goals`): one found goal waiting for its first question and two confirmed ones on What I've learned. Use with `busy`. Not part of `all` |
| `all` | `busy`, `fleet`, `friends` and `family` together |

### What is real and what isn't

- **Real:** `assistant.py`, `dashboard.html`, `machine/fleet/core.py` and the rest of your checkout; the database schema; every dashboard action. A proxy on the dashboard port signs each request in as the owner, as Tailscale Serve does, so a browser on this machine can use everything.
- **Off:** collectors, reviews, preparation, delivery, model usage, embeddings and enrichment. Nothing syncs and no model is called.
- **Faked:** an approved send (email, Slack, WhatsApp, LinkedIn, X) is written to `sent.jsonl` in the data folder and shown as sent. Phone and Telegram notifications go there too.
- **The Network** (`sandbox/stub_network.py`) answers from memory. A teammate's Machine answers your question about three seconds after you ask it. Friend requests, accepting, blocking and seat decisions work.
- **Sealed:** `sandbox/guard.py` installs a Python audit hook that refuses any connection beyond 127.0.0.1, any name lookup and any program start, whatever code path tries. Each refusal is printed as `sandbox: refused …`. Some status checks start programs (for example the OpenClaw CLI), so a few refusals on startup are normal.
- **Fenced:** the sandbox's workspace (USER.md, notes, skills) is `workspace/` in its data folder. The same hook refuses any write under your real `~/.openclaw`, the app's data folder or the workspace `OPENCLAW_WORKSPACE` names, and the loader stops if the app's paths were read before it moved `HOME`.

### Screenshots and layout checks

```bash
scripts/sandbox.sh shots all                         # start, shoot, stop; PNGs in /tmp/machine-shots/all
scripts/sandbox.sh shots fleet /tmp/shots 8880 --pages fleet,settings --widths 390 --themes dark
node sandbox/shots.mjs --url http://127.0.0.1:8870   # against a sandbox that is already running
```

`sandbox/shots.mjs` opens To-dos, Calendar, Routines, Messages (the search results page), Graph, Projects (its board), Fleet, Learning, Connections and Settings at 390px and 1280px, in light and dark. It saves a full-page PNG of each (`<page>-<width>-<theme>.png`) and `report.json`, and prints three checks:

- **overflow:** the page, or an element on it, is wider than the screen (content inside a scrolling or clipping box is fine);
- **overlap:** two visible buttons, links or inputs cover each other by more than 2px;
- **wrapped date:** a date or time breaks over two lines.

It also reports script errors from the page. Pass `--strict` to exit 1 when anything is found. Pages a state doesn't show (Fleet without a Fleet) are skipped. Chromium comes from `CHROMIUM_PATH`, else `/opt/pw-browsers`, else `/usr/bin/chromium`. Playwright comes from OpenClaw's install, else `playwright-core` or `playwright` on the module path. The browser only reaches the sandbox; every other request is aborted.

### The test data

`sandbox/fixture.json` is generated by `sandbox/fixture.py` (deterministic: `python3 sandbox/fixture.py > sandbox/fixture.json`). Its shape follows counts from a real install: signals per source per day, how many to-dos are open, closed or prepared, how long threads get. It holds no content from that install. The counts are in `sandbox/profile.json`, which `sandbox/derive_profile.py` makes from a copy of a database.

Every person, company, address, chat and id in the fixture is invented, and every address and link is on `.example`. `sandbox/check_fixture.py` enforces this:

```bash
scripts/sandbox.sh check                                   # static rules: .example only, no phone numbers
cp ~/.local/share/personal-assistant/events.sqlite /tmp/copy.sqlite   # or sqlite3 .backup; never the live file
python3 sandbox/check_fixture.py --db /tmp/copy.sqlite --config ~/.local/share/personal-assistant/config.json
rm /tmp/copy.sqlite
```

With `--db`, it collects every name, address, domain, company, chat and account id from that database (and the owner's name and accounts from the config), and fails if any of them appears in the fixture. It prints only how many matched and of what kind, never the values. Run it after changing `fixture.py`. `test_sandbox.py` runs the static rules and checks that the fixture is up to date.

Each open to-do has its own story in `STORIES`: its people, a thread with several messages both ways, and a draft written for it, so a to-do's chat, its sources and the Graph pages tell the same story. Everyone else (the crowd) writes about other topics and never shares a first or last name with a story's people. The fixture also holds a to-do handed to Claude Code with its result and two saved sign-ins (made-up placeholder passwords, sealed like real ones). The site's demo is recorded from this data.

A demo Machine (the app directories' review account) is a real Machine with the same made-up day: `sandbox/load.py --machine <its config.json>`, run on it as its owner, loads the busy state into its own (sealed) database. It adds none of the fixture's accounts, so nothing syncs and nothing can be sent, and it refuses a database that already has signals. With `--accounts` it also adds the made-up mailboxes and calendars to that config, with **Brings in signals** off and no sign-in: a connected AI can then read the made-up mail, see a next meeting (one every weekday for a year), read skills and leave a draft. Still nothing syncs, and a send fails. Restart the app after it.

To add data, edit `sandbox/fixture.py`: new names come from its invented pools, and new addresses use `.example`. To add a state, extend `sandbox/load.py` (`STATES` and `load`) and, for the Network, `sandbox/stub_network.py`.

## Click speed

Every click answers in about 100 ms ([vision](vision.md)). `tests/click-speed.mjs` times the dashboard's most common clicks (open and close a to-do, Do it, Done, Snooze, the Work/Personal filter, search, the To-dos, Calendar, Graph and Routines tabs, a chat message) from the click to the end of the frame that shows its answer, at 1440x900 and at 390x844 with the CPU 4x slower. The page runs on the sandbox's busy day, recorded into `tests/click-speed-fixture.json` and served back with 40 ms per call, so no sandbox needs to run.

```bash
node tests/click-speed.mjs                                   # 15 runs per size, medians and p90 per click
node tests/click-speed.mjs --compare ../other/dashboard.html # another checkout's page, its runs taking turns with these
node tests/click-speed.mjs --record http://127.0.0.1:8870    # record the fixture again from a running sandbox
node tests/click-speed.mjs --baseline                        # make these medians the baseline
```

`tests/test_click_speed_dashboard.mjs` fails when a click is clearly slower than `tests/click-speed-baseline.json`: more than twice its baseline and 60 ms over it, after scaling to how fast the computer is at that moment (a fixed piece of work timed alongside). On a busy computer, use `--compare`: both pages are slowed alike.

## Work that grows with the store

A page or background step should read what it shows or what changed, not everything stored. `tests/test_growth.py` runs every page, reading action, model tool and background step on two made-up stores, one five times the other, and counts SQLite's own steps, so a busy computer doesn't change the answer. It fails when something new does more work on the larger one, and when something on its `KNOWN` list no longer does: take that one off. Never add to the list to get a change through. It counts work and doesn't check answers: a change that makes something read less also needs a test that the answer is the same on a store with sealed messages. A new page, tool or step goes into `tests/growth/operations.py`; [tests/growth/README.md](../tests/growth/README.md) finds the statement behind the growth.

## SQL written by the model

`machine/knowledge/page_query.py` (an experiment, called by nothing in the app) runs SELECTs that the model wrote. A security scan will flag that, as the text of the query isn't fixed. What keeps it safe:

- **Its own database.** Queries run in an SQLite database in memory, made for one page and gone with it. It is never the store and has no file. The app's own readers fill it, with fixed INSERTs and values as parameters.
- **Little in it.** A view is filled when a query first names it, the calendar for 400 days back and ahead, messages only from a search. For a search the small model reads the start of each message of the period (the newest 1,200, and the closest of each month beyond that) to pick the ones that fit; only those come into the view. On Work, only rows known to be of work are put in, so nothing personal can be selected. The model can read every row that is in the views.
- **Read only.** `PRAGMA query_only` is on while a query runs, and SQLite's authorizer refuses everything but SELECT: no write, ATTACH, PRAGMA, VACUUM or second statement, and no table besides the views (not `sqlite_master` either).
- **An allow-list of functions.** Counting, text, dates and window functions, and one of our own (`has`). None reads or writes a file or loads an extension; a function that isn't on the list is refused.
- **Limits.** 20 million steps and 3 seconds a query, 8,000 characters of SQL, 400,000 characters a value, 2,000 rows kept and 60 shown to the model, 8 queries a call, 12 answers of the model a page.
- **Text is data.** Messages can hold text that tries to steer the model. It has no tool that sends, changes or opens anything, so the worst is a wrong page. Values on the page are filled in by code from results, and what it writes down from a message is looked up in that message.

What stays: the authorizer is the main guard, so whoever adds a function or a view adds it to the lists by hand, and a query can use up to 3 seconds of one processor. `python3 evals/pages/sql.py` tries 23 forbidden queries; 22 are refused and one (a text of a billion characters) comes back empty through the limit.

## Fast browser speed

Each fast browser step (`openclaw-plugin/fast-browser.ts`) returns `timings`: its rounds, model calls (retries too), wasted rounds (only a wait, a control the page didn't offer, or actions that changed nothing), the time spent reading the page, in the step model and in actions, per round and in all, and the tokens. The Gateway log gets one line per step with the same numbers, never the goal or the page.

`tests/fast-browser-bench.mjs` times steps on eight tasks served from loopback: a contact form, a three-page checkout up to its review page, a search and its result, a settings page that loads slowly, and four that search and read (a price, three products compared, a rule deep in a long article, an order further down a growing list). Chromium comes fenced from `tests/browser.mjs`; Playwright's AI snapshot and its refs stand in for the browser tool, with 100 ms per call for the Gateway. The step model is real, on an OpenAI-compatible Responses API (`OPENAI_BASE_URL`, `OPENAI_API_KEY`), so a run costs tokens: about 30,000 per pass through all eight on GPT-6.2 Sol.

With `--whole` it times whole runs instead: a main model gets the task with that checkout's browser rules and job lines, writes scripts as under OpenClaw's Code Mode (it sees tool names, arguments and declared answers, never descriptions) and chooses itself between the browser tool and the fast step. A pass through its six tasks took about 17,000 tokens per task before and 7,000 after the 2026-12-22 change; `--most-tokens` stops a run.

```bash
node tests/fast-browser-bench.mjs                                 # 5 runs per task on GPT-6.1 Terra, medians per task
node tests/fast-browser-bench.mjs --model gpt-6.2-sol --effort low --only wizard,search --json out.json
node tests/fast-browser-bench.mjs --variant before,after          # runs taking turns, runStep gets each as `variant`
node tests/fast-browser-bench.mjs --whole --runs 1 --model gpt-6.2-sol --effort low --variant before=/path/to/main,after=$PWD
```

A change to the step loop keeps only what is measured faster with no fewer tasks done, the variants' runs taking turns so a slow minute on the model's side lands on both.

## Trying a new version of the Claude program

Runs on a Claude plan go through Anthropic's own `claude` program (`machine/engine/claude_program.py`). `tests/test_engine_claude.py` normally uses a stand-in, `tests/claude_stand_in.py`, that does what version 2.1.358 did. Run the same file on the real program when a new version is out, or when you change how it is spoken to. The tests bring a made-up sign-in and a made-up Claude API on your computer, so no plan is used.

On Linux, from the repository, with `claude` installed and [bubblewrap](https://github.com/containers/bubblewrap) (`bwrap`):

```sh
bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /tmp --tmpfs "$HOME" \
  --ro-bind "$PWD" /tmp/repo --ro-bind "$(readlink -f "$(command -v claude)")" /tmp/claude --chdir /tmp/repo \
  --unshare-net --unshare-pid --die-with-parent --unsetenv CLAUDE_CONFIG_DIR \
  --setenv PYTHONDONTWRITEBYTECODE 1 --setenv CLAUDE_PROGRAM /tmp/claude \
  python3 -m unittest tests.test_engine_claude
```

Keep the fence: inside it there is no network and no home folder, so your own Claude sign-in, settings and sessions can't be read or changed. `-k words -k two_as` after the last line runs only the tests of messages added while a run works. When one fails on the real program and not on the stand-in, the program has changed: change the driver, and the stand-in with it.

`tests.test_plan_failures_claude` on that last line plays what can go wrong on a Claude plan (a limit, an ended sign-in, a busy API, a restart) for every kind of work, and takes up to an hour. It has no stand-in, so CI skips it. `KINDS`, `FAULTS` and `REPEAT` choose what runs, as in `tests/test_plan_failures.py`, which does the same for a ChatGPT plan and runs in CI in short.

## Model bias corrections

Some prompt lines only counter a habit of today's models. They live in `machine/prompts/bias.py`, apart from the prompts that include them, so they are easy to change or drop when models change.

- `PLAIN_WRITING`: models write long, elaborate and formal text, and testers rewrote drafts as "too complex". Drafts get it from `preparation_prompt` (Do it, prepared ahead, follow-ups, Ask for changes) and a routine run that may leave a draft. It is a default: the owner's voice per channel, their own messages and edits win where they differ.
- `PLAIN_WRITING_FOR` turns it on or off per model family (`family()`: gpt, claude, mistral, glm…); a family not listed gets `DEFAULT`.
- A model's own name in `PLAIN_WRITING_FOR` (like `gpt-6.2-sol`) holds a line just for that model (`model_note()`), which its drafts and meeting briefs get besides. `GPT_62_SOL`: GPT-6.2 Sol wrote meeting briefs about a quarter longer than GPT-6.1 Sol and once guessed a guest's gender from their name.

To change one, edit its text. To turn it off for a family, set that family to `False`; to drop it, set `DEFAULT = False` and empty the table, or remove the constant and its two call sites. Check before and after with a few made-up mails on the models in use (word count and a read of the drafts), and say the numbers in the pull request.
