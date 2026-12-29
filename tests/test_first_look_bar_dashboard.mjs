import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests} from './page-calls.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// The first look keeps the same screen and progress bar from the moment the dashboard opens until the first look ends:
// while the Gateway starts, before the AI's check passed, between reviews turning on and the first run, during runs and
// between batches, never dropping to the plain robot line ("Nosing through 87 new messages") and never moving back.
// SHOTS=<dir> saves screenshots at 390x844 and 1440x900, light and dark, of: before-ai-check, waiting-first-run,
// first-batch and between-batches. Made-up fixtures, nothing sent.
const [dashboard,cat]=await Promise.all([dashboardPage(),readCatalog('en')]),shots=process.env.SHOTS;
const say=(key,...args)=>catalogText(cat,key,...args),firstOf=(batch,total)=>say('Reading the first {} of {} emails…',batch,total),
 etaLine=min=>say('First to-dos in about {} min.',min);
if(shots)await mkdir(shots,{recursive:true});
const NOW=Date.parse('2026-12-15T20:00:00Z'),iso=s=>new Date(NOW+s*1000).toISOString();
const manage='https://control.example/setup';
const mail=[{id:'work',display_name:'Work mail',service:'gmail',email:'owner@example.com',status:'ok'}];
let reviewsOn=false,reviewsAuto=true,hosted=true,look=null,dig=null,runs=[],eta=null,done=null,endingAt=null,check=null,conns=mail;
const live=()=>({runs,queue:reviewsOn&&!runs.length?{waiting:87,planned:87,starts_at:iso(0),why:'gap',first:!dig?.read}:null,
 first_look:look,first_dig:dig,first_look_end:endingAt,first_eta:eta,cards:{count:0,newest:null},ai_connecting:null});
const state=()=>({suggestions:[],promises:[],connectors:conns,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
 review_health:{},review_runs:[],reviews_on:reviewsOn,reviews_auto:reviewsAuto,...(hosted?{manage_url:manage}:{}),
 greeting:{name:'Robin'},review_live:live(),first_look_done:done,...(check?{check}:{})});
