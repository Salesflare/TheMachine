import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium} = await import('./browser.mjs');

// End-to-end Chromium test of the Wear OS phone bridge (mobile/android/app/src/main/assets/wear-talk-bridge.js)
// driving the real dashboard Talk session (dashboard/todos-chat-talk*.js):
// - Never opens the phone's microphone (getUserMedia is not called).
// - Sidebar Talk: list_todos, open_todo -> watch receives title, do_it, recall, report_bug, ask_to_send + send_answer
//   -> watch receives Undo countdown -> watch Undo tap cancels via talk_undo, mute, speech_started emits clear for
//   instant barge-in, draft_seen stays off, goodbye ends cleanly.
// - Per-to-do Talk: starts with suggestion_id, hits 10-minute limit and notifies watch.
// - WebAudio PCM16 loopback: measures real watch -> AudioContext -> MediaStream -> AudioContext -> watch latency.
// - Open on a computer: busy, then "End it and start here" (replace); release ends the Machine's side.
// - Jittery packet arrivals play through the playout buffer without gaps or clicks.
const dashboard = await dashboardPage();
const bridgeSource = await readFile(new URL('../mobile/android/app/src/main/assets/wear-talk-bridge.js', import.meta.url), 'utf8');
// Injected ahead of the bridge, and served at the page's own address for its AudioWorklet (WearTalkHost does both)
const audioSource = await readFile(new URL('../mobile/android/app/src/main/assets/wear-talk-audio.js', import.meta.url), 'utf8');
const now = new Date().toISOString();
const A = 'a1a1a1a1a1a1a1a1', B = 'b2b2b2b2b2b2b2b2';
const DRAFT = {kind: 'email', label: 'Reply', to: ['dana@example.com'], to_name: 'Dana', from: 'me@example.com',
  subject: 'Re: Thursday', body: 'Hi Dana, Thursday works. See you then.', revision: 'r1', account_id: 'mail'};

let cards = [];
const reset = () => {
  cards = [
    {id: A, title: 'Reply to Dana about Thursday', body: 'Dana asked about Thursday.', status: 'prepared', scope: 'personal', created_at: now, event_ids: [1], next_actions: [DRAFT]},
    {id: B, title: 'Book the train tickets', body: 'Two seats to Paris.', status: 'pending', scope: 'personal', created_at: now, event_ids: [2]},
  ];
};
const statusPayload = () => ({
  talk_ready: true,
  hours: {days: [1, 2, 3, 4, 5], start: '08:00', end: '23:00', morning: '09:00', timezone: 'Europe/Brussels', digest_at: '08:30'},
  suggestions: cards, promises: [], suggestion_counts: {}, decisions: [], analyses: [], deliveries: [],
  review_health: {}, review_runs: [], review_live: {runs: []}, connectors: [], fleet: {on: true, fleets: []},
});

// Chat's lines, from any place (main_chat_view): more than the watch gets, with a change in between
const CHAT = [...Array.from({length: 9}, (_, n) => ({id: n + 1, ident: 'x' + n, who: n % 2 ? 'machine' : 'owner', via: n === 7 ? 'slack' : 'app', text: 'Line ' + (n + 1)})),
  {id: 10, ident: 'x10', who: 'event', via: 'app', text: 'Marked done'}, {id: 11, ident: 'x11', who: 'machine', via: 'telegram', text: '**Booked** until ten. ' + 'And more. '.repeat(60)}];
let gpt = false; // talk_start gives GPT-Live
let ask = null; // another answer to talk_ask_send
const actions = [];
let focus = null, asked = null, openWhere = '';
const server = createServer(async (req, res) => {
  let body = '';
  for await (const c of req) body += c;
  const url = new URL(req.url, 'http://fixture.invalid');
  res.setHeader('Content-Type', 'application/json');
  if (url.pathname === '/') { res.setHeader('Content-Type', 'text/html'); res.end(dashboard); return; }
  if (url.pathname === '/__machine-wear-talk-audio.js') { res.setHeader('Content-Type', 'text/javascript'); res.end(audioSource); return; }
  // A synchronous request to this holds the page's main thread, like a busy phone. 1.2 s: headless Chromium's audio
  // rides out shorter ones (a phone's lost blocks at 200-350 ms)
  if (url.pathname === '/__stall') { await new Promise(r => setTimeout(r, 1200)); res.end('{}'); return; }
  if (url.pathname === '/api/status') { res.end(JSON.stringify(statusPayload())); return; }
  if (url.pathname === '/api/action') {
    const r = JSON.parse(body);
    actions.push(r);
    const a = r.args || {};
    const card = cards.find(c => c.id === a.suggestion_id);
    const answer = {
      main_chat_view: () => ({lines: CHAT, todos: {}, mark: 'm1'}),
      talk_start: () => ({
        id: 'feedfeedfeedfeed', via: 'signin', ...(gpt ? {gpt: true} : {}),
        limit: a.main ? 1800 : 600, warn: a.main ? 1740 : 540, main: !!a.main,
        tools: [], instructions: 'You are The Machine.', languages: ['en'],
        turn: {type: 'semantic_vad', eagerness: 'low', create_response: true, interrupt_response: true},
        notes: {queued: 'Joins.', done: 'Done: {answer}', stopped: 'Stopped.', again: 'Say that again?', sent: 'Sent.', not_sent: 'Not sent.', back_screen: 'On the screen: {title}'},
      }),
      talk_status: () => ({ready: true, limit: 600, warn: 540, ...(a.open ? {open: openWhere} : {})}),
      talk_offer: () => ({sdp: 'v=0\r\nanswer\r\n'}),
      talk_focus: () => { focus = a.suggestion_id; asked = null; return {ok: true}; },
      talk_line: () => ({ok: true}),
      talk_tool: () => {
        if (a.name === 'recall') return {output: {found: [{from: 'Earlier talk', when: 'Mon', text: 'Decided on Lisbon.'}]}};
        return {output: {title: cards.find(c => c.id === focus)?.title || '', drafts: []}};
      },
      talk_ask_send: () => { asked = 'r1'; return ask || {question: 'Send this reply to Dana by email?', revision: 'r1', say: 'Ask exactly this.'}; },
      talk_send: () => {
        if (!asked) return {status: 'not_asked'};
        asked = null;
        return {status: 'queued', approval_id: 'voice:1', undo_ms: 10000, undo_seconds: 10,
          sent: [{suggestion_id: A, approval_id: 'voice:1', to: 'Dana', kind: 'email'}], say: 'Queued.'};
      },
      talk_undo: () => ({ok: true}),
      talk_end: () => ({ok: true}),
      decide: () => { if (card && a.choice === 'accept') { card.status = 'accepted'; card.preparation_status = 'running'; } return {ok: true, ...(a.choice === 'snooze' ? {snoozed_until: '2027-01-04T08:00:00Z'} : {})}; },
      bug_send: () => ({ok: true, sent: true}),
    }[r.action];
    res.end(JSON.stringify(answer ? answer() : {}));
    return;
  }
  res.end('{}');
});
await new Promise(r => server.listen(0, '127.0.0.1', r));

