import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do's line keeps what you act on: its state, due, how it repeats (only the rhythm beside a due day: "Due Tuesday",
// "Weekly"), who, the organization, the project, Personal under All and when it came in. That you added it, Work (the
// default area) and the whole repeat rule are under Details. A state still at work has a gently pulsing olive dot
// (static with reduced motion) that goes once it stops. Folded text keeps every line it shows at full contrast and ends
// in an ellipsis, never a fade, with one Show more.
const dashboard=await dashboardPage();
const ago=m=>new Date(Date.now()-m*6e4).toISOString(),day=d=>new Date(Date.now()+d*864e5).toISOString().slice(0,10);
const LONG='Robin asked for an update on the pilot rollout and the store list. The draft answers both, confirms the two pilot stores and proposes Monday for the next check-in, so the rollout can start on time with every store manager briefed.';
const fu=(id,name)=>({id,title:'Follow up with '+name,body:'',status:'accepted',scope:'work',created_at:ago(3),event_ids:[9],follow_up:{project:'Pilot '+name,project_id:'project:'+id,board:'Testers',group:'board:1',n:1,max:3,channel:'email',auto:false,state:'open',name}});
const cards=[
 {id:'a1',title:'Reply to Robin about the pilot',body:LONG,status:'pending',scope:'work',origin:'owner',created_at:ago(26),event_ids:[1]},
 {id:'b1',title:'Send the weekly numbers',body:'Collect them and send them.',status:'pending',scope:'work',created_at:ago(300),event_ids:[2],due:day(4),repeats:{rule:{unit:'week',n:1},anchor:day(4)}},
 {id:'c1',title:'Book a table for the team dinner',body:'Find a table for eight.',status:'accepted',scope:'personal',created_at:ago(5),event_ids:[3],preparation_status:'running',preparation_started_at:ago(1)},
 {id:'d1',title:'Book the venue',body:'Find a venue.',status:'accepted',scope:'personal',created_at:ago(5),event_ids:[4],preparation_status:'blocked',preparation_reason:'The site was down.',preparation_error:'site'},
 {id:'e1',title:'Confirm where to meet',body:'They asked for a place.',status:'pending',scope:'personal',created_at:ago(5),event_ids:[5],people:[{name:'Alexandra Montgomery-Featherstonehaugh Example'}]},
 fu('f1','Lee'),fu('f2','Kim')];
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,date_locale:'en-US',languages:{en:'English'},todo_scope:'all',saveable:true}});
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,motion] of [[1440,'no-preference'],[390,'reduce']]){
  const context=await browser.newContext({viewport:{width,height:900},reducedMotion:motion});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-a1').waitFor();
  const a=page.locator('#task-a1'),b=page.locator('#task-b1'),c=page.locator('#task-c1'),d=page.locator('#task-d1');
  // The line: no "Added by you", no Work; Personal stays under All. When it came in stays, at the end
  for(const x of [a,b])assert.equal(await x.locator('.meta').evaluate(m=>m.querySelectorAll('.added-by,span.chip.scope').length),0);
  assert.match(await a.locator('.meta .meta-side>time').innerText(),/^2[67] minutes ago$/);assert.equal(await a.locator('.meta').evaluate(m=>m.querySelector('.card-badges').lastElementChild.className),'meta-side');
  assert.equal(await c.locator('.meta span.chip.scope').innerText(),'Personal');
  // A chat the Graph has nobody for: its name, with no page to open, cut on one line when long
  const e=page.locator('#task-e1 .meta .chip.who');assert.equal(await e.count(),1);
  assert.deepEqual(await e.evaluate(n=>[n.tagName,n.querySelectorAll('a,img').length,n.textContent.trim(),n.offsetWidth<220,n.offsetHeight<30]),['SPAN',0,'Alexandra Montgomery-Featherstonehaugh Example',true,true]);
  // ...all under Details, reachable by its button (aria-controls)
  const fields=async x=>{await x.locator('.details-toggle').click();const panel=await x.locator('.details-toggle').getAttribute('aria-controls');
   assert.equal(await page.locator('#'+panel).isVisible(),true);return x.locator('.card-fields>div').evaluateAll(d=>Object.fromEntries(d.map(r=>[r.querySelector('dt').textContent,r.querySelector('dd').textContent])))};
  const fa=await fields(a);assert.equal(fa.Area,'Work');assert.match(fa.Added,/^2[67] minutes ago · by you$/)  // or 27 minutes, on a slow run
  // Due Tuesday · Weekly: the rhythm on the line, the rule in full under Details
  const rep=b.locator('.meta .chip.repeat');assert.match(await b.locator('.meta').innerText(),/Due \w+/);
  assert.equal((await rep.innerText()).trim(),'Weekly');assert.match((await fields(b)).Repeats,/^Repeats weekly on \w+day$/);
  // At work: the chip's dot pulses (static with reduced motion); a stopped one has no busy dot
  const pulses=name=>page.waitForFunction(name=>{const e=document.querySelector('#task-c1 .meta .chip.busy');return e&&getComputedStyle(e,'::before').animationName===name},name); // asked again: a list drawn anew meanwhile has no style on the old chip
  assert.equal(await c.locator('.meta .chip.busy').innerText(),'Preparing…');
  await pulses(motion==='reduce'?'none':'busy');
  assert.equal(await d.locator('.busy,.busy-dot').count(),0);
  // Text the dashboard cuts itself ends in one "…", never after the punctuation or space the cut landed on
  assert.deepEqual(await page.evaluate(()=>['before the rollout.','Hi Robin, ','Ready?!','so…','plain words'].map(ellipsis)),
   ['before the rollout…','Hi Robin…','Ready…','so…','plain words…']);
  assert.equal(await page.evaluate(()=>ncWords('Thanks for the call. And more words after it',21)),'Thanks for the call…');
  const w=page.locator('.fu-group .fu-progress');assert.equal(await w.innerText(),'Writing 2 follow-ups…');
  assert.equal(await w.locator('.busy-dot[aria-hidden="true"]').evaluate(e=>getComputedStyle(e).animationName),motion==='reduce'?'none':'busy');
  // Folded text: full contrast, an ellipsis, no fade, and one Show more that opens it
  const body=a.locator(':scope>.body');
  if(await body.evaluate(e=>e.classList.contains('clamp'))){
   assert.deepEqual(await body.evaluate(e=>{const s=getComputedStyle(e);return [s.webkitMaskImage||'none',s.maskImage||'none',s.webkitLineClamp,s.opacity]}),['none','none','2','1']);
   const more=a.locator('button.more');assert.equal(await more.count(),1);await more.click();
   assert.equal(await body.evaluate(e=>e.classList.contains('clamp')),false)}
  else assert.equal(width,1440,'the long body folds on a phone');
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('card meta dashboard ok');
