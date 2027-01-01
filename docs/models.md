# Bring your own model

The Machine contains no model. Everything that needs one goes through your own OpenClaw agent: reviews, Do it preparations, chats, and profile and role drafting. Pick and configure the model in OpenClaw, and The Machine uses it.

## Which agent and model it uses

Reviews and preparations run as isolated sessions of your **main** OpenClaw agent:

- `agent:main:assistant-review-signals-<run>` for reviews
- `agent:main:assistant-review-preparation-<job>` for Do it

They resolve their model the same way your chats do: `agents.defaults.model.primary`, then `agents.defaults.model.fallbacks` in order (or a per-agent `agents.entries.main.model`). See OpenClaw's [Models](https://docs.openclaw.ai/concepts/models) and [Model providers](https://docs.openclaw.ai/concepts/model-providers) docs.

One-shot turns (a search answer, Help, summaries, the promise, handled and result checks, meeting prep, trips, the first pass and the other background passes) are raw model calls in a one-off session of the main agent: the Gateway call `openclaw infer model run --gateway` makes, with the same model, fallbacks and limits. They come from one kept-alive Node helper (`helpers/model-run-service.mjs`, started by `model_service.py`) instead of a new CLI process per turn, which took about 4 s and 4 CPU-seconds each. It starts on first use, exits after ten idle minutes, and holds about 180 MB while it runs. It restarts by itself after an OpenClaw update or a change to `openclaw.json`. A Claude sign-in keeps Claude Code's print mode. A turn the helper can't take exactly as the CLI would (a model name in mixed case or with `@profile`, a thinking alias, agents in `openclaw.json` that make the CLI answer on another agent than `main`), or that never reached the Gateway because the helper stopped or couldn't connect, runs once through the CLI as before. A turn that did reach the Gateway never runs twice, since the model may still answer it and be paid for it: when its connection or the helper drops, it ends as the CLI's would ("can't reach"). A hung turn is stopped on its own, and the helper is only restarted when it hangs itself, or stops reading prompts for 10 s; no other turn waits on it meanwhile. A turn such a helper never said it sent goes through the CLI once; a helper that has a prompt and says nothing of it for 10 s counts as frozen. The CLI then gets only what is left of the turn's time, so a turn never takes much longer than its caller allows.

- `openclaw models status` shows the current model, `openclaw models list` the configured ones.
- While the Gateway starts (its unit starting, or up with its port not open yet, for less than 90 seconds; never a
  Gateway systemd keeps restarting, so a broken one never hides a sign-out), the app runs none of its own
  `openclaw` model commands: an `openclaw` command's startup cleanup would make the starting Gateway exit. The
  model-status poll skips that round; a CLI model turn and the model check wait for the Gateway
  ([machine/openclaw_gateway.py](../machine/openclaw_gateway.py)).
- The app runs at most one of its own `openclaw` commands at a time per 4 GB of memory (at most 4): each loads all of
  OpenClaw, 300 to 500 MB, and several at once after a restart went over a hosted Machine's memory ceiling. What the
  owner waits for (Help, dictation, the model picker, a skill install, browser recovery, the AI's check, turning jobs
  back on) waits its turn within its own timeout and goes first; background work (readings, warm-up, WhatsApp photos
  and voice notes, searches, second-hand photo checks, starting a memory rebuild) skips while one runs or waits, and
  tries again on its next round. Neither counts as a failure or toward a daily limit, and Claude Code's print mode takes
  no turn ([machine/openclaw_cli.py](../machine/openclaw_cli.py)).
- `openclaw models set <model-id-or-alias>` picks another, with a value that installation actually lists.
- `openclaw models fallbacks --help` shows the fallback commands. Keep existing fallbacks unless you mean to change them.

Don't copy a model name from an old screenshot, or assume a model on one computer is there on another.

**The short test.** Before the first look starts, and again when the main model changes, The Machine sends one fixed
prompt ("Reply with OK.") to check that the AI answers (`model_check.py`). A test that passed is repeated only once after a check of new
messages failed with a generic error; a failed one is retried after 1, 2, then every 5 minutes, and at once after a new
sign-in. A confirmed lapse on the main model's OAuth route goes to the owner once, rather than to the error reports on
each failed check. A test
stopped by a usage or rate limit says so on the dashboard and the setup page, with no sign-in to redo: in the provider's
words it stays out of the error reports; read from the plan's windows alone (full until a reset still to come) it is
still reported, and never for a refused sign-in or a test that never reached the AI. One stopped because the account is
out of credits (`insufficient_quota`, a billing or spending limit) says to add credits, and stays out of the error
reports when the owner's own API key holds the model (Included AI's stays in). A request too long for the model is
neither. A test that never reached the AI (no answer in time, or the Gateway still starting: `model_check.unreached`)
says it tries again in a few minutes, with no step to take, and is still reported. A limit a free-tier key explains (`model_check.free_tier`: the provider names its free tier, or a Gemini API
key on `google/` hits a rate limit on the test) offers no stand-in until a reset: Needs you says to use a key with
billing turned on, with the account's AI step and **Use Included AI** on a hosted Machine (`model_pause` `free_tier`). A
test that runs out of time right after a limit keeps that limit's words, so it stays a limit. A test the provider
refuses for the owner's own API key (`model_check.key_refused`: a refused-sign-in error while only API keys, or a
provider of the owner's own, hold the model's provider; also OpenClaw's "temporarily disabled after a provider auth/billing
failure" for such a key, `model_check.KEY_RESTING`, unless the test before it said out of credits) stays out of the error reports, and the first look takes no
fallback for it: it waits, and Needs you says "Your API key stopped working" with the account's AI step and **Use
Included AI** on a hosted Machine. Either way the first look starts by itself once a retry passes. While
Claude Code says its sign-in can't be used, it is retried hourly instead, and checks of new messages wait (no fallback
billed apart is set): each would fail the same way. So does The Machine's own background work (profile and learning
passes, routines, prepared drafts: `background_pause`'s `signin` window). The owner's **Check now** and what they ask
for themselves still go. When a
failed test passes again, the next check of new messages starts at once instead of after its back-off. With an API key or a ChatGPT sign-in
that is `openclaw infer model run --gateway`, a raw model call. A Claude model that runs through Claude Code goes
through Claude Code's own print mode (`machine/models/claude_print.py`, about 550 tokens), since `infer model run` never takes the
Claude Code route. It signs in only the way OpenClaw's Gateway starts Claude Code (no settings files: its own
credentials), so a sign-in the Gateway can't use fails the test too. Only that model can answer: no fallback stands in. When a Claude plan fails it, the dashboard adds
that this needs a paid plan, unless Claude reports the plan as paid. When a ChatGPT sign-in fails it, it adds that the
account is on the free plan only if ChatGPT reports so (not in the phone app). Neither when a limit is reached or
nothing answered (`model_check.plan_note`).

### Your ChatGPT plan

