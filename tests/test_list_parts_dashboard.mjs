import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A long For you is drawn in parts after the page's first paint (listPart, dashboard/shell-render.js), so a phone answers
// taps meanwhile. What needs all of it (a jump, the keyboard, find in page, select all, print, a page that goes back to
// where it was) has the rest drawn first; the counts are the whole list's from the start; what is on screen never moves;
// and a list of 30 or fewer is drawn in one go. The parts are held here (HOLD) to look in between.
const dashboard=await dashboardPage();
const now=Date.now(),id=n=>n.toString(16).padStart(16,'0'),LAST=142;let open=LAST;
const card=n=>({id:id(n),title:'To-do number '+n,body:'Something to look at.',status:'pending',scope:'work',created_at:new Date(now-n*60000).toISOString(),event_ids:[n]});
const state=()=>({suggestions:[...Array.from({length:open},(_,i)=>card(i+1)),{...card(900),status:'completed',closed_at:new Date(now).toISOString()}],promises:[],suggestion_counts:{},
 decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const home='http://127.0.0.1:'+server.address().port+'/',errors=[];
// Holds each part back until window.__part() asks for it: the timers that would draw one are kept, not run
const HOLD=()=>{const real=window.setTimeout;window.__parts=[];window.setTimeout=(f,ms,...a)=>/listPart\(/.test(String(f))?(__parts.push(f),0):real(f,ms,...a);window.__part=()=>__parts.splice(0).at(-1)?.()};
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
async function visit({hold=true,phone=false,hash='',ready=true}={}){
 const context=await browser.newContext({viewport:phone?{width:390,height:844}:{width:1280,height:900},locale:'en-US'});
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));if(hold)await page.addInitScript(HOLD);
 await page.goto(home+hash);if(ready)await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);return page}
