import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {rowInk} from './key_centers.mjs';
const {chromium}=await import('./browser.mjs');

// Go through has Done (D on a computer), the card's own path: the decision posts 'complete', the run goes on to
// the next to-do, and the toast with Undo shows over the dialog and can be pressed there. Undo reopens it and the run
// goes back to it. The end counts it as cleared. The action row stays one line on a computer and its secondary buttons
// one line under Send on a phone, each key centered on its label. All made up; nothing is sent. SHOTS=<folder> saves
// screenshots (light and dark) and 3x crops of the action row.
const dashboard=await dashboardPage();
const at=h=>new Date(Date.now()-h*36e5).toISOString();
const id=n=>(n+'').padStart(2,'0').repeat(8);
const base=()=>[
 {id:id(1),title:'Renew the parking permit',body:'It runs out at the end of the month.',status:'pending',scope:'personal',created_at:at(1),event_ids:[1]},
 {id:id(2),title:'Answer the question about the invoice',body:'Drafted a reply.',status:'prepared',scope:'work',created_at:at(2),event_ids:[2],
  next_actions:[{kind:'email',label:'Send reply',revision:'aa11bb22cc33',to:['lee@ledger.example'],to_name:'Lee Park',subject:'Invoice',body:'Hi Lee,\n\nIt was paid on Monday. The receipt is attached.\n\nThanks'}]},
 {id:id(3),title:'Order printer paper',body:'The office is almost out.',status:'pending',scope:'work',created_at:at(3),event_ids:[3]}];
