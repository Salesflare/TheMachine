# Voice input

The mic in the dashboard's message boxes (a to-do's chat, New to-do, Help, and changing a draft) writes what the owner
says into the box. It never sends anything: the owner reads it, edits it and sends it. The help article is
[docs/help/voice-input.md](help/voice-input.md); the code is `machine/voice/voice_input.py`, `machine/voice/voice_worker.py` and the `mic*`
functions in `dashboard/todos-chat-voice.js`. Spoken conversations are a different feature: [Talk live](talk-live.md).

## How a clip travels

1. The browser records with `MediaRecorder` (Opus at 32 kbps where the browser has it), at most 2 minutes. Tap to start and tap the check mark to
   stop, or hold the mic and let go. The cross cancels and nothing goes anywhere.
2. The browser decodes the clip and turns it into 16 kHz mono 16-bit WAV (about 1.9 MB a minute after base64), then
   posts it as `voice_transcribe` with the `X-Upload: voice` header, which allows a larger body for that one action
   only.
3. While the owner talks, the browser also cuts the recording at pauses (`MIC_PART`: after 6 s, at a pause of 0.7 s,
   by 25 s at the latest) and posts each part as `voice_transcribe` with `part`, so after the check mark only the last
   few seconds are left. The bar shows what was heard so far. The parts are joined in order; if one fails, the whole
   clip goes instead. Parts keep the first part's language when the owner didn't pick one.
4. The service checks the WAV (`voice_input.pcm`) and turns it into text with the engine the owner picked, and the
   dashboard puts the text in the box at the cursor.

**Never stored.** A clip is only in memory on the Machine (for the OpenAI engine, also in a private file for the seconds
the call takes), and the log has only its length.

