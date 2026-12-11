import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {chromium} from './browser.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

const dashboard=(await dashboardPage()).replace('__BASE__','/');
const assets=JSON.parse(execFileSync('python3',['-c',
 'import json; from machine.config import BRAND_ASSETS; print(json.dumps({key: str(path) for key, path in BRAND_ASSETS.items()}))'],
 {encoding:'utf8'}));
const en=await readCatalog('en');
const card={id:'a'.repeat(16),title:'Book the meeting room',body:'Reserve a room for the planning meeting.',status:'pending',
 scope:'work',origin:'owner',created_at:new Date().toISOString(),event_ids:[]};
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;
 if(path==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(path.startsWith('/brand/')){
  if(!Object.hasOwn(assets,path)){res.statusCode=404;return res.end()}
  res.setHeader('Content-Type',path.endsWith('.woff2')?'font/woff2':path.endsWith('.webp')?'image/webp':'image/png');
  return res.end(await readFile(assets[path]));
 }
 if(path==='/sw.js'){res.statusCode=404;return res.end()}
 res.setHeader('Content-Type','application/json');
 res.end(JSON.stringify(path==='/api/status'?{suggestions:[card],promises:[],connectors:[],decisions:[],analyses:[],deliveries:[],suggestion_counts:{}}:{}));
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const labels=['New to-do','New person','New organization','New project','New event'];
const shotDir=process.env.ANDROID_RECORD_SHOTS;
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [platform,colorScheme] of [['android','light'],['android','dark'],['older-android','light'],['ios','light'],['web','light'],['desktop','light']]){
  const mobile=platform!=='desktop';
  const agent=platform==='ios'?'iPhone Mobile TheMachineApp/12':'Android Mobile'+(platform==='web'?'':' TheMachineApp/12');
  const context=await browser.newContext({viewport:{width:mobile?390:1440,height:mobile?844:900},isMobile:mobile,hasTouch:mobile,
   locale:'en-US',colorScheme,userAgent:mobile?agent:undefined});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(({platform,createdAt})=>{
   Date.now=()=>new Date(createdAt).getTime();
   if(platform==='ios')window.machinePhone={settings:async()=>({state:'ok'})};
   if(platform==='android'||platform==='older-android'){
    window.recordOpens=0;
    window.machinePhone={tailscale:async()=>({state:'off'})};
    if(platform==='android')window.machinePhone.recordMeeting=async()=>{window.recordOpens++};
   }
  },{platform,createdAt:card.created_at});
  const page=await context.newPage();
  page.on('pageerror',e=>errors.push(platform+': '+e.message));
  await page.goto(base);await page.locator('#task-'+card.id).waitFor();
  const plus=page.locator('#new-card-top'),menu=page.locator('#new-menu');
  if(mobile){
   await plus.tap();
   const canRecord=platform==='android';
   const record=canRecord?catalogText(en,'Record meeting'):'';
   assert.deepEqual(await menu.getByRole('menuitem').allTextContents(),canRecord?[labels[0],record,...labels.slice(1)]:labels);
   const box=await menu.boundingBox();
   assert.ok(box.x>=0&&box.x+box.width<=390&&box.y+box.height<=844,'the + menu fits');
   if(shotDir&&platform==='android'){
    await page.evaluate(()=>document.fonts.ready);
    await page.waitForFunction(()=>[...document.images].filter(img=>img.getClientRects().length).every(img=>img.complete&&img.naturalWidth));
    await page.screenshot({path:`${shotDir}/after-390x844-${colorScheme}.png`});
   }
   if(canRecord){
    assert.equal(await page.evaluate(()=>window.recordOpens),0,'opening the menu does not open the recorder');
    await menu.getByRole('menuitem',{name:record}).tap();
    await menu.waitFor({state:'hidden'});
    assert.equal(await page.evaluate(()=>window.recordOpens),1);
    assert.equal(await page.locator('#new-card[open]').count(),0);
    await plus.tap();
   }
   await menu.getByRole('menuitem',{name:labels[0]}).tap();
  }else{
   assert.ok(!await plus.isVisible());
   await page.locator('#side-new').click();
  }
  await page.locator('#new-card[open] #nc-text').waitFor();
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();await new Promise(r=>server.close(r))}
