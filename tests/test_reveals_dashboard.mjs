import assert from 'node:assert/strict';
import {mkdirSync} from 'node:fs';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A Subscriptions to-do that is opened unrolls as a receipt, which stays until they go on and then becomes its list (flag `reveals`, dashboard/todos-reveal.js); Admin's Subscriptions tab the first time
// too (dashboard/admin-reveal.js). Every amount it shows at any moment is one of the
// list's or a sum of them, each currency for itself; a tap makes it whole, the next one goes on; with reduced motion it is whole at once; with a pick made, a second time or the flag off there is only the list. Made-up names and amounts.
// SHOTS=<folder> saves pictures at phone and desktop size, light and dark. FILM=<folder> the frames of FILM_OF (receipt, saving or admin) at 30 a second.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),{SHOTS,FILM,FILM_OF='receipt'}=process.env;
for(const d of [SHOTS,FILM])if(d)mkdirSync(d,{recursive:true});
const NAMES=[['Fieldkit Pro','40.00'],['Notely','12.00'],['Streamly','12.99'],['Canvasly Team','45.00'],['Meetloop','18.00'],['Huddlecast','15.99'],['Roomtone','14.00'],['Cloudvault Family','99.00','year'],['Pixelbarn','9.99'],['Tempo Radio','10.99'],['Inkwell Daily','8.00'],['Gridpress Hosting','120.00','year']];
const row=(n,[name,amount,period='month',currency='USD'],more={})=>({n,name,amount,currency,period,next:`2027-02-${String(2+n%26).padStart(2,'0')}`,change:null,area:'work',choice:null,event:null,link:null,reply:true,...more});
const todo=(rows,more={})=>({id:ID,title:'Subscriptions to review',body:'Keep or cancel each one. Nothing is sent or changed without your OK.',status:'pending',scope:'personal',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],source_line:'Source: your routine Subscriptions and trials',subs:{rows},...more});
const receipt=rows=>({kind:'receipt',rows:rows.slice(0,12).map(r=>r.n),more:rows.slice(12).map(r=>r.n),play:true});
// Admin's tab: the same names with a yearly cost, and what machine/store/reveals.py (admin) says of them
const payer=(id,list,more={})=>{const rows=list.map(([name,price,period='month'],i)=>({id:`c:${id}${i}`,kind:'subscription',name,supplier:name,price,currency:'USD',period,next:{day:`2027-01-${10+i%18}`,how:'worked out'},side:'personal',side_by:'mailbox',payer:id,year:Math.round(price*100)*(period==='year'?1:12),charges:[{on:'2026-12-05',total:price,currency:'USD',event:900+i,paid:true}],papers:[{event:900+i,role:'receipt',at:'2026-12-05'}]}));
 return {rows,group:{id,name:'',n:rows.length,currency:'USD',months:[],yearly:(rows.reduce((n,r)=>n+r.year,0)/100).toFixed(2),...more}}};
const adminPage=(...of)=>{const none={rows:[],n:0,groups:[],more:false};return {today:'2027-01-02',reading:null,bills:none,docs:{rows:[{id:'d:1',document:'voucher',name:'Harbor Books',supplier:'Harbor Books',ends:'2027-06-20',price:'50.00',currency:'USD',side:'personal',side_by:'mailbox',papers:[{event:990,role:'notice',at:'2026-10-02'}]}],n:1,more:false},way:none,maybe:none,back:none,all:{rows:[],next:null},subs:{rows:of.flatMap(x=>x.rows),n:9,more:false,groups:of.map(x=>x.group)}}};
const adminReveal=({rows,group:g})=>{const all=[...rows].sort((a,b)=>b.year-a.year),top=all.slice(0,12);let n=0;const add=list=>list.map(x=>((n+=x)/100).toFixed(2)),steps=g.past?add(g.months.map(m=>Math.round(m[1]*100))):add(top.map(r=>r.year));
 if(!g.past&&all.length>12)steps.push(g.yearly);return {payer:g.id,rows:top.map(r=>r.id),more:all.length-top.length,rest:0,past:!!g.past,steps}};
