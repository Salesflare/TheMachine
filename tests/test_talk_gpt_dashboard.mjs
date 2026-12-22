import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Talk on GPT-Live (dashboard/todos-chat-talk-gpt.js), against a stand-in for its session: the events it sends are the
// ones a real gpt-live-1.2 session sent (pieces of speech with a start and an end on its own clock, both sides at once,
// the backend's tool calls inside response.event). The Machine is a stand-in too; test_gpt_live.py has its side.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),A='a1a1a1a1a1a1a1a1',B='b2b2b2b2b2b2b2b2';
const DRAFT={kind:'email',label:'Reply to Lotte',to:['lotte@example.com'],to_name:'Lotte',from:'me@example.com',subject:'Re: Paint order',body:'Hi Lotte, Thursday after two works. See you then.',revision:'r1',account_id:'mail'};
const cards=[{id:A,title:'Reply to Lotte about the paint order',body:'Lotte asked when the order can be picked up.',status:'prepared',scope:'personal',created_at:now,event_ids:[1],people:[{id:'p1',name:'Lotte'}],next_actions:[DRAFT]},
 {id:B,title:'Decide on the offsite venue',body:'Two venues offered.',status:'pending',scope:'personal',created_at:now,event_ids:[2]}];
const QUESTION='Send this reply to Lotte by email?',READOUT=[`Say who this goes to. Then read its text exactly: <say>${DRAFT.body}</say>`,`Ask this: <say>${QUESTION}</say>`];
const actions=[];let focus=null,fallback=false,answer='queued';
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({talk_ready:true,suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body),a=r.args||{};actions.push(r);
  const out={
   talk_status:()=>({ready:true,limit:600,warn:540}),
   talk_start:()=>a.old?{id:'0ld0ld0ld0ld0ld0',via:'signin',tools:[],instructions:'Old',limit:1800,warn:1740,main:true,notes:{}}
    :{id:'feedfeedfeedfeed',via:'live',gpt:true,voice:'marin',per_use:false,languages:['en','nl'],limit:1800,warn:1740,main:true,ask_note:'On it.',notes:{done:'About "{title}": {answer}',new:'New: "{title}"',still:'Still on it.',over:'They spoke meanwhile.',again:'Ask again.'}},
   talk_offer:()=>fallback&&a.id==='feedfeedfeedfeed'?{fallback:true}:{sdp:'v=0\r\nanswer\r\n'},
   talk_focus:()=>{focus=a.suggestion_id;return {ok:true}},
   talk_line:()=>({ok:true}),talk_end:()=>({ok:true}),
   talk_tool:()=>({output:{title:cards.find(c=>c.id===focus)?.title,drafts:[]}}),
   talk_ask_send:()=>({question:QUESTION,revision:'r1',readout:READOUT,note:'The app asks it.'}),
   talk_send:()=>a.clock==null?{status:'not_asked'}:{status:answer,approval_id:'voice:1',undo_seconds:10,say:'Approved.',tell:'Say it goes out.',told:'Told.'},
   card_chat:()=>({session:true,status:'done',active:false,items:[]}),
  }[r.action]?.()||{};
  res.end(JSON.stringify(out));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const SHOTS=process.env.SHOT_DIR;

const FAKE_RTC=()=>{const real=Date.now;window.__skew=0;Date.now=()=>real()+window.__skew;
 navigator.mediaDevices.getUserMedia=async()=>{const ac=new AudioContext(),osc=ac.createOscillator(),dest=ac.createMediaStreamDestination();osc.connect(dest);osc.start();window.__stream=dest.stream;return dest.stream};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';window.__pc=this}
  addTrack(track){this.track=track}
  createDataChannel(label){const dc=window.__dc={label,readyState:'connecting',sent:[],send(x){this.sent.push(JSON.parse(x))},close(){this.readyState='closed'}};this.dc=dc;return dc}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}
  async setLocalDescription(d){this.local=d}
  async setRemoteDescription(d){this.remote=d;setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.()},60)}
  async getStats(){const [mic,out]=window.__levels||[0,0];return new Map([[1,{type:'media-source',kind:'audio',audioLevel:mic}],[2,{type:'inbound-rtp',kind:'audio',audioLevel:out}]])}
  close(){this.connectionState='closed';window.__closed=(window.__closed||0)+1}};
 window.__say=e=>window.__dc.onmessage({data:JSON.stringify(e)})};


