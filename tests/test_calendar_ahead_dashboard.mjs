import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Days past what the calendars are read in (30 days ahead): the Calendar reads those on show from the calendars themselves. While it does
// it says Loading…, a calendar that couldn't be read is named with Try again, and once everything on show was read no line is left. Paging
// quickly asks for where it stops alone, offline keeps what it had, and a to-do's link opens the week with its event marked and in view.
// The clock is fixed on Thursday 31 December 2026; the calendars are read up to 30 January 2027. Made-up meetings only.
// CALENDAR_SHOT=<dir> also writes screenshots.
process.env.TZ='Europe/Brussels';
const dashboard=await dashboardPage(),SHOT=process.env.CALENDAR_SHOT;
const brand={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'};
const NOW=new Date('2026-12-31T10:00:00+01:00'),ENDS='2027-01-30',FAR='#calendar?view=week&date=2027-02-15',START='2027-02-20T10:30:00+01:00';
const meet=(id,account_id,title,day,from,to)=>({id,account_id,title,start:`${day}T${from}:00+01:00`,end:`${day}T${to}:00+01:00`,all_day:false,location:'',guests:0,url:''});
const added=meet(41,'home','Open day at the climbing hall','2027-02-20','10:30','12:00');
const live=[meet(2**52+11,'work','Quarterly review','2027-02-16','09:30','11:00'),meet(2**52+12,'work','Site visit','2027-02-18','13:00','15:00'),meet(2**52+13,'home','Swimming lesson','2027-02-17','17:00','18:00'),meet(2**52+14,'home','Swimming lesson','2027-02-24','17:00','18:00')];
const cards=[{id:'b'.repeat(16),title:'Send the revised quote',body:'Made-up card.',status:'pending',scope:'work',created_at:NOW.toISOString(),event_ids:[],due:'2026-12-31'}];
// mode: done, reading (never finishes), missed (the family calendar fails until asked again)
let asks=[],mode='done',read=new Set(),down=false;const errors=[];
const state=()=>({suggestions:cards,promises:[],connectors:[{id:'work',service:'calendar',status:'ok'},{id:'home',service:'calendar',status:'ok'}],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(brand[url.pathname]){res.setHeader('Content-Type',url.pathname.endsWith('.png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+brand[url.pathname],import.meta.url)));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/calendar'){if(down){req.socket.destroy();return}
  const q=url.searchParams,a=new Date(q.get('from')),b=new Date(q.get('to')),on=q.get('live')||'';asks.push({from:q.get('from'),to:q.get('to'),live:on});
  const past=b>new Date(ENDS+'T00:00:00+01:00');if(on==='again')mode='done';if(on&&past){if(mode==='reading')await new Promise(r=>setTimeout(r,400));else{read.add('work');if(mode==='done')read.add('home')}}
  const ahead=past?{done:read.size===2,reading:!!on&&mode==='reading',missed:on&&mode==='missed'?['Family']:[],read:[...read]}:null;
  res.end(JSON.stringify({meetings:[added,...live.filter(m=>read.has(m.account_id))].filter(m=>new Date(m.start)<b&&new Date(m.end)>a),calendars:[],starts:null,ends:ENDS,ahead}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
let browser;
const open=async(width,height,hash)=>{const mobile=width<600;asks=[];read=new Set();
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:'light'});
 await context.clock.setFixedTime(NOW);
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));await page.goto(base+hash);return {context,page}};
const go=(page,hash)=>page.evaluate(h=>{location.hash=h},hash);
const line=page=>page.evaluate(()=>document.querySelector('#calendar-view .cal-start')?.textContent||'');
const says=(page,text)=>page.waitForFunction(t=>(document.querySelector('#calendar-view .cal-start')?.textContent||'')===t,text,{timeout:15000});
const titles=page=>page.evaluate(()=>[...document.querySelectorAll('#calendar-view .cal-blk')].map(e=>(e.textContent.match(/[A-Z][a-z]+ [a-z ]+$/)||[''])[0]).sort());
const shot=async(page,name)=>{if(SHOT)await page.screenshot({path:`${SHOT}/${name}.png`})};
// Every read of this page is through, and nothing more is asked by itself; so many live asks came in
const idle=page=>page.waitForFunction(()=>!calReading&&!calLaterRun&&![...calWeeks.values()].some(w=>w.loading));
const lives=()=>asks.filter(a=>a.live).length;
const asked=async n=>{for(const by=Date.now()+15000;lives()<n;await new Promise(r=>setTimeout(r,20)))assert.ok(Date.now()<by,`${lives()} live asks, not ${n}`)};
const fits=page=>page.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]).then(([a,b])=>assert.ok(a<=b,`wider than the screen: ${a} > ${b}`));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [w,h] of [[1440,900],[390,844]]){const wide=w>600;
  // From a to-do: its week (a phone: its three days), the event marked and inside the pane, everything else of those days too
  mode='done';{const day=wide?'2027-02-20':'2027-02-19';const {context,page}=await open(w,h,`#calendar?view=week&date=2027-02-20&at=${encodeURIComponent(START)}`);
   await page.locator('.cal-blk.cal-lit').waitFor();assert.match(await page.locator('.cal-blk.cal-lit').textContent(),/Open day/);
   await page.waitForFunction(()=>{const e=document.querySelector('.cal-blk.cal-lit')?.getBoundingClientRect(),p=document.querySelector('.cal-tg-scroll').getBoundingClientRect();return e&&e.top>=p.top&&e.bottom<=p.bottom+1&&e.bottom<=innerHeight});
   await says(page,'');assert.equal(await page.locator('.cal-lit').count(),1);if(wide)assert.equal((await titles(page)).length,4,'the live events beside it '+day);await fits(page);await shot(page,`after-add-${w}`);
   await page.evaluate(()=>calGo(1));await page.waitForFunction(()=>!document.querySelector('.cal-lit'));await page.evaluate(()=>calGo(-1));await page.locator('.cal-blk').first().waitFor();assert.equal(await page.locator('.cal-lit').count(),0,'marked until the next step');await context.close()}
  // Being read: said, never "nothing planned"
  mode='reading';{const {context,page}=await open(w,h,FAR);await says(page,'Loading…');await asked(2);assert.equal(await line(page),'Loading…');await fits(page);await shot(page,`loading-${w}`);
   mode='done';await says(page,'');await context.close()}
  // One that couldn't be read is named, the other is there, and Try again reads it
  mode='missed';{const {context,page}=await open(w,h,FAR);await says(page,'Couldn’t read Family for these days. Try again');assert.ok((await titles(page)).length>=1);await fits(page);await shot(page,`missed-${w}`);
   const box=await page.evaluate(()=>{const l=document.querySelector('.cal-start'),g=document.querySelector('.cal-tg');return [l.getBoundingClientRect().bottom,g.getBoundingClientRect().top]});assert.ok(box[0]<=box[1],'the line sits above the grid');
   // A refresh reads it again without the line coming and going
   await page.evaluate(()=>{self.lines=new Set();new MutationObserver(()=>lines.add(document.querySelector('#calendar-view .cal-start')?.textContent)).observe(document.querySelector('#calendar-view'),{childList:true,subtree:true});return calendarView(true)});await asked(2);await idle(page);
   assert.deepEqual((await page.evaluate(()=>[...lines])).filter(l=>!l?.startsWith('Couldn’t read')),[]);
   await page.locator('[data-cal-ahead]').click();await says(page,'');assert.ok(asks.some(a=>a.live==='again'));await context.close()}}
 // The agenda of a far week: Nothing planned once it is known, the missed line at its first day before that
 mode='missed';{const {context,page}=await open(1440,900,'#calendar?view=agenda&date=2027-02-15');await page.locator('.cal-start',{hasText:'Couldn’t read Family'}).waitFor();assert.equal(await page.locator('.cal-start').count(),1);
  assert.equal(await page.locator('[data-day="2027-02-19"] .cal-none').textContent(),'Not read yet');await shot(page,'agenda-missed-1440');
  await page.locator('[data-cal-ahead]').click();await page.waitForFunction(()=>document.querySelector('[data-day="2027-02-19"] .cal-none')?.textContent==='Nothing planned');assert.equal(await page.locator('.cal-start').count(),0);await context.close()}
 // Quick steps ask live for the last week only; near weeks never do
 mode='done';{const {context,page}=await open(1440,900,'#calendar?view=week&date=2026-12-28');await page.locator('.cal-tg').waitFor();await idle(page);assert.equal(lives(),0,'days that are read ask nothing live');
  await page.evaluate(()=>{for(let i=0;i<12;i++)calGo(1)});await asked(1);await idle(page);const live=asks.filter(a=>a.live);
  assert.equal(live.length,1,JSON.stringify(live));assert.equal(live[0].from,new Date('2027-03-22T00:00:00+01:00').toISOString());await context.close()}
 // Offline: what was there stays, and it isn't called unread
 mode='done';{const {context,page}=await open(1440,900,FAR);await says(page,'');await page.locator('.cal-blk').nth(3).waitFor();const had=await titles(page);assert.equal(had.length,4);
  await idle(page);down=true;await page.evaluate(()=>calendarView(true));await idle(page);assert.deepEqual(await titles(page),had);assert.equal(await line(page),'');down=false;
  // A read that is under way again keeps what it had of a calendar not read yet, and drops what a read one no longer has
  read=new Set(['work']);mode='reading';const gone=live.shift(),n=lives();await page.evaluate(()=>calendarView(true));await asked(n+2);assert.equal((await titles(page)).length,3,JSON.stringify(await titles(page)));live.unshift(gone);await context.close()}
 assert.deepEqual(errors,[]);
 console.log('calendar ahead: a to-do’s week marks its event, far weeks read live, a failing calendar is named, quick steps ask once, offline keeps');
}finally{await browser?.close();server.close()}
