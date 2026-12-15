import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {rowInk} from './key_centers.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Go through's Ask for changes, on a slow Machine. C opens the box in the action row (no global key moves: the dialog
// keeps them), keyed Send changes (Ctrl+Enter) and Back (Esc, which never closes the run). The box keeps one height
// focused or not. Ctrl+Enter shows Rewriting… with the changes asked at once, while the decision is still being saved,
// and Next goes on without waiting for it. The new draft comes back into the run, marked New draft. A to-do that asks
// the owner something, or one still being prepared, is in the run (or counted at its end), never left out silently.
// All made up; nothing is sent. SHOTS=<folder> saves screenshots, light and dark.
const dashboard=await dashboardPage();
const at=h=>new Date(Date.now()-h*36e5).toISOString();
const id=n=>(n+'').padStart(2,'0').repeat(8);
const mail=(rev,body)=>[{kind:'email',label:'Send reply',revision:rev,to:['sam@harbor.example'],to_name:'Sam Rivera',subject:'Re: Workshop',body}];
const base=()=>[
 {id:id(1),title:'Reply about the workshop',body:'Drafted a yes.',status:'prepared',preparation_status:'done',scope:'work',created_at:at(1),event_ids:[1],next_actions:mail('aa11bb22cc33','Hi Sam,\n\n2 pm works.\n\nAlex')},
 {id:id(2),title:'Decide which plan to keep',body:'Two seats are unused.',status:'prepared',preparation_status:'done',owner_step:1,needs_owner:'Do you want to keep both seats?',scope:'work',created_at:at(2),event_ids:[2]},
 {id:id(3),title:'Check the venue contract',body:'Reading the new terms.',status:'accepted',preparation_status:'running',preparation_started_at:at(.05),scope:'work',created_at:at(3),event_ids:[3]}];
let cards,posts,decided;
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},done_counts:{all:0},clear_pace:45});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type','font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/cards/done'){res.end(JSON.stringify({cards:[],next:null,total:0}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify({counts:{}}));return}
 if(url.pathname==='/api/events'){res.end('[]');return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body),a=r.args||{};
  if(r.action==='decide'){posts.push([a.suggestion_id,a.choice,a.feedback]);await decided;const c=cards.find(x=>x.id===a.suggestion_id);
   if(a.choice==='other')Object.assign(c,{status:'instructions',preparation_status:'running',preparation_started_at:new Date().toISOString()});
   res.end(JSON.stringify({status:c.status}));return}
  if(r.action==='confirm_action'){posts.push([a.suggestion_id,'send']);res.statusCode=400;res.end(JSON.stringify({error:'Not here.'}));return}
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,cursor:'k1',items:[]}:{}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[1440,900,'light'],[390,844,'dark'],...shots?[[1440,900,'dark'],[390,844,'light']]:[]]){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:scheme,deviceScaleFactor:3});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  const run=page.locator('#clear-run'),box=run.locator('#cr-ask'),title=()=>run.locator('.cr-title').textContent();
  const shot=async s=>{if(shots)await page.screenshot({path:`${shots}/go-through-${s}-${width}-${scheme}.png`})};
  let release;cards=base();posts=[];decided=new Promise(r=>release=r);
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+id(1)).waitFor();
  await page.locator('#section-foryou [data-clear-run]').click();await run.waitFor({state:'visible'});
  // the one that asks the owner something is in the run; the one still being prepared is not (yet)
  assert.equal(await run.locator('.cr-pos').textContent(),'1 of 2');
  // C opens the box, in the action row, with its keys
  await page.keyboard.press('c');await box.waitFor();
  assert.deepEqual(await run.locator('.cr-acts>button').evaluateAll(bs=>bs.map(b=>b.dataset.cr)),['ask-save','ask-back']);
  assert.equal(await run.locator('[data-cr="ask-back"] kbd').textContent(),'Esc');
  assert.match(await run.locator('[data-cr="ask-save"] kbd').textContent(),/^(Ctrl\+|⌘)Enter$/);
  assert.equal(await box.evaluate(x=>document.activeElement===x),true,'the box has the focus');
  // by ink, within a device pixel: each label and key badge on its button's middle, each key in its badge; the box
  // spans the row, its buttons one line under it with the same height and gap as the to-do's own row
  await page.evaluate(()=>document.fonts.ready);
  const ink=await rowInk(page,run.locator('.cr-acts'));assert.equal(ink.length,2);assert.equal(ink.filter(x=>'badge' in x).length,mobile?0:2);
  for(const x of ink)for(const v of [x.label,x.badge??0,x.glyph??0])assert.ok(Math.abs(v)<=0.34,'off center: '+JSON.stringify(x));
  const geo=await run.locator('.cr-acts').evaluate(r=>{const [t,...bs]=r.children,q=e=>e.getBoundingClientRect(),rr=q(r),cs=getComputedStyle(r);
   return {box:[Math.round(q(t).left-rr.left-parseFloat(cs.paddingLeft)),Math.round(rr.right-parseFloat(cs.paddingRight)-q(t).right)],below:bs.every(b=>q(b).top>=q(t).bottom),h:[...new Set(bs.map(b=>Math.round(q(b).height)))]}});
  assert.deepEqual(geo.box,[0,0],'the box spans the row: '+JSON.stringify(geo));assert.ok(geo.below,'the buttons sit under the box');assert.equal(geo.h.length,1);
  // one height, focused or not
  const h=()=>box.evaluate(x=>x.getBoundingClientRect().height),h1=await h();
  await run.locator('.cr-title').click();assert.equal(await h(),h1,'the box jumps on blur');await box.focus();
  // it grows with what is typed
  await box.fill('One.\nTwo.\nThree.\nFour.');assert.ok(await h()>h1,'the box grows');await box.fill('');
  // Esc goes back, never out of the run
  await page.keyboard.press('Escape');await run.locator('[data-cr="ask"]').waitFor();
  assert.ok(await run.evaluate(d=>d.open),'Esc closed the run');
  await shot('default');
  // Ctrl+Enter: Rewriting… at once, while the Machine is still saving it
  await page.keyboard.press('c');await box.fill('Say 3 pm instead.');await shot('ask-typed');
  await page.keyboard.press('Control+Enter');
  await run.locator('.cr-redo').waitFor({timeout:2000});
  assert.match(await run.locator('.cr-redo').innerText(),/^Rewriting…\s+Say 3 pm instead\.$/);
  await waitForAction(posts,p=>p[1]==='other'); // the page shows it before the request lands here
  assert.deepEqual(posts,[[id(1),'other','Say 3 pm instead.']]);
  assert.equal(await run.locator('[data-cr="go"] span').textContent(),'Next');
  await shot('rewriting');
  // Next goes on without waiting for the save
  await page.keyboard.press('Enter');await page.waitForFunction(()=>document.querySelector('#clear-run .cr-title')?.textContent==='Decide which plan to keep');
  // a to-do that asks: its question, and Answer
  assert.equal(await run.locator('.draft-why').textContent(),'Do you want to keep both seats?');
  assert.equal(await run.locator('[data-cr="ask"] span').textContent(),'Answer');
  release();
  // the end counts the ones still being prepared
  await run.locator('[data-cr="skip"]').click();await run.locator('.cr-end').waitFor();
  assert.match(await run.locator('.cr-end').innerText(),/2 more to-dos are still being prepared\./);
  // the new draft comes back into the run, marked (once the run has seen it being prepared: a tick, 1.5 s)
  await page.waitForFunction(i=>cr?.w.get(i)?.p,id(1));
  Object.assign(cards[0],{status:'prepared',preparation_status:'done',next_actions:mail('dd44ee55ff66','Hi Sam,\n\n3 pm works.\n\nAlex')});
  await page.evaluate(()=>refresh());
  await run.locator('.cr-new').waitFor({timeout:5000});
  assert.equal(await title(),'Reply about the workshop');
  assert.equal(await run.locator('.cr-new').textContent(),'New draft');
  assert.match(await run.locator('.cr-draft').innerText(),/3 pm works/);
  await shot('new-draft');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  assert.ok(!posts.some(p=>p[1]==='send'),'nothing sent');
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
