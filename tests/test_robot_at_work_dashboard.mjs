import {quiet} from './page-calls.mjs';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot at work (robot_at_work, dashboard/todos-at-work.js): beside a running to-do's Preparing line, doing what its
// step says, and big in Talk with the step under him. His row is as high as without him, its step starts where the source line's text does; he stands still off
// the screen and with reduced motion; with the flag off nothing of him is there, and none of his pictures are asked for.
const dashboard=await dashboardPage();
const A='a1a1a1a1a1a1a1a1',B='b2b2b2b2b2b2b2b2',now=new Date().toISOString();
const card=(id,title,body,ago)=>({id,title,body,status:'accepted',scope:'work',created_at:now,event_ids:[1],preparation_status:'running',preparation_started_at:new Date(Date.now()-ago*1000).toISOString()});
const cards=[card(A,'Reply to the venue about the offsite','They ask how many people come and whether we need the projector.',42),card(B,'Find who can review the partner guide','The guide is due on Friday. Three partners read the first version and asked for a shorter one, with the prices on the first page and a list of who to call.',134)];
cards[1].source_line='Source: WhatsApp from Robin Example · Fri, Dec 25';
const STEPS={[A]:{title:'Writing the draft',look:'type'},[B]:{title:'Looking up people and projects',look:'read'}};
let on=true,asked=[];
const state=()=>({...(on?{robot_at_work:true}:{}),talk_ready:true,suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const ANSWERS={talk_status:{ready:true,limit:600,warn:540},talk_start:{id:'feedfeedfeedfeed',via:'signin',per_use:false,limit:1800,warn:1740,tools:[],main:true,instructions:'x',voice:'cedar',speed:1,turn:{type:'semantic_vad'},ask_note:'x',notes:{}},talk_offer:{sdp:'v=0\r\nanswer\r\n'}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify({status:'running',steps:[STEPS[url.searchParams.get('id')]]}));return}
 if(url.pathname==='/api/action'&&JSON.parse(body).action==='card_chat'){res.end(JSON.stringify(chatNow()));return}
 if(url.pathname==='/api/action'){res.end(JSON.stringify(ANSWERS[JSON.parse(body).action]||{ok:true}));return}
 if(url.pathname.startsWith('/brand/')){asked.push(url.pathname);try{const f=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,SHOTS=process.env.SHOT_DIR;
const FAKE_RTC=()=>{navigator.mediaDevices.getUserMedia=async()=>{const ac=new AudioContext(),d=ac.createMediaStreamDestination();return d.stream};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new'}addTrack(){}createDataChannel(){return this.dc=window.__dc={readyState:'connecting',send(){},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(){}async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.()},60)}close(){}}};
const chatNow=()=>({session:true,active:true,status:'running',cursor:null,live:null,step:{title:STEPS[A].title,at:null},steering:true,items:[{kind:'reply',text:'They ask how many people come.',at:Date.now()-300000},
 {kind:'you',text:'Twelve people',at:Date.now()-42000},{kind:'you',text:'And keep it short',at:Date.now()-3000,steer:'waiting'}]});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
 const open=async(w,h,scheme,extra={})=>{const phone=w<500,context=await browser.newContext({viewport:{width:w,height:h},isMobile:phone,hasTouch:phone,deviceScaleFactor:phone?3:2,colorScheme:scheme,locale:'en-US',...extra});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());await context.addInitScript(FAKE_RTC);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base);await page.locator(`#task-${B} .steps li`).waitFor({timeout:15000});return page};
 const him=(page,id)=>page.evaluate(id=>{const s=getComputedStyle(document.querySelector(`#task-${id} .prep-main`),'::before');return {picture:/work-[\w-]+/.exec(s.backgroundImage)?.[0],move:s.animationName,play:s.animationPlayState,content:s.content}},id);
 const high=page=>page.evaluate(ids=>ids.map(id=>document.getElementById('task-'+id).getBoundingClientRect().height),[A,B]);
 for(const [w,h] of [[390,844],[1440,900]])for(const scheme of ['light','dark']){const at=`${w} ${scheme}`;
  on=false;asked=[];let page=await open(w,h,scheme);await quiet(page);const without=await high(page);
  assert.equal((await him(page,A)).content,'none',at);assert.deepEqual(asked.filter(x=>x.includes('work-')),[],'flag off: no pictures');
  if(SHOTS)await screenshot(page,`${SHOTS}/off-${w}-${scheme}.png`);await page.context().close();
  on=true;asked=[];page=await open(w,h,scheme);await page.waitForFunction(()=>document.documentElement.matches('.aw-on.aw-go'));
  assert.deepEqual([(await him(page,A)).picture,(await him(page,B)).picture],['work-type-s','work-read-s'],at);
  assert.equal((await him(page,A)).play,'running');assert.ok(!asked.some(x=>/work-(read|type|think)\.webp/.test(x)),'the big ones only in Talk');
  const withHim=await high(page);console.log(at,'height without',without,'with',withHim);
  if(SHOTS)await screenshot(page,`${SHOTS}/small-${w}-${scheme}.png`);
  withHim.forEach((x,i)=>assert.ok(Math.abs(x-without[i])<=.5,`${at}: the to-do is ${x}px high, ${without[i]}px without him`));
  // One text column under the source line's text, the step and its clock on one line, and Show more close to its text with
  // the source line after it as far away as from a text without one
  const row=await page.evaluate(id=>{const c=document.getElementById('task-'+id),ink=n=>{const r=document.createRange();r.selectNodeContents(n);return r.getBoundingClientRect()},mid=n=>{const b=ink(n);return (b.top+b.bottom)/2};
   const src=ink(c.querySelector('.card-source .src')),step=c.querySelector('.steps li'),clock=c.querySelector('.elapsed'),m=c.querySelector('.more');
   return {column:ink(step).left-src.left,line:mid(step)-mid(clock),figures:getComputedStyle(clock).fontVariantNumeric,more:m.hidden?null:{text:ink(m).top-c.querySelector('.body').getBoundingClientRect().bottom,next:src.top-ink(m).bottom}}},B);
  assert.ok(Math.abs(row.column)<=.5&&Math.abs(row.line)<=.5&&row.figures==='tabular-nums',`${at}: ${JSON.stringify(row)}`);
  if(w<500)assert.ok(row.more,at);if(row.more)assert.ok(row.more.text>=4&&row.more.text<=8&&row.more.next>=15&&row.more.next<=18,`${at}: ${JSON.stringify(row.more)}`);
  // As much room above and below him as between the to-do's other rows
  const gaps=await page.evaluate(id=>{const c=document.getElementById('task-'+id),at=(sel,text)=>[...c.querySelectorAll(sel)].find(n=>n.checkVisibility()&&n.textContent.trim()===text).getBoundingClientRect(),r=c.querySelector('.prep-main').getBoundingClientRect();
   const body=at('*','They ask how many people come and whether we need the projector.'),read=at('a,button,summary,span','Read message'),more=at('summary,button,span','Details');return {rows:read.top-body.bottom,above:r.top-read.bottom,below:more.top-r.bottom}},A);console.log(at,JSON.stringify(gaps));
  for(const side of ['above','below'])assert.ok(Math.abs(gaps[side]-gaps.rows)<=.5,`${at}: ${gaps[side]}px ${side} him, ${gaps.rows}px between the other rows`);
  assert.equal((await page.locator(`#task-${A}`).innerText()).match(/Preparing…/g).length,1,at+': said once');
  const cut=await page.evaluate(id=>{const l=document.querySelector(`#task-${id} .steps li`);return l.scrollWidth-l.clientWidth},B);assert.ok(cut<=0,`${at}: a long step shows whole (${cut}px cut)`);
  const wide=await page.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);assert.ok(wide[0]<=wide[1],at);
  // Off the screen he stands still
  await page.evaluate(()=>{document.querySelector('#suggestions').style.marginTop='4000px'});await page.waitForFunction(()=>!document.documentElement.matches('.aw-go'));
  assert.equal((await him(page,A)).play,'paused');await page.evaluate(()=>{document.querySelector('#suggestions').style.marginTop=''});
  // Talk: big, with the step under him, gone when the run ends
  if(w<500)await page.evaluate(()=>drawerOpen());await page.locator('#side-talk').click();await page.waitForFunction(()=>document.querySelector('#talk-view .talk-live strong')?.textContent==='Live');
  assert.equal(await page.locator('.aw-talk').count(),0,'nothing asked for, nothing of him');
  await page.evaluate(id=>{talkLog.push({role:'user',text:'What does the venue want to know?'},{role:'machine',text:'How many people come, and whether you need the projector. I’m writing the reply now.'});talk.sid=id;talkViewPaint()},A);
  await page.locator('.aw-talk .steps li').waitFor({timeout:8000});await quiet(page);
  assert.equal(await page.locator('.aw-talk .steps').innerText(),'Writing the draft');
  const fit=await page.evaluate(()=>{const r=document.querySelector('.aw-talk').getBoundingClientRect(),f=document.querySelector('.talk-foot').getBoundingClientRect(),l=document.querySelector('.talk-log').getBoundingClientRect();return {above:r.top>=l.bottom-1,below:r.bottom<=f.top+1}});
  assert.deepEqual(fit,{above:true,below:true},at);
  if(SHOTS)await screenshot(page,`${SHOTS}/talk-${w}-${scheme}.png`);
  await page.evaluate(id=>{state.suggestions.find(x=>x.id===id).preparation_status='done'},A);await page.locator('.aw-talk').waitFor({state:'detached',timeout:5000});
  await page.context().close()}
 // Its chat has the to-do's own row: the same robot, step and clock, also with a message that waits for the run, and its
 // words stay where they are while his pictures come in. Off: the dots, as before
 for(const [w,h] of [[390,844],[1440,900]])for(const scheme of ['light','dark']){const at=`chat ${w} ${scheme}`;on=true;
  let let_in,held=new Promise(r=>let_in=r);const page=await open(w,h,scheme);await page.route('**/brand/work-*',async r=>{await held;r.continue()});
  await page.evaluate(id=>{location.hash='#chat='+id},A);const row=page.locator('#chat-log .chat-prep');await row.locator('li').waitFor();
  const left=()=>page.evaluate(()=>{const li=document.querySelector('.chat-prep li').getBoundingClientRect(),r=document.querySelector('.chat-prep').getBoundingClientRect();return [li.left,li.top,r.height]});
  await page.evaluate(()=>{document.documentElement.classList.remove('aw-on')});const before=await left();let_in();
  await page.waitForFunction(()=>document.documentElement.matches('.aw-on.aw-go'));const after=await left();
  after.forEach((x,i)=>assert.ok(Math.abs(x-before[i])<=.5,`${at}: moved ${before} ${after}`));
  assert.equal(await row.locator('li').innerText(),STEPS[A].title,at);assert.equal(await row.locator('.elapsed').getAttribute('data-since'),cards[0].preparation_started_at,at);
  assert.equal(await page.evaluate(()=>/work-[\w-]+/.exec(getComputedStyle(document.querySelector('.chat-prep .prep-main'),'::before').backgroundImage)?.[0]),'work-type-s',at);
  assert.equal(await page.locator('#chat-log .typing').count(),0,at);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),at);
  if(SHOTS)await screenshot(page,`${SHOTS}/chat-${w}-${scheme}.png`);await page.context().close();
  on=false;const off=await open(w,h,scheme);await off.evaluate(id=>{location.hash='#chat='+id},A);await off.locator('#chat-log .chat-live .typing').waitFor();
  assert.equal(await off.locator('.chat-prep').count(),0,at);if(SHOTS)await screenshot(off,`${SHOTS}/chat-off-${w}-${scheme}.png`);await off.context().close();on=true}
 const page=await open(390,844,'light',{reducedMotion:'reduce'});await page.waitForFunction(()=>document.documentElement.matches('.aw-on'));
 assert.equal((await him(page,A)).move,'none','reduced motion: one still');await page.context().close();
 assert.deepEqual(errors,[]);console.log('ok robot at work');
}finally{await browser?.close();server.close()}
