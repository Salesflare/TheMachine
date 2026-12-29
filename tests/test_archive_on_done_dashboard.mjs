import assert from 'node:assert/strict';
import {mkdirSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Archive the email too? (todos-archive.js): asked in the message Mark done shows, only when the Machine says it may;
// Archive, the one offer to do it every time, Undo, what counts as a no, and the row in Settings. SHOTS=<folder>
// keeps pictures of each at 390 and 1440 wide, light and dark.
const raw=await dashboardPage(process.env.DASHBOARD_PAGE||undefined);
const CSRF='c'.repeat(64),SCOPE='a1'.repeat(16),iso=new Date().toISOString();
const id=n=>String(n).repeat(16),titles=['Send Robin the signed quote','Confirm the venue with Sam','Answer Alex about the invoice','Pick a date for the review'];
const card=n=>({id:id(n),title:titles[(n-1)%4],body:'Robin asked for it by Friday.',status:'pending',scope:'work',created_at:iso,event_ids:[n]});
let stays=null,cards=[],when='ask',archive=null,offer=false,archived=1,sent=[];
const page=()=>raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE);
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(page());return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:CSRF,cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:cards,archive_on_done:when,archive_stays:stays,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_runs:[],connectors:[],fleet:{on:false},ui_version:'v1'}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body||'{}');
  if(action==='decide'){const status={complete:'completed',undo:'pending'}[args.choice];sent.push([args.choice,args.suggestion_id]);
   cards=cards.map(c=>c.id===args.suggestion_id?{...c,status}:c);
   res.end(JSON.stringify({status,...(args.choice==='complete'&&archive?{archive:archive==='ask'?{ask:args.decision_id}:{always:true}}:{})}));return}
  if(action==='archive_answer'){sent.push(['answer',args.said]);const yes=args.said==='yes';res.end(JSON.stringify({archived:yes?archived:0,offer:yes&&offer}));return}
  if(action==='archive_told'){sent.push(['told',args.id]);const say=!!stays;stays=null;res.end(JSON.stringify({say}));return}
  if(action==='archive_setting'){sent.push(['when',args.when]);when=args.when;res.end(JSON.stringify({archive_on_done:when}));return}
  res.end('{"ok":true}');return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',shots=process.env.SHOTS;