const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
 for(const [w,h,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]){
  const phone=w<500,context=await browser.newContext({viewport:{width:w,height:h},isMobile:phone,hasTouch:phone,deviceScaleFactor:2,colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(FAKE_RTC);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const open=async()=>{actions.length=0;focus=null;answer='queued';await page.goto('http://127.0.0.1:'+server.address().port+'/#');if(phone)await page.evaluate(()=>drawerOpen());await page.waitForSelector('#side-talk:not([hidden])');await page.locator('#side-talk').click();await page.waitForFunction(()=>window.__dc?.readyState==='open')};
  const live=()=>page.waitForFunction(()=>document.querySelector('#talk-view .talk-live strong')?.textContent==='Live');
  const shot=async n=>{if(SHOTS)await page.screenshot({path:`${SHOTS}/${n}-${w}-${scheme}.png`})};
  const say=(...events)=>page.evaluate(x=>x.forEach(e=>__say(e)),events);
  const sent=(type)=>page.evaluate(type=>window.__dc.sent.filter(x=>!type||x.type===type),type);
  // Speech, in pieces of 200 ms on the session's clock
  let clock=1000;const speak=async(role,text,from=clock)=>{const words=text.match(/\S+\s*/g);clock=Math.max(clock,from+words.length*200);
   await say(...words.map((delta,n)=>({type:`session.${role==='user'?'input':'output'}_transcript.delta`,delta,start_ms:from+n*200,end_ms:from+n*200+200})))};
  const until=async(f,ms=8000)=>{for(const end=Date.now()+ms;Date.now()<end&&!await f();)await new Promise(ok=>setTimeout(ok,50));assert.ok(await f())};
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

  // Two seconds without a sound while it looks something up: one word of life, once
  const before=(await sent('session.commentary.append')).length;
  await say({type:'session.delegation.created',delegation:{id:'slow'}});await until(async()=>(await sent('session.commentary.append')).length>before);
  await page.waitForTimeout(2600);const told=await sent('session.commentary.append');assert.equal(told.length,before+1);assert.equal(told.at(-1).content,'Still on it.');await done();

  // The draft goes to the voice in parts: the question only once the draft was read to its end
  focus=A;await speak('user','Read it to me and send it.',clock+500);
  const asked=await work('ask_to_send');assert.ok(!('readout' in asked));await done();
  await until(async()=>(await sent('session.instructions.append')).length===1);
  await speak('assistant','It’s for Lotte. Hi Lotte, Thursday after ',clock+500);await page.waitForTimeout(500);
  assert.equal((await sent('session.instructions.append')).length,1);
  await speak('assistant','two works. See you then.');await until(async()=>(await sent('session.instructions.append')).length===2);
  assert.match((await sent('session.instructions.append'))[1].content,/Send this reply to Lotte by email\?/);
  const at=clock;await speak('assistant',QUESTION,clock+600);await shot('g2-asking');
  await speak('user','Yes, send it.',clock+400);const given=await work('send_answer');await done();
  // A clear yes is judged once, as soon as it is spoken, and told by the page: nothing is left for the backend to say
  assert.deepEqual(given,{status:'queued',note:'Told.'});assert.equal(actions.filter(a=>a.action==='talk_send').length,1);
  assert.equal((await sent('session.instructions.append')).at(-1).content,'Say it goes out.');
  assert.equal(actions.findLast(a=>a.action==='talk_send').args.clock,at);
  await page.waitForSelector('[data-talk-undo]');await shot('g3-sending');

  // It stops halfway without being told to: the question isn't asked, since the draft wasn't read to its end
  await page.waitForFunction(()=>!talk.reading&&!talk.asked);const parts=(await sent('session.instructions.append')).length;
  await speak('user','Read it again.',clock+500);await work('read_draft');await done();await until(async()=>(await sent('session.instructions.append')).length===parts+1);
  await speak('assistant','It’s for Lotte. Hi Lotte, Thurs',clock+400);await page.waitForFunction(()=>!talk.reading&&!talk.asked&&talk.askClock===null,null,{timeout:12000});
  assert.equal((await sent('session.instructions.append')).length,parts+1);

  // Talked over while it reads: the rest isn't read and the question isn't asked, so no words can be a yes to it
  // The same when they spoke just before the draft came back: it isn't started
  await page.waitForFunction(()=>!talk.reading&&!talk.asked);const reads=(await sent('session.instructions.append')).length;
  await say({type:'session.delegation.created',delegation:{id:'late'}},{type:'response.event',event:{type:'response.created',response:{id:'late'}}},
   {type:'response.event',event:{type:'response.output_item.done',item:{type:'function_call',name:'read_draft',call_id:'late',arguments:'{}'}}});
  await speak('user','Wait, stop.',clock+300);await until(async()=>(await sent('response.item.create')).some(x=>x.item.call_id==='late'));
  assert.match((await sent('response.item.create')).at(-1).item.output,/spoke meanwhile/);assert.equal((await sent('session.instructions.append')).length,reads);await done();
  await speak('user','Read it once more.',clock+500);await work('read_draft');await done();
  await until(async()=>(await sent('session.instructions.append')).length===5);
  await speak('assistant','It’s for Lotte. Hi Lotte,',clock+400);await speak('user','Yes, wait, stop.',clock-300);await page.waitForTimeout(2600);
  assert.equal((await sent('session.instructions.append')).length,5);
  await work('send_answer');await done();assert.equal(actions.findLast(a=>a.action==='talk_send').args.clock,null);

  // The voice still sounds after its words are in. A cough or an "mhm" over it only turns it low for a moment
  const levels=(mic,out)=>page.evaluate(x=>{window.__levels=x},[mic,out]),heard=(volume,muted)=>page.waitForFunction(x=>talk.audio.volume===x[0]&&talk.audio.muted===x[1],[volume,muted]);
  await levels(0,.2);await page.waitForFunction(()=>gptSounds(talk));await levels(.3,.2);await heard(.05,false);await levels(0,.2);await heard(1,false);
  await levels(.3,.2);await heard(.05,false);await speak('user','Mm-hm.',clock+300);await levels(0,.2);await heard(1,false);
  // Words silence it, until it has something new to say and the old sound has run out
  await page.waitForFunction(()=>!talk.open.user);await levels(.3,.2);await heard(.05,false);await speak('user','Wait, stop.',clock+300);await heard(.05,true);
  await levels(0,.2);await speak('assistant','Sure, the paint order.',clock+400);assert.ok(await page.evaluate(()=>talk.audio.muted));await levels(0,0);await heard(1,false);
  // A yes that starts while the question still sounds was said over it: it's kept as from before the question's end
  await page.waitForFunction(()=>!talk.open.user&&!talk.open.assistant&&Date.now()-talk.overAt>2500);
  await levels(0,.2);await speak('assistant',QUESTION,clock+400);const end=clock;await page.waitForFunction(()=>gptSounds(talk));await levels(.3,.2);await heard(.05,false);await levels(0,0);
  await speak('user','Yes.',clock+500);await until(()=>lines().at(-1)[1]==='Yes.');assert.ok(actions.findLast(a=>a.action==='talk_line').args.from<end);

  // Sound without any words is silenced, until words have come and that sound is over
  await levels(0,0);await page.waitForFunction(()=>!talk.hush&&!talk.open.user&&Date.now()-talk.wordsAt>2800&&Date.now()-talk.soundAt>400);
  await levels(0,.2);await page.waitForFunction(()=>talk.audio.muted);await say({type:'session.output_transcript.delta',delta:'\n\n',start_ms:clock+400,end_ms:clock+600});await speak('assistant','Just a moment.',clock+400);
  assert.ok(await page.evaluate(()=>talk.audio.muted));await levels(0,0);await heard(1,false);
  // Its words come first, and then nothing is cut
  await speak('assistant','Here it is.',clock+400);await levels(0,.2);await page.waitForFunction(()=>Date.now()-talk.soundFrom>800&&gptSounds(talk));assert.ok(!await page.evaluate(()=>talk.audio.muted));await levels(0,0);
  // A question whose text is in but hasn't sounded yet can't be answered: the yes is kept as from before its end
  await page.waitForFunction(()=>!talk.open.user&&!talk.open.assistant&&Date.now()-(talk.overAt||0)>2500);const kept=()=>actions.findLast(a=>a.action==='talk_line').args;
  await page.evaluate(()=>{talk.askClock=talk.clock;talk.askText=talk.askSound=0});await speak('assistant',QUESTION,clock+400);const ends=clock;
  await speak('user','Yes.',clock+500);await until(()=>kept().role==='user'&&kept().text==='Yes.'&&kept().to>ends);assert.ok(kept().from<ends);
  await levels(0,.2);await page.waitForFunction(()=>!gptUnheard(talk));await levels(0,0);await page.waitForFunction(()=>!gptSounds(talk)&&!talk.open.user);
  await speak('user','Yes, go.',clock+500);await until(()=>kept().text==='Yes, go.');assert.ok(kept().from>ends);await page.evaluate(()=>{talk.askClock=null});

  // Goodbye: no turn of the backend after it, and the session is closed so nothing goes on being paid for
  const creates=(await sent('response.create')).length;await speak('user','Bye!',clock+800);await work('end_talk');await speak('assistant','Bye, talk soon.',clock+200);
  assert.equal((await sent('response.create')).length,creates);
  await page.waitForFunction(()=>window.__dc.sent.at(-1).type==='session.close'&&window.__dc.readyState==='closed',null,{timeout:8000});
  await until(()=>actions.some(a=>a.action==='talk_end'));

  // It can't start: the Realtime session instead, without a word about it
  fallback=true;await open();await page.waitForFunction(()=>window.__dc.sent[0]?.type==='session.update');await live();fallback=false;
  assert.deepEqual(actions.filter(a=>a.action==='talk_start').map(a=>!!a.args.old),[false,true]);
  assert.equal((await sent())[0].session.instructions,'Old');assert.ok(!await page.locator('.toast.show').count());
  await page.locator('#talk-view [data-talk-end]').click();
  await context.close();
 }
 assert.deepEqual(errors,[]);console.log('ok Talk on GPT-Live: lines, tools, a draft read and asked, talked over, goodbye, fallback');
}catch(e){console.log('page errors:',errors);throw e}
finally{await browser?.close();server.close()}
