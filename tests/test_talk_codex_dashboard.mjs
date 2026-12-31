import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Chat's voice through the Codex program (dashboard/todos-chat-talk-codex.js): the steps before the first call, each with one button; Chat's answers
// given to the voice through the Machine and never over the page's own channel; a yes judged once; Stop; and why it can't go on. The events are the ones a
// real call sent (Codex 0.180.0). The Machine is a stand-in; test_codex_voice.py has its side. Made-up data. SHOT_DIR=<folder> saves pictures.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),SHOTS=process.env.SHOT_DIR;
const action={kind:'email',label:'Send email',to:['dana@example.com'],to_name:'Dana Reed',from:'pat@acme.example',account_id:'work',subject:'Offsite',body:'Hi Dana,\n\nThursday works.',revision:'r1'};
const card={id:ID,title:'Reply to Dana about the offsite',body:'She asks for a day.',status:'prepared',preparation_status:'ok',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],next_action:action,next_actions:[action]};
const QUESTION='Send this reply to Dana by email?',READOUT=['Read its text exactly: <say>Hi Dana, Thursday works.</say>',`Ask this: <say>${QUESTION}</say>`],UP='Your ChatGPT plan has nothing left for talking right now. Try again later. Typing keeps working.';
let calls,setup,turns,answers,refuse,ended,talks;
const did={main_chat_view:()=>({lines:[],older:false,todos:{},thinking:false,working:null,mark:'m'}),talk_status:()=>({ready:true,plan:true,in_chat:true}),
 talk_start:()=>({id:'feedfeedfeed000'+(++talks),gpt:true,codex:true,voice:'cedar',per_use:false,limit:1800,warn:1740,main:true,languages:['en'],notes:{say:'Tell them: {}',failed:'Say it went wrong.',done:'About "{title}": {answer}'}}),
 talk_offer:()=>refuse?{fallback:true,why:UP}:{sdp:'v=0\r\nanswer\r\n'},
 talk_codex:a=>{if(a.do==='get')setup=[{step:'getting',percent:40},{step:'sign_in',url:'https://auth.example/device',code:'ABCD-EFGH'},{step:'ready'}];return setup.length>1?setup.shift():setup[0]},
 talk_turn:()=>turns.shift()||{},talk_send:()=>answers.shift()||{status:'not_asked'},talk_heard:()=>({ok:true}),talk_say:()=>({ok:true}),talk_focus:()=>({ok:true}),talk_alive:()=>({}),
 talk_ask_send:()=>({question:QUESTION,revision:'r1',readout:READOUT}),talk_undo:()=>({status:'cancelled'}),talk_end:a=>({ok:true,...(a.closed&&ended?{why:ended}:{})}),
 card_chat:()=>({session:false,status:'done',active:false,cursor:'k',items:[]})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:true,robot_at_work:true,robot_moods:true,first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}'),a=r.args||{};calls.push([r.action,a]);
  if(r.action==='talk_start'&&setup.length){if(setup[0].step!=='ready'){res.statusCode=400;res.end(JSON.stringify({error:'Talking uses your ChatGPT plan.',field:'talk_codex'}));return}setup=[]}
  res.end(JSON.stringify(did[r.action]?.(a)||{ok:true}));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const FAKE=()=>{if(!navigator.mediaDevices)return;navigator.mediaDevices.getUserMedia=async()=>{const ac=new AudioContext(),dest=ac.createMediaStreamDestination();return dest.stream};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';this.iceGatheringState='complete'}addTrack(){}async getStats(){return new Map()}
  createDataChannel(){return this.dc=window.__dc={readyState:'connecting',sent:[],send(x){this.sent.push(JSON.parse(x))},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.();this.dc.onmessage({data:'{"type":"session.started"}'})},30)}close(){this.connectionState='closed'}};
 window.__say=e=>window.__dc.onmessage({data:JSON.stringify(e)})};
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],of=name=>calls.filter(c=>c[0]===name).map(c=>c[1]);
const until=async(f,ms=9000)=>{for(const end=Date.now()+ms;Date.now()<end&&!await f();)await new Promise(ok=>setTimeout(ok,40));assert.ok(await f(),String(f))};
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
try{for(const [width,scheme] of [[1440,'light'],[390,'dark'],...(SHOTS?[[1440,'dark'],[390,'light']]:[])]){calls=[];setup=[{step:'get',mb:96}];turns=[];answers=[];refuse=false;ended='';talks=0;const phone=width<600;
 const context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',colorScheme:scheme});await context.addInitScript(FAKE);
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const press=q=>phone?page.tap(q):page.click(q),bar='#main-chat .talk-err',TALK='#main-chat [data-talk-main]';
 const shot=async name=>{if(SHOTS)await screenshot(page,`${SHOTS}/${name}-${width}-${scheme}.png`)},says=x=>page.waitForFunction(([q,x])=>document.querySelector(q)?.textContent.includes(x),[bar,x]);
 const live=()=>page.waitForFunction(()=>document.querySelector('#main-chat .chat-compose .talk-live strong')?.textContent==='Live');
 let clock=1000;const speak=async(role,text)=>{const from=clock,words=text.match(/\S+\s*/g);clock+=words.length*200+300;
  await page.evaluate(x=>x.forEach(e=>__say(e)),words.map((w,n)=>({type:(role==='user'?'input':'output')+'_transcript.added',start_ms:from+n*200,end_ms:from+n*200+200,item:{type:'x',text:w}})))};
 const hand=text=>page.evaluate(text=>__say({type:'delegation.created',item:{type:'delegation',handoff_id:'h',content:[{type:'input_text',text}]}}),text);
 const told=()=>of('talk_say').map(a=>a.text);
 await page.goto(base+'#chat');await page.waitForSelector(TALK+':not([hidden])');

 // What is missing, one step at a time and one main button each
 await press(TALK);await says('It’s a 96 MB download.');assert.equal(await page.locator(bar+' .primary').count(),1);await shot('codex-1-get');
 await press('[data-codex="get"]');await says('Downloading Codex… 40%');assert.equal(await page.locator(bar+' .primary').count(),0);
 await says('ABCD-EFGH');assert.deepEqual([await page.locator(bar+' .primary').count(),await page.getAttribute(bar+' a.primary','href')],[1,'https://auth.example/device']);await shot('codex-2-sign-in');
 await says('You’re signed in.');await shot('codex-3-ready');assert.equal(of('talk_codex').every(a=>a.here===true),true);
 await press('[data-codex="talk"]');await live();assert.equal(of('talk_start').every(a=>!a.old),true);

 // Chat answers what was said, through the Machine
 turns=[{say:'She asks for a day.',sid:ID}];await speak('user','What does Dana want?');await hand('What does Dana want?');
 await until(()=>told().length===1);assert.match(told()[0],/She asks for a day\./);assert.deepEqual(of('talk_focus').map(a=>a.suggestion_id),[ID]);
 await hand('What does Dana want?');await page.waitForFunction(()=>!talk.turnsLeft);assert.equal(of('talk_turn').length,1,'the same words twice are one question');
 await speak('assistant','She asks for a day.');

 // A draft: read, asked, and one yes counts once
 turns=[{readout:READOUT,question:QUESTION,revision:'r1',args:{},sid:ID}];await speak('user','Send it.');await hand('Send it.');
 await until(()=>told().includes(READOUT[0]));assert.ok(!told().includes(READOUT[1]),'the question waits until it was read');
 await speak('assistant','Hi Dana, Thursday works.');await until(()=>told().includes(READOUT[1]));await speak('assistant',QUESTION);
 // read in other words: not sent, and read again
 answers=[{status:'not_read',say:'Not read.'}];await speak('user','Yes, send it.');await hand('Yes, send it.');await until(()=>of('talk_ask_send').length===1);assert.equal(of('talk_ask_send')[0].read,true);
 await until(()=>told().filter(x=>x===READOUT[0]).length===2);await hand('Yes, send it.');await speak('assistant','Hi Dana, Thursday works.');await until(()=>told().filter(x=>x===READOUT[1]).length===2);await speak('assistant',QUESTION);
 answers=[{status:'queued',approval_id:'voice:1',undo_seconds:10,say:'Approved.',tell:'Say it goes out.',told:'Told.'}];await speak('user','Yes.');await hand('Yes.');await until(()=>told().includes('Say it goes out.'));
 await hand('Yes.');await page.waitForFunction(()=>!talk.turnsLeft);assert.equal(of('talk_send').length,2);assert.equal(of('talk_turn').length,2,'a yes is no message to Chat');
 // Stop in time
 turns=[{call:'undo_send'}];await speak('user','Wait, stop.');await hand('Wait, stop.');await until(()=>of('talk_undo').length===1);assert.equal(of('talk_turn').at(-1).waits,true);assert.equal(of('talk_undo')[0].approval_id,'voice:1');

 // Typed goes to Chat too, and is said
 turns=[{say:'Nothing from Lee.'}];await page.fill('#mc-input','and Lee?');await press('[data-mc-send]');await until(()=>told().some(x=>x.includes('Nothing from Lee.')));
 assert.deepEqual(await page.evaluate(()=>__dc.sent),[],'nothing goes over the page’s own channel');

 // It ends on their side: why, and no other voice by itself
 ended=UP;await page.evaluate(()=>{__dc.readyState='closed';__dc.onclose()});await says('nothing left for talking');await shot('codex-4-used-up');await press('[data-talk-close]');
 refuse=true;await press(TALK);await says('nothing left for talking');assert.equal(of('talk_start').some(a=>a.old),false);assert.equal(await page.isVisible('#mc-input'),true);
 await context.close()}
 assert.deepEqual(errors,[]);console.log('talk codex dashboard ok')
}finally{await browser.close();server.close()}
