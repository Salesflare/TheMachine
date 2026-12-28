// The Connections > LinkedIn > Set up dialog, using made-up data only.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {join} from 'node:path';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {callAfter,quiet} from './page-calls.mjs';
import {toastOnTop} from './toast-seen.mjs';
import {chromium} from './browser.mjs';

const dashboard=await dashboardPage(),en=await readCatalog('en'),text=(key,...args)=>catalogText(en,key,...args);
const shots=process.env.SHOT_DIR;
const assets=JSON.parse(execFileSync('python3',['-c',
 'import json; from machine.config import BRAND_ASSETS; print(json.dumps({k: str(v) for k, v in BRAND_ASSETS.items()}))'],{encoding:'utf8'}));
const assetType={woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml'};
const connector={id:'linkedin',service:'linkedin',group:'chat',card_title:'LinkedIn',li_welcome:true},posted=[];
const key={id:'signup',name:'Signup workflow'},view={texts:{},cap:20,source:null,state:'off',people:[],note_max:200};
let hasKey=false;const refused='Keep the note under 200 characters.';
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;
 res.setHeader('Content-Type',path==='/'?'text/html':'application/json');
 if(path==='/'){res.end(dashboard);return}
 if(path==='/i18n/en.json'){res.end(JSON.stringify(en));return}
 if(Object.hasOwn(assets,path)){
  res.setHeader('Content-Type',assetType[path.split('.').at(-1)]||'image/png');
  res.end(await readFile(assets[path]));return
 }
 if(path==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],decisions:[],connectors:[connector],suggestion_counts:{}}));return}
 if(path==='/api/action'){
  let body='';for await(const chunk of req)body+=chunk;
  const {action,args}=JSON.parse(body);
  if(action==='linkedin_catch_up_on'){posted.push(args);delete connector.catch_up_off;res.end('{"on":true}');return}
  if(action==='linkedin_welcome_view'){res.end(JSON.stringify({...view,has_key:hasKey,connections:hasKey?[key]:[]}));return}
  if(action==='linkedin_welcome_save'){res.statusCode=400;res.end(JSON.stringify({error:refused}));return}
  if(action==='ai_connections'){
   const connections=Array.from({length:5},(_,i)=>({id:`key-${i}`,name:`Lookup ${i+1}`,kind:'key',level:'read',expires_at:'2030-01-01'}));
   res.end(JSON.stringify({connections}));return
  }
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const origin=`http://127.0.0.1:${server.address().port}`,errors=[];
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900],[1440,700]])for(const colorScheme of ['light','dark']){
  hasKey=false;connector.catch_up_off='LinkedIn refused three times in a row.';posted.length=0;
  const mobile=width===390,context=await browser.newContext({viewport:{width,height},colorScheme,
   isMobile:mobile,hasTouch:mobile,locale:'en-US',reducedMotion:'reduce'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).origin===origin?route.continue():route.abort());
  page.on('pageerror',err=>errors.push(err.message));
  await page.goto(origin+'/#connections=chat');
  const row=page.locator('[data-conn-open="linkedin"]'),edit=page.getByRole('button',{name:text('Set up'),exact:true});
  const openCard=async()=>{await row.waitFor();await quiet(page);if(await row.getAttribute('aria-expanded')!=='true')await row.click();
   const fold=page.locator('#fold-liw>summary');await fold.waitFor();assert.equal(await fold.innerText(),'LinkedIn welcome · off');if(!await edit.isVisible())await fold.click()};
  await openCard();
  // Catch up, refused: the card says so in one line, inside the card, with the way back; once pressed, the line goes
  const off=page.locator('[data-catch-up-on]');
  assert.match(await off.locator('..').innerText(),/^LinkedIn refused three times in a row\. Turn back on$/);
  assert.ok(await off.evaluate(b=>{const a=b.getBoundingClientRect(),c=b.closest('article').getBoundingClientRect();return a.left>=c.left&&a.right<=c.right}));
  if(shots)await page.screenshot({path:join(shots,`catch-up-${width}-${height}-${colorScheme}.png`)});
  await off.click();await off.waitFor({state:'detached'});
  assert.deepEqual(posted,[{account:'linkedin'}]);
  await edit.click();
  const dialog=page.getByRole('dialog',{name:text('LinkedIn welcome')}),fields=dialog.locator('textarea');
  const counter=dialog.locator('#liw-count'),select=dialog.getByLabel(text('Adds people'));
  await dialog.waitFor();await quiet(page);
  if(shots){
   await page.evaluate(()=>document.fonts.ready);
   const tag=`${width}x${height}-${colorScheme}`;
   await page.screenshot({path:join(shots,`welcome-${tag}.png`)});
   if(height===700){
    await dialog.getByRole('button',{name:text('Save'),exact:true}).scrollIntoViewIfNeeded();
    await page.screenshot({path:join(shots,`welcome-footer-${tag}.png`)});
   }
  }
  const approve=await dialog.getByRole('button',{name:text('Approve and turn on')}).boundingBox();
  const save=await dialog.getByRole('button',{name:text('Save'),exact:true}).boundingBox();
  assert.deepEqual([approve.height,save.height],[40,40],`${width} ${colorScheme}: both footer buttons use the standard height`);
  const hint=dialog.getByText(text('Use {} for their first name.','{first_name}'),{exact:true});
  assert.equal(await hint.count(),1);
  assert.ok((await hint.boundingBox()).y<(await fields.first().boundingBox()).y,'the shared hint appears before the message fields');
  assert.deepEqual(await fields.evaluateAll(es=>es.map(e=>e.placeholder)),['Add a note','Say hello','Write a follow-up'].map(k=>text(k)));
  assert.equal(await counter.textContent(),text('{} / {}',0,200));
  const nextLabel=dialog.getByText(text('First message, 2 hours after they accept'),{exact:true});
  const noOverlap=async()=>{
   const c=await counter.boundingBox(),l=await nextLabel.boundingBox();
   assert.ok(l.y>=c.y+c.height+8,`${width} ${colorScheme}: counter ends above the next label`);
  };
  await noOverlap();
  assert.equal(await select.locator('option').first().textContent(),text('Pick a key'));
  const picker=await select.boundingBox();
  const message='Hi {first_name}!\n\nThanks for taking a look.\nWould a quick example help?\nHappy to share one.';
  for(const field of await fields.all()){
   const before=await field.evaluate(e=>({height:e.clientHeight,scroll:e.scrollHeight,
    threeLines:3*parseFloat(getComputedStyle(e).lineHeight)+2*parseFloat(getComputedStyle(e).paddingTop)}));
   assert.ok(before.height>=Math.floor(before.threeLines)&&before.scroll<=before.height+1,`${width}: three clear lines`);
   const r=await field.boundingBox();
   assert.ok(Math.abs(r.x-picker.x)<=1&&Math.abs(r.width-picker.width)<=1,`${width}: select lines up with messages`);
   await field.fill(message);
   const grown=await field.evaluate(e=>({height:e.clientHeight,scroll:e.scrollHeight}));
   assert.ok(grown.height>before.height&&grown.scroll<=grown.height+1,`${width}: room for the full message`);
  }
  await noOverlap();
  assert.equal(await counter.textContent(),text('{} / {}',message.replace('{first_name}','Maximiliana').replace(/\s+/g,' ').length,200));
  await dialog.getByRole('link',{name:text('Add a key')}).click();
  await dialog.waitFor({state:'hidden'});
  await page.getByRole('heading',{name:text('Add a key')}).waitFor();
  await page.waitForFunction(()=>{
   const a=document.activeElement,r=a?.getBoundingClientRect();
   return location.hash==='#settings/apps'&&a?.closest('#ai-key-form')&&r.top>=0&&r.bottom<=innerHeight;
  });
  hasKey=true; // a key is now available, without making or sending anything in the browser
  await page.evaluate(()=>{location.hash='#connections=chat'});
  await openCard();
  await callAfter(page,'linkedin_welcome_view',()=>edit.click());
  await dialog.waitFor();
  assert.equal(await fields.first().inputValue(),message,'visiting Apps keeps the unsaved text');
  assert.equal(await dialog.getByRole('link',{name:text('Add a key')}).count(),0);
  await select.selectOption(key.id);
  // A refused save says why on top of the window, which stays open
  await dialog.getByRole('button',{name:text('Save'),exact:true}).click();
  await toastOnTop(page,refused,process.env.TOAST_SHOT&&`${process.env.TOAST_SHOT}/welcome-${width}x${height}-${colorScheme}.png`);
  assert.ok(await dialog.isVisible());
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
