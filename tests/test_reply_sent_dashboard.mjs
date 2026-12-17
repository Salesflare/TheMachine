import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');
const en=await readCatalog('en'),english=key=>catalogText(en,key);

// Send in the reply window (events-reply-sent.js): the window stays open, the box empty and focused, and what was
// sent is at the bottom at once as the owner's own, "Sending…" where its time goes, then the time; its Inbox row reads
// "You: …" at once. A reload has it there still (machine/store/sent_echo.py kept it as the conversation's message).
// A send that didn't go says Not sent · Retry and Retry sends it again. The Machine's answers come from the real
// handlers (tests/test_message_reply.py dump_channels, made-up messages), before and after the outbox sent it through
// a stand-in transport. The fixture serves the dashboard's lazy scripts as the Machine does; no live sends.
// REPLY_SENT_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url),SAID='See you Monday.';
const dump=sent=>{const py=`import json,sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
from machine.web.serving import dashboard_files
with tempfile.TemporaryDirectory() as folder:
    data=json.loads(r.dump_channels(folder${sent?`, sent=('wa', ${JSON.stringify(sent)})`:''}))
    print(json.dumps([data${sent?'':", *dashboard_files('fixture', 'owner', '/')"}]))`;
 const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],
  {cwd:fileURLToPath(root),encoding:'utf8',maxBuffer:1<<24});
 assert.equal(run.status,0,run.stderr);return JSON.parse(run.stdout)};
