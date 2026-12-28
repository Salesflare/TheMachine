import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Calendar tab: the next seven days as an agenda (Overdue, Today, Tomorrow, then each day), with meetings from the
// calendar (and their card), cards due or coming back, handoff check-ins and promises with a date. A row opens its card's
// chat and back returns to the Calendar; a meeting without a card opens in its calendar. On a computer a Week grid is one
// click away and remembered. Viewing is read-only: no POST at all. Nothing is wider than the screen at 360, 390 and 900.
// CALENDAR_SHOT=<dir> also writes screenshots at 1440, 900, 390 and 360 in light and dark.
process.env.TZ='Europe/Brussels';  // the same days here as in the page, also on a CI runner in UTC
const dashboard=await dashboardPage();
const brand={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'};
// Use the same noon for both clocks so the standup at 00:00 is already over.
const NOW=new Date('2026-12-10T12:00:00+01:00');
const at=(days,h,m=0)=>{const d=new Date(NOW);d.setDate(d.getDate()+days);d.setHours(h,m,0,0);return d};
const day=n=>{const d=at(n,12);return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')};
const soon=at(0,18);
const iso=d=>d.toISOString(),now=iso(NOW);
const meetings=[
 {id:101,account_id:'cal',title:'Team standup',start:iso(at(0,0,0)),end:iso(at(0,0,1)),all_day:false,location:'',guests:6,url:'https://calendar.google.com/calendar/event?eid=standup'},
 {id:102,account_id:'cal',title:'Pilot review with Northwind',start:iso(soon),end:iso(new Date(soon.getTime()+45*6e4)),all_day:false,location:'Zoom',guests:3,url:'https://calendar.google.com/calendar/event?eid=pilot'},
 {id:103,account_id:'cal',title:'Quarterly planning',start:iso(at(1,14)),end:iso(at(1,15,30)),all_day:false,location:'Main Street 14',rooms:['Falcon Heavy Meeting Room'],guests:8,with:[{name:'Andrea',email:'andrea@client.example'},{name:'',email:'kim@client.example'}],url:'https://calendar.google.com/calendar/event?eid=planning',
  files:[{title:'Q4 plan',url:'https://docs.example/q4-plan'},{title:'Budget sheet',url:'https://docs.example/budget'}]},
 {id:104,account_id:'cal',title:'Team offsite',start:iso(at(3,0)),end:iso(at(5,0)),all_day:true,location:'Lakeside',guests:0,url:null},
 {id:105,account_id:'cal',title:'Intro call with Example Ltd',start:iso(at(4,11)),end:iso(at(4,11,30)),all_day:false,location:'',guests:1,url:'https://calendar.google.com/calendar/event?eid=intro'},
 {id:106,account_id:'cal',title:'Dentist',start:iso(at(6,8,30)),end:iso(at(6,8,30)),all_day:false,location:'',guests:0,url:null},  // no end time: ends when it starts
 // On a partner's calendar shared with the owner, and they aren't on it: marked as theirs, Friday evening to Sunday evening
 {id:107,account_id:'partner',title:'Weekend away',start:iso(at(2,19)),end:iso(at(4,19)),all_day:false,location:'',guests:0,people:[],shared:'Robin',url:'https://calendar.google.com/calendar/event?eid=away'},
 {id:108,account_id:'cal',title:'Pram from Evelien (cash)',start:iso(at(5,10)),end:iso(at(5,10,30)),all_day:false,location:'Harbour St 2',guests:0,people:[],url:null},
 // All day on its own date (day, until), even when its start and end are midnight somewhere else (here 15:00 the day before)
 {id:109,account_id:'cal',title:'Birthday party',start:iso(at(5,15)),end:iso(at(6,15)),all_day:true,day:day(6),until:day(7),location:'',guests:0,people:[],url:null}];
const card=(id,title,status,extra={})=>({id:id.repeat(16).slice(0,16),title,body:'Made-up card for the Calendar test.',status,scope:'work',created_at:now,event_ids:[],...extra});
const cards=[
 card('a','Prep notes for the pilot review','prepared',{event_ids:'[102]',due:day(0)}),  // as /api/status sends it: JSON text
 card('b','Send the revised quote to Northwind','pending',{due:day(0),awaiting:JSON.stringify({delegated:true,name:'Pat Quinn'})}),
 card('c','Follow up on the unpaid invoice','snoozed',{snoozed_until:iso(at(1,9))}),
 card('d','Venue booking for the offsite','snoozed',{snoozed_until:iso(at(2,9)),handoff_wait:{name:'Robin'}}),
 card('e','Renew the shop domain','pending',{due:day(-1)}),
 card('f','Already done and due today','completed',{due:day(0)}),
 card('9','Due next month','pending',{due:day(40)}),
 card('8','Pack for the weekend','pending',{event_ids:'[107]'}),  // a card can't be a shared calendar's meeting
 // Look done: answered in the conversation itself, or its run found it done. Not due on any day, also not today or later
 card('7','Answered in the chat already','prepared',{due:day(1),handled_hint:JSON.stringify({reason:'Answered in Slack',event_ids:[1],at:now})}),
 card('6','Its run found it done','prepared',{due:day(0),outcome:JSON.stringify({state:'already_done'})}),
 card('5','Answered before its date passed','pending',{due:day(-1),handled_hint:JSON.stringify({reason:'Answered in Gmail',event_ids:[2],at:now})})];
const promises=[
 {id:1,direction:'mine',who:'Alex Morgan',what:'Send the Q3 deck',due:day(4),state:'open',made_at:now,check_at:now},
 {id:2,direction:'theirs',who:'Sam Lee',what:'send the signed contract',due:day(2),state:'open',made_at:now,check_at:now},
 {id:4,direction:'theirs',who:'alex morgan',what:'Send the  Q3 deck',due:day(4),state:'open',made_at:now,check_at:now},  // the same plan, seen from both sides
 {id:5,direction:'mine',who:'Evelien Smit',what:'pick up the pram after swimming',due:day(5),state:'open',made_at:now,check_at:now},  // the same thing as that day's meeting
 {id:3,direction:'theirs',who:'Kim',what:'On a card already',due:day(0),state:'card',made_at:now,check_at:now}];
let calls=[],calendarAsks=[],calendarBusy=0,calendarMostAtOnce=0,calendarDown=false,failFrom=null,empty=false,clock12=false;
const state=()=>({...(clock12?{locale:{date_locale:'en-US',hour12:true}}:{}),suggestions:empty?[]:cards,promises:empty?[]:promises,connectors:[{id:'cal',email:'owner@example.com',service:'calendar',status:'ok'}],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(brand[url.pathname]){res.setHeader('Content-Type',url.pathname.endsWith('.png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+brand[url.pathname],import.meta.url)));return}
 if(req.method!=='GET'&&!body.includes('"todo_ready"'))calls.push(url.pathname+' '+body);  // todo_ready only reads ahead
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/calendar'){calendarMostAtOnce=Math.max(calendarMostAtOnce,++calendarBusy);await new Promise(r=>setTimeout(r,150));calendarBusy--;calendarAsks.push(Object.fromEntries(url.searchParams));if(calendarDown||failFrom&&new Date(url.searchParams.get('from'))>=failFrom){res.statusCode=500;res.end('{"error":"down"}');return}res.end(JSON.stringify({meetings:empty?[]:meetings}));return}
 if(url.pathname==='/api/promise'){const p=promises.find(p=>String(p.id)===url.searchParams.get('id'));res.end(JSON.stringify({...p,links:[],history:[]}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,items:[]}:{}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
const open=async(width,height,scheme='dark')=>{const mobile=width<600;
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-GB',timezoneId:'Europe/Brussels',colorScheme:scheme});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();await context.clock.setFixedTime(NOW);page.on('pageerror',e=>errors.push(width+': '+e.message));
 await page.goto(base);await page.locator('#task-'+cards[1].id).waitFor();return {context,page}};
const showCal=async page=>{await page.evaluate(()=>showTab('calendar'));await page.locator('#calendar-view .cal-item,#calendar-view .cal-chip').first().waitFor();await page.waitForFunction(()=>calMeetings!==null&&![...calWeeks.values()].some(w=>w.loading))};
const blocks=page=>page.locator('#calendar-view .cal-block').evaluateAll(b=>b.map(x=>({day:x.querySelector('.cal-day span').textContent,rows:[...x.querySelectorAll('.cal-item')].map(r=>r.querySelector('.cal-time').textContent+' | '+r.querySelector('.cal-title').textContent+' | '+(r.querySelector('.cal-sub')?.textContent||''))})));
const fits=(page,where)=>page.evaluate(()=>({page:document.documentElement.scrollWidth,vw:innerWidth,wide:[...document.querySelectorAll('#calendar-view *')].filter(e=>{
 // A long label inside an ellipsis chip has a wider inline box, but its excess text is not painted. Measure
 // the visible right edge after ancestor clipping; document width still catches real horizontal overflow.
 let right=e.getBoundingClientRect().right;
 for(let p=e.parentElement;p&&right>innerWidth+.5;p=p.parentElement)if(['hidden','clip','auto','scroll'].includes(getComputedStyle(p).overflowX))right=Math.min(right,p.getBoundingClientRect().right);
 return right>innerWidth+.5;
}).map(e=>e.className).slice(0,3)})).then(s=>{assert.ok(s.page<=s.vw&&!s.wide.length,`${where}: wider than the screen ${JSON.stringify(s)}`)});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // The menu's count with the Calendar never opened: no number until its meetings are in (the to-dos alone would say 1),
 // then today's; a meeting added since counts too, read again once the week is 15 minutes old and not before
 {const {context,page}=await open(1440,900),count=()=>page.locator('#badge-calendar').textContent(),saw=n=>page.waitForFunction(n=>document.querySelector('#badge-calendar').textContent===n,n);
  await page.waitForFunction(()=>typeof calBadge==='function');
  assert.equal(await page.evaluate(()=>{const had=calMeetings,b=$('#badge-calendar'),was=b.textContent;calMeetings=null;b.textContent='';calBadge();const now=b.textContent;calMeetings=had;b.textContent=was;return now}),'');
  await saw('3');assert.equal(await page.locator('#calendar').isHidden(),true);
  meetings.push({id:190,account_id:'cal',title:'Added later',start:iso(at(0,16)),end:iso(at(0,17)),all_day:false,location:'',guests:0,people:[],url:null});
  const asked=calendarAsks.length;await page.evaluate(()=>calCount());assert.equal(await count(),'3');assert.equal(calendarAsks.length,asked);
  await page.evaluate(()=>{for(const w of calWeeks.values())w.at-=16*6e4;calCount()});await saw('4');assert.equal(calendarAsks.length,asked+1,'this week, once');
  meetings.pop();calendarAsks=[];calendarMostAtOnce=0;await context.close()}
 {const {context,page}=await open(1440,900);
  // A sidebar row under To-dos (the Inbox, behind its flag, is hidden)
  const rows=await page.locator('nav button[data-tab]:not([hidden])').evaluateAll(b=>b.map(x=>x.dataset.tab));assert.equal(rows[1],'calendar');
  await page.locator('nav [data-tab="calendar"]').click();await showCal(page);
  assert.equal(await page.locator('#page-head .page-title').textContent(),'Calendar');
  assert.match(await page.locator('#page-head .cal-range').textContent(),/^\w{3} \d{1,2} – (\w{3} )?\d{1,2}, \d{4}$/,'US English: Oct 19 – 25, 2026');
  // Both ends of the agenda: the same quiet line, the same words
  const ends=await page.evaluate(()=>{const box=document.createElement('div');box.innerHTML=`<div class="cal-more" data-cal-more="down"><button type="button" class="quiet">Show later days</button></div>`;
   $('#calendar-view').append(box);const st=e=>{const b=getComputedStyle(e),p=getComputedStyle(e.parentElement);return [e.textContent.split(' ')[0],b.fontSize,b.fontWeight,b.color,b.paddingLeft,b.borderTopWidth,b.backgroundColor,p.justifyContent]};
   const out=[st($('#calendar-view [data-cal-more="up"] button')),st(box.querySelector('button'))];box.remove();return out});
  assert.deepEqual(ends[0],ends[1]);assert.equal(ends[0][0],'Show');
  // Every row's title starts with a capital, also a promise's (its text is a clause: "send the pilot recap")
  assert.deepEqual(await page.locator('.cal-title [translate="no"]').evaluateAll(e=>e.map(x=>x.textContent).filter(s=>s&&s[0]!==s[0].toUpperCase())),[]);
  // Meetings come by calendar week, Monday midnight to Monday midnight with time zones: the weeks on show (this week and
  // the next) in one ask, then the week before and the week after, one at a time. Never a burst (2026-11-10: 43 at once).
  const monday=n=>{const d=at(0,0);d.setDate(d.getDate()-(d.getDay()+6)%7+7*n);return d.getTime()};
  await page.waitForFunction(()=>!calLaterRun&&![...calWeeks.values()].some(w=>w.loading));
  for(const ask of calendarAsks){const a=new Date(ask.from),b=new Date(ask.to);assert.equal(a.getHours()+a.getMinutes()+b.getHours()+b.getMinutes(),0);assert.equal(a.getDay(),1);assert.equal(b.getDay(),1)}
  const spans=calendarAsks.map(a=>[(new Date(a.from).getTime()-monday(0))/6048e5,(new Date(a.to).getTime()-monday(0))/6048e5].map(Math.round));
  // (opened twice here: the nav click and showTab, each asking again for the weeks on show, never for the neighbors)
  assert.deepEqual(spans.filter(x=>x+''!=='0,2'),[[-1,0],[2,3]],'one ask for the weeks on show, then each neighbor: '+JSON.stringify(spans));
  assert.ok(spans[0]+''==='0,2'&&spans.length<=4,JSON.stringify(spans));
  assert.ok(calendarMostAtOnce<=2,'the weeks on show and at most one behind them: '+calendarMostAtOnce);
  // An agenda scrolled 20 weeks on, opened again a minute later: the weeks on show in one ask, the stale ones behind
  // them one at a time (before: one ask per week, all at once)
  calendarAsks=[];calendarMostAtOnce=0;
  await page.evaluate(async()=>{const now=calMonday(new Date());calTo=calAdd(now,7*21);for(let i=0;i<21;i++){const w=calWeeks.get(localDay(calAdd(now,7*i)));calWeeks.set(localDay(calAdd(now,7*i)),{meetings:w?.meetings||[],failed:false,at:0})}
   await calendarView(true)});
  assert.equal(calendarAsks.length,1,'the agenda shows after one ask: '+calendarAsks.length);
  await page.waitForFunction(()=>!calLaterRun&&![...calWeeks.values()].some(w=>w.loading));
  assert.equal(calendarMostAtOnce,1,'never more than one ask at a time');assert.ok(calendarAsks.length>=20&&calendarAsks.slice(1).every(a=>new Date(a.to)-new Date(a.from)<=8*864e5),'the rest one week each');
  await page.evaluate(()=>{calFrom=calDay(0);calTo=calDay(7)});
  const b=(await blocks(page)).slice(0,8),names=b.map(x=>x.day);
  assert.deepEqual(names.slice(0,3),['Overdue','Today','Tomorrow']);assert.equal(names.length,8);
  assert.deepEqual(b[0].rows,[await page.evaluate(d=>calShort(d),day(-1))+' | Renew the shop domain | ']);assert.match(b[0].rows[0],/^\w{3} \d{1,2} \|/);
  const today=b[1].rows.join('\n');
  // The prepped meeting carries its card, which is not listed again as due; done cards and promises on a card stay out
  assert.match(today,/Pilot review with Northwind \| Prep ready · 18:00 to 18:45 · Zoom · 3 guests/);assert.ok(!today.includes('Prep notes'),'its card is the meeting');
  assert.match(today,/Due \| Send the revised quote to Northwind \| Waiting on Pat Quinn$/m);assert.ok(!today.includes('Already done')&&!today.includes('On a card already'));
  assert.ok(b[1].rows[0].startsWith('Due'),'dates without a time come first');
  const tomorrow=b[2].rows.join('\n');assert.match(tomorrow,/09:00 \| Follow up on the unpaid invoice \| Comes back/);assert.match(tomorrow,/14:00 \| Quarterly planning \| 14:00 to 15:30 · Main Street 14 · Falcon Heavy Meeting Room · 8 guests/);
  assert.ok(tomorrow.indexOf('09:00')<tomorrow.indexOf('14:00'),'by time');
  assert.match(b[3].rows.join('\n'),/09:00 \| Check in with Robin \| If no answer · Venue booking for the offsite/);
  assert.match(b[3].rows.join('\n'),/Due \| Send the signed contract \| Sam Lee promised/);
  assert.match(b[4].rows.join('\n'),/All day \| Team offsite/);assert.match(b[5].rows.join('\n'),/All day \| Team offsite/);assert.ok(!b[6].rows.join().includes('Team offsite'),'an all-day end is exclusive');
  assert.match(b[7].rows.join('\n'),/All day \| Birthday party/);assert.ok(!b[6].rows.join().includes('Birthday party'),'on its own date only');
  assert.match(b[5].rows.join('\n'),/Due \| Send the Q3 deck \| With Alex Morgan/);assert.equal(b[5].rows.filter(r=>/Q3 deck/i.test(r)).length,1,'one row per promise');
  // Someone else's trip on a shared calendar: on each day it covers, All day with its dates, marked with their name
  for(const k of [3,4,5]){const r=b[k].rows.find(r=>r.includes('Weekend away'));assert.ok(r,'day '+k);assert.match(r,/^All day \| Robin’s Weekend away \| \w{3} \d{1,2} to \w{3} \d{1,2}$/)}
  assert.ok(!b[6].rows.join().includes('Weekend away'));assert.ok(await page.locator('.cal-item.k-theirs',{hasText:'Weekend away'}).count());
  assert.ok(!b.flatMap(x=>x.rows).some(r=>r.includes('Pack for the weekend')&&!r.startsWith('Due'))&&!(await page.locator('a.cal-item[href="#chat='+cards[7].id+'"]',{hasText:'Weekend away'}).count()),'no card on a shared meeting');
  // A promise about a meeting that day with the same person rides on the meeting: one row, at its time
  assert.deepEqual(b[6].rows.filter(r=>/pram/i.test(r)),['10:00 | Pram from Evelien (cash) | 10:00 to 10:30 · Harbour St 2']);
  assert.equal(await page.locator('.cal-item',{hasText:'Pram from Evelien'}).locator('.cal-said').textContent(),'Promised to Evelien Smit: pick up the pram after swimming');
  assert.equal(await page.locator('.cal-item',{hasText:'Dentist'}).locator('.cal-sub').count(),0);assert.match(b[7].rows.join('\n'),/^08:30 \| Dentist \| $/m,'no end time: only the start');
  assert.ok(!b.some(x=>x.rows.join().includes('Due next month')));
  for(const done of ['Answered in the chat already','Its run found it done','Answered before its date passed'])assert.ok(!b.some(x=>x.rows.join().includes(done)),done+': looks done, so not due');
  // No event line starts with "You"
  assert.ok(!b.flatMap(x=>x.rows).some(r=>r.split(' | ').some(p=>/^You\b/.test(p))));
  // The meeting's card chip; the standup at 00:00 is over by noon and steps back; a meeting without a card opens its details in
  // the app, with its own calendar one link away (never a new tab or window by itself)
  // A meeting with a to-do: the row opens the meeting (its details link the to-do), the pill opens the to-do
  const prepRow=page.locator('#calendar-view a.cal-item',{hasText:'Pilot review'});
  assert.equal(await prepRow.getAttribute('href'),null);assert.equal(await prepRow.getAttribute('data-cal-view'),'102');
  assert.equal(await prepRow.locator('.cal-todo').textContent(),'Prep ready');assert.equal(await prepRow.locator('.cal-todo').getAttribute('data-cal-todo'),cards[0].id);
  await prepRow.locator('.cal-title').click();await page.locator('#cal-view[open]').waitFor();
  assert.equal(await page.locator('#cal-v-title').textContent(),'Pilot review with Northwind');assert.equal(await page.locator('#cal-v-rows [data-cal-todo]').getAttribute('data-cal-todo'),cards[0].id);
  await page.keyboard.press('Escape');await page.locator('#cal-view').waitFor({state:'hidden'});
  await prepRow.locator('.cal-todo').click();await page.waitForFunction(id=>location.hash==='#chat='+id&&!document.querySelector('#inbox').hidden,cards[0].id);
  await page.goBack();await page.waitForFunction(()=>!document.querySelector('#calendar').hidden);await showCal(page);
  // The same in the Week grid: the block opens the meeting
  assert.equal(await page.evaluate(()=>calBlock({it:calItems(calDay(0),calDay(1)).items.find(i=>i.m?.id===102),s:0,e:45,ve:45,col:0,n:1,ind:0}).includes('data-cal-view="102"')),true);
  // Preparing only while a run is on it; a stuck, stopped or handed-back run is the owner's To-do; not started yet,
  // snoozed or waiting steps back; a briefing to read is its prep
  assert.deepEqual(await page.evaluate(()=>[{status:'accepted'},{status:'accepted',preparation_status:'running'},{status:'instructions',preparation_status:'working'},
   {status:'accepted',preparation_status:'blocked'},{status:'instructions',preparation_status:'cancelled'},{status:'accepted',preparation_status:'handed'},
   {status:'accepted',early:true,preparation_status:'queued'},{status:'prepared'},{status:'pending',briefing:{}},{status:'pending'},{status:'snoozed'},{status:'prepared',outcome:'{"state":"waiting"}'}]
   .map(s=>calCard({id:'x',title:'x',...s}).join(' '))),
   ['Preparing lavender','Preparing lavender','Preparing lavender','To-do amber','To-do amber','To-do amber','To-do muted','Prep ready mint','Prep ready mint','To-do amber','To-do muted','To-do muted']);
  assert.ok(await page.locator('.cal-item.past .cal-title',{hasText:'Team standup'}).count());
  const ext=page.locator('#calendar-view a.cal-item',{hasText:'Quarterly planning'});assert.equal(await ext.getAttribute('target'),null);assert.equal(await ext.getAttribute('href'),null);
  assert.equal(await ext.getAttribute('data-cal-view'),'103');
  const pages=context.pages().length;await ext.click();const view=page.locator('#cal-view');await view.waitFor();
  assert.equal(await page.locator('#cal-v-title').textContent(),'Quarterly planning');
  const vrows=await page.locator('#cal-v-rows div').evaluateAll(els=>els.map(e=>e.querySelector('dt').textContent+': '+e.querySelector('dd').textContent));
  // A booked room is where it is, after the location, never a person under With
  assert.ok(vrows.includes('Where: Main Street 14 · Falcon Heavy Meeting Room'),vrows.join(' / '));assert.ok(!vrows.some(r=>r.startsWith('With:')&&r.includes('Falcon')),vrows.join(' / '));assert.ok(!vrows.some(r=>r==='With: 8 guests'),vrows.join(' / '));
  assert.ok(vrows.includes('Files: Q4 planBudget sheet'),vrows.join(' / '));
  const who=await page.locator('#cal-v-rows .cal-v-who').evaluateAll(n=>n.map(e=>[e.textContent,e.title]));
  assert.deepEqual(who,[['Andrea andrea@client.example','andrea@client.example'],['kim@client.example','kim@client.example'],['and 6 more','']]);
  // A meeting link reads as its service in the row, never a raw address; the meeting's details open it
  assert.deepEqual(await page.evaluate(()=>[...['https://us02web.zoom.us/j/123?pwd=x','https://meet.google.com/abc-defg-hij','Room 4, https://teams.microsoft.com/l/meetup-join/x','https://meet.example/abc-defg-hij','Main Street 14'].map(l=>calPlace(l).text),
   calParts({kind:'meeting',m:{title:'Sync',start:'2026-11-13T12:30:00Z',end:'2026-11-13T13:00:00Z',location:'https://meet.example/abc-defg-hij',guests:1}}).sub.replace(/^.* to \S+ · /,'')]),
   ['Zoom','Google Meet','Room 4 · Teams','Video call','Main Street 14','Video call · 1 guest']);
  const link=await page.evaluate(()=>{const v=$('#cal-view');v.close();calView({id:'v1',title:'Sync',start:'2026-11-13T12:30:00Z',end:'2026-11-13T13:00:00Z',location:'https://meet.google.com/abc-defg-hij'});
   const a=document.querySelector('#cal-v-rows a.cal-v-link'),out=a&&[a.closest('dd').textContent,a.href,a.target,a.rel];v.close();return out});
  assert.deepEqual(link,['Google Meet','https://meet.google.com/abc-defg-hij','_blank','noopener noreferrer']);
  // The invite's files: one titled link a line under Files, the title as text; a link that isn't http(s) goes nowhere
  const files=await page.evaluate(()=>{const v=$('#cal-view');v.close();calView({id:'v2',title:'Sync',start:'2026-11-13T12:30:00Z',end:'2026-11-13T13:00:00Z',
    files:[{title:'Plan <b>v2</b>',url:'https://docs.example/plan'},{title:'Odd',url:'javascript:alert(1)'}]});
   const d=[...document.querySelectorAll('#cal-v-rows div')].find(x=>x.querySelector('dt').textContent==='Files')?.querySelector('dd'),
    out=d&&[...d.querySelectorAll('a')].map(a=>[a.textContent,a.getAttribute('href'),a.target,a.rel,a.children.length]);v.close();return out});
  assert.deepEqual(files,[['Plan <b>v2</b>','https://docs.example/plan','_blank','noopener noreferrer',0],['Odd','#','_blank','noopener noreferrer',0]]);
  await page.locator('#calendar-view [data-cal-view="103"]').click();await view.waitFor();
  if(process.env.CALENDAR_SHOT){await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-1440-detail.png`});await page.emulateMedia({colorScheme:'light'});await page.waitForTimeout(300);
   await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-1440-light-detail.png`});await page.emulateMedia({colorScheme:'dark'})}
  assert.ok(vrows.some(r=>/^When: \w+, /.test(r)),vrows.join(' / '));
  const gopen=page.locator('#cal-v-open');assert.equal(await gopen.textContent(),'Open in Google Calendar ↗');assert.equal(await gopen.getAttribute('target'),'_blank');
  assert.match(await gopen.getAttribute('href'),/^https:\/\/calendar\.google\.com\//);assert.equal(context.pages().length,pages,'looking opens nothing');
  await page.locator('#cal-view .send-act [data-cal-close]').click();await view.waitFor({state:'hidden'});
  // No card and no link: its details, without the link
  await page.locator('#calendar-view a.cal-item[data-cal-view]',{hasText:'Dentist'}).click();await view.waitFor();assert.equal(await gopen.isHidden(),true);
  await page.keyboard.press('Escape');await view.waitFor({state:'hidden'});
  assert.equal(await page.locator('#badge-calendar').textContent(),String(b[1].rows.length));
  // A row opens the card's chat; back returns to the Calendar
  await page.locator('#calendar-view a.cal-item',{hasText:'Send the revised quote'}).click();
  await page.waitForFunction(id=>location.hash==='#chat='+id&&!document.querySelector('#inbox').hidden,cards[1].id);
  await page.goBack();await page.waitForFunction(()=>!document.querySelector('#calendar').hidden);
  // A promise opens its own page, never Suggestions
  await page.locator('#calendar-view a.cal-item',{hasText:'Send the Q3 deck'}).click();await page.waitForFunction(()=>/^#promise\/\d+$/.test(location.hash)&&!document.querySelector('#people').hidden&&document.querySelector('#inbox').hidden);
  await page.goBack();await page.waitForFunction(()=>!document.querySelector('#calendar').hidden&&document.querySelector('#people').hidden);
  // The Week grid: the calendar week, Monday to Sunday, today marked; remembered after a reload; Agenda again
  await page.evaluate(()=>showTab('calendar'));await page.locator('[data-cal-go="0"]').click();await page.locator('[data-cal-mode="week"]').click();  // Week opens on the week in view
  assert.equal(await page.locator('.cal-tg .cal-tg-day').count(),7);assert.match(await page.locator('.cal-tg-day.today').textContent(),/^Today\d+$/);
  assert.match(await page.locator('.cal-tg-day').first().textContent(),/^(Mon|Today)\d+$/);
  const wd=(NOW.getDay()+6)%7;assert.equal(await page.locator('.cal-tg-strip .cal-chip',{hasText:'Team offsite'}).count(),[3,4].filter(n=>wd+n<=6).length);
  assert.equal(await page.locator('#calendar-view .cal-block .cal-day span').first().textContent(),'Overdue');
  const w=await page.locator('main').evaluate(m=>m.getBoundingClientRect().width);assert.ok(w>1000,'the week gets a wider main area '+w);await fits(page,'week 1440');
  if(process.env.CALENDAR_SHOT){for(const scheme of ['dark','light']){await page.emulateMedia({colorScheme:scheme});await page.waitForTimeout(500);await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-1440-${scheme}-week.png`,fullPage:true})}await page.emulateMedia({colorScheme:'dark'})}
  await page.reload();await page.waitForFunction(()=>!document.querySelector('#calendar').hidden);await showCal(page);assert.equal(await page.locator('.cal-tg').count(),1,'Week is remembered');
  await page.locator('[data-cal-mode="agenda"]').click();assert.equal(await page.locator('.cal-tg').count(),0);
  if(process.env.CALENDAR_SHOT)for(const scheme of ['dark','light']){await page.emulateMedia({colorScheme:scheme});await page.waitForTimeout(500);await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-1440-${scheme}.png`,fullPage:true})}
  // The link: #calendar opens it
  await page.evaluate(()=>showTab('inbox'));await page.evaluate(()=>{location.hash='#calendar'});await page.waitForFunction(()=>!document.querySelector('#calendar').hidden);
  await context.close()}
 // Below 1024px: the row in the drawer, the agenda by default, and it fits
 for(const [width,height] of [[900,1000],[390,844],[360,780]]){for(const scheme of ['dark','light']){const {context,page}=await open(width,height,scheme);
  await page.evaluate(()=>drawerOpen());const row=page.locator('nav [data-tab="calendar"]');await row.waitFor({state:'visible'});await page.waitForFunction(()=>!document.querySelector('#app-side').getAnimations().length);
  if(process.env.CALENDAR_SHOT&&width<900)await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-${width}-${scheme}-drawer.png`});
  await row.click();await showCal(page);assert.equal(await page.evaluate(()=>document.documentElement.dataset.drawer||''),'','picking it closes the drawer');
  assert.equal(await page.locator('.cal-mode [aria-pressed="true"]').textContent(),'Agenda','the agenda by default at '+width);
  assert.equal(await page.locator('.cal-tg').count(),0);await fits(page,'agenda '+width);
  // A phone's header: two short rows (Calendar and the view; ‹ › the range and Today), Earlier days a quiet line
  if(width<600){const h=await page.evaluate(()=>{const r=s=>document.querySelector(s).getBoundingClientRect(),mid=x=>x.top+x.height/2,t=r('#page-head .page-title'),m=r('.cal-mode'),g=r('.cal-range'),d=r('.cal-today'),p=r('.cal-step'),up=document.querySelector('[data-cal-more="up"] button');
    return {title:Math.abs(mid(t)-mid(m)),nav:Math.max(Math.abs(mid(g)-mid(d)),Math.abs(mid(g)-mid(p))),head:document.querySelector('#page-head').offsetHeight,up:up&&[getComputedStyle(up).backgroundColor,up.getBoundingClientRect().height]}});
   assert.ok(h.title<4&&h.nav<4&&h.head<=110,'a compact two-row header '+JSON.stringify(h));if(h.up)assert.ok(h.up[0]==='rgba(0, 0, 0, 0)'&&h.up[1]<=30,'Earlier days is a quiet line '+JSON.stringify(h))}
  if(width<=390){const t=await page.locator('.cal-item .cal-title').first().evaluate(e=>getComputedStyle(e).textOverflow);assert.equal(t,'ellipsis')}
  // On a phone the meeting's card says so in its line
  if(width<=560)assert.match(await page.locator('a.cal-item',{hasText:'Pilot review'}).locator('.cal-sub').textContent(),/^Prep ready · /);
  if(process.env.CALENDAR_SHOT){await page.waitForTimeout(400);await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-${width}-${scheme}.png`,fullPage:true})}
  // A phone: the meeting's room is in Where, which wraps and fits
  if(width===390){await page.locator('#calendar-view [data-cal-view="103"]').click();await page.locator('#cal-view').waitFor();
   await page.waitForFunction(()=>!document.querySelector('#cal-view').getAnimations().length);  // slid in, as a pushed screen does
   const w=await page.evaluate(()=>{const d=[...document.querySelectorAll('#cal-v-rows div')].find(x=>x.querySelector('dt').textContent==='Where').querySelector('dd'),r=d.getBoundingClientRect();return {text:d.textContent,right:r.right}});
   assert.equal(w.text,'Main Street 14 · Falcon Heavy Meeting Room');assert.ok(w.right<=width,'Where fits '+JSON.stringify(w));
   if(process.env.CALENDAR_SHOT)await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-${width}-${scheme}-detail.png`});await page.keyboard.press('Escape');
   // A tap on the meeting with a to-do opens the meeting, its to-do one tap away under To-do
   await page.locator('#cal-view').waitFor({state:'hidden'});await page.locator('#calendar-view a.cal-item',{hasText:'Pilot review'}).click();await page.locator('#cal-view[open]').waitFor();
   await page.waitForFunction(()=>!document.querySelector('#cal-view').getAnimations().length);
   assert.equal(await page.locator('#cal-v-title').textContent(),'Pilot review with Northwind');assert.equal(await page.locator('#cal-v-rows [data-cal-todo]').getAttribute('data-cal-todo'),cards[0].id);
   if(process.env.CALENDAR_SHOT)await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-${width}-${scheme}-prep-detail.png`});await page.keyboard.press('Escape')}
  await context.close()}}
 // A 12-hour clock: the widest time ("12:00 AM") fits its column on a phone and a computer, never clipped
 clock12=true;
 for(const width of [1280,390,360]){const {context,page}=await open(width,844,'light');await showCal(page);
  const clipped=await page.locator('#calendar-view .cal-time').evaluateAll(t=>t.filter(e=>e.scrollWidth>e.clientWidth+0.5).map(e=>e.textContent));
  assert.ok(await page.locator('#calendar-view .cal-time',{hasText:/AM|PM/}).count(),'12-hour times at '+width);
  assert.deepEqual(clipped,[],'no clipped times at '+width);await fits(page,'agenda en-US '+width);await context.close()}
 clock12=false;
 // A phone's month: each weekday's name over the middle of its days
 {const {context,page}=await open(390,844);await showCal(page);await page.evaluate(()=>calSetMode('month'));await page.locator('.cal-mg.dots').waitFor();
  const off=await page.evaluate(()=>{const mid=e=>{const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();return b.left+b.width/2},days=[...document.querySelectorAll('.cal-mday b')];
   return [...document.querySelectorAll('.cal-mg-head span')].map((e,i)=>Math.abs(mid(e)-mid(days[i])))});
  assert.ok(off.length===7&&Math.max(...off)<=1,'weekday names over their days: '+off);
  // New event: the dates in one column, the times in the other
  assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.cal-f-row input')].map(i=>i.id)),['cal-f-date','cal-f-start','cal-f-until','cal-f-end']);
  await context.close()}
 // Meetings that can't load: the cards stay, with one quiet line; a week with nothing: the clear state
 {calendarDown=true;const {context,page}=await open(390,844);await page.evaluate(()=>showTab('calendar'));await page.locator('.cal-note').waitFor();
  assert.equal(await page.locator('.cal-note').textContent(),'Meetings couldn’t load. To-dos and promises are here. Try again');
  assert.ok(await page.evaluate(()=>{const n=document.querySelector('.cal-note').getBoundingClientRect().bottom;return [...document.querySelectorAll('.cal-block')].filter(b=>b.classList.contains('late')||b.dataset.day>=localDay(new Date())).every(b=>b.getBoundingClientRect().top>=n)}),'it stands above Overdue and Today');
  calendarDown=false;await page.locator('[data-cal-again]').click();await page.waitForFunction(()=>!document.querySelector('.cal-note'));
  await page.evaluate(()=>calWeeks.clear());
assert.ok(await page.locator('.cal-item',{hasText:'Send the revised quote'}).count());
  calendarDown=false;empty=true;await page.evaluate(()=>{calMeetings=null;return refresh()});await page.evaluate(()=>{calWeeks.clear();return calAgain()});await page.locator('.cal-clear').waitFor();
  assert.match(await page.locator('.cal-clear').textContent(),/A clear week/);
  if(process.env.CALENDAR_SHOT)await page.screenshot({path:`${process.env.CALENDAR_SHOT}/calendar-390-dark-empty.png`});
  empty=false;await context.close()}
 // Read-only: viewing, switching views and opening rows sent nothing but the chat's own read
  assert.deepEqual(calls.filter(c=>!c.includes('"card_chat"')&&!c.includes('"client_error"')&&!c.includes('"talk_status"')),[]);  // the error report of the 500 above is not a change; talk_status only reads whether Talk live can start
 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({calendar_requests:calendarAsks.length,posts:calls.length,page_errors:errors}));
}finally{await browser?.close();server.close()}
