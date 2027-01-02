import assert from 'node:assert/strict';
import {mkdirSync} from 'node:fs';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A Subscriptions to-do that is opened unrolls as a receipt and becomes its list (flag `reveals`, dashboard/todos-reveal.js). Every amount it shows at any moment is one of the
// list's or a sum of them, each currency for itself; a tap ends it; with reduced motion, a pick made, a second time or the flag off there is only the list. Made-up names and amounts.
// SHOTS=<folder> saves pictures at phone and desktop size, light and dark. FILM=<folder> the frames of FILM_OF (receipt or saving) at 30 a second.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),{SHOTS,FILM,FILM_OF='receipt'}=process.env;
for(const d of [SHOTS,FILM])if(d)mkdirSync(d,{recursive:true});
const NAMES=[['Fieldkit Pro','40.00'],['Notely','12.00'],['Streamly','12.99'],['Canvasly Team','45.00'],['Meetloop','18.00'],['Huddlecast','15.99'],['Roomtone','14.00'],['Cloudvault Family','99.00','year'],['Pixelbarn','9.99'],['Tempo Radio','10.99'],['Inkwell Daily','8.00'],['Gridpress Hosting','120.00','year']];
const row=(n,[name,amount,period='month',currency='USD'],more={})=>({n,name,amount,currency,period,next:`2027-02-${String(2+n%26).padStart(2,'0')}`,change:null,area:'work',choice:null,event:null,link:null,reply:true,...more});
const todo=(rows,more={})=>({id:ID,title:'Subscriptions to review',body:'Keep or cancel each one. Nothing is sent or changed without your OK.',status:'pending',scope:'personal',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],source_line:'Source: your routine Subscriptions and trials',subs:{rows},...more});
const receipt=rows=>({kind:'receipt',rows:rows.slice(0,12).map(r=>r.n),more:rows.slice(12).map(r=>r.n),play:true});
let card,reveals,flags={},posts=[],seen=false;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({...flags,...(reveals?{reveals:{[ID]:{...reveals,play:reveals.play&&!seen}}}:{}),first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],facts:[],moved:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body||'{}');posts.push({action,args});if(action==='reveal_seen')seen=true;
  res.end(JSON.stringify({card_chat:{session:true,status:'ok',active:false,cursor:'k1',items:[]},subs_pick:{saved:true,choice:args?.choice}}[action]||{ok:true}));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],NEW={robot_at_work:true,robot_moods:true,robot_alive:true,robot_model:true};
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const PHONE={viewport:{width:390,height:844},isMobile:true,hasTouch:true},DESK={viewport:{width:1440,height:900}};
// The list first, as people come to it, then the to-do with a real tap. clock: time stands still and goes on only when told
const open=async(c,r,{robot=NEW,clock,...more}={})=>{card=c;reveals=r;flags=robot;posts=[];seen=false;const context=await browser.newContext({...PHONE,deviceScaleFactor:SHOTS||FILM?2:1,locale:'en-US',timezoneId:'Europe/Brussels',serviceWorkers:'block',colorScheme:'light',...more}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));if(clock)await page.clock.install();await page.goto(base);const link=page.locator(`#task-${ID}`).getByText('Chat',{exact:true}).last();await link.waitFor();await page.evaluate(()=>document.fonts.ready);if(r?.play&&more.reducedMotion!=='reduce')await page.waitForFunction(()=>typeof rv!=='undefined'&&rv.warm===true);
 return {page,context,link,shown:async()=>{for(let i=0;!await page.locator('.rv-all').count();i++){assert.ok(i<400,'it never came');await page.clock.runFor(16)}},tap:()=>more.viewport?link.click():link.tap(),go:ms=>page.clock.runFor(ms)}};
const ends=page=>page.waitForFunction(()=>document.querySelector('.rv-foot')&&!document.querySelector('.rv-all')&&!document.documentElement.classList.contains('rv-on'),null,{timeout:8000});
const calm=page=>page.evaluate(async()=>{for(let i=0;i<30;i++)await new Promise(requestAnimationFrame)});
const foot=page=>page.locator('.rv-foot b span').allInnerTexts(),usd=v=>new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}).format(v);
// Every text of the scene, at every frame
const WATCH=()=>{window.seenSums=[];window.seenRows=new Set;window.lasted=[];new MutationObserver(()=>{const b=document.querySelector('.rv-all');if(!b){if(window.lasted.length===1)window.lasted.push(performance.now());return}if(!window.lasted.length)window.lasted.push(performance.now());
  {const x=b.querySelector('.rv-sum b').textContent;if(window.seenSums.at(-1)!==x)window.seenSums.push(x)}for(const r of b.querySelectorAll('.rv-row'))window.seenRows.add(r.textContent)}).observe(document.body,{childList:true,subtree:true,characterData:true})};
