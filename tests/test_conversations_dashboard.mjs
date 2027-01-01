import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Recordings on no meeting in the Calendar (dashboard/calendar-conversations.js): a thin line at its time in the agenda and the
// week, more than three a day one line that opens, nothing in the month's grid; no count and no block moves for them. One
// opens its notes with the transcript folded below, and Delete in ⋮ asks once and takes it off the Calendar. With none, the
// Calendar is drawn as it always was and the part never loads.
process.env.TZ='Europe/Brussels';
const dashboard=await dashboardPage(),NOW=new Date('2026-12-10T12:00:00+01:00');
const at=(days,h,m=0)=>{const d=new Date(NOW);d.setDate(d.getDate()+days);d.setHours(h,m,0,0);return d.toISOString()};
const mtg=(id,title,a,b)=>({id,account_id:'cal',title,start:a,end:b,all_day:false,location:'',guests:1,url:''});
const meetings=[mtg(1,'Design review',at(0,10),at(0,11)),mtg(2,'Pilot call',at(0,10,30),at(0,11)),mtg(3,'Late shift',at(0,23),at(1,0))];
const ALL=[{id:50,title:'Painting the shed',start:at(0,10,15),end:at(0,10,25)},{id:51,title:'Boat trip',start:at(0,23,40),end:at(1,0,30)},
 ...[...Array(12)].map((_,i)=>({id:60+i,title:'Short talk '+(i+1),start:at(1,8+i,5),end:at(1,8+i,10)}))];
let talks=ALL,posts=[];const errors=[];
const original={event_id:50,kind:'notes',source:'meeting.notes',view:'card',app:'',format:'markdown',from:'',to:'',title:'Painting the shed (Dec 10, 10:15)',occurred_at:at(0,10,15),body:'Paint it on Saturday.',attachments:[],context:'[00:00] Shall we paint the shed?',recording:true};
const card={id:'a'.repeat(16),title:'Send the quote',body:'Made-up.',status:'pending',scope:'work',created_at:at(0,8),event_ids:[]};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const send=o=>res.end(JSON.stringify(o));
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(url.pathname==='/api/action'&&body.includes('conversation_delete')){posts.push(JSON.parse(body).args);talks=talks.filter(x=>x.id!==50);return send({deleted:[50,49]})}
 if(url.pathname==='/api/status')return send({suggestions:[card],promises:[],connectors:[{id:'cal',service:'calendar',status:'ok'}],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}});
 if(url.pathname==='/api/originals')return send({originals:[original],around:null});
 if(url.pathname==='/api/calendar'){const a=new Date(url.searchParams.get('from')),b=new Date(url.searchParams.get('to')),on=talks.filter(x=>new Date(x.start)>=a&&new Date(x.start)<b);
  return send({meetings:meetings.filter(m=>new Date(m.start)<b&&new Date(m.end)>a),...(on.length?{talks:on}:{})})}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
let browser;
const open=async width=>{const mobile=width<600,context=await browser.newContext({viewport:{width,height:900},isMobile:mobile,hasTouch:mobile,locale:'en-GB',timezoneId:'Europe/Brussels'});
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());await context.clock.setFixedTime(NOW);
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));await page.goto(base);await page.locator('#task-'+card.id).waitFor();
 await page.evaluate(()=>showTab('calendar'));await page.locator('#calendar-view .cal-item').first().waitFor();return {context,page}};
