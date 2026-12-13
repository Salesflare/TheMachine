// A conversation back from snooze, as Gmail has it (machine/app/inbox.py back rows): at the top by the time it came back,
// that time in its time column so order and times agree, new (strong name and time) with "Snoozed 3 days ago" under
// it until opened; opening it tells the Machine (inbox_change seen) and keeps its place. A phone and a computer.
// INBOX_UNSNOOZE_SHOTS=dir saves the list before and after opening, in both themes.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
const cat=await readCatalog('en'),english=(key,...args)=>catalogText(cat,key,...args);

const now='2026-12-11T20:05:00Z',hour=3600e3,iso=ms=>new Date(Date.parse(now)-ms).toISOString();
const dashboard=await dashboardPage();  // the page as served, read so a doc change doesn't select this test
const state={suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24'}};
// the first came back at 20:00 (its newest message is from 14:00), snoozed three days ago; the rest by their messages
const messages=[
 ['Dana Vale','Can you confirm Thursday?','email',5*60e3,{snoozed_at:iso(72*hour),unread:true}],['Marin Lake','On my way','whatsapp',8*60e3],
 ['Oak Studio','The workshop agenda is ready','email',2.3*hour],['Ellis Reed','Thanks for checking in','whatsapp',3.5*hour],
].map(([who,what,channel,ago,more],i)=>({id:i+1,thread:'thread'+(i+1),kind:channel==='email'?'gmail.message':'whatsapp.message',
 account:channel==='email'?'mail':'chat',channel,who,what,at:iso(ago),state:'unchecked',conversation_state:'open',waits:[],reply:null,...more}));
const shots=process.env.INBOX_UNSNOOZE_SHOTS;
let rows,posted=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){if(q.has('event'))return json({row:rows.find(r=>r.id===+q.get('event'))});
  return json({channels:[['email','Email'],['whatsapp','WhatsApp']],next:null,items:q.get('show')==='inbox'?rows:[],counts:{me:0,them:0,snoozed:0}})}
 if(url.pathname==='/api/action'&&req.method==='POST'){
  let body='';for await(const part of req)body+=part;const {action,args}=JSON.parse(body);
  if(action!=='inbox_change')return json({});
  posted.push([args.choice,args.event]);
  if(args.choice==='seen'){const r=rows.find(r=>r.id===args.event);delete r.snoozed_at;delete r.unread}
  return json({status:'open'})}
 const asset={'/brand/avatar.png':'../brand/app-icon-192.png','/brand/avatar-blink.png':'../brand/avatar-blink.png','/brand/sans.woff2':'../brand/fonts/inter-latin.woff2',
  '/brand/serif.woff2':'../brand/fonts/source-serif-4-latin.woff2'}[url.pathname];
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark||asset){try{res.setHeader('Content-Type',mark?'image/svg+xml':asset.endsWith('.png')?'image/png':'font/woff2');res.end(readFileSync(new URL(asset||`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)));return}catch{}}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname==='/api/originals'){
  if(q.has('after'))return json({after:[]});
  const row=rows.find(r=>r.id===+q.get('event')),mail=row.channel==='email';
  return json({originals:[{event_id:row.id,view:mail?'email':'chat',kind:mail?'email':row.kind,source:row.kind,occurred_at:row.at,
   from:row.who,to:'owner@example.com',title:row.what,body:row.what,format:'text',attachments:[],reply:null}]})}
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const {chromium}=await import('./browser.mjs');
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const [width,height,theme] of shots?[[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']]:[[1440,900,'dark'],[390,844,'light']]){
  rows=structuredClone(messages);posted=[];
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,
   locale:'en-US',timezoneId:'UTC',deviceScaleFactor:shots?3:1,reducedMotion:'reduce'});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const item=id=>page.locator(`.ib-item:has([data-ib-event="${id}"])`);
  const shot=async name=>{if(!shots)return;await quiet(page);await page.evaluate(()=>document.fonts.ready);
   await page.mouse.move(1,1);await page.screenshot({path:`${shots}/${name}-${width}x${height}-${theme}.png`,animations:'disabled',scale:'css'});
   await item(1).screenshot({path:`${shots}/${name}-row-${width}x${height}-${theme}-3x.png`,animations:'disabled',scale:'device'})};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});
  await page.locator('#tab-inbox').evaluate(el=>el.click());
  await item(4).waitFor();
  // newest first, and the times say so: the one back from snooze shows 20:00, the time it came back
  assert.deepEqual(await page.locator('#ib-list .ib-at').allInnerTexts(),['20:00','19:57','17:47','16:35']);
  assert.ok(await item(1).evaluate(el=>el.classList.contains('ib-new')),'back from snooze: new');
  assert.equal(await page.locator('#ib-list .ib-new').count(),1,'only the one back from snooze reads as new');
  assert.equal(await item(1).locator('.ib-back').innerText(),english('Snoozed {}','3 days ago'));
  const look=await item(1).evaluate(el=>{const s=e=>getComputedStyle(el.querySelector(e));return [s('.ib-who').fontWeight,s('.ib-at').fontWeight,s('.ib-at').color===s('.ib-who').color]});
  const plain=await item(2).evaluate(el=>getComputedStyle(el.querySelector('.ib-who')).fontWeight);
  assert.ok(+look[0]>+plain&&+look[1]>+plain&&look[2],`the name and time read as new (${look}, ${plain})`);
  // the line sits under the preview, inside the row's text column, on one line
  const fit=await item(1).evaluate(el=>{const b=el.querySelector('.ib-back').getBoundingClientRect(),w=el.querySelector('.ib-what').getBoundingClientRect();
   return {left:Math.abs(b.left-w.left),below:b.top>=w.bottom-0.5,inside:b.right<=el.getBoundingClientRect().right,oneLine:b.height<=22+11+0.5}});  // one 22 px line and the row's 11 px foot
  assert.ok(fit.left<0.5&&fit.below&&fit.inside&&fit.oneLine,JSON.stringify(fit));
  await shot('back');
  await item(1).locator('.ib-row').click();
  await page.waitForFunction(()=>!document.querySelector('.ib-new'));
  assert.equal(await item(1).locator('.ib-back').count(),0,'opened: the Snoozed line goes');
  const open=page.locator('#email-dialog[open],#send-dialog[open]');
  await open.first().waitFor();await page.waitForFunction(()=>!document.querySelector('.ib-new'));
  assert.deepEqual(posted,[['seen',1]]);
  if(mobile){await page.keyboard.press('Escape');await open.first().waitFor({state:'detached'})}
  // the list loaded anew keeps it where it came back, read
  await page.evaluate(()=>inboxView(true));await item(4).waitFor();
  assert.deepEqual(await page.locator('#ib-list .ib-at').allTextContents(),['20:00','19:57','17:47','16:35']);
  assert.equal(await page.locator('#ib-list .ib-new, #ib-list .ib-back').count(),0);
  // opening a row that isn't new posts nothing
  await shot('opened');
  await item(2).locator('.ib-row').click();await open.first().waitFor();assert.deepEqual(posted,[['seen',1]]);
  assert.deepEqual(errors,[]);
  await context.close();
 }
 console.log('inbox unsnooze dashboard ok');
}finally{await browser?.close();server.close()}
