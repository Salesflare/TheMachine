import assert from 'node:assert/strict';
import {mkdirSync,writeFileSync} from 'node:fs';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot who looks at things (robot_alive, dashboard/robot-eyes.js) in a live talk in Chat: at the part that was just added, at the button of the draft that waits,
// up at the owner who talks over him (his mouth closed in the same frame), along the lines while he searches, left and right while he compares, and a small answer to
// a tap. Only when it is so; the rest of the time nothing is drawn. Made-up data. SHOT_DIR=<folder> saves pictures, FILM=<folder> the frames of a short talk.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),SHOTS=process.env.SHOT_DIR,FILM=process.env.FILM;
const draft={kind:'email',label:'Send email',to:['dana@example.com'],to_name:'Dana Reed',from:'pat@acme.example',account_id:'work',subject:'Offsite on Thursday',body:'Hi Dana,\n\nThursday works for the twelve of us. Could you keep the big room from 10?\n\nThanks,\nPat',revision:'r1'};
const todo=()=>({id:ID,title:'Book the room for the offsite',body:'Twelve people, on Thursday.',status:'prepared',preparation_status:'done',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],next_actions:[draft]});
const line=(id,who,text,more={})=>({id,ident:'line-'+id,at:new Date(Date.now()-6e4+id*3000).toISOString(),who,via:'voice',text,...more});
let flags,card,lines;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:true,robot_at_work:true,robot_moods:true,...flags,first_name:'Pat',suggestions:card?[card]:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');res.end(JSON.stringify({main_chat_view:()=>({lines,older:false,todos:card?{[ID]:{title:card.title}}:{},now:new Date().toISOString()}),
   talk_start:()=>({id:'t1',sdp:'v=0',provider:'openai',limit:3600,warn:3540,languages:['en'],notes:{},steps:{}})}[r.action]?.()||{ok:true}));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const FAKE=()=>{if(!navigator.mediaDevices)return;window.__level=0;navigator.mediaDevices.getUserMedia=async()=>new AudioContext().createMediaStreamDestination().stream;
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';this.iceGatheringState='complete'}addTrack(){}async getStats(){return new Map([['m',{type:'media-source',audioLevel:window.__level}]])}
  createDataChannel(){return this.dc=window.__dc={readyState:'connecting',send(){},close(){this.readyState='closed'}}}
  async createOffer(){return {type:'offer',sdp:'v=0\r\noffer\r\n'}}async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.();this.dc.onmessage({data:'{"type":"session.started"}'})},30)}close(){this.connectionState='closed'}};
 window.__say=e=>window.__dc.onmessage({data:JSON.stringify(e)})};
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required',...(FILM?['--force-device-scale-factor=2']:[])]});
const open=async(on={robot_alive:true},more={})=>{flags=on;card=null;lines=[line(1,'owner','Hi')];
 const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:FILM||SHOTS?2:1,locale:'en-US',serviceWorkers:'block',colorScheme:'light',...more});
 await context.addInitScript(FAKE);const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'#chat');const q='#main-chat [data-talk-main]';await page.waitForSelector(q+':not([hidden])');
 await page.click(q);await page.waitForFunction(()=>talk?.state==='live'&&document.querySelector('.mood-robot'));
 const t={page,context,say:type=>page.evaluate(type=>__say({type}),type),step:look=>page.evaluate(look=>talkStep(talk,look?{title:{search:'Searching your messages',compare:'Going through what I found: 3 messages',read:'Reading the messages',type:'Writing the draft'}[look]||'Thinking…',look}:''),look),
  pose:(name,ms=6000)=>page.waitForFunction(x=>document.querySelector('.mood-robot').dataset.pose===x,name,{timeout:ms}).catch(async()=>assert.fail(`no ${name}: ${JSON.stringify(await page.evaluate(()=>({...document.querySelector('.mood-robot').dataset})))}`)),
  look:()=>page.evaluate(()=>(document.querySelector('.mood-robot').dataset.look||'0,0').split(',').map(Number)),
  looks:(f,why)=>page.waitForFunction(f,null,{timeout:6000}).catch(async()=>assert.fail(`${why}: ${JSON.stringify(await page.evaluate(()=>({...document.querySelector('.mood-robot').dataset})))}`)),
  wait:ms=>page.evaluate(ms=>new Promise(r=>setTimeout(r,ms)),ms),
  // how many pictures were drawn in this time
  drawn:async ms=>page.evaluate(async ms=>{const c=document.querySelector('.mood-robot').getContext('2d'),was=c.clearRect;let n=0;c.clearRect=(...a)=>{n++;return was.apply(c,a)};await new Promise(r=>setTimeout(r,ms));delete c.clearRect;return n},ms),
  shot:async name=>{if(SHOTS)await page.locator('.mood-robot').screenshot({path:`${SHOTS}/${name}.png`})},
  add:async(l,c)=>{lines=[...lines,l];if(c!==undefined)card=c;await page.evaluate(async()=>{await refresh();await mcPoll()})}};
 if(on.robot_alive)await t.pose('calm');return t};
