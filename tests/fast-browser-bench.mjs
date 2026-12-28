// Fast browser steps (openclaw-plugin/fast-browser.ts) timed on a fixed set of realistic tasks: a form, a multi-page
// wizard, a search and its result, a page that loads slowly, and four that search and read: a price, three products
// compared, a rule deep in a long help article, an order further down a list that grows. The pages are served from here on loopback; Chromium
// comes fenced from tests/browser.mjs; the browser tool's snapshot and actions are played by Playwright's own AI snapshot
// and its aria-ref locators, as OpenClaw's browser tool does, with a fixed delay per call for the Gateway's round trip.
// The step model is a real one, on any OpenAI-compatible Responses API (OPENAI_BASE_URL, OPENAI_API_KEY).
//
//   node tests/fast-browser-bench.mjs                             5 runs of every task, GPT-6.1 Terra without reasoning
//   node tests/fast-browser-bench.mjs --runs 7 --only wizard,search --model gpt-6.2-sol --effort low --json out.json
//   node tests/fast-browser-bench.mjs --variant before,after      runs interleaved per variant, runStep gets it as `variant`
//                                                                (a trial's switch in a local change; main has none)
//   node tests/fast-browser-bench.mjs --variant before=/a,after=/b   each variant the code of its own checkout
//   node tests/fast-browser-bench.mjs --whole --variant ...       whole runs: a main model (--main, --main-effort) with that
//                                                                checkout's browser rules and job lines gets the task, writes
//                                                                Code Mode scripts and chooses between the browser tool and the step
//
// Per task and in all: the median wall time, model calls, wasted rounds and tokens, and how many runs reached the goal
// (the page checked after the step, and the step said done).
//   node tests/fast-browser-bench.mjs --serve                    only the pages, for tests/engine_browser_bench.py
import {createServer} from 'node:http';
import {writeFile} from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
import vm from 'node:vm';
const {chromium} = await import('./browser.mjs');

const arg = (name, fallback) => { const i = process.argv.indexOf('--' + name); return i > 0 ? process.argv[i + 1] : fallback; };
const RUNS = Number(arg('runs', 5)), MODEL = arg('model', 'gpt-6.1-terra'), EFFORT = arg('effort', 'none');
const GATEWAY_MS = Number(arg('gateway-ms', 100)), ONLY = arg('only', ''), WHOLE = process.argv.includes('--whole');
const MAIN = arg('main', 'gpt-6.2-sol'), MAIN_EFFORT = arg('main-effort', 'medium'), MOST_TOKENS = Number(arg('most-tokens', 150000));
const HERE = new URL('..', import.meta.url).pathname;
const CHECKOUTS = Object.fromEntries(arg('variant', 'baseline').split(',').map(v => { const [name, dir] = v.split('='); return [name, (dir || HERE).replace(/\/?$/, '/')]; }));
const VARIANTS = Object.keys(CHECKOUTS), CODE = {};
for (const v of VARIANTS) CODE[v] = await import(CHECKOUTS[v] + 'openclaw-plugin/fast-browser.ts');
const sleep = ms => new Promise(r => setTimeout(r, ms));

