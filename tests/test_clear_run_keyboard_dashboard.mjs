import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Go through from the keyboard alone, start to finish: O opens Go through; an email whose send dialog opens
// (Ctrl+Enter there presses Send now, once); Ask for changes (C, type, Ctrl+Enter, then Next); Snooze (S, Esc back to
// Snooze, S, ↓, Enter); Not needed (N: the card's reject decision, its Undo with Z, then N again); a question (Enter
// opens Answer, Ctrl+Enter sends it); Skip (→); Snooze with its number key (S, 2); Back (←) to the skipped one; Done
// (D); the end's button (Enter). After each step the focus is on the next one's main button, never on the page behind,
// and a letter typed in a box never acts. Then the row's layout: one line on a computer, and on a phone Snooze and Not
// needed behind ⋯. All made up; nothing is sent. SHOTS=<folder> saves screenshots (1280 and 390, light and dark).
const dashboard=await dashboardPage();
const at=h=>new Date(Date.now()-h*36e5).toISOString();
const id=n=>(n+'').padStart(2,'0').repeat(8);
const mail=(rev,more={})=>[{kind:'email',label:'Send reply',revision:rev,to:['sam@harbor.example'],to_name:'Sam Rivera',subject:'Re: Workshop',body:'Hi Sam,\n\n2 pm works.\n\nAlex',...more}];
const base=()=>[
 {id:id(1),title:'Reply about the workshop',body:'Drafted a yes.',status:'prepared',preparation_status:'done',scope:'work',created_at:at(1),event_ids:[1],
  next_actions:mail('aa11bb22cc33',{from:'alex@work.example',from_options:['alex@work.example','alex@home.example']})},
 {id:id(2),title:'Answer the question about the invoice',body:'Drafted a reply.',status:'prepared',preparation_status:'done',scope:'work',created_at:at(2),event_ids:[2],next_actions:mail('bb22cc33dd44')},
 {id:id(3),title:'Renew the parking permit',body:'It runs out at the end of the month.',status:'pending',scope:'personal',created_at:at(3),event_ids:[3]},
 {id:id(4),title:'Order printer paper',body:'The office is almost out.',status:'pending',scope:'work',created_at:at(4),event_ids:[4]},
 {id:id(5),title:'Pick the venue',body:'Two venues are free that day.',status:'prepared',preparation_status:'done',outcome:JSON.stringify({state:'needs_you',needs:'Which venue should I book?'}),scope:'work',created_at:at(5),event_ids:[5]},
 {id:id(6),title:'Book a table for Friday',body:'Four people.',status:'pending',scope:'personal',created_at:at(6),event_ids:[6]},
 {id:id(7),title:'Water the office plants',body:'Before the weekend.',status:'pending',scope:'work',created_at:at(7),event_ids:[7]}];
