import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The phone app with its notifications off (never asked, said no, or off in the phone's settings): one short line at the
// top of the home screen, Turn on (the phone's question) or Open settings once the phone won't ask, and an X that keeps
// it away 7 days. The phone's own question never comes by itself: first our dialog (#push-ask) says what it's for, once
// setup is done and a to-do is there, with Turn on and Not now; after Not now again 1, 3, 7 and 7 days later, 5 times
// at most. Once the phone was asked and said anything but yes, only Open settings. Never in a browser.
// The app's side (window.machinePhone, mobile/www/inject.js) is a stand-in. SHOT_DIR=<folder> saves the states at 390.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
let devices=[],connectors=[{id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'}];
const status=()=>({suggestions:[{id:'ab'.repeat(8),title:'Reply to Robin about the garden plan',body:'Robin asked for the dates.',status:'pending',scope:'personal',created_at:now,event_ids:[1]}],
 promises:[],connectors,suggestion_counts:{pending:1},decisions:[],analyses:[],deliveries:[],
 review_health:{},review_runs:[],handled_first:true,notify:{app_push_ready:true,prefs:{},app_devices:devices,push_devices:devices.length}});
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(/^\/brand\/[\w.-]+\.(png|webp)$/.test(url.pathname)){try{res.setHeader('Content-Type',url.pathname.endsWith('.webp')?'image/webp':'image/png');res.end(await readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const APP='Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36 TheMachineApp/1';
const shots=process.env.SHOT_DIR,errors=[];let browser;
const DAY=864e5,settle=()=>new Promise(r=>setTimeout(r,1000));
// the phone: what it says now, and what its question answers
const phone=()=>{window.__asks=[];const s=()=>sessionStorage.getItem('fake-push')||'prompt';
 localStorage.setItem('machine-app-push',JSON.stringify({id:'dev_1'}));
 window.machinePhone={state:async()=>s(),settings:async()=>{window.__asks.push('settings');return {state:'ok'}},
  pushOn:async()=>{window.__asks.push('pushOn');const a=sessionStorage.getItem('fake-answer')||'off';if(a==='blocked')sessionStorage.setItem('fake-push','blocked');if(a==='on')sessionStorage.setItem('fake-push','granted');return a}}};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const ctx=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,userAgent:APP});
 await ctx.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await ctx.addInitScript(phone);
 const page=await ctx.newPage();page.on('pageerror',e=>errors.push(e.message));
 const nudge=page.locator('#device-nudge[data-kind="app-push"]'),ask=page.locator('#push-ask[open]');
 const shot=async name=>{if(!shots)return;await page.screenshot({path:`${shots}/${name}-390.png`});await page.emulateMedia({colorScheme:'dark'});await new Promise(r=>setTimeout(r,600));
  await page.screenshot({path:`${shots}/${name}-390-dark.png`});await page.emulateMedia({colorScheme:'light'})};
 const asked=()=>page.evaluate(()=>JSON.parse(localStorage.getItem('app-push-ask')||'null'));
 const ago=days=>page.evaluate(d=>{const a=JSON.parse(localStorage.getItem('app-push-ask'));a.at=Date.now()-d;localStorage.setItem('app-push-ask',JSON.stringify(a))},days);

 // The wait after each Not now, and the end after 5 showings
 await page.goto(base);await page.locator('.card').first().waitFor();
 assert.deepEqual(await page.evaluate(D=>{const t=1e12;return [pushAskDue(null,t),pushAskDue({n:0,at:t},t),
  pushAskDue({n:1,at:t-D+1},t),pushAskDue({n:1,at:t-D},t),pushAskDue({n:2,at:t-3*D+1},t),pushAskDue({n:2,at:t-3*D},t),
  pushAskDue({n:3,at:t-7*D+1},t),pushAskDue({n:3,at:t-7*D},t),pushAskDue({n:4,at:t-7*D+1},t),pushAskDue({n:4,at:t-7*D},t),
  pushAskDue({n:5,at:t-365*D},t),pushAskDue({n:9,at:0},t)]},DAY),
  [true,true,false,true,false,true,false,true,false,true,false,false]);
 // This first opening is set up with a to-do, so our dialog comes and counts itself a moment later: wait for it, or
 // under load its count lands after the clear and the next opening rightly waits a day
 await ask.waitFor();await page.evaluate(()=>localStorage.clear());

 // Still setting up (no source yet): the line, never the dialog, never the phone's question
 connectors=[];await page.reload();await nudge.waitFor();await settle();
 assert.equal(await ask.count(),0);assert.deepEqual(await page.evaluate(()=>window.__asks),[]);
 connectors=[{id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'}];

 // Set up, a to-do there: our dialog first, the phone's question not yet
 await page.reload();await ask.waitFor();
 assert.deepEqual(await page.evaluate(()=>window.__asks),[]);
 assert.equal(await ask.locator('h2').innerText(),'Never miss what needs you');
 assert.equal(await ask.locator('p').innerText(),'A ping when a to-do needs you or a reply is ready to send.');
 assert.deepEqual(await ask.locator('button').allInnerTexts(),['Turn on','Not now']);
 {const b=await ask.boundingBox();assert.ok(b.x>=16&&b.x+b.width<=374,JSON.stringify(b));
  assert.ok(await ask.locator('img').evaluate(i=>i.complete&&i.naturalWidth>0),'its picture loaded')}
 assert.equal((await asked()).n,1);
 await shot('push-ask');
 // Not now: closed, no question; not again in this opening, nor the next day before a day passed
 await ask.locator('[data-push-later]').click();await ask.waitFor({state:'detached'});
 assert.deepEqual(await page.evaluate(()=>window.__asks),[]);
 await nudge.waitFor();assert.equal(await nudge.locator('[data-app-on]').innerText(),'Turn on');
 await shot('app-push-turn-on');
 await page.evaluate(()=>deviceRender());await settle();assert.equal(await ask.count(),0);
 await ago(DAY-6e4);await page.reload();await nudge.waitFor();await settle();assert.equal(await ask.count(),0);
 // A day later: again (2), then after 3 days (3), 7 (4) and 7 (5), then never
 for(const [wait,n] of [[DAY,2],[3*DAY,3],[7*DAY,4],[7*DAY,5]]){await ago(wait);await page.reload();await ask.waitFor();assert.equal((await asked()).n,n);
  await page.keyboard.press('Escape');await ask.waitFor({state:'detached'})}
 await ago(365*DAY);await page.reload();await nudge.waitFor();await settle();assert.equal(await ask.count(),0);
 assert.deepEqual(await page.evaluate(()=>window.__asks),[]);

 // Turn on in the dialog: the phone asks; said no (Android's first No): Open settings from then on, no dialog again
 await page.evaluate(()=>localStorage.removeItem('app-push-ask'));await page.reload();await ask.waitFor();
 await ask.locator('[data-push-on]').click();await nudge.locator('[data-app-settings]').waitFor();
 assert.deepEqual(await page.evaluate(()=>window.__asks),['pushOn']);
 assert.equal(await nudge.locator('[data-app-settings]').innerText(),'Open settings');
 await shot('app-push-open-settings');
 await nudge.locator('[data-app-settings]').click();assert.deepEqual(await page.evaluate(()=>window.__asks),['pushOn','settings']);
 await page.evaluate(()=>localStorage.removeItem('app-push-ask'));await page.reload();await nudge.locator('[data-app-settings]').waitFor();await settle();
 assert.equal(await ask.count(),0);assert.deepEqual(await page.evaluate(()=>window.__asks),[]);
 // X: gone for 7 days, also after a reload; then back
 await nudge.locator('[data-nudge-x]').click();await nudge.waitFor({state:'detached'});assert.equal(await page.locator('#device-nudge').isHidden(),true);
 await page.reload();await page.locator('.card').first().waitFor();await settle();
 assert.equal(await page.locator('#device-nudge').isHidden(),true);
 const wait=await page.evaluate(()=>+localStorage.getItem('nudge-app-push')-Date.now());assert.ok(Math.abs(wait-7*864e5)<6e4,String(wait));
 await page.evaluate(()=>localStorage.setItem('nudge-app-push',String(Date.now()-1)));await page.reload();await nudge.waitFor();

 // The line's Turn on asks the phone itself (the line says what it's for); a No for good: Open settings
 await page.evaluate(()=>{localStorage.clear();localStorage.setItem('machine-app-push',JSON.stringify({id:'dev_1'}));localStorage.setItem('app-push-ask',JSON.stringify({n:5,at:0}));sessionStorage.setItem('fake-answer','blocked')});
 await page.reload();await nudge.locator('[data-app-on]').waitFor();await nudge.locator('[data-app-on]').click();await nudge.locator('[data-app-settings]').waitFor();
 assert.deepEqual(await page.evaluate(()=>window.__asks),['pushOn']);

 // Yes in the dialog: on, with no line and no dialog after
 await page.evaluate(()=>{localStorage.removeItem('app-push-ask');localStorage.removeItem('app-push-asked');sessionStorage.setItem('fake-push','prompt');sessionStorage.setItem('fake-answer','on')});
 await page.reload();await ask.waitFor();devices=[{id:'dev_1',label:'Pixel 9'}];
 await ask.locator('[data-push-on]').click();await page.locator('#device-nudge').waitFor({state:'hidden'});
 assert.deepEqual(await page.evaluate(()=>window.__asks),['pushOn']);
 await page.evaluate(()=>localStorage.removeItem('app-push-ask'));await page.reload();await page.locator('.card').first().waitFor();await settle();
 assert.equal(await page.locator('#device-nudge').isHidden(),true);assert.equal(await ask.count(),0);
 assert.deepEqual(await page.evaluate(()=>window.__asks),[]);
 devices=[];

 // A phone's browser (not the app): never this line, never the dialog or the question
 const web=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
 await web.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const w=await web.newPage();w.on('pageerror',e=>errors.push(e.message));await w.goto(base);await w.locator('.card').first().waitFor();await settle();
 assert.equal(await w.locator('#device-nudge[data-kind="app-push"]').count(),0);assert.equal(await w.locator('#push-ask').count(),0);
 await web.close();await ctx.close();
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('app push nudge dashboard ok');