const INIT = () => {
  window.__phoneMicCalls = 0;
  if (!navigator.mediaDevices) navigator.mediaDevices = {};
  navigator.mediaDevices.getUserMedia = async () => { window.__phoneMicCalls++; throw new Error('phone mic must not be opened'); };

  // Simulated MachineWearTalk native WebMessageListener
  window.__watchEvents = [];
  window.__watchPcmOut = [];
  window.MachineWearTalk = {
    onmessage: null,
    postMessage(data) {
      if (data instanceof ArrayBuffer) {
        window.__watchPcmOut.push({at: performance.now(), bytes: new Uint8Array(data)});
      } else if (typeof data === 'string') {
        try { window.__watchEvents.push(JSON.parse(data)); } catch {}
      }
    },
  };
  window.__fromWatch = data => window.MachineWearTalk.onmessage?.({data: typeof data === 'string' || data instanceof ArrayBuffer ? data : JSON.stringify(data)});

  // Fake RTCPeerConnection that loops the uplink MediaStream directly back to ontrack so real WebAudio flows end-to-end
  window.RTCPeerConnection = class {
    constructor() { this.connectionState = 'new'; this._tracks = []; }
    addTrack(track, stream) { this._tracks.push(stream); }
    createDataChannel(label) {
      const dc = window.__dc = {label, readyState: 'connecting', sent: [], send(x) { this.sent.push(JSON.parse(x)); }, close() { this.readyState = 'closed'; }};
      this.dc = dc;
      return dc;
    }
    async createOffer() { return {type: 'offer', sdp: 'v=0\r\noffer\r\n'}; }
    async setLocalDescription() {}
    async setRemoteDescription() {
      setTimeout(() => {
        this.connectionState = 'connected';
        if (this._tracks[0]) this.ontrack?.({streams: [this._tracks[0]]});
        this.dc.readyState = 'open';
        this.dc.onopen?.();
      }, 30);
    }
    iceGatheringState = 'complete';
    async getStats() { return new Map([[1, {type: 'inbound-rtp', audioLevel: window.__loud || 0}]]); }
    close() { this.connectionState = 'closed'; }
  };
  window.__say = e => window.__dc.onmessage({data: JSON.stringify(e)});
};

