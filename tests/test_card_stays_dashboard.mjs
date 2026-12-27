import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir,readFile} from 'node:fs/promises';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Save changes on a prepared draft keeps the to-do where and as big as it is: the draft it is changing stays in sight,
// open or folded as it was and faded, what was asked shows read-only, with the row of a running to-do under it, where the change box
// was, with no Send, until the new draft takes its place; a change that fails leaves the draft as it was with its short
// reason. Nothing below it slides up under the pointer. Made-up data. SHOTS=<folder> saves the card before the press,
// right after Save changes and with the new draft, at 1280 and 390, light and dark.
const dashboard=await dashboardPage(process.env.PAGE),now=new Date().toISOString();
const OLD='Hi Noor,\n\nThanks for the quick answer. I read the lease again this morning. Then the second page still says March, so could you fix the date before we both sign it?\n\nBest,\nSam';
const NEW='Hi Noor,\n\nThanks for the quick answer. I read the lease again this morning.\n\nThen the second page still says March, so could you fix the date before we both sign it?\n\nBest,\nSam';
const draft=(body,revision)=>[{kind:'email',revision,label:'Send to Noor',to:['noor@example.com'],subject:'Lease date',body}];
const card={id:'lease',title:'Reply to Noor about the lease',body:'Noor sent the lease back with a question about the start date.',status:'prepared',scope:'work',created_at:now,event_ids:[1],next_actions:draft(OLD,'v1')};
const below={id:'next',title:'Book the room for Thursday',body:'The team asked for a room for the planning session.',status:'pending',scope:'work',created_at:now,event_ids:[2]};
let cards,posts=[];
const state=()=>({robot_at_work:true,suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'&&req.method==='POST'){const call=JSON.parse(body||'{}');if(call.action!=='todo_ready')posts.push(call);
  if(call.action==='decide'&&call.args?.choice==='other')cards[0]={...cards[0],status:'instructions',preparation_status:'running',preparation_started_at:new Date().toISOString(),latest_feedback:{feedback:call.args.feedback,created_at:new Date().toISOString()}};
  res.end(call.action==='decide'?'{"status":"instructions"}':'{}');return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify({status:cards[0].preparation_status||'ready',steps:[{title:'Reading the lease',look:'read'}]}));return}
 if(url.pathname.startsWith('/brand/work-')){res.setHeader('Content-Type','image/webp');res.end(await readFile(brandFile(url.pathname)));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const settle=page=>page.evaluate(async()=>{for(let i=0;i<2;i++)await new Promise(r=>requestAnimationFrame(r));await Promise.all(document.getAnimations().filter(x=>x.effect?.getComputedTiming().iterations!==Infinity).map(x=>x.finished))});  // not the dot of a state at work: it pulses until that state ends
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1280,900],[390,844]])for(const scheme of ['light','dark']){
  cards=[{...card},{...below}];posts=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-lease .draft').waitFor();
  const box=()=>page.evaluate(()=>{const r=document.querySelector('#task-lease').getBoundingClientRect(),n=document.querySelector('#task-next').getBoundingClientRect();return {top:r.top,height:r.height,next:n.top,scroll:scrollY}});
  const draftText=()=>page.locator('#task-lease .draft .db').innerText();
  const draftOpen=()=>page.locator('#task-lease .draft').evaluate(d=>!d.classList.contains('clamp')&&d.scrollHeight<=d.clientHeight+1);
  // The owner opened the draft in full, then asked for a change
  await page.locator('#task-lease [data-more]').click();assert.ok(await draftOpen(),'the draft opens in full');
  await page.locator('#task-lease [data-choice="change"]').evaluate(b=>b.click());
  await page.locator('#feedback-lease').fill('Start a new paragraph after Then');
  await page.waitForFunction(()=>lazyIn('redo'));
  await page.locator('#task-lease').evaluate(c=>c.scrollIntoView({block:'center'}));await settle(page);
  const before=await box(),shown=await draftText(),editor=await page.locator('#task-lease .change-editor').evaluate(r=>r.getBoundingClientRect().height);
  if(shots)await page.locator('#task-lease').screenshot({path:`${shots}/before-press-${width}-${scheme}.png`});
  await page.locator('#task-lease [data-choice="other"]').click();
  const sent=await waitForAction(posts,'decide');
  assert.deepEqual([sent.args.suggestion_id,sent.args.choice],['lease','other']);
  await page.locator('#feedback-lease').waitFor({state:'detached'});
  await page.waitForFunction(()=>document.querySelector('#task-lease')?.dataset.status==='instructions');await settle(page);
  // Right after the press, and once the page has the new status: the same place and size, the same draft, no Send
  const after=await box();
  console.log(`${width} ${scheme}: before top ${before.top.toFixed(1)} height ${before.height.toFixed(1)} (change box ${editor.toFixed(1)}); after Save top ${after.top.toFixed(1)} height ${after.height.toFixed(1)}; next card ${before.next.toFixed(1)} → ${after.next.toFixed(1)}`);
  if(shots)await page.locator('#task-lease').screenshot({path:`${shots}/after-save-${width}-${scheme}.png`});
  assert.equal(after.scroll,before.scroll,'the page keeps its scroll');
  assert.ok(Math.abs(after.top-before.top)<1,`the card keeps its top (${before.top} → ${after.top})`);
  // The box closed: the card is shorter by part of it, never longer, and only what is below it moves up
  assert.ok(after.height<before.height&&before.height-after.height<editor,`the card gives up only room of the closed change box (${before.height} → ${after.height}, box ${editor})`);
  assert.ok(Math.abs((before.next-after.next)-(before.height-after.height))<1,`the next to-do moves up by just that (${before.next} → ${after.next})`);
  assert.equal(await draftText(),shown,'the draft being changed stays in sight');
  assert.ok(await draftOpen(),'an open draft stays open');
  assert.equal(await page.locator('#task-lease .redo-box .prep-word').textContent(),'Making your change…');
  assert.equal(await page.locator('#task-lease textarea').count(),0,'no box is left open after Save changes');
  assert.equal(await page.locator('#task-lease .redo-asked').innerText(),'You asked: “Start a new paragraph after Then”','what was asked shows as text');
  // and what it does right now, as on any to-do it works on, under what was asked, with the robot beside it
  // in one row with its clock: the words that stood there go once it has a step
  const doing=page.locator('#task-lease .redo-box .prep-main');await doing.locator('.steps li').getByText('Reading the lease').waitFor();
  await page.waitForFunction(()=>document.documentElement.matches('.aw-on')&&/work-read-s/.test(getComputedStyle(document.querySelector('#task-lease .redo-box .prep-main'),'::before').backgroundImage));await settle(page);
  const gap=await page.evaluate(()=>{const c=document.querySelector('#task-lease'),y=q=>c.querySelector(q).getBoundingClientRect(),a=y('.redo-asked'),p=y('.redo-box .prep-main'),b=y('.actions');return {above:p.top-a.bottom,below:b.top-p.bottom}});
  console.log(`${width} ${scheme}: step ${JSON.stringify(gap)}`);assert.ok(gap.above>=4&&gap.above<=12&&gap.below>=10,JSON.stringify(gap));
  assert.ok(!await doing.locator('.prep-word').isVisible(),'one line: the step says it');assert.equal(await page.locator('#task-lease .redo-box label').count(),0);
  const middle=await page.evaluate(()=>['.steps li','.elapsed'].map(q=>{const r=document.querySelector('#task-lease .redo-box '+q).getBoundingClientRect();return r.top+r.height/2}));assert.ok(Math.abs(middle[0]-middle[1])<=1,'the step and its clock on one line: '+middle);
  if(shots)await page.locator('#task-lease').screenshot({path:`${shots}/step-${width}-${scheme}.png`});
  assert.equal(await page.locator('#task-lease [data-smart]').count(),0,'no Send while it changes');
  // The new draft takes the old one's place, with its Send back
  cards[0]={...card,next_actions:draft(NEW,'v2'),latest_feedback:cards[0].latest_feedback};
  await page.evaluate(()=>refresh());
  await page.waitForFunction(()=>document.querySelector('#task-lease')?.dataset.status==='prepared');await settle(page);
  const ready=await box();
  assert.ok(Math.abs(ready.top-before.top)<1,`the card keeps its top with the new draft (${before.top} → ${ready.top})`);
  assert.match(await draftText(),/morning\.\n+Then the second page/);
  assert.equal(await page.locator('#task-lease .redo-box').count(),0);
  assert.equal(await page.locator('#task-lease [data-smart]').count(),1);
  console.log(`${width} ${scheme}: new draft top ${ready.top.toFixed(1)} height ${ready.height.toFixed(1)}`);
  if(shots)await page.locator('#task-lease').screenshot({path:`${shots}/new-draft-${width}-${scheme}.png`});
  // A change that fails leaves the draft as it was, with its short reason
  if(width===1280&&scheme==='light'){
   cards[0]={...cards[0],status:'instructions',preparation_status:'blocked',preparation_reason:'I couldn’t make that change. Try again or say it differently.'};
   await page.evaluate(()=>refresh());await page.waitForFunction(()=>document.querySelector('#task-lease')?.dataset.status==='instructions');
   assert.match(await draftText(),/morning\.\n+Then the second page/);
   assert.match(await page.locator('#task-lease').innerText(),/couldn’t make that change/);
   assert.equal(await page.locator('#task-lease [data-smart]').count(),0);
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('card stays ok');
}finally{await browser?.close();server.close()}
