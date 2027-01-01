import assert from 'node:assert/strict';
import {mkdirSync,writeFileSync} from 'node:fs';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot where he is small (robot_alive, todos-moods.js smallPut): on the to-dos, in a to-do's chat and in Chat he has the poses he has when large, goes from one to the next
// by whole pictures, blinks, and leans where a look aside can't be seen. All of them on one clock, only those at work and on the screen; a page where none works has no clock, and
// nothing of the page itself changes as he moves. Made-up data. COST=1 prints what 20 working to-dos cost on a slow phone, before and now. SHOT_DIR, FILM: pictures, frames of a film.
const raw=await dashboardPage(process.env.PAGE),SHOTS=process.env.SHOT_DIR,FILM=process.env.FILM,COST=process.env.COST,id=i=>i.toString(16).padStart(2,'0').repeat(8),now=new Date().toISOString();
const TITLES=['Reply to the venue about the offsite','Find who can review the guide','Compare the three offers for chairs','Plan the visit on Tuesday'];
const working=i=>({id:id(i),title:TITLES[i%4]+(i>3?' '+i:''),body:'They ask how many people come.',status:'accepted',scope:'work',created_at:now,event_ids:[1],preparation_status:'running',preparation_started_at:new Date(Date.now()-42e3).toISOString()});
const resting=i=>({id:id(i),title:'Read the notes '+i,body:'From Tuesday.',status:'accepted',scope:'work',created_at:now,event_ids:[1],preparation_status:'done'});
const STEP={search:'Looking through the files',read:'Reading the message',type:'Writing the draft',think:'Thinking…',compare:'Going through what I found'};
let flags,cards,looks={},mainWork=null;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,robot_at_work:true,robot_moods:true,...flags,first_name:'Pat',suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/progress'){const l=looks[url.searchParams.get('id')]||'think';res.end(JSON.stringify({status:'running',steps:[{title:STEP[l],look:l}]}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');res.end(JSON.stringify({main_chat_view:()=>({lines:[{id:1,ident:'line-1',at:now,who:'owner',via:'typed',text:'Did Dana say anything about the room?'}],older:false,todos:{},now:new Date().toISOString(),thinking:mainWork||false,working:mainWork}),
   card_chat:()=>({session:true,active:true,status:'running',cursor:null,live:null,step:{title:STEP[looks[id(0)]||'think'],at:null},items:[{kind:'you',text:'Twelve people',at:Date.now()-42000}]})}[r.action]?.()||{ok:true}));return}
 if(url.pathname.startsWith('/brand/')){try{const f=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage',...(FILM?['--force-device-scale-factor=3']:[])]});
const open=async(list,f={robot_alive:true},more={},hash='#todos')=>{cards=list;flags=f;const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3,locale:'en-US',serviceWorkers:'block',colorScheme:'light',...more}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));page.got=[];page.on('request',r=>page.got.push(r.url()));await page.goto(base+hash);return page};
const alive=(page,sel='.mood-alive .prep-main')=>page.waitForSelector(sel,{timeout:15000});
// Which picture each of them shows, and how far he leans
const at=(page,sel='#suggestions .card .prep-main')=>page.evaluate(sel=>[...document.querySelectorAll(sel)].map(el=>{const s=getComputedStyle(el,'::before'),[x,y]=s.backgroundPosition.split(' ').map(parseFloat),S=ROBOT_LOOKS.small;return {n:Math.round(x/100*(S.across-1))+Math.round(y/100)*S.across,lean:s.transform,move:s.animationName}}),sel);
const wait=(page,ms)=>page.evaluate(ms=>new Promise(r=>setTimeout(r,ms)),ms);
const set=async(page,look,i=0)=>{looks[id(i)]=look;await page.evaluate(([id,x])=>{steps.set(id,[x]);const u=document.querySelector(`[data-steps="${id}"]`);if(u)putIfChanged(u,htmlNodes(stepItems(steps.get(id))))},[id(i),{title:STEP[look],look}])};
try{
 if(!COST&&!FILM){
 {looks={[id(0)]:'search',[id(1)]:'type',[id(2)]:'type'};const page=await open([working(0),working(1),working(2),resting(3)],undefined,{viewport:{width:390,height:1400}});await alive(page);await page.waitForFunction(()=>document.querySelectorAll('#suggestions .card .prep-main li').length>2);
  await page.evaluate(()=>{ROBOT_LOOKS.blink_every=[1e6,2e6];small.next=1e9});await wait(page,500);assert.ok(!page.got.some(x=>/work-\w+-s|mood-s\.webp/.test(x)),'one sheet, not the old ones too');
  let s=await at(page);assert.ok(s[0].n>=30&&s[0].n<42,JSON.stringify(s));assert.ok(s[1].n>=42&&s[1].n<46);assert.equal(s[1].n,s[2].n,'in step');assert.ok(s.every(x=>x.move==='none'),'no second clock');
  if(SHOTS)await page.screenshot({path:SHOTS+'/small-todos.png'});
  // He leans while he searches, and not when he types
  const leans=new Set;for(let i=0;i<10;i++){leans.add((await at(page))[0].lean);await wait(page,170)}assert.ok(leans.size>3,[...leans].join());assert.match((await at(page))[1].lean,/^(none|matrix\(1, 0, 0, 1, 0, 0\))$/);
  // Nothing of the page changes as he moves, so a refresh has nothing to draw again
  const same=await page.evaluate(async()=>{const el=document.querySelector('#suggestions');let n=0;const o=new MutationObserver(l=>{n+=l.filter(m=>!m.target.closest?.('.elapsed')&&m.type==='attributes').length});o.observe(el,{attributes:true,subtree:true,attributeFilter:['style','class']});await new Promise(r=>setTimeout(r,1500));o.disconnect();return n});assert.equal(same,0);
  // To another pose: out by its own pictures, through calm, and in by the other's
  await page.evaluate(()=>{window.__n=[];const was=smallPut;window.__tick=setInterval(()=>{const a=small.play.get(document.querySelector('#suggestions .card .prep-main'));if(a&&__n.at(-1)!==a.n)__n.push(a.n)},4)});await set(page,'type');await wait(page,1100);
  const went=await page.evaluate(()=>{clearInterval(__tick);return __n});assert.match(went.join(),/(^|,)6,5,4,0,7,8,9,4\d/,went.join());
  // Reading looks as searching does, but he stands straight; a blink
  await set(page,'read');await wait(page,900);assert.match((await at(page))[0].lean,/^(none|matrix\(1, 0, 0, 1, 0, 0\))$/);await page.evaluate(()=>{small.next=1;ROBOT_LOOKS.blink_ms=[45,900,950];smallTick()});await wait(page,100);assert.deepEqual((await at(page)).map(x=>x.n),[47,48,48],'eyes closed');await wait(page,1000);
  // Off the screen, and with no one at work: no clock
  await page.evaluate(()=>{document.querySelector('#suggestions').style.marginTop='4000px'});await page.waitForFunction(()=>!small.on.size);await wait(page,50);assert.equal(await page.evaluate(()=>small.timer),0,'off the screen');await page.evaluate(()=>{document.querySelector('#suggestions').style.marginTop=''});await page.waitForFunction(()=>small.timer);
  cards=[resting(0),resting(1),resting(2),resting(3)];await page.evaluate(()=>refresh());await page.waitForFunction(()=>!document.querySelector('#suggestions .prep-main'));await page.evaluate(()=>moodLook());assert.equal(await page.evaluate(()=>small.timer),0,'no one at work');
  // Switched off while the page is open: as before
  cards=[working(0)];flags={};await page.evaluate(()=>refresh());await page.waitForFunction(()=>/work-\w+-s/.test(getComputedStyle(document.querySelector('#suggestions .prep-main')||document.body,'::before').backgroundImage)&&document.documentElement.matches('.aw-on'));await page.context().close()}
 // In a to-do's chat and in Chat
 {looks={[id(0)]:'type'};const page=await open([working(0)],undefined,undefined,'#chat='+id(0));await alive(page,'.mood-alive .chat-prep .prep-main:has([data-look=type])');await wait(page,700);const [s]=await at(page,'#suggestions .chat-prep .prep-main');assert.ok(s.n>=42&&s.n<46,JSON.stringify(s));if(SHOTS)await page.screenshot({path:SHOTS+'/small-chat.png'});await page.context().close()}
 {mainWork={at:now,title:'Searching your messages',look:'search'};const page=await open([],undefined,undefined,'#chat');await alive(page,'.mood-alive #main-chat .prep-main');await wait(page,700);const [s]=await at(page,'#main-chat .prep-main');assert.ok(s.n>=30&&s.n<42,JSON.stringify(s));if(SHOTS)await page.screenshot({path:SHOTS+'/small-main.png'});await page.context().close();mainWork=null}
 // Less motion: a still of the pose
 {looks={[id(0)]:'search'};const page=await open([working(0)],undefined,{reducedMotion:'reduce'});await alive(page);await page.waitForFunction(()=>document.querySelector('.prep-main li')&&small.all.size);await wait(page,600);assert.equal((await at(page))[0].n,30);assert.equal(await page.evaluate(()=>small.timer),0);await page.context().close()}
 }else if(COST){const list=Array.from({length:20},(_,i)=>working(i)),low={},setups={'no robot':{robot_at_work:false,robot_moods:false},before:{},now:{robot_alive:true},'now, none moves':{robot_alive:true}};list.forEach((x,i)=>{looks[x.id]=['search','read','type','think'][i%4]});
  for(let round=0;round<3;round++)for(const [name,f] of Object.entries(setups)){const page=await open(list,f);await page.waitForSelector(f.robot_alive?'.mood-alive .prep-main':f.robot_moods===false?'.prep-main':'.aw-on.aw-go .prep-main');await page.evaluate(()=>{document.querySelector('#suggestions').style.zoom='.13'});await wait(page,2000);
   if(name==='now, none moves')await page.evaluate(()=>{smallTick=()=>{};clearTimeout(small.timer)});const cdp=await page.context().newCDPSession(page);await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});await cdp.send('Performance.enable');await wait(page,1000);
   const m=async()=>Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map(x=>[x.name,x.value])),a=await m();await wait(page,4000);const b=await m(),was=low[name]||{};low[name]=Object.fromEntries(['TaskDuration','ScriptDuration','RecalcStyleDuration','LayoutDuration','RecalcStyleCount'].map(k=>[k,Math.min(was[k]??1e9,Math.round((b[k]-a[k])*(k.endsWith('Count')?1:1000)/4))]));await page.context().close()}
  console.log('20 working to-dos, 19 on the screen, four times as slow; lowest of 3, in ms a second');for(const n in low)console.log(n,JSON.stringify(low[n]))
 }else{mkdirSync(FILM,{recursive:true});const shoot=async(name,page,play)=>{const dir=`${FILM}/${name}`,frames=[],cdp=await page.context().newCDPSession(page);mkdirSync(dir,{recursive:true});cdp.on('Page.screencastFrame',e=>{frames.push([e.metadata.timestamp,e.data]);cdp.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});
   await cdp.send('Page.startScreencast',{format:'jpeg',quality:88,everyNthFrame:1});await play();await cdp.send('Page.stopScreencast');writeFileSync(dir+'/list.txt',frames.map(([t,d],i)=>{const f=`${dir}/f${String(i).padStart(5,'0')}.jpg`;writeFileSync(f,Buffer.from(d,'base64'));return `file '${f}'\nduration ${Math.max(.001,(frames[i+1]?.[0]??t+.4)-t).toFixed(4)}`}).join('\n')+'\n');
   console.log(name,frames.length,JSON.stringify(await page.evaluate(()=>[...document.querySelectorAll('.prep-main')].filter(x=>x.checkVisibility()).map(x=>{const r=x.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(Math.round)}))));await page.context().close()};
  const V={viewport:{width:390,height:400}};looks={[id(0)]:'search',[id(1)]:'type',[id(2)]:'compare'};{const page=await open([working(0),working(1),working(2)],undefined,V);await alive(page);await wait(page,1500);await page.evaluate(()=>document.querySelector('#suggestions .card').scrollIntoView());await shoot('todos',page,async()=>{await wait(page,2500);await set(page,'compare');await wait(page,2200);await set(page,'type');await wait(page,2000)})}
  looks={[id(0)]:'search'};{const page=await open([working(0)],undefined,V,'#chat='+id(0));await alive(page,'.mood-alive .chat-prep .prep-main');await wait(page,1000);await shoot('chat',page,async()=>{for(const l of ['search','compare','type']){await set(page,l);await wait(page,2200)}})}
  {mainWork={at:now,title:'Searching your messages',look:'search'};const page=await open([],undefined,V,'#chat');await alive(page,'.mood-alive #main-chat .prep-main');await wait(page,1000);await shoot('main',page,async()=>{await wait(page,2200);for(const [look,title] of [['compare','Going through what I found: 3 messages'],['type','Writing the draft']]){mainWork={at:now,title,look};await page.evaluate(()=>mcPoll());await wait(page,2200)}})}}
 assert.deepEqual(errors,[]);console.log('ok robot small');
}finally{await browser.close();server.close()}
