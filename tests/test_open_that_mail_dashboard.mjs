import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A link to one email (a bill on the Admin page, a search) opens its thread at that email, not at the newest one (events-reply-gmail.js): its top
// under the window's head, at once and after every email's own page has loaded and grown, also when it is one of those a long thread folds. The
// Inbox and a to-do still open at the newest. Real handlers' answers (tests/test_message_reply.py dump_channels), made-up mail.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,at=rows.findIndex(r=>r.channel==='email'),ID=rows[at].id,NOW=Date.parse('2026-12-08T15:00:00Z');
const page_=data.originals[`event=${ID}`],newest=page_.originals[0],older=page_.around.before[0],SUBJECT='A new invoice is ready';
const day=n=>new Date(NOW-n*86400000).toISOString().replace('.000Z','+00:00');
// a thread: `many` earlier emails (1000, 1001, …) before the newest; what the server gives for the one a link names
let many=1;
const one=i=>({...older,event_id:1000+i,key:`m${i}@x.example`,title:SUBJECT,occurred_at:day(many-i+1),body:`Invoice ${i} is ready.`,format:'html'});
const thread=id=>{const mails=[...Array.from({length:many},(_,i)=>one(i)),{...newest,title:SUBJECT,format:'html'}],i=mails.findIndex(m=>m.event_id===+id);return i<0?null:{originals:[mails[i]],around:{...page_.around,event_id:+id,before:mails.slice(0,i),after:mails.slice(i+1)}}};
const reply=id=>+id===ID||+id>=1000?{...data.reply[ID],subject:'Re: '+SUBJECT}:data.reply[id];
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage();
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),json=x=>res.end(JSON.stringify(x)),q=url.searchParams;res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/inbox')return json(['','0'].includes(q.get('cursor')||'')?data.inbox:{items:[],next:null});
 if(url.pathname==='/api/originals'){const a=!q.has('before')&&thread(q.get('event'));if(!a){res.statusCode=404;return json({error:'Original not available'})}return json(a)}
 if(url.pathname==='/api/email')return setTimeout(()=>json({html:`<div style="height:1400px">An invoice of its own, ${q.get('event')}</div>`}),400);  // later than the thread, and far taller than its text
 if(req.method==='POST'&&url.pathname==='/api/action'){let s='';req.on('data',c=>s+=c);req.on('end',()=>{let b={};try{b=JSON.parse(s)}catch{}const a=b.action==='message_reply'&&!b.args?.draft&&reply(b.args?.event);if(!a){res.statusCode=400;return json({error:'Not in this test'})}json(a)});return}
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');return res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)))}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/api/person-photo')){res.statusCode=404;return res.end()}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900]]){
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'UTC'});await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const win=page.locator('#send-dialog');
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  // how far a message's top is under the window's head
  const gap=ev=>win.evaluate((d,ev)=>d.querySelector(`#send-thread [data-ev="${ev}"]`).parentElement.getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom,String(ev));
  const loaded=ev=>page.waitForFunction(ev=>{const b=document.querySelector(`#send-thread [data-ev="${ev}"]`);return b&&b.offsetHeight>1000},String(ev),{timeout:15000});
  const under=async(ev,why)=>{await win.locator('#send-thread .reply-last').waitFor();let far;
   for(const end=Date.now()+4000;;await new Promise(r=>setTimeout(r,50))){far=await gap(ev);if(Math.abs(far)<=3||Date.now()>end)break}
   assert.ok(Math.abs(far)<=3,`${why}: ${far}px from the head`);await loaded(ev);await page.waitForTimeout(500);far=await gap(ev);assert.ok(Math.abs(far)<=3,`${why}, its page loaded: ${far}px from the head`)};
  const shut=async()=>{await win.evaluate(d=>d.close());await page.waitForFunction(()=>!document.querySelector('#send-dialog').open)};
  for(const [n,ev,why] of [[1,1000,'the older of two'],[8,1004,'one a long thread folds'],[8,1000,'the first of a long thread']]){many=n;
   await page.evaluate(id=>openEvent(String(id),'A bill'),ev);await under(ev,`${width}: ${why}`);
   assert.equal(await win.locator(`details.mg-msg:has(>[data-ev="${ev}"])`).evaluate(x=>x.open),true,`${width}: ${why} is open`);await shut()}
  many=1;
  await page.evaluate(id=>lazyRun('replywin',()=>openReply(id,null,0,{id:7,ids:[id]})),1000);await under(ID,`${width}: a to-do opens at the newest`);await shut();
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());await page.locator('#ib-list .ib-item').nth(at).waitFor();
  await page.locator('#ib-list .ib-item').nth(at).locator('.ib-row').click();await under(ID,`${width}: the Inbox opens at the newest`);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('open that mail ok');
