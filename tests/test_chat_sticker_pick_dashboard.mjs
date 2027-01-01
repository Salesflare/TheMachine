import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot's stickers behind the + in Chat (chat_sticker_pick, dashboard/main-chat-stickers.js), on a phone and a computer. Off: the + and a
// computer's file chooser as they were. Made-up messages. STICKER_SHOTS=dir saves the menu, the stickers and one sent at 390 and 1440, light and dark.
const all=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c','import sys,json;sys.path.insert(0,".");from machine import stickers as s;print(json.dumps([{"id":n,**s.shown(n)} for n in s.STICKERS]))'],
 {cwd:fileURLToPath(new URL('..',import.meta.url)),encoding:'utf8'}));
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),shots=process.env.STICKER_SHOTS,at=new Date().toISOString(),ID='d0d0d0d0d0d0d0d0',of=id=>{const {file,name}=all.find(s=>s.id===id);return {file,name}};
let on=true,lines,said,asked=[];
const fresh=()=>{said=[];asked=[];lines=[{who:'owner',text:'Is everything ready for the offsite?'},{who:'machine',text:'Yes. The hall is booked for Thursday, and Avery has the list of who eats what.'}].map((l,i)=>({id:i+1,ident:'line-'+i,at,via:'app',...l}))};
const card={id:ID,title:'Order the shelves',body:'They asked for the sizes.',status:'pending',scope:'work',created_at:at,event_ids:[1]};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const p=new URL(req.url,'http://fixture.invalid').pathname,json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(p==='/api/session')return json({csrf:'c'.repeat(64),cache_scope:SCOPE});
 if(p==='/api/status')return json({main_chat:true,robot_at_work:true,...(on?{chat_sticker_pick:all}:{}),first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
 if(p==='/api/events')return json([]);
 if(p==='/api/action'){const {action,args={}}=JSON.parse(body||'{}');
  if(action==='main_chat_view'){const mark='m'+lines.length;return json(args.mark===mark?{same:true,mark}:{lines,older:false,todos:{},thinking:false,working:null,mark})}
  if(action==='main_chat_say'){said.push(args);const n=lines.length;lines.push({id:n+1,ident:args.id,at,via:'app',who:'owner',text:'x',sticker:of(args.sticker)},{id:n+2,ident:'answer-'+args.id,at,via:'app',who:'machine',text:'x',sticker:of('love')})}
  if(action==='card_chat')return json({session:false,active:false,cursor:null,items:[{kind:'source',from:'Dana',via:'email',title:'Shelves',text:'Which sizes do you need?',at:Date.now()-6e4}]});
  return json({ok:true})}
 if(p.startsWith('/brand/')){asked.push(p);const file=await readFile(brandFile(p)).catch(()=>null);if(!file)res.statusCode=404;if(p.endsWith('.svg'))res.setHeader('Content-Type','image/svg+xml');res.end(file||'');return}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const open=async(width,colorScheme='light',hash='#chat')=>{fresh();const phone=width<600,context=await browser.newContext({viewport:{width,height:phone?844:900},isMobile:phone,hasTouch:phone,colorScheme,reducedMotion:'reduce',locale:'en-US',serviceWorkers:'block',deviceScaleFactor:shots?2:1}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));await page.goto(base+hash);if(hash==='#chat')await page.waitForSelector('#mc-log [data-line="2"]');
 return {context,page,phone,press:q=>phone?page.tap(q):page.click(q),shot:async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}-${colorScheme}.png`})}}};
const gone=(page,id)=>page.waitForSelector(id,{state:'detached'}),rows=page=>page.$$eval('#attach-menu [data-at]',l=>l.map(x=>x.dataset.at));
try{for(const [width,scheme] of shots?[[390,'light'],[390,'dark'],[1440,'light'],[1440,'dark']]:[[390,'dark'],[1440,'light']]){
  const {context,page,phone,press,shot}=await open(width,scheme);
  await press('[data-mc-attach]');await page.waitForSelector('#attach-menu[open]');
  assert.deepEqual(await rows(page),phone?['camera','photos','files','stickers']:['files','stickers']);await shot('menu');
  assert.deepEqual(asked.filter(p=>/sticker-/.test(p)),[],'no picture before they show');
  await (phone?page.touchscreen.tap(350,200):page.mouse.click(900,200));await gone(page,'#attach-menu');
  await press('[data-mc-attach]');await page.waitForSelector('#attach-menu[open]');await page.keyboard.press('Escape');await gone(page,'#attach-menu');
  const pick=async()=>{await press('[data-mc-attach]');await press('#attach-menu [data-at=stickers]');await page.waitForSelector('#sticker-pick[open]');await page.waitForFunction(()=>[...document.querySelectorAll('#sticker-pick img')].every(i=>i.complete&&i.naturalWidth));await page.evaluate(()=>Promise.all([...document.querySelectorAll('#sticker-pick img')].map(i=>i.decode())))};
  await pick();await shot('stickers');
  const d=await page.evaluate(()=>{const r=e=>e.getBoundingClientRect(),m=r(document.querySelector('#sticker-pick')),b=[...document.querySelectorAll('#sticker-pick button')],i=r(b[0].firstChild);
   return {inside:m.left>=8&&m.right<=innerWidth-8&&m.top>=8&&m.bottom<r(document.querySelector('[data-mc-attach]')).top,names:b.map(x=>x.firstChild.alt),size:[i.width,i.height],across:b.filter(x=>r(x).top===r(b[0]).top).length,down:new Set(b.map(x=>r(x).top)).size,whole:document.querySelector('#sticker-pick').scrollHeight<=document.querySelector('#sticker-pick').clientHeight,scrolls:document.querySelector('#sticker-pick').scrollWidth>document.querySelector('#sticker-pick').clientWidth}});
  assert.deepEqual(d,{inside:true,names:all.map(s=>s.name),size:[72,72],across:4,down:4,whole:true,scrolls:false});
  await page.keyboard.press('Escape');await gone(page,'#sticker-pick');
  // On a low screen they scroll in their own box
  if(phone){await page.setViewportSize({width,height:330});await pick();assert.deepEqual(await page.evaluate(()=>{const d=document.querySelector('#sticker-pick'),m=d.getBoundingClientRect();return [m.top>=8&&m.bottom<=innerHeight-8,d.scrollHeight>d.clientHeight,scrollY]}),[true,true,0]);
   await page.keyboard.press('Escape');await gone(page,'#sticker-pick');await page.setViewportSize({width,height:844})}
  await pick();await (phone?page.touchscreen.tap(350,120):page.mouse.click(1300,120));await gone(page,'#sticker-pick');assert.equal(said.length,0);
  // One tap sends it and closes; it stands on the owner's side, and the robot's under it
  await pick();await press('#sticker-pick [data-sticker=sad]');await gone(page,'#sticker-pick');
  await page.waitForFunction(()=>document.querySelectorAll('#mc-log .mc-sticker').length===2);
  assert.deepEqual(said.map(a=>[a.sticker,a.text,/^[\w-]{36}$/.test(a.id)]),[['sad',undefined,true]]);
  assert.deepEqual(await page.$$eval('#mc-log .mc-sticker',l=>l.map(i=>[i.closest('.chat-msg').classList.contains('you'),i.alt,i.getBoundingClientRect().width])),[[true,'Sad',120],[false,'Heart',120]]);
  await page.waitForFunction(()=>[...document.querySelectorAll('.mc-sticker')].every(i=>i.complete&&i.naturalWidth));await shot('sent');
  // Without a connection it stands there, nothing says he is thinking, and it goes once there is one, once
  await pick();await context.setOffline(true);await press('#sticker-pick [data-sticker=wave]');await page.waitForFunction(()=>mc.mine.some(m=>m.off));
  assert.equal(await page.evaluate(()=>mc.waits),false);assert.equal(said.length,1);await context.setOffline(false);await page.waitForFunction(()=>!mc.mine.length);
  assert.deepEqual(said.map(a=>a.sticker),['sad','wave']);
  // In a talk: as without them
  await page.evaluate(()=>{talk={main:true,state:'live'}});
  const at=await page.evaluate(()=>{const was=lazyRun,f={click:()=>{f.did=true}};let pickOf=null;const real=attachMenu;attachMenu=(a,b,c,e,p)=>{pickOf=p||null};attachOpen(document.querySelector('[data-mc-attach]'),f,()=>{},()=>0);attachMenu=real;return {pick:pickOf,file:!!f.did}});
  assert.deepEqual(at,{pick:null,file:!phone});await context.close()}
 // A to-do's chat has none
 {const {context,page,press}=await open(390,'light','#chat='+ID);await press('[data-chat-attach]');await page.waitForSelector('#attach-menu[open]');assert.deepEqual(await rows(page),['camera','photos','files']);await context.close()}
 // Off: nothing of it
 on=false;
 {const {context,page,press}=await open(390);await press('[data-mc-attach]');await page.waitForSelector('#attach-menu[open]');assert.deepEqual(await rows(page),['camera','photos','files']);await context.close()}
 {const {context,page,press}=await open(1440);const chooser=page.waitForEvent('filechooser');await press('[data-mc-attach]');await chooser;assert.equal(await page.locator('#attach-menu').count(),0);
  assert.notEqual(await page.$eval('[data-mc-attach] path',e=>e.getAttribute('d')),'M12 5v14M5 12h14');await context.close()}
 assert.deepEqual(errors,[])}
finally{await browser.close();server.close()}
console.log('ok');