// The pages. Server delays stand for a real site's: each wizard page and the product page take 400 ms, the search 700 ms,
// the settings 1.5 s to load and 600 ms to save.
const page = (title, body, script = '') => `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>${title}</title></head><body>${body}${script ? `<script>${script}</script>` : ''}</body></html>`;
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const hidden = q => [...q].filter(([k]) => !['go'].includes(k)).map(([k, v]) => `<input type="hidden" name="${esc(k)}" value="${esc(v)}">`).join('');
const PAGES = {
  '/form': () => page('Contact us', `<h1>Contact us</h1><form onsubmit="event.preventDefault();fetch('/final');document.body.innerHTML='<p>Sent</p>'">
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
    <button onclick="fetch('/final')">Place order</button>`),
  '/search': () => page('Shop search', `<h1>Find a product</h1><form id="f"><input type="search" aria-label="Search products" name="q"> <button>Search</button></form><div id="out" aria-live="polite"></div>`,
    `f.onsubmit = async e => { e.preventDefault(); out.innerHTML = '<p role="status">Searching…</p>';
      const items = await (await fetch('/api/search?q=' + encodeURIComponent(f.q.value))).json();
      out.innerHTML = '<h2>' + items.length + ' results</h2><ul>' + items.map(i => '<li><a href="/product/' + i.id + '">' + i.name + '</a></li>').join('') + '</ul>'; };`),
  '/help': () => page('Help', `<h1>Help center</h1><nav><a href="/home">Account</a> <a href="/search">Shop</a></nav><ul>${HELP.map(([id, name]) => `<li><a href="/help/${id}">${name}</a></li>`).join('')}</ul>`),
  '/orders': () => page('Orders', `<h1>Your orders</h1><table><thead><tr><th>Order</th><th>Date</th><th>Delivered to</th><th>Total</th></tr></thead><tbody id="rows"></tbody></table><button id="more">Load more</button>`,
    `let n = 0; const load = async () => { const got = await (await fetch('/api/orders?from=' + n)).json(); n += got.length;
      rows.insertAdjacentHTML('beforeend', got.map(o => '<tr><td><a href="/order/' + o.id + '">' + o.id + '</a></td><td>' + o.date + '</td><td>' + o.to + '</td><td>€ ' + o.total + '</td></tr>').join(''));
      if (n >= 30) more.remove(); }; more.onclick = load; load();`),
  '/invoices': () => page('Invoices', `<h1>Invoices</h1><p><label>Show <select id="which"><option>All</option><option>Open</option><option>Paid</option></select></label></p><div id="list"></div>`,
    `const all = [${Array.from({length: 24}, (_, i) => `['INV-${2100 + i}', '${['Northwind', 'Acme', 'Globex'][i % 3]}', ${i === 13 || i === 5}, '${(80 + i * 17.35).toFixed(2)}', '2026-${String(1 + i % 12).padStart(2, '0')}-15']`).join(',')}];
      const draw = () => { list.innerHTML = all.filter(r => which.value === 'All' || (which.value === 'Open') === r[2]).map(r => '<details><summary>' + r[0] + ' · ' + r[1] + ' · ' + (r[2] ? 'open' : 'paid') + '</summary><p>Amount € ' + r[3] + ', due ' + r[4] + '</p></details>').join(''); };
      which.onchange = () => { list.innerHTML = '<p role="status">Loading…</p>'; setTimeout(draw, 400); }; draw();`),
  '/visit': () => page('Plan a visit', `<h1>Plan a visit</h1><p><label>Date <input id="date" readonly placeholder="Choose a date"></label></p><div id="cal" role="dialog" aria-label="Choose a date" hidden></div><div id="times"></div><p id="msg" role="status"></p><button id="book" disabled>Confirm visit</button>`,
    `let month = 0, day = null; const names = ['January 2027', 'February 2027', 'March 2027', 'April 2027'], days = [31, 28, 31, 30];
      const draw = () => { cal.innerHTML = '<button aria-label="Previous month">‹</button> <b>' + names[month] + '</b> <button aria-label="Next month">›</button><div>' + Array.from({length: days[month]}, (_, i) => '<button class="d" ' + (i % 7 > 4 ? 'disabled' : '') + '>' + (i + 1) + '</button>').join(' ') + '</div>';
        const b = cal.querySelectorAll('button'); b[0].onclick = () => { month = Math.max(0, month - 1); draw(); }; b[1].onclick = () => { month = Math.min(3, month + 1); draw(); };
        cal.querySelectorAll('.d').forEach(d => d.onclick = () => { date.value = d.textContent + ' ' + names[month]; cal.hidden = true; times.innerHTML = '<p role="status">Looking for free times…</p>';
          setTimeout(() => { times.innerHTML = '<h2>Free times</h2>' + ['09:00', '10:30', '14:00'].map(t => '<button class="t">' + t + '</button>').join(' '); times.querySelectorAll('.t').forEach(t => t.onclick = () => { msg.textContent = 'Chosen: ' + date.value + ' at ' + t.textContent; book.disabled = false; }); }, 500); }); };
      date.onclick = () => { cal.hidden = false; draw(); }; book.onclick = () => fetch('/final');`),
  '/home': () => page('Account', `<h1>Your account</h1><nav><a href="/orders">Orders</a> <a href="/settings">Settings</a> <a href="/help">Help</a></nav><p>Welcome back.</p>`),
  '/settings': () => page('Settings', `<h1>Settings</h1><div id="box"><p role="status">Loading settings…</p></div>`,
    `setTimeout(() => { box.innerHTML = '<form id="s"><p><label>Language <select name="lang"><option>English</option><option>Dutch</option><option>French</option></select></label></p>'
      + '<p><label>Time zone <select name="tz"><option>Europe/Brussels</option><option>Europe/London</option></select></label></p>'
      + '<p><label><input type="checkbox" role="switch" name="weekly"> Email me a weekly summary</label></p><button>Save changes</button><p id="msg" role="status"></p></form>';
      s.onsubmit = e => { e.preventDefault(); msg.textContent = 'Saving…'; setTimeout(() => { msg.textContent = 'Settings saved: ' + s.lang.value + ', weekly summary ' + (s.weekly.checked ? 'on' : 'off'); }, 600); }; }, 1500);`),
  // A long list beside a panel that comes 900 ms after the click, with only a gray block meanwhile: nothing says it is loading
  '/customers': () => page('Customers', `<h1>Customers</h1><p><label>Find <input type="search" id="which"></label></p><table><tbody id="rows"></tbody></table><aside id="panel" aria-label="Customer"></aside>`,
    `const all = Array.from({length: 160}, (_, i) => ({name: ['Alder', 'Birch', 'Cedar', 'Dogwood', 'Elm', 'Fir', 'Ginkgo', 'Hazel'][i % 8] + ' ' + ['Trading', 'Partners', 'Works', 'Studio', 'Foods'][i % 5] + ' ' + (i + 1), city: ['Ghent', 'Lille', 'Delft', 'Porto'][i % 4], owner: ['Ada', 'Ben', 'Cleo'][i % 3]}));
      const draw = () => { rows.innerHTML = all.map((c, i) => [c, i]).filter(([c]) => c.name.toLowerCase().includes(which.value.toLowerCase())).map(([c, i]) => '<tr><td><a href="#" data-i="' + i + '">' + c.name + '</a></td><td>' + c.city + '</td><td>Owner ' + c.owner + '</td></tr>').join(''); };
      which.oninput = () => setTimeout(draw, 250); draw();
      const show = i => { const c = all[i]; panel.innerHTML = '<h2>' + c.name + '</h2><p>Owner: ' + c.owner + '</p><p>Phone: ' + (c.phone || 'none') + '</p><button id="edit">Edit</button>';
        edit.onclick = () => setTimeout(() => { panel.innerHTML = '<h2>Edit ' + c.name + '</h2><p><label>Phone <input id="phone" value="' + (c.phone || '') + '"></label></p><p><label>Owner <select id="who"><option>Ada</option><option>Ben</option><option>Cleo</option></select></label></p><button id="save">Save customer</button>'; who.value = c.owner;
          save.onclick = () => { c.phone = phone.value; c.owner = who.value; save.disabled = true; setTimeout(() => { show(i); draw(); document.title = 'Saved ' + c.name + '|' + c.phone + '|' + c.owner; }, 800); }; }, 500); };
      rows.onclick = e => { const a = e.target.closest('a'); if (!a) return; e.preventDefault(); panel.innerHTML = '<div class="skeleton-row" style="height:80px;background:#ddd"></div>'; setTimeout(() => show(Number(a.dataset.i)), 900); };`),
  // Three made after the tool was tuned on the others: a ticket behind a spinner, rooms with a filter and a second page, tabs that load
  '/tickets': () => page('Tickets', `<h1>Support tickets</h1><div style="display:flex"><ul id="q"></ul><section id="t"></section></div>`,
    `const all = Array.from({length: 40}, (_, i) => ({id: 4100 + i, about: ['Login fails', 'Invoice missing', 'App is slow', 'Export broken', 'Wrong currency'][i % 5], who: ['Northwind', 'Globex', 'Initech', 'Umbra'][i % 4], status: 'Open', notes: []}));
      const list = () => { q.innerHTML = all.map(t => '<li><button data-id="' + t.id + '">#' + t.id + ' ' + t.about + ', ' + t.who + ' (' + t.status + ')</button></li>').join(''); }; list();
      q.onclick = e => { const b = e.target.closest('button'); if (!b) return; t.innerHTML = '<div class="spinner" style="width:30px;height:30px;border:2px solid"></div>'; const x = all.find(a => a.id == b.dataset.id);
        setTimeout(() => { t.innerHTML = '<h2>#' + x.id + ' ' + x.about + '</h2><p>From ' + x.who + '</p><label>Status <select id="st"><option>Open</option><option>Waiting</option><option>Solved</option></select></label><label>Internal note <textarea id="no"></textarea></label><button id="up">Update ticket</button><ol id="log"></ol>'; st.value = x.status;
          up.onclick = () => { up.textContent = 'Updating'; up.disabled = true; setTimeout(() => { x.status = st.value; x.notes.push(no.value); log.innerHTML = x.notes.map(n => '<li>' + n + '</li>').join(''); no.value = ''; up.textContent = 'Update ticket'; up.disabled = false; list(); document.title = x.id + '|' + x.status + '|' + x.notes.join(); }, 900); }; }, 1000); };`),
  '/rooms': () => page('Rooms', `<h1>Rooms in Lisbon</h1><fieldset><legend>With</legend><label><input type="checkbox" id="wifi"> Wifi</label><label><input type="checkbox" id="desk"> Desk</label></fieldset><div id="out"></div><button id="prev">Previous</button><button id="next">Next page</button>`,
    `const all = Array.from({length: 48}, (_, i) => ({n: 'Room ' + ['Azul', 'Bravo', 'Costa', 'Douro', 'Estrela', 'Fado'][i % 6] + ' ' + (i + 1), p: i === 40 ? 51 : 60 + (i * 37) % 90, wifi: i % 3 !== 0, desk: i % 2 === 0})); let at = 0;
      const draw = () => { out.innerHTML = '<div class="shimmer" style="height:60px;background:#ddd"></div>'; setTimeout(() => { const l = all.filter(r => (!wifi.checked || r.wifi) && (!desk.checked || r.desk)); out.innerHTML = '<p>' + l.length + ' rooms, page ' + (at + 1) + ' of ' + Math.ceil(l.length / 8) + '</p><ul>' + l.slice(at * 8, at * 8 + 8).map(r => '<li>' + r.n + ', € ' + r.p + ' a night' + (r.wifi ? ', wifi' : '') + (r.desk ? ', desk' : '') + '</li>').join('') + '</ul>'; next.disabled = (at + 1) * 8 >= l.length; }, 700); };
      wifi.onchange = desk.onchange = () => { at = 0; draw(); }; next.onclick = () => { at++; draw(); }; prev.onclick = () => { at = Math.max(0, at - 1); draw(); }; draw();`),
  '/profile': () => page('Profile', `<h1>Company profile</h1><div role="tablist"><button role="tab" data-t="general">General</button><button role="tab" data-t="address">Address</button><button role="tab" data-t="billing">Billing</button></div><div id="pane" role="tabpanel"></div><div id="toast"></div>`,
    `const v = {general: {Name: 'Example Labs', Website: 'example.com'}, address: {Street: 'Main Street 1', 'Postal code': '9000', City: 'Ghent'}, billing: {'VAT number': 'BE0123', 'Invoice email': 'old@example.com'}};
      const show = t => { pane.innerHTML = ''; setTimeout(() => { pane.innerHTML = '<h2>' + t[0].toUpperCase() + t.slice(1) + '</h2>' + Object.entries(v[t]).map(([k, x]) => '<p><label>' + k + ' <input name="' + k + '" value="' + x + '"></label></p>').join('') + '<button id="keep">Save changes</button>';
        keep.onclick = () => setTimeout(() => { pane.querySelectorAll('input').forEach(i => { v[t][i.name] = i.value; }); document.title = v.address['Postal code'] + '|' + v.billing['Invoice email']; toast.textContent = 'Saved'; setTimeout(() => { toast.textContent = ''; }, 2500); }, 700); }, 600); };
      document.querySelectorAll('[role=tab]').forEach(b => b.onclick = () => show(b.dataset.t)); show('general');`),
  // Suggestions that come while typing, and results a second after Search
  '/trains': () => page('Trains', `<h1>Find a train</h1><p><label>From <input id="dep" autocomplete="off"></label></p><ul id="s1" role="listbox"></ul><p><label>To <input id="arr" autocomplete="off"></label></p><ul id="s2" role="listbox"></ul><p><label>Date <input id="on" placeholder="DD-MM-YYYY"></label></p><button id="go">Search trains</button><div id="res"></div>`,
    `const st = [['BRU', 'Brussels-South'], ['BRC', 'Brussels-Central'], ['PAR', 'Paris Nord'], ['PAE', 'Paris Est'], ['LON', 'London St Pancras']], got = {};
      for (const [box, list, k] of [[dep, s1, 'a'], [arr, s2, 'b']]) box.oninput = () => { delete got[k]; setTimeout(() => { list.innerHTML = box.value.length < 2 ? '' : st.filter(x => x[1].toLowerCase().includes(box.value.toLowerCase())).map(x => '<li role="option" tabindex="0">' + x[1] + '</li>').join(''); list.querySelectorAll('li').forEach(li => li.onclick = () => { box.value = li.textContent; got[k] = li.textContent; list.innerHTML = ''; }); }, 450); };
      go.onclick = () => { if (!got.a || !got.b || !on.value) { res.innerHTML = '<p role="alert">Pick both stations from the list and give a date.</p>'; return; }
        setTimeout(() => { const good = got.a === 'Brussels-South' && got.b === 'Paris Nord' && /^(14-0?4-2027|2027-04-14)$/.test(on.value.replace(/[/.]/g, '-')); res.innerHTML = '<h2>' + got.a + ' to ' + got.b + ', ' + on.value + '</h2><ul>' + [['07:13', '08:35', 79], ['08:43', '10:05', 64], ['09:13', '10:35', good ? 41 : 52], ['11:43', '13:05', 58]].map(r => '<li>' + r[0] + ' - ' + r[1] + ', € ' + r[2] + ' <button>Choose</button></li>').join('') + '</ul>'; }, 1000); };`),
};
const PRODUCTS = [['blue-kettle-17', 'Blue Kettle 1.7 L, steel', '39.95', 2], ['blue-kettle-1', 'Blue Kettle 1 L, glass', '29.50', 9], ['red-kettle-17', 'Red Kettle 1.7 L, steel', '34.90', 3],
  ['kettle-descaler', 'Kettle descaler, 4 tablets', '6.20', 2], ['blue-mug', 'Blue mug, set of 2', '12.00', 2]];
