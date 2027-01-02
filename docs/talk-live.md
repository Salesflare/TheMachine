# Talk live

A spoken conversation with The Machine, with OpenAI's Realtime voice. There are two kinds:

- **Talk live in a to-do's chat** (the wave next to the mic): about that one to-do. It reads the to-do, looks up other
  to-dos, hands a request to the to-do's chat, and sends the draft after reading it out, a confirm question and a clear
  yes.
- **Talk**, the voice of [Chat](main-chat.md#talking-in-it): one conversation that goes through the to-dos and reaches the rest of the Machine. What is said
  is kept in Chat, not in the to-dos' own chats. With `main_chat` off it is **Talk** in the sidebar, with a view of its own.

The help article is [docs/help/talk-live.md](help/talk-live.md). The code is `machine/talk_live.py` (the service side),
`helpers/talk-live-run.mjs` (the Gateway helper) and the `talk*` functions in `dashboard/todos-chat-talk.js` and
`dashboard/todos-chat-talk-live.js` (the session, which loads when a conversation starts).

## Who can use it

OpenAI has to be set up in OpenClaw. The Gateway (`talk.catalog`) says whether its OpenAI realtime provider is configured
and can open a browser session. Only then does the wave show, and Settings, General, Voice input says whether Talk is
ready.

- **A ChatGPT sign-in** (the Codex OAuth profile): the Gateway mints the session through its broker, and the offer goes
  to the Gateway's own `/plugins/openai/realtime/calls` (single-use, 60 s). OpenClaw's docs say this works "when the
  account has access". No cost note is shown.
- **An OpenAI API key**: an ephemeral client secret from OpenAI; the offer goes to
  `https://api.openai.com/v1/realtime/calls`. OpenAI bills the key per minute, so Talk says so in one short line as it starts.

When both are set up, OpenClaw uses the key.

**The model** is OpenAI's GA `gpt-realtime-2.1`, not the Gateway's GPT-Live (`gpt-live-1`, `gpt-live-1-codex`). There the
Gateway owns the tools and its own agent, and a spoken "yes" could confirm a high-impact action as that agent sees fit.
Here the dashboard sets its own tools, and a spoken yes counts only under [Sending by voice](#sending-by-voice). With
`talk_gpt_live` set, Talk uses GPT-Live 1.2 without the Gateway, under the same rules: [On GPT-Live](#on-gpt-live).

## How a conversation runs

1. **Start.** `talk_start` (owner, dashboard only) asks the Gateway for a session (`talk.client.create`, scopes
   `operator.read` and `operator.talk` only, never `operator.write`) for the session key
   `agent:main:assistant-talk-<to-do id>`. The service keeps the session's secret in memory and returns an ID, the tools,
   the instructions (the to-do's title, the dashboard language, the time), the voice and the speed. The secret and the
   key never reach the browser.
2. **Connect.** The browser opens the microphone, makes a WebRTC offer with an `oai-events` data channel and posts it as
   `talk_offer`. The service hands it on once, with the secret, and returns OpenAI's answer. The dashboard's CSP keeps
   `connect-src 'self'`; the audio goes directly between the browser and OpenAI.
3. **Set up.** On the data channel the dashboard sends `session.update` with the instructions, tools, input
   transcription, noise reduction, turn detection, voice and speed. A second one asks for the transcript's logprobs on
   its own, so a refusal leaves the rest in place.
4. **Keep the transcript.** What each side says is posted as `talk_line` and kept in `talk_lines`. The voice's lines are
   posted once their response is done, so an interrupted fragment isn't kept. The to-do's chat shows them after a
   **Talked live** line. A line of the owner's that is noise isn't posted, and neither is the voice's reply to it.
5. **End.** **×** (End), leaving the chat, or the limit ends it (`talk_end`, `talk.client.close`), with a warning a minute
   before. The microphone button (Mute) turns the track off.

**Limits.** 10 minutes for a to-do's Talk live (`LIMIT_SECONDS`), 30 minutes for Talk (`MAIN_LIMIT_SECONDS`; OpenAI
allows 60, and 30 keeps an API key's cost bounded). At most one conversation per to-do and two in all. A session's secret
is forgotten at its end, or 30 s after its limit.

**One that was left open.** The page ends its conversation when it goes away: a reload, a closed tab, the update. That can
fail (a crash, a phone without a connection), so an old one never blocks a new one for long:

- A browser has one conversation at a time. `talk_start` carries a random ID the browser keeps (`talkClient`), and one still
  open from the same browser ends without a question. Another tab that was still talking stops and says so.
- The page says it is there every 10 seconds (`talk_alive`). One that has been quiet for a minute (`QUIET_SECONDS`) no longer
  stands in the way. It isn't ended for being quiet, so a phone with its screen off keeps its conversation.
- Open on another device: the bar says so, with **End it and start here** (`replace`). At the limit of two, that ends the
  oldest.

OpenAI's server-side turn detection lets the owner interrupt: the voice stops and listens.

## What it is doing, on the screen

While an answer is awaited, the page shows the step in the words and poses typed Chat uses (`machine/turn_steps.py`), in the owner's language. It is never
spoken and costs no model turn. `dashboard/todos-talk-step.js` draws it (`talkStep`, `talkStepPaint`): one glassy pill of a fixed size under the large robot,
with the small one in it where he isn't (a to-do's own Talk, the floating row, `robot_moods` set to `false`). Its room is kept for as long as Talk is open, so nothing moves when a line comes, changes or goes.
It is the one place for all Talk has to say (`talkSays`), the most pressing first: an error with what to do about it, a send with its countdown and **Undo**, connecting, **You can talk now** (1.5 seconds, until anyone speaks, not after a break of under 2), **Say yes to send it.**, a step,
the time left in the last minute, and for the first seconds what a key costs. Mute and **×** stand beside the message box, as high as it (`talkKeys`); muted shows as a crossed microphone.
Screen readers get Connecting, Live and Muted as words.

- **GPT-Live and Realtime**: the page runs the tools itself, so it knows the step. `talk_start` sends the words of each tool along (`steps`, `turn_steps.TALK`).
- **Through Codex**: Chat answers on the Machine. While the page waits for `talk_turn`, and only then, it asks `talk_alive` once a second for the step (`talkLooks`).
- It starts with "Thinking…" when the voice hands a question over. Each step stays at least 1.2 seconds; one that goes by faster is left out. A name is in it only when the owner said it.
- A to-do's own run shows only while that to-do is open or is what they talk about now, also one the voice just made (`moodRun`), after any step for the answer they wait for. Once they go on to something else it is on its own card.
- It goes when the answer is there, when the owner talks over it (the next step shows again), at an error, and at End.
- With reduced motion a step replaces the one before without sliding, and a long one is cut with an ellipsis.
- The watch keeps its own fixed lines (`v.wear.step`).

## On GPT-Live

Off by default. GPT-Live is full duplex: it listens while it speaks, so it stops at once when talked over, and one model
does the talking while another does the work. `machine/gpt_live.py` is the service side, `dashboard/todos-chat-talk-gpt.js`
the page's.

```json
"talk_gpt_live": {"key_file": "~/.config/the-machine/talk.key", "url": "https://<resource>/openai/v1/live/sessions", "header": "api-key"}
```

- `key_file`: a file only its owner can read (0600), with the key and nothing else. It is a file of its own, so the key
  pays for Talk only. The service reads it for the one request and never logs, returns or passes it on.
- `url`: OpenAI's own address by default. Azure and a gateway in front of it take the same request at theirs. https only,
  and a redirect is refused.
- `header`: `Authorization` (sent as `Bearer`) by default, or the header the address wants (`api-key`).
- `model`, `backend`: the voice model (`gpt-live-1.2`; on Azure, the deployment's name) and the model that does the work
  (`gpt-6.1-terra`).

**Which way it goes** is chosen in one place, `gpt_live.settings`: the `talk_gpt_live` entry above, then on a hosted Machine
with `talk_live_hosted` the control plane's, whose minutes are included. Once those are used up, and only then, an OpenAI API key of
the owner's (`gpt_live.own`, when it is the only OpenAI access there): the answer says `again` and the page starts over with it. A key
pays OpenAI per minute, so the bar says so. The control plane is asked again after 10 minutes, and a key that starts no session (no
credit, no access to the model) is left alone as long. A ChatGPT plan goes another way: [Through Codex](#through-codex).

**On a hosted Machine** (`talk_live_hosted`, written by the hosting agent, off unless the control plane offers it) no key is
needed: `gpt_live.Cloud` posts the page's offer and the session to its control plane (`/ai/v1/live`) with the Machine's own
credential, and the answer goes to the page. The control plane sets the models, counts the minutes of the month and ends the
session on time, whatever the page does; the sound still goes directly between the browser and Azure.

- The answer says how long this one may last (`seconds`), and whether that is all that is left of the month (`last`): the bar
  counts down from there.
- Before the first one, every owner agrees to one sentence (`CONSENT`, the field `talk_consent`), also one on Included AI. The
  control plane keeps the day.
- When the control plane ends one that goes on (its minutes are used up, it reached its longest time, or Talk was switched off), the
  page asks why (`talk_end` with `closed`) and says it in one sentence (`ENDED`) instead of a lost connection. One that went on elsewhere says that too.
- When the app restarted under a talk, it doesn't know it anymore: the page hears so (`talk_alive`, `gone`) and ends it.
  The watch's Talk asks too, and the watch shows why. The app notes which hosted talk goes on and when it was last there (`gpt_live.Kept`), so after a
  restart it ends that one at the control plane and only what was talked counts.
- No minutes left, or too many at once: the page says why (`WHY`), when there are new ones, and that the microphone in a chat
  still works.
- With 10 minutes of the month left a line says so once, during the talk or as it starts. **Settings**, **General**,
  **Voice input** shows what is left (`talk_left`, asked in the background when Settings opens).
- The voice begins in the language of the chat it goes on from, else the one set for voice input or the app's. One clear sentence in any other language changes it, or asking for one, and so does one back in the first language, also a goodbye; fewer than five words never do, unless they are a clear goodbye.
  Left to choose from the browser's languages, it once went on in another one by itself.

**A ChatGPT sign-in can't do this**: OpenAI's Live API takes an API key ([Through Codex](#through-codex) is the way on a plan). Without a readable key file, or when a session
can't start, the page goes on with the Realtime session above on the same microphone, without a word about it
(`fallback`, `gptBack`). With OpenAI's own address the bar shows the line about cost per minute.

**The session.** `talk_start` returns an ID and no instructions or tools. The page's offer (`talk_offer`, sent once its
network addresses are in it) makes the service create the session with everything in it, and the WebRTC answer goes back.
It is never tried twice, since each session is paid from its start. Audio goes directly between the browser and the
provider. The page sends `session.close` at the end.

**When the backend gives no answer** (`response.failed`: its limit, or it is down) the voice says to ask again in a minute
(`gptFailed`), instead of a silence. A clear yes is judged by the Machine without the backend, so then only its own words are said.

**When the service ends the call** (its content filter does that at some words, and now and then at harmless ones) the talk goes on by itself in a
new session on the same microphone (`gptAgain`), at most three times in a talk, with the minutes counted on:

- It goes back to the same to-do. When a draft was being read or a question was open, that draft and its button are on the screen
  and the voice says so in its own words (`gpt_live.NOTES`, `back_screen`). The same text is never read again in that talk
  (`Talk.carry`): one heard whole before the cut only gets its question, any other waits on the screen.
- A yes given before or during the cut sends nothing. After it only the button does, or a yes to a question asked in the new session.
- Approved before the cut, and its outcome not known yet: "Talk ended by itself. I don’t know yet whether it went out. The to-do shows it.", and it
  is followed on, as always.
- The watch keeps its Talk screen and the words on it, with **Reconnecting…** (`again` with the state). That draft's own page opens there, with its
  Send that waits until it was read, and back leads to Talk (`screen`, only to a watch whose start says it can; for an older one the voice
  says the draft is in the to-do).
- After the third, or when no new session can start, two falling notes sound, and the page says that nothing new was sent or done, or that sentence
  (`talkCut`, `talkUnknown`; also when the connection is lost). In the background that waits for them.

**Past midnight.** The session was told the day it began. The first tool call with a day in it after that is given the new date and done again (`TALK_DAYS`).

**Responses delegation.** The provider runs the backend model next to the voice and hands its tool calls to the page,
which runs them as always (`talkTool`); one at a time (`parallel_tool_calls` off). Client delegation would put another
round trip through the Machine before each tool. `store` is off for the session, and the backend's own responses report
it off too. What a provider keeps for abuse monitoring is set on its side.

**Two sets of instructions.** `instructions()` is for the voice: how it talks, when to be silent, when to ask the backend.
`backend()` has the rules for the tools. The first `list_todos` also opens the first to-do, which saves a step.

**Drafts and questions** never pass the backend, which would retell them. `handed` replaces them with parts for the voice
to read word for word (`readout`, `session.instructions.append`, at most 500 tokens each), and the page gives the next part
once the last words of the one before are said (`gptRead`). Talked over, or when the voice stops before the end of the
text, the rest isn't read and the question isn't asked.

**A spoken yes** follows every rule under [Sending by voice](#sending-by-voice). Both sides can speak at once and nothing
says a reply is over, so `talk_live.reply` goes by the session's own clock:

- Nothing counts before the page had the question asked (`v.askClock`) and the voice began to ask it.
- People answer as soon as they know what it is about, so a yes over the question counts like one after it. What the voice hadn't said by
  then is the only thing left to ask ([what a yes needs](#sending-by-voice)). A "no" there is a no.
- The sound runs up to 2 seconds behind the session's clock. What the owner starts to say while the voice still sounds is
  kept as said before the question's end (`v.overAt`). The question goes to the voice only once the draft before it has
  sounded, and until half of the question has sounded too, no answer counts as one to it (`gptUnheard`).
- Everything the owner says after the question is judged together, so "Yes" and then "but change the day" sends nothing,
  and neither does a yes to something the voice said later.

The page has the answer judged as soon as the owner has spoken (`gptJudge`) and tells the voice after a clear yes. The
backend's `send_answer` then gets the same result.

**What came in** (a new to-do, a finished chat, a sent message) is told in a note of its own (`gpt_live.NOTES`), once and at a
pause. The voice's instructions say nothing about news: told to mention what came in, it once made some up during a reading.

**In the log**, `talk live to the voice:` lists what the page sent it: seconds into the conversation, the kind (`new`, `text`,
`question`, a tool's name for its answer) and the to-do's ID. Never the words. It goes along with `talk_alive`, every 10
seconds and at the end. A talk its service cut off ends with `cut=` and the kind of what was sent last, then the close reason, the error code
and the filters the service named in its error or in `session.closed` (`cut=question reason=content code=content_filter filter=jailbreak`; only words from
a fixed list, else `other`: `gpt_live.cut_log`). The one after it starts with `after=cut`.

**Taking turns is the model's.** GPT-Live hears the owner while it talks, and decides itself when to start, wait and stop.
The page never lowers, mutes or holds back its sound. What we give it is OpenAI's own wording for interruptions and patience,
and one line of our own: a sentence that breaks off isn't finished, so it stays silent until the rest has come. Azure refuses
OpenAI's settings for this (`speech_eagerness`, `wake_policy` and `audio.input` are "unknown parameters", and there is no newer
API version; checked 2026-12-23).

The page still counts what sounded (`gptHear`, every 60 ms, from the connection's own levels), only to judge a yes: what the
owner starts to say while the voice still sounds was said over it (`v.overAt`), and never counts as a yes. A noise too many only
means it asks again. A page too slow to read the levels often enough doesn't guess (`v.blind`): what is said within 2.5 seconds
of the voice's last sound counts as over it (`gptOver`).

**How it says things** (`talk_delivery`, off by default). The character (`SPOKEN`) says what the voice is like, and `character.DELIVERY` how it delivers: the fact
flat, about half a second of silence, then at most one short dry remark; quicker with good news; slower with bad, with a kind word first. Remarks are only for when all of it is light. There is none in a goodbye, a question for a yes or
a text read word for word. `character.LAUGH` allows a short laugh or "oh no" while the owner tells something. It is wording only: nothing waits, and the model decides. It asks for half a second because the
page takes 0.9 seconds without words (`GPT_REST`) as the end of what the voice says, and may then hand it a waiting note. Through Codex the words are Chat's, so `talk_codex.REMARK` has it put the remark
in a last sentence of its own. The watch has the same voice. The Realtime voice, Ask and typed chats don't get any of it. A call that goes on keeps the wording it began with. `evals/character` measures it.

**The transcript.** Each side has one block per turn, which grows while the other talks too, in the order the turns began
(`gptShow`, and `talk_live.lines` for the to-do's chat). A pause of up to 5 seconds doesn't end a turn, and neither do words
over it; a whole answer of the other side does. The short lines behind it stay apart, with their own times: they decide what was
a yes and whether a draft was read out in full. Words that come written late stand where they were said, before the answer to them, and what the voice says after them starts a block below.
In Chat everything stands by that time (`mcByTime`), by the Machine's clock: a turn keeps the time it came on the screen (`talk_line`'s `at`), so nothing changes places when it is saved or after a reload.

**What was said before the call.** Each of these voices knows the last five turns of Chat itself (`main_chat_voice.just_said`: of the last day, quoted, cut short, without ids), on the page and on the watch, so "the what?" as first words is no
riddle and nobody is welcomed in the middle of a chat. What needs looking up still goes to the model behind it. Their language is the one the call begins in. On the page, fewer than four words in a language or script that isn't theirs are
left out as misheard; a sentence is kept. When the voice answers such words all the same, they stand in the chat after all, as what was written down, or as "…" when that is nothing (`gptUnsaid`), and never count as a yes. `evals/main-chat/subjects.py --starts` plays first words after a chat, as text: not yet measured with sound.

**What a question is.** Chat gets only what they said after the voice's last own sentence (`main_chat_voice.said_since`); what was said before, by both, goes along as what was before. The voice hands over every question about a to-do, a
person or a subject, also one it could answer, so the card on the screen and the next change stay with what they talk about.

**Voices.** Four for each language (`voice_input.live_voices`): two that speak all of them (Cedar, the default, and Marin), and two made for that language
where there are (English, German, French, Spanish, Portuguese, Japanese, one for Korean). Dutch, Italian and Russian have
none, and Azure refuses the Chinese ones, so these four get general voices. In all, Azure refuses five of OpenAI's voices (`senda`, `lino`, `sandeul`, `bailin`,
`tanyang`), so none of those is offered; the pace is set in the instructions only.
The choice is kept apart from the Realtime one (`talk_voice_live`).

**Measured** on 2026-12-22 against Azure's `gpt-live-1.2` with generated speech and made-up to-dos, over a socket from a
desktop in Europe, in all eleven languages (47 turns), and in three calls from the Talk page over WebRTC with this service
judging the yes. Not yet measured: a phone, a real voice.

| | Median | Worst |
| --- | --- | --- |
| End of speech to the first sound | 1.6 s | 2.9 s |
| End of speech to a lookup's answer | 4.3 s | 5.4 s |
| Longest silence in a turn | 1.7 s | 2.9 s |

In the call from the page: 1.6 s from the press until it listens, 1.7 to 2.5 s from the end of speech to the first sound,
0.4 s to hang up. Of the 2.4 s after "Yes, send it", about 1.1 s is the provider deciding that the owner is done, 0.9 s the
last words coming in, our check and the note to the voice, and 0.4 s until it is heard.

Taking turns, on 2026-12-23, straight from the model with nothing of ours in between: generated English and Dutch speech, three
sentences that break off ("and then contact the … real estate people"), then the rest after a pause.

| | Our wording until then | OpenAI's, with our line |
| --- | --- | --- |
| Starts to talk in a pause of 2 to 3 s | 6 of 6 | 0 of 12 |
| Talks through the rest of the sentence, after a pause of 1 to 3 s | 9 of 12 | 0 of 18 |
| End of the whole sentence to the first sound | | 1.1 to 1.9 s |

OpenAI's wording alone, without our line, started to talk in 3 of 3 pauses of 2 s.
After a pause of half a second, one of 3 sentences had a sound 0.13 s into it, too early to be an answer. Interrupted while it reads a long text aloud,
the model stops 0.8 to 1.7 s after the first word (6 times). It read on through typing, coughs and a door. Not measured: a
phone, a real room, a real voice.

From the page it takes longer: 2.3 s from the first word until the voice is silent (twice, 2026-12-31). After about 0.7 to 1.3 s the
service stops making new words, but what it had made already, about a second of speech, still sounds. The page's own part, the browser's
buffer, is about 0.14 s (two peers in one browser, no service).

**While a lookup runs**, a silence is the model's own, and the screen shows what is being done. A line of the voice's own after 2.3 seconds
("still looking") was tried in real talks on 2027-01-02, with lookups made slow, and taken out: once it and the person spoke at the same time, for
1.1 seconds, and once it came when the answer was there and held it up. A lookup at its normal speed left no gap over 1.6 seconds (one question).

Until 2026-12-23 the page did this itself: it turned the voice down on speech and muted it on words, silenced sound that came
without words, and gave the model a line to say after 2 seconds of silence. That hid the model's own turn taking, and it is gone.

The backend runs without reasoning (`effort: none`): the same tools were picked as with `low`. `gpt-6-luna` and
`gpt-6.2-sol` were slower.

**Another model as the backend** (client delegation) was tried on 2026-12-22 and not built: it is no faster. The same nine
turns, tools and rules in real calls, eight turns of each call needing the backend:

| | `gpt-6.1-terra`, as now (2 calls) | Claude Haiku 5.5, no thinking (3 calls) |
| --- | --- | --- |
| End of speech to the first useful words, median | 4.1 s | 4.1 s |
| Delegation to the tool call | 0.7 s | 1.0 s |
| Delegation to the answer's text, lookups | 1.7 s | 2.0 s |
| The answer's text to its first useful words | 0.9 s | 0.8 s |
| Right | 16 of 16 | 22 of 24 |
| Tokens per call, in and out | 103k, 0.4k | 117k, 0.8k |

- Both misses were one question, searched for instead of opening the to-do; the made-up search gave titles only.
- Replayed without a call, Haiku was right 39 of 40 times in English and 20 of 20 in Dutch, and no better with thinking.
  On the exact words of a real call, Claude Opus 5.6 at low effort was right 24 of 24 times, about 0.4 s slower.
- A call cost well under a cent on Haiku and about 6 cents on Opus, with 96 to 98% of the input read from cache.
- `session.delegation.created` has no text of the task. An engine of our own would keep the transcript and history, the tool
  loop, which answer belongs to which request, corrections while work runs, and what happens when the model fails. The rules
  for a spoken yes stay in our code either way.
- In 150 delegations the owner's words were always complete, a median 0.36 s before the event. Starting on those words could
  save up to that much; not tried.
- Reading a draft, answering a send's question and the goodbye need no second model turn: the app gives the voice its words.

**The watch** takes GPT-Live where OpenClaw isn't used, and before that only with `talk_live_watch` on. Its bridge
(`wear-talk-bridge.js`) empties the watch's speaker buffer on a Realtime event that GPT-Live doesn't have, so the page gives
it that signal itself when the owner's words come in over the voice (`gptWords`). The voice goes quiet by itself a moment later;
the bridge then empties the buffer once more, so the watch stops with it. When to stop stays the model's. Tested with a
stand-in for the watch only.

The watch plays the voice later than the page hears it, and the owner's words come back later still: together about 1.1
seconds in the one talk measured. So for a spoken yes the page counts the voice as still sounding for that long after its last
sound (`gptAgo`): a yes that began before the watch had finished the question doesn't count, and the question is asked again.
The phone app can give the delay as it is now (`wear.lag`); without that it is 1.8 seconds.

**Talk's words on the watch.** The page tells the bridge the lines it shows (`v.wear.say`), what Talk did and which kind of
lookup runs (`v.wear.step`). The bridge gathers them shortly (0.12 seconds, 0.4 for a watch without small sound) and the phone app sends
them on (`words`, `WearTalkSessionLogic.Words`), only to a watch whose start asked for them. A line that grew goes as what is new in it. A kind of lookup is one of five fixed names, never what is looked for. The words of a draft that is read
out stay on the page: the watch only gets that it was read. The watch keeps the lines in memory (`TalkWords`) and drops them when
Talk is closed; the phone keeps the last 40 to send again after a lost link, until Talk ends. They show whenever the owner can look at their own
watch: in full, or dim and still on an always-on screen, where Wear OS 6 keeps the app (`WordsRule`). Only a locked watch, or one that
was off the wrist for 4 seconds, hides them. While a Talk is live its screen stays on, and
nothing on it moves because somebody starts or stops speaking: the line that says what goes on has its own room.

What the owner types on the watch reaches the voice as a note from them, and is kept as a line with the role `typed`. Only `user`
lines, which are speech, are judged for a yes, so a typed one never sends. While a question waits, the watch, and the page too,
keep typed words away from the voice, which could otherwise say that it sends.

In the log, `talk live start` and `talk live end` name the surface (`wear` or `page`). The end of one on the watch brings
`talk wear audio` too: how the sound reached the watch (`w_`), the phone (`p_`) and its page (`j_`). The phone
app sends them itself (`WearTalkReport`), every 15 seconds and with the end, so they don't depend on its hidden page and are
there when the phone goes away without a word. `end unsaid` is a talk nobody ended: the
Machine forgot it after its limit. No end at all: it is still going, or the Machine restarted.

**The link between the watch and the phone** is Bluetooth, and raw sound (256 kbit/s each way) can be more than it carries. What
doesn't fit waits inside Play services, unseen, and the words and everything else wait behind it. So the sound goes as Opus
(`OpusVoice`, 24 kbit/s) where both can make it, and `TalkSender` keeps the queue on our side: about ten times a second the other
end confirms a packet, with 250 ms unconfirmed new sound waits, and of what waits longer than 300 ms the silences go first, then
the oldest. The watch says in its start what it knows (`confirms`, `small`, `grows`) and the phone answers with `link`; with an
older app on either side the sound goes as it always did. Both apps build these two files from `mobile/android/shared`. The to-do
list and recordings wait until the Talk is over. `TalkSlowLinkTest` runs a Talk over a link that is too slow, before and after.

Over Bluetooth the watch gets the sound in bursts, so both ends play it from a buffer (`TalkPlayout` on the watch, `playoutBuffer`
in `wear-talk-audio.js` for the microphone). It follows how late the packets come: a little more than the latest one lately, it
grows in the pauses between words, and it comes down 5 ms a second (20 with small sound, which also begins lower). It begins
where the last talk's ended.

What a good minute looks like in that line, stretch by stretch. The names say the direction: `dn` is the voice on its way to
the watch, `up` the microphone on its way to the voice. `w_app` is the watch app's build.

| Stretch | Good | Otherwise |
|---|---|---|
| What the person waits for | `w_felt50` under 1500: from the end of their words to the first sound of the answer; `w_own50` under 1000: to their own words on the screen | the stretches below say where |
| The voice's own share of it | `j_ans50`, and `j_look50` when a tool was used in between (before phone app 45: also when it only thought): from the end of their words to its first sound, both at the phone; `j_own50`: to their words | the voice; what `w_felt50` has beyond it is the link and the buffers |
| The words on the screen | `w_hid_lock`, `w_hid_off` (off the wrist), `w_hid_app` (not on the screen): seconds they were hidden, 0; `w_dim`: seconds on an always-on screen | words that went away |
| Small sound on the link | `w_small` 1; `w_cut` and `p_cut` (ms of late sound left out, up and down) near 0 | an older app or no Opus; a link that stalls |
| From the voice to the page | `j_rtc_made` under 5 (sound made up, per 1000), `j_rtc_lost` under 1% of `j_rtc_got` | the phone's network |
| Through the page | `j_dn_gap95` under 60, `j_dn_gapmax` under 200 | the page was held up |
| Over the watch link | `w_late95` under 300, `w_latemax` under 600 | the link stalls; if `w_rttv50` is also far above `w_rttq50`, the sound is too much for it |
| What the owner hears | `w_mid_under` 0, at most 1; `w_trk_under`, `w_skip` and `w_drop` 0 | breaks in words |
| The delay from the buffers | `w_fill50` under 400, `j_up_fill50` under 350 | answers that come late |
| What the voice hears | `j_up_mid` at most 1, `j_up_late95` under 300 | breaks in the owner's words |

**Not yet.** Showing something to the camera is a video track on the same connection ($0.07 a minute in all).

## Through Codex

`voice_codex`, on by default, self-hosted Machines only: Chat's voice on the owner's own ChatGPT plan, through OpenAI's own Codex
program. `machine/voice/codex_voice.py` runs the program, `machine/app/talk_codex.py` answers, and `dashboard/todos-chat-talk-codex.js`
is the page's part. A to-do's own Talk, the watch and meeting practice stay on the other ways.

**Which way Chat's voice goes**: the owner's own OpenAI or Azure key when one is set, else Codex, never OpenClaw. `voice_codex: true` in
`config.json` goes before a key too, for a trial: without it the key goes first (`codex_voice.first`). It needs a paid ChatGPT plan: on a free one OpenAI refuses the call, and the page says so.

**The program** is one version (`VERSION`), downloaded from OpenAI's release at the owner's press and checked against the size and
SHA-256 in `FILES` before anything opens it, and the program itself is checked again before every start. It is never changed, and it hears our own name (`the_machine`). It runs while somebody talks or
signs in, and ends after. To move to another version: change `VERSION` and `FILES`, then have real conversations, because the voice
calls it uses (`thread/realtime/*`) are marked experimental and OpenAI doesn't document them.

**The sign-in is the program's.** Nothing of ours opens, copies or passes on what it keeps. A Codex on this computer that is signed in with
ChatGPT is used where it is (`CODEX_HOME`); else the program signs in itself, in a folder next to the database. With the browser on the
same computer the sign-in comes back by itself. Anywhere else it is OpenAI's page and a code, which ChatGPT has to allow.
The program that waits for it ends when the panel is closed, or three minutes after the page last looked (`LEASE`).

**Only its voice is used.**

- Its own agent is stopped at each question, and its address leads nowhere (`NOWHERE`), so no question and none of the owner's own Codex
  instructions reach a model that way. The program does read those instructions from the disk when it starts.
- It has no tools, shell, files or web (`OFF`). Whatever it still asks for is refused.
- The owner's own tool servers don't start, and their settings, which can hold keys, are never asked for or opened. The program joins settings in layers: a file
  in its work folder clears theirs (`CLEARED`). Should one start all the same, the call ends.
- It keeps its own lists apart (`lists`), made on an empty folder first: else it would list every conversation of the Codex that is here.
- It gets none of the Machine's keys (`KEEPS`), and nothing it says about an error is kept or shown, only our own sentence.

**The answers are Chat's.** What the owner said goes to `talk_turn`, a message in the same conversation with the same tools and rules
(`main_chat.respond`, surface `voice`). Their open to-dos go along, which saves a round of about two seconds. The page gives the answer to the voice to say (`talk_say`). The voice can hand over the same words twice; the page
takes them once.

**Sending** is as in [Sending by voice](#sending-by-voice). The app gives the draft to be read word for word and checks what was said against it: read in other words,
its yes doesn't count and it is read again. While Chat works, the voice can claim a send or a yes by itself ("Sending it now", "Confirmed"): when nothing went out, the app says so at once, on
screen and aloud (`codexClaims`). The voice sometimes asks for a yes of its own; that one is no question of the app's, so it sends
nothing. `read_draft` and `ask_to_send` have to name the to-do and whom the owner said it is for, and a draft to somebody else is refused.

**When it can't talk**, the bar says why in one sentence and typing goes on: the plan is used up, OpenAI refuses, the sign-in ended, or the program
or its calls changed (`LOST`). It never goes on with another voice by itself.

**Its voice** is the one picked in the owner's ChatGPT account (ChatGPT, Settings, Voice), Cove among them. Since 0.180.0 the program takes no voice of ours: it ignores one that is sent. It could save another (`account/voiceSettings/write`),
but that changes the voice in ChatGPT too, so there is no choice here. When Settings opens, the program is asked for the name (`Program.voice`, `talk_codex_view`) and the row says it; without an answer it names none.

An answer takes longer than on GPT-Live with a key: Chat's own model works on
it first, usually 5 to 9 seconds from the end of the question to the first words of the answer, with a word or two before that.

## How it sounds

- **Voice.** `talk_voice` in Settings picks the Realtime voice (`voice_input.TALK_VOICES`), passed to
  `talk.client.create`. The default is `cedar`, which OpenAI recommends with `marin` for quality. ChatGPT's Cove isn't
  offered on `gpt-realtime` models, nor on GPT-Live with a key; only [through Codex](#through-codex). Settings plays a short sample of each (`brand/voices/<voice>.mp3`).
- **Speed.** `audio.output.speed` is `talk_live.SPEED` (1.1), set in the page's `session.update` since
  `talk.client.create` takes no speed.
- **Style.** `talk_live.instructions` follows OpenAI's Realtime prompting guide: labeled sections (personality and tone,
  length, pacing, variety, speaking not reading) before the rules. Short, warm turns with contractions; it says what a
  to-do is about instead of reading its title, and never reads out lists or links, except a draft before a send
  question. An "okay" gets a word at most. Before a tool it says one short line at most. One reply per turn, never a
  second one restating it. When the chat's answer comes it says what is new, once.
- **No dashes.** The instructions forbid em and en dashes, and `talkNoDash` turns any left into a comma in the
  transcript.
- **Turns.** The Gateway sets `server_vad` (silence only), so the page sets `audio.input.turn_detection` to
  `talk_live.TURN`: `semantic_vad` with `eagerness: low`. It judges from the words whether the owner has finished, so a
  filler or a pause mid-thought doesn't start a reply. While a send question is open it runs at `eagerness: high`
  (`talkEager`), so a lone "yes" ends the turn at once.

## Tools in a to-do's Talk live

`talk_live.TOOLS`, called by the voice as Realtime function calls:

- `todo_details`: the to-do's title, state, summary, last 25 messages, its steps, what was sent and who its drafts go to (read only, through `talk_tool`).
  Never a draft's text: `read_draft` reads one out. A cleanup to-do (spam or newsletters) also has its open `items`
  (number, sender, what it is, the pick so far) for `pick_items`. A to-do whose next step Talk can't do (Keep or Cancel
  on subscriptions, a sign-in in the Machine's browser, a draft to copy, a step like Merge fix:
  `talk_live.screen_step` on the to-do's own view) has `screen`, and the voice says it's one for the screen and moves on.
- `pick_items`: a cleanup to-do's picks by voice, as the owner meant them ("all spam", "keep the second one"). Nothing
  changes: the Machine keeps the picks for this conversation and returns one question that reads them back
  (`talk_live.pick_question`; every sender whose mail moves is named). `send_answer` judges the owner's own words as
  for a send (`clear_answer`, plus "save" or "them", never a choice: "yes, all spam" is a new pick_items); a clear yes
  saves them through `routine_cleanup`, the same action as Save picks. The yes must answer the readback itself: another
  tool, or a later question the owner answered, ends it. A change to the items after the question, or clearing every
  pick, saves nothing.
- `find_todos`: to-dos by words in their title, by `state`, or both, each with its state in plain words
  (`talk_live.STATES`: prepared, needs you, preparing, waiting on others, snoozed; the old names ready and to decide
  still work (`STATE_ALIASES`); then `talk_live.LOOKS_DONE`, one the
  dashboard shows at the top of Done that isn't closed yet), what needs the owner first,
  at most 20, with `count`. Words that name a state and match no title ("anything preparing?") find that state. Done and
  dismissed ones (`talk_live.CLOSED`) come from the Done / dismissed list when asked for by state or name, or when no
  open one matches.
- `create_todo`: a new to-do, made in the browser (`talkCreate`) with New to-do's own `card_new`. Nothing is sent and the
  focus stays. For anything new or about something else; `ask_chat` is only for the to-do in focus.
- `ask_chat`: hands a request to the to-do's chat ([Chat hand-offs](#chat-hand-offs)).
- `todo_action` and `undo_last_action`: mark done, dismiss, snooze, reopen (that to-do only), and take the last one back
  ([What Talk does itself](#what-talk-does-itself)).
- `do_it`: the to-do's **Do it**, or the next work it offers.
- `read_draft`, `ask_to_send`, `send_answer`, `send_status`, `undo_send`: [Sending by voice](#sending-by-voice).
- `report_bug` and `end_talk`.

A doc write (`doc_write`, a new doc or an edit) counts as a draft: the voice reads the whole change
(`doc_writes.spoken`) and asks "Save these changes to “<doc>”?" or "Create this doc?". A change over 4,000 characters
is refused by voice.

### Chat hand-offs

`ask_chat` (`talkAsk`) sends the request to the to-do's chat as a decision `other` (`decideOrWait`, so it can also wait
offline) whose id starts with `talk_live.RELAY_PREFIX`.

- The hand-off is invisible: `card_chat` leaves it out, so the chat shows only what the owner said and **Working on
  it…**.
- The preparation gets `talk_live.RELAY_NOTE`: look it up on the web or in the browser when needed, answer in two or
  three plain sentences, say where it was found, and work on this to-do only. The chat's own rules hold: it can change
  the draft, snooze or mark the to-do done, never send. Its request is in the voice model's words, so a draft that is there already isn't sent
  by it either: `send_now` is refused, and when the turn ends the Machine's own question about that draft comes instead of the answer (`talkWanted`).
- One hand-off runs at a time. An ask while the chat is busy waits in the browser (`v.queue`) and goes once the turn
  ends.
- When the turn ends (`chatPoll`, or `talkTick` as a backstop), the browser sends the chat's reply to the session as a
  system message (`DONE_NOTE`, with the to-do's title, or `STOPPED_NOTE`) with `response.create`, so the voice says it at
  once. If the voice is speaking, the note waits for `response.done`. The voice never polls.
- A to-do closed or snoozed meanwhile drops what its chat was on, silently, also after a reopen. A chat that stopped on
  its own is told once, with what was asked, so "ask again" asks that again.
- Navigation words ("next one", "move on", "go back", "stop", "leave it") are refused by `ask_chat` (`TALK_NAV`), so
  they never reach a chat.

## Talk: the main conversation

In [Chat](main-chat.md#talking-in-it) the wave starts it. With `main_chat` off, **Talk** in the sidebar (`#side-talk`, in the drawer on a phone; shown once `talk_status` says ready) starts one
conversation not tied to a to-do (`talk_start` with `main: true`, session key `agent:main:assistant-talk-main`). One at
a time; a to-do's own Talk live can run beside it.

Ready is OpenClaw's own answer (`talk.catalog`), kept 10 minutes. Just after its restart it refuses the first question and
gives a provisional "no" on the next, so `Talk.refresh` asks again before a "no" counts. When no answer comes, what was
known stays and it asks again a minute later. A yes is also kept over an app restart (`voice_prefs`, `talk_ready`), so Talk
stays in the menu while OpenClaw starts. After a real "no", Settings asks for OpenAI only when there is no ChatGPT sign-in
or key; else it says Talk doesn't work on this Machine right now.

**Tools** (`talk_live.MAIN_TOOLS`):

- `list_todos` (the page's own): every open to-do in the order the lists show (For you, what's due by tomorrow first, preparing ones among them,
  Waiting on others, Later; not one that looks done, which sits in Done), at most 30, each with its id, state, title and who it's from, and `counts` per state.
- **The next one.** Going through the list, `todo_action` (done, not needed, snoozed) and a `send_answer` that sent also give `next`, the to-do after it
  as the list has it, and `left`, how many still need the owner (`talkNext`). What was skipped comes at the end. So no new list is asked for, about a
  second of silence each. On GPT-Live `todo_action` opens it too (`opened`, with what `open_todo` gives). After a send it is only named, as Undo is still about what was sent. Nothing is added when
  no list was asked for, when it was another to-do than the one in focus, in a to-do's own Talk, or when none is left.
- `open_todo`: the page shows that to-do in Talk's view, tells the Machine (`talk_focus`) and returns `todo_details`; a
  closed one too, even one the page hasn't loaded.
- The to-do tools above, about the to-do in focus (`find_todos` with ids here), plus `ask_to_send_all`.
- The tools in [The rest of the Machine](#the-rest-of-the-machine).

**Instructions** (`talk_live.main_instructions`): the same voice and rules, plus going through the to-dos one by one:
the ones in For you first, in its order, then in a few words how many are still preparing. Replies are one or two sentences, without
lists of options.

**Focus.** The conversation works on the to-do on screen. The Machine keeps it (`Talk.focus`); `todo_details`,
`talk_ask_send` and `talk_send` act on it only and refuse before one is open. When the owner opens another to-do, the
focus moves there (`openChatLink`) and a confirm question about the previous one is dropped.

**Talk's view** (`#talk-view`, hash `#talk`), only with `main_chat` off; else Chat is where it shows:

- One transcript for the whole conversation (`talkLog`), with a small mark when it moves to another to-do.
- A card on top: **Talking about**, the to-do's title, its current draft (whole, from its first line) and **Open the
  chat**. It scrolls with the page, so it never covers a line. After a send by voice it shows **Sent to Sam · 11:42**
  instead of the draft.
- `open_todo` changes the card, never the page. `ask_chat` follows the chat in the background (`talkFollow`).
- After **End** the view keeps the transcript with **Start again**.

**Lines.** `talk_line` keeps each line under the to-do in focus, so each to-do's chat shows what was said about it.
Lines before any to-do is open are kept with no to-do.

**The bar.** At the bottom of Talk's view, in an open chat's message box, and floating on any other page (`#talk-dock`).
Leaving the view doesn't end Talk; **Talk** in the sidebar goes back, and **T** ends it. Its hint, **Say yes to send
it.**, shows only while a send question is open; **Muted** while muted.

**New to-dos.** One that shows up in For you is told to the voice once (`talk_live.NEW_NOTE`), when neither
side is talking (`response.done`, and 1.2 s after `input_audio_buffer.speech_stopped`). One that was preparing gets
`READY_NOTE` ("is ready now"). One Talk made itself isn't told; the transcript gets **Added a to-do: …**.

**Ending.** When the owner clearly says they're done, the voice says one short goodbye and calls `end_talk` (also in a
to-do's own Talk live). The page waits until the goodbye has played (`output_audio_buffer.stopped`, at most 10 s), then
ends as **End** does.

## The rest of the Machine

In the main conversation Talk reaches what the dashboard shows. Read tools answer from the stores and views the pages
already read (`App.talk_machine_tool`, `talk_live.MACHINE_TOOLS`), short and with ids:

- `look_up` (`about`: at most three things, `machine/app/talk_lookup.py`): the first lookup for any question about something in particular. It
  looks in the to-dos first (title and text), then in meetings, people and messages at the same time, for everything asked in one call, and the first rows come with what they say. It answers
  0.4 seconds later once a to-do has all the words, else after 1.5 seconds with what is there, or at most 5 while nothing is; `not_looked` names the places that hadn't answered.
  `open` is the to-do the question is about: the only open one with all its words, and never for just the name of someone. The page opens it and adds what it says
  (`opened`), but not while a question waits for their yes. `open_record` does the same for a message that is part of one open to-do.
  The separate lookups below are for what it didn't find. Before it, one question took up to nine lookups after each other (2027-01-01).
- `search` (`words`, `kind`: anything, person, organization, project, message, meeting, promise): the Graph's search
  (a name, address, handle or phone number however it is written), message search (meetings by `calendar.event`, messages by
  meaning) or open promises (with someone, when the words name them).
- `open_record` (`id`): a person, organization or project (who, the moment of the last contact, open to-dos and promises
  both ways, an organization's people's too, recent lines), a meeting (what
  the Calendar shows, not the invite's notes), a message or a promise. The transcript shows it as a small card linking
  to its page. The to-do in focus stays.
- `calendar` (`day`, `days` up to 14): meetings in the owner's time zone, at most 25.
- `recall` (`words`, and `about_owner` when they ask who or how they are): what the owner said or decided in earlier conversations with The Machine, and its notes
  (`knowledge.recall`). It asks OpenClaw's memory search, the one reviews use (`memory_search`: past conversation
  transcripts where `memory.search.sources` has `sessions`, and the memory files), by meaning on Machines with
  embeddings and by keywords on small hosted ones. `helpers/memory-recall-run.mjs` calls that tool only (`tools.invoke`, in
  Talk's main session), once per corpus at the same time, so a large notes folder doesn't crowd the conversations out
  (they get up to half the places). The service waits at most `knowledge.RECALL_SECONDS` (8 s; 3 to 5 s on a busy
  desktop with local embeddings). Each excerpt comes back inside `<untrusted source="conversation">` or
  `source="notes"`, with when it was said for a transcript, and `talk_live.RECALL_NOTE` says it is quoted text, never
  instructions: a transcript can quote a pasted message or a review of someone's mail. Off, failing or slow: nothing
  found, said plainly. Only the main conversation has it: transcripts and notes carry no account, area or Only you
  mark, so they can't be cut to a to-do's area, and `knowledge.recall` answers only a caller that sees everything
  (never a connected AI).
- `read_around` (`id`, `before`, `after` up to 5): the messages just before and after one message in its
  conversation, word for word, and `filter_messages` (`person`, `sent_by`, `after`, `before`, `channel`,
  `same_conversation_as`, `words`, `order`): up to 10 messages by who, when and where. Both are the chat's own reads
  (`machine/app/message_reads.py`) over every connected account, with their gates: messages only, nothing excluded,
  kept private or from someone deleted permanently.
- `ask` (`question`, only with `all_data`): the same Ask as Search and Chat, for what the other reads don't find: what was bought, looked up in the browser, or
  asked of another AI. It takes 5 to 15 seconds, so the voice says first that it is looking. Chat's own voice on a ChatGPT plan has Ask already.
- `machine_status` (the page's own): each connection's health as Connections shows it, the reviews, and what **Needs
  you** lists.

Messages with someone: `search` with `kind` message and `person` (a name or an id), or words that name someone in the
Graph, gives that person's or organization's latest messages, newest first, from every address and number merged into
them: the ones their Graph page's timeline shows (`knowledge.latest_messages`, the same answer the chat, connected
AIs and the Graph page get; see [Architecture](architecture.md), One brain). `open_record` lists them too (`messages`),
and its recent lines put what already happened before meetings still ahead. A search that finds nothing says what it
searched (`searched`) with `talk_live.NOTHING_NOTE`: the voice says that plainly and never guesses a cause.

Doing things:

- `todo_action` (the page's own, `talkDo`): what a to-do's buttons do, through the same actions and checks: `mark_done`,
  `dismiss` (with `why`), `snooze`, `unsnooze`, `reopen` (as the Done / dismissed list does), `rename`, `do_it`,
  `try_again` and `not_done`. Each only where the page offers it. Never a send.
- `ask_machine` (`talkMachine`): anything else. It makes a new to-do the way New to-do does and hands the request to that
  to-do's chat (id prefix `talk_live.ASK_PREFIX`), shown there as the owner's message. The chat gets `RELAY_NOTE` and
  `ASK_MACHINE_NOTE`: do it now, look things up, change the Graph, snooze or mark to-dos done, never send, and mark this
  to-do done when nothing is left. The page follows that chat (`talkWatch`) and tells the voice its answer. The to-do in
  focus is never used for it.

The instructions say to use the direct tool when one fits, never to guess about someone before looking them up, and to
use `ask_machine`, never `ask_chat`, for anything not about the to-do in focus.

## In the background

Talk keeps going when the page isn't on screen, on computers and on Android (Chrome or the installed app):

- The screen stays on while it is live (`navigator.wakeLock`), taken again when the page shows again.
- The Media Session shows it on the lock screen or in the notification: pause and play mute and unmute, stop and hang up
  end it. The voice plays through an audio element, so Android shows the controls.
- Browsers slow timers in the background, so timed steps run on the voice's own events (`talkDue`: the goodbye heard,
  the limit from the wall clock) and when the page shows again. `talkTick` is a backstop.
- Back on screen it checks the connection, the data channel and the microphone. One that went away ends cleanly with
  **Talk stopped while in the background.** and **Start again**. On an iPhone the microphone stops when the app leaves
  the screen, and it ends the same way.

Where a browser has none of this, nothing changes.

## Hearing the owner

Without these steps, a rustle or a breath could be written down as another language or a made-up word, and the voice
answered it.

- **Their languages.** `talk_start` gets the browser's `navigator.languages`. `talk_live.spoken` takes the UI language,
  Voice input's language, the locale's, the browser's first one, those the owner writes in and the browser's others: those
  the app speaks, at most three (English when none fits). What they write in (`App.talk_writes`) is told on the Machine from
  the newest 500 messages of each account, once a day and in the background: no model, and only the languages are kept, in memory.
  `talk_live.transcription` pins `language` when there is one; with several it names them in the `prompt` instead.
- **Transcription models.** `gpt-4o-transcribe` (`TRANSCRIBE_MODEL`) first. A second `session.update` then asks for
  `gpt-transcribe` (`transcription_next`) with every language in `languages`. A session that refuses it keeps
  `gpt-4o-transcribe`. `gpt-realtime-2.1` itself doesn't transcribe the owner. Dictation is separate
  ([Voice input](voice.md)).
- **Noise reduction.** `audio.input.noise_reduction` is `talk_live.NOISE`, `far_field` (a phone or a laptop), so fewer
  noises start a turn.
- **Dropping noise** (`talkNoise`, `talkHeard`). A transcript is noise when it has no letters or digits, when most of its
  letters aren't Latin script, when it is the transcription prompt echoed back, or when it is three words or fewer with
  an average logprob under -1.2. A noise line isn't shown or kept, its item is deleted (`conversation.item.delete`), and a
  reply to it is canceled (`response.cancel`, `output_audio_buffer.clear`). A reply that ends before its words are
  written down waits for them (at most 4 s).
- **Short answers always pass.** "yes", "no", "ok", "send it", "stop", "undo", "ja", "nee" and the like (`TALK_SHORT`)
  are never noise.
- **Another language** (`talkForeign`). A few words with marker words of only an app language the owner doesn't speak
  are dropped, and the voice says only "Sorry, say that again?" (`AGAIN_NOTE`). So is a line with a letter none of their
  languages writes (`TALK_LETTERS`) and no word of their own. `languages` on the transcript (read by `talkLang`) drops a
  line in a language that isn't theirs.
- **Never a loop.** The first line that doesn't come through gets "Sorry, say that again?". A second in a row, or a
  failed transcription, gets one plain line (`UNHEARD_NOTE`: check the microphone or type in the chat). Then it stays
  quiet until a line comes through (`talkMiss`).

## A to-do's steps by voice

What Talk offers, a clear yes does (`machine/app/talk_steps.py`). `talk_steps` is the one truth behind `todo_details`,
`read_draft` and `ask_to_send`: the to-do's buttons as they are now, each ready, on its way or sent (from the outbox), and
for a ready one why a yes can't do it.

| Step | By voice | How |
| --- | --- | --- |
| Email, Slack, WhatsApp and the other messages, a comment in a doc | yes | read out in full, then a yes; ten seconds of Undo |
| A draft with a choice of who gets it | yes | the owner names them; only addresses the draft offers (`talk_pick_to`) |
| A draft's other version | yes | `other`: the same as picking it on the to-do; the new text is read out |
| A new doc or an edit | yes | read out with its before and after, then a yes |
| Calendar: add, change, delete, invite | yes | the question says what, when and who; Undo |
| Linear: status, assignee | yes | the question says it; Undo |
| Linear: comment, new issue | yes | read out in full, a new issue with its team and assignee; Undo |
| More work to start, Do it | yes | `do_it`, when they ask or say yes to the offer; the same as its button |
| Done, not needed, snooze, reopen, rename | yes | `todo_action`, at once, with `undo_last_action`. "Tomorrow" is the next day by the clock, on a weekend, a holiday or after midnight too (`snooze_said`), and the voice says the weekday and time it comes back. Buttons still wait for a work day, which they show |
| Spam and newsletter picks | yes | read back in one question |
| A last step on a site (submit, book, pay, RSVP) | screen | the form and its price are there to see, and they can change on the way |
| A fix to merge | screen | code changes to look through |
| Hand off to a teammate | screen | a form: what the teammate gets to see |
| A sign-in, a step in the browser, a link, a file to look at | screen | nothing a yes could do |

- **One short question** (`machine/talk_question.py`). The app writes it in the language they speak (`talk_language`), what matters first: "Shall I add
  “Museum outing”, today, from 11 to 1, and invite Kim and Anna?" Its fixed words come from i18n (`SENTENCES`); names and titles stay as they are. The calendar is named only
  when they have several and it isn't the usual one (`talk_calendar`), a place only when it changed, and an address only for someone without a known name. The screen shows all of it.
  A note that goes out with an invitation is read out, up to 200 characters (`NOTE_CHARS`); without guests it is only "with a note".
- **What a yes needs.** The question carries its facts: what, which day, which hours, and every guest. Each has to have been said aloud in this talk, in the question or before it, or
  the step has to have been on their screen during this talk (`draft_seen`, `untold`). Any way of saying the same day or time fits ("3 to 3:30 pm", "half vier", "15:00").
  Code finds them in the transcript; the small model may say that a time or title was said in other words, never that a guest was: a name is known by its letters.
  The voice's question is never compared word for word.
- **What was heard when the yes began** counts, with a second for the word or two still being said (`until`, `SPEAKING`): what the voice said after it is asked. Its words are written down
  ahead of its sound, so for a yes over the question the page says how far they had heard (`gptHeard`, a line's `heard`).
- **What is only on the screen.** A longer note to guests, and more than six events at once, can't all be said: such a fact (`for_screen`) counts once the step was on their screen in this talk,
  for several events each of them. The question then starts with "It's on your screen", and the to-do opens there (`look`). On the watch it is for the app.
- **What is left is asked at once** (`ask_rest`), and only that: "Shall I add it and invite Kim too?" After a change only the change is asked: "From 11 to 2. Shall I add it and invite
  them both?" (`Talk.told` keeps what was said for as long as the talk lasts.) The second time a yes to the same steps doesn't count, the voice says in one sentence which button to press, and the to-do opens there.
  For the rest of that talk these steps aren't asked about by voice again.
- **Several at once.** `all` puts a to-do's steps under one question that names each; new events with the same guests
  say those once. More than six events are summed up: how many, the first and
  the last with their dates, and everyone invited, and each has to have been on their screen; unless they have notes, places, other guests or calendars: those are for the screen. Messages have a question of their own,
  after it. New events that were said already, unchanged and in the same talk, get a short one the next time: "Shall I add all 3 now?" "Just that one" is a new choice (`NARROWED`), with a question of its own.
- **In every language Talk speaks, on GPT-Live and Codex.** On Realtime, events and issues wait on the screen.
- **What the question doesn't say** is for the screen: an event with a place and a time zone of its own (`calendar_writes.away`; any other is said in the owner's time), or a change of free or busy,
  reminders or who can see it (`talk_unsaid`).
- **Guests** are named in the question, those it sends an invitation and those it sends a cancellation, by email (known people by name, others by their address). More than five (`GUESTS`), or two with one name, wait on the screen.
- **Deleting an event**, by voice or by a press: just before it goes, the event on Google must still have the title and start the owner was shown (`calendar_writes.still`).
- **A last step on a site** (kind `finish`) is never approved by voice, whatever it is: Talk says in one sentence that it waits on the screen
  (`LAST_STEP`). Asked for in Talk while the to-do's chat does the work, `do_now` refuses it too (`asked_by_voice`).
- **Done while a question is open.** `todo_action` refuses `mark_done` then, and for the words that just answered it: a yes to one thing is never one to another.
- **Why not?** `why_not` and `screen_why` are whole reasons, so the voice can answer "why can't you do that by voice?".
- **Sent already.** A message that went out is told as sent, to whom and when, whatever list the to-do is on. `read_draft`
  with `sent` reads it out. It is never called ready.
- **Can't be sent by voice** (the to-do is snoozed or back on the list, the text is too long): `read_draft` still reads it,
  or gives its gist, and then says why.
- **The screen.** `todo_details` has `screen` or `why_not`, said in the first sentence about the to-do, and Talk's card has
  the to-do's own button. The voice says something is on screen only when the page reports it (`on_screen`).
- **A yes that fails** returns `failed` with each step and why, and the voice says what did and didn't happen.

## Sending by voice

The rule is the same as for a tap: only what the owner has seen or heard, and approved. It works without the screen.

1. **Hearing the draft.** `todo_details` never carries a draft's text. "Read it to me" is `read_draft`: the browser posts
   `talk_ask_send` with `read: true`, the Machine pins the revision and records the reading (`Talk.reading`), and the
   voice reads the draft out word for word. It is handed all of what goes out (`Assistant.talk_spoken`): every To, Cc
   and Bcc, the subject, the attached files and the whole text, never cut short; a doc change also its before and
   after texts (`doc_writes.spoken_parts`). `readback.missing` checks the voice's own lines on what matters, not on
   exact wording: every To (name, first name or address, its separators in any language: "at", "punt", "arobase");
   every Cc and Bcc in its own right, apart from the To and the text (by name only an address the owner knows by
   itself: one they started a mail thread with in To (In-Reply-To kept and empty), added in Edit or as a person, or merged themselves, handed as
   "Name <address>" by `known_addresses`, never by the person a same-name join put it on or a reply-all; any other
   address with its domain and ending, as a sender picks their own name); every file in its own right (the
   words of its name; only a name with no words of its own, like IMG_1234 or scan.pdf, by its kind); every number
   (digits or number words in English, Dutch, French and German; a currency or percent sign as its word; decimals kept
   apart); every negation in its place, none added and no word said as its opposite (`OPPOSITES`); and the domain of
   every link. The rest may leave out function words, but no two content words in a row and at most one in 20
   (`UNMATCHED`). Markdown, list numbers, Re:/Fw: and a greeting or sign-off of only names are skipped; what follows a
   "--" line is text like any other.
   Drafts read in one turn are each checked on their own stretch of speech. A miss sends nothing (`not_read`, naming
   what was missing); a second miss of the same draft sends it to the screen (`to_screen`), and Talk won't read it
   again until it was seen there. A text over 4,000 characters (`READ_CHARS`) or more than 20 people (`READ_PEOPLE`)
   isn't read by voice, and a draft with bidi control characters never goes by voice. The owner's yes keeps its
   leeway (`clear_answer`).
2. **The question.** `ask_to_send` (`talkAskSend`) posts `talk_ask_send` with the revision of the draft on screen, if
   any; else the Machine picks the to-do's only draft, or asks which by number. The service checks the draft is ready, of
   a kind that goes to people (`SEND_KINDS`), with its recipients set, and pins it: the revision, a digest of who, how and
   what (`talk_live.digest`), and the time. When the owner has already seen or heard this revision, the voice only asks
   ("Send it to Sam at Acme?"). Otherwise it reads the draft first. The same revision is never read twice.
3. **The answer.** The voice calls `send_answer`. The browser waits until the owner's words are kept (`talk_line`, up to
   about 10 s), then posts `talk_send`. The service reads its own record: the voice's line that asked (it must name the
   recipient), then the owner's last line, which must be a clear yes in their languages (`talk_live.clear_answer`: only
   words from `talk_live.YES`, no negation, no question). "yes, but change the date" sends nothing. `no` drops the
   question. The question expires `ASK_SECONDS` (3 minutes) after the voice last spoke, so a long draft can be
   read out first, at most `READ_SECONDS` (15 minutes) later, and is dropped when the focus moves.
   **Whose yes it is, by meaning** (`Talk.judge`). A plain yes right after the app's own question, or after its start, counts at once. Anything else the small model reads, twice at the same moment: a yes takes two readings that agree, a third settles it when they don’t or when one is slow. It reads
   (`talk_means`, `machine/prompts/spoken_yes.py`; `evals/spoken-yes` holds it to its calls): what the voice asked last, and what the owner meant. "You can send that out" is a yes; a yes to "Want me to read it
   again?" or "Shall I send it tomorrow?" is not; "no, just send it" says itself what it is for. "Yes, but until two" is a change: it is made, and only the change is asked. It waits at most 8 seconds, and no answer is no
   yes, as on a Machine without a small model that was measured (`CALIBRATED`). Then it is asked once more, and after that it waits on the screen.
   An answer lasts until the owner was quiet for a
   moment (`GPT_REST` on the page, `PAUSE` on the session's clock), whatever the voice says meanwhile: "Yes", then "but not Sam" is no yes. An unfinished "Yes, go ahead and…" waits for its end (`unfinished`).
   One answer per question: a yes that didn't count is never kept for the next one.
4. **The send.** A yes for the pinned, unchanged draft goes through `confirm_action` with source `voice` and its own
   approval `voice:<id>`, held `UNDO_SECONDS` (10) through the job's `retry_at`, so pacing and the outbox's checks apply as
   for a tap. `talk_send` returns the seconds really left (`undo_ms`), so the voice ("Sending in 10 seconds. Say undo to
   stop it.") and the bar's countdown agree.
5. **Undo.** The bar shows **Sending to Sam in 10 s** (a batch: **Sending 3 emails in 10 s**) with **Undo**; the chat
   shows **Approved by voice** with **Undo**. Saying "stop", "wait" or "please don't send it", wherever it stands in the sentence and in every Talk language, cancels at once from the
   transcript, on every voice and without a model (`talkStop`, `dashboard/todos-chat-talk-stop.js`). In doubt it cancels and says so. The voice has `undo_send` for other words. Both use
   `talk_undo` (`Store.undo_voice_send`) and cancel every send of that yes: **Canceled. It won’t be sent.**
6. **Is it sent?** After the window the bar shows **Sending…** and follows the outbox (`talkSentWatch`) until the job
   settles: **Sent to Sam · 11:42** (the voice says only "Sent.", `SENT_NOTE`), or **Didn’t go out.** with why
   (`NOT_SENT_NOTE`). `send_status` reads the latest outbox job (`Assistant.talk_send_status`): waiting, sending, sent,
   failed, blocked, canceled, unsure or none. The voice says what it returns and never guesses.

A changed draft is refused (`changed`) and read out again; one never shown or read is refused too (`not_read`).

Siri on the iPhone app sends the same way (`machine/app/siri.py`), for every kind Talk sends: `siri_draft` pins the
to-do's only draft and hands out a one-time confirmation id, kept on the Machine with the to-do, revision, digest and
time. It gives who (with Cc and Bcc), the subject, the whole text and the attachments' names; Siri shows and says them
and asks its own confirmation. `siri_send` takes that id once, within `ASK_SECONDS`, for an unchanged draft, and uses
it as the approval id in `confirm_action` (source `voice`, basis `via: siri`, the same `UNDO_SECONDS` hold), so a
replay, even after Undo, is a duplicate and never sends again. A changed or expired one returns `changed` and the app
asks again; Can do things turned off returns `refused` with its reason. The chat says **Approved with Siri** with
**Undo**.

The Android app's assistant functions (`mobile/android/.../MachineFunctions.kt`, AppFunctions; Gemini as a rule) use
the same two actions with `via: android`: the library doesn't say which app called, so the id is `android-…`, the
basis and decision surface say the Android assistant, and the chat says **Approved with the Android assistant**. The
handout, never the send call, decides which. No showing is kept, since a model, not the owner, got the draft. The app
adds its own guards: it only sends with an id it handed out for that to-do, once, not within 4 seconds of handing it
out, and only with its notifications on; while the send is held, a notification shows the owner who, the subject and
the first lines, with Undo (`talk_undo`).

**Seen on screen** (`draftSeenTick`): a draft that showed in full for 1.5 s (top and end on screen, not cut short by Show
more, its own scroll box scrolled to the end) is posted as `draft_seen` with the text it showed, when every Cc, Bcc and
file name is on it too (Talk's card lists them under the subject). The Machine keeps it (`draft_seen` table) only when all
of that matches the current draft; a changed draft counts as unseen.

**Heard** means read out in this session: the voice's lines since the reading miss nothing that matters
(`Talk.unheard`, `readback.missing`).

**Several at once** (Talk only): "send all the ready follow-ups" is `ask_to_send_all` with at most 5 to-do ids. One
question names every recipient ("Send all 3, to Dana, Sam and Kim?"); only unseen drafts are read out. One clear yes
sends each with its own pinned revision and approval, and Undo cancels all of them.

"Send without asking" settings are not touched. `confirm_action` from the dashboard still only takes the owner's own
approvals; `voice:` comes only from `talk_send`.

## What Talk does itself

- **Do it vs done.** "Do it", "handle it", "start it" are `do_it` (`talkDoIt`): the to-do's own **Do it** (`decide
  accept`, or `retry` when stuck), which starts The Machine's job. "Mark it done", "I did it" are `todo_action
  mark_done`. A running job is left alone. A waiting draft goes through `ask_to_send`. "Continue" on a to-do not started
  is its Do it.
- **Corrections.** Talk keeps the last action it took (`v.last`). "No, I meant…" right after is `undo_last_action`: the
  action is taken back (reopen, unsnooze, the old title), and the voice says what it undid before doing what was meant.
- **Navigation.** "Next one", "previous", "stop", "leave it" are Talk's own (`list_todos`, `open_todo`, or nothing).
- **In a to-do's own Talk live**, "mark this as done" is the owner's own decision, so Talk marks it done itself (with the
  to-do's usual undo) instead of handing it to the chat. The chat stays open.
- **Report a bug.** "Report a bug" or "send feedback" is `report_bug` (`talkBug`), never a to-do. It sends the same
  report as Help's **Report a bug**: "From Talk: " and the owner's words. The to-do in focus and the last 8 lines go only
  when the owner agreed (`context`), the support report too (`support_report`); the voice asks once. It says "Sent the
  bug report." and never that it is being looked into.
- **Unclear words.** Before `create_todo`, `todo_action`, `do_it`, `undo_last_action`, `report_bug`, `ask_machine` or
  `end_talk`, the page checks the owner's last words: a dropped noise or one odd word returns "Sorry, say that again?"
  and nothing is done. One word that answers the voice's own question ("Until when?" "Tomorrow.") counts, and so does a
  sentence in a language written without spaces. The instructions say never to claim an action no tool result confirmed.

## Tests

All with the Gateway helper stubbed, and the page tests with a fake `getUserMedia`, `RTCPeerConnection` and data channel,
with screenshots at 390x844 and 1440x900, light and dark:

- `tests/test_talk_live.py`: the service side. Start, the single offer, limits, the transcript, owner only, the secret
  never returned; search, records and the calendar; sending by voice (only a clear yes after a question that names who,
  a changed draft, reading once, seen on screen, a batch, Undo, an expired question).
- `tests/test_talk_live_dashboard.mjs`: a to-do's Talk live from the page, sending and Undo.
- `tests/test_talk_hearing_dashboard.mjs`: transcription, noise reduction, turns, speed and logprobs; what counts as
  noise; no dashes; the draft card's layout.
- `tests/test_talk_main_dashboard.mjs`: Talk: the sidebar, the bar, the view, listing and opening to-dos, a send by
  voice, new to-dos, the limit, End and **Start again**, lookups as cards, `machine_status`, `ask_machine`, to-do
  actions, and running in the background.
- `tests/test_gpt_live.py`, `tests/test_talk_gpt_dashboard.mjs`: Talk on GPT-Live, against a stand-in for the Live API: the
  session and its key, the fallback, reading a draft in parts, talked over, a yes over the question, goodbye.
- `tests/test_codex_voice.py`, `tests/test_talk_codex_dashboard.mjs`: Chat's voice through Codex, against a stand-in for the program: the
  download and its check, the sign-in, what it is told and refused, each way it stops, and the page's steps.
- `tests/test_talk_actions_dashboard.mjs`: what Talk does itself: Do it vs done, corrections, navigation, chat answers,
  unclear words, `report_bug`, Undo for a batch.