GPT-6.2 Sol at thinking `low` is the recommended model with a ChatGPT sign-in. OpenClaw 2026.11.2 did not list it,
so The Machine runs it with its own entry in `openclaw.json` (hosted Machines write it themselves). The entry routes just
this model through the ChatGPT sign-in and leaves every other `openai/` model as it was:

```json
{"models": {"providers": {"openai": {"models": [{"id": "gpt-6.2-sol", "name": "GPT-6.2 Sol",
  "api": "openai-chatgpt-responses", "baseUrl": "https://chatgpt.com/backend-api/codex", "reasoning": true,
  "input": ["text", "image"], "contextWindow": 1050000, "contextTokens": 500000, "maxTokens": 128000}]}}},
 "agents": {"defaults": {"models": {"openai/gpt-6.2-sol": {"agentRuntime": {"id": "openclaw"}}}}}}
```

Then `openclaw models set openai/gpt-6.2-sol`. Background work on this sign-in uses GPT-6.1 Sol with OpenClaw older than 2026.11.10 (see below).

A confirmed lapse goes to **Needs you** even when OpenClaw manages the sign-in. During work hours The Machine also
tells the owner once by push, Telegram, and email, according to their **Results and questions** settings. For any
provider, the push and lapse email say that checks and preparations wait until sign-in. The email has one
**Sign in again** button when it can link to the dashboard. On a hosted Machine the push, Telegram and email links open
the dashboard with its sign-in sheet open (see [Signing in again](#signing-in-again)). The Machine doesn't warn ahead of ordinary
access token expiry: OpenClaw or [the sign-in service](credential-broker.md) normally renews it. An API key failure
is not a ChatGPT sign-out.

The first pass before a review (automated signals that clearly need nothing are set aside,
[architecture](architecture.md#how-a-review-runs)) runs on GPT-6 Luna with a ChatGPT sign-in, and on Claude Code's
`haiku` on the Claude CLI route. When `agents.defaults.models` lists models and leaves `openai/gpt-6-luna` out, or on
another provider, there is no first pass and the review reads every signal. Luna runs at low thinking, or with
thinking off where its `openclaw.json` entry doesn't say it reasons (Included AI's), since OpenClaw refuses other
levels for such a model. A level the Gateway refuses anyway is logged once and not asked again.

### Your Claude plan

To use your own Claude plan (Pro, Max or Team), install Claude Code with Anthropic's installer and sign in with `claude auth login`. `openclaw models list` then shows Claude's models as `claude-cli/*`, and OpenClaw runs them through Claude Code without reading its sign-in.

- A first `./install.sh` in a terminal does this for you. With Claude Code signed in, one yes sets OpenClaw up on it (`openclaw onboard --non-interactive --auth-choice anthropic-cli`, no terminal needed); signed out, it offers `claude auth login` first. It asks `claude auth status` only. A main model you have already is never changed or asked about.
- Pick one as main model or fallback like any other; your current main model stays until you do. (`openclaw models auth login --provider anthropic --method cli --set-default` also makes a Claude model the main model; it needs a terminal.)
- Usage counts against your plan. With a Claude model as main model, Settings → Model says "Uses your Claude plan".
- **Opus 5.6:** a Machine that works on Claude Opus 5.5 moves to 5.6 once, by itself (`machine/upkeep/newer_opus.py`): the main model, fallbacks, `job_models`, the model for chats and those picked in a to-do, on a Claude plan, an Anthropic key or OpenRouter. The thinking level stays. It moves only after 5.6 answered a short question here; until then 5.5 stays and it asks again a day later, or after a new sign-in. With OpenClaw on, its own `openclaw config set` makes the change.
- **30 days:** Anthropic keeps what goes to Opus 5.6 and Fable for at least 30 days ([Covered Models](https://support.claude.com/en/articles/15425695)). An organization without that is refused ([the error](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#model-specific-data-retention-requirements)). An organization can also block a model for its people; Claude Code then answers with a Sonnet of its own choice. In both cases Opus 5.5 does the work, on a plan and on an API key in our own engine (`machine/claude_plan.py`), and Settings → Model says so.
- Sign out with `claude auth logout`.
- A Claude sign-in ends on a fixed day, about four weeks after you signed in: Claude Code's token refreshes never move
  that day later. A hosted Machine's **Sign in again** uses `claude setup-token` instead (the cloud's agent): a token
  for about a year, kept as `CLAUDE_CODE_OAUTH_TOKEN` in `~/.claude/settings.json`'s `env` (OpenClaw's Claude Code
  route reads user settings; one-shot turns are handed it, `claude_print.env`), with its end and plan beside it in
  `~/.claude/the-machine-token.json`, since `claude auth status` gives no end for it. Three days ahead, Needs you says when it ends; once it ended, Needs you says Claude is signed out,
  and a phone notification and Telegram tell it once (`machine/claude_signin.py`, `machine/app/ai_signin.py`). One
  email goes too, once per sign-in: three days ahead when its end is known, else when it ended, through the control
  plane's mailer (a hosted Machine or one on The Machine Network; **Email** for Results and questions). Still
  signed out three days after that notice: one reminder by email, with how many messages wait, and no more until the
  next sign-in ends, except one last email two weeks after it, only while messages wait and nothing was checked in
  between, and on a hosted Machine that is paid for or in its trial. A
  sign-in whose refresh failed earlier ("OAuth session expired and could not be refreshed") counts as signed out the
  same way once the AI's short test fails with it, though `claude auth status` still says logged in. Sign in
  again with `claude auth login` (on a hosted Machine: **Sign in again** on the dashboard). A lapsed sign-in is
  yours to fix, not a bug: the failed test, reviews and preparations it stops are not sent as error reports.
  A review that fails without a reason asks for that short test once; when the test finds the sign-in ended, the
  review's own error becomes `auth_failed` too, in place of `runtime_error`. A usage limit, an outage or a network
  fault never counts as signed out.
- No finished review for three days while messages wait shows one line in Needs you, whatever the cause, unless a
  sign-in or limit line there says it already (`machine/app/ai_silent.py`). The error reports get one line a day
  (`ReviewsSilent.<last error>`), never for an ended sign-in or a plan at its limit.
- One-shot turns (the short test, Help, bringing in a CSV, the bug report check, mail cleanup, notes, subscriptions,
  the weekly missed-work audit) run through
  Claude Code's own print mode (`claude -p`, `machine/models/claude_print.py`): no tools, MCP servers, skills, settings files or saved
  session, and a one-line system prompt. Nothing asks further after such a turn, so it is not kept in Anthropic's prompt cache
  (`DISABLE_PROMPT_CACHING`): a plan would keep it for an hour, at twice the input price. `openclaw infer model run` never takes the Claude Code route. `"claude":
  "/path/to/claude"` in config.json uses another binary.
- WhatsApp voice notes (under Read photos and voice notes) go to OpenClaw's own speech-to-text
  (`openclaw infer audio transcribe`, no model named; without OpenClaw: [voice.md](voice.md#without-openclaw)), so whatever audio provider the Machine has answers: an OpenAI
  key or ChatGPT sign-in, a Google or Deepgram key. A Machine on Included AI with `whatsapp_voice_included`
  on always sends the clip to its control plane (`POST /ai/v1/audio/transcriptions`), which passes it to Azure OpenAI and keeps
  nothing of it. With neither route they wait, and stay "Sent audio".
- Pictures (Read photos on WhatsApp, a photo sent in a chat, one on New to-do, a second-hand listing's) are read by The Machine's own
  ways, without starting `openclaw` (`machine/ai/photo_reading.py`): this app's ChatGPT sign-in, our own engine on a key, Included AI or
  the sign-in OpenClaw keeps, and Claude Code's print mode with the photo inside the message (no tools, so it opens no file). Our engine
  does this whatever `own_loop_kinds` says; `"own_loop": false` in config.json keeps it out. The models, in order, each at most once and
  only when it reads pictures: the image models set in OpenClaw (`agents.defaults.imageModel`), the main sign-in's small model
  (`models.small_model`: GPT-6 Luna, Haiku on Claude Code), the background or else the main model, the fallbacks for background work, and
  Included AI where it is set up beside another. When one doesn't answer, the next is asked.
  Only a Machine without any of these asks OpenClaw (`openclaw infer image describe`): the image models set there in one call without
  `--model` (`--model` would add its fallbacks after any model named, and OpenClaw 2026.11.10 has no way to turn them off), else its own
  image routing. Each picture is one line in the log: `picture read purpose=photo way=plan status=ok seconds=2.1`.
  A photo whose download or read fails, or whose kept
  file is gone, waits 10 minutes, then an hour, and after 3 tries it is left as it was. Each read is a `photo` run,
  opened before the first call, with one try per model reached (the ones OpenClaw's routing tried are written down
  after its call), so a fallback or a crash mid-call shows.
  The owner's exclusions and forgotten people are checked again before the download, before each call, and in the
  same write transaction that keeps a download, a reading or a failed try: a chat left out since stops the work, and
  the message goes with its photo and what it said. A reading and its message are stored together in that one
  transaction, so a message revoked or edited just before stays as it is. A row the owner's switch dropped is never
  written over by a late answer or failure. A message already stored goes too once the rules change, whatever its age.
  A message left out only by what its photo or voice note says is marked (`whatsapp_media_left_out`: which message,
  which rules, no content) in the transaction that left it out, by the worker or by a sync, so the next sync doesn't
  queue it again until the rules change; a mark lasts past the sync's reread window (`bootstrap_days`, at least 90
  days). A photo or voice note turned off before it was read is remembered as `dropped`, so turning the switch on
  again doesn't queue it again.
  When one of these turns or the missed-work audit finds Claude Code signed out, it is noted as the AI's test notes it
  and the test runs again soon, so background work holds from then on: the photo waits without a try counted, and the
  audit stays due.
  The first-meeting web search on the owner's sign-in already had its Claude route (`meeting_prep_signin_search`, off by
  default; `machine/signin_search.py`).

### Mistral

Mistral offers no plan sign-in for other apps: it works with an API key from the [Mistral console](https://console.mistral.ai/) (API keys). Le Chat Pro includes monthly API credits that the key uses first; after that, Mistral bills per use.

- **Hosted Machine:** on the setup page, under Your AI, open **Other AI services**, pick Mistral as the provider, paste the key and press **Save key**. The Machine sends one tiny request to `api.mistral.ai` first, so a wrong key shows right there; nothing is saved then. The key goes to a file only the Machine's user reads, and Mistral Large becomes the main model. To stop it, press **Remove** next to Mistral under **Keys**: the key leaves the Machine and another connected model takes over as main. Delete the key in the Mistral console to cancel it too.
- **Your own computer:** install OpenClaw's Mistral plugin (`openclaw plugins install @openclaw/mistral-provider`), then `openclaw onboard --auth-choice mistral-api-key`. Without the plugin, a custom provider works too: base URL `https://api.mistral.ai/v1`, API `openai-completions`, Bearer key.
- **Which model:** `mistral-large-latest` (Mistral Large) as main model, for reviews and Do it: it has the tool use and the long context they need. `mistral-small-latest` (Mistral Small) is the cheaper one, for a fallback or chats. Background work stays on the main model.
- Settings → Model says "Uses your Mistral API key" and shows no limits: an API key has none to pause for.

### Thinking level

The thinking level (`agents.defaults.thinkingDefault`) applies to fallbacks too: OpenClaw passes it on to whichever model answers, mapped to the nearest level that model supports. Claude Code gets it as its `--effort`. Set `params.thinking` on one model's entry in `agents.defaults.models` to give that model its own level. Our own engine (flag `own_loop`) asks each model for the same as OpenClaw would (`machine/engine/thinking.py`), except that Opus 5.6 without a level thinks at Anthropic's own default, medium; a run at `ultra` stays with OpenClaw.

A new install starts at thinking `low` (`NEW_THINKING` in installer.py): good results for much less of the owner's plan. `./install.sh` sets it once, on a first install, only when no level is set and the main model is signed in and offers low (the Gateway's `models.list` says); a model without it keeps its own default. An existing install keeps its level. Hosted Machines do the same after their sign-in.

## Direct calls

With `"direct_key_calls": true` (off by default), a one-shot turn on Included AI, or on a provider of your own, calls
that provider itself (`machine/models/key.py`) instead of running an agent turn in OpenClaw's Gateway. Do it runs and chats with
tools stay on OpenClaw.

- **Which:** a provider in `openclaw.json` that speaks `openai-responses`, with its key written there or in a private file
  it points at (how the control plane sets up Included AI and a provider of your own). Other kinds of API, a key in
  OpenClaw's own store, a model that says it reasons, and any setting it doesn't know go through OpenClaw as before.
- **Never another provider than yours:** when OpenClaw's `main` agent has a model, runtime or model policy of its own, or
  the general policy doesn't name the model, OpenClaw takes the turn.
- **Proxy:** a provider on this computer is called without one. A remote one is always `https` and uses the system's.
- **Same call:** the body is the one OpenClaw sends, with the same key to the same address. Included AI's month, limits
  and record of calls are kept by its proxy, so they count as before.
- **When it doesn't answer:** OpenClaw takes the turn, with its own retries and fallback models. After a "too many" or a
  used-up month, turns go straight to OpenClaw for up to a minute. An answer that broke off is never asked for twice.
- **At once:** two; more go through OpenClaw.
- **The key** is only in the request's header: never in a log, an error, a command or an address, and never sent on to
  another host.

### On your ChatGPT plan

With The Machine's own ChatGPT sign-in ([Our own sign-in](credential-broker.md#our-own-sign-in), off by default,
self-hosted only), a one-shot turn on a ChatGPT model asks OpenAI's public Responses API itself (`machine/chatgpt_plan.py`)
and counts toward your ChatGPT plan, as it does through OpenClaw. Do it runs and chats with tools stay on OpenClaw.

- **What you ask for** needs the sign-in: a **Do it** you pressed, a question in Search or Help, **Draft it for me**, a change
  to a draft. **What The Machine does by itself** (reviews, briefs, drafts ahead) needs your second yes; without it that
  work goes through OpenClaw as before. A turn counts as The Machine's own unless the code says you asked for it.
- **What someone else starts** never goes over your plan: OpenAI's
  [terms](https://openai.com/policies/sign-in-with-chatgpt-terms/) say so. A question from your Family goes through
  OpenClaw as before. Only the turns named in `OWN` in `machine/chatgpt_plan.py` may use the plan, so a new one stays off it
  until it is added there.
- **At its limit:** when OpenAI says your plan, or the limit you set for The Machine, is used up, the turn ends and says
  so. These turns don't go around it through OpenClaw: a **Do it** answered this way waits, its to-do says so, and a
  review of new messages stays pending. OpenAI is asked again after 15 minutes.
- **When OpenAI has no room for GPT-6.2 Sol:** a turn is asked once more, then goes to GPT-6.1 Sol on the same plan. After two such answers
  within two minutes, with none that worked in between, turns start with GPT-6.1 Sol for five minutes. Then one turn tries GPT-6.2 Sol again.
  The log says when that starts and ends (`chatgpt plan has no room`, `chatgpt plan has room again`), not for each turn. Runs in The
  Machine's own engine still start with the model you chose.
- **A model your plan doesn't have:** OpenAI may list a model that then isn't there. On a Machine that works without
  OpenClaw the turn, or a run in The Machine's own engine, then goes on with GPT-6.1 Sol, else GPT-6 Luna, never with one above the model
  you chose. Only OpenAI's answer that the model isn't there does that, never a limit, a timeout or an outage. The check of your main model
  asks that model alone, so Settings still says that it doesn't answer. Setting up without choosing a model takes one that answers. Where
  OpenClaw is, it takes the turn as before.
- **Anything else** it can't do goes through OpenClaw: a model your account doesn't list, no
  network, an error before the answer began. After an error it waits a little before it tries again. An answer that broke
  off isn't asked for twice, except in a **Do it**: nothing was sent, so its full run on OpenClaw writes the draft.
- **Photos and one look on the web** (a photo from a chat, a first meeting, Discoveries) go over it too. When OpenAI refuses
  one of those, or the highest thinking level, only that kind goes through OpenClaw for a while. Max and ultra ask for the
  highest effort the model takes.
- **Voice** can't: OpenAI [takes no sound](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations)
  on another app's sign-in, so it stays with OpenClaw.
- An account OpenAI says may not do this isn't asked again until you sign in again.

## What each kind of call uses

Every one-shot turn leaves one line in the service log, whichever way it went: `one-shot purpose=first_pass status=ok
way=gateway model=… input=… cached=… output=… seconds=…`. `purpose` is a fixed word per place in the code, `input` leaves
out what came from the provider's prompt cache (`cached`). A dash is a count nobody said: Claude Code's turns and the
`openclaw infer` fallback say none. With `own_loop` on and `once` in `own_loop_kinds`, a turn on a provider our own engine knows goes there first
(`way=engine`, `machine/engine/kinds/once.py`); what the engine can't take goes on to the other ways. A turn no way takes on a Machine without OpenClaw also leaves a warning, `one-shot refused`, with why each way didn't (`left=engine:route`). No text is ever in it. With `own_loop` on the same counts are kept per day in
`model_use` (`machine/store/model_use.py`), and each night the log says the day before by purpose. Runs with tools have
their own record (`run_attempts`); a run in our own engine also has each model call and tool call with its time
(`runtime_calls`, 90 days).

With `own_loop` on, the to-do runs run in our own engine; with `own_loop_terra` as well, those you asked for run on Included AI's better
model there. One-shot calls and reviews of new signals only do when [`own_loop_kinds`](configuration.md) names them
(`["preparation", "once", "review"]`), a review with the tools our plugin lets it have. A review
stays with OpenClaw while GBrain is on, and the review after one of ours that failed goes there once. The background runs that learn about the
owner (profile, roles, voices) run here only when it names `profile`, and routines only when it
names `routine`: with web search, web pages, `gh` or `git` commands that only read and the browser only to look, and never while GBrain is on.
`own_loop` turns them all off.

## Which providers run in our own engine

`own_loop` (off) lets The Machine's own engine do the work instead of OpenClaw, only with a provider that passed a check with
real calls: one of ours (`CHECKED` in `machine/engine/route.py`, each with its date), or a trial on your own Machine.

On a self-hosted Machine where it is the default (`own_loop_first`), a kind of work that fails twice in a row there (to-dos: two different ones) goes to OpenClaw
for a day or until the next version (`machine/engine/steps_back.py`): Do it and its chat, reviews with tools, routines, the profile and
Find my skills. A limit, an ended sign-in, no internet and a Stop don't count. Settings, Model says so.

**In our engine**
- Included AI
- Models on Azure (OpenAI's Responses format)
- Transcription on Azure, when your Azure entry in `openclaw.json` lists a `gpt-transcribe` model and OpenClaw has no OpenAI sign-in or key, or The Machine doesn’t use OpenClaw
- Without OpenClaw: transcription by a model you listed for an address of your own, or by Mistral, once it wrote down a made-up clip
- Your ChatGPT plan, when you signed in with ChatGPT in The Machine itself, also for ChatGPT's own web search
- A ChatGPT sign-in OpenClaw keeps, with `own_loop_through_openclaw` on ([Through OpenClaw](#through-openclaw))
- Anthropic with an API key
- Google with an API key: `gemini-3.8-flash`, `gemini-3.5-flash-lite`, `gemini-4-hydrogen`, `gemini-4-helium` and `gemini-helium`
- OpenRouter: `anthropic/claude-haiku-5.5`, `anthropic/claude-sonnet-5.6`, `deepseek/deepseek-v4.1-flash`, `google/gemini-3.8-flash`, `mistralai/mistral-5-flash`, `moonshotai/kimi-k3.2-flash`, `openai/gpt-6-luna`, `openai/gpt-6.1-terra`, `openai/gpt-6.2-sol`, `qwen/qwen4-35b-a3b`, `x-ai/grok-4.7`, `z-ai/glm-5.3-flash` and `nvidia/nemotron-3-ultra`. With little credit left, OpenRouter refuses
  a call by the longest answer it could give, not by the one it gives: add credit when it says that your usage limit is reached

**In our engine once it passed a trial on your Machine**
- OpenAI with an API key
- Your Claude plan, through Anthropic's own `claude` program as you signed in to it; one trial counts for all its models. A chat
  message within an hour of a to-do's last run goes on in the program's own session, so your plan pays little for what the model read before.
  That session is only held in the app's memory (the program's own file of it goes when the run ends), and never used once something in
  it was deleted, or a password or code was taken out of The Machine's record of it: then, and after an hour or a restart, the run is told what went before
- Every other Gemini or OpenRouter model, and Mistral
- Ollama, and any other address of your own (vLLM, llama.cpp, LM Studio, LiteLLM)

**Stays on OpenClaw**
- Transcription with an OpenAI key: only Azure was checked
- A ChatGPT sign-in OpenClaw keeps, unless its calls go [through OpenClaw](#through-openclaw)

**What still asks OpenClaw** while it is on: when our engine or your sign-in does the work, the model checks, the model list,
the memory search in Talk, web searches and the browser LinkedIn and X are read in go that way first. OpenClaw starts that
browser, and is asked about the models in its settings that ours can't run a few times a day. OpenClaw's own list of skills and of what
writes down voice is asked again only when its settings, sign-ins, skills or program changed. `machine/openclaw_use.py` has every
place that is left, with its reason, and a test keeps it complete. Once a day the service log says how often each was
used the day before: `openclaw use day=2026-12-25 total=0`.

**The trial** (`machine/engine/trial.py`) runs when you type `assistant openclaw off`, `lean` or `unused`, and for a model you choose while OpenClaw is
off. With OpenClaw on, it runs by itself where our engine is the default of a self-hosted Machine ([`own_loop_first`](configuration.md)): once for each model your work runs on that
isn’t on the list above, while nobody uses The Machine and not at night. A model that failed gets one more try, with the next release or, when the provider was busy or slow, a day later. A key that is refused or at
its limit costs nothing and is asked again an hour later, then daily. Until it passed, OpenClaw does the work. Settings, Model says what will be tested, when it was and how it went. On a hosted Machine only a Claude plan does it by itself, a minute after a start. With OpenClaw off or never there, a Claude plan you connect later is tried within a minute or two. The trial asks the model to use two made-up tools at once and answer from what they said, and checks that the answer comes word by word. A
model that would be shown pictures (OpenAI's, Claude, and any that `openclaw.json` lists with image input) is shown two of one color each. OpenAI's own address and a Claude plan are asked to look
on the web once; without that, the trial still passes. It takes about 1,500 tokens in and 250 out: under a cent on most models, about 3 cents at GPT-6 Astra's price (tokens measured on 2026-12-27 on five small models through OpenRouter). The look on the web and, on an
address of your own, the long text below come on top. A trial that runs by itself costs at most $0.10 by its own estimate (`machine/engine/trial_price.py`): it leaves out the look on
the web on GPT-6 Astra and others as dear, and halves the long text until it fits. The price is the one in OpenRouter's list or the model's `cost` in `openclaw.json`; one nobody says counts as $10 and $50 per million
tokens. Settings, Model says what wasn't tested, with a button that runs the whole trial without that limit. The result is kept per model and address in
`engine-trials.json` next to the database, without the key or the address.

On an address of your own, two more things count, as many such servers drop the start of a long text without saying so:
- **Context:** at least 32,000 tokens. The Machine reads it from Ollama, vLLM, llama.cpp, LM Studio or the server's list of models. A server that
  doesn't say it needs `contextWindow` in the model's entry in `openclaw.json`. Ollama gets 32,768 when you set nothing, as it takes more memory for more.
- **A long text:** a word at the start of about 16,000 tokens has to come back. A model that needs more than ten minutes for it fails,
  as a to-do would take far too long on it. That is common without a graphics card.

**Long conversations:** past 70% of what the model takes at once, a to-do's session is folded into the model's own notes. What it takes is its `contextWindow`, or the lower `contextTokens` of the model or of `agents.defaults`; 200,000 tokens when nothing says it. How full a session is goes by the model's own count of its last answer. The log has a line for each fold, with its seconds and the tokens before and after.

A run that began in our engine skips a fallback model that isn't on the list. If the run then fails on its model, the retry goes to OpenClaw, which can use that fallback. While the main model's usage limit is reached and such a fallback works, new runs start in OpenClaw at once, and a to-do that was waiting for the limit's reset goes on there. When the AI service doesn't answer, the to-do waits and tries again without using up its own retries, or goes on with that fallback.
To check one more, run `evals/own-loop/check_provider.py` with a key in a file; it prints the lines for the list. For
your ChatGPT plan it takes no key: signed in with ChatGPT in The Machine, run it with `chatgpt` on that computer. It makes three
calls on your plan, with made-up messages; one of them looks on the web. `--pictures` adds five calls with made-up pictures, `--deep` a long
answer, one that is cut off, a model that isn’t there and a wrong key, and `--limit` a real limit.

Pictures you add to a chat, or that a run opens, are shown to the model on your ChatGPT plan too, except by its small Spark models,
which read words only. A picture over 3.7 MB or 8,000 pixels wide or high is made smaller first, on your computer. One that
can't be (a GIF or WebP, damaged, or over about 48 megapixels) goes to OpenClaw.

### What a skill gets for its commands

OpenClaw lends a skill its own variables (`skills.entries.<skill>.env` in `openclaw.json`) and its key (`apiKey`, under the variable the
skill names with `primaryEnv`) while a run works. Commands of a run in our own engine get the same: only for skills that run is offered,
and never over a variable that is set already. The key may be written there or kept in a file of its own (a `file` provider with
`mode: "singleValue"`, readable only by you, not a link). It is read when a command starts and goes into that command's environment
only: if a command prints it, the AI and the kept output show `[redacted:secret]`. A key from a variable, a program or OpenClaw's own
store keeps the run with OpenClaw; the app's log then says `skills.entries.<skill> has a key of its own`.

### Through OpenClaw

`own_loop_through_openclaw` (off) is for a ChatGPT sign-in that OpenClaw keeps. Our own engine does the run: its instructions, tools,
permissions and saving. For each model call it asks OpenClaw on the same computer (`openclaw-plugin/route/model-route.ts`), which makes the
call under its own name and passes the answer on while it is written. OpenClaw keeps the sign-in and renews it as before; the app and the
engine never see a token. No agent, session or tool of OpenClaw's starts, and nothing is added to the instructions.

- **When it can't:** before a run starts the app asks whether this OpenClaw can do it. If it can't (it is down, or a version without
  the helpers the route uses), the whole run is OpenClaw's, as without the setting. A run that already began is never moved over.
- **Limits and sign-outs** end a run with the same message as a run in OpenClaw. After a used-up plan the work waits until the time OpenAI named,
  then goes on in the same conversation.
- **Thinking level max** stays with OpenClaw.

Once a Machine's runs, chats and channels have all left OpenClaw, it can run lean: only the sign-in and these calls. `machine/openclaw_lean.py` has the settings (scheduled jobs, memory search and its own web page off, and only the small plugin in `openclaw-plugin/route/`). On a server with 4 GB it took 966 MB five minutes after its start, the whole one 1,388 (measured on 2026-12-23). Nothing switches it on by itself.

## Model and thinking for chats

**Settings → Model → Chats** sets the model and thinking level for the owner's to-do chats (their Do it turns too) and Help; the pill under a chat's message box changes it for that chat only. The choices come from the running Gateway's `models.list` (the `configured` view, read every ten minutes, no model call): models whose provider is signed in (`available`) and that `agents.defaults.models` or `agents.defaults.modelPolicy.allow` allow, each with the thinking levels OpenClaw lists for it.

On hosted and self-hosted Machines, the model worker checks `openclaw models list --all --json` the first time it can, then once a day and after an OpenClaw update or AI sign-in. It adds the newest available version in each GPT Sol, Astra, Luna, Terra; Claude Opus, Sonnet, Haiku, Fable; or Gemini Pro, Flash, Flash-Lite, Carbon, Neon, Argon, Hydrogen family already listed for that exact provider. It uses the newest sibling's settings, including its runtime, without duplicating its shortcut alias. If OpenClaw does not know the model yet, it waits for a later check.

This only extends an explicit `agents.defaults.models` allowlist without wildcards. Included AI stays fixed. The Machine uses a validated OpenClaw config write when hot reload is enabled and no memory rebuild is running. It remembers what it added, so a model you remove stays removed. Main models, fallbacks, the utility model, thinking levels and existing choices stay as set.

A choice goes with each turn (`provider`, `model` and `thinking` on the Gateway's `agent` call; `--model` and `--thinking` for `infer model run`, or `--model` and `--effort` for Claude Code's print mode). Picking a model does not write OpenClaw's config. The default is `chat_model` in config.json, for example `{"model": "openai/gpt-6.2-sol", "thinking": "high"}`; either key may be left out. A to-do chat's own choice is in the `chat_models` table.

When the main model is GPT Astra, reviews, the profile, and drafts prepared ahead use the newest eligible Sol the allowlist names for that provider. If that family is absent, discovery adds the newest eligible Sol from OpenClaw's list beside the Astra main once. Until a Sol is available, or if the owner removes the only Sol, background work keeps using the main model. Astra versions still don't serve as background fallback models.

With a ChatGPT sign-in (`openai/` and `openai-codex/`), OpenClaw older than 2026.11.10 doesn't cache GPT-6.2 Sol's system prompt. On those versions, or when the installed version is unknown, GPT-6.2 Sol is skipped when choosing a Sol for Astra. If GPT-6.2 Sol is the main model, background work still uses GPT-6.1 Sol when allowed (`gpt_62_uncached` in models.py). A model the owner picked for chats or Help stays theirs.

A change in OpenClaw applies to new OpenClaw turns; it does not change an already-running turn. The Machine's service needs no restart to choose a model.

### When a provider is briefly unavailable

A preparation whose provider was overloaded or failed temporarily returns to the existing preparation queue in its
same session. A working fallback from `agents.defaults.model.fallbacks` on a separate provider can take the next turn,
even after the original turn used tools. New work still starts on its usual model. Without a working fallback, waits
grow from about one to two to five minutes and then to fifteen minutes, up to six hours from the first failure. These
waits have their own deadline and do not spend the to-do's automatic retries. A continued turn reads the recorded tool
history before it can make further changes; an uncertain send still needs reconciliation.

## Included AI (hosted accounts)

A hosted account can include its AI, so the owner needs no sign-in of their own. The control plane gives the Machine an OpenClaw provider named `included` (API `openai-responses`), whose base URL is the control plane's own metered route, `<account host>/ai/v1`, and whose key is the Machine's existing credential with the control plane (its app token file): no model key or AI token of any kind sits on the Machine. The control plane holds the Azure credential, forwards each call and counts the tokens per Machine. Its models are `gpt-6-luna` (the main model: reviews, Do it, chats) and `gpt-6.1-terra` (drafts prepared ahead), both in `agents.defaults.models`. They run on Microsoft Azure OpenAI, which can process a request in any region where it offers the model. Each call also names the kind of work it is for in the header `X-Machine-Purpose` (`review`, `draft` for a to-do prepared ahead, `do_it`, `change`, `chat`, `routine` or `other`), so the control plane can count what each costs: never what it says, and the control plane doesn't pass it on. OpenClaw's calls get it from the plugin (`openclaw-plugin/purpose.ts`, registered only where the `included` provider is set up); The Machine's own direct calls (`machine/models/key.py`) send it themselves. A call without one counts as unknown: OpenClaw's one-shots (`openclaw infer model run`) do.

The Machine counts as on Included AI while the main model's provider is `included` (`models.included`). **Settings → Model → AI** shows the account's choice, Included or Your own, from `ai` in `/_machine/account`, and switches with a POST to `/_machine/ai` (`{"source": "included"}` or `{"source": "own"}`) from the dashboard's own page, signed in as the owner. Your own's sign-ins are the account's AI step (`/_machine/account-hop`, `to=ai`). Each calendar month has a cap per Machine, counted in what its calls cost (Terra costs about ten times Luna); the view's `used` and `cap` are in US dollars (`unit`), and Settings shows the share used; past it the route answers 429 (`included_ai_cap`) until the month resets, the owner's own AI takes over if there is one (below), and else Settings offers **Connect your own model**. Without that view (a self-hosted Machine, or an account that doesn't offer it) nothing changes.

**Standing in at a usage limit.** On a hosted Machine, at any time, its main model's
usage limit makes the limit banner offer Included AI (`model_pause` `standin`, from `standin_offer`), once the
dashboard's `GET /_machine/ai` says the account offers it and its month isn't used up. **Use Included AI** posts
`{"source": "standin", "until": <reset>}`: the owner's choice for this limit only. The control plane adds `included` without
making it the main model, then puts `included/gpt-6-luna` last in OpenClaw's fallbacks (`custom_models` with `fallbacks`),
and takes it out (`remove_key`) ten minutes after the reset once the own provider no longer rests after its limit. On the
Machine, an Included AI fallback carries work only while the main model's limit is reached (`fallback_covers`,
`limit_reached`): the banner then says "Using Included AI until your ChatGPT limit resets at 18:30." (`model_pause`
`included`), and the usual pacing holds the rest of the time. Past its cap its check fails, and the limit holds as
before. The account's AI step offers the same.

**Your own AI when the month is used up.** With an AI of the owner's own on the Machine (the main model from before, or a
ChatGPT or Claude sign-in), the control plane makes that one the main model until the month resets and then Included AI
again; Included stays the choice. A run that is going ends on the model it began with. The budget (`included_budget`) says
`over` meanwhile, asked at once when the main model changes, and `/api/status` has `included_over`: the banner says
"Included AI is used up until Jan 1. Your ChatGPT is doing the work until then." with **Stop using ChatGPT**, which posts
`{"source": "over", "on": false}` to `/_machine/ai`. **Settings → Model → AI** says the same and turns it on again. A chat
or Help with an Included AI model picked goes on with the main model meanwhile, and the pick stays (`over_args`). A usage
limit of their own then holds work as usual.

<a id="signing-in-again"></a>**Signing in again.** One sheet on the dashboard for every kind
(`dashboard/shell-ai-signin.js`, `aiSheet`): ChatGPT, Claude and Codex on a hosted Machine, Codex on a self-hosted one
(`machine/agents/codex_signin.py`), and The Machine's own ChatGPT
sign-in (its steps: `dashboard/shell-ai-own.js`). Needs you, Settings, Connections and
`#signin-ai=chatgpt|claude|codex` open it; only the provider's own page opens beside it. On a hosted Machine it starts
and follows the account's commands (`GET`/`POST /_machine/ai-signin`, the cloud's `web/ai_signin.py`): owner only, from
this page only, codes never stored in the browser. Stop and Claude's code name the attempt they mean (`mark`). Codex by
a link waits for one press, and coding to-dos move to the Machine only once that sign-in is finished. It asks by
provider, not by a command's id, so a page that loads again, or an app that was in the background, goes on where it was
(only which sheet was open is kept, 20 minutes). With an account without that route, or a sign-in only its page
can do, the sheet says so and goes to the AI step on a press. After ChatGPT and Claude it asks the AI one short question (`machine/app/ai_test.py`). When it worked,
the window closes by itself and a short line (`asEnd`, the toast) says what is different now and that the to-dos that waited
for the sign-in go on; a page in the background shows it once it is back in front. The window stays only with something to do or
to decide, and its title says that. While Included AI does the work there is nothing to ask, so it reads `GET /_machine/ai` instead
(`dashboard/shell-ai-switch.js`): someone who chose Included AI reads that it still does the work, with one button that
switches to their own as Settings does (never by itself; **Not now** leaves it), then the short question; where Included AI only stands in, or
its month is used up, their own takes over by itself, and it says so. One that is cut off or turned down leaves the
sign-in before as it was.

**Pick your AI on a hosted Machine.** The same window chooses which AI does the work (`dashboard/shell-ai-pick.js`, `aiPick`):
Included AI, a ChatGPT or Claude plan, or an API key. Needs you, the setup card, Settings, Model and `#signin-ai=pick` open
it. The account does the work (`GET`/`POST /_machine/ai-pick`, the cloud's `ai_pick.py`): a sign-in, a key or Included AI
only joins the Machine, the agent asks it one short question, and the main model moves once it answered. Else nothing changes
and the window says why. A sign-in started there carries `use`. A ChatGPT plan and an OpenAI key have the same models, so
`openai_by` in config.json (`plan` or `key`) says which one answers (`models.openai_by`): the other one never stands in for it,
not in the short question either (`model_check.ask_by`). Without it nothing was chosen, and the sign-in goes before the key. One
try at a time: a second one is answered `busy`, and the window follows the one that runs. An API key goes out in that one request and is never kept in
the browser. An account without that route (404): its own AI step, as before.
**Change your AI** is under the model in Settings while Included AI or an own AI does the work, and after a switch that failed. Closed
halfway, the page asks on until the choice is settled, so Settings shows how it ended.

**No working AI on a hosted Machine.** While Needs you links to the account's AI step (no model yet, or one that can't
run), the dashboard reads `GET /_machine/ai` (at most once a minute, `dashboard/shell-ai-offer.js`) and, where the account
offers Included AI and its month isn't used up, adds **Use Included AI** to that line: it posts `{"source": "included"}`.
When the view's `lapsed` names the sign-in that ran out (ChatGPT's code expired, Claude's sign-in timed out), the line says
"Your ChatGPT sign-in didn't finish." and its link reads **Sign in again**. An account without `lapsed` gets the button
alone.

### A model per job

Some work may run on a model of its own (`JOBS` in models.py; today `drafts`, the to-dos prepared ahead). `job_models` in config.json names one per job, for example `{"drafts": "openai/gpt-6.1-sol"}`, used when OpenClaw's model allowlist allows it. Without an entry, drafts run as before (the background model, else the main model), except on Included AI, where they run on `included/gpt-6.1-terra` (`INCLUDED_JOBS`). A draft the owner asks for in a chat follows the chat's model. **Settings → Model** names each model at work and what it does: with drafts on a model of their own (`drafts` in the dashboard's `chat_model` view), one line for reading and to-dos and one for drafts; otherwise one line for all three.

A switch between Included AI and your own takes a few seconds. A **Do it**, a to-do chat message or a review that starts meanwhile waits for
the new AI, 30 seconds at most. A run that fails because it began on the AI before the switch starts again on the new one, without using
up its retry. Settings leaves out the model and plan limits of the AI before it until it has read the new one's. On Included AI a chat's
model box says **Included AI**, since The Machine picks the model for each run, until you pick a model yourself.

## A provider of your own

Configure a custom provider in OpenClaw, not in The Machine. OpenClaw supports local and hosted providers, including suitable Azure deployments, API gateways, Ollama and compatible local servers. API type, deployment name, authentication headers and secret format depend on that provider and your OpenClaw version. Use that version's provider documentation and `openclaw models --help` rather than treating a generic JSON example as a working configuration. Keep credentials in OpenClaw's supported protected secret/auth stores, never in a public repository.

After setup, verify the provider in `openclaw models status` and test one small task before relying on it for unattended work. Set the main model explicitly, and keep the fallbacks you meant to have.

## What the model has to be good at

| Job | Needs |
|---|---|
| **Reviews** | Long context: up to 120 signals per run (60 below 200,000 tokens, 30 below 100,000), read in pages through the `assistant_signals` tool. Reliable tool calls and judgment: most signals deserve no to-do. |
| **Do it** | Agentic work: many tool calls, the browser, files and commands, then a short result and a correct `next_actions` JSON (for example an email draft with exact recipients). |
| **Drafts** | Writing in your voice, per channel. The service gives each draft your few lines for that channel (read from your own messages), your own recent messages there and your edits of earlier drafts on it, so drafts improve as you edit them. |

In practice: use a current frontier model with strong tool use as the primary. Small or older models tend to suggest too much, skip pages of a review, or save malformed next actions. The service rejects invalid ones and the run then records a blocker instead of sending anything, but you'll see more "Needs your help" to-dos.

## Local and self-hosted models

Any OpenClaw provider works, including Ollama, LM Studio, vLLM or LiteLLM in front of your own GPUs. Points to check:

- **Context window:** at least 128K tokens is comfortable for reviews. With less, filter noisy sources and check actual context usage. `review_worker.min_signals` changes when a review starts, not its claim limit; it does not reduce the up-to-120 batch cap.
- **Tool calling:** the model must support function/tool calls through your provider. Test with one Do it on a simple to-do before turning on prepare-ahead.
- **The Machine's own engine:** it tries such a model first ([Which providers run in our own engine](#which-providers-run-in-our-own-engine)).
- **Speed:** a preparation may make dozens of calls. The default runtime allowance is 25 minutes plus ten minutes of outage grace; a slow local model may hit that on bigger tasks.

A mixed setup works well: a frontier model as `primary`, a local model as the last fallback, so reviews keep going during a provider outage.

## Privacy

- Collected content stays in your SQLite database, but reviews and preparations send the signals they read to your model provider. Each review reads up to 120 signals; each Do it reads the to-do's full evidence.
- Personal plans (ChatGPT Free, Go, Plus, Pro; Claude Free, Pro, Max) may train on chats by default. Settings → Model then shows one line linking to the provider's own switch ([ChatGPT](https://chatgpt.com/settings/data-controls), [Claude](https://claude.ai/settings/data-privacy-controls)); **Done** hides it for good (`ai_training_off` in config.json). Business, Team and Enterprise plans, API keys and local models show nothing. The status (`ai_training`: `todo`, `done` or `na`) tells a hosted Machine's account which applies.
- Included AI (hosted accounts) runs on Microsoft Azure OpenAI, through the account's control plane, which counts tokens but keeps no prompts or answers. Requests can be processed in any region where Azure offers the model, also outside the EU. What Azure stores stays in the EU. Azure's abuse monitoring applies.
- A local model keeps inference local. Connected services, enrichment you chose (organization domains; for work contacts their name and company domain, or the address your service asks for, and a hash of their work address for a Gravatar photo), Fleet and Friends summaries, and Telegram and push delivery still use the network.
- To have someone forgotten, **Delete permanently** on their page removes them and what is tied to them, and keeps them from being added again ([Deleting someone](intelligence.md#deleting-someone)).

## Usage limits and cost

**Seeing the limits.** If your provider reports usage limits (a ChatGPT sign-in or a Claude plan has a 5-hour and a
weekly window, depending on the plan), **Settings → Model** shows the model in use, how much of each window is used and
when it resets.

- It asks OpenClaw's running Gateway (`usage.status`) every five minutes and a minute after a review run ends, and keeps
  only the percentages and reset times. Before the first look's next batch it asks again at once (unless the last
  reading is under 30 seconds old), so that batch's stop and pause go by what the last one used. Reading it never
  costs model usage. `openclaw status --usage` shows the same.
- Only the main model's provider counts: a ChatGPT sign-in OpenClaw also has doesn't show while a Claude plan is the
  main model, and on Included AI (no windows of its own) a full ChatGPT or Claude window holds nothing.
- OpenClaw reads no usage for a Claude plan through Claude Code, so then The Machine asks Claude Code itself, as often:
  its `get_usage` control request (the numbers behind its `/usage`), in a short `claude -p` with no prompt, no model
  call, no tools and no saved session. Claude Code uses its own sign-in; The Machine never reads it. Anthropic marks
  that request experimental: if a Claude Code update drops it, the bars and the pacing go quiet until it's back.
  `"claude": false` in config.json never asks it.
- When a review run stops on the limit, Connections says so next to the run, with when it lifts. That is a pause, not
  a failure: its signals go back to wait, the next review starts at the reset the provider named (its clock time when
  it gives one), and nothing goes to the error reports. A run that ended rate limited, or failed with no reason of its
  own, while the plan's usage reads full counts as that limit too: it waits for the reset and keeps its automatic retry.
- A to-do that stopped at the limit goes on before the reset once new work may go again: a fallback or Included AI took
  over, the main model is another one, or the limit was raised. After a start of the app the limit isn't known, so the
  first ones find out. They go one per round, at most `preparation_concurrency` at once. One with a model picked for its
  chat still waits when only a fallback works. A wait of 30 minutes or less, with no reset known, just runs out.

**Pacing.** Background work paces itself on those windows (`machine/models/budget.py`). With a fallback in
`agents.defaults.model.fallbacks` on another provider (a custom provider, an API key, another plan), OpenClaw moves to
it once the main model's limit is reached, so The Machine sets the pacing aside while that fallback works
(`model_fallback.py`):

- One tiny fixed-prompt turn on the fallback alone (`openclaw infer model run --model`, or Claude Code's print mode for a
  Claude Code model), made only while the limits would
  hold work back and at most every 15 minutes, counts for an hour.
- A failed check, or a run that still ended on the usage limit, brings the pacing back.
- While the main model's limit is reached, background work (reviews and such) runs on that working fallback itself,
  not on the cheaper model of the same sign-in it otherwise uses: OpenClaw moves only the main model to its fallbacks.

**Usage limit resets.** ChatGPT plans can come with resets, which start the limits over. OpenClaw doesn't report them, so
The Machine asks the Codex CLI's own app server (`codex app-server`, no model call) when the Codex CLI on this computer is
signed in to the same ChatGPT account (same email and plan).

- Then Settings shows how many you have and **Use a reset**, after a confirm.
- To-dos then also offers one before work stops: a quiet line once a window holds background work back (the 5-hour one
  at 65%, the weekly one at 90%, `model_budget.held_back`) or a limit is reached, with the same **Use a reset** and its
  confirm. × hides it in that browser until that window resets. Never shown without resets, nor while a working
  fallback carries the work. It never uses a reset by itself.
- On a hosted Machine, only OpenClaw is signed in at first, and its sign-in can't be handed to the Codex CLI: OpenClaw
  doesn't report the resets (`usage.status` and the Codex plugin's `codex.accountUsage` keep only the windows, plan and
  credit balance), and the app server's only way to take outside tokens is marked internal to OpenAI. So the Codex
  CLI on the server gets its own device sign-in, in the dashboard's sign-in sheet or on the setup page's Codex step. Until it is signed in to the same
  account (`reset_setup` in the model status), Settings and the reached-limit notes show **Turn on resets**, which
  opens that sheet, and To-dos shows its line (before work stops, or once a limit is reached) with **Turn on resets**
  instead of a count.
- Otherwise it shows only **See resets in ChatGPT**, which opens ChatGPT's Codex usage page. On a Team or Business
  plan, pick that workspace there.
- `"codex": false` in config.json never asks the Codex CLI; `"codex": "/path/to/codex"` uses another binary.

**Prepare-ahead** (to-dos that arrive already drafted) spends tokens on to-dos you may dismiss. Turn it off with
`"prepare_ahead": false`, or cap it with `"prepare_ahead_per_day"` (default 24; kinds of to-dos whose drafts you rarely use get fewer) in `config.json`. Ranked drafts share that cap and can be turned off separately with `"prepare_ahead_top": 0`.

## Known limitation

The Machine always uses your **main** agent. Using a separate agent (and so a separate model) for The Machine only is not supported yet; it would mean making the session key prefix configurable in `helpers/preparation-run.mjs` and the review runner. Contributions welcome.
