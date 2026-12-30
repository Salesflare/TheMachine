import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A prepared calendar change opens ready to edit, as an email does: what the form shows at the press is what is saved (a new revision)
// and approved, nothing else; a stale one is refused; what was typed and not added is kept. The owner's clock (Settings), not this device's:
// the browser here is in New York. Synthetic data, a local fixture server, no calendar is touched. SHOT_DIR=<folder> saves screenshots.
process.env.TZ='Europe/Brussels';
const NOW=new Date('2026-12-30T10:00:00Z'),dashboard=await dashboardPage(),sid='abcdef0123456789',rev=c=>c.repeat(12);
const walk=(more={})=>({kind:'calendar',op:'create',revision:rev('a'),account_id:'home',calendar_name:'robin@example.com',title:'Walk with Sam',when:'Thu 31 Dec 2026, all day',start:'2026-12-31',end:'2026-12-31',all_day:true,location:'',notes:'',...more});
let actions=[],status='prepared',calls=[],refuse='';
const PLAN='**Thursday, December 31:** “Shall we go for a walk on Thursday?”';let body=PLAN,title='Add to your calendar: Walk with Sam';
const card=()=>({id:sid,title,body,status,scope:'personal',created_at:NOW.toISOString(),event_ids:[],next_action:{kind:'menu',actions},next_actions:actions});
const saved=e=>{const a={...actions.find(x=>x.revision===e.revision)},v=e.event;Object.assign(a,v,{revision:rev('b')});if(v.calendar){a.account_id=v.calendar;a.calendar_name='Family';delete a.calendar}delete a.later;
 if(v.start&&!a.all_day){a.start=v.start+':00+01:00';a.end=v.end+':00+01:00';a.when='Thu 31 Dec 2026, '+v.start.slice(11)+' to '+v.end.slice(11)}return a};
