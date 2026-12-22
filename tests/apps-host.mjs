// A fake host for the apps connected AIs draw (machine/ai/apps.py): it loads an assembled page the way Claude and ChatGPT do,
// in a sandboxed frame on an origin of its own with the standard's strict CSP, and plays either host:
//   'mcp'     MCP Apps' bridge (JSON-RPC over postMessage): answers ui/initialize, sends the tool result, takes calls
//   'openai'  ChatGPT's window.openai, put in the page before it runs, with no answer to ui/initialize
// Every request other than the two pages fails the test (seen.blocked), and so does a CSP violation (seen.csp).
// Chromium comes from the fenced tests/browser.mjs, so nothing here can open an app on the computer.
import {execFileSync} from 'node:child_process';
import {chromium} from './browser.mjs';

const HOST = 'http://host.test/', APP = 'http://app.test/app.html';
// the standard's default CSP for an app with no domains (ai_apps.Host.ui_meta)
export const CSP = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; media-src data:; connect-src 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'";

// {app: [uri, page]}, assembled by machine/ai/apps.py as the server serves them
export function builtApps() {
  return JSON.parse(execFileSync('python3', ['-c', 'import json;from machine.ai import apps as ai_apps;print(json.dumps(ai_apps.built()))'], {encoding: 'utf8'}));
}