const mime={webp:'image/webp',png:'image/png',woff2:'font/woff2'};
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){
  const rel=url.pathname==='/brand/avatar.png'?'brand/app-icon-192.png':url.pathname.slice(1);
  if(shots&&/^brand\/[\w./-]+\.(webp|png|woff2)$/.test(rel)&&!rel.includes('..')){
   readFile(new URL('../'+rel,import.meta.url)).then(b=>{res.setHeader('Content-Type',mime[rel.split('.').pop()]);res.end(b)},()=>{res.statusCode=404;res.end()});return}
  res.statusCode=404;res.end();return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(url.pathname==='/api/action'){res.end(JSON.stringify({sources:[]}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const sizes=shots?[[390,844],[1440,900],[1440,700]]:[[390,844]],schemes=shots?['light','dark']:['dark'];
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of sizes)for(const scheme of schemes){
  reviewsOn=true;reviewsAuto=false;hosted=true;done=endingAt=null;conns=mail;runs=[];dig=null;
  check={waiting:87,reviewing:false,reading:false,phase:null,soon:true};
  look={state:'waiting',why:'model',starting:true,waiting:0,total:0,batch:0,days:7,unit:'email'};eta=3;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,isMobile:width<600,hasTouch:width<600,locale:'en-US',timezoneId:'UTC'});
  const page=await context.newPage();trackRequests(page);
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const read=()=>page.evaluate(()=>{
   const box=document.querySelector('#suggestions .first-look-empty');
   const bar=box?.querySelector('.fl-bar');
   const fill=bar?.querySelector('i');
   const now=bar?.getAttribute('aria-valuenow');
   return {hasBox:!!box,hasBar:!!bar,width:parseFloat(fill?.style.width)||0,px:fill?.getBoundingClientRect().width||0,
    on:!!bar?.classList.contains('fl-on'),now:now==null?null:+now,max:bar?.getAttribute('aria-valuemax')||null,
    count:box?.querySelector('.fl-count')?.textContent??null,title:box?.querySelector('strong')?.textContent||'',
    small:box?.querySelector('div>small')?.textContent||'',plain:!!document.querySelector('#suggestions .poke-line'),
    text:document.querySelector('#suggestions')?.textContent||'',needs:document.querySelector('#needs-you')?.textContent||'',
    pending:typeof firstLookPending==='function'&&firstLookPending(),overflow:document.documentElement.scrollWidth>innerWidth};
  });
  let maxWidth=0,maxNow=0;
  const assertBar=(s,why,{empty=false,on=false,count=null,minWidth=0,maxVal='87'}={})=>{
   assert.ok(s.hasBox&&s.hasBar,why+': missing first-look bar: '+JSON.stringify(s));
   assert.ok(!s.plain&&!/Nosing through|All clear|Pick your AI/.test(s.text+s.needs),why+': dropped to plain line or Pick your AI: '+JSON.stringify(s));
   assert.ok(!s.overflow,why+': horizontal overflow');
   assert.equal(s.on,on,why+': sweep state');
   assert.equal(s.count,count,why+': count text');
   assert.equal(s.max,maxVal,why+': aria-valuemax');
   if(empty)assert.equal(s.width,0,why+': bar should be empty');
   else assert.ok(s.width>=minWidth,why+': expected width >= '+minWidth+', got '+s.width);
   assert.ok(s.width>=maxWidth,why+': bar went back '+s.width+' < '+maxWidth);
   assert.ok((s.now??0)>=maxNow,why+': aria-valuenow went back '+s.now+' < '+maxNow);
   maxWidth=Math.max(maxWidth,s.width);maxNow=Math.max(maxNow,s.now??0);
  };
  const poll=async()=>{await page.evaluate(async()=>{await refresh()});await quiet(page)};
  const shot=async name=>{if(!shots)return;await quiet(page);
   const broken=await page.evaluate(async()=>{await document.fonts.ready;const images=[...document.images].filter(i=>i.getClientRects().length);
    await Promise.allSettled(images.map(i=>i.decode()));return images.filter(i=>!i.naturalWidth).map(i=>i.getAttribute('src'))});
   assert.deepEqual(broken,[],'visible images in '+name);await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  await page.goto(base);
  await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);
  await page.evaluate(()=>{
   window.emptyBeforeSummary=false;
   new MutationObserver(()=>{if(document.querySelector('#suggestions .poke-line'))window.emptyBeforeSummary=true})
    .observe(document.querySelector('#suggestions'),{childList:true,subtree:true});
  });
  // 1. Gateway starting, before the total is known: empty bar, no count text, no Pick your AI
  let s=await read();
  assertBar(s,'gateway-starting-unknown',{empty:true,maxVal:null});
  assert.ok(s.pending,'polls while Gateway starts');
  // 2. Reviews already on, Gateway starting, 87 emails known
  look={state:'waiting',why:'model',starting:true,waiting:87,total:87,batch:20,days:7,unit:'email'};eta=3;
  await poll();s=await read();
  assertBar(s,'gateway-starting-known',{empty:true});
  assert.ok(s.small.includes(etaLine(3)),s.small);
  assert.ok(s.pending,'polls while Gateway starts with reviews on');
  // 3. Before the AI's check passed
  look={state:'waiting',why:'model_check',waiting:87,total:87,batch:20,days:7,unit:'email'};eta=2;
  await poll();s=await read();
  assertBar(s,'before-ai-check',{empty:true});
  assert.doesNotMatch(s.text,/Reading/);
  assert.equal(s.px,0,'before reading, empty bar has 0px fill');
  assert.ok(s.small.includes(say('It starts once your AI answers a short test.'))&&s.small.includes(etaLine(2)),s.small);
  await shot('before-ai-check');
  // 4. Waiting for the first run (reviews on, AI check passed, due)
  look={state:'due',quick:true,waiting:20,total:87,batch:20,days:7,unit:'email'};eta=1;
  await poll();s=await read();
  assertBar(s,'waiting-first-run',{empty:true});
  assert.doesNotMatch(s.text,/Reading/);
  assert.ok(s.small.includes(say('Starting now.'))&&s.small.includes(etaLine(1)),s.small);
  await shot('waiting-first-run');
  // 5. First batch starting, then midway through (via live poll, as the 5 s timer does)
  look=null;
  runs=[{run_id:'q1-'+width+scheme,status:'starting',started_at:iso(0),preview:0,auto:1,window_hours:168,planned:20,done_count:0,claimed_count:20,duration_seconds:0,account_ids:['work'],steps:[]}];
  dig={read:0,total:87,todos:0,goal:3,days:7,pace:2,unit:'email',names:[],first:null};eta=1;
  // The one-second tick can add the missing count without replacing the bar or redrawing the screen.
  const keptBar=await page.evaluate(next=>{
   const box=document.querySelector('#suggestions .first-look-empty'),bar=box.querySelector('.fl-bar');
   state.review_live=next;firstLookTick();
   return bar===box.querySelector('.fl-bar')&&bar.nextElementSibling?.classList.contains('fl-count');
  },live());
  assert.ok(keptBar,'the tick adds the count beside the same bar');
  assertBar(await read(),'first-batch-tick',{on:true,count:firstOf(20,87)});
  const livePoll=page.waitForResponse(r=>r.url()===base+'api/reviews/live');
  await page.clock.fastForward(5000);await livePoll;
  await page.locator('#suggestions .first-look-empty').getByText(etaLine(1),{exact:true}).waitFor();
  s=await read();
  assertBar(s,'first-batch-starting',{on:true,count:firstOf(20,87),minWidth:0});
  assert.equal(s.small,etaLine(1));
  runs=[{...runs[0],status:'running',duration_seconds:12}];
  await poll();s=await read();
  assertBar(s,'first-batch-running',{on:true,count:firstOf(20,87),minWidth:Math.round(100*6/87)});
  await shot('first-batch');
  // 6. Between batches (20 read of 87, 0 to-dos yet)
  runs=[];look={state:'due',waiting:67,total:67,batch:40,days:7,unit:'email'};
  dig={read:20,total:87,todos:0,goal:3,days:7,pace:1,unit:'email',names:['Mila','Jonah'],first:null};eta=1;
  await page.evaluate(()=>{flNamesAt=Date.now()-1e4});
  await poll();s=await read();
  assertBar(s,'between-batches',{on:false,count:say('Reading {} of {} emails…',20,87),minWidth:Math.round(100*20/87)});
  assert.equal(s.now,20);
  assert.equal(s.small,say('Nothing for you yet. Reading on.')+' '+etaLine(1));
  await shot('between-batches');
  // 7. Second batch running, then a stale poll back to due: bar stays and never goes back
  runs=[{run_id:'b2-'+width+scheme,status:'running',started_at:iso(30),preview:0,auto:0,window_hours:null,promising:1,planned:40,done_count:0,claimed_count:40,duration_seconds:10,account_ids:['work'],steps:[]}];
  look=null;
  await poll();s=await read();
  assertBar(s,'second-batch',{on:true,count:say('Read {} of {} emails. Reading the next {}…',20,87,40),minWidth:Math.round(100*30/87)});
  // The week held little: it says that it looks through the month before, with no count until it chose from that
  runs=[];dig={read:20,total:20,todos:0,goal:3,days:30,month:'ahead',pace:1,unit:'email',names:[],first:null};
  await poll();s=await read();
  assert.ok(s.hasBar&&!s.count&&!s.plain,JSON.stringify(s));
  assert.equal(s.small,say('Your past week is read. Now looking through the past month.'));
  await page.locator('#suggestions .first-look-empty').getByText(say('Taking a first look at your last {} days',30),{exact:true}).waitFor();
  await shot('past-month');
  runs=[];dig=null;look={state:'due',quick:true,waiting:20,total:87,batch:20,days:7,unit:'email'};
  await poll();s=await read();
  assertBar(s,'stale-due',{on:false,count:say('Reading {} of {} emails…',20,87),minWidth:Math.round(100*30/87)});
  // 8. The live poll sees the end first, while /api/status still has an older snapshot without the summary.
  look=null;dig=null;eta=null;endingAt=iso(70);check={reviewed:iso(65),waiting:0,reviewing:false,reading:false,phase:null};
  const liveEnded=page.waitForResponse(r=>r.url()===base+'api/reviews/live');
  await page.clock.fastForward(5000);await liveEnded;
  await poll();
  s=await read();
  assert.ok(s.hasBar&&!s.plain&&s.pending,'the bar stays while the summary catches up: '+JSON.stringify(s));
  assert.equal(s.count,say('Reading {} of {} emails…',20,87));
  assert.equal(await page.locator('#side-cards .side-empty').count(),0);
  assert.equal(await page.locator('#suggestions .first-look-end').count(),0);
  await shot('waiting-for-summary');
  // 9. The next scheduled poll brings the summary. No interaction or generic 30 s refresh needed.
  done={at:endingAt,days:7,kinds:{email:87},read:{newsletters:70,notifications:17},todos:0,acted:false,next:[]};
  await page.clock.fastForward(5000);
  await page.locator('#suggestions .first-look-end').waitFor();
  assert.equal(await page.locator('#suggestions .first-look-empty').count(),0);
  assert.equal(await page.evaluate(()=>window.emptyBeforeSummary),false);
  assert.equal(await page.locator('#side-cards .side-empty').textContent(),say('No to-dos yet.'));
  await shot('summary');
  // A first look that never finished does not say the week was empty.
  done={...done,kinds:{},read:{},failed:true};
  await poll();
  const failure=page.locator('#suggestions .first-look-end');
  assert.equal(await failure.locator('.fl-read').textContent(),say('The first look did not finish.'));
  assert.equal(await failure.locator('[data-check-now]').count(),1);
  assert.equal(await page.locator('#suggestions .poke-line').count(),0);
  await shot('failed');
  await context.close();
 }
 // Guard cases: AI not connected, failed check, usage limit, first_look off, already reviewed
 {
  const context=await browser.newContext({viewport:{width:390,height:844},colorScheme:'dark',locale:'en-US',timezoneId:'UTC'});
  const page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  reviewsOn=true;reviewsAuto=false;hosted=false;done=endingAt=null;runs=[];dig=null;eta=null;
  check={waiting:87,reviewing:false,reading:false,phase:null,soon:true};
  look={state:'waiting',why:'model',waiting:87,total:87,batch:20,days:7,unit:'email'};
  await page.goto(base);await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);
  assert.equal(await page.locator('#suggestions .first-look-empty').count(),0,'disconnected AI behaves as today');
  assert.equal(await page.evaluate(()=>firstLookPending()),false,'no polling when AI is not connected');
  look={state:'waiting',why:'model_check',waiting:87,total:87,batch:20,days:7,unit:'email',error:'401 token expired'};
  await page.evaluate(()=>refresh());
  await page.locator('#suggestions .first-look-empty .fl-detail').waitFor();
  assert.equal(await page.locator('#suggestions .fl-bar').count(),0,'no bar when AI check failed');
  assert.ok(!(await page.locator('#suggestions').textContent()).includes('First to-dos in about'));
  look={state:'waiting',why:'model_check',waiting:87,total:87,batch:20,days:7,unit:'email',error:'limit',limit:'limit'};
  await page.evaluate(()=>refresh());
  assert.ok((await page.locator('#suggestions').textContent()).includes('usage limit'));
  assert.equal(await page.locator('#suggestions .fl-bar').count(),0);
  look=null;check={reviewed:iso(-600),waiting:0,reviewing:false,reading:false,phase:null};
  await page.evaluate(()=>refresh());
  await page.locator('#suggestions .poke-line').waitFor();
  assert.equal(await page.locator('#suggestions .first-look-empty').count(),0,'already reviewed shows normal all clear');
  hosted=reviewsAuto=true;reviewsOn=false;
  endingAt=iso(80);done={at:endingAt,kinds:{email:1},todos:0};
  await page.evaluate(()=>refresh());
  await page.locator('#suggestions .first-look-end').waitFor();
  assert.equal(await page.locator('#suggestions .first-look-empty').count(),0,'a preview can finish before hosted activation');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('first look bar dashboard ok');
}finally{await browser?.close();server.close()}