let cards,posts;
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},done_counts:{all:0},clear_pace:45});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 // the app's own fonts, so the row is measured in the font people see (not whatever the computer falls back to)
 const asset={'/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type','font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/cards/done'){res.end(JSON.stringify({cards:[],next:null,total:0}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify({counts:{}}));return}
 if(url.pathname==='/api/events'){res.end('[]');return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body),a=r.args||{};
  if(r.action==='decide'){posts.push([a.suggestion_id,a.choice]);const c=cards.find(x=>x.id===a.suggestion_id);
   if(a.choice==='complete')Object.assign(c,{was:c.status,status:'completed',closed_at:new Date().toISOString()});
   else if(a.choice==='undo')Object.assign(c,{status:c.was,closed_at:null});
   res.end(JSON.stringify({status:c.status}));return}
  if(r.action==='confirm_action'){posts.push([a.suggestion_id,'send']);res.statusCode=400;res.end(JSON.stringify({error:'Not here.'}));return}
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,cursor:'k1',items:[]}:{}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const posted=n=>{const t0=Date.now();return new Promise((ok,no)=>{const w=()=>posts.length>=n?ok():Date.now()-t0>10000?no(Error('no post: '+JSON.stringify(posts))):setTimeout(w,50);w()})};
// Every button in the row has the same height and gap (how labels and keys line up: rowInk, on what is drawn)
const rowCheck=acts=>acts.evaluate(row=>{const bs=[...row.querySelectorAll(':scope>button,:scope>span>button,:scope>details>summary')].filter(b=>b.offsetParent),r=b=>b.getBoundingClientRect();
 const tops=[...new Set(bs.filter(b=>!b.classList.contains('primary')).map(b=>Math.round(r(b).top)))],heights=[...new Set(bs.map(b=>Math.round(r(b).height)))];
 const gaps=[];for(let i=1;i<bs.length;i++)if(Math.round(r(bs[i]).top)===Math.round(r(bs[i-1]).top))gaps.push(Math.round(r(bs[i]).left-r(bs[i-1]).right));
 return {tops,heights,gaps:[...new Set(gaps)],labels:bs.map(b=>b.dataset.cr||'more'),allTop:[...new Set(bs.map(b=>Math.round(r(b).top)))].length}});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[1440,900,'light'],[390,844,'dark'],...shots?[[1440,900,'dark'],[390,844,'light']]:[]]){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:scheme,deviceScaleFactor:3});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  const run=page.locator('#clear-run'),acts=run.locator('.cr-acts');
  const pos=n=>page.waitForFunction(n=>document.querySelector('#clear-run .cr-pos')?.textContent===n+' of 3',n);
  const done=()=>mobile?run.locator('[data-cr="done"]').click():page.keyboard.press('d');
  cards=base();posts=[];
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+id(1)).waitFor();
  await page.locator('#section-foryou [data-clear-run]').click();await run.waitFor({state:'visible'});await pos(1);
  assert.ok(await page.evaluate(async()=>{await document.fonts.ready;return document.fonts.check('15px Inter')}),'Inter loaded');
  // the row: Do it, Ask for changes, Done, Snooze, Not needed, Skip; one line on a computer, Send alone above the rest on
  // a phone, with Snooze and Not needed under ⋯
  const row=await rowCheck(acts);
  assert.deepEqual(row.labels,mobile?['go','ask','done','skip','more']:['go','ask','done','snooze','no','skip']);
  assert.equal(await run.locator('[data-cr="done"]').textContent(),'DoneD');
  assert.equal(await run.locator('[data-cr="ask"]').textContent(),'Ask for changesC');
  assert.equal(await run.locator('[data-cr="done"] kbd').isVisible(),!mobile,'the key shows on a computer only');
  assert.equal(row.allTop,mobile?2:1,'the action row: '+JSON.stringify(row));
  assert.equal(row.tops.length,1,'the secondary buttons share one line: '+JSON.stringify(row));
  assert.equal(row.heights.length,1,'one height: '+JSON.stringify(row));
  assert.equal(row.gaps.length,1,'one gap: '+JSON.stringify(row));
  // by ink, within one device pixel (a third of a CSS px at 3x): each label's capital and each key badge on its
  // button's middle, each key centered in its badge
  const ink=await rowInk(page,acts);assert.equal(ink.length,mobile?5:6);assert.equal(ink.filter(x=>'badge' in x).length,mobile?0:6);
  for(const x of ink)for(const v of [x.label,x.badge??0,x.glyph??0])assert.ok(Math.abs(v)<=0.34,'off center: '+JSON.stringify(x));
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  if(shots){await page.screenshot({path:`${shots}/go-through-${width}-${scheme}.png`});await acts.screenshot({path:`${shots}/go-through-row-${width}-${scheme}-3x.png`})}
  // Done: posts 'complete', goes on to the next one, and the toast with Undo is in the dialog, on top
  await done();await posted(1);await pos(2);
  // nothing on the next to-do looks pressed: Done has the same look as Snooze beside it
  const look=s=>run.locator(`.cr-acts>[data-cr="${s}"],.cr-opts>[data-cr="${s}"]`).evaluate(b=>{const c=getComputedStyle(b);return [c.backgroundColor,c.borderColor,c.boxShadow].join()});
  assert.equal(await look('done'),await look(mobile?'skip':'snooze'),'Done looks pressed on the next to-do');
  assert.deepEqual(posts,[[id(1),'complete']]);
  const toast=run.locator('#toast.show');await toast.waitFor();
  assert.match(await toast.innerText(),/^Marked done\s+Undo$/);
  const undo=toast.locator('[data-undo]');
  assert.ok(await undo.evaluate(b=>{const r=b.getBoundingClientRect();return document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)===b}),'Undo can be pressed over the dialog');
  assert.ok(await toast.evaluate(t=>{const a=t.getBoundingClientRect();return[...document.querySelectorAll('#clear-run button')].filter(b=>!t.contains(b)&&b.offsetParent).every(b=>{const r=b.getBoundingClientRect();return r.bottom<=a.top||r.top>=a.bottom||r.right<=a.left||r.left>=a.right})}),'the toast covers none of the run\'s buttons');
  if(shots)await page.screenshot({path:`${shots}/go-through-done-toast-${width}-${scheme}.png`});
  // Undo reopens it, and the run goes back to it
  await undo.click();await posted(2);await pos(1);
  assert.deepEqual(posts.at(-1),[id(1),'undo']);
  // The summary is optimistic. Hold the last Done until it appears, then check that the save reaches the fixture.
  let release;const held=new Promise(r=>release=r);
  await page.route('**/api/action',async route=>{
   const call=route.request().postDataJSON();
   if(call?.action==='decide'&&call.args.suggestion_id===id(3)&&call.args.choice==='complete')await held;
   await route.fallback();
  });
  try{
   // Done, Skip, Done: the end counts the two without waiting for a save.
   await done();await pos(2);await run.locator('[data-cr="skip"]').click();await pos(3);
   await done();await run.locator('.cr-done').waitFor();
   assert.match(await run.locator('.cr-done').textContent(),/^2 to-dos cleared in \d+:\d\d$/);
   await posted(3);
  }finally{release()}
  await posted(4);
  assert.deepEqual(posts,[[id(1),'complete'],[id(1),'undo'],[id(1),'complete'],[id(3),'complete']]);
  // closing puts the toast back on the page
  await run.locator('[data-cr="close"]').click();await run.waitFor({state:'hidden'});
  await page.waitForFunction(()=>document.querySelector('#toast')?.parentElement===document.querySelector('main'));  // the toast is back on the page
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