let browser;
const pageErrors = [];
try {
  browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium',
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--autoplay-policy=no-user-gesture-required'],
  });
  const context = await browser.newContext({viewport: {width: 412, height: 844}, locale: 'en-US', timezoneId: 'Europe/Brussels'});
  await context.route('**/*', route => new URL(route.request().url()).hostname === '127.0.0.1' ? route.continue() : route.abort());
  const page = await context.newPage();
  await page.addInitScript(INIT);
  await page.clock.install();
  page.on('pageerror', e => pageErrors.push(e.message));
  reset();
  const baseUrl = `http://127.0.0.1:${server.address().port}/`;
  const draftSelector = `#task-${A} .draft[data-rev="r1"]`;
  const leaveDraftInView = async tab => {
    await tab.waitForFunction(sel => {
      const box = document.querySelector(sel)?.getBoundingClientRect();
      return box?.height > 0 && box.top >= 0 && box.bottom <= innerHeight;
    }, draftSelector);
    await tab.clock.runFor(2500); // let the 500 ms scan accrue at least 1.5 s with the whole draft in view
    await tab.clock.resume();
  };
  await page.goto(baseUrl);
  // The native listener already exists, but a slow start can leave the dashboard running before the bridge script.
  await leaveDraftInView(page);

  // Inject wear-talk-bridge.js just as WearTalkHost does
  await page.evaluate(([audio, src, base]) => { (0, eval)(`${audio}\n;(${src})(${JSON.stringify(base)})`); }, [audioSource, bridgeSource, baseUrl]);
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'ready'));

  let callSeq = 0;
  const callTool = async (name, args = {}) => {
    const id = 'c' + (++callSeq);
    await page.evaluate(([id, name, args]) => __say({type: 'response.function_call_arguments.done', call_id: id, name, arguments: JSON.stringify(args)}), [id, name, args]);
    await page.waitForFunction(id => window.__dc.sent.some(x => x.item?.call_id === id), id);
    return page.evaluate(id => JSON.parse(window.__dc.sent.find(x => x.item?.call_id === id).item.output), id);
  };

  // --- 1. Sidebar Talk ---
  await page.evaluate(() => __fromWatch({op: 'start', main: true, todo_id: '', languages: ['en-US']}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'live'));
  assert.equal(await page.evaluate(() => window.__phoneMicCalls), 0, 'phone mic must never be opened');

  // Verify sidebar Talk tools: list_todos, open_todo, recall, do_it, report_bug
  const listed = await callTool('list_todos');
  assert.equal(listed.count, 2);
  await callTool('open_todo', {id: A});
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.todo_title === 'Reply to Dana about Thursday'));

  const recalled = await callTool('recall', {words: 'offsite'});
  assert.equal(recalled.found[0].text, 'Decided on Lisbon.');

  // The robot's moods: only a Machine with them says so, with whether the owner speaks (never while muted)
  assert.ok(await page.evaluate(() => window.__watchEvents.filter(e => e.type === 'state').every(e => !('moods' in e) && !('heard' in e))), 'without the flag the watch hears nothing new');
  await page.evaluate(() => {state.robot_moods = true; __say({type: 'input_audio_buffer.speech_started'})});
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.moods === true && e.heard === true));
  await page.evaluate(() => {window.__watchEvents.length = 0; __say({type: 'input_audio_buffer.speech_stopped'})});
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.moods === true && e.heard === false));
  await page.evaluate(() => {delete state.robot_moods});

  // Spoken confirmation + Undo countdown pushed to watch -> watch taps Undo -> calls talk_undo
  await page.evaluate(() => {
    __say({type: 'input_audio_buffer.committed', item_id: 'u1'});
    __say({type: 'conversation.item.input_audio_transcription.completed', item_id: 'u1', transcript: 'Send it to Dana please'});
  });
  const askRes = await callTool('ask_to_send');
  assert.equal(askRes.question, 'Send this reply to Dana by email?');
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.asking === true));

  const sendRes = await callTool('send_answer');
  assert.equal(sendRes.status, 'queued');
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.undo?.kind === 'undo' && e.undo.label.includes('Dana')));

  // Watch taps Undo button: the bar says undone at once, talk_undo reaches the server a moment later (its answer: recorded)
  const undoAnswered = page.waitForResponse(r => r.url().endsWith('/api/action') && /"talk_undo"/.test(r.request().postData() || ''));
  await page.evaluate(() => __fromWatch({op: 'undo'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.undo?.kind === 'undone'));
  await undoAnswered;
  assert.ok(actions.some(a => a.action === 'talk_undo' && a.args.approval_id === 'voice:1'), 'watch Undo must invoke talk_undo');

  // Do it on B and report a bug
  await callTool('open_todo', {id: B});
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.todo_title === 'Book the train tickets'));
  const doIt = await callTool('do_it');
  assert.equal(doIt.started, true);
  const bug = await callTool('report_bug', {summary: 'Watch mic mute icon clipped', support_report: false, context: false});
  assert.equal(bug.status, 'sent');

  // Audio bridge round-trip: feed 16 kHz PCM16 tone into watch uplink and verify it loops back to watch downlink
  const audioRttMs = await page.evaluate(async () => {
    window.__watchPcmOut.length = 0;
    const t0 = performance.now();
    const tone = new Int16Array(320);
    for (let i = 0; i < 320; i++) tone[i] = Math.round(Math.sin((2 * Math.PI * 440 * i) / 16000) * 16000);
    // 400 ms in one burst, the way Bluetooth delivers it: past the jitter buffer's start (START_MS, 200 ms, and one
    // audio callback, up to 93 ms) at once. Paced 20 ms apart, the wait for that start alone took ~300 ms of the
    // 500 ms bound, and a busy runner's late timers pushed it over: this times the bridge's path, not setTimeout.
    for (let f = 0; f < 20; f++) __fromWatch(tone.buffer.slice(0));
    const deadline = performance.now() + 2000;
    while (performance.now() < deadline) {
      const hit = window.__watchPcmOut.find(p => {
        const s = new Int16Array(p.bytes.buffer, p.bytes.byteOffset, p.bytes.byteLength / 2);
        for (let i = 0; i < s.length; i++) if (Math.abs(s[i]) > 200) return true;
        return false;
      });
      if (hit) return Math.round(hit.at - t0);
      await new Promise(r => setTimeout(r, 10));
    }
    return -1;
  });
  assert.ok(audioRttMs >= 0 && audioRttMs < 500, `expected WebAudio loopback < 500 ms, got ${audioRttMs} ms`);

  // A busy main thread garbles no audio either way: a second of tone from the watch, the page's main thread held while
  // it plays, and the watch gets that second back, no more, no less, without a hole. (ScriptProcessorNodes on the main
  // thread lost or replayed a block in each direction for every late callback: here ~250 ms too much came back.)
  const stalled = await page.evaluate(async () => {
    await new Promise(r => setTimeout(r, 800)); // the loopback above has played out
    window.__watchPcmOut.length = 0;
    const tone = new Int16Array(640);
    let k = 0;
    for (let f = 0; f < 25; f++) {
      for (let i = 0; i < 640; i++, k++) tone[i] = Math.round(Math.sin((2 * Math.PI * 440 * k) / 16000) * 16000);
      __fromWatch(tone.buffer.slice(0));
    }
    await new Promise(r => setTimeout(r, 150));
    const x = new XMLHttpRequest();
    x.open('GET', '/__stall', false);
    x.send();
    await new Promise(r => setTimeout(r, 1500));
    const all = [];
    for (const p of window.__watchPcmOut) all.push(...new Int16Array(p.bytes.buffer, p.bytes.byteOffset, p.bytes.byteLength / 2));
    let first = -1, last = -1;
    for (let i = 0; i < all.length; i++) if (Math.abs(all[i]) > 2000) { if (first < 0) first = i; last = i; }
    let holes = 0;
    for (let i = first; first >= 0 && i + 64 <= last; i += 64) {
      let peak = 0;
      for (let j = i; j < i + 64; j++) peak = Math.max(peak, Math.abs(all[j]));
      if (peak < 1000) holes++;
    }
    return {voiced: first < 0 ? 0 : last - first + 1, holes};
  });
  assert.equal(stalled.holes, 0, `a hole in the tone after a main-thread stall: ${JSON.stringify(stalled)}`);
  assert.ok(stalled.voiced >= 15500 && stalled.voiced <= 16500, `a second of tone in, ${stalled.voiced} samples back: ${JSON.stringify(stalled)}`);

  // Interruption by talking over it emits clear to flush watch AudioTrack
  await page.evaluate(() => __say({type: 'input_audio_buffer.speech_started'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'clear'));

  // Mute toggles track off and notifies watch
  await page.evaluate(() => __fromWatch({op: 'mute', muted: true}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.muted === true));
  await page.evaluate(() => __fromWatch({op: 'mute', muted: false}));
  await page.waitForFunction(() => {
    const states = window.__watchEvents.filter(e => e.type === 'state');
    return states.length > 0 && states[states.length - 1].muted === false;
  });

  // Goodbye ends cleanly
  await page.evaluate(() => {
    __say({type: 'response.function_call_arguments.done', call_id: 'bye1', name: 'end_talk', arguments: '{}'});
    __say({type: 'output_audio_buffer.stopped'});
    __say({type: 'response.done', response: {id: 'rbye', status: 'completed'}});
  });
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'ended' && e.reason === 'goodbye'));
  // The native host can keep the page alive briefly while it ends Talk on the Machine.
  await leaveDraftInView(page);

  // --- 2. Per-to-do Talk (10-minute limit) ---
  await page.evaluate(() => { window.__watchEvents.length = 0; });
  await page.evaluate(id => __fromWatch({op: 'start', main: false, todo_id: id, todo_title: 'Reply to Dana about Thursday', languages: ['en']}), A);
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'live' && e.main === false && e.limit === 600));
  const perTodoStart = actions.filter(a => a.action === 'talk_start').at(-1);
  assert.equal(perTodoStart.args.suggestion_id, A);
  assert.equal(perTodoStart.args.main, undefined);

  // Advance clock past 10 minutes -> ends cleanly with limit message
  await page.clock.setSystemTime(await page.evaluate(() => Date.now() + 605000));
  await page.evaluate(() => __say({type: 'response.done', response: {id: 'rlim', status: 'completed'}}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'ended' && e.reason === 'limit' && e.message.includes('10 minutes')));

  // --- 2b. On GPT-Live, which has no event for it: words over the voice empty the watch's buffer, words after it don't ---
  gpt = true;
  await page.evaluate(() => { window.__watchEvents.length = 0; });
  await page.evaluate(() => __fromWatch({op: 'start', main: true, todo_id: '', languages: ['en']}));
  await page.waitForFunction(() => window.__dc?.readyState === 'open');
  await page.evaluate(() => __say({type: 'session.started'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'live'));
  // How far the watch is behind: from its numbers when the phone app passes them on; before the first ones the page has its own
  assert.equal(await page.evaluate(() => talk.wear.lag()), null);
  assert.equal(await page.evaluate(() => talk.wear.screen), undefined, 'an older watch app opens no draft by itself: the voice names the to-do');
  await page.evaluate(() => __fromWatch({op: 'stats', stats: {w_rtt: 480, w_queue: 360, w_trk_buf: 160}}));
  const behind = await page.evaluate(() => talk.wear.lag());
  assert.ok(behind >= 1120 && behind <= 1720, `the round trip, the watch's buffers and the phone's: ${behind}`);
  await page.evaluate(() => __fromWatch({op: 'stats', stats: {w_rtt: -1, w_queue: 2000}}));
  assert.ok(await page.evaluate(() => talk.wear.lag()) < 1800, 'no round trip measured: not a number to go by');
  // The phone app sends the sound's numbers to the Machine itself: it hears which Talk this is at once, and the page's own with
  // each of the watch's
  await page.waitForFunction(() => window.__watchEvents.filter(e => e.type === 'numbers').length === 3);
  const numbers = await page.evaluate(() => window.__watchEvents.filter(e => e.type === 'numbers'));
  assert.ok(numbers.length === 3 && numbers.every(e => e.id === 'feedfeedfeedfeed') && numbers.at(-1).audio.j_rate === 16000, JSON.stringify(numbers));
  const words = (who, delta, at) => page.evaluate(([who, delta, at]) => __say({type: `session.${who}_transcript.delta`, delta, start_ms: at, end_ms: at + 300}), [who, delta, at]);
  const clears = () => page.evaluate(() => window.__watchEvents.filter(e => e.type === 'clear').length);
  await words('input', 'What is there today', 1000);
  assert.equal(await clears(), 0, 'nothing was playing');
  // The voice sounds (what goes up comes back as the reply here) for so many ms
  const sounds = ms => page.evaluate(async ms => {
    window.__loud = 0.4;
    const tone = new Int16Array(640);
    for (let i = 0; i < 640; i++) tone[i] = Math.round(Math.sin((2 * Math.PI * 400 * i) / 16000) * 8000);
    for (const end = performance.now() + ms; performance.now() < end;) { __fromWatch(tone.buffer.slice(0)); await new Promise(r => setTimeout(r, 40)); }
  }, ms);
  await sounds(1700);
  await words('output', 'You have two to-dos', 3000);
  await words('input', ' okay', 5000);
  assert.equal(await clears(), 0, 'a listener\'s word');
  await words('input', ' stop, the other', 5300);
  await words('input', ' one', 5600);
  assert.equal(await clears(), 1, 'once for what they say');
  await sounds(300);
  const before = await clears();
  await page.waitForFunction(() => window.__watchEvents.filter(e => e.type === 'clear').length === 2, null, {timeout: 5000}); // and once the voice stops
  assert.equal(before, 1, 'not while it still sounds');
  // Their last words come in while the answer to them already sounds: the answer stays
  await page.evaluate(async () => { window.__loud = 0; await new Promise(r => setTimeout(r, 1500)); });
  await sounds(500);
  await words('input', 'And what is next then', 9000);
  await page.evaluate(() => new Promise(r => setTimeout(r, 900)));
  assert.equal(await clears(), 2);
  // --- 2c. Both sides' words on the watch: only for one that asks for them (words in its start), and never a draft's text ---
  assert.equal(await page.evaluate(() => window.__watchEvents.filter(e => e.type === 'words').length), 0, 'an older watch app is sent none');
  await page.evaluate(() => { __fromWatch({op: 'end'}); window.__watchEvents.length = 0; window.__dc = null; window.__loud = 0; });
  actions.length = 0;
  await page.evaluate(() => { state.main_chat = true; __fromWatch({op: 'start', main: true, todo_id: '', languages: ['en'], words: true, screen: true}); });
  await page.waitForFunction(() => window.__dc?.readyState === 'open');
  await page.evaluate(() => __say({type: 'session.started'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'live' && e.typing === true));
  // What the watch holds after the frames so far, as the phone and the watch keep it: a known key takes its line's place
  const held = () => page.evaluate(() => {
    const lines = new Map();
    let doing = '';
    for (const e of window.__watchEvents) if (e.type === 'words') { doing = e.doing; for (const i of e.items) lines.set(i.k, i); }
    return {doing, lines: [...lines.values()].filter(i => i.did || i.text)};
  });
  const holds = async (test, why) => {
    for (const end = Date.now() + 25000; Date.now() < end;) { if (test(await held())) return; await new Promise(r => setTimeout(r, 60)); }
    assert.fail(`${why}: ${JSON.stringify(await held())}`);
  };
  const backend = (name, args, id) => page.evaluate(([name, args, id]) => {
    __say({type: 'session.delegation.created', delegation: {id}});
    __say({type: 'response.event', event: {type: 'response.created', response: {id}}});
    __say({type: 'response.event', event: {type: 'response.output_item.done', item: {type: 'function_call', name, call_id: id, arguments: JSON.stringify(args)}}});
    __say({type: 'response.event', event: {type: 'response.completed', response: {id}}});
  }, [name, args, id]);
  // The end of Chat comes first, as lines from before (an e and the line's number): read once
  await holds(h => h.lines.length === 8, 'the end of Chat');
  assert.deepEqual((await held()).lines.map(l => [l.k, l.mine]), [['e3', true], ['e4', false], ['e5', true], ['e6', false], ['e7', true], ['e8', false], ['e9', true], ['e11', false]]);
  const long = (await held()).lines.at(-1).text;
  assert.ok(long.startsWith('Booked until ten.') && long.endsWith('…') && long.length === 400, long);
  assert.equal(actions.filter(a => a.action === 'main_chat_view').length, 1);
  await page.evaluate(() => { delete state.main_chat; });
  await words('input', 'What do I have today', 1000);
  await holds(h => h.lines.some(l => l.mine && l.text === 'What do I have today'), 'the owner’s words');
  await backend('open_todo', {id: A}, 'w1');
  await holds(h => h.doing === 'todos' && h.lines.some(l => l.did === 'about' && l.title === 'Reply to Dana about Thursday'), 'the step, and the to-do in focus');
  await words('output', 'Dana asks about Thursday.', 3000);
  await holds(h => h.doing === '' && h.lines.some(l => !l.mine && l.text === 'Dana asks about Thursday.'), 'the voice’s words end the step');
  // Typed words go to the voice, kept as typed: never as said, the only thing a yes is judged from
  await page.evaluate(() => __fromWatch({op: 'typed', text: ' Which  day was it? '}));
  await holds(h => h.lines.some(l => l.typed && l.mine && l.text === 'Which day was it?'), 'typed words');
  await page.waitForFunction(() => window.__dc.sent.some(x => x.type === 'session.thinking.append' && x.content.includes('"Which day was it?"')));
  assert.deepEqual(actions.filter(x => x.action === 'talk_line' && /Which day/.test(x.args.text)).map(x => [x.args.role, x.args.from]), [['typed', undefined]]);
  // A send question waits for a spoken yes: a typed one stays away from the voice, and the watch is told
  ask = {question: 'Send this reply to Dana by email?', revision: 'r1', readout: [`Read exactly: <say>${DRAFT.body}</say>`, 'Ask this: <say>Send this reply to Dana by email?</say>']};
  await backend('ask_to_send', {}, 'w2');
  await page.waitForFunction(() => window.__dc.sent.some(x => x.type === 'session.instructions.append'));
  await words('output', DRAFT.body, 6000);
  await page.waitForFunction(() => window.__dc.sent.filter(x => x.type === 'session.instructions.append').length === 2, null, {timeout: 10000});
  await words('output', 'Send this reply to Dana by email?', 9000);
  await holds(h => h.lines.some(l => l.text === 'Send this reply to Dana by email?') && h.lines.some(l => l.did === 'read'), 'read out, then the question');
  assert.ok(!JSON.stringify(await page.evaluate(() => window.__watchEvents)).includes('Thursday works'), 'the draft’s own words never go to the watch');
  const before2 = await page.evaluate(() => window.__dc.sent.length);
  await page.evaluate(() => __fromWatch({op: 'typed', text: 'yes'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'typed' && e.how === 'aloud'));
  assert.equal(await page.evaluate(() => window.__dc.sent.length), before2, 'nothing reached the voice');
  assert.ok(!actions.some(x => x.action === 'talk_send') && !actions.some(x => x.action === 'talk_line' && x.args.text === 'yes'));
  // What was done, and since when it comes back
  await page.evaluate(() => { talk.asked = null; });
  await backend('todo_action', {action: 'snooze', snooze: 'tomorrow'}, 'w3');
  await holds(h => h.lines.some(l => l.did === 'snooze' && l.title === 'Reply to Dana about Thursday' && l.until === '2027-01-04T08:00:00Z'), 'snoozed');
  ask = null;

  // The service ends the call while a draft waits for an OK: the same Talk goes on in a new session. The watch hears that it is
  // the same one (again), which draft to open, and its next lines come under the ones it has
  const lines = (await held()).lines;
  await page.evaluate(id => { window.__watchEvents.length = 0; window.__was = window.__dc; talk.sid = id; talk.asked = 'r1'; talk.t0 -= 252e3; }, A);
  await page.evaluate(() => { __say({type: 'error', error: {code: 'content_filter'}}); __say({type: 'session.closed', reason: 'content'}); });
  await page.waitForFunction(() => window.__dc !== window.__was && window.__dc.readyState === 'open');
  await page.evaluate(() => __say({type: 'session.started'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'live'));
  const cut = await page.evaluate(() => window.__watchEvents.filter(e => ['state', 'screen', 'ended', 'error'].includes(e.type)));
  assert.ok(cut.filter(e => e.state === 'connecting').length && cut.every(e => e.type === 'screen' || e.type === 'state' && (e.state === 'live' ? !('again' in e) : e.state === 'connecting' && e.again === true)), JSON.stringify(cut));
  assert.deepEqual(cut.filter(e => e.type === 'screen'), [{type: 'screen', todo_id: A}]);
  assert.ok(cut.filter(e => e.state === 'live').every(e => e.secs >= 252 && e.secs < 330), `the time goes on where it was: ${JSON.stringify(cut.map(e => [e.state, e.secs]))}`);
  await words('input', 'And after that', 1000);
  await holds(h => h.lines.some(l => l.mine && l.text === 'And after that' && !lines.some(x => x.k === l.k)), 'a line of its own');

  // End on the watch: the session is told, and the Talk ends on the Machine
  await page.evaluate(() => { window.__loud = 0; __fromWatch({op: 'end'}); });
  assert.equal(await page.evaluate(() => window.__dc.sent.at(-1).type), 'session.close', 'nothing goes on being paid for');
  await page.evaluate(() => __fromWatch({op: 'release'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'released'));
  assert.deepEqual(actions.filter(a => a.action === 'talk_end').at(-1).args, {id: 'feedfeedfeedfeed'});
  gpt = false;

  // --- 3. Open on a computer: the watch is asked (busy), and "End it and start here" replaces it ---
  await page.evaluate(() => { window.__watchEvents.length = 0; });
  openWhere = 'page';
  const startsBefore = actions.filter(a => a.action === 'talk_start').length;
  await page.evaluate(() => __fromWatch({op: 'start', main: true, todo_id: '', languages: ['en']}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'busy'));
  assert.equal(actions.filter(a => a.action === 'talk_start').length, startsBefore, 'busy elsewhere: no start without the owner');
  await page.evaluate(() => __fromWatch({op: 'start', main: true, todo_id: '', languages: ['en'], replace: true}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'state' && e.state === 'live'));
  const replaced = actions.filter(a => a.action === 'talk_start').at(-1);
  assert.equal(replaced.args.replace, true);
  assert.equal(replaced.args.surface, 'wear');
  openWhere = '';

  // --- 4. The watch is gone for good: the phone releases the Talk, the Machine's side with it, before the page closes ---
  const endsBefore = actions.filter(a => a.action === 'talk_end').length;
  // The page's own numbers of a Talk with sound
  await page.evaluate(async () => {
    const tone = new Int16Array(640);
    for (let i = 0; i < 640; i++) tone[i] = Math.round(Math.sin((2 * Math.PI * 440 * i) / 16000) * 8000);
    for (let f = 0; f < 15; f++) { __fromWatch(tone.buffer.slice(0)); await new Promise(r => setTimeout(r, 40)); }
    await new Promise(r => setTimeout(r, 300));
  });
  const told = await page.evaluate(() => { const n = window.__watchEvents.filter(e => e.type === 'numbers').length; __fromWatch({op: 'stats', stats: {w_rtt: 90}}); return n; });
  await page.waitForFunction(n => window.__watchEvents.filter(e => e.type === 'numbers').length > n, told);
  const summary = await page.evaluate(() => window.__watchEvents.filter(e => e.type === 'numbers').at(-1).audio);
  await page.evaluate(() => __fromWatch({op: 'release'}));
  await page.waitForFunction(() => window.__watchEvents.some(e => e.type === 'released'));
  const ended = actions.filter(a => a.action === 'talk_end');
  assert.ok(ended.length > endsBefore && ended.at(-1).args.id === 'feedfeedfeedfeed', 'release ends the Talk on the Machine');
  assert.equal(summary.j_rate, 16000, JSON.stringify(summary));
  assert.equal(summary.j_wk, 1, `the audio ran in the AudioWorklet: ${JSON.stringify(summary)}`);
  assert.ok(!summary.j_up_lost && !summary.j_dn_lost, JSON.stringify(summary));
  for (const [k, v] of Object.entries(summary)) assert.ok(/^[wpj]_[a-z0-9_]+$/.test(k) && Number.isFinite(v), `${k}=${v}`);
  const voice = await page.evaluate(() => {
    let now = 5000;
    const t = window.__wearTalkDiag.voiceTimes(() => now);
    const says = ms => { for (let i = 0; i < ms; i += 40) { t.mic(8000, 40); now += 40; } };
    const quiet = ms => { for (let i = 0; i < ms; i += 40) { t.mic(20, 40); now += 40; } };
    const answers = () => { for (let i = 0; i < 2000; i += 40) { t.voice(); t.mic(9000, 40); now += 40; } }; // its own echo is not the owner
    says(1200); quiet(600); t.own(); quiet(300); answers(); quiet(2000); // 900 + the last packet's 40
    says(800); quiet(400); t.looks(); quiet(1600); answers(); quiet(2000);
    says(80); quiet(1000); answers(); // a knock is not a question
    return {ans: [t.all.ans.n, t.all.ans.p(0.5)], look: [t.all.look.n, t.all.look.p(0.5)], own: t.all.own.p(0.5)};
  });
  assert.deepEqual(voice, {ans: [1, 960], look: [1, 2040], own: 640});
  assert.ok('j_ans50' in summary && 'j_look50' in summary && 'j_own50' in summary, JSON.stringify(summary));
  assert.ok('j_up_late95' in summary && 'j_dn_gapmax' in summary && Object.keys(summary).length <= 58, `${Object.keys(summary).length} numbers`);
  assert.ok(summary.j_up_pps > 0 && summary.j_dn_in_hz > 0, `the page counted both directions: ${JSON.stringify(summary)}`);
  assert.ok(summary.j_up_target >= 160 && 'j_dn_gated_hz' in summary && 'j_dn_secs' in summary, JSON.stringify(summary));

  // --- 5. Jittery arrivals: the playout buffer plays a tone through bursts without gaps or clicks ---
  const jitter = await page.evaluate(() => {
    const rate = 16000, block = 1024, packet = 640, packets = 150;
    const buf = window.__wearTalkPlayout(rate, block);
    let seed = 7;
    const rand = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
    let prev = 0;
    const arrivals = Array.from({length: packets}, (_, k) => (prev = Math.max(prev, k * 40 + Math.floor(rand() * 61))));
    const out = [];
    const chunk = new Float32Array(block);
    let next = 0, phase = 0;
    const endMs = packets * 40 + 400;
    for (let t = 0; t <= endMs; t++) {
      while (next < packets && arrivals[next] <= t) {
        for (let i = 0; i < packet; i++) buf.push(0.5 * Math.sin((2 * Math.PI * 440 * phase++) / rate));
        next++;
      }
      if (t % 64 === 0) { buf.pull(chunk); out.push(...chunk); }
    }
    const first = out.findIndex(x => x !== 0);
    let last = out.length - 1;
    while (last > 0 && Math.abs(out[last]) < 1e-9) last--;
    let maxStep = 0, flat = 0, longestFlat = 0;
    for (let i = first + 1; i <= last; i++) {
      maxStep = Math.max(maxStep, Math.abs(out[i] - out[i - 1]));
      flat = out[i] === 0 ? flat + 1 : 0;
      longestFlat = Math.max(longestFlat, flat);
    }
    return {underruns: buf.underruns, maxStep, longestFlat, played: last - first + 1, sent: packets * packet};
  });
  assert.equal(jitter.underruns, 1, `only the end runs dry: ${JSON.stringify(jitter)}`);
  assert.ok(jitter.maxStep < 0.1, `no click: ${JSON.stringify(jitter)}`); // a 440 Hz tone at 0.5 steps at most 0.087
  assert.ok(jitter.longestFlat < 2, `no gap: ${JSON.stringify(jitter)}`);
  assert.ok(jitter.played >= jitter.sent - 64, `all of it plays: ${JSON.stringify(jitter)}`);

  // --- 5a. The microphone never pauses: what a late packet left waiting goes in the owner's silences, never in their words ---
  const drained = await page.evaluate(() => {
    const rate = 16000, block = 128, buf = window.__wearTalkPlayout(rate, block), chunk = new Float32Array(block);
    let seed = 5, k = 0, fed = 0, maxStep = 0, last = 0;
    const rand = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
    const speaks = i => Math.floor(i / rate) % 4 < 2; // 2 s of a voice, 2 s of a room's faint noise
    const feed = ms => { for (let i = 0; i < rate * ms / 1000; i++, fed++) buf.push(speaks(fed) ? 0.4 * Math.sin((2 * Math.PI * 300 * fed) / rate) : (rand() - 0.5) * 0.004); };
    const run = ms => { for (const to = k + ms / 8; k < to; k++) { if (k % 5 === 0) feed(40); buf.pull(chunk); for (const x of chunk) { maxStep = Math.max(maxStep, Math.abs(x - last)); last = x; } } };
    const waits = () => Math.round((buf.queued * 1000) / rate);
    run(400);
    feed(700); // a burst after a stall
    const burst = waits();
    run(600); // still their words (1.7 s fed)
    const inWords = buf.drainedMs;
    run(8000);
    return {burst, inWords, left: waits(), drained: buf.drainedMs, underruns: buf.underruns, target: buf.target, maxStep};
  });
  assert.ok(drained.burst > 800 && drained.inWords === 0, `words are never shortened: ${JSON.stringify(drained)}`);
  assert.ok(drained.left <= drained.target + 90 && drained.drained >= 500, `the delay goes: ${JSON.stringify(drained)}`);
  assert.ok(drained.underruns === 0 && drained.maxStep < 0.06, `without a gap or a click: ${JSON.stringify(drained)}`); // the tone's own step: 0.047

  // --- 5a2. How late packets come is known: the buffer grows in the pauses, not only after a break in the words ---
  const stalls = await page.evaluate(() => {
    const talk = known => {
      const rate = 16000, block = 128, buf = window.__wearTalkPlayout(rate, block), chunk = new Float32Array(block);
      let next = 0, phase = 0, last = 0, maxStep = 0;
      for (let t = 0; t < 40000; t += 8) {
        for (; next < 1000; next++) {
          const at = next * 40, stall = at % 8000;
          const arrives = stall >= 3000 && stall < 3450 ? at - stall + 3450 : at;
          if (arrives > t) break;
          if (known) buf.late(arrives - at, 40);
          for (let i = 0; i < 640; i++) buf.push(next % 40 >= 32 ? 0 : 0.4 * Math.sin((2 * Math.PI * 300 * phase++) / rate));
        }
        buf.pull(chunk);
        for (const x of chunk) { maxStep = Math.max(maxStep, Math.abs(x - last)); last = x; }
      }
      return {mid: buf.midUnderruns, grown: buf.grownMs, target: buf.target, maxStep};
    };
    return {blind: talk(false), knowing: talk(true), start: window.__wearTalkPlayout(16000, 128, 460).target, most: window.__wearTalkPlayout(16000, 128, 9999).target};
  });
  assert.ok(stalls.knowing.mid <= 1 && stalls.knowing.mid <= stalls.blind.mid && stalls.knowing.grown > 0, JSON.stringify(stalls));
  const grew = await page.evaluate(() => {
    const buf = window.__wearTalkPlayout(16000, 128, 200), chunk = new Float32Array(128);
    let fed = 0;
    const run = (from, to) => { for (let t = from; t < to; t += 8) { if (t % 40 === 0) { buf.late(t === 1000 ? 400 : 0, 40); for (let i = 0; i < 640; i++, fed++) buf.push(fed % 16000 < 12000 ? 0.4 * Math.sin(fed / 9) : 0); } buf.pull(chunk); } return Math.round(buf.queued / 16); };
    return {before: run(0, 1000), after: run(1000, 6000), underruns: buf.underruns, target: buf.target};
  });
  // With small sound on the link less waits, and a long stall doesn't make every answer later
  const quick = await page.evaluate(() => {
    const buf = window.__wearTalkPlayout(16000, 128, undefined, true), start = buf.target;
    buf.late(900, 40);
    const stalled = buf.target;
    for (let i = 0; i < 400; i++) buf.late(0, 40);
    return {start, stalled, after: buf.target};
  });
  assert.deepEqual(quick, {start: 140, stalled: 300, after: 100});
  assert.ok(grew.before < 280 && grew.after > 330 && grew.underruns === 0, `one late packet, and no break needed: ${JSON.stringify(grew)}`);
  assert.ok(stalls.knowing.maxStep < 0.1 && stalls.start === 460 && stalls.most === 500, JSON.stringify(stalls));

  // --- 5b. Delivery as measured from a watch (~45 ms apart, ~100 ms at p95, a 600 ms stall every 12 s): the target
  // grows to cover it and then plays on, without skipping words or clicking; a lost page block is blended over ---
  const measured = await page.evaluate(() => {
    const rate = 16000, block = 1024, packet = 640, packets = 1500;
    const buf = window.__wearTalkPlayout(rate, block);
    let seed = 11;
    const rand = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
    let at = 0;
    const arrivals = Array.from({length: packets}, (_, k) => {
      const hold = k % 300 === 150 ? 600 : rand() < 0.05 ? 60 + rand() * 50 : rand() * 25;
      return (at = Math.max(at, k * 40 + hold));
    });
    const chunk = new Float32Array(block);
    let next = 0, phase = 0, last = 0, maxStep = 0, started = false;
    for (let t = 0; t <= packets * 40 + 1500; t++) {
      while (next < packets && arrivals[next] <= t) {
        for (let i = 0; i < packet; i++) buf.push(0.5 * Math.sin((2 * Math.PI * 440 * phase++) / rate));
        next++;
      }
      if (t % 64 === 0) {
        buf.pull(chunk);
        for (const x of chunk) {
          if (started) maxStep = Math.max(maxStep, Math.abs(x - last));
          started = started || x !== 0;
          last = x;
        }
      }
    }
    // The page's capture side: a sine in 1024-sample blocks, one block lost (a late main thread), then spliced
    const frames = [];
    const down = window.__wearTalkResample.downsampler(16000, f => frames.push(...f));
    let n = 0;
    for (let b = 0; b < 12; b++) {
      const inp = new Float32Array(1024);
      for (let i = 0; i < inp.length; i++) inp[i] = 0.5 * Math.sin((2 * Math.PI * 440 * n++) / 16000);
      if (b === 6) continue;
      if (b === 7) down.splice(inp[0]);
      down.push(inp);
    }
    let downStep = 0;
    for (let i = 1; i < frames.length; i++) downStep = Math.max(downStep, Math.abs(frames[i] - frames[i - 1]));
    return {mid: buf.midUnderruns, skips: buf.skips, drops: buf.drops, target: buf.target, maxStep, downStep};
  });
  assert.ok(measured.mid <= 3, `runs dry a few times at most: ${JSON.stringify(measured)}`);
  assert.equal(measured.skips, 0, JSON.stringify(measured));
  assert.equal(measured.drops, 0, JSON.stringify(measured));
  assert.ok(measured.target <= 500, `latency stays sane: ${JSON.stringify(measured)}`);
  assert.ok(measured.maxStep < 0.1, `no click: ${JSON.stringify(measured)}`);
  // a 440 Hz tone at 0.5 in PCM16 steps at most ~2850 a sample; a lost block unspliced jumps by up to 32767
  assert.ok(measured.downStep < 3500, `a lost block is blended over: ${JSON.stringify(measured)}`);

  // --- 6. Rate conversion: a sine in is the same sine out, across packet and block edges, at the rates phones run ---
  const rates = await page.evaluate(() => {
    const {upsampler, downsampler} = window.__wearTalkResample;
    const out = {};
    // Watch -> page: 16 kHz packets of 640 samples, up to the page's rate
    for (const rate of [16000, 44100, 48000]) {
      const up = upsampler(rate), got = [];
      for (let k = 0; k < 25; k++) {
        const pcm = new Int16Array(640);
        for (let i = 0; i < 640; i++) pcm[i] = Math.round(16000 * Math.sin((2 * Math.PI * 440 * (k * 640 + i)) / 16000));
        up(pcm, s => got.push(s));
      }
      // output n stands for input time (n + 1) / ratio - 1 (one sample late at 16 kHz, a constant delay)
      const ratio = rate / 16000;
      let err = 0, step = 0;
      for (let n = 10; n < got.length; n++) {
        const want = (16000 / 32768) * Math.sin((2 * Math.PI * 440 * ((n + 1) / ratio - 1)) / 16000);
        err = Math.max(err, Math.abs(got[n] - want));
        step = Math.max(step, Math.abs(got[n] - got[n - 1]));
      }
      out['up' + rate] = {n: got.length, want: Math.round(16000 * ratio), err, step};
    }
    // Page -> watch: blocks of the page's rate down to 16 kHz frames of 640
    for (const [rate, block] of [[16000, 1024], [48000, 4096], [44100, 4096]]) {
      const frames = [];
      const down = downsampler(rate, f => frames.push(Int16Array.from(f)));
      let t = 0;
      for (let b = 0; b < Math.ceil(rate / block); b++) {
        const inp = new Float32Array(block);
        for (let i = 0; i < block; i++, t++) inp[i] = 0.5 * Math.sin((2 * Math.PI * 440 * t) / rate);
        down.push(inp);
      }
      const all = frames.flatMap(f => Array.from(f));
      const step = rate / 16000;
      let err = 0, jump = 0;
      for (let n = 1; n < all.length; n++) {
        // output n averages the input samples from ceil(n*step) up to (not including) ceil((n+1)*step): its center
        const center = step > 1 ? (Math.ceil(n * step - 1e-9) + Math.ceil((n + 1) * step - 1e-9) - 1) / 2 : n;
        const want = 0.5 * 32767 * Math.sin((2 * Math.PI * 440 * center) / rate);
        err = Math.max(err, Math.abs(all[n] - want));
        jump = Math.max(jump, Math.abs(all[n] - all[n - 1]));
      }
      out['down' + rate] = {n: all.length, err, jump};
    }
    return out;
  });
  for (const rate of [16000, 44100, 48000]) {
    const r = rates['up' + rate];
    assert.equal(r.n, r.want, `up ${rate}: every packet makes its share: ${JSON.stringify(r)}`);
    assert.ok(r.err < 0.004, `up ${rate}: the same sine: ${JSON.stringify(r)}`);
    // 440 Hz at 16000/32768 steps at most 0.0844 per 16 kHz sample; less at a higher rate
    assert.ok(r.step < 0.0844 * 16000 / rate + 0.002, `up ${rate}: no step at packet edges: ${JSON.stringify(r)}`);
  }
  for (const rate of [16000, 44100, 48000]) {
    const r = rates['down' + rate];
    assert.ok(Math.abs(r.n - 16000) <= 640 * 2, `down ${rate}: a second in is a second out: ${JSON.stringify(r)}`);
    assert.ok(r.err < 0.01 * 32767, `down ${rate}: the same sine: ${JSON.stringify(r)}`);
    // the tone itself steps up to 0.173 of its amplitude per 16 kHz sample (a little more where 44.1 kHz windows vary)
    assert.ok(r.jump < 0.5 * 32767 * 0.2, `down ${rate}: no step at block or frame edges: ${JSON.stringify(r)}`);
  }

  assert.ok(!actions.some(a => a.action === 'draft_seen'), 'watch Talk must never mark drafts seen via phone WebView');

  // The same draft still counts as seen on a regular dashboard, with no native watch listener.
  await page.close();
  const visiblePage = await context.newPage();
  const seen = visiblePage.waitForResponse(r => r.url().endsWith('/api/action') && r.request().postDataJSON()?.action === 'draft_seen');
  await visiblePage.goto(baseUrl);
  await leaveDraftInView(visiblePage);
  assert.equal((await seen).request().postDataJSON().args.revision, DRAFT.revision);
  assert.deepEqual(pageErrors, []);
  console.log(`wear talk bridge ok (WebAudio loopback ${audioRttMs} ms)`);
} finally {
  if (browser) await browser.close();
  server.close();
}