let card,reveals,flags={},posts=[],seen=false,admin=null;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({...flags,...(reveals?{reveals:{[ID]:{...reveals,play:reveals.play&&!seen}}}:{}),first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],facts:[],moved:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body||'{}');posts.push({action,args});if(action==='reveal_seen')seen=true;
  if(action==='admin_page'){res.end(JSON.stringify(args.op==='page'?{...admin.page,...(admin.reveal&&!seen?{reveal:admin.reveal}:{})}:{}));return}
  res.end(JSON.stringify({card_chat:{session:true,status:'ok',active:false,cursor:'k1',items:[]},subs_pick:{saved:true,choice:args?.choice,...(args?.choice==='cancel'?{draft:{to:'billing@canvasly.example',subject:'Cancel',body:'Please cancel it.',link:'https://canvasly.example/cancel'}}:{})}}[action]||{ok:true}));return}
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
// Admin, opened on its Subscriptions tab
const openAdmin=async(page,reveal,{robot=NEW,...more}={})=>{reveals=null;card=todo([]);flags={...robot,admin_page:true};posts=[];seen=false;admin={page,reveal};const context=await browser.newContext({...PHONE,deviceScaleFactor:SHOTS||FILM?2:1,locale:'en-US',timezoneId:'Europe/Brussels',serviceWorkers:'block',colorScheme:'light',...more}),p=await context.newPage();
 p.on('pageerror',e=>errors.push(e.message));return {page:p,context,go:ms=>p.clock.runFor(ms),to:tab=>p.goto(base+'#admin/'+tab)}};
const ends=page=>page.waitForFunction(()=>!document.querySelector('.rv-all')&&!document.documentElement.classList.contains('rv-on'),null,{timeout:8000});
const whole=page=>page.locator('.rv-all.rv-whole').waitFor({timeout:8000}),onward=page=>page.getByRole('button',{name:'Go through them'});
const calm=page=>page.evaluate(async()=>{for(let i=0;i<30;i++)await new Promise(requestAnimationFrame)}),opacity=(page,sel)=>page.evaluate(sel=>getComputedStyle(document.querySelector(sel)).opacity,sel);
const foot=page=>page.locator('.rv-foot b span').allInnerTexts(),usd=v=>new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}).format(v),last=page=>page.locator('.rv-sum b').innerText();
// Every text of the scene, at every frame
const WATCH=()=>{window.seenSums=[];window.seenRows=new Set;window.lasted=[];new MutationObserver(()=>{const b=document.querySelector('.rv-all');if(!b?.firstChild)return;if(!window.lasted.length)window.lasted.push(performance.now());if(window.lasted.length===1&&b.classList.contains('rv-whole'))window.lasted.push(performance.now());
  {const x=b.querySelector('.rv-sum b').textContent;if(window.seenSums.at(-1)!==x)window.seenSums.push(x)}for(const r of b.querySelectorAll('.rv-row'))window.seenRows.add(r.textContent)}).observe(document,{childList:true,subtree:true,characterData:true,attributes:true})};
