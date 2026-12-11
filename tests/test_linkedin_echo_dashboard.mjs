import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');
const en=await readCatalog('en'),english=key=>catalogText(en,key);

// Same Send path and dashboard as the Inbox. The fixture deliberately delivers the second
// provider copy first, then the first behind the live cursor. No calls leave localhost.
const words='Tuesday at ten works for me.',failed='I can bring the agenda.',origin=new URL('../',import.meta.url);
const cwd=fileURLToPath(origin),dump=execFileSync(process.env.PYTHON||'python3',['-c',`import sys,tempfile
sys.path[:0]=['.','tests']
from test_message_reply import dump_channels
with tempfile.TemporaryDirectory() as folder:
    print(dump_channels(folder))
`],{cwd,encoding:'utf8'});
const data=JSON.parse(dump),li=data.inbox.items.find(o=>o.channel==='linkedin'),original=data.originals['event='+li.id];
const now='2026-12-08T15:00:00Z',copy=(id,minute,body=words)=>({...original.originals[0],event_id:id,from:'You',body,
 occurred_at:`2026-12-08T15:0${minute}:00+00:00`,send_refs:['job-'+(id-900),'message-'+id]});
const early=copy(901,2),late=copy(902,6),other=copy(903,7,failed);
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const jobs=new Map();
let dashboard=await dashboardPage(),phase=0,seen=[];
const baseline=process.env.LINKEDIN_ECHO_BASELINE==='1',shots=process.env.LINKEDIN_ECHO_SHOTS;
if(shots)await mkdir(shots,{recursive:true});
if(baseline)for(const file of [
 'dashboard/events-reply-context.js','dashboard/events-reply-sent.js','dashboard/events-message-ticks.js',
 'dashboard/events-message.js','dashboard/events-thread-end.js','dashboard/inbox-fresh.js',
]){
 const changed=readFileSync(new URL(file,origin),'utf8');
 assert.ok(dashboard.includes(changed),file);
 dashboard=dashboard.replace(changed,()=>execFileSync('git',['show','HEAD:'+file],{cwd,encoding:'utf8'}));
}
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const json=x=>res.end(JSON.stringify(x));
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/inbox')return json(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null});
 if(url.pathname==='/api/originals'){
  const after=+url.searchParams.get('after');
  if(after){seen.push(after);
   if(baseline)return json({after:phase>=2&&after===li.id?[early,late]:[]});
   return json({after:phase>=1&&after===li.id?[late]:phase>=3&&after===late.event_id?[other]:[]});
  }
  return json(data.originals[decodeURIComponent(url.search.slice(1))]||{originals:[]})
 }
 if(url.pathname==='/api/action'&&req.method==='POST'){
  let body='';for await(const c of req)body+=c;
  const {action,args}=JSON.parse(body);
  if(action==='message_reply')return json(data.reply[args.event]||{});
  if(action==='message_info')return json(data.info[args.event]||{});
  if(action==='message_reply_send'){
   const id=String(jobs.size+1);jobs.set(id,'waiting');
   return json({suggestion_id:id,revision:1,from_options:[]});
  }
  if(action==='confirm_action')return json({status:'queued'});
  if(action==='message_reply_status'){
   const id=args.suggestion_id,job=jobs.get(id);
   if(job==='waiting')return json({state:'sending',cancel_send:{job_id:'job-'+id,approval_id:'approval-'+id}});
   if(job!=='sent')return json({state:job});
   const first=args.suggestion_id==='1',message=first?(phase>=2?early:null):(phase>=1?late:null);
   return json({state:'sent',job_ref:'job-'+args.suggestion_id,at:first?'2026-12-08T15:00:00Z':'2026-12-08T15:01:00Z',
    ...(message?{message,synced:true}:{})})
  }
 }
 const asset={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 const logo=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9-]+)\.svg$/);
 if(asset||logo){try{const path=asset?'brand/'+asset:'dashboard/logos/mono/'+logo[1]+'.svg';
  res.setHeader('Content-Type',asset?.endsWith('png')?'image/png':asset?'font/woff2':'image/svg+xml');res.end(readFileSync(new URL(path,origin)));return
 }catch{res.statusCode=404;return res.end()}}
 return json(url.pathname==='/api/events'?[]:{});
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of shots?[[1440,900],[1440,700],[390,844]]:[[1440,900]]){
  jobs.clear();phase=0;seen=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme:'dark',locale:'en-US',timezoneId:'UTC'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  await context.clock.install({time:Date.parse(now)});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  const row=page.locator(`#ib-list .ib-item[data-ib-thread="${li.thread}"]`);
  await row.locator(width>1100?'.ib-row':'[data-ib-reply], .ib-row').first().click();
  const box=page.locator('#send-ctx'),win=page.locator('#send-dialog');
  await box.locator('.convo-say').first().waitFor();
  const bubbles=box.locator('.convo-say').filter({hasText:words});
  const send=async (text,outcome='sent')=>{
   const id=String(jobs.size+1);
   const pending=box.locator('.convo-say').filter({hasText:text}).last().locator('.reply-send-state');
   const cancel=pending.getByRole('button',{name:english('Cancel'),exact:true});
   await win.locator('#send-body').fill(text);await win.locator('.reply-go').click();
   await cancel.waitFor();
   assert.equal(await pending.textContent(),english('Waiting to send')+english('Cancel'));
   jobs.set(id,'sending');
   await page.clock.runFor(1250);
   await pending.getByText(english('Sending…'),{exact:true}).waitFor();
   assert.equal(await cancel.count(),0,'a claimed reply cannot be canceled');
   jobs.set(id,outcome);
   await page.clock.runFor(1250);
   if(outcome==='sent')await pending.waitFor({state:'detached'});
  };
  await send(words);
  await page.clock.setSystemTime(Date.parse('2026-12-08T15:01:00Z'));
  await send(words);
  assert.equal(await bubbles.count(),2);
  phase=1;await page.evaluate(()=>window.threadRefresh());
  if(!baseline){
   await bubbles.locator('time[datetime="'+late.occurred_at+'"]').waitFor();
   await page.clock.runFor(5500);
   assert.equal(await bubbles.count(),2);
  }
  phase=2;await page.evaluate(()=>window.threadRefresh());await page.clock.runFor(5500);
  await bubbles.locator('time[datetime="'+early.occurred_at+'"]').waitFor();
  assert.equal(await bubbles.count(),baseline?4:2);
  if(!baseline){
   assert.deepEqual(await bubbles.locator('time').allTextContents(),['15:02','15:06']);
   assert.ok(seen.includes(late.event_id),'the cursor had already moved beyond the first reply');
  }
  if(shots){
   await page.evaluate(()=>document.fonts.ready);
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a instanceof CSSTransition&&a.playState==='running'));
   await page.screenshot({path:`${shots}/${baseline?'before':'after'}-${width}x${height}-dark.png`});
  }
  if(!baseline){
   phase=3;await send(failed,'not_sent');
   await box.getByRole('button',{name:'Retry'}).waitFor();
   await page.evaluate(()=>window.threadRefresh());
   await box.locator('time[datetime="'+other.occurred_at+'"]').waitFor();
   assert.equal(await box.locator('.convo-say').filter({hasText:failed}).count(),2);
   await box.getByRole('button',{name:'Retry'}).waitFor();
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
