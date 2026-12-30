// The walk's stand-ins, for the iPhone app in a simulator (walk.sh): nothing here is an account, a Machine or a voice of
// anyone's. Three hosts on 127.0.0.1:443, which the Mac's /etc/hosts points the app at, with a certificate made for the run:
//  - app.themachine.computer: the account's sign-in page, one button, back to the app the way the real one answers.
//  - auth.openai.com: ChatGPT's sign-in page, one button, back to the phone's own 127.0.0.1 (SignInAnswer.swift).
//  - walk.app.themachine.computer: a hosted Machine's front door, which checks the app's verifier, sets a cookie and
//    passes everything on to the sandbox (sandbox/run.py: the real app and dashboard on made-up data).
// Talk's session is a stand-in too: the Machine's talk_* answers and the page's WebRTC connection.
// The test talks to it on 127.0.0.1:8899: /log (what the app did), /shot?n= (a picture), /push?tag= (a notification;
// with own=1 the Machine takes its button's press but the answer is lost, and nothing after it is answered until /awake), /starting?on= (the Machine is starting, or up again) and /chatgpt (the dashboard opens ChatGPT's sign-in, as its Connect button does).
import {execFile} from 'node:child_process';
import {createHash} from 'node:crypto';
import {mkdirSync, readFileSync, writeFileSync} from 'node:fs';
import {createServer, request} from 'node:http';
import {createServer as createSecure} from 'node:https';
import {promisify} from 'node:util';

const run = promisify(execFile);
const {WALK_CERT, WALK_KEY, WALK_OUT, WALK_PORT = '443', SANDBOX_PORT = '8870', WALK_DEVICE = 'booted', WALK_HOST = '127.0.0.1'} = process.env;
const ACCOUNT = 'app.themachine.computer', MACHINE = 'walk.app.themachine.computer', APP = 'computer.themachine.app';
const OPENAI = 'auth.openai.com', STATE = 'walk-state-0123456789-0123456789-0123456789', PORT = 43217;
const TOKEN = 'walk-handoff-token-0123456789', COOKIE = '__Host-walk=signed-in';
const log = [], note = (what, more = {}) => { log.push({at: new Date().toISOString(), what, ...more}); console.log(what, JSON.stringify(more)); };
mkdirSync(WALK_OUT, {recursive: true});
let challenge = null, next = '', redirected = 0, starting = false, deaf = false, lost = false;

// The voice: connected at once, "Live", a sentence each way, and it notes how it was closed
const VOICE = `(()=>{
 const say=(what,more)=>fetch('/walk/note',{method:'POST',body:JSON.stringify({what,...more})}).catch(()=>{});
 const own=navigator.mediaDevices&&navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);
 if(own)navigator.mediaDevices.getUserMedia=async c=>{try{const s=await own(c);say('microphone',{state:'on',tracks:s.getAudioTracks().length});return s}
  catch(e){say('microphone',{state:e.name});if(e.name==='NotAllowedError')throw e;  // a runner without a sound input: silence
   return new AudioContext().createMediaStreamDestination().stream}};
 addEventListener('machinesignin',e=>say('sign-in answer',{detail:e.detail}));
 addEventListener('hashchange',e=>say('place',{part:new URL(e.newURL).hash.slice(1)}));
 setInterval(async()=>{try{const r=await (await fetch('/walk/next')).json();if(r.go)location.href=r.go}catch{}},2000);
 window.RTCPeerConnection=class{constructor(){this.connectionState='new'}
  addTrack(t){this.track=t}
  createDataChannel(label){return this.dc={label,readyState:'connecting',send(){},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\\r\\n'}}
  async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen&&this.dc.onopen();
   const ev=e=>this.dc.onmessage&&this.dc.onmessage({data:JSON.stringify(e)});ev({type:'session.started',session:{id:'walk'}});
   setTimeout(()=>ev({type:'session.input_transcript.delta',delta:'What needs me today?',start_ms:500,end_ms:1500}),700);
   setTimeout(()=>ev({type:'session.output_transcript.delta',delta:'Two things are waiting for you.',start_ms:2000,end_ms:3500}),1800)},150)}
  async getStats(){return new Map()}
  close(){this.connectionState='closed';say('voice closed',{track:this.track&&this.track.readyState})}};
})();`;
const TALK = {
  talk_status: () => ({ready: true, limit: 600, warn: 540}),
  talk_start: () => ({id: 'feedfeedfeedfeed', via: 'live', gpt: true, voice: 'marin', per_use: false, languages: ['en'], limit: 1800, warn: 1740, main: true, ask_note: 'On it.', notes: {}}),
  talk_offer: () => ({sdp: 'v=0\r\n'}), talk_focus: () => ({ok: true}), talk_line: () => ({ok: true}), talk_end: () => ({ok: true}),
  talk_alive: () => ({}), app_push_register: () => ({registered: true, id: 'walk'}), talk_tool: () => ({output: {}}), talk_heard: () => ({ok: true}),
};

