import {quiet} from './page-calls.mjs';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot's moods (robot_moods, dashboard/todos-moods.js): in Talk he listens while the owner speaks, speaks while the voice
// does, works while a to-do runs and is calm otherwise; on a to-do he asks beside the question and is sorry beside the reason,
// where the Preparing line's robot stands. Every change is seven pictures through the calm pose, one robot at a time; with
// reduced motion one still; with the flag off nothing of it is there or asked for.
const dashboard=await dashboardPage();
const [RUN,ASK,TWO,STUCK,STOP]=['a1','b2','c3','d4','e5'].map(x=>x.repeat(8)),now=new Date().toISOString();
const card=(id,title,body,more)=>({id,title,body,status:'accepted',scope:'work',created_at:now,event_ids:[1],source_line:'Source: WhatsApp from Robin Example · Fri, Dec 25',...more});
const running={preparation_status:'running',preparation_started_at:new Date(Date.now()-42000).toISOString()},asks={preparation_status:'blocked',preparation_reason:'Which day suits you?',preparation_questions:[{question:'Which day suits you?',options:['Tuesday','Thursday']}]},stuck={preparation_status:'blocked',preparation_error:'no_result',preparation_reason:'The page didn’t load, so I couldn’t book the table. You can try again.'};
const fresh=()=>[card(RUN,'Reply to the venue about the offsite','They ask how many people come.',running),card(ASK,'Plan the call with the partner','They would like to talk this week.',asks),
 card(TWO,'Order the shirts for the team','The shop needs two things first.',{...asks,preparation_reason:'Sizes?',preparation_questions:[{question:'Which sizes do you need?'},{question:'Which color?',options:['Green','Black']}]}),
 card(STUCK,'Book a table for Friday','Four people, at seven.',stuck),card(STOP,'Look up the train times','For Thursday morning.',{...stuck,preparation_error:'stopped',preparation_reason:'You stopped this.'})];
