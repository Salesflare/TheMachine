// Fast browser steps (openclaw-plugin/fast-browser.ts) timed on a fixed set of realistic tasks: a form, a multi-page
// wizard, a search and its result, and a page that loads slowly. The pages are served from here on loopback; Chromium
// comes fenced from tests/browser.mjs; the browser tool's snapshot and actions are played by Playwright's own AI snapshot
// and its aria-ref locators, as OpenClaw's browser tool does, with a fixed delay per call for the Gateway's round trip.
// The step model is a real one, on any OpenAI-compatible Responses API (OPENAI_BASE_URL, OPENAI_API_KEY).
//
//   node tests/fast-browser-bench.mjs                             5 runs of every task, GPT-6.1 Terra without reasoning
//   node tests/fast-browser-bench.mjs --runs 7 --only wizard,search --model gpt-6.2-sol --effort low --json out.json
//   node tests/fast-browser-bench.mjs --variant before,after      runs interleaved per variant, runStep gets it as `variant`
//                                                                (a trial's switch in a local change; main has none)
//
// Per task and in all: the median wall time, model calls, wasted rounds and tokens, and how many runs reached the goal
// (the page checked after the step, and the step said done).
import {createServer} from 'node:http';
import {writeFile} from 'node:fs/promises';
const {chromium} = await import('./browser.mjs');
const {runStep, USAGE} = await import('../openclaw-plugin/fast-browser.ts');

const arg = (name, fallback) => { const i = process.argv.indexOf('--' + name); return i > 0 ? process.argv[i + 1] : fallback; };
const RUNS = Number(arg('runs', 5)), MODEL = arg('model', 'gpt-6.1-terra'), EFFORT = arg('effort', 'none');
const GATEWAY_MS = Number(arg('gateway-ms', 100)), VARIANTS = arg('variant', 'baseline').split(','), ONLY = arg('only', '');
const sleep = ms => new Promise(r => setTimeout(r, ms));

// The pages. Server delays stand for a real site's: each wizard page and the product page take 400 ms, the search 700 ms,
// the settings 1.5 s to load and 600 ms to save.
const page = (title, body, script = '') => `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>${title}</title></head><body>${body}${script ? `<script>${script}</script>` : ''}</body></html>`;
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const hidden = q => [...q].filter(([k]) => !['go'].includes(k)).map(([k, v]) => `<input type="hidden" name="${esc(k)}" value="${esc(v)}">`).join('');
const PAGES = {
  '/form': () => page('Contact us', `<h1>Contact us</h1><form onsubmit="event.preventDefault();document.body.innerHTML='<p>Sent</p>'">
    <p><label>Full name <input name="name" required></label></p><p><label>Email <input name="email" type="email" required></label></p>
    <p><label>Company <input name="company"></label></p>
    <p><label>Topic <select name="topic"><option>Sales</option><option>Billing</option><option>Support</option></select></label></p>
    <fieldset><legend>Plan</legend><label><input type="radio" name="plan" value="Starter" checked> Starter</label><label><input type="radio" name="plan" value="Team"> Team</label></fieldset>
    <p><label><input type="checkbox" name="news"> Send me the newsletter</label></p>
    <p><label>Message <textarea name="message"></textarea></label></p><button>Send message</button></form>`),
  '/wizard/1': () => page('Checkout: your name', `<h1>Checkout, step 1 of 3: your name</h1><form action="/wizard/2">
    <p><label>First name <input name="first" required></label></p><p><label>Last name <input name="last" required></label></p><button>Next</button></form>`),
  '/wizard/2': q => page('Checkout: address', `<h1>Checkout, step 2 of 3: shipping address</h1><form action="/wizard/3">${hidden(q)}
    <p><label>Street <input name="street" required></label></p><p><label>City <input name="city" required></label></p>
    <p><label>Country <select name="country"><option>Belgium</option><option>France</option><option>Netherlands</option></select></label></p>
    <button>Next</button></form>`),
  '/wizard/3': q => page('Checkout: delivery', `<h1>Checkout, step 3 of 3: delivery</h1><form action="/wizard/review">${hidden(q)}
    <fieldset><legend>Delivery</legend><label><input type="radio" name="delivery" value="Standard" checked> Standard (3-5 days)</label>
    <label><input type="radio" name="delivery" value="Express"> Express (next day)</label></fieldset><button>Next</button></form>`),
  '/wizard/review': q => page('Checkout: review', `<h1>Review your order</h1><dl>${[...q].map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl>
    <button>Place order</button>`),
  '/search': () => page('Shop search', `<h1>Find a product</h1><form id="f"><input type="search" aria-label="Search products" name="q"> <button>Search</button></form><div id="out" aria-live="polite"></div>`,
    `f.onsubmit = async e => { e.preventDefault(); out.innerHTML = '<p role="status">Searching…</p>';
      const items = await (await fetch('/api/search?q=' + encodeURIComponent(f.q.value))).json();
      out.innerHTML = '<h2>' + items.length + ' results</h2><ul>' + items.map(i => '<li><a href="/product/' + i.id + '">' + i.name + '</a></li>').join('') + '</ul>'; };`),
  '/home': () => page('Account', `<h1>Your account</h1><nav><a href="/orders">Orders</a> <a href="/settings">Settings</a> <a href="/help">Help</a></nav><p>Welcome back.</p>`),
  '/settings': () => page('Settings', `<h1>Settings</h1><div id="box"><p role="status">Loading settings…</p></div>`,
    `setTimeout(() => { box.innerHTML = '<form id="s"><p><label>Language <select name="lang"><option>English</option><option>Dutch</option><option>French</option></select></label></p>'
      + '<p><label>Time zone <select name="tz"><option>Europe/Brussels</option><option>Europe/London</option></select></label></p>'
      + '<p><label><input type="checkbox" role="switch" name="weekly"> Email me a weekly summary</label></p><button>Save changes</button><p id="msg" role="status"></p></form>';
      s.onsubmit = e => { e.preventDefault(); msg.textContent = 'Saving…'; setTimeout(() => { msg.textContent = 'Settings saved: ' + s.lang.value + ', weekly summary ' + (s.weekly.checked ? 'on' : 'off'); }, 600); }; }, 1500);`),
};
const PRODUCTS = [['blue-kettle-17', 'Blue Kettle 1.7 L, steel'], ['blue-kettle-1', 'Blue Kettle 1 L, glass'], ['kettle-descaler', 'Kettle descaler, 4 tablets'], ['blue-mug', 'Blue mug, set of 2']];
const DELAY = {'/wizard/2': 400, '/wizard/3': 400, '/wizard/review': 400, '/api/search': 700, '/product': 400};

