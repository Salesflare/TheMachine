import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Inbox side by side while the Machine is slow or away (inbox-wait.js, openReply): a tapped conversation shows its
// head (the row's photo and name) over Loading… at once; one that didn't open says why with Try again, and Try again
// opens it. Tapped again and again while it loads, it opens once: one ⋮, its conversation over the box, never the
// reply window's bare box. Answers come from the real handlers (tests/test_message_reply.py dump_channels, made-up
// messages), held back or failed by a stand-in server, so nothing is ever sent. INBOX_WAIT_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.INBOX_WAIT_SHOTS;
// thread: 'ok', or 'fail' (the thread's messages answer a 500 after a moment); held: message_reply answers waiting
// for release() while hold is on
let thread='ok',hold=false,held=[],posted=[];
const release=()=>{const h=held;held=[];for(const f of h)f()};
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(thread==='fail'){setTimeout(()=>{res.statusCode=500;res.end('{"error":"Not now"}')},1200);return}
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);
  if(b.action==='message_info'){res.end(JSON.stringify(data.info[b.args?.event]||{}));return}
  const a=b.action==='message_reply'&&!b.args?.draft&&data.reply[b.args?.event];  // the window only: nothing is sent here
  if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}
  const answer=()=>res.end(JSON.stringify(a));if(hold)held.push(answer);else answer();return}
 if(req.method==='POST'){posted.push(url.pathname)}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of shots?['light','dark']:['light']){
  thread='ok';hold=false;held=[];
  const context=await browser.newContext({viewport:{width:1440,height:900},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const pane=page.locator('#ib-pane'),list=page.locator('#ib-list .ib-item'),wait=pane.locator('.ib-empty');
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-1440x900-${scheme}.png`})};
  const kebabs=()=>page.locator('#send-dialog .reply-kebab').count();
  // open in the pane: the conversation over its box and its head, never the bare box
  const shown=id=>page.waitForFunction(id=>{const d=document.querySelector('#ib-pane>#send-dialog');return d?.open&&!d.matches(':modal')&&document.querySelector('#send-ctx')&&document.querySelector('#send-title .reply-head')&&location.hash==='#conversations/'+id},id,{timeout:8000});
  // the page's queued tasks run (a late close event would land in them), two frames drawn
  const settled=()=>page.evaluate(()=>new Promise(r=>setTimeout(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
  // each held answer asked for (the server has them)
  const asked=async n=>{for(let i=0;i<200&&held.length<n;i++)await new Promise(r=>setTimeout(r,25));assert.equal(held.length,n,'each tap asked')};
  const whole=async(id,why)=>{await shown(id);await settled();
   assert.equal(await kebabs(),1,why+': one ⋮');assert.equal(await page.locator('#send-ctx').count(),1,why+': its conversation over the box');
   assert.ok(await page.evaluate(()=>document.querySelector('#send-dialog').open),why+': still open');assert.ok(await wait.isHidden(),why+': the waiting words gone')};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  await page.waitForFunction(n=>document.querySelectorAll('#ib-list .ib-item').length===n&&document.querySelector('#conversations.ib-split'),rows.length,{timeout:8000});
  assert.equal(await wait.innerText(),'Pick a conversation');
  // the thread slow, then failing: the head and Loading… at once, tapped again and again meanwhile
  const wa=rows.findIndex(r=>r.channel==='whatsapp'),mail=rows.findIndex(r=>r.channel==='email'),name=i=>list.nth(i).locator('.ib-who').innerText();
  thread='fail';
  await list.nth(wa).locator('.ib-row').click();
  assert.deepEqual(await page.evaluate(()=>{const w=document.querySelector('#ib-pane>.ib-empty');return [!!w.offsetParent,w.querySelector('.ib-wait .ib-who')?.textContent,!!w.querySelector('.ib-wait .person-pic'),w.querySelector('[role=status]').textContent,document.querySelector('#send-dialog').open]}),
   [true,await name(wa),true,'Loading…',false],'at once: its head over Loading…, no window yet');
  await shot('wait-loading');
  for(let i=0;i<3;i++)await list.nth(wa).locator('.ib-row').click();
  const tryAgain=wait.getByRole('button',{name:'Try again'});await tryAgain.waitFor({timeout:8000});
  assert.match(await wait.locator('[role=status]').innerText(),/^Can’t reach your Machine right now/);
  assert.equal(await wait.locator('.ib-wait .ib-who').innerText(),await name(wa),'its head stays');
  await settled();
  assert.equal(await page.evaluate(()=>document.querySelector('#send-dialog').open),false,'no bare box');assert.equal(await kebabs(),0,'no ⋮ without a window');
  assert.equal(await page.evaluate(()=>location.hash),`#conversations/${rows[wa].id}`);
  await shot('wait-failed');
  // Try again, the Machine back: it opens, whole
  thread='ok';await tryAgain.click();await whole(rows[wa].id,'Try again');await shot('wait-loaded');
  // slow answers, tapped four times: the window opens once, whole, however late each answer comes
  hold=true;for(let i=0;i<4;i++)await list.nth(mail).locator('[data-ib-reply]').click();
  await page.waitForFunction(n=>document.querySelector('#ib-pane>.ib-empty')?.offsetParent&&document.querySelector('#ib-pane [role=status]').textContent==='Loading…',null);
  await asked(4);hold=false;release();
  await whole(rows[mail].id,'four taps');
  // and again on an open one: opened again in place, never stacked
  hold=true;await list.nth(wa).locator('.ib-row').click();await list.nth(wa).locator('.ib-row').click();
  await page.waitForFunction(()=>document.querySelector('#ib-pane [role=status]')?.textContent==='Loading…');
  await asked(2);hold=false;release();
  await whole(rows[wa].id,'from an open one');  await context.close();
 }
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a conversation changes nothing');
 console.log('inbox wait dashboard ok');
}finally{await browser?.close();server.close()}