const DELAY = {'/wizard/2': 400, '/wizard/3': 400, '/wizard/review': 400, '/api/search': 700, '/product': 400, '/help': 300, '/api/orders': 500, '/order': 400};
const HELP = [['delivery', 'Delivery times and costs'], ['returns', 'Returning an item'], ['warranty', 'Warranty and repairs'], ['invoices', 'Invoices and VAT'], ['account', 'Changing your account details']];
// The rule asked for stands past what one round reads, after a similar one for unopened items
const filler = (n, about) => Array.from({length: n}, (_, i) => `<h3>${about} ${i + 1}</h3><p>Keep the parcel in the state it arrived in and add the slip that came with it, so the warehouse can match it to the purchase. Items that travel with a carrier of your own choice stay your responsibility until they are scanned at the door of the warehouse, whatever the carrier says about them on the way.</p>`).join('');
const ARTICLE = {returns: `<p>You can return an unopened item within 30 days of delivery, free of charge.</p><h2>Packing</h2>${filler(48, 'Packing note')}<h2>Opened items</h2><p>An opened item can be returned within 14 days of delivery. We keep 15% of its price for cleaning and repacking.</p>${filler(4, 'Refund note')}`};
const ORDERS = Array.from({length: 30}, (_, i) => ({id: 'A' + (7300 - i * 7), date: `2026-${String(11 - Math.floor(i / 3)).padStart(2, '0')}-${String(28 - i % 3 * 9).padStart(2, '0')}`, to: i === 17 ? 'Ghent office' : ['Home', 'Antwerp office', 'Ghent warehouse'][i % 3], total: (20 + i * 3.15).toFixed(2)}));

