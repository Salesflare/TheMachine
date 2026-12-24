import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {execFileSync} from 'node:child_process';
import {isDeepStrictEqual} from 'node:util';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The setup to-do at the top of To-dos (dashboard/setup-card.js): one small card, "Get more out of The Machine", a row per
// step (the phone app, the desktop app, notifications, WhatsApp, installing from the browser on a computer without the
// desktop app, another account, more connections, then what
// setup left out), at most 5, each with one button that does the step, ticked once done, closed for good with its ×
// (setup_dismiss, kept on the Machine so every device agrees). Open steps come first: a done row only fills a slot no
// open step needs. Rows show only where they apply. From the first visit,
// once the first look is done; never in a frame but the site's demo. Settings, General, This device keeps the controls.
// The browser's install, permission and push parts are stand-ins here. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
// Real codes for the store links (machine/qr.py, as assistant.phone_app_nudge makes them)
const codes=JSON.parse(execFileSync('python3',['-c','import json;from machine import qr;print(json.dumps([qr.encode(u) for u in ("https://apps.example.test/ios","https://play.example.test/android","https://example.test/app")]))'],{cwd:new URL('..',import.meta.url)}).toString());
const STORE={ios:'https://apps.example.test/ios',android:'https://play.example.test/android',phones:0,qr_ios:codes[0],qr_android:codes[1]};
const FRESH={closed:false,dismissed:[],phones:0,whatsapp:false,calendar:true,mail_accounts:1,add:'google',more:false,memory:true};  // the import row: test_memory_import_dashboard.mjs
let setupHints=[],phoneStore=STORE,setup={...FRESH},manage='https://app.example.test/setup',firstLook=null,desktop=null;
let connectors=[{id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'}];
const status=()=>({suggestions:[{id:'ab'.repeat(8),title:'Reply to Robin about the garden plan',body:'Robin asked for the dates.',status:'pending',scope:'personal',created_at:now,event_ids:[1]}],
 promises:[],connectors,suggestion_counts:{pending:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:firstLook||{runs:[]},
 setup_hints:setupHints,phone_app_store:phoneStore,setup_card:setup,desktop_app:desktop,...(manage?{manage_url:manage}:{})});
const actions=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/frame'){res.setHeader('Content-Type','text/html');res.end('<!doctype html><iframe src="/" style="width:1200px;height:800px"></iframe>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/push-key'){res.end(JSON.stringify({key:'B'+'A'.repeat(86)}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);if(r.action!=='todo_ready')actions.push(r);
  // the Machine keeps a closed row (assistant.setup_dismiss): every device gets it with its next state
  // the sources to add, with the two sources the setup to-do opens there
  if(r.action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:manage||null,paired:!manage,sources:[{name:'whatsapp',label:'WhatsApp',service:'whatsapp',hosted_signin:'whatsapp',what:'Your chats.'},
   {name:'google',label:'Google',service:'gmail',hosted_signin:'google',what:'Mail and calendar.'},{name:'microsoft',label:'Microsoft',service:'outlook',hosted_signin:'microsoft',what:'Mail and calendar.'}]}));return}
  if(r.action==='setup_restore'){const step=r.args.step;setup=step==='all'?{...setup,closed:false,dismissed:[]}:step==='card'?{...setup,closed:false}:{...setup,dismissed:setup.dismissed.filter(x=>x!==step)};res.end(JSON.stringify({setup_card:setup}));return}
  if(r.action==='setup_dismiss'){const step=r.args.step;setup=step==='card'?{...setup,closed:true}:{...setup,dismissed:[...new Set([...setup.dismissed,step])].sort()};res.end(JSON.stringify({setup_card:setup}));return}
  res.end(JSON.stringify(r.action==='push_test'?{sent:true}:{subscribed:r.action==='push_subscribe'}));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2)$/.test(url.pathname)){try{const f=await readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url));res.setHeader('Content-Type',url.pathname.endsWith('.png')?'image/png':url.pathname.endsWith('.webp')?'image/webp':'font/woff2');res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const UA={
 chrome:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
 android:'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36',
 iphone:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1',
 ipad:'Mozilla/5.0 (iPad; CPU OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1',
 firefox:'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:144.0) Gecko/20100101 Firefox/144.0',
 phoneApp:'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36 TheMachineApp/1',
 mac:'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
 linux:'Mozilla/5.0 (X11; Linux x86_64; rv:144.0) Gecko/20100101 Firefox/144.0',
 chromebook:'Mozilla/5.0 (X11; CrOS x86_64 14541.0.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'};
