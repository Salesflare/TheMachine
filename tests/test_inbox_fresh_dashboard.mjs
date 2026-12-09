import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Inbox stays live (inbox-fresh.js), on a phone and side by side: new messages come in on their own, shown at the
// top when the list is at its top, the rows in view kept where they are when it's scrolled down. Its bar says when the
// channels were last read ("Checked 2 minutes ago") with Check now, which reads them all at once (check_now, the To-dos
// page's own), "Checking…" while it runs, the new messages in as it ends. Rows come from the real handlers
// (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server. INBOX_FRESH_SHOTS=dir saves shots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),NOW=Date.parse('2026-12-08T15:00:00Z'),iso=ms=>new Date(ms).toISOString();
// more conversations, older ones with other people (made-up names), so a phone's list scrolls
const OLDER=['Lena Brook','Omar Hale','Tess Quinn','Ravi Stone','Juno Park','Eli Marsh','Wren Cole','Nico Shaw','Maya Frost','Ines Lowe','Theo Grant','Zara Holt','Felix Rowe','Lucy Dale','Arlo Penn','Nina Vos'];
const base=data.inbox.items.flatMap((r,i)=>[0,1,2].map(n=>n?{...r,id:r.id+1000*n,thread:(n+r.thread).slice(0,12),who:OLDER[(n-1)*8+i],at:iso(Date.parse(r.at)-n*864e5)}:r)).sort((a,b)=>Date.parse(b.at)-Date.parse(a.at));
assert.equal(new Set(base.map(r=>r.thread)).size,base.length,'every seeded conversation its own');
const row=(id,who,what,at)=>({...data.inbox.items[0],id,thread:String(id).padStart(12,'0'),who,what,mine:false,state:'unchecked',at:iso(at)});
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,review_health:{},review_runs:[],review_live:{runs:[]},
 connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.INBOX_FRESH_SHOTS;