let on=true,asked=[],cards=fresh(),step={title:'Writing the draft',look:'type'};
const state=()=>({robot_at_work:true,...(on?{robot_moods:true}:{}),talk_ready:true,suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const ANSWERS={talk_status:{ready:true,limit:600,warn:540},talk_start:{id:'feedfeedfeedfeed',via:'signin',per_use:false,limit:1800,warn:1740,tools:[],main:true,instructions:'x',voice:'cedar',speed:1,turn:{type:'semantic_vad'},ask_note:'x',notes:{}},talk_offer:{sdp:'v=0\r\nanswer\r\n'}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify({status:'running',steps:step?[step]:[]}));return}
 if(url.pathname==='/api/action'){res.end(JSON.stringify(ANSWERS[JSON.parse(body).action]||{ok:true}));return}
 if(url.pathname.startsWith('/brand/')){asked.push(url.pathname);try{const f=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,SHOTS=process.env.SHOT_DIR;
const FAKE_RTC=()=>{navigator.mediaDevices.getUserMedia=async()=>{const ac=new AudioContext(),d=ac.createMediaStreamDestination();return d.stream};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new'}addTrack(){}createDataChannel(){return this.dc=window.__dc={readyState:'connecting',send(){},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(){}async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.()},60)}close(){}}};
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
 const open=async(w,h,scheme,extra={})=>{cards=fresh();step={title:'Writing the draft',look:'type'};asked=[];const phone=w<500,context=await browser.newContext({viewport:{width:w,height:h},isMobile:phone,hasTouch:phone,deviceScaleFactor:phone?3:2,colorScheme:scheme,locale:'en-US',...extra});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());await context.addInitScript(FAKE_RTC);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base);await page.locator(`#task-${RUN} .steps li`).waitFor({timeout:15000});return page};
 const small=(page,id)=>page.evaluate(id=>[...document.querySelectorAll(`#task-${id} :is(p,span,div)`)].map(n=>[n,getComputedStyle(n,'::before')]).filter(([,s])=>/(work|mood)-/.test(s.backgroundImage)&&s.content!=='none').map(([n,s])=>({picture:/(?:work|mood)-[\w-]+/.exec(s.backgroundImage)[0],frame:Math.round(-parseFloat(s.backgroundPositionX)/18),text:n.textContent.trim().slice(0,40)})),id);
 const high=page=>page.evaluate(ids=>ids.map(id=>document.getElementById('task-'+id).getBoundingClientRect().height),[RUN,ASK,TWO,STUCK,STOP]);
 const talkTo=async(page,w)=>{if(w<500)await page.evaluate(()=>drawerOpen());await page.locator('#side-talk').click();await page.waitForFunction(()=>document.querySelector('#talk-view .talk-live strong')?.textContent==='Live')};
 const say=(page,type)=>page.evaluate(type=>window.__dc.onmessage({data:JSON.stringify({type})}),type),mood=(page,m)=>page.waitForFunction(m=>{const c=document.querySelector('#talk-view .mood-robot');return c?.dataset.mood===m},m,{timeout:8000}),settled=(page,m,f)=>page.waitForFunction(([m,f])=>{const c=document.querySelector('.mood-robot');return c?.dataset.mood===m&&new RegExp('^'+f+'\\d+$').test(c.dataset.now)},[m,f],{timeout:8000});
 for(const [w,h] of [[390,844],[1440,900]])for(const scheme of ['light','dark']){const at=`${w} ${scheme}`;
  on=false;let page=await open(w,h,scheme);await page.waitForFunction(()=>document.documentElement.matches('.aw-on'));await quiet(page);const without=await high(page);
  assert.equal(await page.locator('[data-mood]').count(),0,at+': flag off');assert.deepEqual(asked.filter(x=>x.includes('mood-')),[],'flag off: no pictures');
  await talkTo(page,w);assert.equal(await page.locator('.aw-talk,.mood-talk').count(),0,'flag off: no robot while nothing runs');await page.context().close();
  on=true;page=await open(w,h,scheme);await page.waitForFunction(()=>document.documentElement.matches('.aw-on.mood-on'));await quiet(page);
  assert.ok(!asked.some(x=>/mood-(listen|speak|ways)/.test(x)),'the big ones only in Talk');
  const all=Object.fromEntries(await Promise.all([['run',RUN],['ask',ASK],['two',TWO],['stuck',STUCK],['stop',STOP]].map(async([k,id])=>[k,await small(page,id)])));console.log(at,JSON.stringify(all));
  assert.deepEqual([all.run.length,all.run[0].picture],[1,'work-type-s'],at);
  assert.deepEqual(all.ask,[{picture:'mood-s',frame:13,text:'Needs you: Which day suits you?'}],at);
  assert.deepEqual(all.two,[{picture:'mood-s',frame:13,text:'Needs you:'}],at);
  assert.deepEqual(all.stuck.map(x=>[x.picture,x.frame]),[['mood-s',17]],at);assert.deepEqual(all.stop,[],at+': stopped by the owner is not a failure');
  const withHim=await high(page);console.log(at,'height without',without,'with',withHim);
  if(SHOTS){await screenshot(page,`${SHOTS}/moods-${w}-${scheme}.png`);await page.locator('#task-'+STOP).scrollIntoViewIfNeeded();await screenshot(page,`${SHOTS}/moods2-${w}-${scheme}.png`);await page.evaluate(()=>scrollTo(0,0))}
  withHim.forEach((x,i)=>assert.ok(Math.abs(x-without[i])<=.5,`${at}: to-do ${i} is ${x}px high, ${without[i]}px without him`));
  // The words start where the source line's text does and where the running step's do; he stands on the first line's middle
  const row=await page.evaluate(ids=>ids.map(([id,sel])=>{const c=document.getElementById('task-'+id),ink=n=>{const r=document.createRange();r.selectNodeContents(n);return r.getClientRects()[0]},p=c.querySelector(sel),s=getComputedStyle(p,'::before'),b=p.getBoundingClientRect(),l=ink(p);
   return {column:l.left-ink(c.querySelector('.card-source .src')).left,middle:b.top+parseFloat(s.top)+8.5-(l.top+l.bottom)/2}}),[[ASK,'[data-mood]'],[TWO,'[data-mood]'],[STUCK,'[data-mood]']]);
  // His room is there before his picture is: a slow phone sees no words move when he comes
  const moved=await page.evaluate(()=>{const at=()=>[...document.querySelectorAll('.card [data-mood]')].map(n=>{const r=document.createRange();r.selectNodeContents(n);const b=r.getClientRects()[0];return [b.left,b.top]}).join(),now=at();document.documentElement.classList.remove('mood-on');const before=at();document.documentElement.classList.add('mood-on');return [before,now]});
  assert.equal(moved[0],moved[1],at);
  for(const r of row)assert.ok(Math.abs(r.column)<=.5&&Math.abs(r.middle)<=1,`${at}: ${JSON.stringify(row)}`);
  // The run ends in a question: seven pictures, from typing through calm to asking, then he stands; and back to work on an answer
  await page.evaluate(id=>{window.__seen=[];const look=()=>{const c=document.getElementById('task-'+id),n=[...c.querySelectorAll('.prep-main,[data-mood]')].map(x=>{const s=getComputedStyle(x,'::before');return /mood-s/.test(s.backgroundImage)?Math.round(-parseFloat(s.backgroundPositionX)/18):/work-(\w+)/.exec(s.backgroundImage)?.[1]});const k=n.join('+');if(__seen.at(-1)!==k)__seen.push(k);requestAnimationFrame(look)};look()},RUN);
  await page.evaluate(([id,x])=>{Object.assign(state.suggestions.find(s=>s.id===id),x);render()},[RUN,asks]);
  await page.waitForFunction(()=>window.__seen.at(-1)==='13');assert.deepEqual(await page.evaluate(()=>__seen),['type','9','8','7','0','10','11','12','13'],at);
  assert.equal(await page.locator('.mood-way').count(),0);
  await page.evaluate(([id,x])=>{__seen.length=0;const s=state.suggestions.find(s=>s.id===id);delete s.preparation_questions;delete s.preparation_reason;Object.assign(s,x);render()},[RUN,running]);
  await page.waitForFunction(()=>window.__seen.at(-1)==='type');assert.deepEqual(await page.evaluate(()=>__seen.slice(-8)),['12','11','10','0','7','8','9','type'],at);
  // Talk: calm, listens, speaks, and with a to-do that runs its work, with the step under him
  await talkTo(page,w);await page.evaluate(()=>{talkLog.push({role:'user',text:'What does the venue want to know?'},{role:'machine',text:'How many people come, and whether you need the projector.'});talkViewPaint()});
  await mood(page,'calm');const place=()=>page.evaluate(()=>{const r=document.querySelector('.mood-robot').getBoundingClientRect();return [r.left,r.top,r.width,r.height]}),first=await place();
  const shot=async n=>{if(SHOTS)await screenshot(page,`${SHOTS}/talk-${n}-${w}-${scheme}.png`)};await shot('calm');
  await page.evaluate(()=>{window.__big=[];const c=document.querySelector('.mood-robot');new MutationObserver(()=>__big.push([c.dataset.now,performance.now()])).observe(c,{attributes:true,attributeFilter:['data-now']})});
  await say(page,'input_audio_buffer.speech_started');await settled(page,'listen','mood-listen');await page.waitForFunction(()=>__big.some(x=>x[0]==='mood-listen3'));await shot('listens');
  await say(page,'input_audio_buffer.speech_stopped');await page.evaluate(()=>{__big.length=0});await say(page,'output_audio_buffer.started');await page.waitForFunction(()=>__big.some(x=>x[0]==='mood-speak3'));await shot('speaks');
  const way=await page.evaluate(()=>{const n=__big.findIndex(x=>x[0]==='mood-listen2'),e=__big.findIndex(x=>x[0]==='mood-speak3');return {names:__big.slice(n,e).map(x=>x[0]),ms:__big[e][1]-__big[n][1]}});console.log(at,JSON.stringify(way));
  assert.deepEqual(way.names,['mood-listen2','mood-listen1','mood-listen0','mood-ways0','mood-speak0','mood-speak1','mood-speak2'],at);assert.ok(way.ms>=480&&way.ms<900,`${at}: ${way.ms} ms`);
  await say(page,'output_audio_buffer.stopped');await mood(page,'calm');
  await page.evaluate(id=>{talk.sid=id;talkViewPaint()},RUN);await settled(page,'type','work-type');await page.locator('.talk-foot .talk-step.on').waitFor();await page.evaluate(()=>progressOnce());assert.equal(await page.locator('.talk-step [data-steps] li').count(),1,'the steps were read and written');assert.equal(await page.locator('.talk-foot .ts-band span').last().innerText(),'Writing the draft');await shot('works');
  assert.equal(await page.locator('.mood-robot').count(),1);assert.equal(await page.locator('.aw-robot').count(),0,'one robot');
  assert.deepEqual(await place(),first,'he stays in his place when a step comes under him');
  const fit=await page.evaluate(()=>{const r=document.querySelector('.mood-talk').getBoundingClientRect(),f=document.querySelector('.talk-foot').getBoundingClientRect(),l=document.querySelector('.talk-log').getBoundingClientRect(),m=document.querySelector('.mood-robot').getBoundingClientRect();return {above:r.top>=l.bottom-1,below:r.bottom<=f.top+1,mid:Math.abs((m.left+m.right)/2-(l.left+l.right)/2)<=1}});assert.deepEqual(fit,{above:true,below:true,mid:true},at);
  // The flag goes off while Talk is open: back to the robot at work alone, without a reload
  await page.evaluate(()=>{delete state.robot_moods});await page.locator('.aw-robot').waitFor();assert.equal(await page.locator('.mood-robot').count(),0);
  await page.context().close()}
 on=true;const page=await open(390,844,'light',{reducedMotion:'reduce'});await page.waitForFunction(()=>document.documentElement.matches('.mood-on'));
 await page.evaluate(([id,x])=>{Object.assign(state.suggestions.find(s=>s.id===id),x);render()},[RUN,asks]);assert.equal((await small(page,RUN))[0].frame,13);assert.equal(await page.locator('.mood-way').count(),0,'reduced motion: no way in between');
 await talkTo(page,390);await mood(page,'calm');await say(page,'input_audio_buffer.speech_started');await mood(page,'listen');
 const still=await page.evaluate(async()=>{const c=document.querySelector('.mood-robot'),a=c.dataset.now;let n=0;new MutationObserver(()=>n++).observe(c,{attributes:true});await new Promise(r=>setTimeout(r,1500));return [a,n]});assert.deepEqual(still,['mood-listen3',0],'reduced motion: one still');await page.context().close();
 assert.deepEqual(errors,[]);console.log('ok robot moods');
}finally{await browser?.close();server.close()}
