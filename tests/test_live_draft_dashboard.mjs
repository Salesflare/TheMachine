import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A plain reply shows on its to-do while it is written (api/progress `draft`), as text and never as markup, and is gone
// once the run ended or went on as a full run.
const dashboard=await dashboardPage();
const ID='b2b2b2b2b2b2b2b2';
const card={id:ID,title:'Tell Tobias the quote came in',body:'Tobias asks whether it arrived.',status:'accepted',scope:'work',created_at:new Date().toISOString(),event_ids:[1],
 preparation_status:'starting',preparation_started_at:new Date(Date.now()-6000).toISOString()};
let progress={status:'starting',steps:[{title:'Reading the messages'}]};
const state=()=>({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify(progress));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,shots=process.env.LIVE_DRAFT_SHOTS,errors=[];
const TEXT='Hi Tobias,\n\nYes, the signed quote came in fine this morning. I have passed it on, so nothing is left for you to do before the board meets on Monday.\n\nBest,\nRobin <b>Hale</b>';
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]]){
  progress={status:'starting',steps:[{title:'Reading the messages'}]};
  const context=await browser.newContext({viewport:{width,height},isMobile:width<500,hasTouch:width<500});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base);const live=page.locator(`#task-${ID} [data-live-draft]`);
  await page.locator(`#task-${ID} .steps li`).waitFor({timeout:15000});
  assert.equal(await live.locator('.draft').count(),0);
  progress={status:'starting',steps:[{title:'Writing the draft'}],draft:TEXT};
  await live.locator('.db').waitFor({timeout:15000});
  assert.equal(await live.locator('.db').textContent(),TEXT);
  assert.equal(await live.locator('b').count(),0);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  if(shots)await page.screenshot({path:`${shots}/live-draft-${width}x${height}.png`});
  progress={status:'running',steps:[{title:'Thinking'}]};
  await live.locator('.draft').waitFor({state:'detached',timeout:9000});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('live draft ok');