try{
 if(FILM){
  const rows=FILM_OF==='saving'?[row(0,['Canvasly Team','24.00'],{area:'personal'})]:NAMES.map((x,i)=>row(i,x)),c=FILM_OF==='saving'?todo(rows,{title:'Do you still use Canvasly Team?',body:'It costs $24.00 a month.',subs:{rows,unopened:'2026-11-14'}}):todo(rows);
  const t=await open(c,FILM_OF==='saving'?{kind:'saving',rows:[0],more:[],play:true}:receipt(rows),{clock:true,colorScheme:process.env.FILM_DARK?'dark':'light'}),{page}=t;let n=0;
  await page.clock.pauseAt(new Date(Date.now()+5000));
  const film=async ms=>{for(let i=0;i<ms/33.34;i++){await t.go(i%3?33:34);await page.screenshot({path:`${FILM}/${String(n++).padStart(4,'0')}.png`})}};
  await film(700);await t.tap();await t.shown();
  await film(4200);await page.getByRole('button',{name:'Cancel it'}).first().tap();await film(1700);
 }else if(SHOTS){
  const rows=NAMES.map((x,i)=>row(i,x)),one=[row(0,['Canvasly Team','24.00'],{area:'personal'})];
  for(const [size,at] of [['phone',{}],['desk',DESK]])for(const scheme of ['light','dark'])for(const [name,c,r,when,robot] of [['receipt',todo(rows),receipt(rows),[300,1300,1920,1990,2060,2130,2200]],['saving',todo(one,{title:'Do you still use Canvasly Team?',body:'It costs $24.00 a month.',subs:{rows:one,unopened:'2026-11-14'}}),{kind:'saving',rows:[0],more:[],play:true},[500,1200,1900,2100,2250,2400]],['old',todo(rows.slice(0,6)),receipt(rows.slice(0,6)),[900],{}]]){
   const t=await open(c,r,{clock:true,colorScheme:scheme,robot:robot||NEW,...(size==='desk'?{...at,isMobile:false,hasTouch:false}:{})}),{page}=t;await page.clock.pauseAt(new Date(Date.now()+5000));await t.tap();
   await t.shown();
   let was=0;for(const ms of when){await t.go(ms-was);was=ms;await page.screenshot({path:`${SHOTS}/${name}-${size}-${scheme}-${ms}.png`})}
   await t.go(1500);await page.screenshot({path:`${SHOTS}/${name}-${size}-${scheme}-end.png`});await t.context.close()}
 }else{
  const rows=NAMES.map((x,i)=>row(i,x)),cents=r=>Math.round(r.amount*100)*(r.period==='year'?1:12),sum=list=>list.reduce((n,r)=>n+cents(r),0)/100;
  const one=[row(0,['Canvasly Team','24.00'],{area:'personal'})],saving=()=>[todo(one,{title:'Do you still use Canvasly Team?',body:'It costs $24.00 a month.',subs:{rows:one,unopened:'2026-11-14'}}),{kind:'saving',rows:[0],more:[],play:true}];
  const played=async(t,what)=>{await t.page.evaluate(WATCH);await t.tap();await ends(t.page);const [sums,lines,lasted]=await t.page.evaluate(()=>[[...window.seenSums],[...window.seenRows],window.lasted]);
   const why=lasted.length===2?'':JSON.stringify(await t.page.evaluate(()=>({at:rv.at,done:rv.done,warm:rv.warm,on:!!rv.on,hash:location.hash,chatId,talk:!!talk,still:rvStill.matches,compact:self.COMPACT,not:self.rvNot,dialog:!!document.querySelector('dialog[open]'),hidden:document.hidden,list:!!document.querySelector('#chat-log .sb-list'),play:state.reveals})));
   assert.equal(lasted.length,2,`${what}: it played ${why}`);return {sums,lines,ms:lasted[1]-lasted[0]}};
  // The receipt, with each robot there can be. Every total it shows is a sum of the rows before it, and the last one is the list's own
  for(const robot of [NEW,{robot_at_work:true,robot_moods:true,robot_alive:true},{}]){
   const t=await open(todo(rows),receipt(rows),{robot}),{sums,lines,ms}=await played(t,'receipt'),may=new Set(['',...Array.from({length:13},(_,n)=>usd(sum(rows.slice(0,n))))]);
   assert.deepEqual(sums.filter(x=>!may.has(x)),[]);assert.ok(sums.includes(usd(sum(rows))));assert.deepEqual(await foot(t.page),[usd(sum(rows))]);
   assert.equal(lines.length,12);for(const [i,r] of rows.entries())assert.equal(lines[i],`${r.name}${usd(r.amount)} a ${r.period}`);
   assert.deepEqual(await t.page.locator('#chat-log .sb-row b').allInnerTexts(),rows.map(r=>r.name));
   // It arrives at the list's first row, with the total in sight
   await calm(t.page);const seen=sel=>t.page.evaluate(sel=>{const r=document.querySelector('#chat-log '+sel).getBoundingClientRect();return r.top>=50&&r.bottom<=innerHeight-90},sel);assert.ok(await seen('.sb-row'),'the first row');assert.ok(await seen('.rv-foot'),'the total');
   assert.equal(await t.page.locator('#chat-log [style*="opacity"],#chat-log [style*="translate"]').count(),0);
   assert.ok(ms>1400&&ms<4000,`it took ${ms} ms`);assert.deepEqual(posts.filter(p=>p.action==='reveal_seen').map(p=>p.args),[{suggestion_id:ID}]);
   // Cancel one: its buttons work, and the total is without it. Opened again: no second time
   await t.page.locator('#chat-log .sb-row').first().getByRole('button',{name:'Cancel it'}).tap();await t.page.waitForFunction(x=>document.querySelector('.rv-foot b span').textContent===x,usd(sum(rows.slice(1))));
   await t.page.evaluate(()=>{location.hash=''});await t.link.waitFor();await t.tap();await t.page.locator('.rv-foot').waitFor();await calm(t.page);assert.equal(await t.page.locator('.rv-all').count(),0);
   await t.context.close()}
  // Its own clock: done within 2.5 seconds, for the largest receipt and for a saving
  for(const [what,[c,r]] of [['400 rows',(()=>{const many=Array.from({length:400},(_,i)=>row(i,['Service '+i,'10.00']));return [todo(many),receipt(many)]})()],['saving',saving()]]){
   const t=await open(c,r,{clock:true});await t.page.clock.pauseAt(new Date(Date.now()+5000));await t.tap();await t.shown();
   await t.go(1400);assert.equal(await t.page.locator('.rv-all').count(),1,what);if(what!=='saving')assert.equal(await t.page.locator('.rv-more b').innerText(),'and 388 more');
   await t.go(1150);assert.equal(await t.page.locator('.rv-all').count(),0,what);assert.deepEqual(await foot(t.page),[what==='saving'?'$288.00':'$48,000.00']);await t.context.close()}
  {// A saving: a month at a time up to the year, then nothing left
   const t=await open(...saving()),{sums}=await played(t,'saving');assert.deepEqual(sums.filter(x=>x&&!Array.from({length:13},(_,n)=>usd(24*n)).includes(x)),[]);assert.equal(sums.at(-1),'$0.00');assert.ok(sums.includes('$288.00'));await t.context.close()}
  {// Two currencies: two totals, never one. Rows that don't count are said, not hidden
   const mixed=[...rows.slice(0,4),row(4,['Tonarium','9.50','month','EUR']),row(5,['Lumen','19.00','month','EUR']),row(6,['Old Gazette','7.00'])],t=await open(todo(mixed),receipt(mixed.slice(0,6)));
   const {sums}=await played(t,'mixed'),eur=v=>new Intl.NumberFormat('en-US',{style:'currency',currency:'EUR'}).format(v);
   assert.deepEqual(await foot(t.page),[usd(sum(rows.slice(0,4))),eur(342)]);assert.equal(sums.at(-1),`${usd(sum(rows.slice(0,4)))}\n${eur(342)}`);assert.match(await t.page.locator('.rv-foot small').innerText(),/^1 on the list isn’t in this total$/);await t.context.close()}
  {// A tap ends it, and presses nothing under it
   const t=await open(todo(rows),receipt(rows));await t.tap();await t.page.locator('.rv-all').waitFor();await t.page.touchscreen.tap(195,420);await t.page.waitForFunction(()=>!document.querySelector('.rv-all'),null,{timeout:700});
   assert.equal(posts.filter(p=>p.action==='subs_pick').length,0);assert.equal(await t.page.evaluate(()=>getComputedStyle(document.querySelector('#chat-log')).opacity),'1');await t.context.close()}
  // Only the list and its total: reduced motion, a pick made, not now. Nothing wider than the phone
  for(const [what,c,r,more] of [['reduced motion',todo(rows),receipt(rows),{reducedMotion:'reduce'}],['a pick made',todo([{...rows[0],choice:'keep'},...rows.slice(1)]),receipt(rows),{}],['not now',todo(rows),{...receipt(rows),play:false},{}]]){
   const t=await open(c,r,more);await t.page.evaluate(WATCH);await t.tap();await t.page.locator('.rv-foot').waitFor();await calm(t.page);if(more.reducedMotion)assert.ok(await t.page.evaluate(()=>document.querySelector('#chat-log .sb-row').getBoundingClientRect().top>50),'from the first row');assert.equal((await t.page.evaluate(()=>window.lasted)).length,0,what);
   assert.deepEqual(await foot(t.page),[usd(sum(rows))]);assert.ok(await t.page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),what);await t.context.close()}
  {// Off: no total, no part asked for, nothing else
   const t=await open(todo(rows),null),asked=[];t.page.on('request',q=>asked.push(q.url()));await t.tap();await t.page.locator('#chat-log .sb-row').first().waitFor();await calm(t.page);
   assert.equal(await t.page.locator('.rv-all,.rv-foot').count(),0);assert.deepEqual(asked.filter(u=>/reveal/.test(u)),[]);assert.deepEqual(posts.filter(p=>p.action==='reveal_seen'),[]);await t.context.close()}
  console.log('The receipt and the saving: numbers, time, limits, a tap, still, off. All good.');
 }
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.close()}
