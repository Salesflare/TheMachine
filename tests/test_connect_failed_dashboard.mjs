import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Other, Android notifications with the phone away: the setup that stopped says what to do in plain
// words, with its help section one click away (onboarding.setup_problem, ERRORS). Never an account ID or a raw code
// ("phone-android does not work yet: android_offline" was the card once). All mocked. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const FAILED={session:'a1',state:'failed',label:'Android notifications',source:'android',group:'other',lines:[],
 error:'Your phone isn’t connected',fix:'open the OpenClaw app on it. New phone? Pair it first',learn:'android#phone-not-connected'};
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action}=JSON.parse(body);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:null,paired:true,sources:[
   {name:'android',service:'android',label:'Android notifications',what:'The notifications on your Android phone, through the OpenClaw app.',connected:0,broker:false,form:{ask:[],secret:null}}]}));return}
  if(action==='connect_start'||action==='connect_poll'){res.end(JSON.stringify(FAILED));return}
  res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[1440,900,'dark'],[390,844,'light'],...shots?[[1440,700,'light'],[390,844,'dark']]:[]]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/#connections=other');
  const pane=page.locator('#connect-add');
  await pane.locator('[data-connect="android"]').click();
  await pane.locator('form[data-connect-setup="android"]').waitFor();
  await pane.getByRole('button',{name:'Connect'}).click();
  const alert=pane.locator('p.alert');await alert.waitFor();
  assert.equal(await alert.innerText(),'Your phone isn’t connected. Open the OpenClaw app on it. New phone? Pair it first. Learn more');
  assert.equal(await alert.locator('a').getAttribute('href'),'https://themachine.computer/help/android#phone-not-connected');
  const text=await pane.innerText();
  assert.doesNotMatch(text,/[a-z]+_[a-z]+|phone-android|personal-android|does not work yet/);
  assert.ok(!text.includes('—'),'no em dashes');
  assert.ok(await pane.getByRole('button',{name:'Try again'}).isVisible());
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  if(shots)await page.screenshot({path:`${shots}/android-failed-${width}x${height}-${scheme}.png`});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('connect failed dashboard ok');
