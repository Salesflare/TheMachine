import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// New to-do reads the first picture added to it (flag screenshot_todos, machine/app/picture_reads.py): its to-do goes into the
// empty field, with a next step and Do it under it. Adding never waits for the answer, and the owner's own words, day and side stay.
// SHOT_DIR=<folder> also saves screenshots, light and dark.
const dashboard=await dashboardPage(),PICTURE=await readFile(new URL('../sandbox/photo-invoice.jpg',import.meta.url));
const now=new Date().toISOString(),NEW='ab'.repeat(8),soon=new Date(Date.now()+5*864e5).toISOString().slice(0,10);
const READY={state:'ready',what:'a heating invoice',title:'Pay the Hollis Heating invoice',next:'check the amount and prepare the payment',date:soon,area:'personal'};
let cards,actions,answer,held,flag;
const reset=()=>{cards=[{id:'c1'.repeat(8),title:'Renew the passport',body:'It runs out in May.',status:'pending',scope:'personal',created_at:now,event_ids:[2]}];actions=[];answer=READY;held=null;flag=true};reset();
const state=()=>({...(flag?{screenshot_todos:true}:{}),suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
let n=0;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/chat-file'){res.setHeader('Content-Type','image/jpeg');res.end(PICTURE);return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);actions.push(r);
  if(r.action==='chat_upload'){res.end(JSON.stringify({id:'cf_'+String(++n).padStart(20,'0'),name:r.args.name,type:/\.pdf$/.test(r.args.name)?'application/pdf':'image/jpeg',size:1000}));return}
  if(r.action==='picture_read'){if(held)await held;res.end(JSON.stringify(answer));return}
  if(r.action==='card_new'){cards.unshift({id:NEW,title:r.args.text||READY.title,body:'',status:'pending',scope:'personal',created_at:now,event_ids:[9],origin:'owner',owner_words:r.args.text});
   res.end(JSON.stringify({id:NEW,status:'pending',title:READY.title}));return}
  if(r.action==='decide'){cards[0].status='accepted';res.end(JSON.stringify({status:'accepted'}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
const of=name=>actions.filter(a=>a.action===name);
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,theme] of [[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']]){reset();
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'Europe/Brussels',hasTouch:width<600,isMobile:width<600,colorScheme:theme,deviceScaleFactor:process.env.SHOT_DIR?3:1});
  await context.addInitScript(v=>localStorage.setItem('theme',v),theme);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(!process.env.SHOT_DIR)return;await page.evaluate(()=>Promise.all(document.getAnimations().filter(a=>a.effect.getComputedTiming().endTime<1e5).map(a=>a.finished.catch(()=>{}))));await page.screenshot({path:`${process.env.SHOT_DIR}/${name}-${width}-${theme}.png`})};
  const field=page.locator('#nc-text'),look=page.locator('#nc-look'),dialog=page.locator('#new-card');
  const open=async()=>{await page.evaluate(()=>ncOpen());await dialog.waitFor()};
  const add=async(name='Screenshot.jpg')=>{await page.locator('#nc-file').setInputFiles([{name,mimeType:'image/jpeg',buffer:PICTURE}]);await page.locator('#nc-tray .chat-att:not(.up)').first().waitFor()};
  await page.goto(base);await page.locator('#task-'+'c1'.repeat(8)).waitFor();
  await page.evaluate(v=>document.documentElement.dataset.theme=v,theme);
  // While it reads, the form says so and Add works already
  let release;held=new Promise(r=>release=r);
  await open();await add();await look.getByText('Reading the picture…').waitFor();
  assert.ok(await page.locator('#nc-add').isEnabled(),'adding never waits');await shot('reading');
  const high=async()=>(await dialog.evaluate(d=>Promise.all(d.getAnimations().map(a=>a.finished.catch(()=>{}))))&&(await page.locator('#nc-chips').boundingBox()).y-(await page.locator('#new-card .chat-box').boundingBox()).y),was=await high();
  release();held=null;await look.getByText('Next: check the amount and prepare the payment').waitFor();
  assert.equal(await field.inputValue(),READY.title,'its to-do is in the field, to change like any text');
  {const is=await high();assert.ok(Math.abs(is-was)<=1,`nothing jumps as the answer comes: ${was} ${is} at ${width}`)};
  assert.deepEqual(await look.locator('button').allTextContents(),['Do it'],'the arrow adds');
  assert.equal(await page.locator('[data-nc="personal"]').getAttribute('aria-pressed'),'true');
  assert.match(await page.locator('#nc-chips .set[data-nc="due"]').textContent(),/^Due /);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await dialog.evaluate(d=>Promise.all(d.getAnimations().map(a=>a.finished.catch(()=>{}))));  // on a phone it slides up first
  const box=await dialog.boundingBox();assert.ok(box.y>=0&&box.y+box.height<=height+1,'the form fits');
  await shot('ready');
  // The owner's own words are the title then
  if(width<600){await page.setViewportSize({width,height:500});await shot('keyboard');await page.setViewportSize({width,height})}  // what the keyboard leaves
  await field.fill('Ask Sam to pay this');await shot('own-words');
  // Taking the picture away takes its day and side along
  await page.locator('#nc-tray [data-nc-remove]').click();await look.waitFor({state:'hidden'});
  assert.equal(await page.locator('#nc-chips .set[data-nc="due"]').count(),0);
  assert.equal(await page.locator('[data-nc="personal"]').getAttribute('aria-pressed'),'false');
  assert.equal(await field.inputValue(),'Ask Sam to pay this','a changed title is theirs');
  // Typed first: it stays, and so it does without the picture. Not changed, the title goes with its picture
  await add();await look.locator('button').waitFor();assert.equal(await field.inputValue(),'Ask Sam to pay this');
  await page.locator('#nc-tray [data-nc-remove]').click();await field.fill('');
  await add();await look.locator('button').waitFor();assert.equal(await field.inputValue(),READY.title);
  await page.locator('#nc-tray [data-nc-remove]').click();await look.waitFor({state:'hidden'});assert.equal(await field.inputValue(),'');
  // Do it: the to-do is added, then pressed as any other
  await add();await look.locator('[data-nc-look="do"]').click();await dialog.waitFor({state:'hidden'});
  const pressed=await waitForAction(actions,'decide');assert.equal((pressed?.args||of('decide')[0].args).choice,'accept');
  assert.equal(of('card_new').length,1);assert.equal(of('card_new')[0].args.text,'');assert.equal(of('card_new')[0].args.due,soon);assert.equal(of('card_new')[0].args.scope,'personal');
  assert.ok(actions.findIndex(a=>a.action==='card_new')<actions.findIndex(a=>a.action==='decide'));
  // The arrow only adds; the title as it came is sent as no words of the owner's (the Machine has it), a choice of theirs stays
  reset();await page.reload();await page.locator('#task-'+'c1'.repeat(8)).waitFor();await open();await page.locator('[data-nc="work"]').click();await add();
  await look.locator('button').waitFor();assert.equal(await field.inputValue(),READY.title);
  await page.locator('#nc-add').click();await dialog.waitFor({state:'hidden'});
  assert.equal(of('card_new')[0].args.text,'');assert.equal(of('card_new')[0].args.scope,'work');assert.equal(of('decide').length,0);
  // Added while it still reads
  reset();held=new Promise(r=>release=r);await page.reload();await page.locator('#task-'+'c1'.repeat(8)).waitFor();await open();await add();
  await page.locator('#nc-add').click();await dialog.waitFor({state:'hidden'});release();held=null;assert.equal(of('card_new')[0].args.due,null);
  // A changed title is their words
  reset();await open();await add();await look.locator('button').waitFor();await field.fill(READY.title+' today');await page.locator('#nc-add').click();await dialog.waitFor({state:'hidden'});
  assert.equal(of('card_new')[0].args.text,READY.title+' today');
  // A phone's whole screenshot goes to the model smaller, once; the file is kept whole
  reset();const shotOf=(w,h)=>page.evaluate(async([w,h])=>{const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').fillRect(0,0,w,h);return c.toDataURL('image/png').split(',')[1]},[w,h]);
  for(const[size,want]of[[[1080,2400],[720,1600]],[[1080,9000],[720,6000]],[[800,600],null]]){reset();await open();
   await page.locator('#nc-file').setInputFiles([{name:'Screen.png',mimeType:'image/png',buffer:Buffer.from(await shotOf(...size),'base64')}]);await look.locator('button').waitFor();
   const {small}=of('picture_read')[0].args;assert.equal(!!small,!!want);
   if(want)assert.deepEqual(await page.evaluate(async s=>{const b=await createImageBitmap(await(await fetch('data:image/jpeg;base64,'+s)).blob());return[b.width,b.height]},small),want);
   await page.keyboard.press('Escape');await dialog.waitFor({state:'hidden'})}
  // Shared from a phone: its own name for the picture is never a to-do's text; words someone shared stay, and so does any text without a picture
  const share=async(text,picture=true)=>{await page.evaluate(([text,b64])=>{const files=b64?[new File([Uint8Array.from(atob(b64),c=>c.charCodeAt(0))],'Shared.jpg',{type:'image/jpeg'})]:[];machineShare({text,files})},[text,picture?PICTURE.toString('base64'):'']);await dialog.waitFor();
   const got=await field.inputValue();await page.keyboard.press('Escape');await dialog.waitFor({state:'hidden'});return got};
  if(width>600&&theme==='light'){held=new Promise(r=>release=r);
   for(const name of ['Screenshot (Dec 30, 2026 15:59:51)','Screenshot (Dec 30, 2026 3:59:51 PM)','Schermafbeelding (30 dec 2026 15:59:51)','Capture d’écran (30 déc. 2026 15:59:51)','スクリーンショット (2026/12/30 15:59:51)',
     '스크린샷(2026. 12. 30. 오후 3:59:51)','لقطة شاشة (٣٠ ديسمبر ٢٠٢٦ ١٥:٥٩:٥١)','Снимок экрана (30 дек. 2026 г., 15:59:51)','Screenshot 2026-12-30 at 15.59.51','Bildschirmfoto 2026-12-30 um 15.59.png','Screenshot 2026-12-30 15:59',
     'IMG_20261230_155951','IMG_4471.HEIC','IMG-20261230-WA0003.jpg','Screenshot_20261230-155951_Chrome.png','Screenshot_20261230_155951_Messages','PXL_20261230_145951123.jpg','DSC_0042','invoice.png'])
    assert.equal(await share(name),'',name);
   for(const words of ['Dentist Jan 5, 2027 14:30','Pay this before Friday','Look at logo.png','Call 0471 23 45 67','https://shop.example/chair.jpg','INV-2027001','Room 12 at 15:00','Photo of the boiler, 3 of 5','Screenshot of the new home page','The train of 8 January 2027 leaves at 15:59:30 from platform 4 in Ghent'])
    assert.equal(await share(words),words);
   assert.equal(await share('Screenshot (Dec 30, 2026 15:59:51)\nReply to this'),'Reply to this');
   assert.equal(await share('IMG_20261230_155951',false),'IMG_20261230_155951');release();held=null}
  // No to-do in it: it says what it saw and asks, instead of going quiet, and nothing is filled in
  reset();answer={state:'none',what:'a list of devices'};await open();await add();await look.getByText('Looks like a list of devices. What needs doing?').waitFor();assert.equal(await look.locator('button').count(),0);assert.equal(await page.inputValue('#nc-text'),'');await page.keyboard.press('Escape');await dialog.waitFor({state:'hidden'});
  // Not read: it says so. The flag off: the form is as it was
  reset();answer={state:'none'};await open();await add();await look.getByText('Couldn’t read that file. What needs doing?').waitFor();await page.keyboard.press('Escape');await dialog.waitFor({state:'hidden'});
  reset();flag=false;await page.reload();await page.locator('#task-'+'c1'.repeat(8)).waitFor();await open();await add();
  assert.ok(await look.isHidden());assert.equal(of('picture_read').length,0);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('picture read dashboard ok');
