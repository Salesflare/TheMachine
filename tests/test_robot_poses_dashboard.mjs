import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot's short poses in a live talk (moodPose, dashboard/todos-moods.js; robot_moods): thumbs up when the owner's yes was taken and the step still waits,
// a wrench while a to-do they asked for does something (never while it looks something up or thinks, or once the talk is about another one), a check when what they asked for is finished. Each comes from what happened, ends by itself, and never shows for
// what failed, was stopped or was canceled; listening and speaking go before it, and nothing else on the page moves. Made-up data. SHOT_DIR=<folder> saves pictures.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),SHOTS=process.env.SHOT_DIR;
const step={kind:'email',label:'Send email',to:['dana@example.com'],to_name:'Dana Reed',from:'pat@acme.example',account_id:'work',subject:'Offsite',body:'Hi Dana,\n\nThursday works.',revision:'r1'};
const fresh=()=>({id:ID,title:'Book the room for the offsite',body:'Twelve people, on Thursday.',status:'pending',preparation_status:'',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],next_actions:[]});
const LINES=[['owner','Is the room for the offsite booked?'],['machine','Not yet. There is a to-do for it: twelve people, on Thursday.'],['owner','Go ahead and book it.']].map(([who,text],i)=>({id:i+1,ident:'line-'+i,at:new Date(Date.now()-6e4+i*9000).toISOString(),who,via:'voice',text}));
let flag,codex,card,asked,steps,refuse,answer,sent,undone,turn;
const reset=()=>{flag=true;codex=false;card=fresh();asked=[];steps=[];refuse=false;answer={status:'queued',sent:[{suggestion_id:ID,approval_id:'voice:1',to:'Dana',kind:'email'}],undo_ms:3000};sent={state:'sending'};undone=0;turn={}};
const did={main_chat_view:()=>({lines:LINES,older:false,todos:{},thinking:false,working:null,mark:'m'}),talk_status:()=>({ready:true}),
 talk_start:()=>({id:'feedfeedfeed0001',gpt:codex,codex,voice:'cedar',per_use:false,limit:1800,warn:1740,tools:[],main:true,languages:['en'],notes:{say:'Tell them: {}'},instructions:'x'}),talk_offer:()=>({sdp:'v=0\r\nanswer\r\n'}),
 talk_ask_send:()=>({question:'Send this to Dana?',revision:'r1'}),talk_send:()=>answer,talk_undo:()=>{undone++;return {ok:true}},talk_tool:a=>({output:a.name==='send_status'?sent:{}}),talk_turn:()=>turn,
 decide:()=>{if(refuse)throw Error('That can’t start now.');return {ok:true}},card_new:()=>({id:'e1'.repeat(8)}),card_chat:()=>({session:false,status:'done',active:true,cursor:'k',items:[]})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:true,robot_at_work:true,...(flag?{robot_moods:true}:{}),first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/progress'){res.end(JSON.stringify({status:'running',steps}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');try{res.end(JSON.stringify(await did[r.action]?.(r.args||{})||{ok:true}))}catch(e){res.statusCode=400;res.end(JSON.stringify({error:e.message}))}return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){asked.push(url.pathname);try{const f=await readFile(brandFile(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const FAKE=()=>{if(!navigator.mediaDevices)return;navigator.mediaDevices.getUserMedia=async()=>new AudioContext().createMediaStreamDestination().stream;
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';this.iceGatheringState='complete'}addTrack(){}async getStats(){return new Map()}
  createDataChannel(){return this.dc=window.__dc={readyState:'connecting',send(){},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.();this.dc.onmessage({data:'{"type":"session.started"}'})},30)}close(){this.connectionState='closed'}};
 window.__say=e=>window.__dc.onmessage({data:JSON.stringify(e)})};
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],POSE={on:'mood-did0',done:'mood-did1',yes:'mood-did2'};
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
const talkIn=async(more={},set=()=>{})=>{reset();set();const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:SHOTS?3:1,locale:'en-US',serviceWorkers:'block',colorScheme:'light',...more});
 await context.addInitScript(FAKE);const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'#chat');const q='#main-chat [data-talk-main]';await page.waitForSelector(q+':not([hidden])');
 assert.ok(!asked.some(x=>x.includes('mood-did')),'its pictures only once Talk opens');
 await page.tap(q);await page.waitForFunction(()=>talk?.state==='live');
 if(flag){await page.waitForFunction(()=>document.querySelector('.mood-robot')?.dataset.mood==='calm'&&moodPics['mood-did']?.in);
  await page.waitForFunction(()=>document.getAnimations().every(a=>!(a instanceof CSSTransition)||!a.effect.target.classList.contains('chat-box')));
  // How often he looked at what to show (moodWant), and the page at him (moodLook, every half second)
  await page.evaluate(()=>{window.__looks=[0,0];['moodWant','moodLook'].forEach((n,i)=>{const was=window[n];window[n]=(...a)=>{__looks[i]++;return was(...a)}})});
  // Every picture drawn, and when
  await page.evaluate(()=>{window.__seen=[];const c=document.querySelector('.mood-robot');new MutationObserver(()=>__seen.push([c.dataset.now,performance.now()])).observe(c,{attributes:true,attributeFilter:['data-now']})})}
 const t={page,context,seen:()=>page.evaluate(()=>__seen.map(x=>x[0])),clear:()=>page.evaluate(()=>{__seen.length=0}),
  say:type=>page.evaluate(type=>__say({type}),type),
  calls:(name,args={})=>page.evaluate(([name,a])=>__say({type:'response.function_call_arguments.done',name,call_id:'c',arguments:JSON.stringify(a)}),[name,args]),
  // Do it, and the voice has said that it is on it
  doIt:async()=>{await t.calls('do_it',{id:ID});await page.waitForFunction(()=>talk.begun?.size===1);await page.evaluate(()=>talkStep(talk,''))},
  // the to-do as the Machine has it now
  todo:async x=>{Object.assign(card,x);await page.evaluate(()=>refresh())},
  shows:(x,ms=6000)=>page.waitForFunction(x=>document.querySelector('.mood-robot').dataset.now===x,POSE[x]||x,{timeout:ms}).catch(async()=>assert.fail(`no ${x}: ${await t.seen()}`)),
  over:x=>page.waitForFunction(x=>document.querySelector('.mood-robot').dataset.now!==x,POSE[x],{timeout:6000}).catch(()=>assert.fail(`${x} stays`)),
  settled:()=>page.waitForFunction(()=>{talkStep(talk,'');return document.querySelector('.mood-robot').dataset.mood==='calm'},null,{timeout:8000,polling:100}),
  // how long a pose was on the screen, in ms
  long:x=>page.evaluate(x=>{const i=__seen.findIndex(s=>s[0]===x);return __seen[i+1][1]-__seen[i][1]},POSE[x]),
  // he had every chance to show something else
  looked:async()=>{await page.evaluate(()=>{__looks.fill(0)});await page.waitForFunction(()=>__looks[0]>3&&__looks[1]>5)},
  never:async(why,...poses)=>{await t.looked();const seen=await t.seen();for(const x of poses)assert.ok(!seen.includes(POSE[x]),`${why}: ${x} showed (${seen})`)},
  // the question is open, and he shows it
  ask:async()=>{await t.calls('ask_to_send',{});await page.waitForFunction(()=>!!talk.asked);await t.shows('mood-needs0');await t.clear()},
  shot:async name=>{if(SHOTS)await screenshot(page,`${SHOTS}/${name}.png`)}};
 return t};
