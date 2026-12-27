import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// First-use tips (firstTip): one quiet line under the buttons of the to-do it is about, one at a time. The ready draft's
// tip first; the first open to-do's names its real buttons (Ask for changes, Not needed), which
// work like the buttons themselves. Using a button or × closes the tip on the Machine (tip_done); an existing person
// (first_tips empty) sees none.
const dashboard=await dashboardPage();
// For you goes newest first whatever a to-do's chip says (#1225): the ready draft is the newest, so it leads the list
const now=new Date().toISOString(),later=new Date(Date.now()+1000).toISOString();let tips=['change','send'];
const cards=[{id:'p1',title:'Reply to Sam about pricing',body:'Sam asked for pricing.',status:'pending',scope:'work',created_at:now,event_ids:[1]},
 {id:'p2',title:'Book the venue',body:'Two options.',status:'pending',scope:'work',created_at:now,event_ids:[2]},
 {id:'r1',title:'Send Noor the contract',body:'Draft ready.',status:'prepared',scope:'work',created_at:later,preparation_status:'done',event_ids:[3],
  next_actions:[{kind:'email',revision:'v1',label:'Send to Noor',to:['noor@example.com'],to_name:'Noor',subject:'Contract',body:'Hi Noor'}]}];
const state=()=>({suggestions:cards,first_tips:tips,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(req.method==='POST'&&body){const b=JSON.parse(body);
  if(b.action==='tip_done'){tips=tips.filter(x=>x!==b.args.tip);res.end(JSON.stringify({first_tips:tips}));return}
  if(b.action==='decide'){res.end('{"status":"instructions"}');return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
// SHOT_DIR=<folder>: the answer form and the sent reply at 390 and 1440, light and dark
const shot=async(page,name)=>{if(!process.env.SHOT_DIR)return;const was=page.viewportSize();
 for(const colorScheme of ['light','dark'])for(const width of [390,1440]){await page.emulateMedia({colorScheme});await page.setViewportSize({width,height:844});await page.waitForTimeout(400);await page.screenshot({path:`${process.env.SHOT_DIR}/${name}-${width}-${colorScheme}.png`})}
 await page.emulateMedia({colorScheme:null});await page.setViewportSize(was)};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,scheme] of [[1100,'light'],[390,'dark']]){
  tips=['change','send'];
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-p1').waitFor();
  const shown=()=>page.locator('.first-tip').evaluateAll(n=>n.map(x=>[x.closest('article').id,x.dataset.tip,x.querySelector('.tip-text').textContent]));
  // The ready draft's tip, alone, under that to-do's buttons
  assert.deepEqual(await shown(),[['task-r1','send','You can edit it before it goes. It only goes out when you press Send.']]);
  assert.ok(await page.locator('#task-r1 .first-tip').evaluate(e=>e.previousElementSibling.classList.contains('actions')));
  // A tinted box with one line of text on a wide screen, clear of the buttons above it, never wider than the page
  const box=await page.locator('#task-r1 .first-tip').evaluate(e=>{const r=e.getBoundingClientRect(),a=e.previousElementSibling.getBoundingClientRect(),cs=getComputedStyle(e);
   return {h:r.height,gap:r.top-a.bottom,bg:cs.backgroundColor,icon:!!e.querySelector('.tip-icon')}});
  assert.ok(box.gap>=10&&box.icon&&box.bg!=='rgba(0, 0, 0, 0)',JSON.stringify(box));
  if(width>600)assert.ok(box.h<50,JSON.stringify(box));
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  // × closes it on the Machine; then the first open to-do in the list gets the other one, with that to-do's own labels
  assert.deepEqual(await callAfter(page,'tip_done',()=>page.locator('#task-r1 .tip-x').click()),{action:'tip_done',args:{tip:'send'}});
  await settled(shown,[['task-r1','change','Not quite right? Ask for changes tells me what to change. Not needed clears it.']]);
  // A list of decisions only: the first one's tip says Ask for changes
  cards.unshift(cards.pop());const ready=cards.shift();await page.evaluate(()=>refresh());
  // led by Do it: first that it only prepares, as the button's hover text says
  await settled(shown,[['task-p1','change','Prepares it. You check it before anything is sent.Not quite right? Ask for changes tells me what to change. Not needed clears it.']]);
  assert.equal(await page.locator('#task-p1 [data-choice="accept"]').getAttribute('title'),'Prepares it. You check it before anything is sent.');
  cards.push(ready);
  // Its button names work like the buttons: Ask for changes opens the editor, and the tip is gone for good
  assert.deepEqual(await callAfter(page,'tip_done',()=>page.locator('#task-p1 .first-tip [data-choice="change"]').click()),{action:'tip_done',args:{tip:'change'}});
  await page.locator('#feedback-p1').waitFor();
  await settled(shown,[]);
  await page.locator('#task-p1 [data-choice="cancel-change"]').click();
  assert.deepEqual(await shown(),[]);
  await page.reload();await page.locator('#task-p1').waitFor();assert.deepEqual(await shown(),[]);
  await context.close();
 }
 // Someone who already used to-dos: no tips anywhere; Review and send, when used first, also closes the send tip
 {tips=[];const context=await browser.newContext({viewport:{width:1100,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-p1').waitFor();
  assert.equal(await page.locator('.first-tip').count(),0);
  tips=['send'];await page.reload();await page.locator('#task-r1 .first-tip').waitFor();
  assert.deepEqual(await callAfter(page,'tip_done',()=>page.locator('#task-r1 [data-smart="v1"]').click()),{action:'tip_done',args:{tip:'send'}});
  await context.close()}
 // Its result asked something and the answer is on its way: the card is drawn as the result it was (todos-redo.js), which has
 // no Ask for changes to name. It draws without the tip (it once stopped on "undefined is not iterable", the answer saved).
 {tips=['change'];const was=cards.splice(0,cards.length,{id:'q1',title:'Send Pia the screens',body:'I found no link.',status:'prepared',preparation_status:'done',scope:'work',created_at:now,event_ids:[4],
   needs_owner:'What is the design link?',outcome:JSON.stringify({state:'needs_you',needs:'What is the design link?'})});
  const context=await browser.newContext({viewport:{width:390,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-q1').waitFor();await page.evaluate(()=>Promise.all([lazyPart('redo'),lazyPart('milestone')]));
  await page.locator('#task-q1 [data-choice="answer"]').click();await page.locator('#feedback-q1').fill('Say it follows today.');await shot(page,'answer');
  Object.assign(cards[0],{status:'instructions',preparation_status:'starting',preparation_started_at:now,latest_feedback:{id:'f1',feedback:'Say it follows today.',asked:['x'],created_at:now}});
  await callAfter(page,'decide',()=>page.locator('#task-q1 [data-choice="other"]').click());
  await page.waitForFunction(()=>/carry on/.test(document.querySelector('#toast')?.textContent||''));
  assert.equal(await page.locator('#feedback-q1').count(),0);
  await context.close();cards.splice(0,1,...was)}
 // A reply that went out reads Sent, without the run's "Drafted…"; one still to send, or with something left for them, doesn't
 {tips=[];const reply=(id,st,more)=>({id,title:'Reply '+id,body:'Drafted a short reply.',status:'prepared',scope:'work',created_at:now,preparation_status:'done',event_ids:[5],
   next_actions:[{kind:'email',revision:'v1',label:'Send',to:['noor@example.com'],subject:'Hi',body:'Hi Noor',...(st?{state:st}:{})}],...more});
  const went={status:'sent',message_id:'<m@example.com>',sent_at:now},was=cards.splice(0,cards.length,reply('s1',went),reply('s2'),reply('s3',went,{needs_owner:'send the quote on Tuesday'}));
  const context=await browser.newContext({viewport:{width:1100,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-s1').waitFor();
  const card=id=>page.locator('#task-'+id).innerText();
  const sent=await card('s1');assert.match(sent,/^Sent$/m);assert.match(sent,/Email sent at/);assert.doesNotMatch(sent,/Prepared|Drafted/);await shot(page,'sent');
  for(const id of ['s2','s3']){assert.doesNotMatch(await card(id),/^Sent$/m);assert.match(await card(id),/Drafted a short reply/)}
  await context.close();cards.splice(0,3,...was)}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('first tips ok');