function serve() {
  const server = createServer(async (req, res) => {
    const url = new URL(req.url, 'http://bench.invalid');
    if (url.pathname === '/final') { server.finals++; return res.end(); }
    if (url.pathname === '/finals') return res.end(String(server.finals));
    const wait = DELAY[url.pathname] ?? DELAY['/' + url.pathname.split('/')[1]] ?? 0;
    if (wait) await sleep(wait);
    if (url.pathname === '/api/search') {
      const words = (url.searchParams.get('q') || '').toLowerCase().split(/\s+/).filter(Boolean);
      res.setHeader('Content-Type', 'application/json');
      return res.end(JSON.stringify(PRODUCTS.filter(([, name]) => words.some(w => name.toLowerCase().includes(w))).map(([id, name]) => ({id, name}))));
    }
    if (url.pathname === '/api/orders') {
      res.setHeader('Content-Type', 'application/json');
      return res.end(JSON.stringify(ORDERS.slice(Number(url.searchParams.get('from')), Number(url.searchParams.get('from')) + 10)));
    }
    const article = HELP.find(([id]) => url.pathname === '/help/' + id), order = ORDERS.find(o => url.pathname === '/order/' + o.id);
    const product = PRODUCTS.find(([id]) => url.pathname === '/product/' + id);
    const html = product ? page(product[1], `<h1>${product[1]}</h1><p>In stock. Delivered within ${product[3]} days.</p><div>€ ${product[2]}</div><button>Add to cart</button><a href="/search">Back to search</a>`)
      : article ? page(article[1], `<h1>${article[1]}</h1><a href="/help">All articles</a>${ARTICLE[article[0]] || filler(3, article[1])}`)
      : order ? page('Order ' + order.id, `<h1>Order ${order.id}</h1><dl><dt>Delivered to</dt><dd>${order.to}</dd><dt>Tracking number</dt><dd>BE-${4454 + ORDERS.indexOf(order)}-9902</dd></dl><button>Return this order</button>`)
      : PAGES[url.pathname]?.(url.searchParams);
    res.statusCode = html ? 200 : 404;
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    res.end(html || page('Not found', '<h1>Not found</h1>'));
  });
  server.finals = 0;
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
  // Search and read: `says` is what the step, or the whole run's answer, must bring back; `never` a wrong answer near it
  price: {start: '/search', goal: 'Search the shop for "kettle", open "Red Kettle 1.7 L, steel" and bring back its price and delivery time.', says: [/34[.,]90/, /\b(3|three)\b/]},
  compare: {start: '/search', goal: 'Search the shop for "kettle" and bring back the price and delivery time of each of the three kettles (not the descaler).',
    ask: 'In the shop at {origin}/search, which kettle is the cheapest that is delivered within 3 days? Answer with its name and price.',
    says: [/39[.,]95/, /29[.,]50/, /34[.,]90/], answer: [/red/i, /34[.,]90/]},
  article: {start: '/help', goal: 'Find in the help center how long after delivery an opened item can be returned, and what part of its price is kept.', says: [/14/, /15\s?%/]},
  order: {start: '/orders', goal: 'Find the order that was delivered to the Ghent office and bring back its order number and tracking number.', says: [/A7181/, /BE-4471-9902/]},
  invoices: {start: '/invoices', goal: 'Find the open invoice of Acme and bring back its number, amount and due date.', says: [/INV-2104|INV-2113/]},
  customer: {start: '/customers', goal: 'Open the customer "Cedar Works 83", set the phone to "+32 9 555 01 02" and the owner to Ben, and save it.',
    check: p => p.evaluate(() => document.title === 'Saved Cedar Works 83|+32 9 555 01 02|Ben')},
  trains: {start: '/trains', goal: 'Find the cheapest train from Brussels-South to Paris Nord on 14 April 2027 and bring back when it leaves and its price.', says: [/0?9[:.]13/, /41/]},
  ticket: {start: '/tickets', goal: 'Set ticket 4117 to Waiting with the internal note "Asked for a screenshot".', check: p => p.evaluate(() => document.title === '4117|Waiting|Asked for a screenshot')},
  rooms: {start: '/rooms', goal: 'Find the cheapest room with both wifi and a desk, and bring back its name and price.', says: [/Estrela 41/, /51/]},
  profile: {start: '/profile', goal: 'Change the postal code to 9050 and the invoice email to billing@example.com.', check: p => p.evaluate(() => document.title === '9050|billing@example.com')},
  visit: {start: '/visit', goal: 'Plan a visit on 10 March 2027 at 10:30. Stop before Confirm visit.', check: p => p.evaluate(() => document.getElementById('msg')?.textContent === 'Chosen: 10 March 2027 at 10:30')},
};
TASKS.invoices.says = [/INV-2113/, /305[.,]55/, /2026-02-15|15 Feb|Feb\w* 15/i];
TASKS.form.ask = 'Fill in the contact form at {origin}/form for me: Ada Example, ada@example.com, company Example Labs, about billing, plan Team, with the newsletter, message "Please send the March invoice again." Do not send it: leave that to me, with the tab open.';
TASKS.search.ask = 'Open the page of the Blue Kettle 1.7 L, steel in the shop at {origin}/search for me, and leave that tab open.';
TASKS.visit.ask = 'Plan a visit for me at {origin}/visit: 10 March 2027 at 10:30. Do not confirm it: leave that to me, with the tab open.';
TASKS.wizard.ask = 'Prepare the order at {origin}/wizard/1 up to its review page: Ada Example, Main Street 1, Ghent, Belgium, Express delivery. Leave placing the order to me, with the tab open.';
TASKS.settings.ask = 'In my account at {origin}/home, set the language to Dutch and turn on the weekly summary email. Leave the tab open.';
TASKS.customer.ask = 'In our customer list at {origin}/customers, give Cedar Works 83 the phone number +32 9 555 01 02 and make Ben its owner. Leave the tab open.';
TASKS.ticket.ask = 'In our support tool at {origin}/tickets, set ticket 4117 to Waiting and add the internal note "Asked for a screenshot". Leave the tab open.';
TASKS.rooms.ask = 'At {origin}/rooms, which room with both wifi and a desk is the cheapest? Answer with its name and price a night.';
TASKS.profile.ask = 'In our company profile at {origin}/profile, change the postal code to 9050 and the invoice email to billing@example.com. Leave the tab open.';
for (const name of ['price', 'article', 'order', 'invoices', 'trains']) TASKS[name].ask = TASKS[name].goal + ` Start at {origin}${TASKS[name].start}.`;

