// The Android app's assistant gesture (dashboard/assist.js): Talk at once, New to-do with the microphone where Talk
// isn't ready, Back out of the app from there, and Settings' row. The app's side is a stand-in. SHOT_DIR=<folder> saves
// the row and both openings at 390.
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {chromium} from './browser.mjs';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {waitForAction} from './page-calls.mjs';

const dashboard=(await dashboardPage()).replace('__BASE__','/'),en=await readCatalog('en'),SHOTS=process.env.SHOT_DIR;
const card={id:'a'.repeat(16),title:'Book the meeting room',body:'Reserve a room for the planning meeting.',status:'pending',
 scope:'work',origin:'owner',created_at:new Date().toISOString(),event_ids:[]};
let ready=true,flag=true,chat=false,actions=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname;
 if(path==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(path)){try{return res.end(await readFile(brandFile(path==='/brand/avatar.png'?'/brand/app-icon-192.png':path)))}catch{res.statusCode=404;return res.end()}}
 if(path==='/sw.js'){res.statusCode=404;return res.end()}
 res.setHeader('Content-Type','application/json');
 if(path==='/api/action'){const r=JSON.parse(body);actions.push(r);
  if(r.action==='talk_status')return res.end(JSON.stringify({ready}));
  if(r.action==='talk_start')return;  // still connecting for as long as the test looks
  if(r.action==='main_chat_view')return res.end(JSON.stringify({lines:[],todos:{},older:false,thinking:false,working:null,mark:'m'}));
  if(r.action==='voice_status')return res.end(JSON.stringify({engine:'local',use:'local',local:{state:'ready'}}))}
 res.end(JSON.stringify(path==='/api/status'?{suggestions:[card],promises:[],connectors:[],decisions:[],analyses:[],deliveries:[],suggestion_counts:{},talk_ready:ready,...(flag?{android_assistant:true}:{}),...(chat?{main_chat:true}:{})}
  :path==='/api/session'?{csrf:'x'}:{}))});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