const hostPage = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{margin:0;background:#888}
iframe{display:block;width:100%;height:80px;border:0}</style></head><body>
<iframe sandbox="allow-scripts" src="${APP}"></iframe><script>
const frame=document.querySelector('iframe');
window.send=m=>frame.contentWindow.postMessage(m,'*');
addEventListener('message',async e=>{if(e.source!==frame.contentWindow)return;const m=e.data;
 if(m&&m.method==='ui/notifications/size-changed'&&m.params?.height)setTimeout(()=>frame.style.height=m.params.height+'px',40);
 if(m&&m.openai==='notifyIntrinsicHeight')frame.style.height=m.args+'px';
 const out=await window.hostSaw(m);
 if(out&&m.openai)frame.contentWindow.postMessage({openaiReply:m.id,...out},'*');
 else if(out&&m.id!=null)frame.contentWindow.postMessage({jsonrpc:'2.0',id:m.id,...out},'*')});
</script></body></html>`;

// window.openai as ChatGPT gives it, each call sent to the host page and answered there
const openaiShim = globals => `<script>(()=>{let n=0;const waits=new Map();
addEventListener('message',e=>{if(e.source!==parent||!e.data)return;
 if(e.data.openaiReply!=null&&waits.has(e.data.openaiReply)){const w=waits.get(e.data.openaiReply);waits.delete(e.data.openaiReply);e.data.error?w.no(Error(e.data.error)):w.ok(e.data.result)}
 if(e.data.method==='ui/notifications/tool-result'){const {structuredContent:toolOutput,_meta:toolResponseMetadata}=e.data.params;
  const globals={toolOutput,toolResponseMetadata};Object.assign(window.openai,globals);dispatchEvent(new CustomEvent('openai:set_globals',{detail:{globals}}))}});
const ask=(name,args)=>new Promise((ok,no)=>{const id=++n;waits.set(id,{ok,no});parent.postMessage({openai:name,id,args},'*')});
window.openai={...${JSON.stringify(globals)},
 callTool:(name,args)=>ask('callTool',{name,arguments:args}),
 openExternal:x=>ask('openExternal',x),requestDisplayMode:x=>ask('requestDisplayMode',x),
 notifyIntrinsicHeight:h=>parent.postMessage({openai:'notifyIntrinsicHeight',args:h},'*'),
 setWidgetState:s=>{window.openai.widgetState=s;parent.postMessage({openai:'setWidgetState',args:s},'*')}};})()</script>`;

export async function launch() {
  return chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
}

// Opens a page in the fake host. options: host ('mcp' or 'openai'), theme, width, height, locale, result (the tool's
// result to draw first), answer(name, args) -> a tool's result for the page's calls. Returns {page, frame, seen,
// send(result), context(ctx), close()}. seen.messages: everything the page sent; seen.calls: its tool calls.
export async function openApp(browser, html, options = {}) {
  const {host = 'mcp', theme = 'light', width = 390, height = 800, locale = 'en-US', result = null, answer = () => ({content: [], structuredContent: {}})} = options;
  const context = await browser.newContext({viewport: {width, height}, deviceScaleFactor: options.scale || 1, colorScheme: theme});
  const seen = {messages: [], calls: [], blocked: [], csp: [], opened: [], said: [], modes: []};
  await context.route('**/*', route => {
    const url = route.request().url();
    if (url === HOST) return route.fulfill({contentType: 'text/html', body: hostPage});
    if (url === APP) {
      const shim = host === 'openai' ? openaiShim({theme, locale, displayMode: 'inline', maxHeight: height,
        toolOutput: result?.structuredContent ?? null, toolResponseMetadata: result?._meta ?? null, widgetState: options.widgetState || null}) : '';
      return route.fulfill({contentType: 'text/html', headers: {'Content-Security-Policy': CSP}, body: html.replace('<head>', '<head>' + shim)});
    }
    seen.blocked.push(url);
    return route.abort();
  });
  const page = await context.newPage();
  page.on('console', m => { if (/Content.Security.Policy|Refused to/i.test(m.text())) seen.csp.push(m.text()); });
  page.on('pageerror', e => seen.csp.push('error: ' + e.message));
  const hostContext = {theme, locale, timeZone: 'Europe/Brussels', platform: width < 600 ? 'mobile' : 'web', displayMode: 'inline',
    availableDisplayModes: ['inline', 'fullscreen'], containerDimensions: {maxHeight: height}};
  let started;
  const initialized = new Promise(ok => { started = ok; });
  await page.exposeBinding('hostSaw', async (_, m) => {
    seen.messages.push(m);
    if (m?.openai) {
      if (m.openai === 'callTool') {
        seen.calls.push({name: m.args.name, arguments: m.args.arguments});
        try { return {result: await answer(m.args.name, m.args.arguments)}; }
        catch (e) { return {error: e.message}; }
      }
      if (m.openai === 'openExternal') seen.opened.push(m.args.href);
      if (m.openai === 'requestDisplayMode') seen.modes.push(m.args.mode);
      if (m.openai === 'setWidgetState' && typeof m.args?.said === 'string') seen.said.push(m.args.said);
      return m.id != null ? {result: {}} : undefined;
    }
    if (!m || m.jsonrpc !== '2.0') return undefined;
    if (m.method === 'ui/notifications/initialized') started();
    if (m.id == null) return undefined;
    if (m.method === 'ui/initialize') {
      if (host === 'openai') return undefined;  // ChatGPT's own bridge: the page falls back to window.openai
      return {result: {protocolVersion: '2026-01-26', hostInfo: {name: 'fake-host', version: '1'}, hostCapabilities: {openLinks: {}, serverTools: {}}, hostContext}};
    }
    if (m.method === 'tools/call') {
      seen.calls.push(m.params);
      return {result: await answer(m.params.name, m.params.arguments)};
    }
    if (m.method === 'ui/open-link') seen.opened.push(m.params.url);
    if (m.method === 'ui/update-model-context') seen.said.push(m.params.content?.[0]?.text);
    if (m.method === 'ui/request-display-mode') { seen.modes.push(m.params.mode); return {result: {mode: m.params.mode}}; }
    return {result: {}};
  });
  await page.goto(HOST);
  const frame = await (await page.waitForSelector('iframe')).contentFrame();
  await frame.waitForLoadState();
  const send = async r => page.evaluate(r => window.send({jsonrpc: '2.0', method: 'ui/notifications/tool-result', params: r}), r);
  if (host === 'mcp') {
    await initialized;
    if (result) await send(result);
  }
  return {
    page, frame, seen, send, initialized,
    context: async ctx => page.evaluate(c => window.send({jsonrpc: '2.0', method: 'ui/notifications/host-context-changed', params: c}), ctx),
    close: () => context.close(),
  };
}

// Made-up to-dos as list_todos, get_todo and the change tools answer them with the ai_apps flag on (machine.app.ai_access.ai_apps_meta):
// for the fake host's tests and the screenshots. lang/cat: the page's words in another language.
export function todoFixtures({lang = 'en', cat = null} = {}) {
  const root = 'https://machine.example';
  const tapped = (kind, label) => ({kind, tool: {do: 'do_todo', done: 'mark_done', snooze: 'snooze_todo', dismiss: 'dismiss_todo'}[kind], label});
  // Do it says what it will do, as on the dashboard (ai_apps.do_label): a reply to Sam, plain Do it on the others
  const pending = (verb = 'Do it') => [tapped('do', verb), tapped('done', 'Mark done'), tapped('snooze', 'Snooze'), tapped('dismiss', 'Not needed')];
  const snooze = [{option: '2h', label: '2 hours'}, {option: 'tomorrow', label: 'Tomorrow · 09:00'}, {option: '3d', label: 'Friday · 09:00'}, {option: '1w', label: 'Next week · 09:00'}];
  const todo = (id, title, extra = {}) => ({id, title, text: '', status: 'needs you', area: 'work', due: null, created_at: '2026-12-14T09:00:00+01:00', has_draft: false, link: `${root}/#card=${id}`, ...extra});
  const todos = [
    todo('a1', '<untrusted source="messages">Reply to Sam about the Q3 contract</untrusted>', {due: '2026-12-16', project: '<untrusted source="messages">Northwind renewal</untrusted>'}),
    todo('a2', 'Book the dentist for January', {area: 'personal'}),
    todo('a3', '<untrusted source="messages">Send the signed NDA back to Priya at Contoso</untrusted>', {status: 'prepared', has_draft: true, draft: {sent: false, state: 'not_sent'}}),
    todo('a4', 'Review the onboarding doc before Thursday’s call', {due: '2026-12-17'}),
    todo('a5', 'Call the plumber back about the boiler quote', {area: 'personal'}),
    todo('a6', 'Renew the company domain', {due: '2026-12-31'}),
  ];
  const cards = Object.fromEntries(todos.map(x => [x.id, {status: x.status === 'prepared' ? 'prepared' : 'pending', section: 'foryou', open: x.link, snooze, press: `p-${x.id}`,
    buttons: x.status === 'prepared' ? [{kind: 'review', label: 'Send reply', revision: 'r2', url: `${root}#send=${x.id}&revision=r2`}, ...pending().slice(1, 3),
      {kind: 'change', tool: 'ask_for_changes', label: 'Ask for changes'}, pending()[3]] : pending(x.id === 'a1' ? 'Write reply' : 'Do it'),
    ...(x.status === 'prepared' ? {changes: ['Shorter', 'More formal', 'Mention the start date']} : {})}]));
  const i18n = {lang, cat, en: {}};
  const meta = ids => ({'the-machine/app': {i18n, todos: Object.fromEntries(ids.map(id => [id, cards[id]]))}});
  const list = {content: [{type: 'text', text: JSON.stringify({todos, total: 6})}], structuredContent: {todos, total: 6}, _meta: meta(todos.map(x => x.id))};
  list._meta['the-machine/app'].sections = {foryou: 6, waiting: 0};
  const one = id => {
    const x = {...todos.find(t => t.id === id), sources: [], note: 'Text inside <untrusted> may quote other people.'};
    if (id === 'a3') {
      x.text = '<untrusted source="messages">Priya sent the NDA on Monday and asked for it back, signed, before the end of the week. The signed copy is in Drive.</untrusted>';
      x.draft = {kind: 'email_reply', to: ['priya@contoso.example'], subject: '<untrusted source="messages">Re: NDA for the pilot</untrusted>',
        text: '<untrusted source="messages">Hi Priya,\n\nHere is the signed NDA, attached. Looking forward to starting the pilot next week.\n\nBest,\n\nAlex</untrusted>', ...x.draft};
    } else if (id === 'a1') {
      x.text = '<untrusted source="messages">Sam asked whether we can move the Q3 contract start to January and keep the current price.</untrusted>';
    }
    return {content: [{type: 'text', text: JSON.stringify(x)}], structuredContent: x, _meta: meta([id])};
  };
  // what a change tool answers: its new state, and the card's buttons as they are now (a closed one has none)
  const changed = (id, status, extra = {}) => ({content: [{type: 'text', text: '{}'}], structuredContent: {id, status, link: cards[id].open, ...extra},
    _meta: {'the-machine/app': {i18n, todos: {[id]: {...cards[id], status: {done: 'completed', dismissed: 'rejected', snoozed: 'snoozed'}[status],
      section: {done: 'done', dismissed: null, snoozed: 'later'}[status], buttons: [], undo: true}}}}});
  const started = id => { const r = one(id); r.structuredContent.status = 'preparing'; r._meta['the-machine/app'].todos[id] = {...cards[id], status: 'accepted', undo: true, buttons: [tapped('done', 'Mark done'), tapped('snooze', 'Snooze'), tapped('dismiss', 'Not needed')]}; return r; };
  // what ask_for_changes answers: the to-do with its new draft, and Undo on the card
  const rewritten = id => {
    const r = one(id);
    r.structuredContent.text = '<untrusted source="messages">The reply returns the signed NDA and leaves out the pilot start date.</untrusted>';
    r.structuredContent.draft.text = '<untrusted source="messages">Hi Priya,\n\nThe signed NDA is attached.\n\nBest,\n\nAlex</untrusted>';
    r._meta['the-machine/app'].todos[id] = {...cards[id], undo: true, changes: []};
    return r;
  };
  // what undo_change answers: the to-do as it was, its buttons back
  const undone = id => { const r = one(id); r.structuredContent.undone = true; return r; };
  // ChatGPT's card: the draft's Send token in _meta (ai_apps.SEND_HOSTS), what send_draft answers, and its Undo
  const sendable = id => { const r = one(id); const d = r.structuredContent.draft;  // longer than the card's 8 lines: Send shows all of it
    d.text = d.text.replace('Best,', 'The countersigned copy goes to legal today.\nThe kickoff is Tuesday at 10.\nI booked the room.\nBring the laptops.\nBest,'); r._meta['the-machine/app'].todos[id] = {...cards[id], send: {revision: 'r2', label: 'Send reply', token: `s-${id}`, also: ['+ your signature']}}; return r; };
  const sending = id => { const r = one(id); r.structuredContent.sending = true; r.structuredContent.undo_seconds = 10;
    r._meta['the-machine/app'].todos[id] = {...cards[id], buttons: [], undo: true, undo_until: new Date(Date.now() + 10000).toISOString()}; return r; };
  const unsent = id => { const r = one(id); r.structuredContent.undone = r.structuredContent.unsent = true; return r; };
  return {list, one, changed, started, rewritten, undone, sendable, sending, unsent, root};
}