// The desktop app as the Machine hands it to a browser with this User-Agent (machine/delivery/desk.py app). The tests
// above the desktop app's own run with a Chromebook's (no desktop app for it), where installing from the browser is the
// computer's row; the status for the others is set per test.
const deskApp=ua=>JSON.parse(execFileSync('python3',['-c','import json,sys;from machine.delivery import desk;print(json.dumps(desk.app(sys.argv[1])))',UA[ua]],{cwd:new URL('..',import.meta.url)}).toString());
UA.windows=UA.chrome;const NO_DESK=deskApp('chromebook');desktop=NO_DESK;
// The browser's side, made up: permission, a push subscription, display mode, related apps, and what was asked.
function fakeBrowser(o){
 const log=window.__log=[];
 if(!o.fresh)try{sessionStorage.setItem('device-session',String(Date.now()-120000))}catch{}
 if(o.demo){for(const [owner,name] of [[Navigator.prototype,'serviceWorker'],[window,'PushManager'],[window,'Notification']])try{delete owner[name]}catch{}}
 if(o.noPush){try{delete window.PushManager;delete window.Notification}catch{}}
 if(o.noInstall){try{delete Window.prototype.onbeforeinstallprompt;delete window.onbeforeinstallprompt}catch{}}
 if(window.Notification){let p=o.perm||'default';Object.defineProperty(Notification,'permission',{configurable:true,get:()=>p});
  Notification.requestPermission=async()=>{log.push('requestPermission');if(p==='default')p=o.answer||'granted';return p}}
 const sub=()=>({endpoint:'https://push.example/device-1',toJSON(){return {endpoint:this.endpoint,keys:{p256dh:'B'+'x'.repeat(86),auth:'y'.repeat(22)}}},unsubscribe:async()=>{log.push('unsubscribe');current=null;return true}});
 let current=o.sub?sub():null;
 const reg={pushManager:{getSubscription:async()=>current,subscribe:async()=>{log.push('subscribe');current=sub();return current}}};
 if(navigator.serviceWorker)navigator.serviceWorker.register=async()=>reg;
 const mm=window.matchMedia.bind(window);
 window.matchMedia=q=>{const m=/display-mode: ([\w-]+)/.exec(q);return m?{matches:o.mode===m[1],media:q,addEventListener(){},removeEventListener(){},addListener(){},removeListener(){}}:mm(q)};
 if('related' in o)navigator.getInstalledRelatedApps=async()=>o.related?[{platform:'webapp',url:location.origin+'/manifest.webmanifest'}]:[];
 if(o.iosApp)Object.defineProperty(navigator,'standalone',{configurable:true,value:true});
 if(o.desktopApp)Object.defineProperty(window,'machineDesktop',{value:Object.freeze({version:1})});
 if(o.blockStorage)for(const m of ['getItem','setItem','removeItem']){const real=Storage.prototype[m];Storage.prototype[m]=function(k,...v){if(/^(nudge|device|push-off|app-installed)/.test(k))throw new DOMException('blocked','SecurityError');return real.call(this,k,...v)}}
 window.__installPrompt=(outcome='accepted')=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=async()=>{log.push('prompt')};e.userChoice=Promise.resolve({outcome});dispatchEvent(e)};
}
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const open=async({width=1440,height=900,ua='chrome',scheme='dark',url=base,...o}={})=>{const mobile=width<600,touch=o.touch??mobile;
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile&&touch,hasTouch:touch,userAgent:UA[ua],colorScheme:scheme,locale:'en-US'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.addInitScript(fakeBrowser,o);
 const page=await context.newPage();page.on('pageerror',e=>errors.push(ua+' '+width+': '+e.message));
 await page.goto(url);if(url===base){await page.locator('#task-'+'ab'.repeat(8)).waitFor();await ready(page)}return {context,page}};
const ready=page=>page.waitForFunction(()=>(devicePush.checked||!pushOK)&&(!navigator.getInstalledRelatedApps||document.readyState==='complete')).then(()=>page.waitForTimeout(100));
// The setup to-do as shown: whether it is, its title line, and each row [step, label, button]
const card=page=>page.evaluate(()=>{const el=document.querySelector('#setup-card');const shown=!!el&&!el.hidden&&el.getBoundingClientRect().height>0;
 return {shown,head:shown?el.querySelector('.setup-head').innerText.replace(/\s+/g,' ').trim():'',
  rows:shown?[...el.querySelectorAll('.setup-row')].map(r=>[r.dataset.step,r.querySelector('.setup-label').textContent,r.querySelector('.setup-go').textContent]):[]}});
const steps=async page=>(await card(page)).rows.map(r=>r[0]);
const asked=page=>page.evaluate(()=>window.__log);
const stored=(page,k)=>page.evaluate(k=>{const v=localStorage.getItem(k);try{return JSON.parse(v)}catch{return v}},k);
const settings=async page=>{await page.evaluate(()=>showSettings('general'));await page.locator('#device-app').waitFor({state:'attached'});
 return page.evaluate(()=>{const row=id=>{const r=document.querySelector(id);return r.hidden?null:r.innerText.replace(/\s+/g,' ').trim()};
  const vis=s=>{const e=document.querySelector(s);return !!e&&!e.hidden&&e.getBoundingClientRect().height>0};
  return {help:['#device-app','#device-push'].map(id=>document.querySelector(id+' a.learn')?.href),app:row('#device-app'),push:row('#device-push'),toggle:vis('#push-toggle'),test:vis('#push-test'),theme:vis('#theme-toggle'),
   order:[...document.querySelector('#device-app').parentElement.children].map(e=>e.id||e.querySelector('[id]')?.id)}})};