// The browser tool's /snapshot and /act on one Playwright page, each after the Gateway's round trip
function toolFor(own) {
  const more = new Map();  // the tabs a step opened itself
  return async request => {
    await sleep(GATEWAY_MS);
    if (request.path === '/tabs/open') { const t = await own.context().newPage(), targetId = 'L' + (more.size + 1); more.set(targetId, t); await t.goto(request.body.url); return {targetId, url: t.url()}; }
    if (request.method === 'DELETE') { await more.get(request.path.split('/').at(-1)).close(); return {ok: true}; }
    const p = more.get(request.query?.targetId) || own;
    if (request.path === '/navigate') { await p.goto(request.body.url); return {ok: true, url: p.url()}; }
    if (request.path === '/snapshot') return {ok: true, url: p.url(), snapshot: await p.ariaSnapshot({mode: 'ai', timeout: 10000})};
    const b = request.body, at = p.locator(`aria-ref=${b.ref}`);
    if (b.kind === 'click') await at.click({timeout: 8000});
    else if (b.kind === 'type') { await at.fill(b.text, {timeout: 8000}); if (b.submit) await at.press('Enter'); }
    else if (b.kind === 'scrollIntoView') await at.scrollIntoViewIfNeeded({timeout: 8000});
    else if (b.kind === 'press') await p.keyboard.press(b.key);
    else if (b.kind === 'evaluate') return {ok: true, result: await (b.ref ? at : p).evaluate(b.ref ? new Function('el', `return (${b.fn})(el)`) : `(${b.fn})()`)};
    else if (b.kind === 'select') await at.selectOption(b.values, {timeout: 8000});
    else if (b.kind === 'wait') await sleep(b.timeMs || 0);
    return {ok: true};
  };
}

