// Synthetic, read-only portal for bench_routes.py. The browser only receives fixture pages.
import {createInterface} from 'node:readline';
import {chromium} from './browser.mjs';
import {model, MODEL, toolFor} from './fast-browser-bench.mjs';
import {observe, runStep} from '../openclaw-plugin/fast-browser.ts';

const origin = 'https://portal.supplier.example';
const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true});
async function visit({target, moved, hint}) {
  const pages = {
    Home: ['Account', 'Operations', 'Reports'],
    Account: [moved ? 'Statements' : 'Billing', 'Profile'],
    Operations: ['Fulfillment', 'Locations'],
    Reports: ['Activity', 'Analytics'],
    Billing: ['Invoices', 'Plans'], Statements: ['Invoices', 'Plans'],
    Fulfillment: ['Shipments', 'Returns'], Analytics: ['Usage', 'Forecast'],
  };
  const context = await browser.newContext();
  try {
    await context.route('**/*', route => {
      const url = new URL(route.request().url()), name = url.pathname.slice(1);
      if (url.origin !== origin || !Object.values(pages).flat().concat('Home').includes(name)) return route.abort();
      const links = (pages[name] || []).concat(name === 'Home' ? [] : ['Home']);
      return route.fulfill({contentType: 'text/html', body: '<h1>' + name + '</h1><nav>' +
        links.map(x => '<a href="/' + x + '">' + x + '</a>').join(' ') + '</nav>'});
    });
    const p = await context.newPage();
    await p.goto(origin + '/Home');
    const tool = toolFor(p), clicks = [];
    let actions = 0, snapshots = 0, view;
    const record = async request => {
      if (request.path === '/snapshot') {
        snapshots++;
        const result = await tool(request);
        view = observe(result.snapshot, result.url);
        return result;
      }
      actions++;
      const links = view.controls.filter(c => c.role === 'link');
      const link = links.find(c => c.ref === request.body.ref);
      const result = await tool(request);
      if (request.body.kind === 'click' && link && !view.busy && p.url() === origin + '/' + link.name)
        clicks.push({source: new URL(view.url).pathname.slice(1), shown: links.map(c => c.name), to: link.name});
      return result;
    };
    const goal = 'Open the ' + target + ' page. Only follow navigation links. Stop there.' +
      (hint ? '\nPrevious navigation, advisory only. Check current controls:\n' + hint : '');
    const start = performance.now();
    const result = await runStep({goal, targetId: 'T1', browser: record, model});
    const ms = Math.round(performance.now() - start);
    if (result.reason === 'decision_failed') throw Error('Model call failed; check the eval configuration.');
    const ok = result.status === 'done' && p.url() === origin + '/' + target &&
      await p.getByRole('heading', {name: target, exact: true}).isVisible();
    return {model: MODEL, ok, actions, snapshots, ms, ...result.timings.tokens, clicks};
  } finally { await context.close(); }
}
try {
  for await (const line of createInterface({input: process.stdin})) console.log(JSON.stringify(await visit(JSON.parse(line))));
} finally { await browser.close(); }
