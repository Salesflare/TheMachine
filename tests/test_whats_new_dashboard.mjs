import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {callAfter} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// What's new (shell-whats-new.js, state.whats_new): one small dialog a moment after the dashboard opens. One entry: its
// picture on top, its title, its text with a button that opens it, × and Done. Several: one per view, with dots, Back
// and Next in the same place on every view (and the arrow keys and a swipe), Done in Next's place on the last; an entry's
// own button stays in its text, never the main one. Closing it any way, on any view, marks
// it seen on the Machine (whats_new_seen). Never over another dialog, an open to-do or the hello, and at most once per
// opening.
const dashboard=await dashboardPage();
const assets=JSON.parse(execFileSync('python3',['-c',
 'import json; from machine.config import BRAND_ASSETS; print(json.dumps({k: str(v) for k, v in BRAND_ASSETS.items()}))'],{encoding:'utf8'}));
const assetType={woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml'};
const now=new Date().toISOString();
const ROUTINES={id:'routines',title:'Routines run work for you',text:'Tell The Machine what to do and how often.',action:{label:'Open Routines',run:'go-routines'},art:'later'};
const SEARCH={id:'ask',title:'Search answers questions',text:'Type a question into Search.',action:{label:'Open Search',run:'search'},art:'mail'};
const PLAIN={id:'plain',title:'Faster first load',text:'The dashboard opens sooner.',action:null};
const IMPORT={id:'ms-todo-import',title:'Move your Microsoft To Do tasks',text:'Connect Microsoft To Do to bring in your open tasks.',action:{label:'Open Connections',run:'go-connections'},art:'taskimport'};
const TASKS={id:'task-app-actions',title:'Review drafts in your task app',text:'See your to-do’s status in Todoist, Microsoft To Do and Google Tasks. Open it to read a result, review a draft or snooze without leaving your list.',art:'taskactions'};
const INBOX={id:'inbox-wide-layout',title:'More room in the Inbox',text:'Email threads are centered in the Inbox. On wider screens, Conversation info stays visible beside the open conversation.',art:'inboxwide'};
const en=await readCatalog('en');
const MODEL_PICKER={id:'new-model-picker-versions',title:catalogText(en,'New models in the picker'),
 text:catalogText(en,'When your AI plan gets a newer version of a model, your Machine can add it to the picker. Your current choice stays the same.'),
 action:{label:catalogText(en,'Open Model settings'),run:'go-settings-model'},art:'picker'};
const GOALS={id:'goals',title:catalogText(en,'Goals in What I’ve learned'),
 text:catalogText(en,'Add a goal or confirm one The Machine finds in your messages. To-dos that help a confirmed goal can show up sooner.'),
 action:{label:catalogText(en,'Open What I’ve learned'),run:'go-learning'},art:'goals'};
const SETUP={id:'connected-ai-setup',title:catalogText(en,'Set up from your connected AI'),
 text:catalogText(en,'Ask your connected AI what’s connected or for a link to add a source. It can suggest routines and settings for you to approve.'),
 action:{label:catalogText(en,'Open Apps'),run:'go-settings-apps'},art:'connect'};
const AI_SEND={id:'connected-ai-send',title:catalogText(en,'Send a draft from your AI chat'),
 text:catalogText(en,'Turn on Send when I say so for a connected AI. After it shows or reads a ready email to you, ask it to send. You can undo it until sending starts.'),
 action:{label:catalogText(en,'Open Apps'),run:'go-settings-apps'},art:'draftoptions'};
const MESSAGE_SEARCH={id:'connected-ai-message-search',title:catalogText(en,'Find messages in connected AIs'),
 text:catalogText(en,'Ask your connected AI to search messages by account, sender, recipient or date. Exact matches come first.'),
 action:{label:catalogText(en,'Open Apps'),run:'go-settings-apps'},art:'mail'};
const ASK_ROLE={id:'ask-by-role',title:catalogText(en,'Ask about “my accountant”'),
 text:catalogText(en,'Ask Search “what did my accountant ask for?”. It knows who that is from What they are to you on their page, in any language.'),
 action:{label:catalogText(en,'Open Search'),run:'search'},art:'askrole'};
const REACT={id:'linkedin-send-reactions',title:catalogText(en,'React to LinkedIn messages'),
 text:catalogText(en,'Hover over a LinkedIn message or press and hold it to send an emoji reaction right from The Machine.'),art:'rxpick'};
const LINKEDIN={id:'linkedin-sequences',title:catalogText(en,'Set up LinkedIn follow-ups'),
 text:catalogText(en,'Set up a series of invites and messages on your LinkedIn connection. Nothing goes out until you approve the sequence.'),
 action:{label:catalogText(en,'Open Connections'),run:'go-connections'},art:'liseq'};
const SECTIONS={id:'connected-ai-todo-sections',title:catalogText(en,'For you comes first in connected AIs'),
 text:catalogText(en,'Ask Claude or ChatGPT for your to-dos. For you comes first, with Waiting on others in its own section.'),art:'todosections'};
const RECORDER={id:'android-record-from-plus',title:catalogText(en,'Record a meeting from the Android app'),
 text:catalogText(en,'Tap + and choose Record meeting. Recording starts when you tap Start recording.'),art:'recordplus'};
const CANCEL={id:'cancel-pending-sends',title:catalogText(en,'Cancel a message before it goes out'),
 text:catalogText(en,'Choose Cancel beside Waiting to send. Once the message shows Sending…, it’s too late to cancel here.'),art:'stop'};
const BROWSING={id:'browser-prepare',title:catalogText(en,'Browser history can help prepare to-dos'),
 text:catalogText(en,'Matching browser history can help prepare to-dos after you accept the new notice. Turn it off in Connections under Use it to prepare to-dos.'),art:'watch'};
const AIWORK={id:'connected-ai-todo-work',title:catalogText(en,'More ways to work on to-dos with your AI'),
 text:catalogText(en,'Ask a connected AI to add a private note, hand a to-do to Codex or Claude Code, or check how a run went.'),
 action:{label:catalogText(en,'Open Apps'),run:'go-settings-apps'},art:'aiwork'};
// Entries with a real screenshot, as they ship (brand/news)
const SHOTS=JSON.parse(execFileSync('python3',['-c',"import json; from machine.store.whats_new import ENTRIES; print(json.dumps([e for e in ENTRIES if e.get('shot')]))"],{encoding:'utf8'}));
const ID='00000000000000a1';let news=null,greeting=null,seen=0;
const cards=[{id:ID,title:'Reply to Sam about pricing',body:'Sam asked for pricing.',status:'pending',scope:'work',created_at:now,event_ids:[1]}];
const state=()=>({suggestions:cards,whats_new:news,greeting,first_tips:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(Object.hasOwn(assets,url.pathname)){
  res.setHeader('Content-Type',assetType[url.pathname.split('.').at(-1)]||'image/png');
  res.end(await readFile(assets[url.pathname]));return}
 if(req.method==='POST'&&body){const b=JSON.parse(body);
  if(b.action==='whats_new_seen'){seen++;news=null;res.end(JSON.stringify({whats_new:null}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
const base=()=>'http://127.0.0.1:'+server.address().port;
const open=async(width,hash='',colorScheme='light',height=800)=>{const context=await browser.newContext({viewport:{width,height},hasTouch:width<600,colorScheme,deviceScaleFactor:process.env.WHATS_NEW_SHOTS?3:1});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base()+'/'+hash);await page.locator('#task-'+ID).first().waitFor({state:'attached'});return {context,page}};
const dialog=page=>page.locator('#whats-new[open]');
const tried=page=>page.waitForFunction(()=>wnTried).then(()=>page.waitForTimeout(900));  // its moment (600 ms) has passed
const acts=page=>page.locator('#whats-new .wn-acts button').allTextContents();
const shown=page=>page.locator('#whats-new .wn-view.on h2').textContent();
const runs=page=>page.locator('#whats-new .wn-view.on [data-wn-run]').allTextContents();
const at=async(page,sel)=>{const b=await page.locator('#whats-new .wn-acts '+sel).boundingBox();return [Math.round(b.x),Math.round(b.y),Math.round(b.width)]};
const swipe=(page,dx)=>page.evaluate(dx=>{const d=document.querySelector('#whats-new'),r=d.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
 const t=(cx)=>new Touch({identifier:1,target:d,clientX:cx,clientY:y});
 d.dispatchEvent(new TouchEvent('touchstart',{touches:[t(x)],changedTouches:[t(x)],bubbles:true}));
 d.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[t(x+dx)],bubbles:true}))},dx);
const tab=page=>page.evaluate(()=>[...document.querySelectorAll('main>section')].find(s=>!s.hidden)?.id);
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]])for(const colorScheme of ['light','dark'])for(const entries of [[GOALS,SETUP,REACT,LINKEDIN,MODEL_PICKER],[MESSAGE_SEARCH,AI_SEND,AIWORK,ASK_ROLE]]){  // the dialog shows five at most
  news={entries};const {context,page}=await open(width,'',colorScheme,height);
  await dialog(page).waitFor();
  for(const entry of news.entries){
   assert.equal(await shown(page),entry.title);
   await page.locator('#whats-new .wn-art.on svg').waitFor({state:'visible'});
   const box=await dialog(page).boundingBox();
   assert.ok(box.x>=16&&box.x+box.width<=width-16&&box.y>=0&&box.y+box.height<=height);
   if(process.env.WHATS_NEW_SHOTS)await page.screenshot({animations:'disabled',path:`${process.env.WHATS_NEW_SHOTS}/${entry.id}-${width}x${height}-${colorScheme}.png`});
   if(entry!==news.entries.at(-1))await page.locator('#whats-new .wn-acts .primary').click();
  }
  await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new .wn-view.on [data-wn-run]').click());
  await context.close();
 }
 // A real screenshot in place of the drawing, in the page's own light or dark, next to an entry that keeps its drawing
 for(const width of [1440,390])for(const colorScheme of ['light','dark']){
  news={entries:[...SHOTS,GOALS]};const {context,page}=await open(width,'',colorScheme);await dialog(page).waitFor();
  for(const entry of news.entries){
   assert.equal(await shown(page),entry.title);const on=page.locator('#whats-new .wn-art.on');
   if(entry.shot){const img=on.locator('img');assert.equal(await img.getAttribute('alt'),entry.shot);assert.equal(await img.getAttribute('src'),`/brand/news/${entry.id}-${colorScheme}.webp`);
    await page.waitForFunction(()=>document.querySelector('#whats-new .wn-art.on img').naturalWidth===880);assert.deepEqual(await runs(page),['Try it'])}
   else{assert.equal(await on.locator('img').count(),0);await on.locator('svg').waitFor()}
   if(process.env.WHATS_NEW_SHOTS)await page.screenshot({animations:'disabled',path:`${process.env.WHATS_NEW_SHOTS}/${entry.id}-${width}-${colorScheme}.png`});
   if(entry!==GOALS)await page.locator('#whats-new .wn-acts .primary').click()}
  await context.close();
 }
 for(const width of [1440,390])for(const colorScheme of ['light','dark']){
  news={entries:[IMPORT]};const {context,page}=await open(width,'',colorScheme);
  await dialog(page).waitFor();assert.equal(await shown(page),IMPORT.title);
  const art=page.locator('#whats-new .wn-art.on');
  assert.equal(await art.locator('svg path[stroke-dasharray]').count(),1);
  const box=await dialog(page).boundingBox();assert.ok(box.x>=16&&box.x+box.width<=width-16);
  await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new [data-wn-run]').click());
  assert.equal(await tab(page),'health');
  await context.close();
  news={entries:[TASKS]};const {context:tasksContext,page:tasksPage}=await open(width,'',colorScheme);
  await dialog(tasksPage).waitFor();assert.equal(await shown(tasksPage),TASKS.title);
  const frame=await dialog(tasksPage).boundingBox();assert.ok(frame.x>=16&&frame.x+frame.width<=width-16);
  assert.equal(await tasksPage.locator('#whats-new .wn-art.on svg circle').count(),3);
  if(process.env.WHATS_NEW_SHOTS)await tasksPage.screenshot({path:`${process.env.WHATS_NEW_SHOTS}/whats-new-${width}-${colorScheme}.png`});
  await tasksContext.close();
  news={entries:[SECTIONS]};const {context:sectionsContext,page:sectionsPage}=await open(width,'',colorScheme);
  await dialog(sectionsPage).waitFor();
  assert.equal(await shown(sectionsPage),SECTIONS.title);
  assert.equal(await sectionsPage.locator('.wn-art.on svg circle').count(),2);
  if(process.env.WHATS_NEW_SHOTS)await sectionsPage.screenshot({path:`${process.env.WHATS_NEW_SHOTS}/whats-new-sections-${width}-${colorScheme}.png`});
  await sectionsContext.close();
  news={entries:[INBOX]};const {context:inboxContext,page:inboxPage}=await open(width,'',colorScheme);
  await dialog(inboxPage).waitFor();assert.equal(await shown(inboxPage),INBOX.title);
  assert.equal(await inboxPage.locator('#whats-new .wn-art.on svg rect[height="160"]').count(),3,'the three-column illustration is drawn');
  if(process.env.WHATS_NEW_SHOTS)await inboxPage.screenshot({path:`${process.env.WHATS_NEW_SHOTS}/whats-new-inbox-${width}-${colorScheme}.png`});
  await inboxContext.close();
  news={entries:[RECORDER]};const {context:recordContext,page:recordPage}=await open(width,'',colorScheme);
  await dialog(recordPage).waitFor();assert.equal(await shown(recordPage),RECORDER.title);
  assert.equal(await recordPage.locator('#whats-new .wn-art.on svg rect[width="7"]').count(),1,'the microphone is drawn');
  if(process.env.WHATS_NEW_SHOTS)await recordPage.screenshot({path:`${process.env.WHATS_NEW_SHOTS}/whats-new-record-${width}-${colorScheme}.png`});
  await recordContext.close();
  news={entries:[CANCEL]};const {context:cancelContext,page:cancelPage}=await open(width,'',colorScheme);
  await dialog(cancelPage).waitFor();assert.equal(await shown(cancelPage),CANCEL.title);
  await cancelPage.locator('.wn-art.on svg rect[width="20"][height="20"]').waitFor({state:'attached'});
  if(process.env.WHATS_NEW_SHOTS)await cancelPage.screenshot({path:`${process.env.WHATS_NEW_SHOTS}/whats-new-cancel-${width}-${colorScheme}.png`});
  await cancelContext.close();
  news={entries:[BROWSING]};const {context:browsingContext,page:browsingPage}=await open(width,'',colorScheme);
  await dialog(browsingPage).waitFor();assert.equal(await shown(browsingPage),BROWSING.title);
  await browsingPage.locator('.wn-art.on svg rect[width="216"]').waitFor({state:'attached'});
  if(process.env.WHATS_NEW_SHOTS)await browsingPage.screenshot({path:`${process.env.WHATS_NEW_SHOTS}/whats-new-browsing-${width}-${colorScheme}.png`});
  await browsingContext.close();
 }
 for(const width of [1440,390]){
  // One entry: its picture edge to edge on top, title, text with its button, × and Done, small and inside the screen
  news={entries:[ROUTINES]};seen=0;
  {const {context,page}=await open(width);await dialog(page).waitFor();
   assert.equal(await page.locator('#whats-new h2').textContent(),ROUTINES.title);
   assert.equal(await page.locator('#whats-new p').textContent(),ROUTINES.text);
   assert.deepEqual(await acts(page),['Done']);assert.deepEqual(await runs(page),['Open Routines']);
   assert.equal(await page.locator('#whats-new .wn-x').getAttribute('aria-label'),'Close');
   assert.equal(await page.locator('#whats-new .wn-dots').count(),0);
   const box=await dialog(page).boundingBox(),pic=await page.locator('#whats-new .wn-arts').boundingBox();
   assert.ok(box.width<=480&&box.x>=16&&box.x+box.width<=width-16&&box.height<440,JSON.stringify(box));
   assert.ok(Math.abs(box.x+box.width/2-width/2)<10&&box.y>100,'centered: '+JSON.stringify(box));
   assert.ok(Math.abs(pic.x-box.x)<1&&Math.abs(pic.width-box.width)<1&&Math.abs(pic.y-box.y)<1,'picture on top, edge to edge: '+JSON.stringify([pic,box]));
   assert.ok(width>600?pic.height>=160&&pic.height<=200:Math.abs(pic.height-140)<=10,'picture height '+pic.height);
   assert.ok(await page.locator('#whats-new .wn-art.on svg rect').count()>3,'the entry\'s picture is drawn');
   // Its button closes it, marks it seen and opens the feature
   assert.deepEqual(await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new [data-wn-run]').click()),{action:'whats_new_seen',args:{}});
   assert.equal(await dialog(page).count(),0);assert.equal(await tab(page),'routines');
   // Once per opening: nothing more on a later status
   news={entries:[SEARCH]};await page.evaluate(()=>refresh());await page.waitForTimeout(900);assert.equal(await dialog(page).count(),0);
   await context.close()}
  // Several: one per view in the order given, dots under the picture, Back from the second view and Next until the last,
  // where Done takes Next's place. Each in the same place on every view; an entry's own button stays in its text. One
  // size from view to view; stepping marks nothing seen.
  news={entries:[ROUTINES,PLAIN,SEARCH]};seen=0;
  {const {context,page}=await open(width);await dialog(page).waitFor();
   assert.equal(await shown(page),ROUTINES.title);
   assert.equal(await page.locator('#whats-new .wn-dots button').count(),3);
   assert.equal(await page.locator('#whats-new .wn-dots button.on[aria-current]').getAttribute('aria-label'),ROUTINES.title);
   assert.equal(await page.locator('#whats-new .wn-art').count(),3);  // PLAIN has none: the stand-in, so the size holds
   assert.deepEqual(await acts(page),['Next']);assert.deepEqual(await runs(page),['Open Routines']);
   const next=await at(page,'.primary');
   const box=await dialog(page).boundingBox();assert.ok(box.x>=16&&box.x+box.width<=width-16&&box.y>=0&&box.y+box.height<=800,JSON.stringify(box));
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   // Next by keyboard keeps focus on the main button
   await page.locator('#whats-new [data-wn-go].primary').focus();await page.keyboard.press('Enter');
   assert.equal(await shown(page),PLAIN.title);assert.deepEqual(await acts(page),['Back','Next']);assert.deepEqual(await runs(page),[]);
   assert.equal(await page.evaluate(()=>document.activeElement.textContent),'Next');
   assert.deepEqual(await at(page,'.primary'),next);const back=await at(page,'.ghost');
   await page.keyboard.press('ArrowRight');assert.equal(await shown(page),SEARCH.title);
   assert.deepEqual(await acts(page),['Back','Done']);assert.deepEqual(await runs(page),['Open Search']);
   assert.deepEqual(await at(page,'.primary'),next);assert.deepEqual(await at(page,'.ghost'),back);  // Done where Next was
   assert.equal(await page.locator('#whats-new [data-wn-run].primary').count(),0);
   await page.keyboard.press('ArrowRight');assert.equal(await shown(page),SEARCH.title);  // the last stays the last
   await page.keyboard.press('ArrowLeft');assert.equal(await shown(page),PLAIN.title);
   await page.locator('#whats-new .wn-acts .ghost').click();assert.equal(await shown(page),ROUTINES.title);
   assert.deepEqual(await acts(page),['Next']);
   await page.locator('#whats-new .wn-dots button').last().click();assert.equal(await shown(page),SEARCH.title);
   if(width<600){await swipe(page,120);assert.equal(await shown(page),PLAIN.title);await swipe(page,-120);assert.equal(await shown(page),SEARCH.title);
    await swipe(page,20);assert.equal(await shown(page),SEARCH.title)}  // a small move is no swipe
   await page.locator('#whats-new .wn-dots button').first().click();assert.equal(await shown(page),ROUTINES.title);
   assert.deepEqual(await dialog(page).boundingBox(),box);
   assert.equal(seen,0);
   // × (at 390) or Esc (at 1440) on any view marks all of them seen
   await callAfter(page,'whats_new_seen',()=>width>600?page.keyboard.press('Escape'):page.locator('#whats-new .wn-x').click());
   assert.equal(await dialog(page).count(),0);assert.equal(seen,1);
   await context.close()}
  // Done on the last view closes it and marks it seen
  news={entries:[ROUTINES,SEARCH]};seen=0;
  {const {context,page}=await open(width);await dialog(page).waitFor();
   await page.locator('#whats-new .wn-acts .primary').click();assert.deepEqual(await acts(page),['Back','Done']);
   await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new .wn-acts .primary').click());
   assert.equal(await dialog(page).count(),0);assert.equal(seen,1);
   await context.close()}
  // An entry's own button on an earlier view opens it and closes the notice
  news={entries:[ROUTINES,SEARCH]};
  {const {context,page}=await open(width);await dialog(page).waitFor();
   await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new .wn-view.on [data-wn-run="go-routines"]').click());
   assert.equal(await dialog(page).count(),0);assert.equal(await tab(page),'routines');
   await context.close()}
  // Search's entry opens Search; Esc closes it and marks it seen as well
  news={entries:[SEARCH]};
  {const {context,page}=await open(width);await dialog(page).waitFor();
   await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new [data-wn-run="search"]').click());
   await page.locator('#palette[open]').waitFor();await page.keyboard.press('Escape');
   await context.close()}
  // Settings' entry opens that tab of Settings
  news={entries:[{id:'export',title:'Take everything with you',text:'Export everything.',action:{label:'Open Settings',run:'go-settings-general'}}]};
  {const {context,page}=await open(width);await dialog(page).waitFor();
   await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new [data-wn-run]').click());
   await page.waitForFunction(()=>!document.querySelector('#settings').hidden&&settingsTab==='general');
   await context.close()}
  // A morning's pick of five (the most it holds): five dots, inside the screen, Done on the fifth; a sixth is never shown
  news={entries:[ROUTINES,PLAIN,SEARCH,{...PLAIN,id:'p4',title:'Four'},{...PLAIN,id:'p5',title:'Five'},{...PLAIN,id:'p6',title:'Six'}]};
  {const {context,page}=await open(width);await dialog(page).waitFor();
   assert.equal(await page.locator('#whats-new .wn-dots button').count(),5);
   const box=await dialog(page).boundingBox();assert.ok(box.x>=16&&box.x+box.width<=width-16&&box.y>=0&&box.y+box.height<=800,JSON.stringify(box));
   await page.locator('#whats-new .wn-dots button').last().click();assert.equal(await shown(page),'Five');assert.deepEqual(await acts(page),['Back','Done']);
   await callAfter(page,'whats_new_seen',()=>page.locator('#whats-new .wn-acts .primary').click());
   await context.close()}
  // No picture and no button: text, × and Done only
  news={entries:[PLAIN]};
  {const {context,page}=await open(width);await dialog(page).waitFor();
   assert.deepEqual(await page.locator('#whats-new button').allTextContents(),['×','Done']);
   assert.equal(await page.locator('#whats-new .wn-arts').count(),0);
   await callAfter(page,'whats_new_seen',()=>page.keyboard.press('Escape'));assert.equal(await dialog(page).count(),0);
   await context.close()}
 }
 // The phone's digital assistant: only in an app that can be it and isn't yet. A browser, the iPhone app, an older Android app
 // (no `assistant`) and a phone without the setting leave it out, and say so when they close the rest.
 const CORNER={id:'android-assistant',title:'Talk from any app on Android',text:'Swipe in from a corner.',art:'talk',app:'assistant'};
 for(const [can,titles] of [[null,1],['old',1],['none',1],['on',1],['off',2]]){
  news=null;const {context,page}=await open(390);
  await page.evaluate(can=>{window.machinePhone=can&&{signIn:true,...(can==='old'?{}:{assistant:async()=>({state:can})})}},can);
  news={entries:[ROUTINES,CORNER]};await page.evaluate(()=>refresh());await dialog(page).waitFor();
  assert.equal(await page.locator('#whats-new .wn-view').count(),titles,String(can));
  assert.deepEqual((await callAfter(page,'whats_new_seen',()=>page.keyboard.press('Escape'))).args,titles===1?{unshown:[CORNER.id]}:{},String(can));
  // Alone it shows nothing there, and isn't marked seen
  if(titles===1){const was=seen;news={entries:[CORNER]};await page.evaluate(()=>{wnTried=false;return refresh()});await tried(page);assert.equal(await dialog(page).count(),0);assert.equal(seen,was)}
  await context.close()}
 // Nothing to tell: no dialog, not even built
 news=null;
 {const {context,page}=await open(1440);await page.waitForTimeout(1200);assert.equal(await page.locator('#whats-new').count(),0);await context.close()}
 // Never over another dialog: it waits for the next opening, and nothing is marked seen
 // (news comes with a refresh after the other dialog is up: a slow first load can't let it in before)
 news=null;seen=0;
 {const {context,page}=await open(1440);await page.evaluate(()=>palOpen());news={entries:[ROUTINES]};await page.evaluate(()=>refresh());await tried(page);
  assert.equal(await dialog(page).count(),0);assert.ok(await page.evaluate(()=>document.querySelector('#palette').open));
  await page.keyboard.press('Escape');await page.evaluate(()=>refresh());await page.waitForTimeout(900);assert.equal(await dialog(page).count(),0);
  assert.equal(seen,0);await context.close()}
 // Nor over an open to-do (its chat), while typing, or during the hello of someone's first views
 {const {context,page}=await open(1440,'#chat='+ID);await tried(page);assert.equal(await page.evaluate(()=>chatId),ID);assert.equal(await dialog(page).count(),0);await context.close()}
 news=null;{const {context,page}=await open(1440);await page.evaluate(()=>{const i=document.createElement('textarea');i.id='typing';document.body.append(i);i.focus()});
  news={entries:[ROUTINES]};await page.evaluate(()=>refresh());await tried(page);
  assert.equal(await dialog(page).count(),0);await context.close()}
 greeting={name:'Sam'};
 {const {context,page}=await open(1440);await tried(page);assert.equal(await dialog(page).count(),0);await context.close()}
 greeting=null;assert.equal(seen,0);
 // The next opening shows it
 {const {context,page}=await open(1440);await dialog(page).waitFor();await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('whats new ok');
