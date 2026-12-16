import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';

// To do and its count (machine/app/inbox.py _owed): the owner's To do once listed rows with no To-do line, whose to-do
// was under Later, and counted them. Now each To do row shows its line and the chip's count is the rows shown. A to-do
// under Later leaves its conversation where its messages put it, with "To-do snoozed until …" on the row; only the
// Inbox's own Snooze puts one under Snoozed, and someone writing in it brings it back on top, new until opened. The
// views come from the real page() (tests/test_inbox.py dump_views, made-up names); nothing is sent.
// INBOX_TODO_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url),now='2026-11-09T15:11:00Z';
const py='import json,sys\nsys.path[:0]=[".","tests"]\nimport test_inbox\nprint(json.dumps(test_inbox.dump_views()))';
const views=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',py],{cwd:root,encoding:'utf8',maxBuffer:1<<24}));
const dashboard=await dashboardPage();
const state={suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24'}};
const shots=process.env.INBOX_TODO_SHOTS;
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){const show=q.get('show')||'inbox',got=views[show]||{items:[],next:null};
  return json(q.get('cursor')&&q.get('cursor')!=='0'?{items:[],next:null}:{...views.inbox,...got,counts:views.inbox.counts,channels:views.inbox.channels})}
 const asset={'/brand/avatar.png':'../brand/app-icon-192.png','/brand/avatar-blink.png':'../brand/avatar-blink.png','/brand/sans.woff2':'../brand/fonts/inter-latin.woff2',
  '/brand/serif.woff2':'../brand/fonts/source-serif-4-latin.woff2'}[url.pathname];
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark||asset){try{res.setHeader('Content-Type',mark?'image/svg+xml':asset.endsWith('.png')?'image/png':'font/woff2');res.end(readFileSync(new URL(asset||`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)));return}catch{}}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(url.pathname==='/api/events')return json([]);
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const {chromium}=await import('./browser.mjs');
let browser;
try{
 // the data first: every To do row has a line, the counts are the rows, Later's conversations are Snoozed's
 assert.equal(views.me.items.length,views.inbox.counts.me);
 assert.equal(views.them.items.length,views.inbox.counts.them);
 assert.equal(views.snoozed.items.length,views.inbox.counts.snoozed);
 assert.ok(views.me.items.length&&views.me.items.every(r=>['todo','promise','waiting'].includes(r.state)),JSON.stringify(views.me.items.map(r=>r.state)));
 assert.ok(views.snoozed.items.length&&views.snoozed.items.every(r=>r.conversation_state==='snoozed'&&r.snoozed_until));
 assert.ok(views.inbox.items.every(r=>r.conversation_state==='open'));
 const later=views.inbox.items.filter(r=>'todo_snoozed_until' in r),back=views.inbox.items[0];
 assert.ok(later.length>=3,JSON.stringify(views.inbox.items.map(r=>r.what)));
 assert.ok(back.unread&&back.todo_snoozed_until,JSON.stringify(back));
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const [width,height,theme] of shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'light'],[1440,900,'dark']]){
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,
   locale:'en-US',timezoneId:'UTC',deviceScaleFactor:shots?3:1,reducedMotion:'reduce'});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const chip=id=>page.locator(`[data-ib-show="${id}"]`);
  const rows=()=>page.locator('.ib-item');
  const shot=async name=>{if(!shots)return;await quiet(page);await page.evaluate(()=>document.fonts.ready);
   await page.screenshot({path:`${shots}/${name}-${width}x${height}-${theme}.png`,animations:'disabled',scale:'css'})};
  // Snoozed, Done and All are in the ⋯ pill's menu (inbox-actions.js)
  const show=async(id,count)=>{if(!await page.locator(`#ib-bar .scope-filter>[data-ib-show="${id}"]`).count())await page.locator('#ib-bar .ib-more>summary').click();await chip(id).click();
   await page.waitForFunction(([id,n])=>document.querySelector(`[data-ib-show="${id}"]`)?.matches('[aria-pressed=true],[aria-checked=true]')&&document.querySelectorAll('.ib-item').length===n,[id,count],{timeout:5000})};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});
  await page.locator('#tab-inbox').evaluate(el=>el.click());
  await page.locator('.ib-item').first().waitFor();
  // Inbox: a to-do under Later says so under its row; the one someone wrote in since its snooze is on top, new
  await page.waitForFunction(n=>document.querySelectorAll('.ib-todo-later').length===n,later.length,{timeout:5000});
  for(const e of await page.locator('.ib-todo-later').all())assert.match(await e.innerText(),/^To-do snoozed until \S.* · \S/);
  assert.match(await rows().first().getAttribute('class'),/\bib-new\b/);
  assert.equal(await rows().first().locator('.ib-out').count(),0);
  await shot('inbox');
  assert.equal(await chip('me').locator('small').textContent(),String(views.inbox.counts.me));
  assert.equal(await chip('snoozed').locator('small').textContent(),String(views.inbox.counts.snoozed));
  await show('me',views.inbox.counts.me);
  // To do: the count is the rows, and each row says what is owed
  assert.equal(await rows().count(),Number(await chip('me').locator('small').textContent()));
  for(const r of await rows().all())assert.equal(await r.locator('.ib-out').count(),1,await r.innerText());
  await shot('todo');
  await show('snoozed',views.inbox.counts.snoozed);
  for(const r of await rows().all())assert.match(await r.locator('.ib-event').innerText(),/^Snoozed until /);
  await shot('snoozed');
  assert.deepEqual(errors,[]);
  await context.close();
 }
}finally{await browser?.close();server.close()}
console.log('inbox To do view: ok');