const shot=async(page,name,sel)=>{if(!shots)return;if(sel)await page.locator(sel).evaluate(e=>scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-120)));else await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(150);await page.screenshot({path:`${shots}/${name}.png`})};
const actionNames=()=>actions.map(a=>a.action).filter(n=>n!=='voice_status');  // Settings, General reads voice input's state
const reset=()=>{setupHints=[];phoneStore=STORE;setup={...FRESH};manage='https://app.example.test/setup';firstLook=null;desktop=NO_DESK;actions.length=0};
const fits=async(page,why)=>assert.ok(await page.evaluate(()=>{const c=document.querySelector('#setup-card').getBoundingClientRect();return document.documentElement.scrollWidth<=innerWidth&&c.left>=0&&c.right<=innerWidth}),why+': fits the screen');
const opened=page=>page.evaluate(()=>{window.__opened=[];window.open=(u,...r)=>{window.__opened.push([u,...r]);return null}});
const copy=/—|^You/m;
// What the page sent the Machine. A × or Show again changes the card at once and posts after it, so the card can be
// drawn before the post arrives here: wait a moment for it (a busy computer is slower) instead of reading too early.
const sent=async(got,want,why)=>{for(const end=Date.now()+5000;Date.now()<end&&!isDeepStrictEqual(got(),want);)await new Promise(r=>setTimeout(r,25));assert.deepEqual(got(),want,why)};
const dismissed=()=>actions.filter(a=>a.action==='setup_dismiss');
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // Opened by the desktop robot (?desk=): the page says which browser is on its computer, with its push once it is on
 // (machine/delivery/desk.py). The address is clean again; anything else says nothing.
 {reset();setup={...FRESH,dismissed:['phone']};const desk='a1'.repeat(16),says=()=>actions.filter(a=>a.action==='push_desk').map(a=>a.args);
  const {context,page}=await open({url:base+'?desk='+desk+'#settings/general'});await page.waitForFunction(()=>devicePush.checked);
  await sent(says,[{desk,endpoint:''}],'no notifications here: said so');
  assert.deepEqual(await page.evaluate(()=>[location.search,location.hash]),['','#settings/general']);
  await page.evaluate(()=>pushEnable());const endpoint=await page.evaluate(()=>devicePush.sub.endpoint||'');
  await sent(says,[{desk,endpoint:''},{desk,endpoint}],'on: which one');
  await page.evaluate(()=>lazyPart('settings').then(()=>pushDisable()));await sent(()=>says().length,3,'off: none again');await context.close()}
 {reset();const {context,page}=await open({url:base+'?desk=nope'});await page.waitForFunction(()=>devicePush.checked);
  await page.evaluate(()=>fleetPost('push_test',{}));  // sent after anything the page said by itself
  assert.deepEqual(actions.map(a=>a.action).filter(a=>a.startsWith('push_')),['push_test']);await context.close()}
 // The command palette's actions, in one place.
 {reset();const {context,page}=await open();
  assert.deepEqual(await page.evaluate(()=>window.deviceActions.map(a=>[a.id,a.label])),[['install-app','Install app'],['push-on','Turn on notifications'],['push-test','Send test notification']]);
  const pal=()=>page.evaluate(()=>actsFor(kbCtx()).filter(a=>a.group==='Actions').map(a=>a.id).filter(id=>window.deviceActions.some(d=>d.id===id)));
  assert.deepEqual(await pal(),['push-on']);
  await page.evaluate(()=>__installPrompt());assert.deepEqual(await pal(),['install-app','push-on']);
  await context.close()}

 // A computer (Chromium), hosted, nothing done: from the first visit, one card above the to-dos with five rows in order.
 for(const scheme of ['light','dark']){reset();
  const {context,page}=await open({scheme});await page.evaluate(()=>__installPrompt());
  const c=await card(page);assert.ok(c.shown);
  assert.equal(c.head,'Get more out of The Machine 5 steps left');
  assert.deepEqual(c.rows,[['phone','Get the phone app','Get it'],['push','Turn on notifications','Turn on'],['whatsapp','Connect WhatsApp','Connect'],
   ['install','Install on this computer','Install'],['account','Add another email account','Add']],'at most 5, in order: more connections waits');
  assert.doesNotMatch(c.head+c.rows.flat().join(' '),copy);
  assert.deepEqual(await asked(page),[],'nothing is asked before a tap');
  const box=await page.evaluate(()=>{const n=document.querySelector('#setup-card').getBoundingClientRect(),c=document.querySelector('.card').getBoundingClientRect(),h=document.querySelector('#page-head').getBoundingClientRect();
   return {above:n.bottom<=c.top,under:n.top>=h.bottom-1,count:document.querySelectorAll('.setup-card:not([hidden])').length,nudge:document.querySelector('#device-nudge').hidden,rows:[...document.querySelectorAll('.setup-row')].map(r=>Math.round(r.getBoundingClientRect().height))}});
  const {rows,...where}=box;assert.deepEqual(where,{above:true,under:true,count:1,nudge:true});assert.ok(rows.every(h=>h>=44&&h<=48),'tight rows: '+rows);
  await shot(page,`setup-1440-${scheme}`);
  await context.close()}

 // Each button does its step. Notifications: the browser's question from the tap, a subscription and a test; the row goes.
 {reset();setup={...FRESH,dismissed:['phone']};const {context,page}=await open({mode:'standalone'});await opened(page);
  assert.deepEqual(await steps(page),['push','whatsapp','account','connect'],'running as the installed app: Install is done, so it is gone');
  await page.locator('[data-setup-go="push"]').click();
  await page.waitForFunction(()=>document.querySelector('#toast').textContent.includes('A test is on its way'));
  assert.deepEqual(await asked(page),['requestPermission','subscribe']);assert.deepEqual(actionNames(),['push_subscribe','push_test']);
  let c=await card(page);assert.deepEqual(c.rows.map(r=>r[0]),['whatsapp','account','connect'],'done: the row goes');assert.equal(c.head,'Get more out of The Machine 3 steps left');
  // WhatsApp opens its own sign-in under Connections; another email account and more connections the kinds to add from,
  // where Google and Microsoft both are
  for(const [step,hash] of [['whatsapp','#connect=whatsapp'],['account','#connections=add'],['connect','#connections=add']]){
   const seen=page.evaluate(()=>new Promise(r=>addEventListener('hashchange',()=>r(location.hash||history.state||''),{once:true})));
   await page.locator(`[data-setup-go="${step}"]`).click();
   const got=await seen;assert.ok([hash,''].includes(got),step+' '+got);
   assert.equal(await page.evaluate(()=>document.querySelector('#health').hidden),false,step+': Connections opens');
   if(step==='whatsapp'){await page.waitForFunction(()=>connectSignin?.provider==='whatsapp');await page.locator('#connect-add [data-connect-back]').click()}  // its own sign-in, right there
   else{await page.waitForFunction(()=>healthPane==='add'&&document.querySelectorAll('#connect-add [data-connect-signin]').length>0);
    if(step==='account')assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('#connect-add [data-connect-signin]')].map(b=>b.dataset.connectSignin).filter(n=>['google','microsoft'].includes(n))),['google','microsoft'],'both mail providers')}
   await page.evaluate(()=>{document.querySelector('nav [data-tab="inbox"]').click()})}
  await context.close()}
 // Installing: the browser's own prompt from the tap, then the row goes.
 {reset();const {context,page}=await open();await page.evaluate(()=>__installPrompt());
  await page.locator('[data-setup-go="install"]').click();assert.deepEqual(await asked(page),['prompt']);
  await page.evaluate(()=>dispatchEvent(new Event('appinstalled')));
  await page.waitForFunction(()=>!document.querySelector('[data-step="install"]'));assert.deepEqual(await steps(page),['phone','push','whatsapp','account','connect']);
  assert.match((await settings(page)).app,/Installed/);await context.close()}

 // A row's ×: closed on the Machine, the next step fills its place, and it stays closed on another device.
 {reset();const {context,page}=await open();await page.evaluate(()=>__installPrompt());
  await page.locator('[data-setup-dismiss="whatsapp"]').click();
  await page.waitForFunction(()=>!document.querySelector('[data-step="whatsapp"]'));
  await sent(dismissed,[{action:'setup_dismiss',args:{step:'whatsapp'}}]);
  assert.deepEqual(await steps(page),['phone','push','install','account','connect']);
  const other=await open({width:390,height:844,ua:'android',scheme:'light'});
  assert.ok(!(await steps(other.page)).includes('whatsapp'),'closed on the desktop: closed on the phone too');await other.context.close();
  // The card's ×: all of it, for good, everywhere
  await page.locator('[data-setup-close]').click();await page.waitForFunction(()=>document.querySelector('#setup-card').hidden);
  await sent(()=>dismissed().at(-1),{action:'setup_dismiss',args:{step:'card'}});
  await page.reload();await page.locator('#task-'+'ab'.repeat(8)).waitFor({state:'attached'});await ready(page);
  assert.equal((await card(page)).shown,false,'closed for good');
  assert.match((await settings(page)).app,/^App /,'Settings still has the controls');
  await context.close()}

 // Partly done: what the Machine knows (a phone has the app, a second account, WhatsApp) and this device (notifications on)
 // is gone from the card, so it shows only what is left; never "Connect WhatsApp" once WhatsApp is connected.
 for(const [width,height,scheme,ua] of [[1440,900,'light','chrome'],[1440,900,'dark','chrome'],[390,844,'light','android'],[390,844,'dark','android']]){reset();
  setup={...FRESH,phones:1,mail_accounts:2,whatsapp:true};
  const {context,page}=await open({width,height,scheme,ua,perm:'granted',sub:true});if(width>600)await page.evaluate(()=>__installPrompt());
  const c=await card(page);
  assert.deepEqual(c.rows,width>600?[['install','Install on this computer','Install'],['connect','Add more connections','Browse']]:[['connect','Add more connections','Browse']],width+'');
  assert.equal(c.head,'Get more out of The Machine '+(width>600?'2 steps left':'1 step left'));
  assert.equal(await page.evaluate(()=>document.querySelector('#setup-card').innerText.includes('WhatsApp')),false,width+': no WhatsApp step once it is connected');
  await fits(page,width+' partly done');await shot(page,`setup-partly-${width}-${scheme}`);
  await context.close()}
 // Everything done: the card goes away.
 {reset();setup={...FRESH,phones:1,mail_accounts:2,whatsapp:true,more:true};const {context,page}=await open({mode:'standalone',perm:'granted',sub:true});
  assert.equal((await card(page)).shown,false);await context.close()}

 // The phone app on a computer: Get it opens a QR code in the row, one per store until the store redirect is live
 // (phone_app_store.qr), then one code with both stores beside it. Never a help article.
 for(const [width,height,scheme] of [[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']])for(const one of [false,true]){reset();
  phoneStore=one?{ios:STORE.ios,android:STORE.android,phones:0,qr:codes[2]}:STORE;
  const {context,page}=await open({width,height,scheme,perm:'granted',sub:true,touch:false});  // a narrow computer window
  await page.locator('[data-setup-go="phone"]').click();
  const qr=await page.evaluate(()=>{const q=document.querySelector('.setup-qr');return {codes:q.querySelectorAll('svg.connect-qr').length,stores:[...q.querySelectorAll('a.store-badge')].map(a=>[a.textContent,a.href]),
   help:!!document.querySelector('#setup-card a[href*="help"]'),open:document.querySelector('[data-setup-go="phone"]').getAttribute('aria-expanded')}});
  assert.deepEqual(qr,{codes:one?1:2,stores:[['App Store',STORE.ios],['Google Play',STORE.android]],help:false,open:'true'});
  assert.deepEqual(actionNames().filter(n=>n!=='push_subscribe'),[],'nothing is opened or sent');
  await fits(page,width+' QR');await shot(page,`setup-qr${one?'-one':''}-${width}-${scheme}`,'#setup-card');
  await page.locator('[data-setup-go="phone"]').click();assert.equal(await page.locator('.setup-qr').count(),0,'Get it again folds it');
  await context.close()}

 // A phone's browser: the phone app opens this phone's store; no installing the web app on a phone.
 for(const [ua,o,store] of [['android',{},STORE.android],['iphone',{noPush:true},STORE.ios]]){reset();
  const {context,page}=await open({width:390,height:844,ua,...o});await opened(page);await page.evaluate(()=>__installPrompt());
  assert.deepEqual(await steps(page),ua==='android'?['phone','push','whatsapp','account','connect']:['phone','whatsapp','account','connect'],ua+': no install row'+(ua==='iphone'?', no push in a Safari tab':''));
  // Get it is a link straight to this phone's store: no QR code, no popup
  const go=await page.evaluate(()=>{const a=document.querySelector('[data-setup-go="phone"]');return [a.tagName,a.getAttribute('href'),a.target]});
  assert.deepEqual(go,['A',store,'_blank'],ua);
  assert.equal(await page.locator('#setup-card svg.connect-qr').count(),0);
  await fits(page,ua);await shot(page,`setup-phone-${ua}`,'#setup-card');await context.close()}
 // A phone whose browser asks for desktop sites (a desktop user agent on a small touch screen): its two store links
 // in the row, never a QR code to scan with the phone it is on, and no installing on this computer.
 for(const scheme of ['light','dark']){reset();const {context,page}=await open({width:390,height:844,scheme,perm:'granted',sub:true});
  assert.ok(!(await steps(page)).includes('install'),'no install row on a phone');
  await page.locator('[data-setup-go="phone"]').click();
  const got=await page.evaluate(()=>({codes:document.querySelectorAll('#setup-card svg.connect-qr').length,stores:[...document.querySelectorAll('#setup-card a.store-badge')].map(a=>a.href),scan:/Scan/.test(document.querySelector('#setup-card').textContent)}));
  assert.deepEqual(got,{codes:0,stores:[STORE.ios,STORE.android],scan:false});
  await fits(page,'desktop site');await shot(page,`setup-phone-desktop-site-${scheme}`,'#setup-card');await context.close()}
 // Inside the phone app: neither the phone app, nor the browser's notifications, nor installing.
 {reset();const {context,page}=await open({width:390,height:844,ua:'phoneApp'});
  assert.deepEqual(await steps(page),['whatsapp','account','connect']);await context.close()}
 // Firefox can't install: no install row.
 {reset();const {context,page}=await open({ua:'firefox',noInstall:true});
  assert.deepEqual(await steps(page),['phone','push','whatsapp','account','connect']);await context.close()}
 // Installed already, in a Chromium tab: Chrome makes no install offer then, and on Linux getInstalledRelatedApps
 // answers nothing, so no Install row. Once seen running as the app here, the tab counts it done; an install offer
 // later (uninstalled since) brings the row back.
 {reset();const {context,page}=await open({related:false});
  assert.deepEqual(await steps(page),['phone','push','whatsapp','account','connect'],'no install offer: no Install row');
  assert.equal(await stored(page,'app-installed'),null,'never counted installed without a sign');
  await page.evaluate(()=>__installPrompt());await page.locator('[data-step="install"]').waitFor();await context.close()}
 {reset();const {context,page}=await open({mode:'standalone'});
  assert.equal(await stored(page,'app-installed'),1,'running as the app: kept for this device');await context.close()}
 {reset();const {context,page}=await open({related:false});
  await page.evaluate(()=>{localStorage.setItem('app-installed','1')});await page.reload();await page.locator('#task-'+'ab'.repeat(8)).waitFor();await ready(page);
  assert.ok(!(await steps(page)).includes('install'),'seen as the app before: done in a tab');
  assert.equal(await page.evaluate(()=>setupRows(true).find(r=>r.id==='install')?.done),true);
  await page.evaluate(()=>__installPrompt());await page.locator('[data-step="install"]').waitFor();
  assert.equal(await stored(page,'app-installed'),null,'the install offer: not installed any more');await context.close()}
 {reset();const {context,page}=await open({related:true});
  assert.equal(await page.evaluate(()=>setupRows(true).find(r=>r.id==='install')?.done),true,'getInstalledRelatedApps says installed');await context.close()}
 // Notifications blocked or turned off in Settings: no row for them.
 for(const o of [{perm:'denied'},{off:true}]){reset();const {context,page}=await open({mode:'standalone',...o});
  if(o.off){await page.evaluate(()=>{localStorage.setItem('push-off','1');deviceRender()})}
  assert.ok(!(await steps(page)).includes('push'),JSON.stringify(o));await context.close()}
 // Self-hosted: WhatsApp and another account sign in from a terminal there, so only the rows the dashboard can do.
 {reset();manage='';const {context,page}=await open({mode:'standalone'});
  assert.deepEqual(await steps(page),['phone','push','connect'],'installed already, so no install row');await context.close()}
 // The desktop app on Windows, a Mac and Linux: Get the desktop app right after the phone app, its Get it a link to
 // this computer's download in a new tab (Linux: the help's Linux part), and no installing from the browser next to it,
 // even when the browser offers it. Done once a robot looked (setup_card.desktop); its × closes it on the Machine.
 for(const [sys,width,scheme] of [['windows',1440,'light'],['windows',1440,'dark'],['windows',390,'light'],['windows',390,'dark'],['mac',1440,'light'],['linux',1440,'dark'],['linux',390,'light']]){reset();
  desktop=deskApp(sys);const {context,page}=await open({ua:sys,width,height:width>600?900:844,scheme,touch:false});await page.evaluate(()=>__installPrompt());
  const c=await card(page);
  assert.deepEqual(c.rows,[['phone','Get the phone app','Get it'],['desktop','Get the desktop app','Get it'],['push','Turn on notifications','Turn on'],['whatsapp','Connect WhatsApp','Connect'],['account','Add another email account','Add']],sys+' '+width);
  const go=await page.evaluate(()=>{const a=document.querySelector('[data-setup-go="desktop"]');return [a.tagName,a.getAttribute('href'),a.target,a.rel]});
  assert.deepEqual(go,['A',sys==='linux'?'https://themachine.computer/help/desktop-app#linux':desktop[sys],'_blank','noopener'],sys);
  assert.equal(await page.locator('[data-step="desktop"] svg.setup-ic').count(),1,'its icon');
  await fits(page,sys+' '+width);await shot(page,`setup-desktop-${sys}-${width}-${scheme}`,'#setup-card');await context.close()}
 {reset();desktop=deskApp('windows');setup={...FRESH,desktop:true};const {context,page}=await open();await page.evaluate(()=>__installPrompt());
  assert.deepEqual(await steps(page),['phone','push','whatsapp','account','connect'],'a robot looked: done, and still no install row');
  setup={...FRESH};await page.evaluate(()=>refresh());await page.locator('[data-step="desktop"]').waitFor();
  await page.locator('[data-setup-dismiss="desktop"]').click();await page.waitForFunction(()=>!document.querySelector('[data-step="desktop"]'));
  await sent(dismissed,[{action:'setup_dismiss',args:{step:'desktop'}}]);
  await page.locator('#toast [data-setup-undo="desktop"]').click();await page.locator('[data-step="desktop"]').waitFor();await context.close()}
 // Not inside the desktop app, the phone app or on a phone (also a phone asking for desktop sites), even with a
 // computer's desktop app in the status
 for(const [why,o] of [['desktop app',{ua:'windows',desktopApp:true}],['phone app',{ua:'phoneApp',width:390,height:844}],['android',{ua:'android',width:390,height:844}],['desktop site on a phone',{ua:'windows',width:390,height:844,touch:true}]]){reset();
  desktop=deskApp('windows');const {context,page}=await open(o);
  const got=await steps(page);assert.ok(!got.includes('desktop')&&!got.includes('install'),why+': '+got);await context.close()}
 // The site's demo: a desktop row is a button that does nothing
 {reset();desktop=deskApp('windows');const {context,page}=await open({url:base+'frame'});const frame=page.frames().find(f=>f!==page.mainFrame());
  await frame.locator('#task-'+'ab'.repeat(8)).waitFor();setup={demo:true,rows:[{id:'phone'},{id:'desktop'}]};
  await frame.evaluate(()=>refresh());await frame.locator('[data-step="desktop"]').waitFor();
  assert.equal(await frame.evaluate(()=>document.querySelector('[data-setup-go="desktop"]').tagName),'BUTTON');
  await frame.locator('[data-setup-go="desktop"]').click();assert.deepEqual(actionNames(),[]);await context.close()}
 // Microsoft mail: another Microsoft account
 {reset();setup={...FRESH,add:'microsoft'};const {context,page}=await open({mode:'standalone'});
  assert.deepEqual((await card(page)).rows.find(r=>r[0]==='account'),['account','Add another email account','Add'],'the same row, whichever provider they have');await context.close()}

 // Closed by mistake: Undo in the toast, Show 1 hidden at the card's foot, and Settings, General, Setup to-do once the
 // whole card is closed. Each brings it back on the Machine (setup_restore), so every device has it again.
 for(const [width,height,scheme,ua] of [[1440,900,'light','chrome'],[1440,900,'dark','chrome'],[390,844,'light','android'],[390,844,'dark','android']]){reset();
  const {context,page}=await open({width,height,scheme,ua,perm:'granted',sub:true});
  const toastText=()=>page.evaluate(()=>{const t=document.querySelector('#toast');return t.classList.contains('show')?t.textContent.trim():''});
  const restores=()=>actions.filter(a=>a.action==='setup_restore').map(a=>a.args.step);
  await page.locator('[data-setup-dismiss="phone"]').click();await page.waitForFunction(()=>!document.querySelector('[data-step="phone"]'));
  assert.equal(await toastText(),'Hidden. Undo');
  await page.locator('#toast [data-setup-undo="phone"]').click();await page.locator('[data-step="phone"]').waitFor();
  await sent(restores,['phone']);assert.equal(await page.locator('.setup-more').count(),0,'nothing hidden: no link');
  await page.locator('[data-setup-dismiss="phone"]').click();await page.waitForFunction(()=>!document.querySelector('[data-step="phone"]'));
  await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));
  assert.equal(await page.locator('.setup-more').innerText(),'Show 1 hidden');
  await fits(page,width+' hidden');await shot(page,`restore-link-${width}-${scheme}`,'#setup-card');
  await page.locator('.setup-more').click();await page.locator('[data-step="phone"]').waitFor();
  await sent(restores,['phone','all']);assert.equal(await page.locator('.setup-more').count(),0);
  // The whole card: Undo too, and Settings has it once it is gone
  await page.locator('[data-setup-close]').click();await page.waitForFunction(()=>document.querySelector('#setup-card').hidden);
  assert.equal(await toastText(),'Hidden. Settings can show it again. Undo');
  // Settings in it is a link to the very setting; the toast sits over none of the buttons of the to-do that moved up
  // into the card's place, on a desktop as on a phone
  assert.equal(await page.locator('#toast a[data-settings-at="settings-setup"]').getAttribute('href'),'#settings/general');
  await page.waitForTimeout(900);
  assert.deepEqual(await page.evaluate(()=>{const t=document.querySelector('#toast'),r=t.getBoundingClientRect();return [...document.querySelectorAll('main button,main a[href]')].filter(b=>!t.contains(b)&&b.offsetParent)
   .map(b=>[b,b.getBoundingClientRect()]).filter(([,b])=>b.width&&b.right>r.left&&b.left<r.right&&b.bottom>r.top&&b.top<r.bottom).map(([b])=>b.textContent.trim())}),[],width+': the toast covers no button');
  if(shots)await page.screenshot({path:`${shots}/restore-toast-${width}-${scheme}.png`});
  await page.locator('#toast a[data-settings-at]').click();await page.locator('#settings-setup:not([hidden])').waitFor();
  await page.waitForTimeout(700);  // the scroll to it
  assert.deepEqual(await page.evaluate(()=>{const row=document.querySelector('#settings-setup .settings-list>div'),r=row.getBoundingClientRect();
   return {tab:document.querySelector('#settings-tabs [aria-selected="true"]')?.dataset.settingsTab,hash:location.hash,lit:row.classList.contains('flash'),seen:r.top>=0&&r.bottom<=innerHeight,toast:document.querySelector('#toast').classList.contains('show')}}),
   {tab:'general',hash:'#settings/general',lit:true,seen:true,toast:false},'the link lands on the setting, in view and lit for a moment');
  if(shots)await page.screenshot({path:`${shots}/restore-landed-${width}-${scheme}.png`});
  const set=await page.evaluate(()=>{const r=document.querySelector('#settings-setup');return {text:r.innerText.replace(/\s+/g,' ').trim(),phone:!!document.querySelector('#device-phone'),general:document.querySelector('#settings').innerText.includes('Get the app')}});
  assert.deepEqual(set,{text:'Setup to-do Get more out of The Machine Bring back the steps you closed, at the top of To-dos. Show again',
   phone:false,general:false},'the phone app is in Settings, Apps only, not General');
  await shot(page,`restore-settings-${width}-${scheme}`,'#settings-setup');
  await page.locator('#settings-setup [data-setup-restore="all"]').click();await page.waitForFunction(()=>document.querySelector('#settings-setup').hidden);
  await sent(restores,['phone','all','all']);
  await page.evaluate(()=>document.querySelector('nav [data-tab="inbox"]').click());await page.locator('#setup-card:not([hidden])').waitFor();
  assert.ok((await steps(page)).includes('phone'),'back on To-dos');
  await context.close()}

 // What setup left out (state.setup_hints) fills in after the steps, linked to its setup step.
 {reset();setup={...FRESH,phones:1,whatsapp:true,dismissed:['account','install']};manage='https://app.example.test/setup';
  setupHints=[{id:'source-github',title:'Connect GitHub?',text:'GitHub mails you often.',href:'https://app.example.test/setup#source-github',button:'Connect'}];
  const {context,page}=await open({mode:'standalone',perm:'granted',sub:true});await opened(page);
  assert.deepEqual(await steps(page),['connect','hint-source-github'],'the done steps are gone');
  await page.locator('[data-setup-go="hint-source-github"]').click();
  assert.deepEqual(await page.evaluate(()=>window.__opened),[['https://app.example.test/setup#source-github','_blank','noopener']]);
  await page.locator('[data-setup-dismiss="hint-source-github"]').click();await page.waitForFunction(()=>!document.querySelector('[data-step="hint-source-github"]'));
  await sent(()=>dismissed().at(-1),{action:'setup_dismiss',args:{step:'hint-source-github'}});
  await context.close()}
 // Work or Personal, when its mail says the other (scope_check.py), on a self-hosted Machine too: Change sets it on the
 // Machine (connect_scope) and closes the row for good; nothing switched before that.
 for(const [width,height,ua,scheme] of [[1440,900,'chrome','light'],[1440,900,'chrome','dark'],[1440,700,'chrome','dark'],[390,844,'android','light'],[390,844,'android','dark']]){reset();manage=null;setup={...FRESH,phones:1};
  const title='jules@moreaudesign.io looks like personal mail. Change it to Personal?';
  setupHints=[{id:'scope-0123456789',title,text:'',button:'Change',scope:{account:'moreau-gmail',boundary:'personal:me'}}];
  const {context,page}=await open({width,height,ua,scheme,perm:'granted',sub:true});
  assert.deepEqual((await card(page)).rows.at(-1),['hint-scope-0123456789',title,'Change']);
  assert.ok(await page.locator('[data-step="hint-scope-0123456789"] .setup-ic rect').count(),'a still icon, not the hint\'s rays');
  await fits(page,width+' scope');await shot(page,`setup-scope-${width}x${height}-${scheme}`);
  assert.deepEqual(actions.filter(a=>a.action==='connect_scope'),[],'never by itself');
  await page.locator('[data-setup-go="hint-scope-0123456789"]').click();
  await sent(()=>actions.filter(a=>a.action==='connect_scope'),[{action:'connect_scope',args:{account:'moreau-gmail',boundary:'personal:me'}}]);
  await sent(()=>dismissed().at(-1),{action:'setup_dismiss',args:{step:'hint-scope-0123456789'}});
  await page.waitForFunction(()=>!document.querySelector('[data-step="hint-scope-0123456789"]'));
  await context.close()}
 // Done rows never push a hint out: nothing closed, the steps that are done leave the card.
 for(const [width,height,scheme,ua] of [[1440,900,'light','chrome'],[1440,900,'dark','chrome'],[390,844,'light','android'],[390,844,'dark','android']]){reset();
  setup={...FRESH,phones:1,mail_accounts:2};
  setupHints=[{id:'source-github',title:'Connect GitHub?',text:'GitHub mails you often.',href:'#connect=github',button:'Connect'}];
  const {context,page}=await open({width,height,scheme,ua,perm:'granted',sub:true});if(width>600)await page.evaluate(()=>__installPrompt());
  const c=await card(page);
  assert.deepEqual(c.rows.map(r=>r[0]),width>600?['whatsapp','install','connect','hint-source-github']:['whatsapp','connect','hint-source-github'],width+': the hint shows, the done steps are gone');
  assert.deepEqual(c.rows.at(-1),['hint-source-github','Connect GitHub?','Connect']);
  await fits(page,width+' hint');await shot(page,`setup-hint-${width}-${scheme}`);
  await context.close()}

 // From the first visit, but never while setting up: no source yet (then only the first step, Connect your mail:
 // test_setup_mail_first_dashboard.mjs), or the first look still running.
 {reset();connectors=[];const {context,page}=await open();
  assert.deepEqual(await page.evaluate(()=>{const el=document.querySelector('#setup-card');return [el.classList.contains('sf-mail'),el.querySelectorAll('.setup-row').length]}),[true,0],'no source yet');
  connectors=[{id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'}];await page.evaluate(()=>refresh());
  assert.equal((await card(page)).shown,true,'right away, no first Do it needed');
  await context.close()}

 // Storage blocked: the page still works.
 {reset();const {context,page}=await open({mode:'standalone',blockStorage:true});assert.ok((await card(page)).shown);await context.close()}

 // The site's demo: in a frame, without a service worker. No card unless the demo gives fixed rows (setup_card.demo);
 // then those rows, and their buttons do nothing.
 {reset();const {context,page}=await open({url:base+'frame'});const frame=page.frames().find(f=>f!==page.mainFrame());
  await frame.locator('#task-'+'ab'.repeat(8)).waitFor();await frame.evaluate(()=>{__installPrompt();deviceRender()});
  assert.equal(await frame.evaluate(()=>document.querySelector('#setup-card').hidden),true);
  assert.deepEqual(await frame.evaluate(()=>window.__log),[]);
  setup={demo:true,rows:[{id:'phone',done:true},{id:'push'},{id:'whatsapp'},{id:'install',done:true},{id:'account'}]};
  await frame.evaluate(()=>refresh());await frame.locator('#setup-card:not([hidden])').waitFor();
  assert.equal(await frame.evaluate(()=>document.querySelector('.setup-head').innerText.replace(/\s+/g,' ').trim()),'Get more out of The Machine 3 steps left');
  actions.length=0;await frame.locator('[data-setup-go="push"]').click();await frame.locator('[data-setup-dismiss="whatsapp"]').click();
  // the ×, its Undo and Show hidden work in the demo too, on the page alone
  await frame.waitForFunction(()=>!document.querySelector('[data-step="whatsapp"]'));await frame.locator('.setup-more').click();await frame.locator('[data-step="whatsapp"]').waitFor();
  await frame.locator('[data-setup-dismiss="whatsapp"]').click();await frame.locator('#toast [data-setup-undo="whatsapp"]').click();await frame.locator('[data-step="whatsapp"]').waitFor();
  assert.deepEqual(actionNames(),[]);assert.deepEqual(await frame.evaluate(()=>window.__log),[],'nothing asked');
  await context.close()}

 // Settings, General, This device: the same controls for good.
 {reset();const {context,page}=await open({mode:'standalone',perm:'denied'});
  const s=await settings(page);assert.match(s.app,/Installed/);assert.match(s.push,/Blocked in this browser\. Click the icon left of the address, then allow Notifications\./);
  await context.close()}

 assert.deepEqual(errors,[]);
 console.log('setup card dashboard ok');
}finally{await browser?.close();server.close()}