let cards,posts,undoSaved;
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},done_counts:{all:0},clear_pace:45});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type','font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/cards/done'){res.end(JSON.stringify({cards:[],next:null,total:0}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify({counts:{}}));return}
 if(url.pathname==='/api/events'){res.end('[]');return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body),a=r.args||{},c=cards.find(x=>x.id===a.suggestion_id);
  if(r.action==='decide'){posts.push([a.suggestion_id,a.choice,a.feedback||a.snooze_option||'']);
   if(a.choice==='undo')Object.assign(c,{status:c.was,closed_at:null});
   else{c.was=c.status;if(a.choice==='complete'||a.choice==='reject')Object.assign(c,{status:a.choice==='reject'?'rejected':'completed',closed_at:new Date().toISOString()});
    if(a.choice==='snooze')Object.assign(c,{status:'snoozed',snoozed_until:new Date(Date.now()+864e5).toISOString()});
    if(a.choice==='other')Object.assign(c,{status:'instructions',preparation_status:'running',preparation_started_at:new Date().toISOString()})}
   if(a.choice==='undo')await undoSaved;
   res.end(JSON.stringify({status:c.status,snoozed_until:c.snoozed_until}));return}
  if(r.action==='confirm_action'){posts.push([a.suggestion_id,'send',a.sender||'']);Object.assign(c,{status:'completed',closed_at:new Date().toISOString()});res.end('{}');return}
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,cursor:'k1',items:[]}:{}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
// What has the focus: its data-cr, id, or tag, and whether it is shown with a focus ring
const focused=page=>page.evaluate(()=>{const f=document.activeElement;return {cr:f?.dataset?.cr||'',id:f?.id||'',tag:f?.tagName||'',shown:!!f?.getClientRects().length,ring:!!f?.matches(':focus-visible')}});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 {const context=await browser.newContext({viewport:{width:1280,height:860},locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const run=page.locator('#clear-run'),key=k=>page.keyboard.press(k);
  const on=t=>page.waitForFunction(t=>document.querySelector('#clear-run .cr-title')?.textContent===t,t);
  // after each step: the next one's main button (or the one named), shown, with a focus ring
  const focusOn=async(cr,why)=>{await page.waitForFunction(cr=>document.activeElement?.dataset?.cr===cr,cr,{timeout:5000}).catch(()=>{});
   const f=await focused(page);assert.equal(f.cr,cr,why+': '+JSON.stringify(f));assert.ok(f.shown&&f.ring,why+': no ring '+JSON.stringify(f))};
  cards=base();posts=[];
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+id(1)).waitFor();
  // O opens Go through (its key, in the shortcuts too)
  await key('o');await run.waitFor({state:'visible'});await on('Reply about the workshop');
  await focusOn('go','the first one');
  // 1. the send dialog: Enter opens it (two From addresses), the message editor has the focus, Ctrl+Enter sends once
  assert.equal(await run.locator('[data-cr="go"] kbd').textContent(),'Enter');
  await key('Enter');await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.match(await page.locator('#send-confirm').getAttribute('data-send-key'),/^(Ctrl\+|⌘)Enter$/);
  assert.equal(await page.evaluate(()=>getComputedStyle(document.querySelector('#send-confirm'),'::after').display),'inline-block','the key shows on a computer');
  assert.equal((await focused(page)).id,'send-rich-body','the message has the focus');
  // its Ask for changes, and Back: the focus goes to the box and returns to the button, then on to the editor
  await page.locator('#send-ask-open').focus();await key('Enter');await page.waitForFunction(()=>document.activeElement.id==='send-ask-text');
  await page.locator('#send-ask-back').focus();await key('Enter');await page.waitForFunction(()=>document.activeElement.id==='send-ask-open');
  await page.locator('#send-rich-body').focus();
  await key('d');assert.equal(posts.length,0,'a letter typed in the message never acts');
  await key('Control+Enter');await key('Control+Enter');
  await waitForAction(posts,p=>p[1]==='send');await page.locator('#send-dialog').waitFor({state:'hidden'});
  // 2. Ask for changes: C, a letter in the box stays in the box, Ctrl+Enter, then Next
  await on('Answer the question about the invoice');await focusOn('go','after the send');
  assert.deepEqual(posts.filter(p=>p[1]==='send').length,1,'one send');
  await key('c');await run.locator('#cr-ask').waitFor();assert.equal((await focused(page)).id,'cr-ask');
  await page.keyboard.type('Say 3 pm instead, not now.');assert.equal(await run.locator('#cr-ask').inputValue(),'Say 3 pm instead, not now.');
  await key('Control+Enter');await run.locator('.cr-redo').waitFor();await waitForAction(posts,p=>p[1]==='other');
  await focusOn('go','Next after asking');await key('Enter');
  // 3. Snooze: S opens the picker on its first time, Esc goes back to Snooze; S, ↓, Enter snoozes the second time
  await on('Renew the parking permit');await focusOn('go','the third one');
  await key('s');await page.locator('#snooze-dialog').waitFor({state:'visible'});
  assert.equal(await page.evaluate(()=>document.activeElement.dataset.snooze),'2h','the first time has the focus');
  assert.equal(await page.evaluate(()=>getComputedStyle(document.activeElement,'::after').content),'"1"','its key shows');
  await key('Escape');await page.locator('#snooze-dialog').waitFor({state:'hidden'});await focusOn('snooze','Esc back to Snooze');
  await key('s');await page.locator('#snooze-dialog').waitFor({state:'visible'});await key('ArrowDown');
  const ring=await focused(page);assert.ok(ring.ring,'the time has a focus ring');
  assert.equal(await page.evaluate(()=>document.activeElement.dataset.snooze),'tomorrow');
  await key('Enter');await waitForAction(posts,p=>p[1]==='snooze');assert.deepEqual(posts.at(-1),[id(3),'snooze','tomorrow']);
  await page.waitForFunction(()=>/^Snoozed/.test(document.querySelector('#toast.show')?.textContent));
  // 4. Not needed: N, the card's own reject; Z undoes it and the run goes back to it; N again
  await on('Order printer paper');await focusOn('go','the fourth one');
  assert.equal(await run.locator('.cr-opts [data-cr="no"]').textContent(),'Not neededN');
  await key('n');await waitForAction(posts,p=>p[1]==='reject');assert.deepEqual(posts.at(-1),[id(4),'reject','']);
  await page.locator('#clear-run #toast.show [data-undo]').waitFor();
  assert.equal(await page.locator('#toast').evaluate(t=>t.firstChild.textContent),'Marked not needed');
  // the page's status comes in while the Undo is still saving: the to-do joins the run once, not again at its end
  let saved;undoSaved=new Promise(r=>saved=r);await page.evaluate(()=>crTick());
  await key('z');await waitForAction(posts,p=>p[1]==='undo');
  await page.evaluate(async()=>{await refresh();crTick()});saved();await on('Order printer paper');await focusOn('go','back after Undo');
  await key('n');await waitForAction(posts,p=>p[1]==='reject'&&posts.filter(x=>x[1]==='reject').length===2);
  // 5. a question: Enter opens Answer, Ctrl+Enter sends it, Enter goes on
  await on('Pick the venue');await focusOn('ask','the question');
  await key('Enter');await run.locator('#cr-ask').waitFor();await page.keyboard.type('The one by the river.');await key('Control+Enter');
  await waitForAction(posts,p=>p[0]===id(5)&&p[1]==='other');assert.equal(posts.at(-1)[2],'The one by the river.');
  await focusOn('go','Next after answering');await key('Enter');
  // 6. Skip, 7. Snooze with its number key
  await on('Book a table for Friday');await focusOn('go','the sixth one');await key('ArrowRight');
  await on('Water the office plants');await focusOn('go','the seventh one');
  await key('s');await page.locator('#snooze-dialog').waitFor({state:'visible'});await key('2');
  await waitForAction(posts,p=>p[0]===id(7)&&p[1]==='snooze');assert.equal(posts.at(-1)[2],'tomorrow');
  // the end, then Back to the skipped one, Done, and the end's button
  await run.locator('.cr-end').waitFor();assert.equal((await focused(page)).cr,'close');
  await key('ArrowLeft');await on('Book a table for Friday');await focusOn('go','Back');
  // the count and the Back button stay apart as the count ticks
  await page.evaluate(()=>crCount());assert.equal(await run.locator('.cr-top [data-cr="back"]').innerText(),'Back');
  assert.equal(await run.locator('.cr-pos').innerText(),'6 of 7');
  if(shots)await page.screenshot({path:`${shots}/go-through-back-1280-light.png`});
  await key('d');await run.locator('.cr-end').waitFor();await focusOn('close','the end');
  await key('Enter');await run.waitFor({state:'hidden'});
  await page.waitForFunction(()=>document.activeElement!==document.body&&document.activeElement.getClientRects().length>0,null,{timeout:3000}).catch(()=>{});const after=await focused(page);assert.ok(after.tag!=='BODY'&&after.shown,'the focus after the run: '+JSON.stringify(after));
  await context.close()}
 // The row: one line on a computer; on a phone the main button alone, and the rest on one line with ⋯ for Snooze and
 // Not needed: the app's own ⋯ menu (a fact-menu, as the Inbox's), opening above the row, its items plain rows, keyed as the
 // Inbox's (↓ opens it on its first item, ↑ ↓ move, Esc closes it back to ⋯)
 for(const [width,height,scheme] of [[1280,860,'light'],[390,844,'dark'],...shots?[[1280,860,'dark'],[390,844,'light']]:[]]){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:scheme,deviceScaleFactor:mobile?3:2});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  const run=page.locator('#clear-run'),acts=run.locator('.cr-acts');cards=base().slice(2);posts=[];
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+id(3)).waitFor();
  await page.locator('#section-foryou [data-clear-run]').click();await run.waitFor({state:'visible'});
  await page.evaluate(()=>document.fonts.ready);
  const row=()=>acts.evaluate(r=>{const bs=[...r.querySelectorAll('button,summary')].filter(b=>b.checkVisibility()),q=b=>b.getBoundingClientRect();
   return {labels:bs.map(b=>b.dataset.cr||'more'),lines:[...new Set(bs.filter(b=>!b.classList.contains('primary')).map(b=>Math.round(q(b).top)))].length,
    all:[...new Set(bs.map(b=>Math.round(q(b).top)))].length,right:Math.max(...bs.map(b=>q(b).right))<=q(r).right}});
  const r=await row();
  assert.deepEqual(r.labels,mobile?['go','ask','done','skip','more']:['go','ask','done','snooze','no','skip'],JSON.stringify(r));
  assert.equal(r.lines,1,'one line: '+JSON.stringify(r));assert.equal(r.all,mobile?2:1,JSON.stringify(r));assert.ok(r.right);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  if(shots){await page.screenshot({path:`${shots}/go-through-${width}-${scheme}.png`});await acts.screenshot({path:`${shots}/go-through-row-${width}-${scheme}.png`})}
  if(mobile){const more=run.locator('.cr-more>summary'),menu=run.locator('.cr-more [role=menu]'),at=()=>page.evaluate(()=>document.activeElement.dataset.cr||document.activeElement.tagName);
   await more.tap();await menu.waitFor();await page.waitForFunction(()=>document.activeElement.matches('[role=menuitem]'));
   assert.equal(await page.evaluate(()=>document.activeElement.matches(':focus-visible')),false,'a tap shows no ring');
   if(shots)await page.screenshot({path:`${shots}/go-through-more-${width}-${scheme}.png`});
   await more.tap();await menu.waitFor({state:'hidden'});
   await more.focus();await page.keyboard.press('ArrowDown');await menu.waitFor();await page.waitForFunction(()=>document.activeElement.matches('[role=menuitem]'));
   assert.equal(await at(),'snooze');await page.keyboard.press('ArrowDown');assert.equal(await at(),'no');await page.keyboard.press('ArrowDown');assert.equal(await at(),'snooze','wraps');
   await page.keyboard.press('Escape');await menu.waitFor({state:'hidden'});assert.equal(await at(),'SUMMARY');assert.ok(await run.evaluate(d=>d.open),'Esc in the menu leaves the run open');
   await more.click();await menu.waitFor();
   assert.ok(await menu.evaluate(m=>m.classList.contains('fact-menu-list')),'the app\'s menu');
   const items=await menu.locator('[role=menuitem]').evaluateAll(b=>b.map(x=>{const c=getComputedStyle(x);return [x.dataset.cr,x.textContent,c.borderTopWidth,c.backgroundColor]}));
   assert.deepEqual(items.map(i=>i.slice(0,3)),[['snooze','Snooze','0px'],['no','Not needed','0px']],'plain rows: '+JSON.stringify(items));
   const m=await run.evaluate(d=>{const o=d.querySelector('.cr-more [role=menu]').getBoundingClientRect(),a=d.querySelector('.cr-more>summary').getBoundingClientRect();return {above:o.bottom<=a.top,inside:o.left>=0&&o.right<=innerWidth}});
   assert.ok(m.above&&m.inside,JSON.stringify(m));
   await menu.locator('[data-cr="no"]').click();await menu.waitFor({state:'hidden'});await waitForAction(posts,p=>p[1]==='reject');assert.deepEqual(posts,[[id(3),'reject','']])}
  else{await page.keyboard.press('s');await page.locator('#snooze-dialog').waitFor({state:'visible'});
   if(shots)await page.screenshot({path:`${shots}/snooze-keys-${width}-${scheme}.png`});await page.keyboard.press('Escape')}
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ok');
}finally{await browser?.close();server.close()}
