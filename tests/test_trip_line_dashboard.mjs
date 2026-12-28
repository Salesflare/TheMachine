import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {NOW,TRIPS,base} from './head-states.mjs';
const {chromium}=await import('./browser.mjs');

// A trip ahead over the to-dos (dashboard/todos-trips.js, state.trips from trip_notes.ahead): what the line says day by day,
// that it opens the trip, that × takes it away on the Machine and brings it back when that fails, and that three trips and
// a very long name stay in bounds. And a day without school (state.school, machine/app/school_days.py): its line beside the trips', which opens its mail.
// SHOTS=<dir> writes screenshots at 390 and 1440, light and dark. Made-up trips only.
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage(),SHOTS=process.env.SHOTS,LANGS=(process.env.LANGS||'en').split(',');
const ASSET={'/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'};
const SCHOOL=[{id:'school:5-0:2026-10-30',area:'personal',event_id:5,title:'No school on Friday',says:'School closed',when:'Fri, Oct 30',who:null,start:'2026-10-30',end:'2026-10-30'},
 {id:'school:6-0:2026-11-03',area:'personal',event_id:6,title:'Farm trip',says:'Trip to Willow Farm',when:'Tue, Nov 3 08:45',who:'class 3B',start:'2026-11-03',end:'2026-11-03'}];