const played=async(page,what)=>{await whole(page);const [sums,lines,lasted]=await page.evaluate(()=>[[...window.seenSums],[...window.seenRows],window.lasted]);assert.equal(lasted.length,2,what);return {sums,lines,ms:lasted[1]-lasted[0]}};
const MANY=Array.from({length:400},(_,i)=>['Service '+i,'10.00']);
try{
 if(FILM){
  const rows=FILM_OF==='saving'?[row(0,['Canvasly Team','24.00'],{area:'personal'})]:NAMES.map((x,i)=>row(i,x)),scheme={colorScheme:process.env.FILM_DARK?'dark':'light'},mine=payer('personal',NAMES);
  const t=FILM_OF==='admin'?await openAdmin(adminPage(mine),adminReveal(mine),scheme):await open(FILM_OF==='saving'?todo(rows,{title:'Do you still use Canvasly Team?',body:'It costs $24.00 a month.',subs:{rows,unopened:'2026-11-14'}}):todo(rows),FILM_OF==='saving'?{kind:'saving',rows:[0],more:[],play:true}:receipt(rows),{clock:true,...scheme}),{page}=t;let n=0;
  const film=async(ms,each)=>{const all=Math.round(ms/33.34);for(let i=0;i<all;i++){await each?.((i+1)/all);await t.go(i%3?33:34);await page.screenshot({path:`${FILM}/${String(n++).padStart(4,'0')}.png`})}};
  // A finger: a soft dot that comes, presses and goes
  const press=async button=>{const b=await button.boundingBox(),dot=u=>page.evaluate(([x,y,u])=>{let d=document.querySelector('#finger');if(!d){d=document.createElement('div');d.id='finger';document.body.append(d)}d.style.cssText=`position:fixed;z-index:999;pointer-events:none;left:${x-23}px;top:${y-23}px;width:46px;height:46px;border-radius:50%;background:rgb(110 110 118/.45);box-shadow:0 0 0 1.5px rgb(255 255 255/.5),0 2px 10px rgb(0 0 0/.18);opacity:${Math.min(1,u*1.6)};transform:translateY(${(1-u)*26}px) scale(${1.25-.35*u})`},[b.x+b.width/2,b.y+b.height/2+4,u]);
   await film(330,dot);await button.tap();await film(300,u=>dot(1-u))};
  if(FILM_OF==='admin'){await page.clock.install();await t.to('docs');await page.locator('#pu-tabs').waitFor();await page.waitForFunction(()=>typeof rv!=='undefined'&&rv.warm===true);await page.clock.pauseAt(new Date(Date.now()+5000));await film(500);await press(page.locator('[data-pu-tab="subs"]'))}
  else{await page.clock.pauseAt(new Date(Date.now()+5000));await film(500);await press(t.link)}
  for(let i=0;!await page.locator('.rv-whole').count();i++){assert.ok(i<120,'it never came');await film(34)}
  await film(2600);
  if(FILM_OF==='saving'){await press(page.getByRole('button',{name:'Cancel it'}).first());await film(2200)}else{await press(onward(page));await film(1900)}
 }else if(SHOTS){
  const rows=NAMES.map((x,i)=>row(i,x)),one=[row(0,['Canvasly Team','24.00'],{area:'personal'})],mine=payer('personal',NAMES),work=payer('work:Bluebird',NAMES.slice(0,6).map(([n,p,e])=>[n+' Business',(p*3).toFixed(2),e]),{name:'Bluebird'});
  for(const [size,at] of [['phone',{}],['small',{viewport:{width:360,height:640}}],['desk',{...DESK,isMobile:false,hasTouch:false}]])for(const scheme of ['light','dark'])for(const [name,start,when,then] of [
   ['receipt',async o=>{const t=await open(todo(rows),receipt(rows),o);t.start=t.tap;return t},[300,1200],onward],
   ['saving',async o=>{const t=await open(todo(one,{title:'Do you still use Canvasly Team?',body:'It costs $24.00 a month.',subs:{rows:one,unopened:'2026-11-14'}}),{kind:'saving',rows:[0],more:[],play:true},o);t.start=t.tap;return t},[1000],p=>p.getByRole('button',{name:'Cancel it'}).first()],
   ['old',async o=>{const t=await open(todo(rows.slice(0,6)),receipt(rows.slice(0,6)),{...o,robot:{}});t.start=t.tap;return t},[],onward],
   ['admin',async o=>{const t=await openAdmin(adminPage(mine,work),adminReveal(work),o);await t.page.clock.install();await t.to('docs');await t.page.waitForFunction(()=>typeof rv!=='undefined'&&rv.warm===true);t.start=()=>t.page.locator('[data-pu-tab="subs"]').click();return t},[1000],onward]]){
   const t=await start({clock:true,colorScheme:scheme,...at}),{page}=t,shot=x=>page.screenshot({path:`${SHOTS}/${name}-${size}-${scheme}-${x}.png`});await page.clock.pauseAt(new Date(Date.now()+5000));await t.start();
   for(let i=0;!await page.locator('.rv-in').count();i++){if(i>60)break;await t.go(16)}if(!await page.locator('.rv-in').count()){console.log('no room',name,size);await shot('none');await t.context.close();continue}
   let was=0;for(const ms of when){await t.go(ms-was);was=ms;await shot(ms)}await t.go(3500);await shot('whole');
   const button=then(page);await button.click();if(name==='saving'){await t.go(600);await shot('pressed')}else{for(const ms of [100,100,100]){await t.go(ms);await shot('land'+(was+=ms))}await t.go(800)}await shot('end');await t.context.close()}
 }else{
  const rows=NAMES.map((x,i)=>row(i,x)),cents=r=>Math.round(r.amount*100)*(r.period==='year'?1:12),sum=list=>list.reduce((n,r)=>n+cents(r),0)/100;
  const one=[row(0,['Canvasly Team','24.00'],{area:'personal'})],saving=()=>[todo(one.map(r=>({...r})),{title:'Do you still use Canvasly Team?',body:'It costs $24.00 a month.',subs:{rows:one.map(r=>({...r})),unopened:'2026-11-14'}}),{kind:'saving',rows:[0],more:[],play:true}];
  const play=async(t,what)=>{await t.page.evaluate(WATCH);await t.tap();return played(t.page,what)};
  // The receipt, with each robot there can be. Every total it shows is a sum of the rows before it, and the last one is the list's own
  for(const robot of [NEW,{robot_at_work:true,robot_moods:true,robot_alive:true},{}]){
   const t=await open(todo(rows),receipt(rows),{robot}),{sums,lines,ms}=await play(t,'receipt'),may=new Set(['',...Array.from({length:13},(_,n)=>usd(sum(rows.slice(0,n))))]);
   assert.deepEqual(sums.filter(x=>!may.has(x)),[]);assert.ok(ms>900&&ms<3500,`it took ${ms} ms`);
   assert.equal(lines.length,12);for(const [i,r] of rows.entries())assert.equal(lines[i],`${r.name}${usd(r.amount)} a ${r.period}`);assert.deepEqual(posts.filter(p=>p.action==='reveal_seen').map(p=>p.args),[{suggestion_id:ID}]);
   // It stays, and nothing moves it. The list's words are there, and the button comes right before them for the keyboard
   await calm(t.page);assert.equal(await last(t.page),usd(sum(rows)));assert.equal(await opacity(t.page,'#chat-log'),'0');assert.equal(await t.page.locator('#chat-log .sb-row b').count(),12);
   assert.ok(await t.page.evaluate(()=>{const b=document.querySelector('.rv-acts button'),l=document.querySelector('#chat-log');return !b.closest('[aria-hidden]')&&!!(b.compareDocumentPosition(l)&4)}),'its place');
   const b=await onward(t.page).boundingBox();assert.ok(b.y+b.height<=844&&b.y>100,'the button is in sight');
   await onward(t.page).tap();await ends(t.page);assert.deepEqual(await foot(t.page),[usd(sum(rows))]);
   assert.deepEqual(await t.page.locator('#chat-log .sb-row b').allInnerTexts(),rows.map(r=>r.name));
   // It arrives at the list's first row, with the total in sight
   await calm(t.page);const seen=sel=>t.page.evaluate(sel=>{const r=document.querySelector('#chat-log '+sel).getBoundingClientRect();return r.top>=50&&r.bottom<=innerHeight-90},sel);assert.ok(await seen('.sb-row'),'the first row');assert.ok(await seen('.rv-foot'),'the total');
   assert.equal(await t.page.locator('#chat-log [style*="opacity"],#chat-log [style*="translate"]').count(),0);assert.equal(await opacity(t.page,'#chat-log'),'1');
   // Cancel one: its buttons work, and the total is without it. Opened again: no second time
   await t.page.locator('#chat-log .sb-row').first().getByRole('button',{name:'Cancel it'}).tap();await t.page.waitForFunction(x=>document.querySelector('.rv-foot b span').textContent===x,usd(sum(rows.slice(1))));
   await t.page.evaluate(()=>{location.hash=''});await t.link.waitFor();await t.tap();await t.page.locator('.rv-foot').waitFor();await calm(t.page);assert.equal(await t.page.locator('.rv-all').count(),0);
   await t.context.close()}
  // Its own clock: whole within 2 seconds, for the largest receipt and for a saving; and then it is still there a minute later
  for(const [what,[c,r]] of [['400 rows',(()=>{const many=MANY.map((x,i)=>row(i,x));return [todo(many),receipt(many)]})()],['saving',saving()]]){
   const t=await open(c,r,{clock:true});await t.page.clock.pauseAt(new Date(Date.now()+5000));await t.tap();await t.shown();
   await t.go(700);assert.equal(await t.page.locator('.rv-whole').count(),0,what);if(what!=='saving')assert.equal(await t.page.locator('.rv-more').innerText(),'and 388 more');
   await t.go(1300);assert.equal(await t.page.locator('.rv-whole').count(),1,what);await t.go(60000);assert.equal(await t.page.locator('.rv-whole').count(),1,what);assert.equal(await last(t.page),what==='saving'?'$0.00':'$48,000.00');await t.context.close()}
  {// A saving: a month at a time up to the year, then nothing left; and under it the list's own two buttons, which do there what they do in the list
   const t=await open(...saving()),{sums}=await play(t,'saving'),acts=t.page.locator('.rv-acts');assert.deepEqual(sums.filter(x=>x&&!Array.from({length:13},(_,n)=>usd(24*n)).includes(x)),[]);assert.equal(sums.at(-1),'$0.00');assert.ok(sums.includes('$288.00'));
   assert.deepEqual(await acts.getByRole('button').allInnerTexts(),['Keep','Cancel it']);await acts.getByRole('button',{name:'Keep'}).tap();await acts.getByText('Kept').waitFor();assert.equal(await last(t.page),'$288.00');
   await acts.getByRole('button',{name:'Undo'}).tap();await acts.getByRole('button',{name:'Cancel it'}).waitFor();assert.equal(await last(t.page),'$0.00');
   await acts.getByRole('button',{name:'Cancel it'}).tap();await acts.getByText('Canceling').waitFor();assert.equal(await last(t.page),'$0.00');assert.equal(await acts.getByRole('button',{name:'Undo'}).count(),1);
   assert.deepEqual(posts.filter(p=>p.action==='subs_pick').map(p=>p.args.choice),['keep',null,'cancel']);assert.equal(await t.page.locator('.rv-whole').count(),1);
   await t.page.locator('.rv-paper').tap();await ends(t.page);assert.match(await t.page.locator('#chat-log .sb-row').innerText(),/Canceling/);await t.context.close()}
  {// Two currencies: two totals, never one. Rows that don't count are said, not hidden
   const mixed=[...rows.slice(0,4),row(4,['Tonarium','9.50','month','EUR']),row(5,['Lumen','19.00','month','EUR']),row(6,['Old Gazette','7.00'])],t=await open(todo(mixed),receipt(mixed.slice(0,6)));
   const {sums}=await play(t,'mixed'),eur=v=>new Intl.NumberFormat('en-US',{style:'currency',currency:'EUR'}).format(v);assert.equal(sums.at(-1),`${usd(sum(rows.slice(0,4)))}\n${eur(342)}`);
   await onward(t.page).tap();await ends(t.page);assert.deepEqual(await foot(t.page),[usd(sum(rows.slice(0,4))),eur(342)]);assert.match(await t.page.locator('.rv-foot small').innerText(),/^1 on the list isn’t in this total$/);await t.context.close()}
  {// A tap while it unrolls: the whole receipt, not the list. The next one goes on, and presses nothing under it
   const t=await open(todo(rows),receipt(rows),{clock:true});await t.page.clock.pauseAt(new Date(Date.now()+5000));await t.tap();await t.shown();await t.go(400);assert.equal(await t.page.locator('.rv-whole').count(),0);
   await t.page.touchscreen.tap(195,420);await t.go(40);assert.equal(await t.page.locator('.rv-whole').count(),1);assert.equal(await last(t.page),usd(sum(rows)));await t.go(2000);
   await t.page.touchscreen.tap(195,420);await t.go(600);assert.equal(await t.page.locator('.rv-all').count(),0);assert.equal(posts.filter(p=>p.action==='subs_pick').length,0);assert.equal(await opacity(t.page,'#chat-log'),'1');await t.context.close()}
  {// A scroll goes on too, and the scroll that made it whole doesn't. The keyboard: Tab leaves it, Enter on its button goes on. Away and back: the list
   const desk={...DESK,isMobile:false,hasTouch:false,clock:true},begin=async()=>{const t=await open(todo(rows),receipt(rows),desk);await t.page.clock.pauseAt(new Date(Date.now()+5000));await t.tap();await t.shown();return t},there=(t,n,what)=>t.page.locator('.rv-all').count().then(x=>assert.equal(x,n,what));
   let t=await begin(),turned=0;const wheel=async()=>{await t.page.mouse.wheel(0,60);await t.page.waitForFunction(n=>window.turned>=n,++turned)};await t.page.evaluate(()=>{window.turned=0;addEventListener('wheel',()=>window.turned++)});
   await t.page.mouse.move(700,450);await t.go(300);await wheel();await t.go(40);assert.equal(await t.page.locator('.rv-whole').count(),1);await wheel();await t.go(600);await there(t,1,'the same scroll');await wheel();await t.go(600);await there(t,0,'a scroll');await t.context.close();
   t=await begin();await t.go(2200);await t.page.keyboard.press('Tab');await there(t,1,'Tab');await onward(t.page).focus();await t.page.keyboard.press('Enter');await t.go(600);await there(t,0,'Enter');await t.context.close();
   t=await begin();await t.go(2200);await onward(t.page).focus();await t.page.keyboard.press('Tab');await t.go(600);await there(t,0,'into the list');await t.context.close();
   t=await begin();await t.go(2200);await t.page.evaluate(()=>{location.hash=''});await t.go(100);await there(t,0,'away');await t.link.click();await t.go(300);await t.page.locator('#chat-log .rv-foot').waitFor();await there(t,0,'and back');assert.equal(await opacity(t.page,'#chat-log'),'1');await t.context.close()}
  {// Reduced motion: whole at once, and the list at once
   const t=await open(todo(rows),receipt(rows),{reducedMotion:'reduce'}),{sums}=await play(t,'still');assert.deepEqual(sums.filter(Boolean),[usd(sum(rows))]);await calm(t.page);await onward(t.page).tap();assert.equal(await t.page.locator('.rv-all').count(),0);assert.deepEqual(await foot(t.page),[usd(sum(rows))]);
   assert.ok(await t.page.evaluate(()=>document.querySelector('#chat-log .sb-row').getBoundingClientRect().top>50),'from the first row');await t.context.close()}
  {// A low screen: fewer rows and closer, the same total, the button in sight. No room at all: the list
   for(const [height,n] of [[640,1],[400,0]]){const t=await open(todo(rows),receipt(rows),{viewport:{width:360,height}});await t.tap();await t.page.locator('#chat-log .rv-foot').waitFor();if(n){await whole(t.page);const b=await onward(t.page).boundingBox(),c=await t.page.locator('.rv-bot').boundingBox();assert.ok(b.y+b.height<=height&&c.y>=40,JSON.stringify([b,c]));const all=await t.page.locator('.rv-row').allInnerTexts(),more=+all.at(-1).match(/^and (\d+) more$/)[1];assert.equal(all.length-1+more,12);assert.equal(await last(t.page),usd(sum(rows)))}else{await ends(t.page);assert.equal(posts.filter(p=>p.action==='reveal_seen').length,0);assert.equal(await opacity(t.page,'#chat-log'),'1')}await t.context.close()}}
  // Only the list and its total: a pick made, not now. Nothing wider than the phone
  for(const [what,c,r] of [['a pick made',todo([{...rows[0],choice:'keep'},...rows.slice(1)]),receipt(rows)],['not now',todo(rows),{...receipt(rows),play:false}]]){
   const t=await open(c,r);await t.page.evaluate(WATCH);await t.tap();await t.page.locator('.rv-foot').waitFor();await calm(t.page);assert.equal((await t.page.evaluate(()=>window.lasted)).length,0,what);
   assert.deepEqual(await foot(t.page),[usd(sum(rows))]);assert.ok(await t.page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),what);await t.context.close()}
  {// Off: no total, no part asked for, nothing else
   const t=await open(todo(rows),null),asked=[];t.page.on('request',q=>asked.push(q.url()));await t.tap();await t.page.locator('#chat-log .sb-row').first().waitFor();await calm(t.page);
   assert.equal(await t.page.locator('.rv-all,.rv-foot').count(),0);assert.deepEqual(asked.filter(u=>/reveal/.test(u)),[]);assert.deepEqual(posts.filter(p=>p.action==='reveal_seen'),[]);await t.context.close()}

  // Admin's Subscriptions tab. It ends at the very total the tab has, and lands there
  const months=Array.from({length:12},(_,i)=>[`2026-${String(i+1).padStart(2,'0')}`,`${200+i*7}.40`]),past=months.reduce((n,m)=>n+Math.round(m[1]*100),0)/100;
  const mine=payer('personal',NAMES),big=payer('work:Bluebird',MANY,{name:'Bluebird'}),paid=payer('personal',NAMES,{months,past:past.toFixed(2),monthly:'240.00'}),round=v=>usd(Math.round(v)).replace('.00','');
  for(const [what,of,total] of [['a year',[mine],mine.group.yearly],['400 rows, two payers',[mine,big],'48000.00'],['what was paid',[paid],past]]){
   const from=of.at(-1),t=await openAdmin(adminPage(...of),adminReveal(from));await t.page.addInitScript(WATCH);await t.to('subs');const {sums,lines,ms}=await played(t.page,what),may=new Set(['$0',...adminReveal(from).steps.map(round)]);
   assert.deepEqual(sums.filter(x=>x&&!may.has(x)),[],what);assert.equal(await last(t.page),round(total),what);assert.ok(ms<3500,`it took ${ms} ms`);assert.equal(lines.length,of.length>1?13:12);if(of.length>1)assert.equal(lines.at(-1),'and 388 more');
   assert.match(await t.page.locator('.rv-head b').innerText(),of.length>1?/Bluebird/:/Personal/);assert.deepEqual(posts.filter(p=>p.action==='reveal_seen').map(p=>p.args),[{admin:true}]);
   const sumsThere=await t.page.locator('.pu-sum').allTextContents();assert.equal(sumsThere.filter(x=>x.includes(round(total))).length,1,`${what}: ${sumsThere}`);assert.ok(await t.page.locator('#pu-tabs [aria-selected="true"]').isVisible());
   await onward(t.page).tap();await ends(t.page);assert.equal(await opacity(t.page,'#pu-list'),'1');assert.equal(await t.page.locator('#pu-list [style*="opacity"]').count(),0);assert.ok(await t.page.evaluate(()=>{const r=[...document.querySelectorAll('.pu-sum')].at(-1).getBoundingClientRect();return r.top>0&&r.bottom<innerHeight}),'the total in sight');
   await t.page.reload();await t.page.locator('.pu-sum').first().waitFor();await calm(t.page);assert.equal(await t.page.locator('.rv-all').count(),0,'once');await t.context.close()}
  {// First on another tab: only when Subscriptions is opened. Another tab while it stays: that tab, at once
   const t=await openAdmin(adminPage(mine),adminReveal(mine));await t.to('docs');await t.page.waitForFunction(()=>typeof rv!=='undefined'&&rv.warm===true);await calm(t.page);assert.equal(await t.page.locator('.rv-all').count(),0);
   await t.page.locator('[data-pu-tab="subs"]').tap();await whole(t.page);await t.page.locator('[data-pu-tab="docs"]').tap();await ends(t.page);assert.equal(await opacity(t.page,'#pu-list'),'1');await t.context.close()}
  {// Off, or not its time: the tab as it always was
   const t=await openAdmin(adminPage(mine),null),asked=[];t.page.on('request',q=>asked.push(q.url()));await t.to('subs');await t.page.locator('.pu-sum').waitFor();await calm(t.page);assert.equal(await t.page.locator('.rv-all').count(),0);assert.deepEqual(asked.filter(u=>/reveal/.test(u)),[]);assert.deepEqual(posts.filter(p=>p.action==='reveal_seen'),[]);await t.context.close()}
  console.log('The receipt and the saving: numbers, time, limits, a tap, it stays, still, Admin, off. All good.');
 }
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.close()}
