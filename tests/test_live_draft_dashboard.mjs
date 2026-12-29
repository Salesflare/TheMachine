import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A plain reply shows on its to-do while it is written (api/progress `draft`), as text and never as markup, and is gone
// once the run ended or went on as a full run.
const dashboard=await dashboardPage();
const ID='b2b2b2b2b2b2b2b2';
const card={id:ID,title:'Tell Tobias the quote came in',body:'Tobias asks whether it arrived.',status:'accepted',scope:'work',created_at:new Date().toISOString(),event_ids:[1],
 preparation_status:'starting',preparation_started_at:new Date(Date.now()-6000).toISOString()};
let progress={status:'starting',steps:[{title:'Reading the messages'}]},chat={};
const state=()=>({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){res.end(JSON.stringify(chat));return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify(progress));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,shots=process.env.LIVE_DRAFT_SHOTS,errors=[];
const TEXT='Hi Tobias,\n\nYes, the signed quote came in fine this morning. I have passed it on, so nothing is left for you to do before the board meets on Monday.\n\nBest,\nRobin <b>Hale</b>';
const LONG='Hi Tobias,\n\n'+'Yes, the signed quote came in fine this morning and I have passed it on, so nothing is left to do before the board meets on Monday. '.repeat(7)+'\n\nBest,\nRobin';
const DRAFT=LONG.replace('came in fine','came in only half');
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
  // A full run: the text grows, with nothing to send until the saved one stands in its place, whole and at the same width, also when it differs
  progress={status:'running',steps:[{title:'Writing the draft'}],draft:LONG.slice(0,300)};
  await live.locator('.db').waitFor({timeout:15000});const card_=page.locator(`#task-${ID}`);
  progress={...progress,draft:LONG};await page.waitForFunction(([id,n])=>document.querySelector(`#task-${id} [data-live-draft] .db`)?.textContent.length===n,[ID,LONG.length],{timeout:9000});
  assert.equal(await card_.locator('[data-smart],[data-rev],button.primary').count(),0);
  const before=await live.locator('.db').boundingBox();
  await page.evaluate(id=>{window.least=1e9;const look=()=>{const b=document.querySelector(`#task-${id} .draft .db`);window.least=Math.min(window.least,b?b.getBoundingClientRect().height:0);requestAnimationFrame(look)};look()},ID);
  const running={...card};Object.assign(card,{status:'prepared',preparation_status:'prepared',preparation_body:'A reply is ready.',next_actions:[{kind:'email',to:['tobias@example.org'],body:LONG.replace('on Monday','on Tuesday'),label:'Send',revision:'r1',reply:true}]});
  progress={status:'prepared',steps:[]};
  await page.waitForFunction(id=>/on Tuesday/.test(document.querySelector(`#task-${id} .draft .db`)?.textContent||'')&&!document.querySelector(`#task-${id} [data-live-draft]`),ID,{timeout:15000});await quiet(page);
  const after=await card_.locator('.draft .db').boundingBox(),least=await page.evaluate(()=>window.least);
  assert.ok(Math.abs(after.height-before.height)<=before.height*.15,`the text folded away: ${before.height} to ${after.height}`);
  assert.ok(least>=before.height*.85,`the page collapsed for a moment: ${least}`);assert.ok(Math.abs(after.x-before.x)<2);
  if(shots)await page.screenshot({path:`${shots}/live-draft-saved-${width}x${height}.png`});
  // In its chat, the same: in the place of the answer, no buttons, not kept on the device
  Object.keys(card).forEach(k=>delete card[k]);Object.assign(card,running);progress={status:'running',steps:[]};
  const at=Date.now(),you={kind:'you',text:'Tell him yes',at:at-9000};
  chat={session:true,status:'running',active:true,cursor:null,items:[you],step:{title:'Writing the draft',at:null},draft:DRAFT.slice(0,300)};
  await page.goto('about:blank');await page.goto(base+'/#chat='+ID);const box=page.locator('#chat-log .chat-writing');
  await box.waitFor({timeout:15000});await page.evaluate(()=>{window.keeps=[];const put=localCache.put;localCache.put=(name,value)=>{window.keeps.push(JSON.stringify(value));return put(name,value)}});chat={...chat,draft:DRAFT};
  await page.waitForFunction(n=>document.querySelector('#chat-log .chat-writing [translate]')?.textContent.length===n,DRAFT.length,{timeout:9000});
  assert.equal(await box.locator('button').count(),0);assert.equal(await page.locator('#chat-log .chat-live-say').textContent(),'Writing the draft');
  assert.equal(await box.getAttribute('aria-live'),'off');
  await page.waitForFunction(()=>window.keeps?.length>1,null,{timeout:9000});const kept=await page.evaluate(()=>window.keeps.join());
  assert.ok(kept.includes('Tell him yes')&&!kept.includes('only half'),'a draft that is not saved was kept on the device');
  if(shots)await page.screenshot({path:`${shots}/live-draft-chat-${width}x${height}.png`});
  const wide=await page.locator('#chat-log .chat-writing [translate]').boundingBox();
  Object.assign(card,{status:'prepared',preparation_status:'prepared',next_actions:[{kind:'email',to:['tobias@example.org'],body:LONG,label:'Send',revision:'r1',reply:true}]});
  chat={session:true,status:'prepared',active:false,cursor:null,items:[you,{kind:'reply',text:'A reply is ready.',at,drafts:[{kind:'email',to:['Tobias'],body:LONG,reply:true}]}]};
  await page.locator('#chat-log .chat-draft .chat-clamp').waitFor({timeout:15000});await box.waitFor({state:'detached'});await quiet(page);
  const whole=await page.locator('#chat-log .chat-draft .chat-clamp').boundingBox();
  assert.ok(Math.abs(whole.height-wide.height)<=wide.height*.15,`the chat folded it away: ${wide.height} to ${whole.height}`);
  if(shots)await page.screenshot({path:`${shots}/live-draft-chat-saved-${width}x${height}.png`});
  // Its run ended its turn for Slack: one plain line, no time counting and no Thinking, on the to-do and in its chat
  Object.keys(card).forEach(k=>delete card[k]);Object.assign(card,running,{preparation_status:'running',preparation_started_at:null,preparation_hold:{why:'slack'}});
  progress={status:'running',started_at:null,steps:[{title:'Waiting for Slack…',at:null,waits:true}]};
  chat={session:true,status:'running',active:true,cursor:null,items:[{...you,at:Date.now()-20*6e4}],step:{title:'Waiting for Slack…',at:null,waits:true}};
  await page.goto('about:blank');await page.goto(base);await card_.getByText('Waiting for Slack…').waitFor({timeout:15000});await quiet(page);
  assert.equal(await card_.getByText('Waiting for Slack…').count(),1);
  assert.equal(await card_.locator('.elapsed').count(),0);assert.ok(!/Thinking/.test(await card_.innerText()));assert.equal(await card_.locator('.prep-word,.steps li').count(),0);
  if(shots)await page.screenshot({path:`${shots}/waiting-for-slack-${width}x${height}.png`});
  await page.goto('about:blank');await page.goto(base+'/#chat='+ID);
  await page.waitForFunction(()=>document.querySelector('#chat-log .chat-live-say')?.textContent==='Waiting for Slack…',null,{timeout:15000});
  assert.equal(await page.locator('#chat-log .chat-live .elapsed').count(),0);
  if(shots)await page.screenshot({path:`${shots}/waiting-for-slack-chat-${width}x${height}.png`});
  Object.keys(card).forEach(k=>delete card[k]);Object.assign(card,running);chat={};
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('live draft ok');