let school=[],trips=TRIPS,fails=false,language='en';const posts=[],errors=[];
const status=()=>({...base(),trips,locale:{locale:language,language,language_set:true,clock:'24',hour12:false,date_locale:language==='en'?'en-US':language,languages:{},saveable:true}});
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname,send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard);
 if(req.method==='POST'){let s='';for await(const c of req)s+=c;const p=JSON.parse(s||'{}');if(p.action!=='trip_line_hide')return send('application/json','{}');posts.push(p);
  if(fails){res.statusCode=400;return send('application/json','{"error":"Not now"}')}trips=trips.filter(x=>x.id!==p.args.id);return send('application/json',JSON.stringify({trips,school}))}
 if(path==='/api/status')return send('application/json',JSON.stringify(status()));
 if(ASSET[path])return send('font/woff2',await readFile(new URL(ASSET[path],ROOT)));
 const lang=path.match(/^\/i18n\/([\w-]+)\.json$/)?.[1];if(lang)return send('application/json',await readFile(new URL(`i18n/${lang}.json`,ROOT)));
 send('application/json','{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port+'/';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const T=TRIPS[0],says=page=>page.locator('.trip-line').evaluateAll(l=>l.map(x=>x.querySelector('a').innerText.replace(/\s+/g,' ').trim()));
try{
 for(const width of[390,1440])for(const colorScheme of['light','dark'])for(language of LANGS){
  trips=TRIPS;posts.length=0;
  const context=await browser.newContext({viewport:{width,height:844},hasTouch:width<500,isMobile:width<500,timezoneId:'UTC',locale:'en-US',colorScheme,reducedMotion:'reduce'}),page=await context.newPage();
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());page.on('pageerror',e=>errors.push(e.message));
  await page.clock.setFixedTime(NOW);
  const shot=async name=>{if(!SHOTS)return;await mkdir(SHOTS,{recursive:true});await page.screenshot({path:`${SHOTS}/${name}-${width}-${colorScheme}-${language}.png`})};
  await page.goto(url);await page.locator('.trip-line').first().waitFor();
  const show=async(list,at=NOW)=>{await page.clock.setFixedTime(at);await page.evaluate(l=>{state.trips=l;render()},list);return says(page)};
  const fits=()=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('.trip-line')].every(l=>{const x=l.querySelector('.setup-x').getBoundingClientRect(),a=l.querySelector('a').getBoundingClientRect();return x.right<=innerWidth&&a.right<=x.left+7}));
  if(language!=='en'){await page.locator('[data-trip-more]').click();assert.ok(await fits(),`${width} ${language}: in bounds`);await shot('three');await context.close();continue}
  // three: the next one, the others behind one press
  assert.equal((await says(page)).length,1);assert.equal(await page.locator('[data-trip-more]').innerText(),'2 more trips');await shot('folded');
  await page.locator('[data-trip-more]').click();
  assert.deepEqual(await says(page),['Lisbon trip Tomorrow 07:10 · Flight to Lisbon · Seat 12A · 1 night without a stay',
   TRIPS[1].name+' trip Mon, Nov 2 to Sun, Nov 8 · Train to Holyhead: Mon, Nov 2 10:40, was 09:15','Porto trip Tue, Nov 10 to Thu, Nov 12 · 2 nights without a stay']);
  assert.ok(await fits(),`${width}: three trips stay in bounds`);await shot('three');
  // under the setup to-do's one row: words and × start and end where that row's do, and each × is level with its line's name
  await page.waitForFunction(()=>{devicePush.checked=true;state.setup_card={closed:false,dismissed:[],phones:0,whatsapp:true,calendar:true,mail_accounts:1,more:true,memory:true,since:new Date(Date.now()-5*864e5).toISOString(),
    nudge:{id:'nudge-account',title:'Add your other address too?',button:'Add',href:'#connections=add',icon:'account',replaces:'account',nudge:true}};setupRender();return !!document.querySelector('#setup-card.quiet .setup-row')},null,{polling:200});
  const lined=await page.evaluate(()=>{const mid=e=>{const r=e.getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2]},words=e=>{const r=document.createRange();r.selectNodeContents(e);return r.getClientRects()[0].left};
   const row=document.querySelector('#setup-card.quiet .setup-row'),out=[...document.querySelectorAll('.trip-line')].map(l=>{const x=mid(l.querySelector('.setup-x svg')),b=l.querySelector('b').getBoundingClientRect();
    return {x:x[0]-mid(row.querySelector('.setup-x svg'))[0],level:x[1]-(b.top+b.bottom)/2,words:words(l.querySelector('b'))-words(row.querySelector('.setup-label'))}});return out});
  assert.equal(lined.length,3);for(const l of lined)for(const [k,v] of Object.entries(l))assert.ok(Math.abs(v)<=1,`${width}: ${k} is ${v} px off the row above`);await shot('under-setup');
  await page.evaluate(()=>{state.setup_card=null;setupRender()});
  // it counts nowhere
  const count=await page.locator('#badge-inbox').textContent();await show([]);assert.equal(await page.locator('#badge-inbox').textContent(),count);assert.equal(await page.locator('.trip-lines').count(),0);
  // its words follow the days
  assert.deepEqual(await show([T],NOW-2*864e5),['Lisbon trip Thu, Oct 29 to Sun, Nov 1 · 1 night without a stay']);
  assert.deepEqual(await show([{...T,rides:[{...T.rides[0],was:'2026-10-29T06:05'}]}]),['Lisbon trip Tomorrow 07:10, was 06:05 · Flight to Lisbon · Seat 12A · 1 night without a stay']);await shot('changed');
  assert.deepEqual(await show([T],Date.UTC(2026,9,29,5)),['Lisbon trip Today 07:10 · Flight to Lisbon · Seat 12A · 1 night without a stay']);
  assert.deepEqual(await show([{...T,nights:0}],Date.UTC(2026,9,29,12)),['Lisbon trip Thu, Oct 29 to Sun, Nov 1']);  // it left
  assert.deepEqual(await show([T],Date.UTC(2026,10,2,1)),[],'gone once it ended');
  // Work or Personal alone shows that side's trips
  await show(TRIPS);await page.evaluate(()=>scopeSet('work'));assert.equal((await says(page)).length,1);await page.evaluate(()=>scopeSet('all'));
  // × for this trip only, on the Machine; back when that fails
  await show(TRIPS.slice(0,1));fails=true;await page.locator('[data-trip-x]').click();await page.waitForFunction(()=>document.querySelector('#toast')?.textContent.includes('Not now'));
  assert.equal(await page.locator('.trip-line').count(),1,'still there');fails=false;await page.locator('[data-trip-x]').click();
  await page.waitForFunction(()=>state.trips.length===2);assert.deepEqual(posts.at(-1).args,{id:'note:7'});
  // the line opens the trip
  await show([T]);assert.equal(await page.locator('.trip-line a').getAttribute('href'),'#graph/note%3A7');
  // days without school: always Personal, the soonest first beside a trip, one press opens the mail, × closes it on the Machine
  const both=async(t,s)=>{await page.evaluate(([t,s])=>{state.trips=t;state.school=s;render()},[t,s]);return says(page)};
  await page.clock.setFixedTime(NOW);assert.deepEqual(await both([],SCHOOL),['School closed Fri, Oct 30','Trip to Willow Farm Tue, Nov 3 08:45 · class 3B']);assert.ok(await fits(),`${width}: school days in bounds`);await shot('school');
  await page.evaluate(()=>scopeSet('work'));assert.equal(await page.locator('.trip-line').count(),0);await page.evaluate(()=>scopeSet('all'));
  await page.evaluate(()=>{tripAll=false});assert.equal((await both(TRIPS.slice(0,1),SCHOOL)).length,1);assert.equal(await page.locator('[data-trip-more]').innerText(),'2 more coming up');await shot('school-folded');
  await page.evaluate(()=>{self.opened=null;msgOpen=x=>{self.opened=x}});await both([],SCHOOL);await page.locator('[data-school]').first().click();
  assert.deepEqual(await page.evaluate(()=>self.opened),{id:5,kind:'gmail.message',title:'No school on Friday'});
  school=SCHOOL.slice(1);trips=[];await page.locator('[data-trip-x]').first().click();await page.waitForFunction(()=>state.school.length===1);assert.deepEqual(posts.at(-1).args,{id:SCHOOL[0].id});school=[];
  await context.close()}
 assert.deepEqual(errors,[]);console.log('ok: a trip ahead over the to-dos')
}finally{await browser.close();server.close()}