const AT=`(document.querySelector('.mood-robot').dataset.look||'0,0').split(',').map(Number)`;
try{
 if(!FILM){
 {const t=await open(),{page}=t;await t.looks(`!document.querySelector('.talk-step.on')`,'quiet');await t.wait(400);await t.shot('calm');
  // At rest: no picture is drawn but his blinks
  await page.evaluate(()=>{ROBOT_LOOKS.blink_every=[1e6,2e6];mood.eyes.pose('read')});await t.pose('calm');await t.wait(700);assert.equal(await t.drawn(1500),0,'nothing changes, nothing is drawn');
  // He searches: along the lines. He compares: left and right. Each only as long as its step
  await t.step('search');await t.pose('search');const seen=new Set;for(let i=0;i<14;i++){seen.add((await t.look()).join());await t.wait(200)}assert.ok([...seen].some(x=>x.startsWith('-0.9'))&&[...seen].some(x=>x.startsWith('0.9')),'along a line: '+[...seen].join(' '));await t.shot('search');
  await t.step('compare');await t.pose('compare');await t.looks(`${AT}[0]<-.8`,'left');await t.wait(300);await t.shot('compare-left');await t.looks(`${AT}[0]>.8`,'right');await t.wait(300);await t.shot('compare-right');
  await t.step('read');await t.pose('read');await t.step('');await t.pose('calm');await t.looks(`${AT}.join()==='0,0'`,'back in the middle');
  // From pose to pose by whole pictures of him, through calm, with a small dip: never two through each other, which shows an arm twice
  const went=await page.evaluate(async()=>{const c=document.querySelector('.mood-robot'),x=c.getContext('2d'),clear=x.clearRect,draw=x.drawImage,out={names:[],bodies:[],most:0,faded:false,dips:0,cut:0};let bodies=0;
   x.clearRect=(...a)=>{bodies=0;if(x.getImageData(0,267,320,1).data.some(v=>v))out.cut++;return clear.apply(x,a)};x.drawImage=(...a)=>{const did=a[0].src?.includes('robot-did'),cell=did&&a[1]/320;if(a[0] instanceof Image&&!(cell>=3&&cell<9)){out.most=Math.max(out.most,++bodies);const b=did?cell:'his own';if(out.bodies.at(-1)!==b)out.bodies.push(b)}out.faded||=x.globalAlpha<1;return draw.apply(x,a)};
   const was=c.animate;c.animate=(...a)=>{out.dips++;return was.apply(c,a)};const seen=new MutationObserver(()=>{if(out.names.at(-1)!==c.dataset.now)out.names.push(c.dataset.now)});seen.observe(c,{attributes:true,attributeFilter:['data-now']});
   clearTimeout(mood.timer);mood.timer=1;for(const p of ['listen','read','done','calm']){const t0=Date.now();while(!mood.eyes.pose(p)&&Date.now()-t0<3000)await new Promise(r=>setTimeout(r,20));await new Promise(r=>setTimeout(r,1100))}
   seen.disconnect();delete x.clearRect;delete x.drawImage;delete c.animate;talk.pose=null;mood.timer=0;moodGo();return out});
  assert.deepEqual([went.most,went.faded],[1,false],'one whole picture at a time');assert.ok(went.dips>=3,'a dip on the way');
  const pictures=went.names.filter((x,i)=>!/^robot-listen([4-9]|1\d)$/.test(x)).join(' ');assert.ok(pictures.includes('robot-listen2 robot-listen1 robot-listen0 mood-ways0 mood-ways6 mood-ways7 mood-ways8 work-read0'),'by its own pictures, through calm: '+pictures);assert.match(pictures,/mood-ways0 robot-did1 mood-ways0$/);
  // The check comes with a jump: his arm goes up, the original picture takes over at the top and stays until the jump back, and no foot goes through the floor
  assert.deepEqual(went.bodies,['his own',9,10,1,10,9,'his own']);assert.equal(went.cut,0,'no foot cut off');await t.pose('calm');
  // A tap: a blink and a small hop, and no more
  await page.evaluate(()=>{window.__hops=0;const c=document.querySelector('.mood-robot'),was=c.animate;c.animate=(...a)=>{if(!String(a[0][1].transform).includes('scale'))__hops++;return was.apply(c,a)}});await page.tap('.mood-talk');assert.equal(await page.evaluate(()=>__hops),1);await t.wait(500);
  // They speak: his hand goes behind his ear, and he nods on a loud word, not on every one
  await page.evaluate(()=>{__level=.5});await t.say('input_audio_buffer.speech_started');await t.pose('listen');await t.wait(1200);assert.equal(await page.evaluate(()=>__hops),2,'one nod');await t.shot('listen');await page.evaluate(()=>{__level=0});
  await t.say('input_audio_buffer.speech_stopped');await t.pose('calm');
  // They talk over him: his mouth is closed in the very frame, then he looks up, then he listens
  await t.say('output_audio_buffer.started');await t.pose('speak');await t.wait(500);
  const cut=await page.evaluate(()=>{const c=document.querySelector('.mood-robot'),at=()=>{const d=c.getContext('2d').getImageData(140,128,40,30).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i]>200&&d[i+1]<165&&d[i+2]<110)n++;return n};
   __say({type:'input_audio_buffer.speech_started'});const before=c.dataset.now;__say({type:'output_audio_buffer.cleared'});return [before,c.dataset.now,at()]});
  assert.match(cut[0],/^mood-speak/);assert.equal(cut[1],'mood-speak2');assert.ok(cut[2]<12,'his mouth is closed: '+cut[2]);
  await t.looks(`${AT}[1]===-1&&document.querySelector('.mood-robot').dataset.pose==='calm'`,'up at them');await t.wait(260);await t.shot('up');await t.pose('listen');await t.say('input_audio_buffer.speech_stopped');await t.pose('calm');await t.looks(`${AT}.join()==='0,0'`,'rests again');
  // A draft comes: he looks at it, and then keeps his eyes on its button
  await t.add(line(2,'machine','Here is the message to Dana.',{cards:[ID]}),todo());await page.waitForSelector('.chat-result.current button.primary');await t.looks(`${AT}.some(x=>Math.abs(x)>.2)`,'at the draft');await t.wait(2200);
  const way=await page.evaluate(()=>{const b=[...document.querySelectorAll('.chat-result.current button.primary')].at(-1).getBoundingClientRect(),c=document.querySelector('.mood-robot').getBoundingClientRect();return [b.left+b.width/2-c.left-c.width/2,b.top+b.height/2-c.top-c.height*124/268]}),look=await t.look();
  assert.ok(way[0]*look[0]+way[1]*look[1]>0,`to its button: ${way} ${look}`);assert.ok(await t.drawn(1200)===0,'and keeps still');await t.shot('draft');
  // Gone: back in the middle
  await t.add(line(3,'machine','Sent.'),{...todo(),status:'done',next_actions:[]});await t.looks(`${AT}.join()==='0,0'`,'nothing to look at');
  // Out of sight nothing runs
  await t.step('search');await t.pose('search');await page.evaluate(()=>{document.querySelector('.mood-robot').style.cssText='position:fixed;top:-900px'});await t.wait(400);assert.equal(await t.drawn(900),0,'off the screen');await t.context.close()}
 // To look at by eye: both widths, light and dark
 if(SHOTS)for(const width of [390,1440])for(const colorScheme of ['light','dark']){const t=await open({robot_alive:true},{viewport:{width,height:844},isMobile:width<500,colorScheme}),at=`${SHOTS}/page-${width}-${colorScheme}`;
  await t.say('input_audio_buffer.speech_started');await t.pose('listen');await t.page.screenshot({path:at+'-listen.png'});await t.say('input_audio_buffer.speech_stopped');for(const p of ['on','done','yes']){await t.page.evaluate(async p=>{clearTimeout(mood.timer);mood.timer=1;while(!mood.eyes.pose(p))await new Promise(r=>setTimeout(r,20));await new Promise(r=>setTimeout(r,1500))},p);await t.page.screenshot({path:`${at}-${p}.png`})}await t.page.evaluate(()=>{talk.pose=null;mood.timer=0;moodGo()});await t.step('search');await t.pose('search');await t.wait(400);await t.page.screenshot({path:at+'-search.png'});
  await t.step('');await t.add(line(2,'machine','Here is the message to Dana.',{cards:[ID]}),todo());await t.pose('calm');await t.wait(2600);await t.page.screenshot({path:at+'-draft.png'});await t.context.close()}
 // Less motion: a still of the same pose and look
 {const t=await open({robot_alive:true},{reducedMotion:'reduce'});await t.step('compare');await t.pose('compare');await t.wait(200);assert.deepEqual(await t.look(),[-.9,0]);assert.equal(await t.drawn(1500),0,'a still');
  await t.say('output_audio_buffer.started');await t.pose('speak');await t.page.evaluate(()=>{__say({type:'input_audio_buffer.speech_started'});__say({type:'output_audio_buffer.cleared'})});await t.looks(`${AT}[1]===-1`,'up');await t.pose('listen');await t.shot('still-listen');await t.context.close()}
 // Off: as before, and his pictures aren't asked for; a search is shown as reading, a comparison as thinking
 {const t=await open({}),got=[];t.page.on('request',r=>got.push(r.url()));await t.step('search');await t.page.waitForFunction(()=>document.querySelector('.mood-robot').dataset.now?.startsWith('work-read'));await t.step('compare');await t.page.waitForFunction(()=>document.querySelector('.mood-robot').dataset.now?.startsWith('work-think'));
  assert.ok(!await t.page.evaluate(()=>!!mood.eyes||performance.getEntriesByType('resource').some(r=>r.name.includes('robot-eyes'))));await t.context.close()}
 }else{
  // A short talk, as the page shows it
  mkdirSync(FILM,{recursive:true});const t=await open({robot_alive:true},{viewport:{width:390,height:700}}),{page}=t,cdp=await t.context.newCDPSession(page),frames=[];
  cdp.on('Page.screencastFrame',e=>{frames.push([e.metadata.timestamp,e.data]);cdp.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});
  const words=(role,text)=>page.evaluate(([role,text])=>talkLine(talk,role,text,'i'+Math.random()),[role,text]);
  await t.wait(1600);await cdp.send('Page.startScreencast',{format:'jpeg',quality:80,everyNthFrame:1});await t.wait(900);
  await page.evaluate(()=>{__level=.4});await t.say('input_audio_buffer.speech_started');await t.wait(2600);await page.evaluate(()=>{__level=0});await t.add(line(2,'owner','Did Dana say anything about the room for the offsite?'));await t.say('input_audio_buffer.speech_stopped');
  await t.step('search');await t.wait(4600);await t.step('compare');await t.wait(3800);await t.step('');await t.say('output_audio_buffer.started');await t.add(line(3,'machine','Yes. Thursday is free for twelve people. There is a smaller room too, which'));await t.wait(2400);
  await page.evaluate(()=>{__say({type:'input_audio_buffer.speech_started'});__say({type:'output_audio_buffer.cleared'})});await t.wait(2700);await t.add(line(4,'owner','No, the big one. Write to her.'));await t.say('input_audio_buffer.speech_stopped');
  await t.step('type');await t.wait(2200);await t.step('');await t.add(line(5,'machine','Here it is.',{cards:[ID]}),todo());await t.wait(3800);await page.tap('.mood-talk');await t.wait(1400);
  await cdp.send('Page.stopScreencast');const list=[];frames.forEach(([at,data],i)=>{const f=`${FILM}/f${String(i).padStart(5,'0')}.jpg`;writeFileSync(f,Buffer.from(data,'base64'));list.push(`file '${f}'\nduration ${((frames[i+1]?.[0]??at+.5)-at).toFixed(4)}`)});
  writeFileSync(FILM+'/list.txt',list.join('\n')+'\n');console.log(frames.length,'frames');await t.context.close()}
 assert.deepEqual(errors,[]);console.log('ok robot eyes');
}finally{await browser.close();server.close()}
