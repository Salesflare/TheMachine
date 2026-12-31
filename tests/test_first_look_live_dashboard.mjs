import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The live first look: while a new owner waits for their first to-dos, there is the count ("Reading 20 of 284 emails…")
// and one short line, nothing more ("too much text during initial passes", 2026-12-31): no names, no offer to import, and
// with to-dos how many it found. Made-up fixtures, nothing sent. FIRST_LOOK_LIVE_SHOTS=<dir> also saves screenshots at
// 390 and 1440, light and dark: early, first-todo.
const dashboard=await dashboardPage(),shots=process.env.FIRST_LOOK_LIVE_SHOTS;
const now=new Date().toISOString();
const batch=(id,done=0)=>({run_id:id,status:'running',started_at:now,preview:0,auto:1,window_hours:168,planned:20,done_count:done,claimed_count:20,duration_seconds:0,account_ids:['work'],steps:[]});
const card={id:'c1',title:'Send Mila the signed pricing sheet',body:'Mila asked for the signed sheet before Friday.',status:'pending',event_ids:[1],scope:'work',created_at:now};
let run=null,dig=null,cards=[];
const live=()=>({runs:run?[run]:[],queue:null,first_look:null,first_dig:dig,cards:{count:cards.length,newest:cards.length?now:null}});
const state=()=>({suggestions:cards,promises:[],connectors:[{id:'work',display_name:'Work mail',service:'gmail'}],
 suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],reviews_on:true,greeting:{name:'Robin'},
 review_live:live(),first_look_done:null});
const errors=[];
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(shots&&/^\/brand\/[\w.-]+\.(webp|png)$/.test(url.pathname)){readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url)).then(b=>{res.setHeader('Content-Type','image/'+url.pathname.split('.').pop());res.end(b)},()=>{res.statusCode=404;res.end()});return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const sizes=shots?[[390,844],[1440,900]]:[[390,844]],schemes=shots?['light','dark']:['dark'];
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of sizes)for(const scheme of schemes){
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})};
  run=batch('q'+width+scheme);dig={read:0,total:284,todos:0,goal:3,days:7,pace:1,unit:'email'};cards=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  const box=page.locator('#suggestions .first-look-empty');
  // Early: how many it reads, emails when every source is mail, and one line under the bar
  await page.waitForFunction(()=>/^Reading 284 emails…$/.test(document.querySelector('#suggestions .fl-count')?.textContent||''),null,{timeout:8000});
  assert.equal(await box.textContent(),'Reading 284 emails…To-dos show up here as they come.');
  await shot('early');
  run=batch('q'+width+scheme,0);dig={...dig,read:20};
  await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(()=>document.querySelector('#suggestions .fl-count')?.textContent==='Reading 20 of 284 emails…');
  assert.equal(await box.textContent(),'Reading 20 of 284 emails…Nothing for you yet. Reading on.');
  assert.ok(!/All clear/.test(await page.locator('#page-head').innerText()));
  // The first to-do: its card shows at once, and the strip above it goes on counting
  cards=[card];dig={...dig,read:40,todos:1};run=batch('n'+width+scheme,0);
  await page.evaluate(async()=>{await refresh()});
  const strip=page.locator('#first-look');
  await strip.waitFor();
  assert.equal(await box.count(),0);
  assert.equal(await strip.textContent(),'Reading 40 of 284 emails…Found 1 to-do. Reading on.');
  await shot('first-todo');
  // A second to-do
  dig={...dig,todos:2};
  await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(()=>/Found 2 to-dos\. Reading on\./.test(document.querySelector('#first-look')?.textContent||''));
  // A source that is not mail: messages
  dig={...dig,unit:'message'};
  await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(()=>/Reading 40 of 284 messages…/.test(document.querySelector('#first-look .fl-count')?.textContent||''));
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
