import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// New to-do reads the first picture added to it (flag screenshot_todos, machine/app/picture_reads.py): what it looks like and a next
// step, with Do it and Add to-do. Adding never waits for the answer, and the owner's own words, day and side stay.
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
  const shot=async name=>{if(!process.env.SHOT_DIR)return;await page.evaluate(()=>Promise.all(document.getAnimations().map(a=>a.finished.catch(()=>{}))));await page.screenshot({path:`${process.env.SHOT_DIR}/${name}-${width}-${theme}.png`})};
  const look=page.locator('#nc-look'),dialog=page.locator('#new-card');
  const open=async()=>{await page.evaluate(()=>ncOpen());await dialog.waitFor()};
  const add=async(name='Screenshot.jpg')=>{await page.locator('#nc-file').setInputFiles([{name,mimeType:'image/jpeg',buffer:PICTURE}]);await page.locator('#nc-tray .chat-att:not(.up)').first().waitFor()};
  await page.goto(base);await page.locator('#task-'+'c1'.repeat(8)).waitFor();
  await page.evaluate(v=>document.documentElement.dataset.theme=v,theme);
  // While it reads, the form says so and Add works already
  let release;held=new Promise(r=>release=r);
  await open();await add();await look.getByText('Reading the picture…').waitFor();
  assert.ok(await page.locator('#nc-add').isEnabled(),'adding never waits');await shot('reading');
  release();held=null;await look.getByText('Looks like a heating invoice. Next: check the amount and prepare the payment.').waitFor();
  assert.equal(await look.locator('.nc-look-title').textContent(),READY.title);
  assert.equal(await page.locator('#nc-text').inputValue(),'','its words are never put in the owner’s mouth');
  assert.equal(await page.locator('[data-nc="personal"]').getAttribute('aria-pressed'),'true');
  assert.match(await page.locator('#nc-chips .set[data-nc="due"]').textContent(),/^Due /);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await dialog.evaluate(d=>Promise.all(d.getAnimations().map(a=>a.finished.catch(()=>{}))));  // on a phone it slides up first
  const box=await dialog.boundingBox();assert.ok(box.y>=0&&box.y+box.height<=height+1,'the form fits');
  await shot('ready');
  // The owner's own words are the title then
  await page.locator('#nc-text').fill('Ask Sam to pay this');assert.equal(await look.locator('.nc-look-title').count(),0);await shot('own-words');
  await page.locator('#nc-text').fill('');
  // Taking the picture away takes its day and side along
  await page.locator('#nc-tray [data-nc-remove]').click();await look.waitFor({state:'hidden'});
  assert.equal(await page.locator('#nc-chips .set[data-nc="due"]').count(),0);
  assert.equal(await page.locator('[data-nc="personal"]').getAttribute('aria-pressed'),'false');
  // Do it: the to-do is added, then pressed as any other
  await add();await look.locator('[data-nc-look="do"]').click();await dialog.waitFor({state:'hidden'});
  const pressed=await waitForAction(actions,'decide');assert.equal((pressed?.args||of('decide')[0].args).choice,'accept');
  assert.equal(of('card_new').length,1);assert.equal(of('card_new')[0].args.text,'');assert.equal(of('card_new')[0].args.due,soon);assert.equal(of('card_new')[0].args.scope,'personal');
  assert.ok(actions.findIndex(a=>a.action==='card_new')<actions.findIndex(a=>a.action==='decide'));
  // Add to-do only adds; a choice of the owner's own stays
  reset();await page.reload();await page.locator('#task-'+'c1'.repeat(8)).waitFor();await open();await page.locator('[data-nc="work"]').click();await add();
  await look.locator('[data-nc-look="add"]').click();await dialog.waitFor({state:'hidden'});
  assert.equal(of('card_new')[0].args.scope,'work');assert.equal(of('decide').length,0);
  // Added while it still reads
  reset();held=new Promise(r=>release=r);await page.reload();await page.locator('#task-'+'c1'.repeat(8)).waitFor();await open();await add();
  await page.locator('#nc-add').click();await dialog.waitFor({state:'hidden'});release();held=null;assert.equal(of('card_new')[0].args.due,null);
  // Nothing to suggest, or the flag off: the form is as it was
  reset();answer={state:'none'};await open();await add();await look.waitFor({state:'hidden'});await page.keyboard.press('Escape');await dialog.waitFor({state:'hidden'});
  reset();flag=false;await page.reload();await page.locator('#task-'+'c1'.repeat(8)).waitFor();await open();await add();
  assert.ok(await look.isHidden());assert.equal(of('picture_read').length,0);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('picture read dashboard ok');