const RUNS={status:'accepted',preparation_status:'running',preparation_started_at:new Date().toISOString()},DONE={status:'prepared',preparation_status:'done',outcome:JSON.stringify({state:'done'})};
const focus=t=>t.page.evaluate(id=>{talk.sid=id},ID);
try{
 // A Do it asked for in the talk: the wrench once it really runs, then its own work, and the check when its run says it is finished
 for(const colorScheme of SHOTS?['light','dark']:['light']){const t=await talkIn({colorScheme}),{page}=t;await focus(t);
  const places=()=>page.evaluate(()=>['.mood-talk','.mood-robot','.talk','.talk-step','.chat-compose','.talk-keys','.chat-box','#mc-log'].map(q=>{const r=document.querySelector('#main-chat '+q).getBoundingClientRect();return [q,r.x,r.y,r.width,r.height].join()}).join('\n')),
   words=()=>page.evaluate(()=>document.querySelector('#main-chat').innerText.replace(/\s+/g,' ')),was=await places();
  await t.calls('do_it',{id:ID});await page.waitForFunction(()=>talk.begun?.size);assert.ok(!(await t.seen()).includes(POSE.on),'asked for, but nothing runs yet');
  await t.todo(RUNS);await page.evaluate(()=>talkStep(talk,''));await t.shows('on');assert.equal(await places(),was,'on it moves nothing');
  // He and the pill say the same: a look-up, something it does, thinking; and an answer to them goes first
  const says=async(title,look,does,pose)=>{steps=[{title,look,...(does?{does:true}:{})}];await page.waitForFunction(title=>document.querySelector('.talk-step.on .ts-band')?.lastChild.textContent===title,title,{timeout:9000});await page.waitForFunction(p=>document.querySelector('.mood-robot').dataset.now.startsWith(p),pose,{timeout:5000});assert.equal(await places(),was,title+' moves nothing')};
  await says('Reading the messages','read',false,'work-read');await t.shot('reading-'+colorScheme);await says('Thinking','think',false,'work-think');await says('Working on the page','type',true,'mood-did0');const since=await page.evaluate(()=>Date.now());await page.waitForFunction(since=>Date.now()-since>3200,since);
  assert.equal(await page.evaluate(()=>document.querySelector('.mood-robot').dataset.now),POSE.on,'for as long as it does it');await t.shot('on-it-'+colorScheme);
  await page.evaluate(()=>talkStep(talk,{title:'Thinking…',look:'think'}));await page.waitForFunction(()=>document.querySelector('.ts-band').lastChild.textContent==='Thinking…'&&document.querySelector('.mood-robot').dataset.now.startsWith('work-think'));await t.shot('thinking-'+colorScheme);
  assert.ok(await page.evaluate(()=>document.querySelector('.mood-robot').dataset.now.startsWith('work-think')));await page.evaluate(()=>talkStep(talk,''));await t.shows('on');
  await t.clear();await t.todo(DONE);await page.evaluate(()=>talkStep(talk,''));await t.shows('done');assert.equal(await places(),was,'done moves nothing');const said=await words();await t.shot('done-'+colorScheme);
  if(SHOTS){await page.evaluate(async()=>{await lazyPart('whatsnew');const d=document.createElement('div');d.id='art';d.className='wn-art';d.style.cssText='position:fixed;inset:0;z-index:99;background:var(--surface);display:grid;place-items:center';document.body.append(d);setHTML(d,html`<div id="whats-new"><div class="wn-arts"><div class="wn-art on" style="width:352px"><svg viewBox="0 0 440 180">${raw(WN_ART.moods())}</svg></div></div></div>`)});await t.shot('art-'+colorScheme);await page.evaluate(()=>document.querySelector('#art').remove())}
  await t.over('done');const done=await t.long('done');assert.ok(done>=1700&&done<3500,`done for ${done} ms`);await t.settled();assert.equal(await words(),said,'no words of its own');
  await t.looked();assert.equal((await t.seen()).filter(x=>x===POSE.done).length,1);await t.context.close()}

 // A run that ends any other way is never finished: an error, a stop, a question, a draft that waits, only an answer, closed meanwhile, or gone
 {const t=await talkIn();await focus(t);const ends={error:{status:'accepted',preparation_status:'blocked',preparation_error:'no_result',preparation_reason:'The page didn’t load.'},stopped:{status:'accepted',preparation_status:'blocked',preparation_error:'stopped'},
   canceled:{status:'pending',preparation_status:'cancelled',outcome:JSON.stringify({state:'done'})},asks:{status:'prepared',preparation_status:'done',outcome:JSON.stringify({state:'needs_you',needs:'Which room?'})},draft:{...DONE,next_actions:[step]},
   answered:{...DONE,outcome:JSON.stringify({state:'answered'})},closed:{...DONE,status:'rejected'}};
  for(const [why,x] of Object.entries(ends)){card=fresh();await t.todo({});await t.doIt();await t.todo(RUNS);await t.shows('on');await t.clear();
   await t.todo(x);await t.page.waitForFunction(()=>!talk.begun.size);await t.never(why,'done','on')}
  // It couldn't start
  card=fresh();await t.todo({});refuse=true;await t.page.evaluate(()=>{talk.pose=null});await t.clear();await t.calls('do_it',{id:ID});await t.never('refused','on','done','yes');
  // Nor marked done when that was refused
  await t.calls('todo_action',{id:ID,action:'mark_done'});await t.never('not marked','done');refuse=false;
  // One that ran already wasn't started by this
  await t.todo(RUNS);await t.clear();await t.calls('do_it',{id:ID});await t.never('ran already','on');
  // The talk goes on about another to-do: its run is no longer here, until they talk about it again
  card=fresh();steps=[{title:'Working on the page',look:'type',does:true}];await t.todo({});await t.doIt();await t.todo(RUNS);await t.shows('on');
  await t.page.evaluate(()=>{talk.sid='e1'.repeat(8)});await t.over('on');await t.page.waitForFunction(()=>!document.querySelector('.talk-step.on'));await t.clear();await t.never('not by itself','on');await t.page.evaluate(id=>{talk.sid=id},ID);await t.shows('on');await t.todo(DONE);await t.shows('done');await t.context.close()}

 // Something that is finished at once; and taken back, no check
 {const t=await talkIn();await focus(t);await t.calls('todo_action',{id:ID,action:'rename',title:'Book the big room'});await t.shows('done');await t.over('done');await t.settled();
  await t.clear();await t.calls('undo_last_action');await t.never('undone','done');
  // The owner speaks: he listens, and the check doesn't come back after it
  await t.calls('create_todo',{title:'Buy name tags'});await t.shows('done');await t.page.waitForFunction(()=>Date.now()-talk.pose?.at>1000);await t.say('input_audio_buffer.speech_started');await t.page.waitForFunction(()=>document.querySelector('.mood-robot').dataset.now.startsWith('mood-listen'));
  await t.clear();await t.say('input_audio_buffer.speech_stopped');await t.never('they spoke','done');
  // The voice speaks: that goes first, and the check is for after it
  await t.say('output_audio_buffer.started');await t.page.waitForFunction(()=>document.querySelector('.mood-robot').dataset.now.startsWith('mood-speak'));await t.clear();await t.page.evaluate(()=>moodDid(talk));await t.page.waitForFunction(()=>Date.now()-talk.pose?.at>1000);await t.looked();
  assert.ok((await t.seen()).every(x=>x.startsWith('mood-speak')),'the voice goes first');await t.say('output_audio_buffer.stopped');await t.shows('done');await t.over('done');
  // and not when it talked on for long
  await t.say('output_audio_buffer.started');await t.page.evaluate(()=>{moodDid(talk);talk.pose.by=Date.now()-1});await t.page.waitForFunction(()=>!talk.pose);await t.clear();await t.say('output_audio_buffer.stopped');await t.never('long ago','done');await t.context.close()}

 // A yes: thumbs up while the send still waits, then the check once it went out
 {const t=await talkIn();await focus(t);await t.ask();await t.calls('send_answer');await t.shows('yes');assert.ok(await t.page.evaluate(()=>Date.now()<talk.sent.until),'before it goes out');await t.shot('yes-light');
  await t.over('yes');const yes=await t.long('yes');assert.ok(yes>=1200&&yes<2900,`thumbs up for ${yes} ms`);await t.settled();await t.clear();await t.page.waitForFunction(()=>talk.sent.watching,null,{timeout:6000});await t.never('on its way','done','yes');
  sent={state:'sent',at:new Date().toISOString(),time:'10:00'};await t.shows('done');await t.over('done');
  // it didn't go out
  sent={state:'failed',why:'The mailbox said no.'};await t.page.evaluate(()=>{talk.pose=null});await t.ask();await t.calls('send_answer');await t.shows('yes');await t.clear();await t.page.waitForFunction(()=>talk.sent.results,null,{timeout:9000});await t.never('failed','done');
  // taken back in time: the thumb goes at once, and nothing is done
  sent={state:'sent'};answer.undo_ms=9000;await t.ask();await t.calls('send_answer');await t.shows('yes');await t.page.evaluate(()=>{talkUndoSend(talk)});await t.over('yes');assert.ok(await t.long('yes')<1400);await t.clear();await t.page.waitForFunction(()=>talk.sent.undone);assert.equal(undone,1);await t.never('canceled','yes','done');
  // no clear yes, and a yes of which a part couldn't go
  answer={status:'ask_again'};await t.ask();await t.calls('send_answer');await t.never('no clear yes','yes','done');
  answer={status:'queued',not_sent:1,sent:[{suggestion_id:ID,approval_id:'voice:2',kind:'email'}],undo_ms:500};await t.calls('send_answer');await t.page.waitForFunction(()=>talk.sent.results,null,{timeout:9000});await t.never('only a part','yes','done');await t.context.close()}

 // Chat's own voice: the Machine says what its turn came to
 {const t=await talkIn({},()=>{codex=true});let at=1000;const speak=async x=>{turn=x;at+=5000;await t.page.evaluate(at=>{__say({type:'input_transcript.added',start_ms:at,end_ms:at+400,item:{type:'x',text:'Do that one please.'}});__say({type:'delegation.created',item:{type:'delegation'}})},at);await t.page.waitForFunction(()=>talk.turnsLeft>0);await t.page.waitForFunction(()=>!talk.turnsLeft,null,{timeout:9000})};
  await speak({say:'I marked it done.',did:true});await t.shows('done');await t.over('done');await t.settled();await t.clear();
  await speak({say:'Nothing changed.'});await t.never('only an answer','done','on','yes');
  Object.assign(card,RUNS);await speak({say:'On it',sid:ID,follow:[ID]});await t.shows('on');await t.clear();await t.todo(DONE);await t.shows('done');await t.context.close()}

 // Reduced motion: one still, and it ends too
 {const t=await talkIn({reducedMotion:'reduce'});await t.calls('create_todo',{title:'Buy name tags'});await t.shows('done');await t.page.evaluate(()=>talkStep(talk,''));await t.over('done');
  assert.deepEqual((await t.seen()).filter(x=>!x.startsWith('work-')),[POSE.done,'mood-ways0'],'no pictures in between');await t.context.close()}

 // The flag is off: nothing of it is there or asked for
 {const t=await talkIn({},()=>{flag=false});await t.calls('create_todo',{title:'Buy name tags'});await t.page.waitForFunction(()=>talkLog.some(x=>x.made));await t.page.evaluate(()=>refresh().then(()=>refresh()));assert.equal(await t.page.locator('.mood-robot').count(),0);assert.deepEqual(asked.filter(x=>x.includes('mood-')),[]);await t.context.close()}
 assert.deepEqual(errors,[]);console.log('ok robot poses');
}finally{await browser.close();server.close()}
