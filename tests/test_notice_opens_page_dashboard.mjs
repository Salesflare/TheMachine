import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A notice that leads to a page, a routine or a tab opens that place, however it is pressed: in the phone app (mobile/www/inject.js,
// by its tag: app_tag in machine/delivery/push.py makes it, tests/test_app_push.py) and in a browser (the real sw.js, by its
// address), with the dashboard on something else, on that kind of place already, or not open. Made-up pages and routines.
const root=new URL('..',import.meta.url),INJECT=readFileSync(new URL('mobile/www/inject.js',root),'utf8'),sw=readFileSync(new URL('sw.js',root),'utf8');
const dashboard=(await dashboardPage()).replace('__BASE__','/'),RID='ab12'.repeat(8),TODO='a1'.repeat(8),now=new Date().toISOString();
const pages={12:'Garden quotes',339:'AI visibility'},note=n=>({id:'note:'+n,title:pages[n],days:30,timed:false,undo:false,wants:null,read_at:now,gone:[],services:[],messages:[],blocks:[{key:'b1',type:'text',text:'Decide before January.'}]});
const todo={id:TODO,title:'Reply to the venue about the date',body:'They offer the 14th.',status:'pending',scope:'work',created_at:now,event_ids:[1]};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname,send=x=>res.end(JSON.stringify(x));
 res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(path==='/approval'){res.setHeader('Content-Type','text/html');res.end('<title>An approval</title>');return}
 if(path==='/sw.js'){res.setHeader('Content-Type','text/javascript');res.end(sw);return}
 if(path==='/api/status')return send({living_pages:true,suggestions:[todo],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
 if(path==='/api/routines')return send({routines:[],suggested:[]});
 if(path==='/api/action'){const {action,args:a={}}=JSON.parse(body||'{}');if(action==='card_chat')return send({session:true,status:'ok',active:false,cursor:'k',items:[]});if(action!=='living_page')return send({});
  if(a.op==='list')return send({items:Object.keys(pages).map(n=>({id:'note:'+n,name:pages[n],changed:now}))});
  return send({page:note(a.id.slice(5)),done:[],cannot:null,starts:[]})}
 res.statusCode=path.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
// [what, the phone's tag, the address in the browser, what is on the screen then]
const PLACES=[['a page','go-pages__339','#pages/339','page'],['a routine','go-routines__'+RID,'#routines/'+RID,'#routines'],['a skill that is off','go-learning--skills','#learning=skills','#feedback'],
 ['a passkey','ai-passkey','#settings/apps','#settings'],['a certificate','ai-certificate','#settings/apps','#settings'],['a task page','fleet-task-page-'+TODO,'#card='+TODO,'#task-'+TODO+'.flash']];
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const phone of [true,false]){
  const context=await browser.newContext({viewport:phone?{width:390,height:844}:{width:1440,height:900},isMobile:phone,hasTouch:phone,locale:'en-US'});
  await context.grantPermissions(['notifications'],{origin:base.slice(0,-1)});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const there=async(place,why)=>{const ok=place==='page'?page.waitForFunction(()=>!document.querySelector('#pages').hidden&&location.hash==='#pages/339'&&pagesShown?.id==='note:339'&&!!document.querySelector('#pages [data-key]')?.offsetHeight,null,{timeout:15000}):page.locator(place).waitFor({timeout:15000});
   await ok.catch(()=>{throw Error(`${phone?'phone':'computer'}, ${why}: ${place} is not on the screen, at ${page.url()}`)})};
  // Where they are when it is pressed: a to-do's chat, and another page
  const from={'a chat':async()=>{await page.evaluate(id=>{location.hash='chat='+id},TODO);await page.locator(`.chat-layout[data-chat="${TODO}"] .chat-title`).waitFor()},
   'another page':async()=>{await page.evaluate(()=>{location.hash='pages/12'});await page.waitForFunction(()=>pagesShown?.id==='note:12'&&!document.querySelector('#pages').hidden)}};
  await page.goto(base);await page.locator('#task-'+TODO).waitFor();
  const press={};
  if(phone)press['the phone app']=(tag)=>page.evaluate(`(${INJECT})(${JSON.stringify({base,tag})})`);
  await page.evaluate(async()=>{await navigator.serviceWorker.register('sw.js');await navigator.serviceWorker.ready});
  const worker=context.serviceWorkers()[0]||await context.waitForEvent('serviceworker');
  await worker.evaluate(()=>{self.opened=[];self.clients.openWindow=async u=>{opened.push(u)}});
  // The notice itself, shown as a push shows it, and pressed
  const shown=async hash=>{await worker.evaluate(async url=>{await self.registration.showNotification('Your page is ready.',{tag:'n',data:{url}});const [n]=await self.registration.getNotifications({tag:'n'});
   self.dispatchEvent(new NotificationEvent('notificationclick',{notification:n}))},base+hash)};
  press['the browser']=(tag,hash)=>shown(hash);
  for(const [way,tap] of Object.entries(press))for(const [what,tag,hash,place] of PLACES)for(const [where,go] of Object.entries(from)){await go();await tap(tag,hash);await there(place,`${what} from ${where}, ${way}`)}
  // A window on top, and the phone's side menu: they close. A form with something typed asks first, and stays on a no
  for(const [way,tap] of Object.entries(press)){await from['another page']();await page.evaluate(()=>palOpen());await page.locator('dialog[open]').first().waitFor();
   await tap('go-pages__339','#pages/339');await there('page','under a window, '+way);await page.waitForFunction(()=>!document.querySelector('dialog[open]'));
   if(phone){await from['another page']();await page.evaluate(()=>drawerOpen());await tap('go-pages__339','#pages/339');await there('page','under the side menu, '+way);assert.equal(await page.evaluate(()=>drawerIs()),false)}
   await from['another page']();await page.evaluate(()=>{const d=document.createElement('dialog');d.id='made-up';d.dataset.leave='';d.innerHTML='<input>';document.body.append(d);d.showModal()});
   await page.locator('#made-up input').fill('Half a sentence');const asked=[],no=d=>{asked.push(d.message());return d.dismiss()};page.on('dialog',no);await tap('go-pages__339','#pages/339');
   await page.waitForFunction(()=>location.hash==='#pages/339');await there('page','under a form, '+way);page.off('dialog',no);assert.equal(asked.length,1,'asked once, '+way);
   if(phone){page.on('dialog',no);await page.goBack();await page.waitForFunction(()=>new Promise(r=>setTimeout(()=>r(true))));page.off('dialog',no);assert.equal(asked.length,2,'Back asks once too')}
   assert.ok(await page.locator('#made-up').isVisible());await page.evaluate(()=>document.querySelector('#made-up').remove())}
  // On that page already: it stays there
  await press['the browser']('','#pages/339');await there('page','the page');await page.evaluate(()=>palOpen());await page.locator('dialog[open]').first().waitFor();await press['the browser']('','#pages/339');await page.waitForFunction(()=>!document.querySelector('dialog[open]'));await there('page','that page again');
  // Not open: the page loads with it in its address, as the app does (#chat=<tag>) and the browser
  for(const [what,tag,hash,place] of PLACES)for(const start of phone?[tag.startsWith('fleet')?hash:'#chat='+tag,hash]:[hash]){await page.goto('about:blank');await page.goto(base+start);await there(place,`${what} on a cold start, ${start}`)}
  // Only another page of the Machine is open, which hears nothing: a window of its own, at the page
  await page.goto(base+'approval');await shown('#pages/339');
  for(let n=0;!(await worker.evaluate(()=>opened.length));n++){assert.ok(n<200,'no window opened');await new Promise(r=>setTimeout(r,20))}
  assert.deepEqual(await worker.evaluate(()=>opened),[base+'#pages/339']);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('notices open their page ok');