const [before,dashboard,scripts]=dump(''),[after]=dump(SAID),NOW=Date.parse('2026-12-08T15:02:00Z');  // the outbox sent it at 15:01
const wa=before.inbox.items.find(r=>r.channel==='whatsapp'&&!before.reply[r.id].group);
const kept=after.originals['event='+wa.id].around.after.find(o=>o.body===SAID);
assert.equal(after.inbox.items.find(r=>r.thread===wa.thread).what,SAID,'the Machine has it as the conversation\'s newest');
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const shots=process.env.REPLY_SENT_SHOTS;
const jobs=new Map();
let data=before,nextJob='sending',sends=[],confirms=[],cancels=[],synced=false,claimOnCancel=false;
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const script=url.pathname.slice(1);
 if(Object.hasOwn(scripts,script)){res.setHeader('Content-Type','text/javascript');res.end(scripts[script]);return}
 if(url.pathname==='/api/session'){res.end('{"csrf":"fixture"}');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'&&url.searchParams.has('after')){res.end(JSON.stringify({after:synced&&url.searchParams.get('after')===String(wa.id)?[kept]:[]}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req),a=b.args||{};
  if(b.action==='message_info'){res.end(JSON.stringify(data.info[a.event]||{}));return}
  // Send: kept, confirmed, and the job's state as message_reply_status says it; what the Machine has once it went
  if(b.action==='message_reply_send'){
   sends.push(a);const id='r'+sends.length;jobs.set(id,nextJob);
   res.end(JSON.stringify({suggestion_id:id,revision:1,from_options:[]}));return}
  if(b.action==='confirm_action'){confirms.push(a.suggestion_id);res.end('{"status":"queued"}');return}
  if(b.action==='message_reply_status'){
   const job=jobs.get(a.suggestion_id);
   if(job==='sent')data=after;
   res.end(JSON.stringify({state:job==='queued'?'sending':job,delivery:kept.delivery,send_ref:a.suggestion_id==='r1'?kept.send_ref:undefined,
    ...(job==='queued'?{cancel_send:{job_id:a.suggestion_id,approval_id:'approval'}}:{})}));return}
  if(b.action==='cancel_send'){cancels.push(a);const job=jobs.get(a.job_id);
   if(job!=='queued'||claimOnCancel){if(job==='queued')jobs.set(a.job_id,'sending');res.end('{"status":"too_late"}')}
   else{jobs.set(a.job_id,'cancelled');res.end('{"status":"cancelled"}')}return}
  let r=b.action==='message_reply'&&!a.draft&&data.reply[a.event];
  if(r&&a.event===wa.id&&jobs.get('r1')==='sending')r={...r,recent:[{sid:'r1',rev:1,anchor:wa.id,body:SAID,
   from:'You',kind:kept.kind,chat:kept.chat,occurred_at:new Date(NOW).toISOString(),pend:'sending'}]};
  if(!r){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(r));return}
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[1440,700,'dark'],[390,844,'light'],[390,844,'dark']]:[[1440,900,'light'],[390,844,'dark']];
 for(const [width,height,scheme] of sizes){
  jobs.clear();data=before;nextJob='sending';sends=[];confirms=[];cancels=[];synced=claimOnCancel=false;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',hasTouch:width===390});
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),split=width>1100;
  const shot=async name=>{if(shots){await page.evaluate(async()=>{
   await document.fonts.ready;await Promise.all([...document.images].filter(i=>i.getBoundingClientRect().width).map(i=>i.decode()))
  });await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`,animations:'disabled'})}};
  const mine=()=>page.evaluate(()=>[...document.querySelectorAll('#send-ctx .convo-turn.me .convo-say')].map(s=>[s,s.nextElementSibling?.matches('small')&&s.nextElementSibling].map(x=>x?x.innerText.trim():'').join(' ').trim()).at(-1)||'');  // with what's under it
  const row=()=>page.locator(`#ib-list .ib-item[data-ib-thread="${wa.thread}"]`);
  const open=async()=>{await row().locator(split?'.ib-row':'[data-ib-reply], .ib-row').first().click();
   await page.waitForFunction(()=>document.querySelector('#send-dialog')?.open&&document.querySelector('#send-ctx .convo-say'))};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());await row().waitFor();
  await open();
  // Send: still open, the box empty and focused, the words at the bottom as the owner's, Sending… in its time's place
  await win.locator('#send-body').fill(SAID);await win.locator('.reply-go').click();
  await page.waitForFunction(()=>/Sending…/.test(document.querySelector('#send-ctx')?.innerText||''),null,{timeout:8000}).catch(async e=>{
   throw new Error(`${e.message}\n${errors.join('\n')}\n${await page.evaluate(()=>[document.querySelector('#send-error')?.textContent,document.querySelector('#send-dialog').open,document.querySelector('#send-ctx')?.innerHTML.slice(-800)].join('\n'))}`)});
  assert.ok(await win.evaluate(d=>d.open),'the window stays open');
  assert.match(await mine(),/^See you Monday\.\s*Sending…$/);
  assert.equal(await win.locator('.convo-say').filter({hasText:SAID}).locator('.msg-tick').count(),0);
  assert.equal(await win.locator('#send-body').inputValue(),'');
  assert.ok(await page.evaluate(()=>document.activeElement?.id==='send-body'),'the box has the focus');
  assert.equal(await row().locator('.ib-what').innerText(),`You: ${SAID}`,'its Inbox row at once');
  assert.equal(await row().locator('.ib-at').innerText(),'15:02');
  await page.clock.runFor(1200);assert.deepEqual([sends.map(s=>s.body),confirms],[[SAID],['r1']]);
  const cancel=win.locator('#send-ctx').getByRole('button',{name:english('Cancel'),exact:true});
  assert.equal(await cancel.count(),0,'the worker has already started sending');
  await shot('sending');
  await win.evaluate(d=>d.close());await open();
  assert.match(await mine(),/^See you Monday\.\s*Sending…$/,'reopening while the send is in flight');
  assert.equal(await win.locator('#send-body').inputValue(),'','reopening does not bring the approved text back to the composer');
  if(split){
   await page.reload();await row().waitFor();
   if(!await win.evaluate(d=>d.open))await open();
   await win.locator('.convo-say',{hasText:SAID}).waitFor();
   assert.match(await mine(),/^See you Monday\.\s*Sending…$/,'after reload while the outbox is still sending');
   assert.equal(await win.locator('#send-body').inputValue(),'','the approved reply is not restored as an unsent draft');
   assert.deepEqual(confirms,['r1'],'opening a pending message never re-approves it');
  }
  // it went: its time where Sending… was
  jobs.set('r1','sent');await page.clock.runFor(1200);
  await page.waitForFunction(()=>!/Sending…/.test(document.querySelector('#send-ctx').innerText));
  const notice=page.locator('#toast.show');
  assert.equal(await notice.textContent(),english('Sent.'));
  assert.equal(await notice.locator('[data-toast-open]').count(),0);
  assert.match(await mine(),/^See you Monday\.\s*15:02$/);
  await win.locator('.convo-say').filter({hasText:SAID}).locator('[data-delivery=sent]').waitFor();
  synced=true;await page.evaluate(()=>threadRefresh());
  await win.locator('[data-delivery-id="'+kept.event_id+'"]').waitFor();
  assert.equal(await win.locator('.convo-say').filter({hasText:SAID}).count(),1,'the stored send replaces its temporary bubble');
  assert.ok(await win.evaluate(d=>d.open),'still open');await shot('sent');
  await win.evaluate(d=>d.close());await open();
  assert.equal(await win.locator('.convo-say').filter({hasText:SAID}).count(),1,'reopening in the same second shows the sent reply');
  if(split){  // a reload: it's there, the Machine's own (sent_echo)
   await page.reload();await page.waitForFunction(()=>document.querySelector('#send-dialog')?.open&&document.querySelector('#send-ctx .convo-say'));
   assert.match(await mine(),/^See you Monday\.\s*15:01$/,'after a reload');
   assert.equal(await row().locator('.ib-what').innerText(),`You: ${SAID}`)}
  // one that didn't go: Not sent · Retry, Retry sends it again
  nextJob='not_sent';await win.locator('#send-body').fill('And Tuesday?');await win.locator('.reply-go').click();
  await page.clock.runFor(1200);await page.waitForFunction(()=>/Not sent · Retry/.test(document.querySelector('#send-ctx').innerText));
  assert.match(await mine(),/^And Tuesday\?\s*Not sent · Retry$/);assert.ok(await win.evaluate(d=>d.open));await shot('not-sent');
  assert.equal(await win.locator('.convo-say').filter({hasText:'And Tuesday?'}).locator('.msg-tick').count(),0);
  jobs.set('r2','sent');await win.locator('#send-ctx small button',{hasText:'Retry'}).click();await page.clock.runFor(1200);
  await page.waitForFunction(()=>!/Not sent/.test(document.querySelector('#send-ctx').innerText));
  assert.equal(confirms.at(-1),confirms.at(-2),'Retry confirms the same reply');assert.equal(sends.length,2,'kept once');

  // Keep the restored draft to one line on a phone, so the check isolates the notice from normal textarea growth.
  const words='I have the samples.';
  const draft=win.locator('#send-body'),ctx=win.locator('#send-ctx'),bubble=ctx.locator('.convo-say',{hasText:words}),note=win.locator('#send-error');
  const composerTop=async()=>{await quiet(page);return (await win.locator('#send-editor').boundingBox()).y};
  const queue=async()=>{nextJob='queued';await draft.fill(words);await win.locator('.reply-go').click();await cancel.waitFor();
   assert.equal(await bubble.locator('.send-pending').textContent(),english('Waiting to send')+english('Cancel'));
   assert.equal(await bubble.getByRole('button').count(),1,'only one cancel control');
   assert.equal(await bubble.locator('summary').count(),0,'no cancel menu');return composerTop()};
  const waitingTop=await queue();await shot('cancel-waiting');
  await cancel.click();
  await bubble.waitFor({state:'detached'});
  assert.equal(await draft.inputValue(),words,'the canceled text returns to the empty composer');
  assert.equal(await note.textContent(),english('Canceled'));
  assert.equal(await composerTop(),waitingTop,'restoring the draft does not move the composer');
  assert.deepEqual(cancels,[{job_id:'r3',approval_id:'approval'}]);
  await shot('cancel-restored-draft');

  const queuedTop=await queue();claimOnCancel=true;await cancel.click();  // the worker wins admission before the click reaches the server
  await cancel.waitFor({state:'detached'});await bubble.waitFor();
  assert.equal(await draft.inputValue(),'');
  assert.equal(await note.textContent(),english('Can’t cancel now'));
  assert.equal(await bubble.locator('.reply-send-state').textContent(),english('Sending…'));
  assert.equal(await composerTop(),queuedTop,'the too-late notice does not move the composer');
  await shot('cancel-too-late');
  jobs.set('r4','sent');claimOnCancel=false;await page.clock.runFor(1200);
  await page.waitForFunction(()=>!/Sending…/.test(document.querySelector('#send-ctx').innerText));

  const older='One more sample board.';
  await draft.fill(older);await win.locator('.reply-go').click();await cancel.waitFor();
  await draft.fill('A different draft.');const editingTop=await composerTop();await cancel.click();
  await ctx.locator('.convo-say',{hasText:older}).waitFor({state:'detached'});
  assert.equal(await draft.inputValue(),'A different draft.');
  await note.getByRole('button',{name:english('Edit'),exact:true}).waitFor();
  assert.equal(await composerTop(),editingTop,'the notice and Edit link do not move the composer');
  await shot('cancel-canceled');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('reply sent dashboard ok');
}finally{await browser?.close();server.close()}
