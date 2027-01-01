import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Talk on GPT-Live (dashboard/todos-chat-talk-gpt.js), against a stand-in for its session: the events it sends are the
// ones a real gpt-live-1.2 session sent (pieces of speech with a start and an end on its own clock, both sides at once,
// the backend's tool calls inside response.event). The Machine is a stand-in too; test_gpt_live.py has its side.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),A='a1a1a1a1a1a1a1a1',B='b2b2b2b2b2b2b2b2';
const DRAFT={kind:'email',label:'Reply to Lotte',to:['lotte@example.com'],to_name:'Lotte',from:'me@example.com',subject:'Re: Paint order',body:'Hi Lotte, Thursday after two works. See you then.',revision:'r1',account_id:'mail'};
const cards=[{id:A,title:'Reply to Lotte about the paint order',body:'Lotte asked when the order can be picked up.',status:'prepared',scope:'personal',created_at:now,event_ids:[1],people:[{id:'p1',name:'Lotte'}],next_actions:[DRAFT]},
 {id:B,title:'Decide on the offsite venue',body:'Two venues offered.',status:'pending',scope:'personal',created_at:now,event_ids:[2]}];
const NEXT_B={id:B,state:'needs you',title:'Decide on the offsite venue'},C='c3c3c3c3c3c3c3c3';
const QUESTION='Send this reply to Lotte by email?',READOUT=[`Say who this goes to. Then read its text exactly: <say>${DRAFT.body}</say>`,`Ask this: <say>${QUESTION}</say>`];
const CONSENT='Your voice goes to Microsoft Azure, with what’s needed to answer you, such as to-dos and messages. We don’t keep the sound.',USED_UP='Talk’s minutes for this month are used up. There are new ones on the 1st. Until then you can use the microphone in a chat.';
const actions=[],looked={};let focus=null,fallback=false,again=false,answer='queued',early=false,elsewhere=false,moved=false,forgot=false,consent=false,gone=false,few=0,ended='',step=false,heard=[];
const STEP='Shall I add “Dinner” to the “Work” calendar?',ASK=[`Ask this: <say>${STEP}</say>`],WRONG={status:'asked_wrong',question:STEP,readout:ASK,told:'Asked now.'},SCREEN={status:'approve_on_screen',on_screen:true,open:A,tell:'Say it is on the screen.',told:'Told.'};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({talk_ready:true,suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body),a=r.args||{};actions.push(r);
  if(r.action==='talk_start'&&elsewhere&&!a.replace){res.statusCode=400;res.end(JSON.stringify({error:'Talk is already open. End it first.',field:'replace'}));return}
  if(r.action==='talk_start'&&consent&&!a.agreed){res.statusCode=400;res.end(JSON.stringify({error:CONSENT,field:'talk_consent'}));return}
  if(r.action==='talk_start'&&gone&&a.old){res.statusCode=400;res.end(JSON.stringify({error:'No OpenClaw here.'}));return}
  const out={
   talk_status:()=>({ready:true,limit:600,warn:540}),
   talk_start:()=>a.old?{id:'0ld0ld0ld0ld0ld0',via:'signin',tools:[],instructions:'Old',limit:1800,warn:1740,main:true,notes:{}}
    :{id:'feedfeedfeedfeed',via:'live',gpt:true,voice:'marin',per_use:false,languages:['en','nl'],limit:1800,warn:1740,main:true,ask_note:'On it.',notes:{next:' Then the next one: it is open already.',done:'About "{title}": {answer}',new:'New: "{title}"',over:'They spoke meanwhile.',failed:'Ask again in a minute.',again:'Ask again.',back:'Back: {title}',back_screen:'On the screen: {title}',back_todo:'In the to-do: {title}',back_unknown:'Not known: {title}',signs:['Still looking{got}.','A little longer{got}.','One more place{got}.'],got:' and has "{title}"'}},
   talk_offer:()=>fallback&&a.id==='feedfeedfeedfeed'?{fallback:true,...(gone?{why:USED_UP}:{}),...(again?(again=fallback=false,{again:true}):{})}:{sdp:'v=0\r\nanswer\r\n',...(few?{seconds:few,last:true}:{})},
   talk_focus:()=>{focus=a.suggestion_id;return {ok:true}},
   talk_line:()=>({ok:true}),talk_end:()=>({ok:true,...(a.closed&&ended?{why:ended}:{})}),talk_alive:()=>({moved,...(forgot?{gone:true}:{})}),
   talk_tool:()=>looked[a.name]?{output:{...looked[a.name]}}:({output:{title:cards.find(c=>c.id===focus)?.title,drafts:[]}}),
   talk_heard:()=>heard.shift()||{ok:true},
   talk_ask_send:()=>step?{question:STEP,revision:'c1',does:true,readout:ASK}:({question:QUESTION,revision:'r1',readout:READOUT,note:'The app asks it.'}),
   talk_send:()=>early?(early=false,{status:'ask_again',over:true,say:'Again.'}):a.clock==null?{status:'not_asked'}:{status:answer,approval_id:'voice:1',undo_seconds:10,say:'Approved.',tell:'Say it goes out.',told:'Told.'},
   card_chat:()=>({session:true,status:'done',active:false,items:[]}),
  }[r.action]?.()||{};
  res.end(JSON.stringify(out));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const SHOTS=process.env.SHOT_DIR;

const FAKE_RTC=()=>{const real=Date.now;window.__skew=0;Date.now=()=>window.__at||real()+window.__skew;window.__real=real;
 navigator.mediaDevices.getUserMedia=async()=>{const ac=new AudioContext(),dest=ac.createMediaStreamDestination(),noise=ac.createBufferSource(),osc=ac.createOscillator(),on={noise:ac.createGain(),voice:ac.createGain()};
  // Two sounds to turn on: a buzz at 140 Hz and plain noise
  noise.buffer=ac.createBuffer(1,ac.sampleRate,ac.sampleRate);noise.buffer.getChannelData(0).forEach((_,i,a)=>{a[i]=Math.random()*2-1});noise.loop=true;osc.type='sawtooth';osc.frequency.value=140;
  for(const [k,s] of [['noise',noise],['voice',osc]]){on[k].gain.value=0;s.connect(on[k]).connect(dest);s.start()}window.__mic=k=>{for(const n in on)on[n].gain.value=n===k?.6:0};window.__stream=dest.stream;return dest.stream};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';window.__pc=this}
  addTrack(track){this.track=track}
  createDataChannel(label){const dc=window.__dc={label,readyState:'connecting',sent:[],send(x){this.sent.push(JSON.parse(x))},close(){this.readyState='closed'}};this.dc=dc;return dc}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}
  async setLocalDescription(d){this.local=d}
  async setRemoteDescription(d){this.remote=d;setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.()},60)}
  async getStats(){const [mic,out]=window.__levels||[0,0];return new Map([[1,{type:'media-source',kind:'audio',audioLevel:mic}],[2,{type:'inbound-rtp',kind:'audio',audioLevel:out}]])}
  close(){this.connectionState='closed';window.__closed=(window.__closed||0)+1}};
 window.__say=e=>{const dc=window.__dc;dc.over||=e.type==='session.closed';dc.onmessage({data:JSON.stringify(e)})}};


