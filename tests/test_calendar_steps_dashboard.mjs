import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Several calendar changes on one to-do: one list with every event and its date, guests once when they are the same for
// all, one press that approves exactly those, a state per event, and after a failure only that one again. Synthetic data,
// a local fixture server, no calendar is touched. SHOT_DIR=<folder> saves screenshots at 1440 and 390, light and dark.
process.env.TZ='Europe/Brussels';
const NOW=new Date('2026-12-10T21:30:00Z'),dashboard=await dashboardPage(),sid='abcdef0123456789';
const rev=n=>'a1b2c3d4e5'+String(n).padStart(2,'0'),days=['Tue 5','Tue 12','Tue 19','Tue 26'],guests=['sam@acme.example','kim@example.net'],guest_names={'sam@acme.example':'Sam Lee','kim@example.net':'Kim Vale'};
const event=(n,more={})=>({kind:'calendar',op:'create',revision:rev(n),account_id:'cal',calendar_name:'owner@example.com',title:'Training session '+(n+1),when:`${days[n%4]} ${['Jan','Feb','Mar'][n>>2]} 2027, 15:00 to 16:00`,start:'',end:'',guests,guest_names,...more});
let actions=[],status='prepared',calls=[];
const card=()=>({id:sid,title:'Plan the training sessions',body:'The nine dates are agreed.',status,scope:'work',created_at:NOW.toISOString(),event_ids:[],next_action:{kind:'menu',actions},next_actions:actions,outcome:JSON.stringify({state:'needs_you',needs:'Add them to the calendar'})});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card()],promises:[],connectors:[],suggestion_counts:{[status]:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='confirm_action')calls.push(r.args);res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,items:[]}:{status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',shots=process.env.SHOT_DIR;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['dark','light']){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-GB',timezoneId:'Europe/Brussels',colorScheme:scheme});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());await context.clock.setFixedTime(NOW);
  const page=await context.newPage();page.on('pageerror',e=>{errors.push(width+': '+e.message);if(process.env.DEBUG)console.log(e.stack.slice(0,700))});
  const show=async(list,at='prepared')=>{actions=list;status=at;await page.evaluate(()=>refresh())},shot=(what,name)=>shots?what.screenshot({path:`${shots}/calsteps-${name}-${width}-${scheme}.png`}):0;
  const wait=async f=>{for(let i=0;i<150&&!f();i++)await page.waitForTimeout(20)},fits=()=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);
  calls=[];actions=Array.from({length:9},(_,n)=>event(n));status='prepared';
  await page.goto(base);const task=page.locator('#task-'+sid),lines=task.locator('.cal-list>li'),dialog=page.locator('#send-dialog');await task.waitFor();
  // The to-do: every event with its date, both guests once with who hears of it, and one button
  assert.equal(await task.locator('.draft.cal-change').count(),1);
  assert.deepEqual(await lines.evaluateAll(l=>l.map(x=>x.querySelector('strong').textContent+'|'+x.querySelector('.cal-when').textContent)),actions.map(a=>a.title+'|'+a.when));
  const text=await task.locator('.draft.cal-change').textContent();
  assert.equal(text.split('Sam Lee <sam@acme.example>').length,2);assert.equal(text.split('Kim Vale <kim@example.net>').length,2);assert.match(text,/Everyone invited gets an email for each event\./);
  assert.equal(await task.locator('[data-smart]').count(),1);assert.match(await task.locator('[data-smart]').textContent(),/Add 9 events and invite 2/);assert.ok(await fits());
  await shot(task,'card');
  // The review names them all again, and its one press approves exactly these
  await task.locator('[data-smart]').click();await dialog.waitFor({state:'visible'});
  assert.equal(await page.locator('#send-title').textContent(),'Add 9 events and invite 2?');assert.equal(await dialog.locator('.cal-list>li').count(),9);
  assert.ok(await dialog.evaluate(d=>d.scrollWidth<=d.clientWidth+1));assert.equal(calls.length,0);await shot(dialog,'review');
  // The date is on the same side of the name in every row
  assert.equal(new Set(await dialog.locator('.cal-list>li').evaluateAll(l=>l.map(x=>x.querySelector('.cal-when').getBoundingClientRect().top>=x.querySelector('strong').getBoundingClientRect().bottom))).size,1);
  await page.locator('#send-confirm').click();await wait(()=>calls.length);await dialog.waitFor({state:'hidden'});
  assert.equal(calls.length,1);assert.deepEqual(calls[0].revisions,actions.map(a=>a.revision));
  // One didn't work: its line says so, and the button is for that one alone
  await show(actions.map((a,n)=>({...a,state:n===4?{status:'failed',error:'Google Calendar refused it (403). Nothing was changed.'}:n===8?{status:'queued'}:{status:'sent',at:NOW.toISOString()}})));
  await task.locator('.cal-bad').waitFor();assert.equal(await lines.filter({has:page.locator('.cal-bad')}).locator('strong').textContent(),'Training session 5');
  assert.equal(await task.locator('.cal-when .sent-ok').count(),7);
  assert.equal(await task.locator('[data-smart]').count(),0,'one is still on its way: nothing to press in the middle');await shot(task,'busy');
  await show(actions.map((a,n)=>n===8?{...a,state:{status:'sent',at:NOW.toISOString()}}:a));await task.locator('[data-smart]').waitFor();
  assert.match(await task.locator('[data-smart]').textContent(),/Add 1 event and invite 2/);await shot(task,'failed');
  await task.locator('[data-smart]').click();await dialog.waitFor({state:'visible'});assert.match(await page.locator('#send-head').textContent(),/Training session 5/);assert.equal(await dialog.locator('.cal-list').count(),0);
  await page.locator('#send-confirm').click();await wait(()=>calls.length>1);assert.deepEqual([calls[1].revision,calls[1].revisions],[rev(4),undefined]);await dialog.waitFor({state:'hidden'});
  // What differs is on its own line; a mix says what each does
  await show([event(0),event(1,{guests:['sam@acme.example'],location:'Room 2'}),{...event(2),op:'delete',guests:undefined}]);await page.waitForFunction(()=>document.querySelectorAll('.cal-list>li').length===3);
  assert.match(await lines.nth(1).textContent(),/Where.*Room 2.*Invites.*Sam Lee/);assert.match(await lines.nth(2).textContent(),/Delete · Tue 19/);
  assert.match(await task.locator('[data-smart]').textContent(),/Save 3 changes and invite 2/);await shot(task,'mixed');
  // A link to one change (Telegram's button for it) shows that one; the one for all shows the list
  for(const [all,n] of [['',0],['&all=1',3]]){await page.evaluate(h=>{location.hash=h;return refresh()},`#send=${sid}&revision=${rev(0)}${all}`);await dialog.waitFor({state:'visible'});assert.equal(await dialog.locator('.cal-list>li').count(),n);await dialog.evaluate(d=>d.close());await dialog.waitFor({state:'hidden'})}
  await context.close()}
 assert.deepEqual(errors,[]);console.log('Several calendar changes: one list, one press, only what failed again.');
}finally{await browser?.close();server.close()}
