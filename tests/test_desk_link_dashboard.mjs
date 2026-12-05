import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do's link from a task app (task_sync's "Open in The Machine", #card=<id>, or "Chat", #chat=<id>) opened in a
// browser on a computer with the desktop app (its robot left 'desk' here, settings-device.js deskTaken) offers that app
// (settings-device.js deskPlace): a toast with Open, and the palette's "Open in the desktop app", which go to
// computer.themachine.desktop://open?card=<id> (desktop/src/link.rs). Nothing is clicked: a test never opens a desktop
// app. No offer without the desktop app, on a phone, inside the desktop app, for another hash, or on the robot's own
// ?desk= opening. Made-up to-dos; nothing leaves 127.0.0.1.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const ID='0123456789abcdef';
const state={suggestions:[{id:ID,title:'Send the quote',body:'A quote to send.',status:'pending',scope:'work',created_at:now}],
 promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}};
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const IPHONE='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
const DESK='d'.repeat(32);
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const cases=[
  ['card link, desktop app here','#card='+ID,{desk:true},'card='+ID],
  ['chat link, desktop app here','#chat='+ID,{desk:true},'chat='+ID],
  ['no desktop app on this computer','#card='+ID,{},null],
  ['another part of the dashboard','#settings',{desk:true},null],
  ['a made-up id','#card=xyz',{desk:true},null],
  ["the robot's own opening",'?desk='+DESK+'#card='+ID,{desk:true},null],
  ['inside the desktop app','#card='+ID,{desk:true,inApp:true},null],
  ['on a phone','#card='+ID,{desk:true,ua:IPHONE},null]];
 for(const [name,at,{desk,inApp,ua},place] of cases){
  const context=await browser.newContext({viewport:ua?{width:390,height:844}:{width:1440,height:900},locale:'en-US',
   ...(ua?{userAgent:ua,isMobile:true,hasTouch:true}:{})});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(([desk,inApp,DESK])=>{if(desk)localStorage.setItem('desk',DESK);if(inApp)window.machineDesktop={}},[desk,inApp,DESK]);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(name+': '+e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/'+at,{waitUntil:'load'});
  await page.locator('#task-'+ID).waitFor({state:'attached'});
  const offer=page.locator('#toast [data-toast-device="desk-open"]');
  const action=()=>page.evaluate(()=>window.deviceActions.find(a=>a.id==='desk-open').available());
  if(place){
   await offer.waitFor();
   assert.equal(await offer.textContent(),'Open',name);
   assert.match(await page.locator('#toast').textContent(),/Open this to-do in the desktop app\?/,name);
   assert.equal(await action(),true,name);
   assert.equal(await page.evaluate(()=>deskPlace),place,name);  // run: computer.themachine.desktop://open?<place>
   if(process.env.SHOTS)for(const [w,h] of [[1440,900],[1440,700]]){await page.setViewportSize({width:w,height:h});
    await page.screenshot({path:`${process.env.SHOTS}/desk-offer-${place.slice(0,4)}-${w}x${h}.png`})}
  }else{
   // the offer comes on the page's load event, which goto waited for
   assert.equal(await offer.count(),0,name);
   assert.equal(await action(),false,name);
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('desktop app offer for a to-do link: ok');
