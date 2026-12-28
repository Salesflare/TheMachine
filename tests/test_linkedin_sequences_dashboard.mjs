// LinkedIn sequences on the LinkedIn card (flag linkedin_sequences): the list, the editor of a "Connect or message,
// thank on accept" sequence and its people, at 390 and 1440 in both themes. Made-up data only.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {join} from 'node:path';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,fillCatalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
import {chromium} from './browser.mjs';

const dashboard=await dashboardPage(),en=await readCatalog('en'),text=(key,...args)=>catalogText(en,key,...args);
const shots=process.env.SHOT_DIR;
const assets=JSON.parse(execFileSync('python3',['-c',
 'import json; from machine.config import BRAND_ASSETS; print(json.dumps({k: str(v) for k, v in BRAND_ASSETS.items()}))'],{encoding:'utf8'}));
const assetType={woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml'};
const connector={id:'linkedin',service:'linkedin',group:'chat',card_title:'LinkedIn',li_welcome:true,total:3120,signals_24h:14,pending:0,
 last_success:'2026-12-10T15:54:00Z',last_sync_signals:2,backfill:{back_to:'2026-08',done:true},sync_activity:[]};
const fixtureNow=new Date('2026-12-10T16:00:00Z'),soon=h=>new Date(+fixtureNow+h*3600e3).toISOString();
const sendTimes=['2026-12-10T16:22:00Z','2026-12-10T17:03:00Z','2026-12-11T08:31:00Z','2026-12-14T10:02:00Z'];
const limits={invites_day:20,invites_hour:5,messages_day:50,messages_hour:10};
let overview={sequences:[
 {id:1,name:'LinkedIn welcome',area:'work',state:'on',why:null,approved:true,counts:{waiting:4,done:12,stopped:2},next_at:soon(0.25)},
 {id:2,name:'Partner outreach',area:'work',state:'on',why:null,approved:true,counts:{waiting:5,done:1,stopped:1},next_at:sendTimes[0]},
 {id:3,name:'Event follow-up',area:'work',state:'off',why:null,approved:false,counts:{waiting:0,done:0,stopped:0},next_at:null}],
 limits,limit_max:{invites_day:100,invites_hour:20,messages_day:150,messages_hour:30},has_key:true,connected:true,
 connections:[{id:'zap',name:'Signup workflow'}],
 presets:[{id:'existing',name:'Message existing connections (2 messages)'},{id:'connect',name:'Connect or message, thank on accept'},{id:'welcome',name:'Welcome new sign-ups'}]};
const steps=[
 {key:'a1',type:'message',when:'connected',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}, good to see you at the meetup. Shall we compare notes on {company}?'},
 {key:'b2',type:'invite',when:'not-connected',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}, good to meet you at the meetup. Happy to connect!'},
 {key:'c3',type:'message',when:'always',after:30,unit:'minutes',from:'accept',text:'Thanks for connecting, {first_name}!'}];
const person=(id,name,company,extra)=>({id,slug:name.toLowerCase().replace(' ','-'),name,company,step:'a1',state:'waiting',due_at:soon(-1),started_at:soon(-30),personal_line:null,messages:[],
 invited_at:null,accepted_at:null,why:null,send_at:null,sends_next:false,step_type:'message',step_no:1,...extra});
const detail={id:2,name:'Partner outreach',area:'work',preset:'connect',steps,cap:15,hourly:4,hours:null,sources:['zap'],account:'li',revision:3,approved:true,
 state:'on',why:null,counts:{waiting:5,done:1,stopped:1},next_at:sendTimes[0],limits,allowed:[20,5],work_hours:{days:[1,2,3,4,5],start:'08:00',end:'17:30'},
 note_max:200,line_max:300,vars:['first_name','name','company','personal_line'],connections:[{id:'zap',name:'Signup workflow'}],people:[
  person(1,'Avery Stone','Northwind',{send_at:sendTimes[0],sends_next:true}),
  person(3,'Riley Brook','Contoso',{send_at:sendTimes[1],step:'c3',step_no:3}),
  person(7,'Taylor Moss','Fabrikam',{send_at:sendTimes[2]}),
  person(8,'Quinn Reed','Contoso',{send_at:sendTimes[3]}),
  person(2,'Jordan Lake','Fabrikam',{step:'accept',step_type:null,step_no:null,invited_at:soon(-20),skipped:[{step_no:1,why:'not-connected'}]}),
  person(4,'Casey Moor',null,{state:'done'}),
  person(5,'Morgan Vale','Tailspin',{state:'stopped',why:'They wrote back'})]};
// the same one with {personal_line} in its note and its first message
const bees='Your talk on bees made me plant a whole field.',mite='Loved the piece on mites and city hives.',
 note=line=>`Hi {first}, ${line} Happy to connect!`,hello=line=>`Hi {first}, good to see you at the meetup. ${line}`,
 says=(first,line)=>[['message',hello(line),'connected'],['invite',note(line),'not-connected']].map(([type,text,when])=>({type,when,text:text.replace('{first}',first)})),
 ownSteps=[{...steps[0],text:hello('{personal_line}').replace('first}','first_name}')},{...steps[1],text:note('{personal_line}').replace('first}','first_name}')},steps[2]],
 own={...detail,steps:ownSteps,counts:{waiting:2,done:1,stopped:1},people:[
  {...detail.people[0],personal_line:bees,messages:says('Avery',bees)},
  {...detail.people[6],id:6,name:'Robin Field',slug:'robin-field',why:'No personal line',messages:says('Robin','{personal_line}')},
  {...detail.people[4],personal_line:mite},detail.people[5]]};
// a busy one, as the server orders it: who needs a line, who goes next, who is done or stopped
const crowd={...own,counts:{waiting:297,done:90,stopped:33},people:[
 ...Array.from({length:3},(_,i)=>({...own.people[1],id:1000+i,name:`Robin Field ${i+1}`})),
 ...Array.from({length:297},(_,i)=>({...own.people[0],id:2000+i,name:`Avery Stone ${i+1}`,sends_next:i===0,send_at:sendTimes[i]??null})),
 ...Array.from({length:120},(_,i)=>({...detail.people[i%4?5:6],id:3000+i,name:`Casey Moor ${i+1}`}))]};
let shown=detail;
// how the section stands on a closed card: running, one paused by the owner, one that needs the owner, none
const some=overview.sequences,changed=(i,x)=>({...overview,sequences:some.map((s,n)=>n===i?{...s,...x,next_at:null}:s)}),
 cases={on:overview,paused:changed(1,{state:'paused'}),needs:changed(1,{state:'paused',why:'LinkedIn is signed out in your Machine’s browser'}),none:{...overview,sequences:[]}};
// what the next call of an action answers instead: {status, body, wait} (an error, or one that takes a while)
const next={},posts=[],reported=[];
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;
 res.setHeader('Content-Type',path==='/'?'text/html':'application/json');
 if(path==='/'){res.end(dashboard);return}
 if(path==='/i18n/en.json'){res.end(JSON.stringify(en));return}
 if(Object.hasOwn(assets,path)){
  res.setHeader('Content-Type',assetType[path.split('.').at(-1)]||'image/png');
  res.end(await readFile(assets[path]));return
 }
 if(path==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],connectors:[connector],suggestion_counts:{}}));return}
 if(path==='/api/action'){
  let body='';for await(const chunk of req)body+=chunk;
  const {action,args}=JSON.parse(body);if(action==='client_error')reported.push(...args.errors);posts.push([action,args]);
  const said=next[action];delete next[action];if(said?.wait)await said.wait;
  if(said?.error){res.statusCode=400;res.end(JSON.stringify(said));return}
  if(action==='linkedin_sequence_save'){res.end(JSON.stringify({...detail,...args,approved:false,state:'paused',revision:4}));return}
  if(action==='linkedin_sequence_approve'){res.end(JSON.stringify({...detail,revision:4}));return}
  if(action==='ai_key'){res.end(JSON.stringify({connections:[{id:'zap',name:'Signup workflow',kind:'key'},{id:'aic_new',name:args.name,kind:'key'}],made:{id:'aic_new',key:'tm_ai_madeUpKeyForTheTest_0123456789abcdefABCDEF'}}));return}
  if(action==='linkedin_welcome_view'){res.end(JSON.stringify({sequences:true}));return}
  if(action==='linkedin_sequences_view'){res.end(JSON.stringify(overview));return}
  if(action==='linkedin_sequence_create'){res.end(JSON.stringify({...detail,name:args.name}));return}
  if(action==='linkedin_sequence_get'){res.end(JSON.stringify(shown));return}
  if(action==='linkedin_sequence_people'){res.end(JSON.stringify({...shown,added:1,no_line:1,given:2}));return}
  if(action==='linkedin_sequence_person'){res.end(JSON.stringify({...shown,people:shown.people.map(p=>p.id===args.person?{...p,state:'waiting',why:null,step:'a1',personal_line:args.line,messages:says('Robin',args.line)}:p)}));return}
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const origin=`http://127.0.0.1:${server.address().port}`,errors=[];  // errors nothing caught; the ones the page caught and reports itself are in reported

const inside=async(page,sel)=>page.evaluate(s=>[...document.querySelectorAll(s)].every(e=>{const r=e.getBoundingClientRect(),p=e.closest('dialog,.conn-card,body').getBoundingClientRect();
 return r.width===0||r.left>=p.left-1&&r.right<=p.right+1}),sel);
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900],[1280,800]])for(const colorScheme of ['light','dark']){
  const mobile=width===390,context=await browser.newContext({viewport:{width,height},colorScheme,
   isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'UTC',reducedMotion:'reduce',deviceScaleFactor:Number(process.env.SHOT_SCALE)||1}),page=await context.newPage();
  await context.clock.setFixedTime(fixtureNow);
  await context.route('**/*',route=>new URL(route.request().url()).origin===origin?route.continue():route.abort());
  page.on('pageerror',err=>errors.push(err.message));
  const asked=[];let yes=true;page.on('dialog',d=>{asked.push(d.message());yes?d.accept():d.dismiss()});
  const tag=`${width}-${colorScheme}`,shot=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:join(shots,`${name}-${tag}.png`)})}};
  await page.goto(origin+'/#connections=chat');
  const row=page.locator('[data-conn-open="linkedin"]');
  await row.waitFor();await quiet(page);
  if(await row.getAttribute('aria-expanded')!=='true')await row.click();
  // one section of the card, folded with Recent syncs and Details, after the connection's own facts
  const fold=page.locator('#fold-lsq'),title=fold.locator(':scope>summary'),list=fold.locator('.lsq-card'),is=()=>fold.evaluate(d=>d.open),
   hm=h=>page.evaluate(at=>lsqWhen(at),overview.sequences[h].next_at),draw=async name=>{await page.evaluate(v=>lsqSet(v),cases[name]);if(shots&&!mobile)await page.mouse.move(1,1);await shot('section-'+name+(await is()?'-open':''))};
  await page.waitForFunction(()=>document.querySelector('#fold-lsq small'));await quiet(page);
  assert.equal(await is(),false,'closed until opened');
  assert.equal(await title.innerText(),`LinkedIn sequences · 2 on · next send ${await hm(0)}`);
  const heads=await page.locator('.conn-more>details>summary').evaluateAll(es=>es.map(e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return {x:r.left,size:c.fontSize,weight:c.fontWeight,color:c.color}}));
  assert.equal(heads.length,3);assert.deepEqual(heads[0],heads[1],`${tag}: the same edge and type as Recent syncs`);assert.deepEqual(heads[1],heads[2]);
  assert.ok(await page.evaluate(()=>{const f=document.querySelector('#fold-lsq');return [...f.closest('.conn-body').children].at(-1)===f.parentElement&&f.parentElement.firstElementChild===f}),'the facts stay together above it');
  await title.scrollIntoViewIfNeeded();await draw('on');
  await draw('paused');assert.equal(await title.innerText(),`LinkedIn sequences · 1 on · 1 paused · next send ${await hm(0)}`);assert.equal(await is(),false,'the owner’s own pause leaves it closed');
  await draw('none');assert.equal(await title.innerText(),'LinkedIn sequences · none yet');assert.equal(await list.locator('p').count(),1,'said once: only the limits under it');
  await draw('needs');assert.equal(await is(),true,'it opens when one needs the owner');
  assert.equal(await title.innerText(),`LinkedIn sequences · 1 needs you · 1 on · next send ${await hm(0)}`);
  await title.click();await draw('needs');assert.equal(await is(),false,'closed on that, it stays closed');
  await draw('on');await draw('needs');assert.equal(await is(),true,'and opens when it needs the owner again');
  await draw('on');assert.equal(await is(),false);await title.click();await draw('on');assert.equal(await is(),true,'left open, it stays open');
  await draw('none');await draw('paused');await draw('on');
  await page.goto(origin+'/?again#connections=chat');await row.waitFor();await quiet(page);if(await row.getAttribute('aria-expanded')!=='true')await row.click();
  await list.waitFor();await quiet(page);assert.equal(await is(),true,'also after a reload');
  assert.equal(await list.locator('.lsq-row').count(),3);
  await list.getByText(text('Account limits: {} invites and {} messages a day.',20,50)).waitFor();
  assert.ok(await inside(page,'.lsq-row .head-link'),`${tag}: the list's buttons stay on the card`);
  await list.scrollIntoViewIfNeeded();await shot('list');
  // New sequence: Enter in its name creates it, without asking to close and without leaving the page
  asked.length=0;await list.locator('[data-lsq="new"]').click();await page.locator('#lsq-new input[name=name]').fill('Spring outreach');await page.locator('#lsq-new input[name=name]').press('Enter');
  await page.locator('#lsq-dialog #lsq-form').waitFor();assert.deepEqual(asked,[]);assert.deepEqual(posts.filter(p=>p[0]==='linkedin_sequence_create').at(-1)[1],{name:'Spring outreach',preset:'existing'});
  await page.locator('#lsq-dialog .snooze-heading button').click();
  // the editor of the B preset
  await list.locator('[data-lsq="edit"][data-id="2"]').click();
  const dialog=page.locator('#lsq-dialog');
  await dialog.locator('#lsq-form').waitFor();await quiet(page);
  assert.equal(await dialog.locator('.lsq-step').count(),3);
  assert.deepEqual(await dialog.locator('.lsq-step [name=when]').evaluateAll(es=>es.map(e=>e.value)),['connected','not-connected','always']);
  assert.equal(await dialog.locator('[data-count]').textContent(),text('{} / {}','Hi Maximiliana, good to meet you at the meetup. Happy to connect!'.length,200));
  assert.ok(await inside(page,'#lsq-dialog .lsq-step select, #lsq-dialog .lsq-step input, #lsq-dialog .lsq-step textarea'),`${tag}: the steps fit the dialog`);
  // every option of a step's selects reads whole, not cut off (the arrow sits in the right padding)
  const cut=await dialog.locator('.lsq-step select').evaluateAll(es=>{const c=document.createElement('canvas').getContext('2d');
   return es.flatMap(e=>{const st=getComputedStyle(e);c.font=`${st.fontWeight} ${st.fontSize} ${st.fontFamily}`;const room=e.clientWidth-parseFloat(st.paddingLeft)-parseFloat(st.paddingRight);
    return [...e.options].filter(o=>c.measureText(o.text).width>room).map(o=>o.text)})});
  assert.deepEqual(cut,[],`${tag}: the step options fit their selects`);
  await dialog.getByText(text('Who can add people')).waitFor();
  await shot('editor');
  // New key: a Read & edit key named after the sequence, through Settings' own action, shown once and ticked here
  await context.grantPermissions(['clipboard-read','clipboard-write'],{origin});
  posts.length=0;await dialog.locator('[data-lsqf="key"]').click();const made=dialog.locator('.lsq-made');await made.waitFor();
  assert.deepEqual(posts.map(p=>p[0]),['ai_key'],'made, nothing saved');
  assert.deepEqual(posts[0][1],{name:text('{} sequence','Partner outreach'),level:'draft',area:'both',expiry:'1y'});
  assert.equal(await made.locator('code').textContent(),'tm_ai_madeUpKeyForTheTest_0123456789abcdefABCDEF');
  assert.ok((await made.textContent()).includes(text('Copy it now. It won’t show again.')));
  assert.deepEqual(await dialog.locator('[name=source]:checked').evaluateAll(es=>es.map(e=>e.value)),['zap','aic_new'],'ticked for this sequence');
  assert.equal(await dialog.locator('.lsq-check:has([value=aic_new])').textContent(),'Partner outreach sequence');
  assert.ok(await inside(page,'#lsq-dialog .lsq-made, #lsq-dialog .lsq-made code, #lsq-dialog .lsq-keyrow > *'),`${tag}: the key and its buttons fit the dialog`);
  await made.evaluate(e=>e.scrollIntoView({block:'center'}));await shot('key-made');
  await made.locator('[data-lsqf="copy"]').click();await made.locator('[data-lsqf="copy"]',{hasText:text('Copied.')}).waitFor({timeout:5000});
  assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),'tm_ai_madeUpKeyForTheTest_0123456789abcdefABCDEF');
  await dialog.evaluate(d=>d.dispatchEvent(new Event('close')));
  assert.equal(await page.evaluate(()=>document.body.innerHTML.includes('tm_ai_madeUpKey')||lsqMade),null,`${tag}: closing drops the key from the page`);
  await dialog.locator('.lsq-step').nth(2).scrollIntoViewIfNeeded();await shot('editor-steps');
  await dialog.locator('[data-lsqf="approve"]').scrollIntoViewIfNeeded();await shot('editor-end');
  // reorder in the form only: nothing is sent
  await dialog.locator('.lsq-step').nth(1).locator('[data-lsqf="up"]').click();
  assert.deepEqual(await dialog.locator('.lsq-step [name=type]').evaluateAll(es=>es.map(e=>e.value)),['invite','message','message']);
  await dialog.locator('.snooze-heading button').click();
  assert.deepEqual(asked.splice(0),[text('Close without saving your changes?')]);
  // its people
  await list.locator('[data-lsq="people"][data-id="2"]').click();
  await dialog.locator('#lsq-people').waitFor();await quiet(page);
  const lines=await dialog.locator('.lsq-person').allTextContents();
  assert.deepEqual(await dialog.locator('.lsq-person .lsq-name small:last-child').allTextContents(),[
   text('Step {}: message',1)+' · '+text('Sends at {}','16:22'),
   text('Step {}: message',3)+' · '+text('Around {}','17:05'),
   text('Step {}: message',1)+' · '+text('Tomorrow, around {}','08:30'),
   text('Step {}: message',1)+' · Monday',
   text('Step {} skipped: not connected',1)+' · '+text('Invited, waits for an accept'),
   text('Done'),text('Stopped')+': They wrote back']);
  assert.equal(lines.filter(s=>s.includes(text('Sends at {}','16:22'))).length,1);
  assert.ok(await inside(page,'#lsq-people .head-link'),`${tag}: Stop and Remove stay in the dialog`);
  await shot('people-two-steps');
  // a step left out because its condition didn't apply says so, never like it went; a missing line shows when they're added
  const said=p=>page.evaluate(p=>lsqPersonLine(p),{state:'waiting',step_no:2,step_type:'invite',due_at:soon(-1),skipped:[],...p});
  assert.equal(await said({skipped:[{step_no:1,why:'not-connected'}]}),[text('Step {} skipped: not connected',1),text('Step {}: connection request',2)].join(' · '));
  assert.equal(await said({state:'done',skipped:[{step_no:2,why:'connected'}]}),[text('Step {} skipped: connected',2),text('Done')].join(' · '));
  assert.equal(await said({needs_line:true,send_at:sendTimes[0]}),text('No personal line: add one to send'));
  assert.equal(await said({step_no:1,step_type:'either',due_at:soon(1)}),text('Step {}: message or invite',1));
  // ---- what is refused shows in the window, and nothing typed is lost
  const error=dialog.locator('#lsq-error'),approve=dialog.locator('[data-lsqf="approve"]'),close=dialog.locator('.snooze-heading button'),
   seen=l=>l.evaluate(e=>{const r=e.getBoundingClientRect(),d=e.closest('dialog').getBoundingClientRect();return r.top>=Math.max(0,d.top)&&r.bottom<=Math.min(innerHeight,d.bottom)&&e.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))});
  await dialog.locator('#lsq-people textarea').fill('https://www.linkedin.com/in/avery-stone/');
  next.linkedin_sequence_people={error:'Paste LinkedIn profile links, one per line.'};
  await dialog.locator('[data-lsqp="add"]').click();await error.waitFor();
  assert.ok(await seen(error),`${tag}: a refused Add says so by its button`);
  assert.equal(await dialog.locator('#lsq-people textarea').inputValue(),'https://www.linkedin.com/in/avery-stone/');
  await close.click();assert.equal(await dialog.evaluate(d=>d.open),false);
  assert.deepEqual(asked.splice(0),[text('Close without saving your changes?')]);
  const edit=async()=>{await list.locator('[data-lsq="edit"][data-id="2"]').click();await dialog.locator('#lsq-form').waitFor()};
  await edit();
  assert.equal(await dialog.locator('.lsq-made').count(),0,'the key shows only once');
  const cap=dialog.locator('[name=cap]'),message=dialog.locator('.lsq-step').nth(1).locator('textarea');
  // a limit above the account's: at its field, in view and focused, with what was typed
  await cap.fill('40');next.linkedin_sequence_save={error:'The account allows at most 20 a day. Raise it with Limits on the LinkedIn card.',field:'cap'};
  posts.length=0;await approve.click();await error.waitFor();
  assert.equal(await error.textContent(),'The account allows at most 20 a day. Raise it with Limits on the LinkedIn card.');
  assert.equal(await dialog.locator('.lsq-allowed').isVisible(),false,'said once');assert.equal(await error.getAttribute('role'),'alert');
  assert.ok(await seen(error)&&await seen(cap),`${tag}: the limit and what is wrong with it are in view`);
  assert.ok(await cap.evaluate(e=>e===document.activeElement&&e.getAttribute('aria-describedby')==='lsq-error'&&e.getAttribute('aria-invalid')==='true'));
  assert.equal(await cap.inputValue(),'40');assert.deepEqual(posts.map(p=>p[0]),['linkedin_sequence_save'],'not saved: not approved either');
  await shot('error-field');
  await cap.fill('15');assert.equal(await error.count(),0,'typing clears it');assert.ok(await dialog.locator('.lsq-allowed').isVisible());
  // slow, then refused without a field (a busy Machine): the button says so meanwhile, the reason shows by the buttons
  await message.fill('Hi first_name, good to meet you.');
  let go;next.linkedin_sequence_save={error:'The Machine is busy. Try again.',wait:new Promise(r=>go=r)};
  await approve.click();await dialog.getByRole('button',{name:text('Saving…')}).or(approve.filter({hasText:text('Saving…')})).first().waitFor();
  assert.equal(await approve.textContent(),text('Saving…'));assert.ok(await dialog.locator('#lsq-form').evaluate(f=>f.inert),'no typing that would be lost');
  await shot('saving');go();await error.waitFor();
  assert.equal(await approve.textContent(),text('Approve and turn on'));assert.ok(await seen(error)&&await seen(approve),`${tag}: the reason is by the buttons`);
  await shot('error-buttons');
  // saved, not turned on: what was saved stays, the reason at the step it is about
  next.linkedin_sequence_approve={error:'Type {first_name} with the curly braces. Without them, that word goes out as it is.',field:'step:1:text'};
  asked.length=posts.length=0;await approve.click();await page.waitForFunction(()=>document.querySelector('#lsq-error')?.textContent.startsWith('Saved'));
  assert.equal(await error.textContent(),'Saved, but not turned on: Type {first_name} with the curly braces. Without them, that word goes out as it is.');
  assert.deepEqual(posts.map(p=>p[0]).slice(0,2),['linkedin_sequence_save','linkedin_sequence_approve']);
  assert.equal(await message.inputValue(),'Hi first_name, good to meet you.');assert.ok(await message.evaluate(e=>e===document.activeElement));
  assert.ok(await seen(error),`${tag}: the reason is in view`);await shot('error-saved');
  // saved already: it closes without asking. Unsaved typing: the cross and Esc ask, and No keeps the window and the words
  asked.length=0;await close.click();assert.equal(await dialog.evaluate(d=>d.open),false);assert.deepEqual(asked,[]);
  await edit();yes=false;await message.fill('Something new.');await close.click();await message.press('Escape');
  assert.equal(asked.length,2);assert.ok(await dialog.evaluate(d=>d.open));assert.equal(await message.inputValue(),'Something new.');
  yes=true;await close.click();assert.equal(await dialog.evaluate(d=>d.open),false);
  // ---- Message or invite: one step, one text, the note's room counted; saved with both keys
  shown={...detail,steps:[{key:'a1',pair:'b2',type:'either',when:'always',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}, good to meet you at the meetup.'},steps[2]]};
  await edit();const one=dialog.locator('.lsq-step').first();
  assert.equal(await one.locator('[name=type]').inputValue(),'either');assert.equal(await one.locator('[name=when]').count(),0,'no condition: it is both');
  const hint=one.locator('.lsq-hint');assert.equal(await hint.textContent(),text('Message if connected, invite if not'));
  const [typeBox,hintBox]=await Promise.all([one.locator('[name=type]'),hint].map(l=>l.boundingBox()));
  if(mobile)assert.ok(Math.abs(hintBox.x-typeBox.x)<1,`${tag}: the hint starts at the type box's edge`);
  else assert.ok(Math.abs(hintBox.y+hintBox.height/2-(typeBox.y+typeBox.height/2))<=1&&hintBox.x>typeBox.x+typeBox.width,`${tag}: the hint sits beside the type box, centered on it`);
  assert.equal(await one.locator('[data-count]').textContent(),text('{} / {}','Hi Maximiliana, good to meet you at the meetup.'.length,200));
  await one.evaluate(e=>e.scrollIntoView({block:'center'}));await shot('either');
  posts.length=0;await dialog.locator('[data-lsqf="save"]').click();await page.waitForFunction(()=>!document.querySelector('#lsq-dialog')?.open);
  const sent=posts.find(p=>p[0]==='linkedin_sequence_save')[1].steps;
  assert.deepEqual(sent[0],{key:'a1',pair:'b2',type:'either',when:'always',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}, good to meet you at the meetup.'});
  assert.equal(sent[1].pair,'');
  // its people, numbered as the editor shows the steps: the pair is step 1, by what went; nothing said skipped for the other half
  shown={...shown,people:detail.people.map(p=>p.id===2?{...p,step_no:1,step_type:'invite',skipped:[]}:p.id===3?{...p,step_no:2}:p)};
  await list.locator('[data-lsq="people"][data-id="2"]').click();await dialog.locator('#lsq-people').waitFor();await quiet(page);
  const named=await dialog.locator('.lsq-person').allTextContents();
  assert.ok(named[4].includes([text('Step {}: connection request',1),text('Invited, waits for an accept')].join(' · '))&&!named[4].includes(text('Step {} skipped: not connected',1)),named[4]);
  assert.ok(named[1].includes(text('Step {}: message',2)),named[1]);
  await shot('people');await close.click();shown=detail;
  // ---- {personal_line}: the note says how much room is left for it, and Approve that it goes out as written
  shown=own;await edit();asked.length=0;
  const left=200-note('').replace('{first}','Maximiliana').length;
  assert.equal(await dialog.locator('[data-count]').textContent(),fillCatalogText(en['{} characters left for the personal line'].other,left));
  const says1=text('{} is written for each person by whoever adds them. It goes out without a separate approval. People shows each message before it goes.','{personal_line}');
  assert.equal(await dialog.locator('#lsq-own').textContent(),says1);
  await dialog.locator('.lsq-step').nth(1).scrollIntoViewIfNeeded();await shot('line-editor');
  await dialog.locator('#lsq-own').scrollIntoViewIfNeeded();await approve.scrollIntoViewIfNeeded();await shot('line-approve');
  yes=false;posts.length=0;await approve.click();assert.ok(asked.at(-1).endsWith(says1));assert.deepEqual(posts,[]);yes=true;
  await dialog.locator('.lsq-step').nth(0).locator('textarea').fill('Hi.');await message.fill('Hi.');
  assert.equal(await dialog.locator('#lsq-own').isVisible(),false);assert.equal(await dialog.locator('[data-count]').textContent(),text('{} / {}',3,200));
  await close.click();
  // its people: the messages as they go out, their line marked; one without a line gets it here
  await list.locator('[data-lsq="people"][data-id="2"]').click();await dialog.locator('#lsq-people').waitFor();await quiet(page);
  const who={nth:i=>dialog.locator('.lsq-person').nth([1,0,2,3][i]),locator:s=>dialog.locator('.lsq-person '+s)};  // who needs a line comes first
  assert.deepEqual(await who.nth(0).locator('.lsq-says span').allTextContents(),says('Avery',bees).map(m=>m.text));
  assert.deepEqual(await who.nth(0).locator('mark').allTextContents(),[bees,bees]);
  assert.deepEqual(await who.nth(0).locator('.lsq-says small').allTextContents(),['Message · If connected','Connection request · If not connected']);
  assert.ok((await who.nth(2).textContent()).includes(mite),'a line whose message went still shows');
  assert.ok((await who.nth(1).textContent()).includes('No personal line'));
  assert.deepEqual(await who.locator('[data-lsqp="write"]').allTextContents(),[text('Write line'),text('Edit line')]);
  assert.deepEqual((await dialog.locator('#lsq-people h3').allTextContents()),[text('Needs a personal line')+' 1',text('In progress')+' 2']);
  await who.nth(1).locator('.lsq-msgs summary').click();
  assert.ok(await inside(page,'#lsq-people .head-link, #lsq-people .lsq-says'),`${tag}: the messages stay in the dialog`);
  await shot('line-people');await who.nth(1).scrollIntoViewIfNeeded();await shot('line-people-none');
  await who.nth(1).locator('[data-lsqp="write"]').click();const box=dialog.locator('[name=line]');
  assert.ok(await box.evaluate(e=>e===document.activeElement));await box.fill('Two {words}');
  next.linkedin_sequence_person={error:'A personal line can’t have placeholders in it.',field:'line'};
  await who.nth(1).locator('[data-lsqp="line"]').click();await error.waitFor();
  assert.ok(await seen(error)&&await box.evaluate(e=>e.getAttribute('aria-describedby')==='lsq-error'));assert.equal(await box.inputValue(),'Two {words}');
  await shot('line-write');
  yes=false;asked.length=0;await who.nth(0).locator('[data-lsqp="write"]').click();assert.equal(asked.length,1);assert.equal(await box.inputValue(),'Two {words}');yes=true;
  await box.fill('Your queen was right.');posts.length=0;await who.nth(1).locator('[data-lsqp="line"]').click();
  await page.waitForFunction(()=>!document.querySelector('#lsq-people [name=line]'));
  assert.deepEqual(posts[0],['linkedin_sequence_person',{id:2,person:6,do:'line',line:'Your queen was right.'}]);
  assert.deepEqual(await dialog.locator('.lsq-person').nth(1).locator('mark').allTextContents(),['Your queen was right.','Your queen was right.']);
  await dialog.locator('#lsq-people textarea').fill('https://www.linkedin.com/in/avery-stone/');await dialog.locator('[data-lsqp="add"]').click();
  await page.getByText(text('Added {} of {}. Without a personal line: {}.',1,2,1)).waitFor();
  await page.waitForFunction(()=>!document.querySelector('#lsq-people').inert);await close.click();
  // hundreds: who needs a line first, the next ones' messages open, the others' behind a press, who is done folded
  shown=crowd;const took=Date.now();await list.locator('[data-lsq="people"][data-id="2"]').click();await dialog.locator('#lsq-people h3').first().waitFor();
  console.log(`${tag}: 420 people drawn in ${Date.now()-took} ms`);
  assert.deepEqual(await dialog.locator('#lsq-people h3').allTextContents(),[text('Needs a personal line')+' 3',text('In progress')+' 297']);
  assert.equal(await dialog.locator('.lsq-says:visible').count(),20);assert.equal(await dialog.locator('.lsq-msgs').count(),290);
  assert.equal(await dialog.locator('#lsq-rest').evaluate(d=>d.open),false);assert.equal(await dialog.locator('#lsq-rest summary').textContent(),text('Done and stopped')+' 120');
  await dialog.locator('#lsq-people h3').first().scrollIntoViewIfNeeded();await page.evaluate(()=>document.querySelector('#lsq-people h3').scrollIntoView({block:'center'}));await shot('crowd');
  const far=dialog.locator('.lsq-person').nth(14);await far.locator('.lsq-msgs summary').click();
  await far.evaluate(e=>e.scrollIntoView({block:'center'}));assert.equal(await far.locator('.lsq-says:visible').count(),2);await shot('crowd-more');
  // writing one far down keeps the place and what was opened
  const top=()=>far.evaluate(e=>Math.round(e.getBoundingClientRect().top)),was=await top();
  await far.locator('[data-lsqp="write"]').click();assert.ok(Math.abs(await top()-was)<60,`${tag}: the place is kept`);
  await far.locator('[data-lsqp="keep"]').click();
  await dialog.locator('#lsq-rest summary').click();await dialog.locator('#lsq-rest summary').evaluate(e=>e.scrollIntoView({block:'center'}));await shot('crowd-rest');
  shown=detail;await context.close();
 }
 assert.deepEqual(errors,[]);assert.deepEqual(reported,[],'the page reports no error of its own');
}finally{await browser?.close();server.close()}
