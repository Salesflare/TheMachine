import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Notifications (machine/notify.py): a switch per kind and channel (Telegram only when it's set up, Email for every
// kind), saved at once; Preview shows the digest on the page; Work hours sit in the same tab. The page tells the Machine
// whether it is in use, like Slack: visible, in focus and touched in the last 10 minutes; in the background or idle it
// is not (notify_active). Push is two columns, Phone and Desktop: a kind of device with none yet has its switches
// dimmed under "None yet". At 430 and 390px the four columns stay inside the screen. Nothing is sent: the server here
// is a fixture.
const dashboard=await dashboardPage();
const row=(tg)=>({phone:true,desktop:true,telegram:tg,email:true});
const prefs={todo:row(true),result:row(true),reminder:row(true),digest:row(false),evening:row(false)};
const en=await readCatalog('en');
const missingPhone=catalogText(en,'Phone notifications are off. Turn them on in Settings, Notifications.');
const failedTest=catalogText(en,'Couldn’t send a test notification. Try again.');
let telegram=true,kinds={phone:0,desktop:1},phones=[],appTest;
const posts=[],beats=[];
const view=()=>({prefs,telegram,email:true,push_devices:kinds.phone+kinds.desktop,device_kinds:kinds,app_devices:phones,app_push_ready:true,push_ready:true,digest_at:'08:30',weekly_recap:{on:true,weekday:5,at:'16:00',saveable:true}});
const ANDROID='Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36';
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  hours:{days:[0,1,2,3,4],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',evening_time:'17:45',timezone:'UTC',saveable:true},notify:view()}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);posts.push(action);beats.push(action==='notify_active'?args:null);
  if(action==='notify_set'){prefs[args.kind][args.channel]=args.on;res.end(JSON.stringify(view()));return}
  if(action==='notify_preview'){res.end(JSON.stringify({empty:false,text:'Today\n• 09:30 Planning with the agency'}));return}
  if(action==='push_test'){appTest(args,res);return}
  res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,colorScheme] of [[1280,'light'],[1280,'dark'],[430,'light'],[430,'dark'],[390,'light']]){
  telegram=width!==390;const phone=width<500;
  // A computer with no phone yet; a phone with this one and another phone with the app
  kinds=phone?{phone:2,desktop:1}:{phone:0,desktop:1};phones=phone?[{id:'dev_2',platform:'fcm',label:'Pixel 10 Pro',created_at:'2026-11-01T09:00:00+00:00'}]:[];
  const context=await browser.newContext({viewport:{width,height:900},colorScheme,...(phone?{userAgent:ANDROID,isMobile:true,hasTouch:true}:{})}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base);await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
  // An email's "Turn these emails off" link opens on that switch, on a fresh page too, and only the first time
  const mail=page.locator('#notify-result-email .lookup-switch');
  for(const fresh of [true,false]){
   if(fresh)await page.goto(base+'/?mail#settings/resultmail');else{await page.evaluate(()=>{location.hash='#settings/account'});await page.evaluate(()=>{location.hash='#settings/resultmail'})}
   await mail.waitFor();await page.waitForFunction(()=>document.activeElement?.closest('#notify-result-email'));
   assert.equal(await mail.getAttribute('aria-label'),'Results and questions: Email');
   assert.equal(await page.evaluate(()=>location.hash),'#settings/notify');
   const box=await mail.boundingBox();assert.ok(box.y>=0&&box.y+box.height<=900,'the switch is in view');
   if(fresh&&process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/switch-${width}-${colorScheme}.png`});
  }
  await page.goto(base);await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
  await navClick(page.locator('#open-settings'));
  await page.locator('#settings-tabs [data-settings-tab="notify"]').click();
  assert.equal(await page.evaluate(()=>location.hash),'#settings/notify');
  assert.equal(await page.locator('#help-link').getAttribute('href'),'https://themachine.computer/help/notifications');
  const cols=(await page.locator('#notify-grid .notify-col').allInnerTexts()).map(c=>c.replace(/\s+/g,' ').trim());
  assert.deepEqual(cols,[phone?'Phone':'Phone None yet','Desktop',...(telegram?['Telegram']:[]),'Email']);
  // No phone yet: its switches are dimmed and can't be flipped; Desktop's can, each on its own
  assert.equal(await page.locator('#notify-grid [data-notify-channel="phone"]:disabled').count(),phone?0:5);
  // ...and read off while there is none, though the saved choice (on) stays as it was
  assert.equal(await page.locator('#notify-grid [data-notify-channel="phone"][aria-checked="true"]').count(),phone?5:0);
  assert.equal(prefs.todo.phone,true);
  // The Weekly recap keeps its row: one switch, under Email; Phone, Desktop and Telegram stay empty
  const recap=page.locator('#notify-grid .notify-row',{hasText:'Weekly recap'});
  assert.equal(await recap.locator('.lookup-switch').count(),1);
  assert.equal(await recap.locator('.notify-cell').count(),telegram?4:3);
  assert.equal(await recap.locator('.notify-cell').last().locator('[data-recap-switch]').count(),1);
  assert.equal(await page.locator('#notify-grid [data-notify-channel="desktop"]:disabled').count(),0);
  const desk=page.locator('[data-notify-kind="result"][data-notify-channel="desktop"]');
  await desk.click();await page.locator('[data-notify-kind="result"][data-notify-channel="desktop"][aria-checked="false"]').waitFor();
  assert.deepEqual([prefs.result.phone,prefs.result.desktop],[true,false]);prefs.result.desktop=true;
  // Each device says which column it is
  assert.match(await page.locator('#notify-more>div').first().innerText(),phone?/^This device\s+Phone · /:/^This device\s+Desktop · /);
  if(phone)assert.match(await page.locator('#notify-more>div').nth(1).innerText(),/^Pixel 10 Pro\s+Phone with the app/);
  // Email for every kind, no dashes
  assert.equal(await page.locator('#notify-grid [data-notify-channel="email"]').count(),5);
  assert.equal(await page.locator('#notify-grid .notify-na').count(),0);
  const sw=page.locator('[data-notify-kind="todo"][data-notify-channel="email"]');
  assert.equal(await sw.getAttribute('aria-checked'),'true');
  await sw.click();await page.locator('[data-notify-kind="todo"][data-notify-channel="email"][aria-checked="false"]').waitFor();
  assert.equal(prefs.todo.email,false);prefs.todo.email=true;
  await page.locator('[data-notify-preview]').click();
  await page.locator('#notify-preview:not([hidden])',{hasText:'Planning with the agency'}).waitFor();
  assert.equal(await page.locator('[data-notify-preview]').innerText(),'Hide preview');
  // The digest set at 08:30 waits until 5 minutes after Snoozes land at (09:00), and says so (notify.digest_time)
  assert.match(await page.locator('#notify-grid [data-notify-preview]').locator('xpath=..').innerText(),/^Work days at 0?9:05, after snoozes land/);
  assert.deepEqual(await page.evaluate(()=>[digestTime('08:30',{morning:'09:00',start:'08:00',end:'18:00'}),digestTime('10:00',{morning:'09:00',start:'08:00',end:'18:00'}),
   digestTime('08:30',{morning:'17:58',start:'08:00',end:'18:00'}),digestTime('08:30',{morning:'23:58',start:'00:00',end:'00:00'}),digestTime('08:30',{})]),['09:05','10:00','08:30','08:30','08:30']);
  // The evening digest: its own row, like the morning's, with its time (15 minutes before Until) and no Preview
  const evening=page.locator('#notify-grid .notify-row',{hasText:'Evening digest'});
  assert.match(await evening.locator('small').innerText(),/^Work days at (17:45|5:45\sPM)$/);
  assert.equal(await evening.locator('[data-notify-kind="evening"]').count(),telegram?4:3);
  // Preview sits in the digest row of the grid; the card below is This device, and the other phones with the app
  assert.equal(await page.locator('#notify-grid [data-notify-preview]').count(),1);
  assert.deepEqual(await page.locator('#notify-more strong').allInnerTexts(),phone?['This device','Pixel 10 Pro']:['This device']);
  // Every switch and column head inside the grid, the grid inside the screen, no head cut off or over its neighbor
  const fit=await page.evaluate(()=>{const g=document.getElementById('notify-grid').getBoundingClientRect(),out=[];
   for(const e of document.querySelectorAll('#notify-grid .lookup-switch,#notify-grid .notify-col')){const r=e.getBoundingClientRect();if(r.left<g.left-0.5||r.right>g.right+0.5)out.push(e.outerHTML.slice(0,80))}
   for(const e of document.querySelectorAll('#notify-grid .notify-col,#notify-grid .notify-col small'))if(e.scrollWidth>e.clientWidth+1)out.push('cut: '+e.textContent);
   const heads=[...document.querySelectorAll('#notify-grid .notify-col')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect()});
   heads.forEach((r,i)=>{if(i&&r.left<heads[i-1].right-0.5)out.push('overlap '+i)});
   return {out,inside:g.left>=0&&g.right<=innerWidth}});
  assert.deepEqual(fit.out,[],'the grid fits at '+width);assert.equal(fit.inside,true,'grid inside the screen at '+width);
  // The preview opens right under the grid (not under This device) and in view: the click shows what it did
  assert.equal(await page.evaluate(()=>document.getElementById('notify-grid').nextElementSibling.id),'notify-preview');
  const shown=await page.evaluate(()=>{const r=document.getElementById('notify-preview').getBoundingClientRect();return r.top<innerHeight&&r.bottom>0});
  assert.equal(shown,true);
  // The Settings tabs: on a desktop every one shows in full, none cut off at an edge; on a phone the row scrolls with
  // the open tab in full
  const tabs=await page.evaluate(()=>{const row=document.getElementById('settings-tabs').getBoundingClientRect(),inside=b=>{const r=b.getBoundingClientRect();return r.left>=row.left-0.5&&r.right<=row.right+0.5};
   const bs=[...document.querySelectorAll('#settings-tabs button:not([hidden])')];return {cut:bs.filter(b=>!inside(b)).map(b=>b.textContent),open:inside(document.querySelector('#settings-tabs [aria-selected="true"]'))}});
  if(width>1024)assert.deepEqual(tabs.cut,[],'every Settings tab shows at '+width);
  assert.equal(tabs.open,true,'the open Settings tab shows in full at '+width);
  // Work hours are in this tab now, right under it: no second tab, no Change buttons that jump away
  assert.equal(await page.locator('#settings-tabs [data-settings-tab="hours"]').count(),0);
  assert.equal(await page.locator('#hours').isVisible(),true);
  assert.equal(await page.locator('[data-notify-hours],[data-notify-digest]').count(),0);
  const gap=await page.evaluate(()=>{const f=document.querySelector('#settings-notify .notify-fine'),l=document.querySelector('#notify-more'),h=document.querySelector('#hours');
   return {fine:f.getBoundingClientRect().top-l.getBoundingClientRect().bottom,below:h.getBoundingClientRect().top>f.getBoundingClientRect().bottom}});
  assert.ok(gap.fine>=16,'footnote spacing '+gap.fine);assert.ok(gap.below,'hours below the grid');
  // The whole screen's width (the page's own margins show), from the section's top to its end
  if(process.env.SHOTS){await page.setViewportSize({width,height:1800});const b=await page.locator('#settings-notify').boundingBox();
   await page.screenshot({path:`${process.env.SHOTS}/notify-${width}-${colorScheme}.png`,clip:{x:0,y:Math.max(0,b.y-12),width,height:b.height+24}})}
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,'fits '+width);
  // A touch screen: a pill and a switch look as small as they are and take a tap over 44px of height (base-controls.css)
  if(phone)assert.deepEqual(await page.evaluate(()=>['#settings-tabs [aria-selected="true"]','#notify-grid .lookup-switch:enabled'].map(q=>{const e=document.querySelector(q);e.scrollIntoView({block:'center'});
   const r=e.getBoundingClientRect(),at=dy=>document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2+dy)===e;return [r.height<40,at(-21),at(21)]})),[[true,true,true],[true,true,true]],'44px taps at '+width);
  // No email: the recap's switch belongs to no column, so it stands across them all, not under the last one
  const span=await page.evaluate(()=>{state.notify.email=false;renderNotify();const g=document.getElementById('notify-grid').getBoundingClientRect(),heads=[...document.querySelectorAll('#notify-grid .notify-col')],
   cells=[...document.querySelector('[data-recap-switch]').closest('.notify-row').querySelectorAll('.notify-cell')].map(c=>c.getBoundingClientRect());return [cells.length,Math.round(cells[0].left-heads[0].getBoundingClientRect().left),Math.round(cells[0].right-heads.at(-1).getBoundingClientRect().right)]});
  assert.deepEqual(span,[1,0,0],'the recap across the columns at '+width);
  await context.close();
 }
 // The actual in-app test button: a temporary failure keeps the phone. If the relay has lost its registration,
 // the dashboard refreshes This device and offers Turn on without leaving Settings or changing phone permissions.
 const app=await browser.newContext({viewport:{width:390,height:844},userAgent:ANDROID+' TheMachineApp/1',isMobile:true,hasTouch:true});
 await app.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await app.addInitScript(()=>{localStorage.setItem('machine-app-push',JSON.stringify({id:'ap_0000000000000001'}));
  window.machinePhone={state:async()=> 'granted'}});
 phones=[{id:'ap_0000000000000001',platform:'fcm',label:'Android'}];kinds={phone:1,desktop:1};
 const phonePage=await app.newPage(),tested=[];
 phonePage.on('pageerror',e=>errors.push(e.message));
 await phonePage.goto(base+'/#settings/notify');
 const own=phonePage.locator('#notify-more>div').first(),test=own.locator('[data-app-test]');
 appTest=(args,res)=>{tested.push(args);res.statusCode=400;res.end(JSON.stringify({error:failedTest}))};
 await test.click();
 await phonePage.locator('#toast.show',{hasText:failedTest}).waitFor();
 assert.equal(await test.isVisible(),true);
 appTest=(args,res)=>{tested.push(args);phones=[];kinds.phone=0;res.statusCode=400;res.end(JSON.stringify({error:missingPhone}))};
 await test.click();
 await phonePage.locator('#toast.show',{hasText:missingPhone}).waitFor();
 await own.getByRole('button',{name:catalogText(en,'Turn on'),exact:true}).waitFor();
 assert.equal(await test.count(),0);
 assert.deepEqual(tested,[{app_device:'ap_0000000000000001'},{app_device:'ap_0000000000000001'}]);
 await app.close();

 // Presence, like Slack: in use (visible, focused, touched by a person) says active; the window losing focus says away
 // at once; ten minutes without input says away too, with how long it was idle; touching it again says active.
 // Only a person's own input counts (the night pause lets go for it, night_pause.py): never the page loading or
 // reloading itself, a scroll the page made, an event a script made, a mouse that didn't move, or a browser under
 // automation. A person here: a browser that doesn't say it is automated.
 // (reduced motion: a browser that passes for a person gets the holiday look in its season, and its falling snow, drawn
 // each frame, made the eleven idle minutes below (a fake clock) take minutes instead of seconds: over the limit on a Mac runner)
 const context=await browser.newContext({viewport:{width:1280,height:900},reducedMotion:'reduce'}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.addInitScript(()=>Object.defineProperty(Navigator.prototype,'webdriver',{get:()=>false}));
 await page.clock.install();beats.length=0;
 const opened=async()=>{await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
  await page.bringToFront();await page.evaluate(()=>{document.hasFocus=()=>true;dispatchEvent(new Event('focus'))})};
 await page.goto(base);await opened();
 const lastBeat=async(on=page)=>{await on.waitForTimeout(50);await new Promise(r=>setTimeout(r,150));return beats.filter(Boolean).at(-1)};
 assert.equal((await lastBeat())?.active,false,'only opened: not in use');
 await page.evaluate(()=>{scrollTo(0,400);dispatchEvent(new PointerEvent('pointerdown'));dispatchEvent(new KeyboardEvent('keydown',{key:'a'}))});
 assert.equal((await lastBeat())?.active,false,'a scroll or events the page made: not in use');
 beats.length=0;await page.reload();await opened();
 assert.equal((await lastBeat())?.active,false,'reloaded by itself (an update): not in use');
 await page.mouse.move(0,0);
 assert.notEqual((await lastBeat())?.active,true,'a mouse that did not move: not in use');
 await page.mouse.move(60,60);
 assert.equal((await lastBeat())?.active,true,'in use');
 await page.evaluate(()=>{document.hasFocus=()=>false;dispatchEvent(new Event('blur'))});
 assert.equal((await lastBeat())?.active,false,'in the background');
 await page.evaluate(()=>{document.hasFocus=()=>true;dispatchEvent(new Event('focus'))});
 assert.equal((await lastBeat())?.active,true,'back');
 await page.clock.runFor(11*60e3);  // focused, but nobody touched it for eleven minutes
 const idle=await lastBeat();
 assert.equal(idle?.active,false,'idle');assert.ok(idle.idle>=600,'idle seconds '+idle.idle);
 await page.mouse.move(40,40);await page.mouse.move(60,60);
 assert.equal((await lastBeat())?.active,true,'touched again');
 const id=beats.filter(Boolean)[0].client;assert.match(id,/^[a-z0-9]{1,16}$/);assert.ok(beats.filter(Boolean).every(b=>b.client===id));
 await context.close();
 // A browser under automation (an agent's check, a headless run) is never in use, also when it clicks and types
 const robot=await browser.newContext({viewport:{width:1280,height:900}}),bot=await robot.newPage();
 await robot.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 assert.equal(await bot.evaluate(()=>navigator.webdriver).catch(()=>true),true);beats.length=0;
 await bot.goto(base);await bot.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
 await bot.bringToFront();await bot.evaluate(()=>{document.hasFocus=()=>true;dispatchEvent(new Event('focus'))});
 await bot.mouse.move(0,0);await bot.mouse.move(60,60);await bot.mouse.click(60,60);await bot.keyboard.press('Shift');await lastBeat(bot);
 assert.ok(beats.filter(Boolean).length>0&&beats.filter(Boolean).every(b=>b.active===false),'automated: never in use');
 await robot.close();
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('notify dashboard ok');
