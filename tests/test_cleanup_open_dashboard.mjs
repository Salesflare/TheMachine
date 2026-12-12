import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A cleanup to-do's mail (todos-cleanup.js) opens read only in the message viewer, never the reply window, also when it
// could be answered: one window, in once (a phone's from the right, only leftwards; a computer's in place, growing
// only from its middle), nothing on the page under it moving, its title at the top once it's in. Before, a slow first
// load showed the viewer's Loading, closed it again (out to the right) and then opened the reply window, which scrolled
// its subject away under its head. With reduced motion, no slide. The mails come from the real handlers
// (tests/test_todo_open.py dump_todo_open, made-up messages); a stand-in server, nothing is sent.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_todo_open as c
with tempfile.TemporaryDirectory() as folder:
    print(c.dump_todo_open(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),NOW=Date.parse('2026-12-08T15:00:00Z'),ev=data.main.email;
assert.ok(data.originals['event='+ev].originals[0].reply,'a mail the reply window could answer');
const card={id:'cl1',title:'2 newsletters: keep or unsubscribe?',status:'pending',scope:'work',created_at:new Date(NOW-6e5).toISOString(),event_ids:[ev],
 body:'Pick Keep or Unsubscribe for each one, then confirm.\n\n- Avery Stone',cleanup:{kind:'newsletters',items:[
  {n:1,from:'Avery Stone',address:'avery@fair.example',title:'Quote for the booth',event:ev,count:1,state:'open',plan:'one_click'},
  {n:2,from:'Fieldkit Team',address:'hello@fieldkit.example',title:'New tents are in',count:1,state:'open',plan:'mailto'}]}};
const state={suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},
 connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage();
// a slow Machine: the viewer's Loading shows first (msgRoute's 400 ms); a long newsletter, taller than the window
const LAG=600,LONG='<h1>This week</h1>'+'<p>A line of a long newsletter.</p>'.repeat(80);
let actions=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/originals'){await new Promise(r=>setTimeout(r,LAG));const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end(JSON.stringify({html:LONG}));return}
 if(req.method==='POST'){let s='';for await(const c of req)s+=c;try{actions.push(JSON.parse(s).action)}catch{}res.statusCode=400;res.end('{"error":"Held in this test"}');return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,motion] of [[390,'no-preference'],[1440,'no-preference'],[390,'reduce']]){
  const phone=width<561,what=`${width} ${motion}`;actions=[];
  const context=await browser.newContext({viewport:{width,height:844},colorScheme:'light',locale:'en-US',timezoneId:'UTC',hasTouch:phone,reducedMotion:motion});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const row=page.locator('#task-cl1 .cl-open');await row.waitFor();await quiet(page);
  // every frame from the tap on: which windows are open, where the viewer is, where the page and the to-do are
  await page.evaluate(()=>{const log=self.openLog=[];const tick=()=>{const v=document.querySelector('#email-dialog'),r=v.getBoundingClientRect(),c=document.querySelector('#task-cl1').getBoundingClientRect();
   log.push({open:[...document.querySelectorAll('dialog[open]')].map(d=>d.id),x:r.x,y:r.y,page:scrollY,card:[c.x,c.y]});if(!self.openStop)requestAnimationFrame(tick)};requestAnimationFrame(tick)});
  await row.click();
  const viewer=page.locator('#email-dialog');
  await viewer.locator('iframe.email-frame').first().waitFor();
  await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await quiet(page);
  const log=await page.evaluate(()=>{self.openStop=1;return self.openLog});
  const shown=log.filter(f=>f.open.length);
  assert.ok(shown.length,`${what}: the viewer opened`);
  assert.ok(log.every(f=>f.open.every(id=>id==='email-dialog')),`${what}: only the viewer opens, never the reply window: ${[...new Set(log.flatMap(f=>f.open))]}`);
  const first=log.findIndex(f=>f.open.length);
  assert.ok(log.slice(first).every(f=>f.open.length===1),`${what}: once in, the viewer stays in (no Loading that closes again)`);
  assert.equal(await page.evaluate(()=>document.querySelector('#send-dialog').open),false);
  assert.ok(!actions.includes('message_reply'),`${what}: the reply window isn't asked for`);
  // one direction: a phone's only leftwards, in from the right; a computer's in place, its top only going up as it grows
  for(let i=1;i<shown.length;i++){const a=shown[i-1],b=shown[i];
   assert.ok(b.x<=a.x+.5,`${what}: the viewer only moves left: ${a.x} then ${b.x}`);
   assert.ok(b.y<=a.y+.5,`${what}: the viewer never moves down: ${a.y} then ${b.y}`)}
  if(phone)assert.equal(Math.round(shown.at(-1).x),0,`${what}: the whole screen at the end`);
  if(motion==='reduce')assert.ok(shown.every(f=>Math.round(f.x)===Math.round(shown.at(-1).x)),`${what}: no slide with reduced motion`);
  else if(phone)assert.ok(shown.some(f=>f.x>1),`${what}: it slides in from the right`);
  assert.ok(log.every(f=>f.page===log[0].page&&f.card[0]===log[0].card[0]&&f.card[1]===log[0].card[1]),`${what}: nothing on the page under it moves`);
  // its title at the top, in view and not under anything, though the mail is longer than the window
  const top=await viewer.evaluate(d=>{const h=document.querySelector('#email-title'),r=h.getBoundingClientRect(),D=d.getBoundingClientRect();
   return {scroll:d.scrollTop,tall:d.scrollHeight>d.clientHeight+100,inside:r.top>=D.top-.5&&r.bottom<=D.top+d.clientHeight,hit:h.contains(document.elementFromPoint(r.left+4,r.top+r.height/2)),text:h.textContent}});
  assert.ok(top.tall,`${what}: a mail longer than the window`);
  assert.equal(top.scroll,0,`${what}: the viewer opens at its top`);
  assert.ok(top.inside&&top.hit,`${what}: its title in view at the top ${JSON.stringify(top)}`);
  assert.match(top.text,/Quote for the booth/);
  await page.keyboard.press('Escape');await viewer.waitFor({state:'hidden'});
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('cleanup open dashboard ok');
}finally{await browser?.close();server.close()}
