import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Learning, What I've learned, From work you left (machine/learning/kept_lessons.py, keep_own_lessons): the owner's own lessons that
// wait after leaving a Work Fleet. Nothing is kept until they press Keep these, each one can be removed first, a
// kept one says on its row that it was kept at leaving with its source removed, and with none waiting (the flag is
// off, or nothing qualified) the page shows no trace of it. All mocked and made up; SHOTS=dir saves screenshots.
const dashboard=await dashboardPage();
const at=d=>`2026-10-${String(d).padStart(2,'0')}T09:00:00+00:00`;
const WAITING=[{id:31,kind:'fact',text:'Prefers short replies with the answer in the first line.'},
 {id:32,kind:'draft',text:'Never schedule calls on Friday afternoon.'},
 {id:33,kind:'fact',text:'Leest lange stukken liever op papier, en wil dan een samenvatting van drie regels bovenaan voordat de rest volgt.'}];
const FACTS=[{id:21,kind:'fact',text:'Pat leads partnerships at acme.example and prefers a call over long email threads.',created_at:at(22),merged:0}];
let waiting,facts,posts;
const reset=(w=WAITING,f=FACTS)=>{waiting=structuredClone(w);facts=structuredClone(f);posts=[]};
reset();
const left=()=>waiting.length?{until:'2026-11-27T10:00:00+00:00',items:waiting}:null;
const status=()=>({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],
 facts,voices:[],...(left()?{kept_lessons:left()}:{})});
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);if(action!=='todo_ready')posts.push({action,args});
  if(action==='kept_lessons_decide'){const keep=args.keep||[],gone=args.remove||[];
   for(const w of waiting.filter(w=>keep.includes(w.id)))facts.unshift({id:w.id,kind:w.kind,text:w.text,created_at:at(27),merged:0,source:'left:2026-11-20'});
   waiting=waiting.filter(w=>!keep.includes(w.id)&&!gone.includes(w.id));res.end(JSON.stringify({kept:keep.length,removed:gone.length,kept_lessons:left()}));return}}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],shots=process.env.SHOTS;let browser;
const open=async(context)=>{const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port+'/#learning=learned');await navClick(page.locator('[data-tab="feedback"]').first());return page};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){
  reset();
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await open(context);
  const shot=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})}};
  const kept=page.locator('#facts [data-group="kept"]');await kept.waitFor();
  assert.equal(await page.locator('#facts .learn-group').first().getAttribute('data-group'),'kept');  // on top
  assert.match(await kept.locator('h3').textContent(),/From work you left\s*3/);
  assert.match(await kept.locator('.learn-head p').textContent(),/^About how you work\. Their source is removed\. Gone on .*27.* unless you keep them\.$/);
  assert.equal(await kept.locator('.fact-row').count(),3);
  assert.equal(await page.locator('#learned-31').count(),0);  // a waiting one is not among what was learned
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no horizontal scroll at '+width);
  await shot('1-waiting');
  await kept.locator('[data-kept-remove="32"]').click();  // one of them goes first
  await kept.locator('[data-kept-remove="32"]').waitFor({state:'detached'});
  assert.deepEqual(posts,[{action:'kept_lessons_decide',args:{remove:[32]}}]);
  assert.match(await kept.locator('h3').textContent(),/From work you left\s*2/);
  await kept.locator('[data-kept-keep]').click();
  await kept.waitFor({state:'detached'});
  assert.deepEqual(posts.at(-1),{action:'kept_lessons_decide',args:{keep:[31,33]}});
  assert.match(await page.locator('#facts [data-group="facts"] #learned-31').textContent(),/Prefers short replies.*Kept at leaving, .*20.*\. Source removed\./);
  assert.equal(await page.locator('#learned-31 [data-forget]').count(),1);  // removed like any other
  assert.doesNotMatch(await page.locator('#learned-21').textContent(),/Kept at leaving/);
  assert.equal(await page.locator('#facts').getByText('From work you left').count(),0);
  await shot('2-kept');
  await context.close();
  {// Remove all: every one of them goes and the section with it
   reset();const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await open(context);
   await page.locator('#facts [data-group="kept"] [data-kept-remove=""]').click();
   await page.locator('#facts [data-group="kept"]').waitFor({state:'detached'});
   assert.deepEqual(posts.at(-1),{action:'kept_lessons_decide',args:{remove:[31,32,33]}});
   assert.equal(facts.length,1);
   await context.close();
  }
  {// none waiting: no heading, no empty box, no line saying so
   reset([]);const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await open(context);
   await page.locator('#facts [data-group="facts"]').waitFor();
   assert.equal(await page.locator('#facts [data-group="kept"]').count(),0);
   assert.doesNotMatch(await page.locator('#feedback').textContent(),/From work you left|Kept at leaving|Keep these/i);
   await context.close();
  }
 }
 {// lessons waiting on a Machine that learned nothing else: they show alone, and a redraw of Learning's list keeps one copy
  reset(WAITING.slice(0,1),[]);const context=await browser.newContext({viewport:{width:1280,height:800}}),page=await open(context);
  const kept=page.locator('#facts [data-group="kept"]');await kept.waitFor();
  assert.doesNotMatch(await page.locator('#facts').textContent(),/Nothing yet/);
  await page.evaluate(()=>{setHTML($('#facts'),learnedList())});
  await page.waitForFunction(()=>document.querySelectorAll('#facts [data-group="kept"]').length===1&&!/Nothing yet/.test($('#facts').textContent));
  await kept.locator('[data-kept-remove="31"]').click();
  await kept.waitFor({state:'detached'});
  assert.deepEqual(posts.at(-1),{action:'kept_lessons_decide',args:{remove:[31]}});
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('kept lessons dashboard ok');
}finally{await browser?.close();server.close()}