const began=async()=>{await waitForAction(actions,'talk_start');return actions.filter(a=>a.action==='talk_start')};
// Two frames later: whatever that led to has run
const frames=page=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
// Once what the gesture opened stands there (assist.at): within the 50 ms before it, Back is still the app's own
const back=async page=>{await page.waitForFunction(()=>!assist||assist.at);return page.evaluate(()=>window.machineAssistBack())};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']});
 const open=async(colorScheme='light',held='off')=>{actions=[];
  const context=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,locale:'en-US',colorScheme,permissions:['microphone'],
   userAgent:'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36 TheMachineApp/1'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(held=>{window.__held=held;window.__shown=0;document.documentElement?.classList.add('in-app');window.machinePhone={state:async()=>'granted',
   assistant:async show=>{if(show)window.__shown++;return {state:window.__held}}}},held);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base);return {context,page}};
 // Before the to-dos are in, from another app: Talk starts by itself once they are, and Back ends it and leaves the app
 {const {context,page}=await open();await page.evaluate(()=>{machineAssist(false)});
  await page.locator('#talk-view').waitFor();const started=await began();assert.equal(started.length,1);assert.equal(started[0].args.main,true);
  if(SHOTS)await screenshot(page,SHOTS+'/assist-talk.png');
  await page.evaluate(()=>machineAssist(false));await frames(page);  // the gesture again: the same Talk
  assert.equal(await page.evaluate(()=>!!talk?.main),true);assert.equal(actions.filter(a=>a.action==='talk_start').length,1);
  assert.equal(await back(page),true);await page.locator('#talk-view').waitFor({state:'hidden'});await page.locator('#task-'+card.id).waitFor();
  assert.equal(await page.evaluate(()=>talk),null);assert.equal(await back(page),false);  // the next Back is the app's own
  await context.close()}
 // With Chat (main_chat): the voice starts in it, and Back ends it and leaves, as before
 chat=true;{const {context,page}=await open();await page.evaluate(()=>{machineAssist(false)});
  await page.locator('#main-chat .chat-compose [data-talk-end]').waitFor();const started=await began();assert.equal(started.length,1);assert.equal(started[0].args.main,true);
  assert.equal(await page.evaluate(()=>location.hash),'#chat');assert.equal(await page.locator('#talk-view').isVisible(),false);
  assert.equal(await back(page),true);await page.locator('#main-chat').waitFor({state:'hidden'});await page.locator('#task-'+card.id).waitFor();
  assert.equal(await page.evaluate(()=>talk),null);assert.equal(await back(page),false);await context.close()}
 chat=false;
 // Inside the app: Back stays there. Someone who went on in the app keeps its own Back too
 {const {context,page}=await open();await page.locator('#task-'+card.id).waitFor();await page.evaluate(()=>{newTodo()});await page.locator('#new-card[open]').waitFor();
  await page.evaluate(()=>machineAssist(true));await page.locator('#talk-view').waitFor();assert.equal(await page.locator('#new-card[open]').count(),0);
  assert.equal(await back(page),false);
  await page.evaluate(()=>{talkEnd();return machineAssist(false)});await page.evaluate(id=>{location.hash='chat='+id},card.id);
  await page.waitForFunction(()=>!talkViewOn());assert.equal(await back(page),false);await context.close()}
 // Without Talk: New to-do, listening; Back stops the microphone and leaves
 ready=false;
 {const {context,page}=await open();await page.evaluate(()=>machineAssist(false));await page.locator('#new-card[open] .mic-bar').waitFor();
  await page.waitForFunction(()=>mic?.state==='rec');if(SHOTS)await screenshot(page,SHOTS+'/assist-todo.png');
  assert.equal(await back(page),true);await page.waitForFunction(()=>!mic&&!document.querySelector('#new-card').open);await context.close()}
 // On a warm start the gesture comes just before the page counts as visible: Talk still starts, once it does
 ready=true;{const {context,page}=await open();await page.locator('#task-'+card.id).waitFor();
  await page.evaluate(()=>{window.__hidden=true;Object.defineProperty(document,'hidden',{get:()=>window.__hidden});machineAssist(false)});await frames(page);
  assert.equal(actions.filter(a=>a.action==='talk_start').length,0);await page.evaluate(()=>{window.__hidden=false});
  assert.equal((await began()).length,1);await context.close()}
 // A page nobody looks at any more never starts the microphone
 {const {context,page}=await open();await page.evaluate(()=>{Object.defineProperty(document,'hidden',{get:()=>true});return machineAssist(false)});
  assert.equal(await page.evaluate(()=>!!(mic||talk||document.querySelector('#new-card[open]'))),false);await context.close()}
 // Settings' row: off, then picked in Android's list; not there without the flag or on a phone without the setting
 for(const colorScheme of ['light','dark']){const {context,page}=await open(colorScheme);await page.locator('#task-'+card.id).waitFor();
  await page.evaluate(()=>showSettings('general'));const row=page.locator('#device-assist');await row.scrollIntoViewIfNeeded();
  for(const hidden of ['#push-toggle','text=Find Install in the browser'])assert.equal(await page.locator(hidden).isVisible(),false,hidden);  // a browser's rows, not the phone app's
  await page.waitForFunction(()=>talkOk());await page.evaluate(()=>deviceRender());
  assert.equal(await row.locator('strong').textContent(),catalogText(en,'Talk from any app'));
  const box=await row.locator('button').boundingBox(),edge=await row.boundingBox();assert.ok(box.x+box.width<=edge.x+edge.width-12,'the button fits');
  if(SHOTS)await screenshot(page,`${SHOTS}/assist-row-${colorScheme}.png`);
  await row.getByRole('button',{name:catalogText(en,'Choose')}).tap();assert.equal(await page.evaluate(()=>window.__shown),1);
  await page.evaluate(()=>{window.__held='on';document.dispatchEvent(new Event('visibilitychange'))});await row.getByRole('button',{name:catalogText(en,'Change')}).waitFor();
  if(SHOTS)await screenshot(page,`${SHOTS}/assist-row-on-${colorScheme}.png`);await context.close()}
 // The app's part (inject.js) comes in after the page drew: the row is there by itself
 {const {context,page}=await open('light','none');await page.locator('#task-'+card.id).waitFor();await page.evaluate(()=>showSettings('general'));
  await page.locator('#theme-toggle').waitFor();await page.evaluate(()=>{window.__held='off';dispatchEvent(new Event('machinephone'))});await page.locator('#device-assist').waitFor();await context.close()}
 for(const [on,held] of [[false,'off'],[true,'none']]){flag=on;const {context,page}=await open('light',held);await page.locator('#task-'+card.id).waitFor();
  await page.evaluate(()=>showSettings('general'));await page.locator('#theme-toggle').waitFor();await page.evaluate(()=>deviceRender());await frames(page);assert.equal(await page.locator('#device-assist').count(),0);await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.closeAllConnections();await new Promise(r=>server.close(r))}