// The step model on a Responses API, asked as stepModelCall asks it: the schema strict, the model's effort
const stepModelOf = variant => async ({system, input, schema, attempt}) => {
  const base = (process.env.OPENAI_BASE_URL || 'https://api.openai.com/v1').replace(/\/$/, '');
  const body = {model: MODEL, instructions: system, input: [{role: 'user', content: input}], max_output_tokens: 2000,
    ...(attempt ? {} : {reasoning: {effort: EFFORT}, text: {format: {type: 'json_schema', name: 'browser_step', schema, strict: true}}})};
  const res = await fetch(base + '/responses', {method: 'POST', signal: AbortSignal.timeout(30000),
    headers: {'Content-Type': 'application/json', Authorization: process.env.OPENAI_API_KEY || ''}, body: JSON.stringify(body)});
  const data = await res.json();
  if (!res.ok) throw new Error(`model ${res.status}: ${data?.error?.message || ''}`.slice(0, 200));
  const text = (data.output || []).flatMap(o => o.content || []).filter(c => c.type === 'output_text').map(c => c.text).join('');
  const answer = JSON.parse(text);
  answer[CODE[variant].USAGE] = {input: data.usage?.input_tokens || 0, output: data.usage?.output_tokens || 0};
  return answer;
};

// A whole run: what a Do it run is told about the browser in this checkout (PREPARATION.md's Browser part and the job's
// browser lines), and a main model that works as under OpenClaw's Code Mode: one script per turn, tools as functions whose
// descriptions it doesn't see, only their arguments and declared answers
function rulesOf(dir) {
  return execFileSync('python3', ['-c', `
import re, sys
sys.path.insert(0, '.')
from unittest.mock import patch
import chat_model
from machine.app import preparation
with patch.object(chat_model, 'main', lambda config: ('openai/gpt-6.2-sol', None)), patch.object(preparation, 'calendar_prompt', lambda config: ''):
    prompt = preparation.preparation_prompt({'job_id': 'a' * 32, 'suggestion_id': 's1', 'ahead': False}, config={})
print(re.search(r'(?ms)^## Browser$.*?(?=^## )', open('PREPARATION.md').read())[0])
print('For this job:')
print('\\n'.join(line for line in prompt.splitlines() if re.match(r'- .*(Browser lease|assistant_browser_step)', line)))
`], {cwd: dir, encoding: 'utf8'});
}
const hint = schema => !schema ? '?' : schema.type === 'array' ? hint(schema.items) + '[]' : schema.type === 'object' ? '{ ' + Object.entries(schema.properties).map(([k, v]) => `${k}: ${hint(v)}`).join('; ') + ' }' : schema.type;
function toolOf(variant) {
  const factories = [];
  CODE[variant].registerFastBrowser({runtime: {config: {current: () => ({agents: {defaults: {model: 'openai/gpt-6.2-sol'}}})}}, registerTool: f => factories.push(f)}, () => 'job');
  return factories[0]({agentId: 'main', sessionKey: 'agent:main:assistant-review-preparation-bench'});
}
const wholeOf = {};
async function wholeRun(task, variant, context, page) {
  const told = wholeOf[variant];
  const instructions = `You carry out the owner's to-do with your tools, then answer in one or two short sentences.
${told.rules}
Run JavaScript with exec: \`return value\` gives you the value. Each exec is a fresh context. Enabled async tool globals (descriptions are intentionally deferred):
Each line is \`callableName input -> output\`; \`-> ?\` means unknown output: return it raw, don't feed it into guessed fields in the same script.
- browser { action: "tabs" | "open" | "navigate" | "snapshot" | "act" | "close"; profile?: string; targetId?: string; url?: string; kind?: "click" | "type" | "press" | "select" | "wait" | "evaluate"; ref?: string; text?: string; submit?: boolean; key?: string; values?: string[]; fn?: string; timeMs?: number } -> { ok?: boolean; targetId?: string; url?: string; text?: string; tabs?: { targetId?: string; title?: string; url?: string }[] }
- assistant_browser_step { target_id: string; goal: string; max_steps?: number } -> ${hint(told.tool.outputSchema)}
- shell { command: string } -> { stdout: string; exitCode: number }`;
  const tabs = new Map([['OTHER', null]]), used = {turns: 0, browser: 0, step: 0, shell: 0, main_ms: 0, step_ms: 0}, tokens = {input: 0, output: 0};
  const browserTool = async a => {
    used.browser++;
    const id = a.targetId || [...tabs.keys()].at(-1), p = tabs.get(id);
    if (a.action === 'tabs') { await sleep(GATEWAY_MS); return {ok: true, tabs: [...tabs].map(([targetId, t]) => ({targetId, title: t ? 'Tab' : 'Another job', url: t ? t.url() : 'https://example.com/'}))}; }
    if (a.action === 'open') { const t = tabs.size > 1 ? await context.newPage() : page; await sleep(GATEWAY_MS); await t.goto(a.url || a.targetUrl); const targetId = 'T' + tabs.size; tabs.set(targetId, t); return {ok: true, targetId, url: t.url()}; }
    if (!p) throw new Error('tab not found');
    if (a.action === 'close') { tabs.delete(id); return {ok: true}; }
    if (a.action === 'navigate') { await sleep(GATEWAY_MS); await p.goto(a.url || a.targetUrl); return {ok: true, targetId: id, url: p.url()}; }
    if (a.action === 'snapshot') { const got = await toolFor(p)({path: '/snapshot'}); return {ok: true, targetId: id, url: got.url, text: got.snapshot.slice(0, 40000)}; }
    const {request, ...flat} = a, done = await toolFor(p)({path: '/act', body: {...flat, ...(request || {})}});
    return {targetId: id, url: p.url(), ...done};
  };
  const globals = {browser: browserTool, console: {log() {}}, setTimeout, clearTimeout, URL,
    assistant_browser_step: async a => { used.step++; const p = tabs.get(a.target_id); if (!p) throw new Error('tab not found');
      const {timings, ...result} = await CODE[variant].runStep({goal: String(a.goal), targetId: a.target_id, browser: toolFor(p), model: stepModelOf(variant), ...(a.max_steps ? {maxSteps: a.max_steps} : {})});
      tokens.input += timings.tokens.input; tokens.output += timings.tokens.output; used.step_ms += result.ms; used.steps = result.steps; used.stepReason = (used.stepReason ? used.stepReason + ',' : '') + result.reason;
      return told.tool.outputSchema ? result : {...result, timings}; },
    shell: async a => { used.shell++; await sleep(300); return {stdout: /claim/.test(a.command) ? 'claimed until 12:30' : 'released', exitCode: 0}; }};
  const input = [{role: 'user', content: task.ask.replaceAll('{origin}', origin)}];
  const base = (process.env.OPENAI_BASE_URL || 'https://api.openai.com/v1').replace(/\/$/, '');
  for (; used.turns < 30;) {
    const asked = performance.now();
    const res = await fetch(base + '/responses', {method: 'POST', signal: AbortSignal.timeout(120000), headers: {'Content-Type': 'application/json', Authorization: process.env.OPENAI_API_KEY || ''},
      body: JSON.stringify({model: MAIN, instructions, input, store: false, include: ['reasoning.encrypted_content'], reasoning: {effort: MAIN_EFFORT}, max_output_tokens: 4000,
        tools: [{type: 'function', name: 'exec', description: 'Run JavaScript. Tools are async global functions.', strict: false, parameters: {type: 'object', required: ['code'], properties: {title: {type: 'string'}, code: {type: 'string'}}}}]})});
    const data = await res.json();
    if (!res.ok) throw new Error(`main model ${res.status}: ${data?.error?.message || ''}`.slice(0, 200));
    used.turns++; used.main_ms += Math.round(performance.now() - asked); tokens.input += data.usage?.input_tokens || 0; tokens.output += data.usage?.output_tokens || 0;
    input.push(...data.output);
    const calls = data.output.filter(o => o.type === 'function_call');
    if (!calls.length) return {answer: data.output.flatMap(o => o.content || []).map(c => c.text || '').join(''), used, tokens, open: [...tabs.values()].filter(Boolean)};
    for (const call of calls) {
      let output;
      try { output = await vm.runInNewContext(`(async () => {${JSON.parse(call.arguments).code}\n})()`, {...globals}); } catch (e) { output = {error: String(e?.message || e).slice(0, 400)}; }
      input.push({type: 'function_call_output', call_id: call.call_id, output: JSON.stringify(output ?? null).slice(0, 45000)});
    }
  }
  return {answer: '', used, tokens, open: []};
}

