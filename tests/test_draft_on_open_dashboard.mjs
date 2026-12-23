import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Opening a to-do that waits for a reply asks the Machine for its draft (draft_on_open, machine/app/draft_on_open.py), once
// the owner stayed on it for a moment: not from the list, not for one left at once, not in a page that reloads by itself,
// and never again after {on:false}. While it is written the chat's one quiet line says so and Do it stays; then the draft is
// in its usual place, or the to-do is as it was. SHOT_DIR=<folder> also saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD);
const ID='d1d1d1d1d1d1d1d1',TWO='d2d2d2d2d2d2d2d2',now=new Date().toISOString();
const DRAFT='Hi Tobias,\n\nYes, the signed quote came in fine this morning. Nothing is left for you to do.\n\nBest,\nRobin';
const base=(id,title)=>({id,title,body:'Tobias asks whether the signed quote arrived.',status:'pending',scope:'work',created_at:now,event_ids:[1],early:0,source_line:'Email from Tobias Brandt'});
let cards,on,asked,active,items,late=null;  // late: the list the page still gets while the chat already knows
const reset=()=>{cards=[base(ID,'Tell Tobias the quote came in'),base(TWO,'Answer Ilse about the invoice')];on=true;asked=[];active=false;
 items=[{kind:'source',from:'Tobias Brandt',via:'email',title:'Signed quote',text:'Could you confirm you got the signed quote?',mine:false,at:Date.now()-36e5}]};
const writing=()=>{active=true;Object.assign(cards[0],{status:'accepted',early:1,preparation_status:'starting',preparation_opened:true,preparation_started_at:now})};
const ready=()=>{active=false;Object.assign(cards[0],{status:'prepared',early:1,preparation_status:'done',preparation_opened:false,outcome:JSON.stringify({state:'needs_you',needs:'check the draft and send it'}),
 next_actions:[{kind:'email',label:'Send reply',to:['tobias@fjordline.example'],to_name:'Tobias Brandt',from:'robin@larkspur.example',account_id:'work-mail',subject:'Re: Signed quote',body:DRAFT,revision:'r1'}]});
 items=[...items,{kind:'reply',text:'Confirms the quote came in.',drafts:[{kind:'email',to:['Tobias'],subject:'Re: Signed quote',body:DRAFT,reply:true}],at:Date.now()}]};
const back=()=>{active=false;cards[0]=base(ID,'Tell Tobias the quote came in')};
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(late?{...state(),suggestions:late}:state()));return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify({status:'starting',steps:[{title:'Writing the draft',at:null}]}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);
  if(r.action==='draft_on_open'){asked.push(r.args.id);if(on)writing();res.end(JSON.stringify(on?{on:true,started:true}:{on:false}));return}
  if(r.action==='card_chat'){const mine=r.args.suggestion_id===ID;
   res.end(JSON.stringify({session:active&&mine,status:cards[0].preparation_status||null,active:active&&mine,cursor:null,items,live:null,opened:active&&mine,step:active&&mine?{title:'Writing the draft',at:null}:null}));return}
  if(r.action==='decide'){late=null;asked.push(r.args.choice);cards[0].early=0;res.end(JSON.stringify({status:'accepted'}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const home='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,tag,scheme] of [[1440,900,'desktop','light'],[390,844,'phone','light'],[1440,900,'desktop','dark'],[390,844,'phone','dark']]){
  reset();
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'Europe/Brussels',hasTouch:tag==='phone',isMobile:tag==='phone',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();
  // The test's clock also replaces performance: how the page was loaded (a reload) stays the browser's own answer
  await page.addInitScript(()=>{window.realPerformance=performance});await page.clock.install();
  await page.addInitScript(()=>{performance.getEntriesByType=type=>realPerformance.getEntriesByType(type)});
  page.on('pageerror',e=>errors.push(e.message));
  const shot=async n=>{if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}-${scheme}.png`,animations:'disabled'})};
  const open=id=>page.evaluate(id=>chatGo(id),id),quiet=()=>page.clock.runFor(2200);  // the page's own clock: longer than the stay that counts
  const arrived=async()=>{for(let n=0;n<180&&!asked.length;n++)await new Promise(r=>setTimeout(r,50))};  // the request itself takes real time
  const doIt=page.locator('.chat-main [data-choice="accept"]:visible'),say=page.locator('#chat-log .chat-live .chat-live-say');
  await page.goto(home);await page.locator('#task-'+ID).waitFor();
  await quiet();assert.deepEqual(asked,[],'the list asks for nothing');
  await open(TWO);await page.clock.runFor(300);await page.evaluate(()=>{location.hash=''});await quiet();
  assert.deepEqual(asked,[],'one left at once is not drafted');
  await open(ID);await doIt.waitFor();await shot('before');
  await say.filter({hasText:'Writing the draft'}).waitFor({timeout:9000});
  assert.deepEqual(asked,[ID]);
  assert.equal(await page.locator('#toast.show').count(),0,'no notice');
  await doIt.waitFor();await shot('writing');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  // Not possible: the to-do as it was, with nothing said
  back();await page.locator('#chat-log .chat-live').waitFor({state:'detached',timeout:9000});await doIt.waitFor();
  assert.equal(await page.locator('#chat-status').textContent(),'');
  assert.equal(await page.locator('#chat-log .chat-note').count(),0);await shot('not-possible');
  // Ready: the draft in its usual place
  writing();await page.evaluate(()=>{refresh();chatPoll()});await say.waitFor({timeout:9000});
  ready();await page.getByText('Yes, the signed quote came in fine this morning.',{exact:false}).first().waitFor({timeout:12000});
  await page.locator('#chat-log .chat-live').waitFor({state:'detached',timeout:9000});
  assert.equal(await doIt.count(),0);await shot('ready');
  if(tag==='desktop'&&scheme==='light'){
   // Do it pressed meanwhile is a press on the same to-do
   reset();await page.goto(home+'?a');await page.locator('#task-'+ID).waitFor();await open(ID);await say.waitFor({timeout:9000});
   await doIt.click();await page.waitForFunction(()=>!document.querySelector('.chat-main [data-choice="accept"]'),null,{timeout:9000});
   assert.deepEqual(asked,[ID,'accept']);
   // The chat hears of it before the list does: Do it stays all the while
   reset();late=structuredClone(cards);await page.goto(home+'?c');await page.locator('#task-'+ID).waitFor();await open(ID);
   await say.filter({hasText:'Writing the draft'}).waitFor({timeout:9000});
   assert.equal(await doIt.count(),1,'Do it stays while the list is behind');await doIt.click();
   await page.waitForFunction(()=>!document.querySelector('.chat-main [data-choice="accept"]'),null,{timeout:9000});
   assert.deepEqual(asked,[ID,'accept']);
   // A link to it opens it for them; a reload of that page doesn't
   reset();on=false;await page.goto(home+'?b#chat='+ID);await doIt.waitFor();await quiet();await arrived();assert.deepEqual(asked,[ID]);
   await open(TWO);await quiet();assert.deepEqual(asked,[ID],'off: said once');
   reset();on=false;await page.reload();await doIt.waitFor();await quiet();assert.deepEqual(asked,[],'a reload is no opening');
   await page.evaluate(()=>{location.hash=''});await open(ID);await quiet();await arrived();assert.deepEqual(asked,[ID]);
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok - opening a to-do that waits for a reply writes its draft, once and quietly');
}finally{await browser?.close();server.close()}
