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
 talk_start:()=>({id:'feedfeedfeed000'+(++talks),gpt:true,codex:true,voice:'cedar',per_use:false,limit:1800,warn:1740,main:true,languages:['en'],notes:{say:'Tell them: {}',nothing:'NOTHING WENT OUT',failed:'Say it went wrong.',signs:['Still looking{got}.','A little longer{got}.'],got:' and has it',done:'About "{title}": {answer}'}}),
 talk_offer:()=>refuse?{fallback:true,why:UP}:{sdp:'v=0\r\nanswer\r\n'},
 talk_codex:a=>{if(a.do==='get')setup=[{step:'getting',percent:40},{step:'sign_in',url:'https://auth.example/device',code:'ABCD-EFGH'},{step:'ready'}];return setup.length>1?setup.shift():setup[0]},
 talk_turn:()=>turns.shift()||{},talk_send:()=>answers.shift()||{status:'not_asked'},talk_say:()=>({ok:true}),talk_focus:()=>({ok:true}),talk_alive:()=>({}),
 talk_ask_send:()=>({question:QUESTION,revision:'r1',readout:READOUT}),talk_undo:()=>({status:'cancelled'}),talk_end:a=>({ok:true,...(a.closed&&ended?{why:ended}:{})}),
 card_chat:()=>({session:false,status:'done',active:false,cursor:'k',items:[]})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:true,robot_at_work:true,robot_moods:true,first_name:'Pat',suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}'),a=r.args||{};calls.push([r.action,a]);
  if(r.action==='talk_start'&&setup.length){if(setup[0].step!=='ready'){res.statusCode=400;res.end(JSON.stringify({error:'Talking uses your ChatGPT plan.',field:'talk_codex'}));return}setup=[]}
  res.end(JSON.stringify(await did[r.action]?.(a)||{ok:true}));return}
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
 await says('ABCD-EFGH');await press('[data-talk-close]');await until(()=>of('talk_codex').at(-1).do==='stop');  // the panel closed: so does the program that waits
 setup=[{step:'get',mb:96}];await press(TALK);await says('96 MB');await press('[data-codex="get"]');await says('ABCD-EFGH');assert.deepEqual([await page.locator(bar+' .primary').count(),await page.getAttribute(bar+' a.primary','href')],[1,'https://auth.example/device']);await shot('codex-2-sign-in');
 await says('You’re signed in.');await shot('codex-3-ready');assert.equal(of('talk_codex').every(a=>a.do==='stop'||a.here===true),true);
 await press('[data-codex="talk"]');await live();assert.equal(of('talk_start').every(a=>!a.old),true);

 // Chat answers what was said, through the Machine
 turns=[{say:'She asks for a day.',sid:ID}];await speak('user','What does Dana want?');await hand('What does Dana want?');
 await until(()=>told().length===1);assert.match(told()[0],/She asks for a day\./);assert.deepEqual(of('talk_focus').map(a=>a.suggestion_id),[ID]);
 await hand('What does Dana want?');await page.waitForFunction(()=>!talk.turnsLeft);assert.equal(of('talk_turn').length,1,'the same words twice are one question');
 // An answer in parts: its first words at once, then the rest, in order
 {const n=told().length,asked=of('talk_turn').length;turns=[{say:'Kim said March.',more:true},{say:'Lee was against it.'}];await speak('assistant','She asks for a day.');await speak('user','Who was against it?');await hand('Who was against it?');
  await until(()=>told().length===n+2);assert.match(told()[n],/Kim said March\./);assert.match(told()[n+1],/Lee was against it\./);assert.deepEqual(of('talk_turn').slice(asked).map(a=>a.more),[false,true])}
 // Chat takes long: the voice says once that it is still looking, before the answer. That line is no answer of Chat's (v.gaveAt: a send the voice claims is still caught)
 {const n=told().length;let free;turns=[new Promise(ok=>{free=ok})];await speak('user','And what did Mila say about it?');await hand('And what did Mila say about it?');await until(()=>told().length===n+1);assert.equal(told()[n],'Still looking.');
  assert.ok(await page.evaluate(()=>(talk.gaveAt||0)<talk.heardAt));free({say:'She agreed.'});await until(()=>told().length===n+2);assert.match(told()[n+1],/She agreed\./);await speak('assistant','She agreed.')}
 // Misheard, and handed over all the same: Chat gets the words, marked so they are never a yes
 {const n=told().length;turns=[{say:'She asks for a day.'}];clock+=1500;await speak('user','Quoi?');await hand('What?');await until(()=>told().length===n+1);const kept=of('talk_line').find(a=>a.text==='Quoi?');assert.equal(kept.sound,true);
  assert.ok(calls.findIndex(c=>c[0]==='talk_line'&&c[1].text==='Quoi?')<calls.findLastIndex(c=>c[0]==='talk_turn'),'kept before Chat is asked')}
 await speak('assistant','She asks for a day.');

 // A draft: read, asked, and one yes counts once
 turns=[{readout:READOUT,question:QUESTION,revision:'r1',args:{},sid:ID}];await speak('user','Send it.');await hand('Send it.');
 await until(()=>told().includes(READOUT[0]));assert.ok(!told().includes(READOUT[1]),'the question waits until it was read');
 await speak('assistant','Hi Dana, Thursday works.');await until(()=>told().includes(READOUT[1]));await speak('assistant',QUESTION);
 // read in other words: not sent, and read again
 answers=[{status:'not_read',say:'Not read.'}];await speak('user','Yes, send it.');await hand('Yes, send it.');await until(()=>of('talk_ask_send').length===1);assert.equal(of('talk_ask_send')[0].read,true);
 await until(()=>told().filter(x=>x===READOUT[0]).length===2);await hand('Yes, send it.');await speak('assistant','Hi Dana, Thursday works.');await until(()=>told().filter(x=>x===READOUT[1]).length===2);await speak('assistant',QUESTION);
 answers=[{status:'queued',approval_id:'voice:1',undo_seconds:10,say:'Approved.',tell:'Say it goes out.',told:'Told.'}];await speak('user','Yes.');await hand('Yes.');await until(()=>told().includes('Say it goes out.'));
 await hand('Yes.');await page.waitForFunction(()=>!talk.turnsLeft);assert.equal(of('talk_send').length,2);assert.equal(of('talk_turn').length,6,'a yes is no message to Chat');
 // Stop in time: from the words, before the voice hands anything over
 const asked=of('talk_turn').length;await speak('user','Oh no, please don’t send it.');await until(()=>of('talk_undo').length===1);assert.equal(of('talk_turn').length,asked);assert.equal(of('talk_undo')[0].approval_id,'voice:1');
 await until(()=>told().some(x=>x.startsWith('Canceled.')));await hand('Oh no, please don’t send it.');await until(()=>of('talk_turn').length===asked+1);assert.equal(of('talk_turn').at(-1).stopped,true);
 await speak('user','What is next?');await hand('What is next?');await until(()=>of('talk_turn').length===asked+2);assert.equal(of('talk_turn').at(-1).stopped,false);assert.equal(of('talk_undo').length,1);

 // The voice claims a send by itself, and nothing went out: said at once, on screen and aloud, once
 await page.evaluate(()=>{talk.sent=null});await speak('user','Send it to Kim.');await speak('assistant','Okay, sending it now. ');await until(()=>told().filter(x=>x==='NOTHING WENT OUT').length===1);
 assert.equal(await page.textContent('#toast'),'Nothing has been sent or added yet.');await shot('codex-5-nothing-sent');await speak('assistant','Confirmed, both are invited.');await page.evaluate(()=>talk.saying.then(()=>0));assert.equal(told().filter(x=>x==='NOTHING WENT OUT').length,1);
 // Chat's own words about a send stand
 turns=[{say:'Dana’s reply was already sent yesterday.'}];await hand('Send it to Kim.');await until(()=>told().some(x=>x.includes('already sent yesterday')));await speak('assistant','Dana’s reply was already sent yesterday.');await page.evaluate(()=>talk.saying.then(()=>0));assert.equal(told().filter(x=>x==='NOTHING WENT OUT').length,1);

 // Said while a send waits: a no anywhere in an ordinary sentence cancels, in every language; what only sounds like one doesn't
 const wrong=await page.evaluate(([yes,no,other,early])=>[...yes.filter(x=>!talkStops(x)),...no.filter(x=>talkStops(x)),...other.filter(x=>talkStops(x,true,true)),...early.filter(x=>!talkStops(x,false)),
  ...['Please don’t','No','Nee, dat','Oh, wait'].filter(x=>talkStops(x,false))],[
  ['Please don’t send it.','No wait, stop.','Oh actually, please do not send that one yet','Can you not send it?','I changed my mind, cancel it.','Never mind.','Hold on a second','No.','I’d rather not.','Don’t send it, I can’t wait for his answer',
   'Nee niet versturen','Toch niet.','Wacht even','Doe maar niet','Verstuur hem toch maar niet','Laat maar','Nee, stuur hem nog niet','Bitte nicht senden','Schick das doch nicht ab','Moment, warte','Lieber nicht','Ne l’envoie pas','Attends, pas encore','Annule ça','Finalement non',
   'No lo envíes','Espera un momento','Mejor no','Non inviarlo','Aspetta','Anzi no','Não envie','Melhor não','Espere aí','Не отправляй','Подожди','Лучше не надо','送らないで','ちょっと待って','やっぱりやめて','보내지 마세요','잠깐만요','취소해 줘','不要发','先别发','等一下','取消'],
  ['Thanks.','Great, what’s next?','No problem.','Okay, no worries, thank you.','Don’t forget to remind me about Kim','No, that’s all.','No thanks.','Did Sam not answer yet?','Yes, send it.','What did Dana say about the offsite?','Geen probleem, dank je','Nee, dat is alles.','Nee bedankt',
   'Heeft Sam nog niet geantwoord?','Wat is de volgende?','Kein Problem','Nein danke','Pas de problème','Non merci, c’est bon','No pasa nada','No, gracias','Nessun problema','Não tem problema','Нет проблем','Спасибо, что дальше?','ありがとう、次は？','問題ない','네, 고마워요','문제없어요','没问题','不客气','好的，下一个'],
  ['No, not that one.','Nee, nog niet.','Nein.'],['Please don’t send it','Nee niet versturen','Stop it','不要发','보내지 마']]);
 assert.deepEqual(wrong,[]);
 const claims=await page.evaluate(([yes,no])=>[yes.filter(x=>!codexClaimed(x)),no.filter(codexClaimed)],[
  ['Okay, sending it now.','I’ve sent it.','Sure, I’ll send it','Oké, ik verstuur hem nu.','Hij is verstuurd.','Gut, ich sende es','Je l’envoie.','Lo envío ahora','Lo invio subito','Estou enviando','Отправляю.','今送ります','지금 보낼게요','我现在发'],
  ['Okay, one second.','Right.','Should I send it?','I haven’t sent it.','Hm, let me see.','Goed, een momentje.','Einen Moment.','D’accord, un instant.','Un momento.','Секунду.','少々お待ちください','잠시만요','好的，稍等']]);
 assert.deepEqual(claims,[[],[]]);

 // Typed goes to Chat too, and is said
 turns=[{say:'Nothing from Lee.'}];await page.fill('#mc-input','and Lee?');await press('[data-mc-send]');await until(()=>told().some(x=>x.includes('Nothing from Lee.')));
 assert.deepEqual(await page.evaluate(()=>__dc.sent),[],'nothing goes over the page’s own channel');

 // End while Chat works on a question: nothing is said afterwards and the chat is read at once; one that Chat never got goes along, a goodbye doesn't
 {const hold=()=>new Promise(ok=>{free=ok});let free;const end=()=>press('#main-chat [data-talk-end]'),again=async()=>{await press(TALK);await live()};
  turns=[hold()];await speak('user','Look for other recordings.');await hand('Look for other recordings.');await until(()=>!turns.length);const views=of('main_chat_view').length,n=told().length;await end();await until(()=>of('main_chat_view').length>views);
  assert.ok(!of('talk_end').at(-1).asked);free({say:'Two more.'});await page.waitForFunction(()=>!talk);await again();assert.equal(told().length,n);
  turns=[hold()];await speak('user','And from May?');await hand('And from May?');await until(()=>!turns.length);await speak('user','And June?');await hand('And June?');await end();await until(()=>of('talk_end').at(-1).asked===true);free({});
  await again();await end();await until(()=>!of('talk_end').at(-1).asked);await again()}

 // It ends on their side: why, and no other voice by itself
 ended=UP;await page.evaluate(()=>{__dc.readyState='closed';__dc.onclose()});await says('nothing left for talking');await shot('codex-4-used-up');await press('[data-talk-close]');
 refuse=true;await press(TALK);await says('nothing left for talking');assert.equal(of('talk_start').some(a=>a.old),false);assert.equal(await page.isVisible('#mc-input'),true);
 await context.close()}
 assert.deepEqual(errors,[]);console.log('talk codex dashboard ok')
}finally{await browser.close();server.close()}