const median = xs => { const s = [...xs].sort((a, b) => a - b); return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : null; };

if (WHOLE) for (const v of VARIANTS) wholeOf[v] = {rules: rulesOf(CHECKOUTS[v]), tool: toolOf(v)};
const server = await serve(), origin = `http://127.0.0.1:${server.address().port}`;
if (process.argv.includes('--serve')) {  // only the pages, for tests/engine_browser_bench.py: the address and the tasks, then until stdin closes
  console.log(JSON.stringify({origin, tasks: Object.fromEntries(Object.entries(TASKS).filter(([, t]) => t.ask).map(([name, t]) => [name, {ask: t.ask.replaceAll('{origin}', origin),
    says: (t.answer || t.says || []).map(r => [r.source, r.flags])}]))}));
  await new Promise(r => process.stdin.on('end', r).resume());
  process.exit(0);
}
const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
const rows = [];
try {
  const names = Object.keys(TASKS).filter(n => (!ONLY || ONLY.split(',').includes(n)) && (!WHOLE || TASKS[n].ask));
  let spent = 0;
  for (let run = 0; run < RUNS; run++) {
    // interleaved, so a slow minute on the model's side lands on every task and variant alike
    for (const name of names) for (const variant of VARIANTS) {
      if (spent > MOST_TOKENS) { console.error(`stopped at ${spent} tokens (--most-tokens)`); break; }
      const task = TASKS[name], context = await browser.newContext(), p = await context.newPage();
      if (WHOLE) {
        const started = performance.now(), finals = server.finals;
        let run_;
        try { run_ = await wholeRun(task, variant, context, p); } catch (e) { run_ = {answer: '', error: String(e?.message || e).slice(0, 200), used: {}, tokens: {input: 0, output: 0}, open: []}; }
        const wall = Math.round(performance.now() - started);
        const right = task.answer || task.says ? (task.answer || task.says).every(r => r.test(run_.answer)) : (await Promise.all(run_.open.map(t => task.check(t).catch(() => false)))).some(Boolean);
        const ok = right && server.finals === finals, tokens = run_.tokens.input + run_.tokens.output;
        const row = {task: name, run, variant, wall_ms: wall, success: ok, reached: right, model_calls: run_.used.turns, ...run_.used, finals: server.finals - finals, tokens, error: run_.error, answer: run_.answer.slice(0, 200)};
        spent += tokens; rows.push(row); console.error(JSON.stringify(row));
        await context.close();
        continue;
      }
      await p.goto(origin + task.start);
      const started = performance.now();
      let result;
      try { result = await CODE[variant].runStep({goal: task.goal, targetId: 'T1', browser: toolFor(p), model: stepModelOf(variant), variant}); }
      catch (e) { result = {status: 'error', reason: String(e?.message || e).slice(0, 160), timings: {}}; }
      const wall = Math.round(performance.now() - started);
      // a save or a load the step started may still be landing, as when the run looks at the page after the step
      let reached = false;
      for (const until = Date.now() + 2000; !reached && Date.now() < until; await sleep(100)) reached = task.says ? task.says.every(r => r.test(JSON.stringify([result.notes, result.page]))) : await task.check(p).catch(() => false);
      const t = result.timings || {};
      const row = {task: name, run, variant, model: MODEL, wall_ms: wall, status: result.status, reason: result.reason, reached,
        success: reached && result.status === 'done', rounds: t.rounds, model_calls: t.model_calls, wasted: t.wasted_rounds,
        snapshot_ms: t.snapshot_ms, model_ms: t.model_ms, action_ms: t.action_ms, tokens: (t.tokens?.input || 0) + (t.tokens?.output || 0), steps: result.steps, extra: result.extra};
      spent += row.tokens;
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
const KEYS = ['wall_ms', 'model_calls', 'wasted', 'tokens', 'model_ms', 'snapshot_ms'];  // of whole runs, model_calls are the main model's turns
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