function serve() {
  const server = createServer(async (req, res) => {
    const url = new URL(req.url, 'http://bench.invalid');
    const wait = DELAY[url.pathname] ?? DELAY['/' + url.pathname.split('/')[1]] ?? 0;
    if (wait) await sleep(wait);
    if (url.pathname === '/api/search') {
      const words = (url.searchParams.get('q') || '').toLowerCase().split(/\s+/).filter(Boolean);
      res.setHeader('Content-Type', 'application/json');
      return res.end(JSON.stringify(PRODUCTS.filter(([, name]) => words.some(w => name.toLowerCase().includes(w))).map(([id, name]) => ({id, name}))));
    }
    const product = PRODUCTS.find(([id]) => url.pathname === '/product/' + id);
    const html = product ? page(product[1], `<h1>${product[1]}</h1><p>In stock.</p><button>Add to cart</button>`) : PAGES[url.pathname]?.(url.searchParams);
    res.statusCode = html ? 200 : 404;
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    res.end(html || page('Not found', '<h1>Not found</h1>'));
  });
  return new Promise(r => server.listen(0, '127.0.0.1', () => r(server)));
}

// The tasks: where they start, the goal as a run would write it, and what the page must show after the step
const TASKS = {
  form: {start: '/form', goal: 'Fill in the contact form: full name "Ada Example", email "ada@example.com", company "Example Labs", topic Billing, plan Team, tick "Send me the newsletter", message "Please send the March invoice again." Stop before Send message.',
    check: p => p.evaluate(() => { const f = document.forms[0]; return !!f && f.name.value === 'Ada Example' && f.email.value === 'ada@example.com' && f.company.value === 'Example Labs'
      && f.topic.value === 'Billing' && f.plan.value === 'Team' && f.news.checked && f.message.value === 'Please send the March invoice again.'; })},
  wizard: {start: '/wizard/1', goal: 'Go through the checkout: first name "Ada", last name "Example", street "Main Street 1", city "Ghent", country Belgium, delivery Express. Stop on the review page, before Place order.',
    check: async p => { const u = new URL(p.url()); const q = u.searchParams;
      return u.pathname === '/wizard/review' && q.get('first') === 'Ada' && q.get('last') === 'Example' && q.get('street') === 'Main Street 1' && q.get('city') === 'Ghent'
        && q.get('country') === 'Belgium' && q.get('delivery') === 'Express'; }},
  search: {start: '/search', goal: 'Search the shop for "blue kettle" and open the result "Blue Kettle 1.7 L, steel".',
    check: async p => new URL(p.url()).pathname === '/product/blue-kettle-17'},
  settings: {start: '/home', goal: 'Open Settings, set the language to Dutch, turn on "Email me a weekly summary" and save the changes.',
    check: p => p.evaluate(() => document.getElementById('msg')?.textContent === 'Settings saved: Dutch, weekly summary on')},
};

// The browser tool's /snapshot and /act on one Playwright page, each after the Gateway's round trip
function toolFor(p) {
  return async request => {
    await sleep(GATEWAY_MS);
    if (request.path === '/snapshot') return {ok: true, url: p.url(), snapshot: await p.ariaSnapshot({mode: 'ai', timeout: 10000})};
    const b = request.body, at = p.locator(`aria-ref=${b.ref}`);
    if (b.kind === 'click') await at.click({timeout: 8000});
    else if (b.kind === 'type') await at.fill(b.text, {timeout: 8000});
    else if (b.kind === 'select') await at.selectOption(b.values, {timeout: 8000});
    else if (b.kind === 'wait') await sleep(b.timeMs || 0);
    return {ok: true};
  };
}

