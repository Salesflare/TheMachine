import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {waitForAction} from './page-calls.mjs';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The voice in Chat (main_chat): it starts from the message box, its words are lines of the thread as they are said and are there once, its bar and the
// robot stand above the box and never move while someone talks, what is typed meanwhile goes to the voice, and End leaves the thread. On GPT-Live and
// on the older voice. The server and the voice here are stand-ins; made-up data. SHOT_DIR=<folder> saves pictures.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),SHOTS=process.env.SHOT_DIR;
const action={kind:'email',label:'Send email',to:['dana@example.com'],to_name:'Dana Reed',from:'pat@acme.example',account_id:'work',subject:'Offsite',body:'Hi Dana,\n\nThursday works.',revision:'abcdef012345'};
const old=[...Array(30)].map((_,i)=>({id:i-40+10,ident:'old-'+i,at:new Date(Date.now()-864e5).toISOString(),who:i%2?'machine':'owner',via:'voice',text:i===27?'Dana, that one is about the offsite.':'Something from before, number '+i}));
let lines,gpt,ready,calls,n,talks,spent=false,slow=0,skew=0;const reset=()=>{lines=[];ready=true;calls=[];n=0;talks=0};reset();
const add=x=>{const l={id:++n,ident:'line-'+n,at:new Date(Date.now()+skew).toISOString(),via:'app',text:'',...x};lines.push(l);return l};
const card=()=>({id:ID,title:'Reply to Dana about the offsite',body:'She asks for a day.',status:'prepared',preparation_status:'ok',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],next_action:action,next_actions:[action]});
const heard=a=>{const ident=`talk-${a.id}-${a.turn!=null?a.role+'-'+a.turn:a.key}`,was=lines.find(l=>l.ident===ident);if(was)was.text+=' '+a.text;else add({ident,who:a.role==='assistant'?'machine':'owner',via:a.role==='typed'?'app':'voice',text:a.text,...(a.at?{at:a.at}:{})})};
const did={main_chat_view:a=>{if(a.until)return {lines:old,older:false,todos:{}};const out={lines,older:false,todos:{[ID]:{title:card().title,status:'prepared'}},thinking:false,working:null},mark=JSON.stringify(out);const now=new Date(Date.now()+skew).toISOString();return a.mark===mark?{same:true,mark,now}:{...out,mark,now}},
 main_chat_say:a=>{add({ident:a.id,who:'owner',text:a.text});return {ok:true}},talk_status:()=>({ready}),
 talk_start:()=>({id:'feedfeedfeed000'+(++talks),gpt,limit:1800,warn:1740,tools:[],main:true,languages:['en'],notes:{},instructions:'x'}),talk_offer:()=>spent?{fallback:true,why:'Talk’s minutes for this month are used up. There are new ones on the 1st. Until then you can use the microphone in a chat.'}:({sdp:'v=0\r\nanswer\r\n'}),
 talk_focus:a=>{add({who:'machine',via:'voice',cards:[a.suggestion_id]});return {ok:true}},talk_line:a=>{heard(a);return {ok:true}},talk_tool:()=>({output:{title:card().title,drafts:[]}}),
 card_chat:()=>({session:false,status:'done',active:false,cursor:'k',items:[{kind:'event',text:'Talked about it in Chat',mine:true,at:Date.now()-9e4,in_chat:-3}]}),
 decide:a=>{add({who:'event',via:'voice',text:'“Reply to Dana about the offsite” marked done',todo:ID,undo:true});return {ok:true}}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:ready,robot_at_work:true,robot_moods:true,first_name:'Pat',suggestions:[card()],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}'),a=r.args||{};calls.push([r.action,a]);if(spent&&r.action==='talk_start'&&a.old){res.statusCode=400;res.end('{"error":"No voice here."}');return}if(r.action==='talk_line'&&slow)await new Promise(ok=>setTimeout(ok,slow));res.end(JSON.stringify(did[r.action]?.(a)||{ok:true}));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const FAKE=()=>{if(!navigator.mediaDevices)return;navigator.mediaDevices.getUserMedia=async()=>{const ac=new AudioContext(),dest=ac.createMediaStreamDestination();return dest.stream};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';this.iceGatheringState='complete'}addTrack(){}async getStats(){return new Map()}
  createDataChannel(){return this.dc=window.__dc={readyState:'connecting',sent:[],send(x){this.sent.push(JSON.parse(x))},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.();window.__gpt&&this.dc.onmessage({data:'{"type":"session.started"}'})},30)}close(){this.connectionState='closed'}};
 window.__say=e=>window.__dc.onmessage({data:JSON.stringify(e)})};
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],of=name=>calls.filter(c=>c[0]===name).map(c=>c[1]);
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
try{for(const [width,live] of [[1440,true],[390,true],[390,false]]){reset();gpt=live;const phone=width<600;
 const context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',colorScheme:process.env.SHOT_SCHEME||(phone?'dark':'light')});
 await context.addInitScript(FAKE);await context.addInitScript(g=>{window.__gpt=g},live);const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const press=q=>phone?page.tap(q):page.click(q),box=q=>page.evaluate(q=>{const r=document.querySelector(q)?.getBoundingClientRect();return r&&[r.x,r.y,r.width,r.height].map(Math.round)},q);
 const shot=async name=>{if(SHOTS)await screenshot(page,`${SHOTS}/${name}-${width}${live?'':'-older'}.png`)},said=()=>page.$$eval('#mc-log .chat-msg',x=>x.map(e=>[e.classList.contains('you')?'you':'machine',e.querySelector('.bubble').textContent.trim()]));
 const words=(role,text,from,to)=>page.evaluate(([role,text,from,to])=>__say({type:`session.${role==='user'?'input':'output'}_transcript.delta`,delta:text,start_ms:from,end_ms:to}),[role,text,from,to]);
 add({who:'owner',text:'Anything from Dana?'});add({who:'machine',text:'She asks for a day for the offsite.',cards:[ID]});
 await page.goto(base+'#chat');await page.waitForSelector('#mc-log .chat-msg');await page.waitForSelector('#main-chat [data-talk-main]:not([hidden])');
 assert.equal(await page.isVisible('#side-talk'),false,'one row in the menu: Chat');assert.equal(await page.isVisible('[data-mc-send]'),false);
 await page.fill('#mc-input','x');assert.equal(await page.isVisible('#main-chat [data-talk-main]'),false);assert.equal(await page.isVisible('[data-mc-send]'),true);await page.fill('#mc-input','');
 // It starts in the thread that is there
 await press('#main-chat [data-talk-main]');await page.waitForFunction(()=>document.querySelector('#main-chat .chat-compose .talk-live strong')?.textContent==='Live');
 assert.equal(of('talk_start')[0].main,true);assert.equal(await page.evaluate(()=>location.hash),'#chat');assert.equal((await said()).length,2);
 await page.waitForSelector('#main-chat .mood-talk canvas');assert.equal(await page.isVisible('.mc-robot'),false,'one robot');assert.equal(await page.isVisible('#main-chat [data-mic]'),false);
 await page.waitForFunction(()=>document.getAnimations().every(a=>!(a instanceof CSSTransition)||!a.effect.target.classList.contains('chat-box')));const stands=[await box('#main-chat .mood-robot'),await box('#main-chat .talk'),await box('#main-chat .talk-keys'),await box('#main-chat .chat-box')];
 if(live){
  await words('user','What does Dana want ',1000,2400);await words('user','from me?',2400,3000);
  await page.waitForFunction(()=>[...document.querySelectorAll('#mc-log .chat-msg.you')].at(-1).textContent.includes('What does Dana want from me?'));
  await words('assistant','A day for the offsite. ',3400,5000);await words('assistant','Thursday is in your draft.',5000,6400);await shot('voice-speaking');
  await page.waitForFunction(()=>[...document.querySelectorAll('#mc-log .chat-msg.machine')].at(-1).textContent.includes('Thursday is in your draft.'));
  for(const role of ['user','assistant'])await waitForAction(calls,c=>c[0]==='talk_line'&&c[1].role===role);await page.evaluate(()=>mcPoll())}
 else{await page.evaluate(()=>{__say({type:'conversation.item.input_audio_transcription.completed',item_id:'i1',transcript:'What does Dana want from me?'});__say({type:'response.created',response:{id:'r1'}});
   __say({type:'response.output_audio_transcript.done',response_id:'r1',item_id:'i2',transcript:'A day for the offsite. Thursday is in your draft.'});__say({type:'response.done',response:{id:'r1',status:'completed'}})});
  await page.waitForFunction(()=>document.querySelectorAll('#mc-log .chat-msg').length===4)}
 const now=await said();assert.deepEqual(now.slice(2),[['you','What does Dana want from me?'],['machine','A day for the offsite. Thursday is in your draft.']],'each line once');
 assert.equal(lines.filter(l=>l.via==='voice').length,2);
 assert.deepEqual([await box('#main-chat .mood-robot'),await box('#main-chat .talk'),await box('#main-chat .talk-keys'),await box('#main-chat .chat-box')],stands,'nothing moved while they talked');
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth)<=0,true);
 // Typed meanwhile: it goes to the voice, once, and is a line
 await page.fill('#mc-input','and Lee?');await press('[data-mc-send]');await page.waitForFunction(()=>[...document.querySelectorAll('#mc-log .chat-msg.you')].at(-1).textContent.includes('and Lee?'));
 assert.equal(of('main_chat_say').length,0);await page.waitForFunction(()=>JSON.stringify(__dc.sent).includes('and Lee?'));assert.equal(await page.inputValue('#mc-input'),'');
 // Not while a yes is asked for: that is said aloud, or pressed
 await page.evaluate(()=>{talk.asked='abcdef012345';talk.askedAt=Date.now()});await page.fill('#mc-input','yes');await press('[data-mc-send]');await page.waitForFunction(()=>document.querySelector('#mc-log').textContent.includes('Say yes out loud'));assert.equal(await page.evaluate(()=>document.querySelector('#toast').textContent.includes('out loud')),false);
 if(phone){await page.evaluate(()=>document.body.classList.add('kb-open'));assert.equal(await page.isVisible('#main-chat .mood-talk'),false,'the keyboard is open: the thread gets the room');await shot('voice-keyboard');await page.evaluate(()=>document.body.classList.remove('kb-open'))}
 assert.equal(await page.inputValue('#mc-input'),'yes');assert.equal(of('talk_send').length,0);await page.waitForFunction(()=>document.querySelector('#main-chat .mood-robot').dataset.now==='mood-needs0');await shot('voice-needs');
 await page.fill('#mc-input','');await page.waitForFunction(()=>!document.querySelector('#mc-log').textContent.includes('Say yes out loud'));await page.evaluate(()=>{talk.asked=null});
 // The to-do it opens shows as the card, whose draft can be asked about; a deleted line doesn't come back
 await page.evaluate(id=>talkFocus(talk,id),ID);await page.waitForFunction(()=>talk.sid&&!!talkShown(talk));assert.equal(await page.locator('#mc-log .chat-result.current').count(),1);
 lines=lines.filter(l=>l.text!=='What does Dana want from me?'&&!/^What does Dana/.test(l.text));await page.evaluate(()=>mcPoll());await page.waitForFunction(()=>!document.querySelector('#mc-log').textContent.includes('What does Dana want'));
 // Another page: its bar goes along at the foot; Chat again: it is back in the box
 if(phone)await press('#drawer-open');await press('nav [data-tab="calendar"]');await page.waitForSelector('#talk-dock .talk');
 await page.evaluate(()=>{location.hash='#chat'});await page.waitForSelector('#main-chat .chat-compose .talk');await page.waitForFunction(()=>{const l=document.querySelector('#mc-log');return l.scrollTop+l.clientHeight>=l.scrollHeight-2});assert.equal(await page.locator('.talk').count(),1);
 await shot('voice-card');
 // End: the thread stays, with the small robot and the way to start again
 await press('#main-chat [data-talk-end]');await page.waitForFunction(()=>!document.querySelector('.talk')&&!document.querySelector('.mood-talk'));assert.equal(await page.isVisible('.mc-robot'),true);
 await page.waitForSelector('#main-chat [data-talk-main]:not([hidden])');assert.ok((await said()).length>=4);
 await waitForAction(calls,c=>c[0]==='talk_end');assert.equal(of('talk_end').length,1);
 // Couldn't go on: he is sorry, and the bar says why
 await press('#main-chat [data-talk-main]');await page.waitForFunction(()=>talk?.state==='live');await page.evaluate(()=>talkLost(talk));
 await page.waitForFunction(()=>document.querySelector('#main-chat .mood-robot')?.dataset.now==='mood-sorry0');await shot('voice-sorry');assert.match(await page.textContent('#main-chat .talk-err'),/The voice lost its connection\. What was said is here\./);
 await press('#main-chat [data-talk-again]');await page.waitForFunction(()=>talk?.state==='live');assert.equal(of('talk_start').length,3);await press('#main-chat [data-talk-end]');
 // From the to-do to where it was talked about, further back than the page had
 await page.evaluate(id=>{location.hash='chat='+id},ID);await page.waitForSelector('.chat-event [data-mc-line]');await shot('voice-todo-line');await press('.chat-event [data-mc-line]');
 await page.waitForFunction(()=>{const e=[...document.querySelectorAll('#mc-log [data-line]')].find(x=>x.textContent.includes('Dana, that one')),r=e?.getBoundingClientRect();return r&&r.top>60&&r.bottom<innerHeight-80});
 assert.equal(of('main_chat_view').filter(a=>a.until===-3).length,1);for(let i=0;i<2;i++)await page.evaluate(()=>mcPoll());assert.equal(await page.evaluate(()=>{const l=document.querySelector('#mc-log');return l.scrollTop+l.clientHeight<l.scrollHeight-40}),true,'it stays there');await page.evaluate(()=>mcPaint());assert.equal(await page.locator('#mc-log .picked').textContent().then(x=>x.includes('Dana, that one')),true,'and is marked');
 // Also when that line is there before the page drew its first picture of the chat (a slow phone)
 assert.equal(await page.evaluate(async()=>{const sec=document.querySelector('#main-chat'),l=document.querySelector('#mc-log'),nap=()=>new Promise(r=>setTimeout(r,200)),id=+document.querySelector('#mc-log .picked').dataset.line;l.scrollTop=l.scrollHeight;await nap();sec.style.display='none';await nap();sec.style.display='';mcTo(id);await nap();return l.scrollTop+l.clientHeight<l.scrollHeight-40}),true,'it stays there from the start');await shot('voice-from-todo');
 // The month's minutes used up and no other voice: the bar says so, and typing goes on
 if(live){spent=true;await press('#main-chat [data-talk-main]');await page.waitForFunction(()=>document.querySelector('#main-chat .talk-err')?.textContent.includes('minutes for this month are used up'));await shot('voice-used-up');
  await page.fill('#mc-input','then in writing');await press('[data-mc-send]');await waitForAction(calls,c=>c[0]==='main_chat_say'&&c[1].text==='then in writing');spent=false}
 // A Machine that can't talk: the same chat without the button
 ready=false;await page.goto('about:blank');await page.goto(base+'#chat');await page.waitForSelector('#mc-log .chat-msg');await page.waitForSelector('[data-mc-send]');
 assert.equal(await page.isVisible('#main-chat [data-talk-main]'),false);assert.equal(await page.isVisible('[data-mc-send]'),true);await context.close()}
 // What is on the screen keeps its place: words that come written late, lines that are saved late, talking over it, a card in between, the Machine's clock behind
 {reset();gpt=true;skew=-40000;const context=await browser.newContext({viewport:{width:390,height:1400},locale:'en-US',serviceWorkers:'block'});await context.addInitScript(FAKE);await context.addInitScript(()=>{window.__gpt=true});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const words=(role,text,from,to)=>page.evaluate(([role,text,from,to])=>__say({type:`session.${role==='user'?'input':'output'}_transcript.delta`,delta:text,start_ms:from,end_ms:to}),[role,text,from,to]);
 const stands=()=>page.$$eval('#mc-log .chat-msg .bubble,#mc-log .chat-result',x=>x.map(e=>e.matches('.chat-result')?'card':e.textContent.trim()));let before=[];
 const holds=async what=>{await page.evaluate(()=>mcPaint());const now=await stands(),at=before.map(b=>now.findIndex(x=>b==='card'?x===b:x.startsWith(b)));assert.deepEqual(at,[...at].sort((a,b)=>a-b),`${what}: ${JSON.stringify([before,now])}`);assert.ok(!at.includes(-1),what+': all still there');before=now;return now};
 add({who:'owner',text:'Hello'});add({who:'machine',text:'Hi Pat.'});await page.goto(base+'#chat');await page.waitForSelector('#mc-log .chat-msg');await page.click('#main-chat [data-talk-main]');await page.waitForFunction(()=>talk?.state==='live');
 slow=700;await words('user','How is the offsite going for us?',1000,2000);await holds('asked');await words('assistant','Dana waits for your answer.',2500,3500);await holds('answered');
 await page.evaluate(id=>talkFocus(talk,id),ID);await page.evaluate(()=>mcPoll());await page.waitForSelector('#mc-log .chat-result');await holds('its card');
 await page.evaluate(()=>{talk.micAt=talk.voiceAt+500});await words('assistant',' Friday it is then.',6000,7000);await holds('it answers what was said over it');
 await words('user','no wait, make it Friday please',4600,5600);let now=await holds('those words, written late');
 assert.deepEqual(now.slice(-5),['How is the offsite going for us?','Dana waits for your answer.','card','no wait, make it Friday please','Friday it is then.'],'as it was said');
 const saved=async(n,what)=>{for(let k=0,i=0;k<n;){assert.ok(i++<400,what+': never saved '+JSON.stringify(calls.filter(c=>c[0]==='talk_line').map(c=>c[1].text)));await page.evaluate(()=>mcPoll());await holds(what);k=await page.evaluate(()=>mc.d.lines.filter(l=>l.ident?.startsWith('talk-')).length)}};await page.evaluate(()=>gptFlush(talk));await saved(4,'saved one by one');
 await words('user','And what about the room there?',20000,21000);await words('assistant','No room yet.',21500,22500);await saved(5,'its question saved');await words('assistant',' Shall I look?',22600,23000);await holds('goes on');await page.evaluate(()=>gptFlush(talk));await saved(6,'saved');await page.waitForFunction(()=>mcPoll().then(()=>mc.d.lines.some(l=>/Shall I look/.test(l.text))));await holds('whole');
 await page.goto('about:blank');await page.goto(base+'#chat');await page.waitForFunction(n=>document.querySelectorAll('#mc-log .bubble').length>=n,before.length-1);assert.deepEqual(await stands(),before,'the same after a reload');slow=skew=0;await context.close()}
 assert.deepEqual(errors,[]);console.log('ok main chat voice')}finally{await browser.close();server.close()}