const today='[data-day="2026-12-10"]',next='[data-day="2026-12-11"]';
const week=page=>page.evaluate(async()=>{calSetMode('week');await calFetch();calRender();return [...document.querySelectorAll('.cal-blk')].map(b=>b.getAttribute('style'))});
const badge=page=>page.evaluate(()=>{calBadge();return document.querySelector('#badge-calendar').textContent});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [1440,390]){
  talks=[];posts=[];let {context,page}=await open(width);
  const plain={blocks:await week(page),badge:await badge(page)};
  assert.equal(await page.evaluate(()=>calTalks.length+document.querySelectorAll('.cal-talk,.cal-tg-talk').length),0);
  assert.equal(await page.evaluate(()=>!!self.LAZY_FILES?.calconv&&lazyIn('calconv')),false,'with none, the part never loads');
  await context.close();
  talks=ALL;({context,page}=await open(width));
  // The agenda: between the rows at its time; the count and the badge are the meetings'
  await page.locator(today+' .cal-talk').first().waitFor();
  assert.deepEqual(await page.locator(today+' :is(.cal-title,.cal-talk>span:last-child)').allTextContents(),['Design review','Painting the shed','Pilot call','Late shift','Boat trip']);
  assert.equal(await page.locator(today+' .count').textContent(),'3');
  assert.equal(await badge(page),plain.badge);
  // A dozen: one line, which opens and closes; the day still has nothing planned
  assert.deepEqual(await page.locator(next+' .cal-talk').allTextContents(),['12 conversations']);
  assert.equal(await page.locator(next+' .cal-none').textContent(),'Nothing planned');
  await page.locator(next+' [data-cal-talks]').click();assert.equal(await page.locator(next+' .cal-talk').count(),13);
  await page.locator(next+' [data-cal-talks]').click();assert.equal(await page.locator(next+' .cal-talk').count(),1);
  // The week: the blocks as they are without them, and no line under a block
  assert.deepEqual(await week(page),plain.blocks);
  const lines=await page.evaluate(()=>{const box=e=>{const r=e.getBoundingClientRect();return {t:e.textContent,top:r.top,bottom:r.bottom}};
   return [...document.querySelectorAll('.cal-tg-col')].flatMap(c=>{const b=[...c.querySelectorAll('.cal-blk')].map(box);return [...c.querySelectorAll('.cal-tg-talk')].map(box).map(l=>({t:l.t,hit:b.some(x=>x.top<l.bottom-1&&x.bottom>l.top+1)}))})});
  assert.deepEqual(lines,[{t:'10:15 Painting the shed',hit:false},{t:'23:40 Boat trip',hit:false},{t:'12 conversations',hit:false}]);
  await page.locator('[data-cal-unfold]').click();await page.locator(next+' [data-cal-talks][aria-expanded="true"]').waitFor();  // the fold opens its day
  // The month: nothing in the grid
  await page.evaluate(()=>calSetMode('month'));await page.locator('.cal-mg').waitFor();
  assert.equal(await page.locator('.cal-mg .cal-talk,.cal-mg .cal-tg-talk').count(),0);
  // Its notes, the transcript folded below, and Delete
  await page.evaluate(()=>calSetMode('agenda',calDay(0)));await page.locator(today+' [data-cal-talk="50"]').click();
  const fold=page.locator('#email-dialog .msg-context');await fold.waitFor();assert.equal(await fold.evaluate(d=>d.open),false);
  assert.match(await page.locator('#email-dialog .email-body').textContent(),/Paint it on Saturday/);
  await fold.locator('summary').click();assert.match(await fold.innerText(),/^Transcript\s+\[00:00\] Shall we paint the shed\?$/);
  const del=async yes=>{page.once('dialog',d=>yes?d.accept():d.dismiss());await page.locator('#email-dialog .reply-kebab').click();await page.locator('#email-dialog [data-talk-delete]').click()};
  await page.locator('#email-dialog [data-talk-delete]').waitFor({state:'attached'});
  await del(false);assert.equal(posts.length,0);assert.equal(await page.locator('#email-dialog').evaluate(d=>d.open),true);
  await del(true);await page.waitForFunction(()=>!document.querySelector('[data-cal-talk="50"]')&&!document.querySelector('#email-dialog').open);
  assert.deepEqual(posts,[{event_id:50}]);assert.equal(await page.locator(today+' .cal-talk').count(),1);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ok')
}finally{await browser?.close();server.close()}