const read = req => new Promise(done => { const parts = []; req.on('data', c => parts.push(c)); req.on('end', () => done(Buffer.concat(parts))); });
const json = (res, o, status = 200) => { res.writeHead(status, {'Content-Type': 'application/json', 'Cache-Control': 'no-store'}); res.end(JSON.stringify(o)); };

// The sandbox's own answer, with the voice's stand-in added to the page and Talk marked as ready
function pass(req, res, body) {
  const url = new URL(req.url, `https://${MACHINE}`), home = url.pathname === '/', status = url.pathname === '/api/status';
  const headers = {...req.headers, host: `127.0.0.1:${SANDBOX_PORT}`};
  delete headers.cookie; delete headers['accept-encoding'];
  if (headers.origin) headers.origin = `http://127.0.0.1:${SANDBOX_PORT}`;
  if (home || status) { delete headers['if-none-match']; delete headers['if-modified-since']; }
  const up = request({host: '127.0.0.1', port: SANDBOX_PORT, method: req.method, path: req.url, headers}, async down => {
    const out = {...down.headers};
    if (!(home || status) || down.statusCode !== 200) { res.writeHead(down.statusCode, out); down.pipe(res); return; }
    let text = (await read(down)).toString();
    if (home) {
      const at = text.indexOf('<meta charset');  // the page has no <head> tag of its own
      if (at < 0) throw new Error('no place in the page for the voice');
      text = text.slice(0, at) + `<script>${VOICE}</script>` + text.slice(at);
    } else {
      try { const o = JSON.parse(text); if (o && o.suggestions) { o.talk_ready = true; if (o.notify) o.notify.app_push_ready = true; } text = JSON.stringify(o); } catch { /* as it came */ }
    }
    delete out['content-length']; delete out['transfer-encoding']; delete out.etag;
    res.writeHead(200, out); res.end(text);
  });
  up.on('error', e => { note('sandbox', {error: e.message}); if (!res.headersSent) json(res, {error: 'The sandbox does not answer'}, 502); });
  up.end(body);
}

const secure = createSecure({cert: readFileSync(WALK_CERT), key: readFileSync(WALK_KEY)}, async (req, res) => {
  const host = (req.headers.host || '').split(':')[0], url = new URL(req.url, `https://${host}`);
  if (host === ACCOUNT && url.pathname === '/article') {  // a web page to share from Safari
    res.writeHead(200, {'Content-Type': 'text/html'}).end('<!doctype html><meta name="viewport" content="width=device-width"><title>Ten seaside walks</title><body style="font:20px sans-serif;padding:2em 1em"><h1>Ten seaside walks</h1><p>A made-up article.</p>'); return;
  }
  if (host === ACCOUNT) {
    if (url.pathname !== '/open') { res.writeHead(404).end(); return; }
    challenge = url.searchParams.get('c');
    note('sign-in page', {to: url.searchParams.get('to'), challenge: !!challenge});
    const back = `${APP}://signed-in?u=${encodeURIComponent(`https://${MACHINE}/_machine/auth?t=${TOKEN}`)}`;
    res.writeHead(200, {'Content-Type': 'text/html'});
    res.end(`<!doctype html><meta name="viewport" content="width=device-width"><title>Sign in</title><body style="font:20px sans-serif;padding:3em 1em;text-align:center"><p>A made-up account</p><p><a href="${back}" role="button" style="display:block;padding:1em;background:#222;color:#fff">Sign in as Robin</a></p>`);
    return;
  }
  if (host === OPENAI) {
    if (url.pathname === '/done') {  // the real one redirects too
      note('chatgpt done'); redirected = Date.now(); res.writeHead(302, {Location: `http://127.0.0.1:${PORT}/auth/callback?code=walk&state=${STATE}`}).end(); return;
    }
    note('chatgpt page', {}); res.writeHead(200, {'Content-Type': 'text/html'});
    res.end(`<!doctype html><meta name="viewport" content="width=device-width"><title>Sign in</title><body style="font:20px sans-serif;padding:3em 1em;text-align:center"><p>A made-up ChatGPT</p><p><a href="/done" role="button" style="display:block;padding:1em;background:#222;color:#fff">Continue as Robin</a></p>`);
    return;
  }
  if (host !== MACHINE) { res.writeHead(421).end(); return; }
  if (url.pathname === '/_machine/auth') {
    const v = url.searchParams.get('v') || '', ok = url.searchParams.get('t') === TOKEN && !!challenge && createHash('sha256').update(v).digest('base64url') === challenge;
    note('back in the app', {verifier: ok});
    if (!ok) { res.writeHead(403).end(); return; }
    res.writeHead(302, {Location: '/', 'Set-Cookie': `${COOKIE}; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=86400`}).end();
    return;
  }
  if (!/Mozilla/.test(req.headers['user-agent'] || '')) note('the app itself asked', {path: url.pathname, signedIn: (req.headers.cookie || '').includes(COOKIE)});
  if (!(req.headers.cookie || '').includes(COOKIE)) { note('no sign-in', {path: url.pathname}); json(res, {error: 'Sign in'}, 401); return; }
  const body = await read(req);
  if (starting) {  // the page of a Machine that is still starting, at the Machine's own address; it asks again by itself
    if (url.pathname !== '/') { json(res, {error: 'Starting'}, 503); return; }
    note('starting page'); res.writeHead(200, {'Content-Type': 'text/html', 'Cache-Control': 'no-store'});
    res.end('<!doctype html><meta name="viewport" content="width=device-width"><meta http-equiv="refresh" content="3"><title>Starting</title><body style="font:20px sans-serif;padding:6em 1em;text-align:center"><p>Your Machine is starting</p>'); return;
  }
  if (url.pathname === '/walk/note') { try { const {what, ...more} = JSON.parse(body); if (what === 'sign-in answer') more.ms = Date.now() - redirected; note(String(what), more); } catch { /* not ours */ } json(res, {}); return; }
  if (url.pathname === '/walk/next') { json(res, {go: next}); next = ''; return; }
  if (url.pathname === '/api/notice') note('notice asked', {tag: url.searchParams.get('tag'), app: !/Mozilla/.test(req.headers['user-agent'] || '')});
  if (url.pathname === '/api/action') {
    let o = {}; try { o = JSON.parse(body); } catch { /* the sandbox says so */ }
    const a = o.args || {};
    if (!['talk_alive', 'card_chat', 'client_error'].includes(o.action)) note(`action ${o.action}`, {...(a.choice ? {choice: a.choice} : {}), ...(a.suggestion_id ? {todo: a.suggestion_id} : {}), ...(/^notify-/.test(a.decision_id || '') ? {by: 'notification'} : {})});
    if (/^notify-/.test(a.decision_id || '')) {
      note('press', {key: a.decision_id, answered: !deaf});
      if (deaf) {
        if (!lost) {
          lost = true;
          const headers = {...req.headers, host: `127.0.0.1:${SANDBOX_PORT}`, origin: `http://127.0.0.1:${SANDBOX_PORT}`};
          delete headers.cookie;
          request({host: '127.0.0.1', port: SANDBOX_PORT, method: 'POST', path: req.url, headers}, async down => note('the Machine took it', {status: down.statusCode, said: (await read(down)).toString().slice(0, 120)})).end(body);
        }
        json(res, {error: 'No answer'}, 503); return;
      }
    }
    if (o.action === 'talk_start' && a.old) { json(res, {error: 'The stand-in has one voice only'}, 400); return; }
    if (o.action === 'client_error') note('page error', {errors: JSON.stringify(a).slice(0, 600)});  // made-up data only
    if (TALK[o.action]) { json(res, TALK[o.action]()); return; }
  }
  pass(req, res, body);
});
secure.on('tlsClientError', e => note('certificate', {error: e.code || e.message}));
secure.listen(+WALK_PORT, WALK_HOST,  // macOS gives 443 without root only on every address
  () => note('ready', {port: +WALK_PORT}));