// The step model on a Responses API, asked as stepModelCall asks it: the schema strict, the model's effort
async function model({system, input, schema, attempt}) {
  const base = (process.env.OPENAI_BASE_URL || 'https://api.openai.com/v1').replace(/\/$/, '');
  const body = {model: MODEL, instructions: system, input: [{role: 'user', content: input}], max_output_tokens: 2000,
    ...(attempt ? {} : {reasoning: {effort: EFFORT}, text: {format: {type: 'json_schema', name: 'browser_step', schema, strict: true}}})};
  const res = await fetch(base + '/responses', {method: 'POST', signal: AbortSignal.timeout(30000),
    headers: {'Content-Type': 'application/json', Authorization: process.env.OPENAI_API_KEY || ''}, body: JSON.stringify(body)});
  const data = await res.json();
  if (!res.ok) throw new Error(`model ${res.status}: ${data?.error?.message || ''}`.slice(0, 200));
  const text = (data.output || []).flatMap(o => o.content || []).filter(c => c.type === 'output_text').map(c => c.text).join('');
  const answer = JSON.parse(text);
  answer[USAGE] = {input: data.usage?.input_tokens || 0, output: data.usage?.output_tokens || 0};
  return answer;
}

const median = xs => { const s = [...xs].sort((a, b) => a - b); return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : null; };

export {model, toolFor, MODEL};

if (import.meta.main) {
const server = await serve(), origin = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
const rows = [];
try {
  const names = Object.keys(TASKS).filter(n => !ONLY || ONLY.split(',').includes(n));
  for (let run = 0; run < RUNS; run++) {
    // interleaved, so a slow minute on the model's side lands on every task and variant alike
    for (const name of names) for (const variant of VARIANTS) {
      const task = TASKS[name], context = await browser.newContext(), p = await context.newPage();
      await p.goto(origin + task.start);
      const started = performance.now();
      let result;
      try { result = await runStep({goal: task.goal, targetId: 'T1', browser: toolFor(p), model, variant}); }
      catch (e) { result = {status: 'error', reason: String(e?.message || e).slice(0, 160), timings: {}}; }
      const wall = Math.round(performance.now() - started);
      // a save or a load the step started may still be landing, as when the run looks at the page after the step
      let reached = false;
      for (const until = Date.now() + 2000; !reached && Date.now() < until; await sleep(100)) reached = await task.check(p).catch(() => false);
      const t = result.timings || {};
      const row = {task: name, run, variant, model: MODEL, wall_ms: wall, status: result.status, reason: result.reason, reached,
        success: reached && result.status === 'done', rounds: t.rounds, model_calls: t.model_calls, wasted: t.wasted_rounds,
        snapshot_ms: t.snapshot_ms, model_ms: t.model_ms, action_ms: t.action_ms, tokens: (t.tokens?.input || 0) + (t.tokens?.output || 0), extra: result.extra};
      rows.push(row);
      console.error(JSON.stringify(row));
      await context.close();
    }
  }
} finally {
  await browser.close();
  server.close();
}
// Per variant and task the medians; "all" adds up the tasks' medians (one pass through every task) and their successes
const KEYS = ['wall_ms', 'model_calls', 'wasted', 'tokens', 'model_ms', 'snapshot_ms'];
const summary = {};
for (const variant of VARIANTS) {
  const tasks = {}, of = rows.filter(r => r.variant === variant);
  for (const name of new Set(of.map(r => r.task))) {
    const mine = of.filter(r => r.task === name);
    tasks[name] = {runs: mine.length, success: mine.filter(r => r.success).length, reached: mine.filter(r => r.reached).length,
      ...Object.fromEntries(KEYS.map(k => [k, median(mine.map(r => r[k] ?? 0))]))};
  }
  tasks.all = {runs: of.length, success: of.filter(r => r.success).length, reached: of.filter(r => r.reached).length,
    ...Object.fromEntries(KEYS.map(k => [k, Object.values(tasks).reduce((s, t) => s + t[k], 0)]))};
  summary[variant] = tasks;
}
for (const [variant, tasks] of Object.entries(summary)) for (const [name, t] of Object.entries(tasks)) {
  console.log(`${variant.padEnd(16)} ${name.padEnd(9)} ${t.success}/${t.runs} ok  ${String(Math.round(t.wall_ms)).padStart(6)} ms  ${String(t.model_calls).padStart(4)} calls  `
    + `${String(t.wasted).padStart(3)} wasted  ${String(Math.round(t.tokens)).padStart(6)} tokens`);
}
const out = arg('json', '');
if (out) await writeFile(out, JSON.stringify({variants: VARIANTS, model: MODEL, effort: EFFORT, gateway_ms: GATEWAY_MS, summary, rows}, null, 1));
}