let items=base,actions=[],posted=[];
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?{...data.inbox,items}:{items:[],next:null}));return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);actions.push(b.action);
  if(b.action==='check_now'){state.check={...state.check,phase:'reading',started:iso(Date.now()),ended:null};res.end(JSON.stringify({check:state.check}));return}
  res.statusCode=400;res.end('{"error":"Not in this test"}');return}
 if(req.method==='POST'){posted.push(url.pathname)}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'dark'],[1440,900,'light']];
 for(const [width,height,scheme] of sizes){
  items=base;actions=[];
  state.connectors=[{id:'mail',service:'gmail',signals:true,last_success:iso(NOW-2*6e4)},{id:'wa',service:'whatsapp',signals:true,last_success:iso(NOW-5*6e4)},{id:'gateway',service:'gateway',last_success:iso(NOW)}];
  state.check={reviewed:iso(NOW-10*6e4),reviewing:false,waiting:0,reading:false,phase:null,started:null,ended:null,found:0};
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  const line=()=>page.locator('#ib-bar .ib-fresh small').innerText();
  // a refresh merges, never repeats: each conversation (thread) and message once
  const once=async()=>{const [t,e]=await page.evaluate(()=>['ibThread','ibEvent'].map(k=>[...document.querySelectorAll(`#ib-list [data-${k.replace(/[A-Z]/g,c=>'-'+c.toLowerCase())}]`)].map(x=>x.dataset[k])));
   assert.equal(new Set(t).size,t.length,`a conversation twice: ${t}`);assert.equal(new Set(e).size,e.length,`a message twice: ${e}`);assert.equal(t.length,items.length,'every conversation once')};
  const has=id=>page.waitForFunction(id=>document.querySelector(`#ib-list [data-ib-event="${id}"]`),id);
  // the list's own scroller side by side, the page's on a phone
  const scroller=()=>page.evaluateHandle(()=>{const l=document.querySelector('#ib-list');return l.scrollHeight>l.clientHeight+1&&/auto|scroll/.test(getComputedStyle(l).overflowY)?l:document.scrollingElement});
  // time passes in steps the page's own timers see, till it's there (no fixed waits: the clock is the page's)
  const until=async(fn,arg)=>{for(let i=0;i<12;i++){if(await page.evaluate(fn,arg))return;await page.clock.fastForward(3000);
    await page.waitForFunction(fn,arg,{timeout:1500}).catch(()=>{})}assert.ok(await page.evaluate(fn,arg),String(fn))};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  await page.waitForFunction(n=>document.querySelectorAll('#ib-list .ib-item').length===n,base.length,{timeout:8000});
  // when the channels were last read: the newest read of any that brings messages in (not the Machine's own health row)
  await page.locator('#ib-bar .ib-fresh small').waitFor();
  assert.equal(await line(),'Checked 2 minutes ago');
  assert.equal(await page.locator('#ib-bar .ib-fresh [data-check-now]').innerText(),'Check now');
  assert.ok(await page.evaluate(()=>{const b=document.querySelector('#ib-bar .ib-fresh').getBoundingClientRect();return b.right<=innerWidth&&b.height<=40}),'one small line, on screen');
  await shot('inbox-checked');
  // at the top: a new message comes in on its own, at the top
  items=[row(99001,'Noor Vale','Is the room booked?',NOW+20e3),...base];
  await until(()=>!!document.querySelector('#ib-list [data-ib-event="99001"]'));
  assert.equal(await page.locator('#ib-list .ib-item').first().locator('.ib-row').getAttribute('data-ib-event'),'99001','the new one at the top');await once();
  // a conversation with a newer message moves up, still once
  const moved0=base[3];items=[{...moved0,id:99004,what:'One more thing.',at:iso(NOW+30e3)},...items.filter(r=>r.thread!==moved0.thread)];
  await until(()=>!!document.querySelector('#ib-list [data-ib-event="99004"]'));await once();
  assert.ok(await page.evaluate(()=>{const r=document.querySelector('#ib-list .ib-item').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}),'in view');
  // scrolled down: the rows in view stay where they are
  const sc=await scroller();await sc.evaluate(e=>{e.scrollTop=300});
  const anchor=await page.evaluate(()=>{const it=[...document.querySelectorAll('#ib-list .ib-item')].find(x=>x.getBoundingClientRect().top>120);return [it.dataset.ibThread,it.getBoundingClientRect().top]});
  items=[row(99002,'Ada Moss','Lunch on Friday?',NOW+50e3),...items];
  await until(()=>!!document.querySelector('#ib-list [data-ib-event="99002"]'));
  const moved=await page.evaluate(a=>document.querySelector(`#ib-list [data-ib-thread="${a[0]}"]`).getBoundingClientRect().top-a[1],anchor);
  assert.ok(Math.abs(moved)<=1,`the list stays where it was: ${moved}`);await once();
  await sc.evaluate(e=>{e.scrollTop=0});
  // Check now reads every channel at once: "Checking…" while it runs, the new messages and the time as it ends
  await page.locator('#ib-bar .ib-fresh [data-check-now]').click();
  await until(()=>document.querySelector('#ib-bar .ib-fresh small')?.textContent==='Checking…');
  assert.deepEqual(actions,['check_now']);assert.equal(await page.locator('#ib-bar .ib-fresh [data-check-now]').count(),0,'no second press while it runs');
  await shot('inbox-checking');
  const at=await page.evaluate(()=>Date.now());
  items=[row(99003,'Pia Reyes','The slides are in.',at),...items];
  state.check={...state.check,phase:null,ended:iso(at),found:0,reviewed:iso(at)};state.connectors=state.connectors.map(c=>({...c,last_success:iso(at)}));
  await until(()=>!!document.querySelector('#ib-list [data-ib-event="99003"]')&&/^Checked just now$/.test(document.querySelector('#ib-bar .ib-fresh small')?.textContent));
  await page.locator('#ib-bar .ib-fresh [data-check-now]').waitFor();await once();
  await shot('inbox-after-check');
  await context.close();
 }
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'nothing else is changed');
 console.log('inbox fresh dashboard ok');
}finally{await browser?.close();server.close()}
