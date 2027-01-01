import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What The Machine does while an answer is awaited in a live talk (dashboard/todos-talk-step.js): on the screen within a second on every voice, changing with
// the step, gone at the answer, when they talk over it, after an error and at End, and nothing else on the page moves for it. Made-up data.
// SHOT_DIR=<folder> saves pictures, with long steps in German and every pose.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),SHOTS=process.env.SHOT_DIR;
const card={id:ID,title:'Reply to Dana about the offsite',body:'She asks for a day.',status:'pending',preparation_status:'',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],next_actions:[]};
const STEPS={look:['Thinking…','think'],after:['Going through the results','think'],other:['Working on it','think'],search:['Looking up people and projects','read'],filter_messages:['Searching your messages','read'],
 calendar:['Reading your calendar','read'],todo_details:['Checking the to-do','read'],create_todo:['Adding a to-do','type'],named:'Looking up {}',named_in:'Looking up {} in your messages'};
const LINES=Array.from({length:12},(_,i)=>({id:i+1,ident:'line-'+i,at:new Date(Date.now()-6e5+i*1000).toISOString(),who:i%2?'machine':'owner',via:'app',text:`Line ${i} of what was said before.`}));
let way,step,answer,tool,alive;
const turnEnds=()=>new Promise(ok=>{answer=ok}),toolEnds=()=>new Promise(ok=>{tool=ok});
const did={main_chat_view:()=>({lines:LINES,older:false,todos:{},thinking:false,working:null,mark:'m'}),talk_status:()=>({ready:true}),
 talk_start:a=>({id:'feedfeedfeed0001',gpt:way!=='realtime',codex:way==='codex',voice:'cedar',per_use:false,limit:1800,warn:1740,main:!!a.main,languages:['en'],steps:STEPS,notes:{say:'Tell them: {}',failed:'Say it went wrong.'}}),
 talk_offer:()=>({sdp:'v=0\r\nanswer\r\n'}),talk_alive:()=>{alive++;return step?{moved:false,step}:{moved:false}},talk_turn:turnEnds,talk_tool:toolEnds,
 card_chat:()=>({session:false,status:'done',active:false,cursor:'k',items:[{kind:'you',text:'Hi',at:Date.now()-5e5},{kind:'reply',text:'Hello.',at:Date.now()-4e5}]})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:true,robot_at_work:true,robot_moods:true,first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');res.end(JSON.stringify(await did[r.action]?.(r.args||{})||{ok:true}));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const FAKE=()=>{if(!navigator.mediaDevices)return;navigator.mediaDevices.getUserMedia=async()=>new AudioContext().createMediaStreamDestination().stream;
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';this.iceGatheringState='complete'}addTrack(){}async getStats(){return new Map()}
  createDataChannel(){return this.dc=window.__dc={readyState:'connecting',send(){},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.();this.dc.onmessage({data:'{"type":"session.started"}'})},30)}close(){this.connectionState='closed'}};
 window.__say=e=>window.__dc.onmessage({data:JSON.stringify(e)})};
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
const RUNS=[['codex',true],['gpt',true],['gpt',false],['realtime',false]],SIZES=[[1440,'light'],[390,'dark'],...(SHOTS?[[1440,'dark'],[390,'light']]:[])];
try{for(const [width,scheme] of SIZES)for(const [voice,main] of RUNS){way=voice;step=null;answer=tool=null;alive=0;const phone=width<600,at=`${voice} ${main?'chat':'to-do'} ${width}`;
 const context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',colorScheme:scheme,deviceScaleFactor:SHOTS?3:1});await context.addInitScript(FAKE);
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const shot=async name=>{if(SHOTS)await screenshot(page,`${SHOTS}/${name}-${voice}-${main?'chat':'todo'}-${width}-${scheme}.png`)};
 const shows=(x,ms=1000)=>page.waitForFunction(x=>document.querySelector('.talk-step.on .ts-band span:last-child')?.textContent===x,x,{timeout:ms}).catch(()=>assert.fail(`${at}: no "${x}" within ${ms} ms`));
 const gone=async why=>{await page.waitForFunction(()=>getComputedStyle(document.querySelector('.ts-band')).opacity==='0',null,{timeout:1500}).catch(()=>assert.fail(`${at}: still there ${why}`))};
 // Where everything on the page stands, the pill's own words left out
 const places=()=>page.evaluate(()=>[...document.querySelectorAll('main *')].filter(x=>!x.closest('.ts-band,.ts-rest,.talk-live,#toast,svg,script,style')&&x.getClientRects().length).map(x=>{const r=x.getBoundingClientRect();return [x.tagName,x.id||String(x.className).replace(/ ?\bon\b/,''),r.x,r.y,r.width,r.height].join()}).join('\n'));
 let clock=1000;const speak=text=>{const from=clock,words=text.match(/\S+\s*/g);clock+=words.length*200+3000;return page.evaluate(x=>x.forEach(e=>__say(e)),voice==='realtime'?[{type:'input_audio_buffer.speech_started'}]
  :words.map((w,n)=>voice==='codex'?{type:'input_transcript.added',start_ms:from+n*200,end_ms:from+n*200+200,item:{type:'x',text:w}}:{type:'session.input_transcript.delta',delta:w,start_ms:from+n*200,end_ms:from+n*200+200}))};
 const hand=()=>page.evaluate(w=>__say({type:w==='codex'?'delegation.created':'session.delegation.created',item:{type:'delegation'}}),voice);
 const calls=(name,args={})=>page.evaluate(([w,name,a])=>{const item={type:'function_call',name,call_id:'c',arguments:JSON.stringify(a)};__say(w==='gpt'?{type:'response.event',event:{type:'response.output_item.done',item}}:{...item,type:'response.function_call_arguments.done'})},[voice,name,args]);
 const start=async()=>{await page.goto('about:blank');await page.goto(base+(main?'#chat':'#chat='+ID));const q=main?'#main-chat [data-talk-main]':'#suggestions [data-talk]';await page.waitForSelector(q+':not([hidden])');await (phone?page.tap(q):page.click(q));
  await page.waitForFunction(()=>document.querySelector('.talk-live strong')?.textContent==='Live');await page.waitForSelector(main?'#main-chat .talk-step.big':'.chat-compose .talk-step',{state:'attached'});
  await page.evaluate(()=>document.fonts.ready);await page.waitForFunction(()=>document.getAnimations().every(a=>!(a instanceof CSSTransition)||!a.effect.target.classList.contains('chat-box')));if(main)await page.waitForFunction(()=>document.querySelector('.mood-talk canvas')?.dataset.now);await page.evaluate(()=>{talk.liveAt=0;talkStepPaint()})};
 await start();const readied=await page.evaluate(()=>{const now=()=>talkSays(talk,false)?.title,was={...talk},say=x=>{Object.assign(talk,x);const r=now()||'';Object.assign(talk,{liveAt:was.liveAt,words:was.words,recent:was.recent});return r};
  return [say({liveAt:Date.now()}),say({liveAt:Date.now()-1600}),say({liveAt:Date.now(),words:true}),say({liveAt:Date.now(),recent:['Owner: hi']}),say({liveAt:0})]});assert.deepEqual(readied,['You can talk now','','','',''],at+': once connected, for a moment, until anyone speaks');
 await gone('after it said that they can talk');
 // Another to-do's run stays on its own card, also one this talk started, unless it is what they talk about now; and nothing of the one before is left
 if(main)assert.deepEqual(await page.evaluate(id=>{const s=state.suggestions[0],was=s.preparation_status;s.preparation_status='running';talkLog.push({role:'assistant',text:'',made:id});talk.sid=null;const r=[moodRun()];talk.sid=id;r.push(moodRun()?.id);talk.off=true;r.push(moodRun(),talkSays(talk,true));talk.off=false;s.preparation_status=was;talk.sid=null;talkLog.pop();return r},ID),[null,ID,null,null],at+': the pill is about this conversation');
 const still=await places(),same=async why=>{const now=await places();assert.ok(now===still,`${at}: the page moved ${why}: `+now.split('\n').filter((x,i)=>x!==still.split('\n')[i]).slice(0,3).join(' | '))};
 const pose=look=>main?page.waitForFunction(x=>document.querySelector('.mood-talk canvas').dataset.now.startsWith(x),'work-'+look,{timeout:6000}):0;

 if(voice==='codex'){const quiet=alive;
  // the same lines typed Chat has, from the Machine
  await speak('Do we have other recordings?');await hand();await shows('Thinking…');step={title:'Searching your messages for recordings',look:'read'};await shows(step.title,4000);await pose('read');
  await shot('read');step={title:'Writing the draft',look:'type'};await shows(step.title,4000);await pose('type');await shot('type');
  step={title:'Nachrichten und angehängte Aufzeichnungen der letzten Wochen werden durchsucht',look:'think'};await shows(step.title,4000);await pose('think');await shot('think-long');
  assert.ok(await page.evaluate(()=>document.querySelector('.ts-band span:last-child').getAnimations().length>0),at+': a long one goes through the pill');
  // a mute changes nothing about the work, and the answer ends it
  await page.evaluate(()=>talkMute(talk,true));await page.evaluate(()=>talkMute(talk,false));answer({say:'Two recordings.'});await gone('after the answer');step=null;
  await page.waitForFunction(()=>!talk.turnsLeft);const looked=alive;await page.waitForFunction(()=>new Promise(ok=>setTimeout(()=>ok(true),1500)));assert.ok(alive-looked<=1&&quiet<=1,`${at}: it looks only while an answer is awaited (${alive-looked}, ${quiet})`);
  // over it, and then the next step
  await speak('And from June?');await hand();await shows('Thinking…');step={title:'Reading the messages',look:'read'};await shows(step.title,4000);await speak('No wait, from May.');await gone('when they talk over it');
  step={title:'Reading 4 messages',look:'read'};await shows(step.title,4000);answer({});await gone('after an empty answer')}
 else{const gpt=voice==='gpt';
  if(gpt){await speak('Did Mila write about the offsite?');await hand();await shows('Thinking…')}
  // the tools the page runs for the voice; a name only when they said it
  await calls('calendar');await shows('Reading your calendar',4000);if(SHOTS)await page.waitForFunction(()=>document.querySelectorAll('.ts-band span').length===1);await shot('calendar');tool({output:{}});await shows('Going through the results',4000);
  if(gpt){await calls('search',{kind:'message',person:'Mila'});await shows('Looking up Mila in your messages',4000);tool({output:{}});await shows('Going through the results',4000);
   await calls('search',{words:'Theo'});await shows('Looking up people and projects',4000);tool({output:{}});await shows('Going through the results',4000)}
  await page.evaluate(w=>{if(w==='gpt')for(const type of ['response.created','response.completed'])__say({type:'response.event',event:{type}});else __say({type:'output_audio_buffer.started'})},voice);await gone('at the answer');
  if(!gpt)await page.evaluate(()=>__say({type:'output_audio_buffer.stopped'}));
  if(!gpt){await calls('calendar');await shows('Reading your calendar',4000);tool({output:{}});await shows('Going through the results',4000);await page.evaluate(()=>__say({type:'response.done',response:{id:'r',output:[]}}));await gone('after an answer without words')}
  await calls('calendar');await shows('Reading your calendar',4000);await speak('No wait, never mind that.');await gone('when they talk over it');tool({output:{}});await shows('Going through the results',4000);
  if(gpt){await page.evaluate(()=>__say({type:'error',error:{code:'server_error'}}));await gone('after an error')}}
 // The words in between are theirs in Chat's thread, so only the room around the robot is held to its place there
 if(main){const room=()=>page.evaluate(()=>['.mood-talk','.mood-robot','.talk','.talk-step','.chat-compose','.talk-keys','.chat-box','#mc-log'].map(q=>{const r=document.querySelector('#main-chat '+q).getBoundingClientRect();return [q,r.x,r.y,r.width,r.height].join()}).join('\n'));
  const was=await room();for(const s of [{title:'Checking your to-dos',look:'read'},{title:'Nachrichten und angehängte Aufzeichnungen der letzten Wochen werden durchsucht',look:'type'},null]){await page.evaluate(s=>talkStep(talk,s||''),s);assert.equal(await room(),was,at+': the page moved')}
  await start();const before=await places(),stays=async why=>{const now=(await places()).split('\n'),was=before.split('\n');assert.equal(now.filter((x,i)=>x!==was[i]).slice(0,3).join(' | '),'',`${at}: the page moved ${why}`)};await page.evaluate(()=>talkStep(talk,{title:'Nachrichten und angehängte Aufzeichnungen der letzten Wochen werden durchsucht',look:'read'}));await stays('as it came');
  await page.evaluate(()=>talkStep(talk,''));await stays('as it went')}
 else if(voice==='realtime')await same('in all of that');
 // Never an empty pill: the first step is whole at once, and it goes with its words in it
 assert.deepEqual(await page.evaluate(()=>{const pill=()=>[document.querySelector('.talk-step').classList.contains('on'),document.querySelector('.ts-band').textContent,document.querySelector('.ts-band').lastChild.getAnimations().length];talkStep(talk,'');talkStep(talk,'calendar');const came=pill();talkStep(talk,'');return [came,pill()]}),
  [[true,'Reading your calendar',0],[false,'Reading your calendar',0]],at+': an empty pill');
 // A step stays long enough to read: what goes by faster is left out, and the newest comes after it
 await page.evaluate(()=>{talkStep(talk,'calendar');talkStep(talk,{title:'Too quick to read',look:'read'});talkStep(talk,{title:'The newest step',look:'read'})});await shows('Reading your calendar',100);
 assert.ok(await page.evaluate(()=>!document.querySelector('.ts-band').textContent.includes('Too quick')));await shows('The newest step',2500);
 // One row: the box, mute and close as high as it is, on one line and in reach; with words in it Send comes inside and the two stay where they are
 {const row=()=>page.evaluate(()=>{const c=[...document.querySelectorAll('.chat-compose')].find(x=>x.getClientRects().length),r=q=>{const b=c.querySelector(q).getBoundingClientRect();return [b.x,b.y,b.width,b.height].map(Math.round)};return {box:r('.chat-box'),mute:r('[data-talk-mute]'),end:r('[data-talk-end]'),wide:innerWidth,over:document.documentElement.scrollWidth>innerWidth}}),a=await row();
  assert.ok(a.mute[1]===a.box[1]&&a.mute[3]===a.box[3]&&a.end[1]===a.box[1]&&a.box[0]+a.box[2]<a.mute[0]&&a.mute[0]+a.mute[2]<a.end[0]&&a.end[0]+a.end[2]<=a.wide&&!a.over,at+JSON.stringify(a));
  const q=main?'#mc-input':'#chat-input';await page.fill(q,'Hi');const b=await row();assert.deepEqual([b.mute,b.end,b.box],[a.mute,a.end,a.box],at+': typing moved the row');assert.ok(await page.isVisible(main?'[data-mc-send]':'[data-chat-send]'));await page.fill(q,'');
  await page.evaluate(()=>{talk.sent={items:[{suggestion_id:'d0d0d0d0d0d0d0d0',kind:'email',to:'Dana'}],until:Date.now()+9e3};talkPaint()});assert.deepEqual(await row(),a,at+': Undo moved the row');assert.ok(await page.isVisible('[data-talk-undo]'));assert.ok(!await page.locator('.talk-step.on').count());await page.evaluate(()=>{talk.sent=null;talkStep(talk,'');talkPaint()})}
 // An error on the line, and End: no pill at all
 await page.evaluate(()=>{talkStep(talk,'calendar');talkFail(talk,'It stopped.')});assert.equal(await page.locator('.talk-step').count(),0,at+': still there after an error');
 await start();await page.evaluate(()=>talkStep(talk,'calendar'));await shows('Reading your calendar');await page.evaluate(()=>talkEnd());await page.waitForFunction(()=>!document.querySelector('.talk-step'),null,{timeout:500}).catch(()=>assert.fail(at+': still there after End'));
 await context.close()}
 // Reduced motion: one line at a time, cut with an ellipsis, nothing slides
 {way='codex';const context=await browser.newContext({viewport:{width:390,height:844},reducedMotion:'reduce',locale:'en-US',serviceWorkers:'block'});await context.addInitScript(FAKE);const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'#chat');await page.waitForSelector('#main-chat [data-talk-main]:not([hidden])');await page.click('#main-chat [data-talk-main]');await page.waitForSelector('#main-chat .talk-step',{state:'attached'});await page.waitForFunction(()=>talk?.state==='live');
 const found=await page.evaluate(()=>{talk.liveAt=0;talkStep(talk,'calendar');ts.at=0;talkStep(talk,{title:'A step that is a good deal longer than the pill it has to fit in, so it is cut',look:'read'});const all=[...document.querySelectorAll('.ts-band span')];return [all.length,all[0].getAnimations().length,getComputedStyle(all[0]).textOverflow,all[0].scrollWidth>all[0].clientWidth]});
 assert.deepEqual(found,[1,0,'ellipsis',true]);if(SHOTS)await screenshot(page,`${SHOTS}/still-390.png`);await context.close()}
 assert.deepEqual(errors,[]);console.log('ok talk step')}finally{await browser.close();server.close()}
