import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The first look's lines hold still between polls (2026-12-12): "Bumped into … so far." faded out and in every few
// seconds and its names swapped places, because each poll drew the lines new and the names came newest batch first.
// A poll that changes nothing keeps the same nodes (no fade-in again), a poll that gives the same names in another
// order keeps the order shown, and the status line ("Nothing for you yet. Reading on.") stays put too. Made-up names.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const batch=id=>({run_id:id,status:'running',started_at:now,preview:0,auto:1,window_hours:168,planned:40,done_count:0,claimed_count:40,duration_seconds:0,account_ids:['work'],steps:[]});
let run=batch('b1'),dig={read:20,total:79,todos:0,goal:3,days:7,pace:1,unit:'message',names:['Mila','Jonah'],first:null};
const live=()=>({runs:run?[run]:[],queue:null,first_look:null,first_dig:dig,cards:{count:0,newest:null}});
const state=()=>({suggestions:[],promises:[],connectors:[{id:'work',display_name:'Work mail',service:'gmail'},{id:'chat',display_name:'Chat',service:'telegram'}],
 suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],reviews_on:true,greeting:{name:'Robin'},
 review_live:live(),first_look_done:null});
const errors=[];
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);
 await page.locator('#suggestions .first-look-empty .fl-names').waitFor();
 await page.evaluate(()=>{flNamesAt=Date.now()-1e4;firstLookTick()});
 const names=()=>page.locator('#suggestions .fl-names').innerText();
 assert.equal(await names(),'Bumped into Mila and Jonah so far.');
 // Mark the nodes on the page now; a poll (renderReviewLive) and a full refresh both draw the first look again
 const mark=()=>page.evaluate(()=>{const box=document.querySelector('#suggestions .first-look-empty');
  for(const [k,el] of Object.entries({names:box.querySelector('.fl-names'),line:box.querySelector('div>small'),title:box.querySelector('strong'),sticker:box.querySelector('img')}))el.kept=k});
 const kept=()=>page.evaluate(()=>[...document.querySelectorAll('#suggestions .first-look-empty *')].map(el=>el.kept).filter(Boolean).sort());  // a property: a node drawn new has none
 const poll=()=>page.evaluate(async()=>{state.review_live=await request('api/reviews/live');renderReviewLive()});
 await mark();
 const line=await page.locator('#suggestions .first-look-empty div>small').innerText();
 for(const draw of [poll,()=>page.evaluate(async()=>{await refresh()})]){
  await draw();
  assert.deepEqual(await kept(),['line','names','sticker','title'],'the same nodes: nothing fades in again');
  assert.equal(await names(),'Bumped into Mila and Jonah so far.');
 }
 // The same names in another order (a newer batch's first): the order shown stays
 dig={...dig,names:['Jonah','Mila']};
 await poll();
 assert.equal(await names(),'Bumped into Mila and Jonah so far.');
 assert.deepEqual(await kept(),['line','names','sticker','title']);
 // Between batches: "Nothing for you yet. Reading on." the same node from poll to poll
 run=null;dig={...dig,read:60};
 await poll();
 await page.waitForFunction(()=>/Nothing for you yet\. Reading on\./.test(document.querySelector('#suggestions .first-look-empty')?.textContent||''));
 await mark();
 await poll();await poll();
 assert.deepEqual(await kept(),['line','names','sticker','title']);
 // A new name goes after the ones shown, in the same line node
 dig={...dig,names:['Jonah','Mila','Caspian']};
 await poll();
 await page.evaluate(()=>firstLookTick());
 assert.equal(await names(),'Bumped into Mila, Jonah, and Caspian so far.');
 assert.deepEqual(await kept(),['line','names','sticker','title']);
 assert.ok(line.length>0);
 await context.close();
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