createServer(async (req, res) => {
  const url = new URL(req.url, 'http://127.0.0.1:8899'), q = url.searchParams;
  try {
    if (url.pathname === '/log') { json(res, log); return; }
    if (url.pathname === '/shot') {
      const n = (q.get('n') || 'shot').replace(/[^a-z0-9-]/g, '');
      await run('xcrun', ['simctl', 'io', WALK_DEVICE, 'screenshot', `${WALK_OUT}/${n}.png`]); json(res, {}); return;
    }
    if (url.pathname === '/chatgpt') {
      next = `https://${OPENAI}/oauth/authorize?client_id=walk&redirect_uri=${encodeURIComponent(`http://127.0.0.1:${PORT}/auth/callback`)}&state=${STATE}`; json(res, {}); return;
    }
    if (url.pathname === '/starting') { starting = q.get('on') === '1'; note('starting', {on: starting}); json(res, {}); return; }
    if (url.pathname === '/awake') { deaf = false; json(res, {}); return; }
    if (url.pathname === '/push') {  // the control plane's push for a to-do (mobile/README.md): a kind, an opaque id, fixed words
      const tag = q.get('tag'), file = `${WALK_OUT}/push.json`;
      deaf = q.get('own') === '1'; lost = false;
      // The lines the Notification Service extension adds from the Machine; simctl's push doesn't run it
      const lines = deaf ? {events: {failed: 'Couldn’t reach your Machine. Open the app to try again.', waiting: 'Your Machine didn’t answer yet. I’ll keep trying.', done: 'Marked it done'}} : {};
      writeFileSync(file, JSON.stringify({aps: {alert: {title: 'The Machine', body: 'New to-do'}, sound: 'default', 'mutable-content': 1, category: 'machine.todo'}, tag, kind: 'todo', ...lines}));
      await run('xcrun', ['simctl', 'push', WALK_DEVICE, APP, file]); note('push', {tag}); json(res, {}); return;
    }
    json(res, {}, 404);
  } catch (e) { note('tool', {path: url.pathname, error: String(e.stderr || e.message).slice(0, 300)}); json(res, {error: 'failed'}, 500); }
}).listen(8899, '127.0.0.1');
process.on('SIGTERM', () => { writeFileSync(`${WALK_OUT}/log.json`, JSON.stringify(log, null, 1)); process.exit(0); });