if(shots)mkdirSync(shots,{recursive:true});
const errors=[];let browser;
const run=async(width,theme)=>{
 cards=[1,2,3,4,5,6,7].map(card);when='ask';archive='ask';offer=false;archived=1;sent=[];
 const context=await browser.newContext({viewport:{width,height:width<600?844:900},colorScheme:theme,deviceScaleFactor:shots?3:1});
 await context.addInitScript(x=>{try{localStorage.setItem('theme',x)}catch{}},theme);
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const tab=await context.newPage();tab.on('pageerror',e=>errors.push(e.message));
 await tab.goto(base);await tab.locator('#suggestions article[id]').first().waitFor();
 const toast=tab.locator('#toast'),says=async text=>{await tab.waitForFunction(x=>{const n=document.querySelector('#toast');return n.classList.contains('show')&&n.textContent.replace(/\s+/g,' ').trim()===x},text,{timeout:8000}).catch(async()=>assert.fail(`the message says "${await toast.textContent()}", not "${text}"`))};
 const still=()=>toast.evaluate(el=>Promise.all(el.getAnimations().map(a=>a.finished.catch(()=>{}))));
 const shot=async name=>{if(shots){await still();await tab.screenshot({path:`${shots}/${name}-${width}-${theme}.png`})}};
 const done=n=>tab.evaluate(x=>{saveDecision(x,'complete')},id(n));
 const fits=async()=>{const b=await toast.boundingBox();assert.ok(b.x>=0&&b.x+b.width<=width,'the message fits the screen')};

 // The question, and Archive
 await done(1);await says('Done. Archive the email too? Archive Undo');await fits();await shot('1-question');
 await toast.getByRole('button',{name:'Archive',exact:true}).click();await says('Done and archived. Undo');await shot('2-archived');
 assert.deepEqual(sent,[['complete',id(1)],['answer','yes']]);
 await toast.getByRole('button',{name:'Undo'}).click();await tab.waitForFunction(x=>state.suggestions.find(s=>s.id===x).status==='pending',id(1));
 assert.deepEqual(sent.at(-1),['undo',id(1)]);

 // The offer: Keep asking changes nothing, Yes, always does
 offer=true;await done(2);await says('Done. Archive the email too? Archive Undo');await toast.getByRole('button',{name:'Archive',exact:true}).click();
 await says('Archive the email every time? Yes, always Keep asking');await fits();await shot('3-offer');
 await toast.getByRole('button',{name:'Keep asking'}).click();await says('Done and archived. Undo');assert.equal(when,'ask');
 await done(3);await says('Done. Archive the email too? Archive Undo');await toast.getByRole('button',{name:'Archive',exact:true}).click();
 await toast.getByRole('button',{name:'Yes, always'}).click();await says('Done and archived. Undo');assert.equal(when,'always');
 archive='always';await done(4);await says('Done and archived. Undo');

 // Something came up between the question and the answer
 archive='ask';archived=0;await done(5);await says('Done. Archive the email too? Archive Undo');await toast.getByRole('button',{name:'Archive',exact:true}).click();
 await says('It stays in your inbox: something in it is still open. Undo');await fits();await shot('4-stays');

 // Another message over it is no answer; swiped away is a no
 sent=[];await done(6);await says('Done. Archive the email too? Archive Undo');await tab.evaluate(async()=>{toast('Saved.');await (await fetch('/api/session')).text()});
 assert.ok(!sent.some(x=>x[0]==='answer'));
 await done(7);await says('Done. Archive the email too? Archive Undo');await still();
 const no=tab.waitForResponse(r=>(r.request().postData()||'').includes('archive_answer')),b=await toast.boundingBox();await tab.mouse.move(b.x+12,b.y+b.height/2);await tab.mouse.down();await tab.mouse.move(b.x+12+b.width*.6,b.y+b.height/2,{steps:6});await tab.mouse.up();
 await no;
 assert.deepEqual(sent.filter(x=>x[0]==='answer'),[['answer','no']]);

 // Its time ran out: ignored, not a no
 sent=[];cards=[1,2,3,4,5,6,7].map(card);await tab.evaluate(()=>refresh());await done(6);await says('Done. Archive the email too? Archive Undo');
 const over=tab.waitForResponse(r=>(r.request().postData()||'').includes('archive_answer'),{timeout:25000});await tab.mouse.move(2,2);await over;assert.deepEqual(sent.at(-1),['answer','ignored']);

 // One that stayed after Done and archived: said once
 sent=[];stays={id:'x1',suggestion_id:id(6)};await tab.evaluate(()=>refresh());await says('It stays in your inbox: something in it is still open. Undo');assert.deepEqual(sent,[['told','x1']]);

 // Settings, General
 await tab.evaluate(()=>{location.hash='#settings/general'});const pick=tab.locator('#archive-when');await pick.waitFor();assert.equal(await pick.inputValue(),'always');
 await pick.selectOption('never');await tab.waitForFunction(()=>state.archive_on_done==='never');assert.deepEqual(sent.at(-1),['when','never']);
 await pick.scrollIntoViewIfNeeded();await tab.waitForFunction(()=>!document.querySelector('#archive-when').disabled);await shot('5-settings');
 // Opened first thing, before that part came in with a question
 await tab.reload();await pick.waitFor();assert.equal(await pick.inputValue(),'never');assert.equal(await tab.locator('#settings-archive').getAttribute('data-stab'),'general');
 await context.close()};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,theme] of shots?[[390,'light'],[390,'dark'],[1440,'light'],[1440,'dark']]:[[390,'light'],[1440,'dark']])await run(width,theme);
 assert.deepEqual(errors,[]);
 console.log('archive on done dashboard ok');
}finally{await browser?.close();server.close()}