const server=createServer(async(req,res)=>{let sent='';for await(const c of req)sent+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({hours:{timezone:'Europe/Brussels'},suggestions:[card()],promises:[],connectors:[],suggestion_counts:{[status]:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}}));return}
 if(url.pathname==='/api/calendar'){res.end(JSON.stringify({meetings:[],calendars:[{id:'home',name:'robin@example.com',own:true,invite:true},{id:'family',name:'Family',own:false,invite:false}]}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(sent||'{}');if(['revise_draft','confirm_action'].includes(r.action))calls.push([r.action,r.args]);
  if(r.action==='revise_draft'&&refuse){res.statusCode=400;res.end(JSON.stringify({error:refuse}));return}
  if(r.action==='revise_draft'){const a=saved(r.args);actions=actions.map(x=>x.revision===r.args.revision?a:x);res.end(JSON.stringify({status:'revised',revision:a.revision,action:a}));return}
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,items:[]}:{status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',shots=process.env.SHOT_DIR;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['dark','light']){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-GB',timezoneId:'America/New_York',colorScheme:scheme});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());await context.clock.setFixedTime(NOW);
  const page=await context.newPage();page.on('pageerror',e=>{errors.push(width+': '+e.message);if(process.env.DEBUG)console.log(e.stack.slice(0,700))});
  const task=page.locator('#task-'+sid),dialog=page.locator('#send-dialog'),f=k=>dialog.locator(`[data-ev="${k}"]`),add=page.locator('#send-confirm');
  const show=async(list,at='prepared')=>{await page.evaluate(()=>$('#toast').classList.remove('show'));actions=list;status=at;calls=[];await page.evaluate(()=>refresh());await task.waitFor()},shot=(what,name)=>shots?what.screenshot({path:`${shots}/caledit-${name}-${width}-${scheme}.png`}):0;
  const open=async()=>{await task.locator('.actions [data-smart],.card-actions [data-smart],[data-smart]:not(.cal-edit)').first().click();await dialog.waitFor({state:'visible'});await f('title').waitFor()},shut=()=>dialog.waitFor({state:'hidden'});
  const set=async(k,v)=>{await f(k).fill(v);await f(k).dispatchEvent('change')};
  const fits=async()=>{assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));assert.ok(await dialog.evaluate(d=>d.scrollWidth<=d.clientWidth+1))};
  actions=[walk()];status='prepared';calls=[];refuse='';
  await page.goto(base);await task.waitFor();assert.equal(await task.locator('.cal-edit').textContent(),'Edit');await shot(task,'before');
  // Untouched: the press adds the one shown, and saves nothing first
  await open();assert.equal(await page.locator('#send-title').textContent(),'Add to robin@example.com?');assert.equal(await add.textContent(),'Add');
  assert.deepEqual([await f('title').inputValue(),await f('date').inputValue(),await f('until').inputValue(),await f('all_day').isChecked()],['Walk with Sam','2026-12-31','2026-12-31',true]);
  assert.equal(await f('start').isVisible(),false);assert.equal(await dialog.locator('[data-ev="notes"]').count(),0);await fits();
  await add.click();await shut();assert.deepEqual(calls.map(c=>[c[0],c[1].revision]),[['confirm_action',rev('a')]]);
  // Edit on the box opens the same. A time without an end gets an hour, a moved start keeps the length, and the press adds that
  await show([walk()]);await task.locator('.cal-edit').click();await f('title').waitFor();
  await f('all_day').uncheck();await f('start').waitFor();assert.equal(await f('start').inputValue(),'');
  await add.click();assert.equal(await page.locator('#send-error').textContent(),'Pick a date and times.');assert.deepEqual(calls,[]);
  await set('start','13:00');assert.equal(await f('end').inputValue(),'14:00');await set('end','14:30');await set('start','23:00');
  assert.deepEqual([await f('until').inputValue(),await f('end').inputValue()],['2027-01-01','00:30']);await set('start','13:00');
  assert.deepEqual([await f('until').inputValue(),await f('end').inputValue()],['2026-12-31','14:30']);
  await set('until','2026-12-30');await add.click();assert.equal(await page.locator('#send-error').textContent(),'It ends before it starts.');await set('until','2026-12-31');
  await f('location').fill('River park');await fits();await shot(page,'editing');
  {const [box,word]=await f('all_day').evaluate(x=>{const r=document.createRange();r.selectNodeContents(x.parentElement);const a=x.getBoundingClientRect(),b=r.getBoundingClientRect();return [a.height,b.height]});assert.ok(word<box*2,'All day beside its box')}
  if(mobile){const small=await dialog.locator('[data-ev]:not([type=checkbox])').evaluateAll(l=>l.filter(x=>x.offsetParent&&(x.getBoundingClientRect().height<44||parseFloat(getComputedStyle(x).fontSize)<16)).length);assert.equal(small,0,'fields big enough for a thumb, and no zoom on focus')}
  await f('calendar').selectOption('family');assert.equal(await page.locator('#send-title').textContent(),'Add to Family?');
  await add.click();await shut();
  assert.deepEqual(calls.map(c=>c[0]),['revise_draft','confirm_action']);assert.equal(calls[0][1].revision,rev('a'));assert.equal(calls[1][1].revision,rev('b'));
  assert.deepEqual(calls[0][1].event,{calendar:'family',location:'River park',all_day:false,start:'2026-12-31T13:00',end:'2026-12-31T14:30'});
  // One with a time: on the owner's clock. Closed with something typed: kept, on the to-do and in the form; Discard drops it
  const timed=walk({all_day:false,start:'2026-12-31T13:00:00+01:00',end:'2026-12-31T14:00:00+01:00',when:'Thu 31 Dec 2026, 13:00 to 14:00',notes:'Bring boots'});
  await show([timed]);await open();assert.deepEqual([await f('start').inputValue(),await f('end').inputValue(),await f('notes').inputValue()],['13:00','14:00','Bring boots']);
  await set('start','15:00');await page.keyboard.press('Escape');await shut();await task.locator('.kept-mark').waitFor();assert.match(await task.locator('.kept-mark').textContent(),/Edited, not added\./);
  await open();await page.waitForFunction(()=>document.querySelector('[data-ev="start"]').value==='15:00');assert.equal(await f('end').inputValue(),'16:00');assert.equal(await page.locator('#send-cancel').textContent(),'Discard');
  await page.locator('#send-cancel').click();await shut();await task.locator('.kept-mark').waitFor({state:'detached'});assert.deepEqual(calls,[]);
  // The to-do changed meanwhile: nothing is added, and it says so
  await open();await set('title','Tea');refuse='This draft changed or is no longer ready. Use its current buttons.';await add.click();
  await page.waitForFunction(()=>document.querySelector('#send-error').textContent);assert.deepEqual(calls.map(c=>c[0]),['revise_draft']);refuse='';await page.locator('#send-cancel').click();await shut();
  // Guests: named, one can leave, and the button says how many are left. Their calendar is the owner's own
  await show([walk({guests:['sam@acme.example','kim@example.net'],guest_names:{'sam@acme.example':'Sam Lee'}})]);await open();
  assert.match(await add.textContent(),/Add and invite 2/);assert.match(await dialog.locator('.ev-guests').textContent(),/Sam Lee <sam@acme\.example>.*kim@example\.net/s);
  assert.equal(await f('calendar').locator('option').count(),1);await shot(dialog,'guests');
  await dialog.locator('[data-ev-guest="kim@example.net"]').click();assert.match(await add.textContent(),/Add and invite 1/);await add.click();await shut();
  assert.deepEqual(calls[0][1].event,{guests:['sam@acme.example']});assert.equal(calls[1][0],'confirm_action');
  // A change of an event: what it was stays in sight, its calendar is fixed, and a place it doesn't touch is left alone
  await show([walk({op:'update',event:7,event_id:'g7',changed:['all_day','end','start'],all_day:false,start:'2026-12-31T13:00:00+01:00',end:'2026-12-31T14:00:00+01:00',when:'Thu 31 Dec 2026, 13:00 to 14:00',was:{title:'Walk with Sam',when:'Thu 31 Dec 2026, all day',start:'2026-12-31',end:'2026-12-31',all_day:true}})]);
  await open();assert.equal(await dialog.locator('[data-ev="calendar"]').count(),0);assert.match(await page.locator('#send-head').textContent(),/Was.*all day/);assert.equal(await f('location').getAttribute('placeholder'),'As it is now');assert.equal(await add.textContent(),'Save');assert.equal(await page.locator('#send-subject-label').isVisible(),false);
  await shot(dialog,'change');await set('start','14:00');await add.click();await shut();assert.deepEqual(calls[0][1].event,{all_day:false,start:'2026-12-31T14:00',end:'2026-12-31T15:00'});
  // Several: Edit on a line, Save, back to the list, and nothing is approved yet
  const two=walk({revision:rev('c'),title:'Dinner',all_day:false,start:'2027-01-02T18:00:00+01:00',end:'2027-01-02T19:00:00+01:00',when:'Sat 2 Jan 2027, 18:00 to 19:00'});
  await show([walk(),two]);await task.locator('[data-smart]').click();await dialog.locator('.cal-list').waitFor();assert.equal(await dialog.locator('[data-cal-step]').count(),2);await shot(dialog,'several');
  await dialog.locator('[data-cal-step]').first().click();await f('title').fill('Long walk');assert.equal(await add.textContent(),'Save');await add.click();
  await dialog.locator('.cal-list').waitFor();assert.deepEqual(calls.map(c=>c[0]),['revise_draft']);assert.match(await dialog.locator('.cal-list').textContent(),/Long walk/);
  await page.waitForFunction(()=>!document.querySelector('#send-confirm').disabled);await add.click();await shut();assert.deepEqual(calls[1][1].revisions,[rev('b'),rev('c')]);
  // What the chat said after that (machine/app/plan_later.py): filled in, with who suggested it; or, on one the owner edited, one press away
  const at13={all_day:false,start:'2026-12-31T13:00:00+01:00',end:'2026-12-31T14:00:00+01:00',when:'Thu 31 Dec 2026, 13:00 to 14:00'},line='Suggested by Sam: “1 pm would be good”';
  await show([walk({...at13,later:{event_id:3,suggested:true,line}})]);assert.ok(await task.locator('.cal-change').getByText(line).isVisible());assert.equal(await task.locator('.cal-later').count(),0);await shot(task,'later');
  const edit={all_day:false,start:'2026-12-31T13:00',end:'2026-12-31T14:00'};
  await show([walk({...at13,start:'2026-12-31T16:00:00+01:00',end:'2026-12-31T17:00:00+01:00',when:'Thu 31 Dec 2026, 16:00 to 17:00',later:{event_id:3,suggested:true,line,edit,label:'Change it to 13:00'}})]);
  const take=task.locator('.cal-later');assert.equal(await take.textContent(),'Change it to 13:00');await shot(task,'later-offered');await take.click();await take.waitFor({state:'detached'});
  assert.deepEqual(calls,[['revise_draft',{suggestion_id:sid,revision:rev('a'),event:edit}]]);assert.match(await task.locator('.cal-rows').textContent(),/13:00 to 14:00/);
  title='Walk with Sam: change it to 13:00';body='**Thursday, December 31:** Walk with Sam';
  await show([walk({...at13,op:'update',event:7,event_id:'g7',changed:['all_day','end','start'],was:{title:'Walk with Sam',when:'Thu 31 Dec 2026, all day',start:'2026-12-31',end:'2026-12-31',all_day:true},later:{event_id:3,suggested:true,line}})]);await shot(task,'later-added');
  body=PLAN;title='Add to your calendar: Walk with Sam';
  await context.close()}
 assert.deepEqual(errors,[]);console.log('A calendar change is edited on its to-do, and what is shown is what is added.');
}finally{await browser?.close();server.close()}