**The browser's own recognition** (`SpeechRecognition`) is used in one case only: on **Automatic**, without OpenAI,
while the Machine's own engine isn't ready yet (`voice_status`'s `use` is `browser`). The box then says "Your browser
writes this one down.". In Chrome it sends the audio to Google, so it's never used with **On this Machine** picked.
Where a browser doesn't have it (Firefox) the clip waits for the Machine instead.

## Engines

Settings, General, Voice input, **Turned into text** (`voice_input.ENGINES`), with one short line saying which one is in use
(`voice_status`'s `in_use`). Settings reads `voice_status` once each time General opens, then every 2 s while this
Machine's engine gets ready, for up to 30 s while OpenAI's answer is still out, and 30 s after a failed read. Nothing
else makes it read again.

- **Automatic** (the default): OpenAI when the Machine has OpenAI access that can transcribe, else this Machine.
  `voice_input.engine_for` decides. OpenAI access is checked at start and every 5 minutes (kept 10 minutes), so OpenAI
  connected later switches to it by itself, and a Machine with OpenAI never downloads the local model. When OpenAI
  refuses a clip (a ChatGPT plan without audio), the service stops offering it for an hour and uses this Machine.
- **On this Machine**: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 1.2.1 on CTranslate2,
  int8 on the CPU, in `machine/voice/voice_worker.py`. The service starts the worker on the first clip and stops it after 5 minutes
  without one, so its memory is free again. The package install runs at a lower priority (`nice -n 10`,
  below-normal priority on Windows); the worker runs at the normal priority, since the owner is waiting on it. Clips go through it one at a
  time. The language is the one picked in Settings, or detected among the app's languages. The worker
  decodes no media: it gets PCM, and an empty module stands in for faster-whisper's decoder (`av`, PyAV with
  FFmpeg in it), which isn't installed.
  With `voice_tiny` in config.json it is [the small model](#the-small-model) instead.
- **With OpenAI**: `gpt-4o-transcribe` through OpenClaw's own transcription, in `helpers/voice-openai-run.mjs`: a Node worker
  that loads OpenClaw once and stays up for 5 minutes, so a clip takes 1 to 3 s instead of the 8 s the
  `openclaw infer audio transcribe` CLI needs to start (still the fallback). A tap on the mic warms it up. Offered when
  `openclaw infer audio providers` says OpenAI is configured. That's an OpenAI API key, or the ChatGPT (Codex) sign-in:
  OpenClaw's docs say its batch transcription can use the ChatGPT OAuth profile "when the account permits it". OpenAI's
  own Sign in with ChatGPT docs only describe the Responses API, so a plan without audio gets a clear error and
  **Automatic** falls back to this Machine.

On Included AI, WhatsApp voice notes go through the control plane instead, whatever OpenClaw lists as configured
(`voice_notes.included`, flag `whatsapp_voice_included`, on by default). When it says not now (the month's voice share
or the minute's limit), nothing is downloaded or asked until its Retry-After, at most an hour. Dictation goes
to Azure only [after the owner agreed](#on-azure-through-the-control-plane).

WhatsApp voice notes (`machine/voice/voice_notes.py`) otherwise take the same `openclaw infer audio transcribe` CLI without `--model`, at
the same lower priority. OpenClaw names no cause when one
fails, so a clip that fails waits 5 minutes, then 30 minutes, 2 hours and 6 hours, while the others go on. A failure
costs it a try only when it is clearly its own: since its last one, at least 3 other clips went through, and 4 times as
many as failed. After 3 it stays "Sent audio". Through an outage or a flaky provider nothing is charged, and a note
still waiting after 3 days is set aside. Of the 200 calls a day, failed ones count only up to 40, so the day still
has room when an outage ends; all calls together stop at 400 a day.

### Without OpenClaw

With `openclaw_off` set, no `openclaw` command writes anything down. The first of these that is there does it:

1. A speech model the owner has with a key of their own: one listed on an address of their own (a name with `transcribe`,
   `whisper` or `voxtral-mini`), Azure's `gpt-transcribe`, or an OpenAI or Mistral key. One we never checked first gets a
   made-up clip (`machine/engine/clip.ogg`, spoken by a synthetic voice made from public domain recordings). Only when it
   writes that down does it get anything of the owner's (`hearing.learn`, kept in `engine-trials.json`).
2. On Included AI, for WhatsApp voice notes and voice messages to the bot: the control plane, as above.
3. This Machine's own engine, also for WhatsApp voice notes and voice messages to the bot. The engine program opens those
   (`the-machine-engine pcm`, `engine/src/sound.rs`: a decoder in safe Rust, in a process of its own, at most 10 minutes),
   and the speech model gets PCM as for dictation, in pieces of about 25 seconds cut at a quiet spot.

A ChatGPT plan has no speech-to-text outside ChatGPT, so there the Machine's own engine does it.

### The small model

`voice_tiny` (config.json, off by default) puts Telegram's [TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) (Apache 2.0) in place of
faster-whisper, for dictation, voice messages and Listen all day alike (`machine/voice/tiny.py`). It is part of our own engine's program
(`the-machine-engine hear`, engine/src/hear.rs), so there are no Python packages, and it runs in a process of its own that opens only its
model files, no connection and no port, and stops after 5 minutes without a clip.

- **What comes down**: 6 MB once, to tell the language and find the speech, and a pack of 32 to 39 MB the first time somebody speaks a
  language of it (`PACKS`: nine languages share four packs; Chinese, Japanese and Korean have one each). From Hugging Face at a pinned
  revision. Each file's size and SHA-256 are checked before anything opens it, and it is unpacked to 80 MB at most.
- **Cut at the pauses** (`pauses.py`, 0.4 s): it writes one language at a time, so each stretch goes on its own, in the language it is in. In
  one go, a sentence in another language is lost or garbled.
- **A language nobody spoke here before**: its pack comes down, and the clip waits for it as it does for faster-whisper. A few such words in
  a clip in another language are written in that other one this time.
- **faster-whisper goes on** until the small model is ready, where the engine's program is from before it could do this, and after three
  misses in a row until the service starts again. Its files are removed once the small model has written down 10 clips on this Machine; the
  virtualenv stays where voice labels need it.
- **Accuracy** isn't in Settings then: there is one model.

How it compares is in [evals/voice](../evals/voice/README.md).

### On Azure, through the control plane

On a hosted Machine whose control plane offers it (`cloud_voice.state`), Automatic and With OpenAI use Azure instead of this Machine when
there is no OpenAI access, whichever AI does the rest: `gpt-4o-transcribe`, through the control plane's `/ai/v1/voice`. The owner is asked once,
at the first tap on the mic (`cloud_voice.CONSENT`); **Keep it on this Machine** sets **On this Machine**, and picking that later in Settings
takes the agreement back. The control plane keeps the agreement and refuses without it. It takes 300 minutes a month; after that, and whenever Azure doesn't
answer within 15 seconds and a quarter of the clip's length, this Machine does it, also for the voice messages. Voice messages to the owner's Telegram bot and WhatsApp voice notes go the same way (`voice_notes.azure`).
Listen all day never does: other people are in it (`voice_transcribe`'s `away`).

### Without OpenClaw, on a key of your own

`voice_own` (config.json, off by default, taken without a restart) is for a self-hosted Machine. Voice input, voice messages to the Telegram bot
and WhatsApp voice notes then never go through OpenClaw. In this order (`machine/voice/own_voice.py`):

1. **Talk's own Azure resource** (`talk_gpt_live` with an address at `openai.azure.com` or `services.ai.azure.com`), with the same key file. The owner is asked once with
   the same question, and the yes is for that one resource, in `voice/azure-agreed.json` beside the database. `voice_own_model` names its
   deployment when that isn't `gpt-4o-transcribe`. There are no minutes. The yes and the choice
   **On this Machine** are looked at again before each piece goes; once either changes, this Machine does the whole clip.
2. **An OpenAI key of their own**: Talk's, when that goes to OpenAI. One in the owner's settings only counts once its sound is in `route.CHECKED`, and OpenAI's isn't yet. This is what **With OpenAI** picks.
3. **This Machine**: also while the owner hasn't answered, when they said no, and when the others don't answer. Settings says so when Azure didn't
   answer the last time. The small model does it, unless `voice_tiny` is `false`.

What Azure writes is checked as below. Its address is `/openai/deployments/<name>/audio/transcriptions?api-version=2025-04-01-preview`
([Microsoft's reference](https://learn.microsoft.com/en-us/azure/foundry/openai/reference-preview)). Microsoft also lists this model at `/openai/v1/audio/transcriptions`,
but there the resource answered `DeploymentNotFound` (2026-12-31).

An Azure resource of the owner's own is also used straight from here once they listed a sound model for it (`machine/engine/hearing.py`).
`gpt-4o-transcribe` is asked under its deployment there: the address for the other models doesn't know it.

Silence isn't sent: asked about 1 to 4 seconds without speech, as before someone presses Done, that model answered 7 of 8 times, with things
like "Yes", "123" or a word in Chinese (made-up silence, 2026-12-31). A piece in which
nothing stands out from the room (`pauses.still`) and the small model hears nothing either has no words. Neither says so alone: the small
model missed 112 of 131 single words cut out of a sentence, and soft speech in a noisy room doesn't stand out.

### Nothing left out

`gpt-4o-transcribe` now and then skips a whole sentence after a pause and gives no sign of it: in 1 of 60 made-up messages of three sentences
in one voice, and in 20 of the 52 hardest clips (several people after each other, longer messages). So with the small model ready
(`left_out.py`), it hears the same clip meanwhile, and where it heard a stretch that isn't in the text (18 letters or more), that stretch is asked
again, and only then are its own words used. That left 2 of those 52 with a gap of four words, for 0.1 to 1.3 s more on the middle clip. Without the
small model the clip goes cut at its pauses: nothing was left out of 135 clips then, but Dutch messages had 10.2% of the words wrong instead of 5.5%.

## Getting ready ahead of time

Nothing is added to the install, setup or the prebuilt images, so a new Machine sets up as fast as before. The local
engine is prepared ahead of time by `voice_warm_worker`, never during setup:

- only when the Machine will use it: **On this Machine** picked, or **Automatic** without OpenAI access;
- only once the Machine is live: its first full review finished;
- only when it has been quiet for 15 minutes (3 checks, 5 minutes apart, with no review or preparation running and a
  load average under half the cores), on a Standard server as on a desktop;
- only when the disk check passes (2 GB free); after a failure it waits 6 hours before trying again;
- at a lower priority (`nice -n 10`). A release that changes `pins/voice-requirements.txt` prepares the packages again the
  same way.

Packages from before `av` left the list (up to release-20261124-1126) are the exception: at the service's start
`drop_av` uninstalls it there, whichever engine is in use. That takes a second, downloads nothing and keeps voice
ready. If it fails, they are prepared again as above.

Settings shows "Getting ready (in the background)" while it runs. A tap on the mic never waits on it when there's
another way: OpenAI when available, else on **Automatic** the browser's own speech recognition where it has one. Only
with **On this Machine** picked (or a browser without speech recognition) does the clip wait, with "Getting voice
ready…" and the time left, estimated from the download's pace.

## Sizes and speed

What the local engine downloads, once:

| Step | Download | On disk |
|---|---|---|
| A virtualenv in `<data>/voice/env` with the packages in `pins/voice-requirements.txt` (wheels only, every one pinned by hash, the list complete and installed with `--no-deps`) | about 65 MB (Linux arm64), 90 MB (Linux x86-64), 37 MB (macOS arm64), 57 MB (Windows) | about 350 MB (Linux x86-64) |
| The model, from Hugging Face at a pinned revision, every file checked against its SHA-256 | small: 484 MB; base: 145 MB | the same |

That took 25 s on a desktop with a fast connection (packages 15 s, model 10 s); a small hosted server takes a few
minutes. The 2 GB disk check runs before anything downloads, and the dashboard says so if there isn't enough.

Settings, General, Voice input, **Accuracy** picks the model. The default is **small** on Machines with 6 GB of memory or more (desktops,
Bigger servers) and **base** below that (Standard servers have 4 GB and 2 cores; see [On a Standard server](#on-a-standard-server)).

Measured on a 4-core desktop CPU limited to 2 cores, under heavy load from other work (load average 10 to 27), int8:

| Model | 7 sentences in 7 languages (60 s of speech) | 34 s of Dutch | Peak memory | Quality |
|---|---|---|---|---|
| small (**More accurate**) | 0.5 to 1.5 × real time | 26 s (2 threads), 11 s (4 threads) | 640 MB | Good in all seven languages measured |
| base (**Faster**) | 0.4 × real time | 10 s | 350 MB | More words wrong, most of all in Dutch and Portuguese |

End to end through the service (worker already running, 4 threads, same load), the small model wrote a 10 s Dutch clip
in 10.6 s with the language detected, a 9 s English clip in 5.5 s, and 34 s of Dutch in 9.5 s. Each clip costs at least
one 30 s window of work, so short clips are relatively slower; detecting the language adds a little.

### Time from the check mark to the text

Measured on a desktop Machine (OpenAI through a ChatGPT sign-in, busy with other work), clip length to the
time the service took:

| | 9 s English | 10 s Dutch | 34 s Dutch |
|---|---|---|---|
| OpenAI before: the `openclaw infer` CLI, about 8 s of it starting up | 7.3 s | 7.4 s | 12.3 s |
| OpenAI now: the worker, warm | 2.5 s | 1.4 s | 2.5 s |
| On this Machine (small), worker loaded on the clip | 10.0 s | 6.1 s | 13.9 s |
| On this Machine (small), worker warm | 9.8 s | 7.7 s | 17.3 s |

With parts, only the tail is left after the check mark: 1.7 s for 6 s with OpenAI, about 7 s on this Machine (each
clip costs one 30 s window, so short tails don't get faster locally). The worker's first start, 3 to 7 s, happens
while the owner talks.

### On a Standard server

A Standard server (Hetzner CAX11 or CX23: 2 vCPU, 4 GB, 2 GB swap) was matched with a systemd scope limited to 2 CPUs
(`CPUQuota=200%`), 4 GB of memory and 2 GB of swap, on an x86 desktop that was busy with other work at the same time
(load average 10 to 17). Inside it ran an OpenClaw 2026.10.5 Gateway, a headless Chromium with one page and a stand-in
for the service's own 320 MB, about 1.5 GB of anonymous memory before any voice:

| | base | small |
|---|---|---|
| 10 s of Dutch | 4.2 s | 9.1 to 17.2 s |
| 9 s of English | 2.4 s | 6.1 to 9.5 s |
| 34 s of Dutch | 6.4 to 7.4 s | 17.1 to 26.2 s |
| 2 minutes, mixed languages | 57 to 96 s | 109 to 154 s |
| Worker's peak memory (short clip / 2 minutes) | 320 / 480 MB | 610 MB / 1.1 GB |
| Scope's peak memory | 2.4 GB | 2.4 to 3.3 GB |

There was no OOM kill with either model, but with small the 2-minute clip took longer than the recording and its 1.1
GB peak leaves little room next to a running review on a 4 GB server, so base is the default there. Its words are
right in English and mostly right in Dutch; an owner who wants small on a Standard server can still pick it.

With `nice -n 10`, a busy review thread sharing one core with a transcription kept about 80% of that core (81% and
80% in two runs); without it, about 40% (37% and 40%).

whisper.cpp (`pywhispercpp`, small q5_1) was tried too: slower and less steady on x86 CPUs at the same quality, so
faster-whisper it is.

## Voice labels (Listen all day)

An owner-only experiment, `listen_voice_labels` in config.json on top of `wear_listen_all_day`
([configuration](configuration.md)): Listen all day's transcripts say who said what, so the notes give each promise
to the person who made it. Everything runs on the Machine; no audio or voice data leaves it. The code is
`machine/voice/voice_labels.py` (the service's side) and `machine/voice/voice_labels_worker.py` (the model).

- **The owner's voice profile** comes only from their own Voice input clips: after a clip's text is back, the clip
  (3 s or longer) adds to the profile in the background, one at a time. The profile is one list of 256 numbers (the
  mean voice embedding, weighted by seconds, the last 10 minutes or so weighing most) in `<data>/voice/labels/you.json`,
  readable only by the Machine's user. It labels once it holds 20 s of speech. Settings, General, Voice input,
  **Your voice** shows it (only with the experiment on); **Delete** removes the file (`voice_forget`).
- **A chunk** (up to 30 s from the watch) is split before it is transcribed: speech is found with faster-whisper's
  Silero voice activity model, each 1.5 s of speech (0.75 s apart) gets a voice embedding, a window close enough to the
  profile is "You", and the rest are grouped by voice. A lone window between two of the same voice takes theirs; turns
  under 0.8 s join their neighbor. Each turn is then transcribed on its own (cut halfway through the pause before the
  next one), with the engine Voice input uses, so the text and its speaker always match. One voice throughout: one
  transcription, as before. Transcript lines read `[01:02] You: ...` and `[01:05] Speaker 2: ...`, and the notes prompt
  says what the labels mean (`meeting_writer._recorder`); the notes name a speaker from the meeting's guests or a name
  said out loud, as they do for any transcript.
- **Other people's voices** are kept only in the piece's memory while it comes in, so a person keeps their number
  through the piece, and go with it when it is finished or dropped. A new piece starts at Speaker 2 again.
- **The model** is WeSpeaker's ResNet34 (VoxCeleb, CC BY 4.0) as ONNX, 26.5 MB, from Hugging Face at a pinned
  revision and checked against its SHA-256 (`voice_labels.MODEL`). It runs in Voice input's virtualenv with the
  numpy and onnxruntime already there, so nothing new is installed; a Machine that transcribes with OpenAI gets that
  virtualenv ready first (with the smaller Whisper model). It downloads the first time a clip or chunk needs it.
- **Capped**: one chunk at a time, `nice -n 10`, 2 threads, and on Linux at most 2 GB of address space (it uses about
  1 GB of it and 150 MB of memory), so it can never push the Machine into swap. The worker stops after 5 minutes
  without work.

Measured on the [eval](../evals/voice-labels/README.md) (synthetic conversations from public read speech, held-out
speakers): 92.6% of turns get the right speaker and "You" is right on 92% of the turns it is given, at 925 CPU
seconds per hour of audio (about a quarter of one core while listening) and 150 MB of memory. Heard through a
different microphone than the profile was learned from, more of the owner's turns stay "Speaker n" (recall 69%) while
others are still rarely taken for the owner.

## Errors

The dashboard says what to do when:

- the microphone is blocked or missing, or the browser can't record;
- the Machine can't be reached: the clip is kept in the page, the offline bar shows, and the clip is sent when the
  Machine is back or on the bar's **Try now**;
- preparing fails: no `python3-venv`, no internet, not enough disk space, or a download that doesn't match its hash;
- nothing was heard.

At 2 minutes recording stops by itself and the clip is written down.