const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
 // One phone and one wide window: colors change nothing here, so the other two are only for the pictures
 for(const [w,h,scheme] of [[390,844,'light'],[1440,900,'dark'],...(SHOTS?[[390,844,'dark'],[1440,900,'light']]:[])]){
  const phone=w<500,context=await browser.newContext({viewport:{width:w,height:h},isMobile:phone,hasTouch:phone,deviceScaleFactor:2,colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(FAKE_RTC);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const tap=async()=>{actions.length=0;focus=null;answer='queued';await page.goto('http://127.0.0.1:'+server.address().port+'/#');if(phone)await page.evaluate(()=>drawerOpen());await page.waitForSelector('#side-talk:not([hidden])');await page.locator('#side-talk').click()};
  const open=async()=>{await tap();await page.waitForFunction(()=>window.__dc?.readyState==='open')}
  const live=()=>page.waitForFunction(()=>document.querySelector('#talk-view .talk-live strong')?.textContent==='Live');
  const shot=async n=>{if(SHOTS)await screenshot(page,`${SHOTS}/${n}-${w}-${scheme}.png`)};
  const say=(...events)=>page.evaluate(x=>x.forEach(e=>__say(e)),events);
  const sent=(type)=>page.evaluate(type=>window.__dc.sent.filter(x=>!type||x.type===type),type);
  // Speech, in pieces of 200 ms on the session's clock
  let clock=1000;const speak=async(role,text,from=clock)=>{const words=text.match(/\S+\s*/g);clock=Math.max(clock,from+words.length*200);
   await say(...words.map((delta,n)=>({type:`session.${role==='user'?'input':'output'}_transcript.delta`,delta,start_ms:from+n*200,end_ms:from+n*200+200})))};
  const until=async(f,ms=8000)=>{for(const end=Date.now()+ms;Date.now()<end&&!await f();)await new Promise(ok=>setTimeout(ok,50));assert.ok(await f())};
  const rest=()=>page.waitForFunction(()=>!talk.open.user&&!talk.open.assistant);  // both sides' lines are whole
  const lines=()=>actions.filter(a=>a.action==='talk_line').map(a=>[a.args.role,a.args.text]);
  let n=0;const work=async(name,args={})=>{const id='c'+ ++n;await say({type:'session.delegation.created',delegation:{id:'d'+n}},{type:'response.event',event:{type:'response.created',response:{id:'r'+n}}},
    {type:'response.event',event:{type:'response.output_item.done',item:{type:'function_call',name,call_id:id,arguments:JSON.stringify(args)}}},{type:'response.event',event:{type:'response.completed',response:{id:'r'+n}}});
   await until(async()=>(await sent('response.item.create')).some(x=>x.item.call_id===id));return JSON.parse((await sent('response.item.create')).find(x=>x.item.call_id===id).item.output)};
  const done=()=>say({type:'response.event',event:{type:'response.created',response:{id:'e'+n}}},{type:'response.event',event:{type:'response.completed',response:{id:'e'+n}}});

  await open();
  // Live only once the session says so; the page sets nothing up, and never saw the instructions or tools
  assert.equal(await page.locator('#talk-view .talk-live strong').textContent(),'Connecting…');
  await say({type:'session.started',session:{id:'live_1'}});await live();
  assert.deepEqual(await sent(),[]);

  // The first list opens the first to-do too, so the voice has what to say in one step
  await speak('user','Hi, what needs me today?');
  const listed=await work('list_todos');assert.equal(listed.todos[0].id,listed.opened.id);assert.equal(focus,listed.opened.id);
  assert.equal((await sent('response.create')).length,1);await done();
  await speak('assistant','Two things. Lotte asks when you can pick up the paint.',clock+400);
  await until(()=>lines().length>=2);assert.deepEqual(lines().slice(0,2),[['user','Hi, what needs me today?'],['assistant','Two things. Lotte asks when you can pick up the paint.']]);
  const first=actions.find(a=>a.action==='talk_line').args;assert.deepEqual([first.from,first.to],[1000,2000]);
  await shot('g1-talking');

  // A noise isn't kept, and nothing is changed on it
  await speak('user','음력',clock+500);
  assert.match((await work('todo_action',{action:'mark_done'})).error,/wasn’t clear/);await done();
  assert.ok(!lines().some(([,x])=>x==='음력'));assert.ok(!actions.some(a=>a.action==='decide'));

  // The draft goes to the voice in parts: the question only once the draft was read to its end
  focus=A;await speak('user','Read it to me and send it.',clock+500);
  const asked=await work('ask_to_send');assert.ok(!('readout' in asked));await done();
  await until(async()=>(await sent('session.instructions.append')).length===1);
  await speak('assistant','It’s for Lotte. Hi Lotte, Thursday after ',clock+500);await page.waitForFunction(()=>Date.now()-talk.voiceAt>450);
  assert.equal((await sent('session.instructions.append')).length,1);await page.evaluate(()=>{talk.askedAt-=170000});  // a long draft: the time for a yes counts from its question
  await speak('assistant','two works. See you then.');await until(async()=>(await sent('session.instructions.append')).length===2);
  assert.match((await sent('session.instructions.append'))[1].content,/Send this reply to Lotte by email\?/);
  assert.ok(await page.evaluate(()=>talkAsking(talk)&&Date.now()-talk.askedAt<60000));
  const at=clock;await speak('assistant',QUESTION,clock+600);await shot('g2-asking');
  await speak('user','Yes, send it.',clock+400);const given=await work('send_answer');await done();
  // A clear yes is judged once, as soon as it is spoken, and told by the page: nothing is left for the backend to say
  assert.deepEqual(given,{status:'queued',note:'Told.',next:NEXT_B,left:1});assert.equal(focus,A);  // the next one is only named: Undo is about this one
 assert.equal(actions.filter(a=>a.action==='talk_send').length,1);
  assert.equal((await sent('session.instructions.append')).at(-1).content,'Say it goes out.');
  assert.equal(actions.findLast(a=>a.action==='talk_send').args.clock,at);
  await page.waitForSelector('[data-talk-undo]');await shot('g3-sending');
  // "Don't", wherever it stands: canceled from the words, before the voice or its backend does anything. Its own undo_send finds it done
  const undos=()=>actions.filter(a=>a.action==='talk_undo').length;assert.equal(undos(),0);await speak('user','Oh, please don’t send it.',clock+500);await until(()=>undos()===1);
  await until(async()=>(await sent('session.commentary.append')).some(x=>x.content.startsWith('Canceled.')));assert.equal((await work('undo_send')).canceled,1);await done();assert.equal(undos(),1);

  // It stops halfway without being told to: the question isn't asked, since the draft wasn't read to its end
  await page.waitForFunction(()=>!talk.reading&&!talk.asked);const parts=(await sent('session.instructions.append')).length;
  await speak('user','Read it again.',clock+500);await work('read_draft');await done();await until(async()=>(await sent('session.instructions.append')).length===parts+1);
  await speak('assistant','It’s for Lotte. Hi Lotte, Thurs',clock+400);await page.waitForFunction(()=>!talk.reading&&!talk.asked&&talk.askClock===null,null,{timeout:12000});
  assert.equal((await sent('session.instructions.append')).length,parts+1);

  // Talked over while it reads: the rest isn't read and the question isn't asked, so no words can be a yes to it
  // The same when they spoke just before the draft came back: it isn't started
  await page.waitForFunction(()=>!talk.reading&&!talk.asked);const reads=(await sent('session.instructions.append')).length;
  await say({type:'session.delegation.created',delegation:{id:'late'}},{type:'response.event',event:{type:'response.created',response:{id:'late'}}},
   {type:'response.event',event:{type:'response.output_item.done',item:{type:'function_call',name:'read_draft',call_id:'late',arguments:'{}'}}},
   {type:'session.input_transcript.delta',delta:'Wait, stop.',start_ms:clock+300,end_ms:clock+=700});await until(async()=>(await sent('response.item.create')).some(x=>x.item.call_id==='late'));
  assert.match((await sent('response.item.create')).at(-1).item.output,/spoke meanwhile/);assert.equal((await sent('session.instructions.append')).length,reads);await done();
  await speak('user','Read it once more.',clock+500);await work('read_draft');await done();
  await until(async()=>(await sent('session.instructions.append')).length===5);
  await speak('assistant','It’s for Lotte. Hi Lotte,',clock+400);await speak('user','Yes, wait, stop.',clock-300);await page.waitForFunction(()=>!talk.reading);
  assert.equal((await sent('session.instructions.append')).length,5);
  await work('send_answer');await done();assert.equal(actions.findLast(a=>a.action==='talk_send').args.clock,null);
  // A yes that came before the question had ended: the page asks again by itself
  await page.evaluate(()=>{talk.reading=null;talk.asked='r1';talk.askClock=talk.clock});early=true;const asks0=actions.filter(a=>a.action==='talk_ask_send').length;
  assert.match((await work('send_answer')).question,/Lotte/);await done();assert.equal(actions.filter(a=>a.action==='talk_ask_send').length,asks0+1);
  await speak('user','Leave it for now.',clock+500);await page.waitForFunction(()=>!talk.reading);await page.evaluate(()=>{talk.asked=null;talk.askClock=null});
  // The voice breaks its question off at that yes: the question is asked once more
  const told=async()=>(await sent('session.instructions.append')),n0=(await told()).length;await speak('user','Read it to me.',clock+500);await work('read_draft');await done();await until(async()=>(await told()).length===n0+1);
  await speak('assistant','It’s for Lotte. Hi Lotte, Thursday after two works. See you then.',clock+400);await until(async()=>(await told()).length===n0+2);
  await speak('assistant','Send this reply to',clock+400);await speak('user','Yes.',clock+200);await until(async()=>(await told()).length===n0+3);
  assert.equal((await told()).at(-1).content,(await told()).at(-2).content);
  await speak('user','Leave it for now.',clock+500);await page.waitForFunction(()=>!talk.reading);await page.evaluate(()=>{talk.asked=null;talk.askClock=null});

  // Both at once: the voice's sound is never touched, and each side's words grow into one block, in the order they began
  const levels=(mic,out,sound='voice')=>page.evaluate(([mic,out,sound])=>{window.__levels=[mic,out];__mic(mic?sound:'')},[mic,out,sound]);
  const blocks=()=>page.evaluate(()=>[...document.querySelectorAll('#talk-view .talk-log .chat-msg')].map(x=>[x.classList.contains('you')?'you':'it',x.textContent]));
  await page.waitForFunction(()=>!talk.open.user&&!talk.open.assistant);clock+=6000;const count=(await blocks()).length,t0=clock,untouched=()=>page.evaluate(()=>talk.audio.volume===1&&!talk.audio.muted);
  await levels(.6,.2);await speak('user','.Look for flats without a parking spot and then contact the ',t0);await speak('assistant','I’ll look for nearby ',t0+2400);
  await speak('user','people about that ',t0+3100);await speak('assistant','flats without one.',t0+3300);await rest();await speak('user','to sell mine ,too .',t0+4200);
  assert.ok(await untouched());await levels(0,.2);await rest();
  assert.deepEqual((await blocks()).slice(count),[['you','Look for flats without a parking spot and then contact the people about that to sell mine, too.'],['it','I’ll look for nearby flats without one.']]);await shot('g4-both');
  // A pause in its own sentence doesn't split it; a whole answer in between starts a new block
  clock+=3000;await speak('assistant','Let me see what that ',clock);await rest();await speak('assistant','is about.',clock+1500);
  await speak('user','Good.',clock+800);await rest();await speak('assistant','Thursday at two.',clock+900);await rest();
  assert.deepEqual((await blocks()).slice(count+2),[['it','Let me see what that is about.'],['you','Good.'],['it','Thursday at two.']]);
  // An answer right after a short yes stands under that yes, not in the block of the question
  clock+=6000;await speak('assistant','Submit the form?',clock);await speak('user','Yes.',clock+400);await page.waitForFunction(()=>!talk.open.user);
  await speak('assistant','Submitting it now.',clock+300);await rest();
  assert.deepEqual((await blocks()).slice(count+5),[['it','Submit the form?'],['you','Yes.'],['it','Submitting it now.']]);
  // Talked over while it says its sentence: it goes on to the end, and what it then answers stands below the owner's words
  clock+=6000;const o=clock,n1=(await blocks()).length;await speak('assistant','You have one to-do: buy green paint ',o);await speak('user','Mark that one as done.',o+900);
  await speak('assistant','for the shed.',o+1600);await speak('assistant','I’ll mark it done.',o+2300);await rest();await speak('assistant','It’s done.',clock+300);await rest();
  assert.deepEqual((await blocks()).slice(n1),[['it','You have one to-do: buy green paint for the shed.'],['you','Mark that one as done.'],['it','I’ll mark it done. It’s done.']]);
  assert.equal(new Set(actions.filter(a=>a.action==='talk_line'&&a.args.role==='assistant'&&a.args.from>=o).map(a=>a.args.turn)).size,2);
  // "Okay" while it talks only means they listen: its answer stays one block
  clock+=6000;const p=clock,n2=(await blocks()).length;await speak('assistant','Lotte asks about the paint. ',p);await speak('user','Okay.',p+400);await speak('assistant','She needs it on Thursday.',p+1000);await rest();
  assert.deepEqual((await blocks()).slice(n2).filter(([w])=>w==='it'),[['it','Lotte asks about the paint. She needs it on Thursday.']]);
  // What it says before a tool and after it are two sentences, also when it paused in between
  for(const wait of [false,true]){clock+=6000;const n=(await blocks()).length;await speak('assistant','All right, sending that ',clock);if(wait)await rest();
   await page.evaluate(()=>gptSend(talk,{type:'response.create'}));await speak('assistant','It goes in a moment.',clock+400);await rest();
   assert.deepEqual((await blocks()).slice(n),[['it','All right, sending that. It goes in a moment.']])}
  const kept0=actions.filter(a=>a.action==='talk_line').map(a=>a.args);assert.equal(new Set(kept0.filter(a=>a.role==='user'&&a.from>=t0-1&&a.from<t0+4300).map(a=>a.turn)).size,1);
  // A yes that starts while the question still sounds was said over it: it's kept as from before the question's end
  await page.waitForFunction(()=>!talk.open.user&&!talk.open.assistant&&Date.now()-talk.overAt>2500);
  await levels(0,.2);await speak('assistant',QUESTION,clock+400);const end=clock;await page.waitForFunction(()=>gptAgo(talk)<150);await levels(.3,.2);await page.waitForFunction(()=>Date.now()-(talk.overAt||0)<200);await levels(0,0);
  await speak('user','Yes.',clock+500);await until(()=>lines().at(-1)[1]==='Yes.');assert.ok(actions.findLast(a=>a.action==='talk_line').args.from<end);

  // A question whose text is in but hasn't sounded yet can't be answered: the yes is kept as from before its end
  await page.waitForFunction(()=>!talk.open.user&&!talk.open.assistant&&Date.now()-(talk.overAt||0)>2500);const kept=()=>actions.findLast(a=>a.action==='talk_line').args;
  await page.evaluate(()=>{talk.askClock=talk.clock;talk.askText=talk.askSound=0});await speak('assistant',QUESTION,clock+400);const ends=clock;
  await speak('user','Yes.',clock+500);await until(()=>kept().role==='user'&&kept().text==='Yes.'&&kept().to>ends);assert.ok(kept().from<ends);
  // From here the test moves the clock and the readings itself: [ms later, level of the microphone, level of the voice]
  const read=(...steps)=>page.evaluate(async steps=>{const v=talk;__mic('');window.__at||=Date.now();for(const [ms,mic,out] of steps){while(v.hearing)await new Promise(ok=>setTimeout(ok,5));window.__at+=ms;window.__levels=[mic,out];await gptHear(v)}},steps);
  const quiet=n=>Array.from({length:n},()=>[60,0,0]),asks=()=>page.evaluate(()=>{talk.askClock=talk.clock;talk.askText=talk.askSound=0;talk.overAt=talk.blind=0});
  const yes=async text=>{await speak('user',text,clock+500);await read([1000,0,0]);await until(()=>kept().text===text);return kept().from};
  await page.evaluate(()=>clearInterval(talk.ear));await read(...quiet(50));await asks();await speak('assistant',QUESTION,clock+400);let over=clock;await read(...Array.from({length:20},()=>[60,0,.2]),...quiet(20));
  assert.ok(await page.evaluate(()=>!gptUnheard(talk)));assert.ok(await yes('Yes, go.')>over);
  // Its words take over a second to come: there sooner after the last sound, the yes began over the question, though no level showed it
  await read(...quiet(50));await asks();await speak('assistant',QUESTION,clock+400);over=clock;await read(...Array.from({length:20},()=>[60,0,.2]),...quiet(10));assert.ok(await yes('Yes, soon.')<over);
  // A yes so short that one reading catches it, over the question's last words: asked again. A soft tick isn't one
  for(const [mic,counts] of [[.19,false],[.08,true]]){await read(...quiet(50));await asks();await speak('assistant',QUESTION,clock+400);over=clock;
   await read(...Array.from({length:15},()=>[60,0,.2]),[60,mic,.2],...Array.from({length:4},()=>[60,0,.2]),...quiet(20));const said='Yes'+(counts?', do.':', go.');assert.equal(await yes(said)>over,counts,said)}
  // A page too slow to notice a short yes over the question doesn't take it for an answer: it asks again. Once the voice
  // has been quiet for long enough, a yes counts there too
  for(const [rest,counts] of [[300,false],[3000,true]]){await read(...quiet(50));await asks();await speak('assistant',QUESTION,clock+400);over=clock;
   await read([1000,0,.2],[1000,0,.2],[1000,0,.2],[rest,0,0]);const said='Yes'+(counts?', please.':'.');assert.equal(await yes(said)>over,counts,said)}
  // On the watch the question is heard later, and the answer comes later still: by what the phone measured, else by 1.8 s.
  // A yes that began before the watch had finished counts as over it, by its text's time or by the sound of it
  let nth=0;if(phone&&scheme==='light')for(const [lag,rest,mic,counts] of [[null,40,0,false],[null,55,0,true],[600,20,0,false],[600,35,0,true],[2600,55,0,false],[2600,70,0,true],[0,40,0,false],[600,9,.3,false],[600,14,.3,true],[null,29,.3,false],[null,34,.3,true]]){
   await page.evaluate(lag=>{talk.wear={lag:lag===null?undefined:()=>lag}},lag);await read(...quiet(90));await asks();await speak('assistant',QUESTION,clock+400);over=clock;
   await read(...Array.from({length:20},()=>[60,0,.2]),...quiet(rest),...(mic?[[60,mic,0],[60,mic,0],...quiet(lag===null?14:20)]:[]));
   const said='Yes, number '+'one two three four five six seven eight nine ten eleven'.split(' ')[nth++]+'.';assert.equal(await yes(said)>over,counts,JSON.stringify([lag,rest,mic]))}
  await page.evaluate(()=>{talk.wear=null});
  await page.evaluate(()=>{talk.askClock=null;window.__skew=window.__at-window.__real();window.__at=0;const v=talk;v.ear=setInterval(()=>gptHear(v),60)});

  // A to-do that comes in is a note at the next pause
  await page.evaluate(()=>{talk.known.delete(talkNeeds()[0].id);talkNew(talk)});
  await page.waitForFunction(()=>window.__dc.sent.some(x=>x.type==='session.commentary.append'&&/^New: /.test(x.content)),null,{timeout:20000});

  // Goodbye: no turn of the backend after it, and the session is closed so nothing goes on being paid for
  const creates=(await sent('response.create')).length;await speak('user','Bye!',clock+800);await work('end_talk');await speak('assistant','Bye, talk soon.',clock+200);
  assert.equal((await sent('response.create')).length,creates);
  await page.waitForFunction(()=>window.__dc.sent.at(-1).type==='session.close'&&window.__dc.readyState==='closed',null,{timeout:8000});
  await until(()=>actions.some(a=>a.action==='talk_end'));
  // What went to the voice, for the log: when, the kind and the to-do, with no words of it
  await until(()=>actions.some(a=>a.args?.sent?.some(x=>x[1]==='close')));const wire=actions.filter(a=>a.action==='talk_alive').flatMap(a=>a.args.sent||[]);
  for(const kind of ['new','text','question'])assert.ok(wire.some(x=>x[1]===kind),kind+' in '+JSON.stringify(wire));
  for(const [at,kind,id] of wire){assert.ok(Number.isInteger(at));assert.match(kind,/^[a-z_]+$/);assert.match(id,/^([a-f0-9]{16})?$/)}

  // It can't start: the Realtime session instead, without a word about it
  fallback=true;await open();await page.waitForFunction(()=>window.__dc.sent[0]?.type==='session.update');await live();fallback=false;
  assert.deepEqual(actions.filter(a=>a.action==='talk_start').map(a=>!!a.args.old),[false,true]);
  assert.equal((await sent())[0].session.instructions,'Old');assert.ok(!await page.locator('.toast.show').count());
  await page.locator('#talk-view [data-talk-end]').click();

  // The owner's own key starts nothing: GPT-Live again, the Machine's next way, never the old session
  fallback=again=true;await open();await page.waitForFunction(()=>window.__dc?.readyState==='open');await until(()=>actions.filter(a=>a.action==='talk_offer').length===2);
  assert.deepEqual(actions.filter(a=>a.action==='talk_start').map(a=>!!a.args.old),[false,false]);
  await page.waitForFunction(()=>talk?.dc===window.__dc&&window.__dc.readyState==='open');await say({type:'session.started',session:{}});await live();
  // The model behind the voice is at its limit: the voice says so, once, and Talk goes on
  await say({type:'session.delegation.created',delegation:{id:'d9'}},{type:'response.event',event:{type:'response.created'}},{type:'response.event',event:{type:'response.failed',response:{error:{code:'rate_limit_exceeded'}}}});
  await page.waitForFunction(()=>window.__dc.sent.filter(x=>x.type==='session.commentary.append'&&x.content==='Ask again in a minute.').length===1);assert.equal(await page.evaluate(()=>talk.state+talk.work),'live0');
  await page.locator('#talk-view [data-talk-end]').click();

  // Reloaded in the middle of it: the page ends it on its way out, and the same browser starts again
  const begun=async()=>{await page.waitForFunction(()=>window.__dc?.readyState==='open');await say({type:'session.started',session:{}});await live()};
  await open();await begun();const starts=()=>actions.filter(a=>a.action==='talk_start').map(a=>a.args),[began]=starts();
  assert.match(began.client,/^[a-f0-9]{32}$/);assert.equal(began.replace,undefined);
  await until(()=>actions.some(a=>a.action==='talk_alive'));actions.length=0;await page.reload();await until(()=>actions.some(a=>a.action==='talk_end'));
  await open();await begun();assert.equal(starts()[0].client,began.client);
  // Update pressed while talking: the same, before the page goes
  actions.length=0;await page.evaluate(()=>updateNow());await until(()=>actions.some(a=>a.action==='talk_end'));await page.waitForFunction(()=>typeof talk!=='undefined'&&!talk&&!window.__dc);
  // Open on another device: the one main button ends it there and starts it here
  elsewhere=true;actions.length=0;if(phone)await page.evaluate(()=>drawerOpen());await page.waitForSelector('#side-talk:not([hidden])');await page.locator('#side-talk').click();
  const here=page.locator('#talk-view [data-talk-here]');await here.waitFor();await shot('elsewhere');
  assert.equal(await page.locator('#talk-view .talk-err .grow').textContent(),'Talk is open somewhere else.');assert.ok(!await page.getByText('Say something to start.').count());
  const box=await page.locator('#talk-view .talk-bar').evaluate(b=>{const r=b.getBoundingClientRect();return [...b.children].every(x=>{const c=x.getBoundingClientRect();return c.left>=r.left&&c.right<=r.right&&c.top>=r.top&&c.bottom<=r.bottom})});assert.ok(box);
  await here.click();await begun();assert.deepEqual(starts().map(a=>a.replace),[undefined,true]);elsewhere=false;
  // Started somewhere else meanwhile: this one stops and says so
  moved=true;await page.evaluate(()=>{if(talk)talk.aliveAt=0});  // its own next look can be sooner
  await page.waitForFunction(()=>!talk&&/somewhere else/.test($('#toast').textContent));moved=false;

  // The app restarted meanwhile and doesn't know it anymore: it doesn't go on talking with nothing behind it
  await open();await begun();forgot=true;await page.evaluate(()=>{talk.aliveAt=0});
  await page.waitForFunction(()=>/lost its connection/.test(document.querySelector('#talk-view .talk-err .grow')?.textContent||''));assert.ok(await page.evaluate(()=>!talk.dc));
  forgot=false;await page.locator('#talk-view [data-talk-close]').click();

  // The watch's Talk runs in this page too, in the phone app: the watch hears both reasons
  for(const [why,set] of [[/somewhere else/,on=>{moved=on}],[/lost its connection/,on=>{forgot=on}]]){
   await open();await begun();await page.evaluate(()=>{window.__told=[];talk.wear={sync:v=>__told.push([v.state,v.error||''])}});set(true);
   await page.evaluate(()=>{talk.aliveAt=0});await page.waitForFunction(why=>__told.some(([s,e])=>s==='error'&&new RegExp(why).test(e)),why.source);
   // The same answer once more, from a look that was on its way: the reason stays until they close it
   await page.evaluate(async()=>{talk.wear=null;talk.aliveAt=0;talkAlive(talk);await micPost('talk_alive',{id:talk.id});await new Promise(r=>setTimeout(r))});
   set(false);await page.locator('#talk-view [data-talk-close]').click()}

  // A hosted Machine whose owner hasn't agreed yet: one sentence and a button, before anything starts
  consent=true;await tap();const ok=page.locator('#talk-view [data-talk-ok]');await ok.waitFor();await page.evaluate(()=>$('#toast')?.classList.remove('show'));await shot('consent');
  assert.equal(await page.locator('#talk-view .talk-ask .grow').textContent(),CONSENT);assert.ok(!actions.some(a=>a.action==='talk_offer'));
  const fits=await page.locator('#talk-view .talk-bar').evaluate(b=>{const r=b.getBoundingClientRect();return [...b.children].every(x=>{const c=x.getBoundingClientRect();return c.left>=r.left&&c.right<=r.right&&c.top>=r.top&&c.bottom<=r.bottom})});assert.ok(fits);
  // The month has 61 seconds left: it counts down from there, and says why it ends
  few=61;await ok.click();await begun();
  // A yes just before the question's mark: the mark is kept, so the Machine knows it was asked and has it asked again
  await say({type:'session.output_transcript.delta',delta:' Shall I send it',start_ms:1000,end_ms:1800},{type:'session.input_transcript.delta',delta:' Yes',start_ms:1850,end_ms:2000},{type:'session.output_transcript.delta',delta:'?',start_ms:2050,end_ms:2200});
  await page.waitForFunction(()=>!talk.open?.assistant);await until(()=>actions.some(a=>a.action==='talk_line'&&a.args.role==='assistant'&&a.args.text==='?'));
  assert.deepEqual(starts().map(a=>a.agreed),[undefined,true]);await page.waitForFunction(()=>talk.limit===61&&/left/.test(document.querySelector('.talk-step.on[data-kind=left] .ts-band')?.textContent));
  await page.evaluate(()=>{talk.t0-=61e3});await page.waitForFunction(w=>!talk&&$('#toast').textContent===w,USED_UP);consent=false;few=0;
  // Ten minutes left of the month: said once, and the talk goes on
  few=1500;await open();await begun();await page.evaluate(()=>{talk.t0-=890e3});await new Promise(ok=>setTimeout(ok,700));assert.ok(!await page.locator('#toast.show',{hasText:'this month'}).count());
  await page.evaluate(()=>{talk.t0-=12e3});await page.waitForFunction(()=>talk?.state==='live'&&$('#toast').textContent==='10 min of Talk left this month.');await shot('ten-left');await page.locator('#talk-view [data-talk-end]').click();few=0;
  // None left and no OpenClaw to go on with: said plainly
  fallback=gone=true;await tap();await page.waitForFunction(w=>document.querySelector('#talk-view .talk-err .grow')?.textContent===w,USED_UP);await page.evaluate(()=>$('#toast')?.classList.remove('show'));await shot('used-up');fallback=gone=false;
  await page.locator('#talk-view [data-talk-close]').click();
  // Ended from the control plane while it goes on: the page says why. Without a reason it is a lost connection, as before
  for(const [why,shown] of [['Talk was switched off for this Machine.'],['Talk stopped because it reached its longest time. Start it again to go on.'],[USED_UP],['','Talk live lost its connection. Start it again to go on.']]){
   ended=why;await open();await begun();await say({type:'session.closed',reason:'close_requested',usage:{seconds:20}});
   await page.waitForFunction(w=>document.querySelector('#talk-view .talk-err .grow')?.textContent===w,shown||why);
   assert.equal(actions.filter(a=>a.action==='talk_end').length,1);assert.ok(await page.locator('#talk-view .talk-bar').evaluate(b=>b.getBoundingClientRect().right-b.lastElementChild.getBoundingClientRect().right<12));await page.evaluate(()=>$('#toast')?.classList.remove('show'));await shot('ended-'+(why.split(' ')[2]||'lost'));
   await page.locator('#talk-view [data-talk-close]').click();await page.waitForFunction(()=>window.__dc.readyState==='closed')}  // its channel closes 0.4 s later: the next one is never taken for it
  ended='';
  // The voice's service ends the call at some words: a sound, that nothing was done, and a way on. Approved and not known yet: that is said
  const CUT=[{type:'error',error:{code:'content_filter'}},{type:'session.closed',reason:'content',session:{instructions:'Long'}}],ENDED='Talk ended by itself. Nothing new was sent or done. Start it again to go on.',NOT_KNOWN='Talk ended by itself. I don’t know yet whether it went out. The to-do shows it.';
  // It goes on by itself in a new session: at the same to-do, the minutes counted on, its draft with its button on the screen, and nothing read again.
  // A yes given before the cut sends nothing, and neither does one after it without a new question
  const back=async n=>{await until(()=>starts().length===n+1);await page.waitForFunction(()=>window.__dc?.readyState==='open'&&!window.__dc.over);await say({type:'session.started',session:{id:'live_'+n}});await live()};
  await open();await begun();clock=1000;await page.evaluate(()=>{window.__was=talk;talk.t0-=300e3});await speak('user','Read it to me and send it.');await work('list_todos');await done();await work('read_draft');await done();
  await until(async()=>(await sent('session.instructions.append')).length===1);await speak('assistant','It’s for Lotte. '+DRAFT.body,clock+400);await until(async()=>(await sent('session.instructions.append')).length===2);
  await speak('assistant',QUESTION,clock+400);await page.waitForFunction(()=>!talk.reading);await speak('user','Yes, send it.',clock+400);await say({type:'session.delegation.created',delegation:{id:'late'}},...CUT);
  await back(1);assert.deepEqual(actions.filter(a=>a.action==='talk_end').map(a=>[a.args.cut,a.args.why]),[['question',[CUT[0],{type:'session.closed',reason:'content'}]]]);  // the service's own answer, the error first
  assert.equal(starts()[1].after,'feedfeedfeedfeed');assert.equal(actions.filter(a=>a.action==='talk_send').length,0);
  await until(async()=>(await sent()).length>0);assert.deepEqual((await sent()).map(x=>[x.type,x.content]),[['session.commentary.append','On the screen: '+cards[0].title]]);
  assert.ok(await page.evaluate(()=>talk!==window.__was&&talk.stream===window.__was.stream&&talk.stream.getAudioTracks()[0].readyState==='live'&&!talk.asked&&talk.secs>=300&&talk.limit===1800));
  assert.ok(await page.locator('#talk-view .talk-about .chat-draft').isVisible()&&await page.locator('#talk-view .talk-about-step button').isVisible());await shot('cut-goes-on');
  clock=500;await speak('user','Yes.',clock);assert.equal((await work('send_answer')).status,'not_asked');await done();assert.equal(focus,A);
  // Cut again and again: three new sessions in a talk, then it ends and says so. With nothing waiting for an OK it only says it is back
  for(const n of [2,3]){await say(...CUT);await back(n);await until(async()=>(await sent()).length>0);assert.deepEqual((await sent()).map(x=>x.content),['Back: '+cards[0].title])}
  await say(...CUT);await page.waitForFunction(w=>document.querySelector('#talk-view .talk-err .grow')?.textContent===w,ENDED);assert.equal(starts().length,4);assert.equal(actions.filter(a=>a.action==='talk_end').length,4);
  await page.locator('#talk-view [data-talk-close]').click();
  // Approved before the cut, and not known yet: that is said, here and by the voice, and it is followed on
  await open();await begun();await page.evaluate(id=>{talk.sid=id;talk.sent={items:[],until:Date.now()+9000}},A);await say(...CUT);await back(1);
  await page.waitForFunction(w=>document.querySelector('#toast').textContent===w,NOT_KNOWN);await until(async()=>(await sent()).some(x=>x.content==='Not known: '+cards[0].title));assert.ok(await page.evaluate(()=>!!talk.sent));
  await page.evaluate(()=>{talkEnd();$('#toast')?.classList.remove('show')});await page.waitForFunction(()=>window.__dc.readyState==='closed');
  // On the watch the draft's page comes up there (screen); a phone app that can't yet has the voice name the to-do
  for(const can of [true,false]){await open();await begun();
   await page.evaluate(([id,can])=>{window.__told=[];talk.sid=id;talk.asked='r1';talk.wear={args:{surface:'wear'},mic:async()=>talk.stream,out(){},sync:v=>__told.push(v.state),...(can?{screen:id=>__told.push('screen '+id)}:{})}},[A,can]);
   await say(...CUT);await back(1);await until(async()=>(await sent()).length>0);assert.equal((await sent())[0].content,(can?'On the screen: ':'In the to-do: ')+cards[0].title);
   assert.equal(starts()[1].surface,'wear');assert.equal(await page.evaluate(id=>__told.includes('screen '+id),A),can);assert.ok(await page.evaluate(()=>!__told.includes('error')));
   await page.evaluate(()=>{talk.wear=null;talkEnd()});await page.waitForFunction(()=>window.__dc.readyState==='closed')}
  // No new session to be had: it ends as it always did
  for(const [approved,shown] of [[false,ENDED],[true,NOT_KNOWN]]){
   await open();await begun();await page.evaluate(on=>{const again=window.__tones!=null;window.__tones=0;const real=AudioContext.prototype.createOscillator;if(!again)AudioContext.prototype.createOscillator=function(){window.__tones++;return real.call(this)};if(on)talk.sent={items:[],until:Date.now()+9000}},approved);
   fallback=true;await say(...CUT);
   await page.waitForFunction(w=>document.querySelector('#talk-view .talk-err .grow')?.textContent===w,shown);assert.equal(await page.evaluate(()=>window.__tones),2);assert.equal(starts().length,2);fallback=false;
   await page.locator('#talk-view [data-talk-close]').click();await page.waitForFunction(()=>window.__dc.readyState==='closed')}
  // The Machine never answered whether the yes counted: not known either, and never that nothing was done
  assert.match(await page.evaluate(async()=>{const real=request;request=()=>Promise.reject(new Error('No connection'));const v=talk={asked:'r1',gpt:true,askClock:1,posting:null};
   await talkAnswer(v);request=real;talk=null;return talkUnknown(v)}),/I don’t know yet whether it went out/);
  // A second approval canceled while the first is still open: not known yet. Once both are settled, nothing is said about them
  assert.deepEqual(await page.evaluate(async()=>{const real=request,out=[];let n=0;request=async(u,o)=>{const b=JSON.parse(o?.body||'{}');if(b.action==='talk_send')return {status:'queued',sent:[{suggestion_id:'s'+ ++n,approval_id:'a'+n}],undo_ms:9000};throw new Error('No connection')};
   const v=talk={gpt:true,askClock:1,posting:null,notes:{},tell:[]};for(const id of ['r1','r2']){talk=v;v.asked=id;await talkAnswer(v).catch(()=>{})}
   v.sent.undone=true;out.push(!!talkUnknown(v));v.earlier[0].results=[{state:'sent'}];out.push(!!talkUnknown(v));talk=null;request=real;return out}),[true,false]);
  // An answer isn't judged before they were quiet for a moment, so what follows the yes is part of it
  assert.ok(await page.evaluate(async()=>{const v=talk={gpt:true,asked:'r1',askClock:1,heardAt:Date.now(),open:{}},at=v.heardAt;setTimeout(()=>{v.heardAt=Date.now()},600);await gptSettle(v);talk=null;return Date.now()-at>=1450}));
  // A chat asked to send the draft doesn't: the Machine's own question comes, not the chat's answer
  assert.deepEqual(await page.evaluate(async()=>{const real=request,read=gptRead,out=[];const v=talk={gpt:true,sid:'x',id:'t'};
   for(const r of [{question:'Send it?',revision:'r',readout:['Q']},{}]){request=async(u,o)=>{const b=JSON.parse(o.body);out.push(b.action+':'+b.args.wanted);return r};gptRead=(_,p)=>out.push(p[0]);await talkWanted(v,'x',()=>out.push('done'))}
   talk=null;request=real;gptRead=read;return out}),['talk_ask_send:true','Q','talk_ask_send:true','done']);
  // A step's question said in other words: asked once more by the page, before any yes. The second time it is on the screen, opened there
  step=true;await open();await begun();clock=1000;const told2=async()=>(await sent('session.instructions.append')).map(x=>x.content);
  heard=[WRONG];await speak('user','Do it.');await work('list_todos');await done();await work('ask_to_send');await done();await until(async()=>(await told2()).length===1);
  await speak('assistant','Shall I invite Sam for you?',clock+400);await until(async()=>(await told2()).length===2,12000);assert.deepEqual(await told2(),[ASK[0],ASK[0]]);
  const from=clock;await speak('assistant',STEP,clock+400);await page.waitForFunction(()=>!talk.reading);await speak('user','Yes.',clock+400);
  assert.deepEqual(await work('send_answer'),{status:'queued',note:'Told.',next:NEXT_B,left:1});await done();assert.equal(actions.findLast(a=>a.action==='talk_send').args.clock,from);
  heard=[WRONG,SCREEN];await speak('user','Now the other.',clock+500);await work('ask_to_send');await done();await until(async()=>(await told2()).at(-1)===ASK[0]&&await page.evaluate(()=>!!talk.reading));const m=(await told2()).length;
  await speak('assistant','Shall I do that one?',clock+400);await until(async()=>(await told2()).length===m+1,12000);await speak('assistant','Is that okay?',clock+400);
  await until(async()=>(await told2()).at(-1)===SCREEN.tell,12000);assert.ok(await page.evaluate(id=>location.hash==='#chat='+id&&!talk.asked&&!talk.reading,A));
  step=false;await page.evaluate(()=>talkEnd());
  // A lookup that takes long: one short line of the voice's own after a good two seconds without a sound, once for a question, never the same twice in a row
  await open();await begun();clock=1000;const signs=async()=>(await sent('session.instructions.append')).map(x=>x.content),hush=ms=>page.evaluate(ms=>{window.__skew+=ms},ms);
  // The page's own clock goes on, and then it has looked twice (gptTick): the first look can still end a line, and only the one after it speaks up
  const passes=ms=>page.evaluate(ms=>new Promise(ok=>{const real=gptTick;let n=0;gptTick=v=>{real(v);if(++n===2){gptTick=real;ok()}};window.__skew+=ms}),ms);
  const look=async()=>say({type:'session.delegation.created',delegation:{id:'long'}},{type:'response.event',event:{type:'response.created',response:{id:'long'}}});
  await speak('user','Is the invoice of the roof still open?');await rest();await look();await passes(0);assert.deepEqual(await signs(),[],'not at once');
  await passes(2600);assert.deepEqual(await signs(),['Still looking.']);
  await speak('assistant','Still on it.',clock+300);await passes(6000);assert.equal((await signs()).length,1,'once for a question');
  // With what it found by then: the to-do that the question is about, which opens with the answer
  looked.look_up={found:[{about:'offsite',todos:[{id:B,title:NEXT_B.title}]}],open:B};await done();await speak('user','What about the offsite, and when is the lunch?',clock+400);await rest();await look();
  const gave=await work('look_up',{about:['offsite','lunch']});assert.equal(focus,B);assert.equal(gave.opened.id,B);assert.ok(!('open' in gave));
  await hush(3000);await until(async()=>(await signs()).length===2);assert.equal((await signs())[1],`A little longer and has "${NEXT_B.title}".`);
  // Its answer is being written already, or they speak: nothing
  await done();await speak('user','And who pays for the venue then?',clock+400);await rest();await look();await say({type:'response.event',event:{type:'response.output_text.delta',delta:'Noor'}});await passes(5000);assert.equal((await signs()).length,2);
  // Without work behind it a silence is the model's own
  await done();await speak('user','Let me think about that one.',clock+400);await rest();await passes(9000);assert.equal((await signs()).length,2);
  // Under a question that waits for their yes, nothing else opens
  await page.evaluate(()=>{talk.asked='r1';talk.askedAt=Date.now()});looked.open_record={id:'event:4',kind:'message',open:A};assert.ok(!('opened' in await work('open_record',{id:'event:4'})));assert.equal(focus,B);await done();
  await page.evaluate(()=>{talk.asked=null});assert.equal((await work('open_record',{id:'event:4'})).opened.id,A);assert.equal(focus,A);await done();delete looked.look_up;delete looked.open_record;
  // Misheard, and answered all the same: it stands in the chat before its answer, as what was written down, or as … when that is nothing. Never as a yes
  const shown=()=>page.evaluate(()=>talkLog.filter(x=>x.role).map(x=>x.role[0]+': '+x.text));
  await speak('assistant','That was all of it.',clock+1500);await rest();await speak('user','Quoi? ',clock+1500);await rest();assert.ok(!(await shown()).some(x=>/Quoi/.test(x)),'not yet answered');
  await speak('assistant','You still pay the venue.',clock+900);await until(async()=>(await shown()).some(x=>x==='u: Quoi?'));let log=await shown();assert.ok(log.indexOf('u: Quoi?')<log.indexOf('a: You still pay the venue.'),log.join('|'));
  await until(()=>actions.some(a=>a.action==='talk_line'&&a.args.text==='Quoi?'&&a.args.role==='user'&&a.args.sound===true));
  await rest();await speak('user','음력',clock+1500);await rest();await speak('assistant','The one of Friday.',clock+900);await until(async()=>(await shown()).includes('u: …'));assert.ok(!(await shown()).some(x=>/음력/.test(x)));
  // A cough while it talks on is no question, and neither is one before a note of ours
  const dots=async()=>(await shown()).filter(x=>x==='u: …').length,was=await dots();await rest();await speak('assistant','The venue costs more than last year',clock+1500);const on=clock;await speak('user','음력',on-300);await speak('assistant',' because of the garden.',on);await rest();
  await speak('user','음력',clock+1500);await rest();await page.evaluate(()=>talkTell(talk,'New: one','new'));await speak('assistant','Something new came in.',clock+900);await rest();assert.equal(await dots(),was);
  await page.evaluate(()=>talkEnd());

  // Going through the list: what settles one also gives the next, opened, and how many are left. No new list, no open_todo
  cards.push({id:C,title:'Book the train to Ghent',body:'For Friday.',status:'pending',scope:'personal',created_at:'2026-01-01T00:00:00Z',event_ids:[3]});
  await open();await begun();clock=1000;const act=async args=>{const r=await work('todo_action',args);await done();return r};
  await speak('user','Mark the first one as done.');
  assert.ok(!('next' in await act({action:'snooze',id:A,snooze:'tomorrow'})),'no list was asked for');
  const order=(await work('list_todos')).todos.map(x=>x.id);await done();assert.deepEqual(order,[A,B,C]);
  let r=await act({action:'mark_done'});assert.equal(r.ok,true);assert.deepEqual([r.next,r.left],[NEXT_B,2]);
  assert.deepEqual([r.opened.id,r.opened.title,focus],[B,NEXT_B.title,B]);assert.match(r.note,/^Marked done\. .*open already\.$/);
  r=await act({action:'dismiss',id:C});assert.ok(r.ok&&!('next' in r)&&!('opened' in r)&&focus===B,'another one than the one they are at');
  r=await act({action:'rename',title:'Pick the venue'});assert.ok(r.ok&&!('next' in r),'still on it');
  r=await act({action:'snooze',snooze:'tomorrow'});assert.deepEqual([r.next.id,r.opened.id,focus],[C,C,C]);assert.match(r.note,/^It comes back|^Snoozed/);
  // After the last one: what was skipped. None left: nothing extra
  r=await act({action:'mark_done'});assert.deepEqual([r.next.id,focus],[A,A]);
  await page.evaluate(()=>{talkTodos=talkTodos.slice(0,1)});r=await work('todo_action',{action:'mark_done'});await done();assert.ok(r.ok&&!('next' in r)&&!('left' in r)&&!('opened' in r));
  assert.equal(actions.filter(a=>a.action==='talk_start').length,1);cards.pop();await page.evaluate(()=>talkEnd());
  await context.close();
 }
 assert.deepEqual(errors,[]);console.log('ok Talk on GPT-Live: lines, tools, a draft read and asked, talked over, goodbye, fallback');
}catch(e){console.log('page errors:',errors);throw e}
finally{await browser?.close();server.close()}