const cards=page=>page.locator('#suggestions article.card[id^=task-]').count(),whole=page=>page.locator('#list-rest').count().then(n=>!n);
const order=page=>page.evaluate(()=>[...document.querySelectorAll('#section-foryou~article.card')].map(a=>a.id.slice(5)));
const wanted=n=>Array.from({length:n},(_,i)=>id(i+1));
try{
 for(const phone of [true,false]){
  const page=await visit({phone}),drawn=await cards(page);
  assert.ok(drawn>=8&&drawn<=30,`the first ones only (${drawn})`);assert.equal(await whole(page),false);
  assert.equal(await page.locator('#finished-list').isVisible(),false,'what comes after the list waits for its end');
  // the counts are the whole list's
  assert.equal(await page.locator('#section-foryou .count').innerText(),String(LAST));
  assert.equal(await page.locator('#badge-inbox').textContent(),String(LAST));
  assert.equal(await page.locator('#suggestion-stats .stat b').first().textContent(),String(LAST));
  // a part: more at the end, nothing drawn moves or is made anew
  await page.evaluate(()=>scrollTo(0,300));
  const places=()=>page.evaluate(n=>[scrollY,...[...document.querySelectorAll('#suggestions article.card')].slice(0,n).map(a=>Math.round(a.getBoundingClientRect().top))],drawn);
  await page.evaluate(()=>document.querySelectorAll('#suggestions article.card').forEach(a=>{a.mine=true}));
  const before=await places();await page.evaluate(()=>__part());
  assert.ok(await cards(page)>drawn,'a part came');assert.deepEqual(await places(),before,'nothing on screen moved');
  // a refresh in between keeps what is drawn, and goes on after it
  const had=await cards(page);await page.evaluate(()=>refresh());assert.equal(await cards(page),had);
  assert.equal(await page.locator('#finished-list').isVisible(),false,'still waiting after a refresh');
  assert.equal(await page.evaluate(()=>[...document.querySelectorAll('#suggestions article.card')].filter(a=>a.mine).length),drawn,'the same nodes');
  await page.evaluate(()=>listAll());
  assert.deepEqual(await order(page),wanted(LAST),'each once, in order');assert.ok(await whole(page));
  assert.equal(await page.locator('#finished-list').isVisible(),true);
  await page.evaluate(()=>render());assert.deepEqual(await order(page),wanted(LAST));assert.ok(await whole(page));
  await page.context().close()}

 {// by itself it draws all, soon
  const page=await visit({hold:false,phone:true});await page.waitForFunction(()=>!document.getElementById('list-rest'));
  assert.deepEqual(await order(page),wanted(LAST));await page.context().close()}

 // what needs the whole list, each on a page that has drawn only its first part
 const needs={
  'J, the next to-do':p=>p.keyboard.press('j'),'the arrow down':p=>p.keyboard.press('ArrowDown'),Tab:p=>p.keyboard.press('Tab'),End:p=>p.keyboard.press('End'),
  'find in page':p=>p.keyboard.press('Control+f'),'select all':p=>p.keyboard.press('Control+a'),print:p=>p.evaluate(()=>{dispatchEvent(new Event('beforeprint'))}),
  'the Later tile':p=>p.evaluate(()=>toggleSection('later',true))};
 for(const [what,does] of Object.entries(needs)){const page=await visit();assert.equal(await whole(page),false,what);await does(page);
  assert.ok(await whole(page),what+' has the whole list');assert.equal((await order(page)).length,LAST,what);await page.context().close()}
 {// typing in a field is no move through the list
  const page=await visit();await page.evaluate(()=>{const t=document.createElement('textarea');t.id='probe';document.body.prepend(t);t.focus()});await page.keyboard.press('j');
  assert.equal(await whole(page),false);await page.context().close()}
 {// select all, copied: the last to-do is in it
  const page=await visit();await page.keyboard.press('Control+a');assert.match(await page.evaluate(()=>String(getSelection())),new RegExp('To-do number '+LAST+'\\b'));await page.context().close()}

 {// a link to a to-do further down: as the page opens, and on a page already open
  const inView=(p,n)=>p.waitForFunction(i=>{const r=document.getElementById('task-'+i)?.getBoundingClientRect();return r&&r.top<innerHeight&&r.bottom>0},id(n));
  let page=await visit({hash:'#card='+id(130),ready:false});await inView(page,130);await page.context().close();
  page=await visit();assert.equal(await page.locator('#task-'+id(130)).count(),0);await page.evaluate(h=>{location.hash=h},'#card='+id(130));await inView(page,130);
  assert.deepEqual(await order(page),wanted(LAST));await page.context().close()}
 {// a chat opened from the sidebar on a to-do not drawn yet, and closed: the list comes back at that to-do
  const page=await visit();await page.evaluate(h=>{location.hash=h},'#chat='+id(120));await page.locator(`.chat-layout[data-chat="${id(120)}"]`).waitFor();
  await page.evaluate(()=>__part());assert.equal(await page.locator('.chat-layout').count(),1,'a part never lands in a chat');
  await page.evaluate(()=>document.querySelector('.chat-layout [data-chat-back]').click());await page.locator('#task-'+id(120)).waitFor();
  assert.deepEqual(await order(page),wanted(LAST));
  assert.ok(await page.evaluate(i=>{const r=document.getElementById('task-'+i).getBoundingClientRect();return r.top<innerHeight&&r.bottom>0},id(120)));await page.context().close()}

 {// a reload goes back to where the page was: all of it at once, for the place to exist
  const page=await visit({hold:false});await page.waitForFunction(()=>!document.getElementById('list-rest'));
  const y=await page.evaluate(()=>{const a=document.querySelectorAll('#suggestions article.card')[100];scrollTo(0,a.offsetTop);return scrollY});assert.ok(y>5000);
  await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));await page.addInitScript(HOLD);await page.reload();await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);
  assert.ok(await whole(page),'no parts after a reload');assert.equal((await order(page)).length,LAST);
  await page.waitForFunction(y=>Math.abs(scrollY-y)<200,y);await page.context().close()}

 for(const n of [1,30]){open=n;const page=await visit({phone:true});assert.ok(await whole(page));assert.deepEqual(await order(page),wanted(n),n+' in one go');await page.context().close()}
 {open=31;const page=await visit({phone:true});assert.equal(await whole(page),false);await page.context().close()}
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.close()}
