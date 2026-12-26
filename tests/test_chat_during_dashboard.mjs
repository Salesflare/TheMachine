import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A message sent while The Machine works on the to-do (flag steering). Send stays, Stop stands beside it, quieter. A message
// not read yet waits at the end of the chat, under what it is doing, with one quiet label; only the Machine says it was
// read, and it then stands where it was read. Several wait in the order they were said, the label once under the last of them. Offline it waits on the device.
// The run may end just as one is sent: the page follows what the Machine says. Without the flag all is as before.
// The server here stands in for the Machine. Made-up data. SHOTS=<folder> saves the pictures.
const raw=await dashboardPage(process.env.PAGE);
const ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),t0=Date.now()-6*60000;
const ASK='Find three landscape architects near Leuven who do small city gardens',DOING='I found eight so far. Checking who has worked on gardens under 100 m².';
let on,active,state,said,live,replies,stops,saveMs,refuse;
const reset=()=>{on=true;active=true;state='';said=[];live={text:DOING};replies=[];stops=0;saveMs=0;refuse=false};reset();
const card=()=>({id:ID,title:'Find a landscape architect for the garden',body:'You want three names to call.',status:'instructions',scope:'personal',created_at:new Date(t0-6e4).toISOString(),event_ids:[1],
 preparation_status:active?'running':'done',preparation_started_at:new Date(t0).toISOString()});
const items=()=>[{kind:'you',text:ASK,at:t0},...said.map(m=>({kind:'you',text:m.text,at:m.at,...(on&&m.steer?{steer:m.steer,...(m.read_at?{read_at:m.read_at}:{})}:{})})),...replies];
const read=()=>{for(const m of said)if(m.steer==='waiting'){m.steer='read';m.read_at=Date.now()}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card()],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},ui_version:'v1'}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');
  if(r.action==='card_chat'){res.end(JSON.stringify({session:true,active,status:state||(active?'running':'done'),cursor:null,items:items(),live:active?live:null,step:null,...(on?{steering:true}:{})}));return}
  if(r.action==='chat_stop'){stops++;active=false;res.end('{}');return}
  if(r.action==='decide'){if(saveMs)await new Promise(x=>setTimeout(x,saveMs));
   if(refuse){res.statusCode=400;res.end(JSON.stringify({error:'That to-do changed. Use its current buttons.'}));return}
   said.push({text:r.args.feedback,at:Date.now(),id:r.args.decision_id,...(active?{steer:'waiting'}:{})});active=true;res.end(JSON.stringify({status:'instructions'}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[],shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
let browser;
const open=async(width=1440,height=900,scheme='light',phone=false,busy=true)=>{
 const context=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'Europe/Brussels',hasTouch:phone,isMobile:phone,colorScheme:scheme,deviceScaleFactor:shots?2:1});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/#chat='+ID);await page.locator('#chat-log '+(busy?'.chat-live':'.chat-msg.you')).first().waitFor();await page.evaluate(()=>document.fonts.ready.then(()=>{}));return page};
const settled=page=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
// The thread as read from top to bottom: own messages (with their label), the live answer, replies
const thread=page=>page.evaluate(()=>[...document.querySelectorAll('#chat-log>.chat-msg:not(.chat-card),#chat-log>.chat-result')].map(n=>n.matches('.chat-live')?'(live)':n.querySelector('.bubble')?.innerText.trim()+(n.querySelector('.chat-noted')?' | '+n.querySelector('.chat-noted').innerText.trim():'')));
const say=async(page,text)=>{await page.locator('#chat-input').fill(text);await page.locator('[data-chat-send]').click()};
const until=(page,want,what)=>page.waitForFunction(w=>JSON.stringify([...document.querySelectorAll('#chat-log>.chat-msg:not(.chat-card),#chat-log>.chat-result')].map(n=>n.matches('.chat-live')?'(live)':n.querySelector('.bubble')?.innerText.trim()+(n.querySelector('.chat-noted')?' | '+n.querySelector('.chat-noted').innerText.trim():'')))===w,JSON.stringify(want),{timeout:15000})
 .catch(async()=>assert.deepEqual(await thread(page),want,what));
const A='Only people who can start before March',B='I already called Steven',U=' | Not read yet';
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 let page=await open();
 // Both buttons are there while it works, before and after typing, and neither moves
 const buttons=()=>page.evaluate(()=>{const f=s=>{const n=document.querySelector(s),b=n.getBoundingClientRect();return {shown:n.checkVisibility(),off:n.disabled,x:Math.round(b.x),bg:getComputedStyle(n).backgroundColor}};return {send:f('[data-chat-send]'),stop:f('[data-chat-stop]')}});
 await page.waitForFunction(()=>document.querySelector('.chat-tools.chat-steers'));
 const empty=await buttons();await page.locator('#chat-input').fill('x');const typed=await buttons();await page.locator('#chat-input').fill('');
 assert.ok(empty.send.shown&&empty.stop.shown&&typed.send.shown&&typed.stop.shown,'Send and Stop are both there');
 assert.ok(empty.send.off&&!typed.send.off&&!empty.stop.off,'Send once there is something to send; Stop always');
 assert.deepEqual([empty.send.x,empty.stop.x],[typed.send.x,typed.stop.x],'typing moves neither');
 assert.equal(await page.locator('#chat-input').getAttribute('placeholder'),'Add something');
 assert.equal(typed.stop.bg,'rgba(0, 0, 0, 0)','Stop is the quieter one');

 // Shown at once, before the Machine has saved it, and never as read; then what the Machine says
 saveMs=1200;await say(page,A);
 assert.deepEqual(await thread(page),[ASK,'(live)',A+U],'at the end, under what it is doing');
 await page.evaluate(()=>chatPoll());assert.deepEqual(await thread(page),[ASK,'(live)',A+U],'also after a read of the chat that doesn’t have it yet');
 saveMs=0;await say(page,B);await until(page,[ASK,'(live)',A+U,B+U],'both wait, in the order they were said');
 for(let n=0;n<100&&said.length<2;n++)await new Promise(r=>setTimeout(r,100));
 assert.deepEqual(said.map(m=>m.text),[A,B]);assert.ok(said.every(m=>/^chat-/.test(m.id)));
 // The Machine reads the first: it takes its place above what it goes on doing; the second still waits
 said[0].steer='read';said[0].read_at=Date.now();await until(page,[ASK,A,'(live)',B+U],'the first is read');
 assert.equal(await page.locator('#chat-log .chat-msg.you',{hasText:A}).getAttribute('aria-live'),'off','a screen reader hears it once, not again as it moves');
 // An answer said between the two stays above the one read later, whatever the order they were sent in
 replies=[{kind:'reply',text:'Five can start in time.',at:Date.now()+50}];said[1].steer='read';said[1].read_at=Date.now()+100;
 await until(page,[ASK,A,'Five can start in time.',B,'(live)'],'each stands where it was read');
 assert.equal(await page.locator('#chat-log .chat-noted').count(),0,'no label left');

 // Stop, with text in the box: the run ends, what was typed stays, and one not read yet still says so
 await say(page,'Budget is 300 an hour');await until(page,[ASK,A,'Five can start in time.',B,'(live)','Budget is 300 an hour'+U]);
 await page.locator('#chat-input').fill('and');await page.locator('[data-chat-stop]').click();
 await until(page,[ASK,A,'Five can start in time.',B,'Budget is 300 an hour'+U],'not read stays not read');
 assert.equal(stops,1);assert.equal(await page.locator('#chat-input').inputValue(),'and');
 assert.ok(await page.locator('[data-chat-send]').isVisible()&&!await page.locator('[data-chat-stop]').isVisible(),'no Stop once nothing runs');
 assert.equal(await page.locator('#chat-input').getAttribute('placeholder'),'Ask or change something');
 await page.context().close();

 // The run ends as the message is on its way: the Machine takes it as the next message, and the page never says it waits
 reset();page=await open();saveMs=600;await say(page,A);active=false;replies=[{kind:'reply',text:'Here are three.',at:Date.now()-1000}];
 await until(page,[ASK,'Here are three.',A,'(live)'],'it carries on with the message');
 // ...or it carries on in the same work, still active
 reset();await page.evaluate(()=>chatPoll());await say(page,B);await until(page,[ASK,'(live)',B+U]);
 replies=[{kind:'reply',text:'Here are three.',at:Date.now()}];read();said[0].read_at+=5;await until(page,[ASK,'Here are three.',B,'(live)'],'read after the answer it had finished');
 // Refused: it leaves the chat and is back in the box
 refuse=true;await say(page,'Never mind');await page.waitForFunction(()=>document.querySelector('#chat-input').value==='Never mind');
 assert.ok(!(await thread(page)).some(x=>x.startsWith('Never mind')));refuse=false;await page.locator('#chat-input').fill('');
 // Offline it waits on the device as any chat message, and goes when back; then it waits to be read
 await page.context().setOffline(true);await say(page,A);await page.locator('#chat-log .outbox-msg').waitFor();
 assert.match(await page.locator('#chat-log .outbox-msg').innerText(),/Sends when you’re back online/);
 await page.context().setOffline(false);await page.evaluate(()=>{outbox.wait=0;return outboxFlush()});
 await until(page,[ASK,'Here are three.',B,'(live)',A+U],'sent once back');
 assert.equal(said.filter(m=>m.text===A).length,1,'once');await page.context().close();

 // Two right after each other while nothing runs: the run about to begin is told both, so neither waits and they keep their
 // order, whatever the Machine says of the first. So too for one left unread by Stop, once a new message begins the next run
 reset();active=false;page=await open(1440,900,'light',false,false);active=true;state='queued';live=null;said=[{text:A,at:t0+1e3,steer:'waiting'},{text:B,at:t0+2e3}];
 await page.evaluate(()=>chatPoll());await until(page,[ASK,A,B,'(live)'],'neither waits before the run begins');
 active=false;state='blocked';said=[{text:A,at:t0+1e3,steer:'waiting'}];await page.evaluate(()=>chatPoll());await until(page,[ASK,A+U],'left unread by Stop');
 saveMs=600;await say(page,B);assert.deepEqual((await thread(page)).filter(x=>x!=='(live)'),[ASK,A,B],'the new one comes after it, also while it is being saved');
 state='queued';await until(page,[ASK,A,B,'(live)']);await page.context().close();

 // Without the flag: Stop in Send's place until something is typed, and no label
 reset();on=false;page=await open();assert.ok(!await page.locator('[data-chat-send]').isVisible()&&await page.locator('[data-chat-stop]').isVisible());
 await page.locator('#chat-input').fill('x');assert.ok(await page.locator('[data-chat-send]').isVisible()&&!await page.locator('[data-chat-stop]').isVisible());
 await say(page,A);await page.waitForFunction(a=>[...document.querySelectorAll('#chat-log .bubble')].some(b=>b.innerText.trim()===a),A);
 await page.evaluate(()=>chatPoll());assert.deepEqual(await thread(page),[ASK,A,'(live)']);assert.equal(await page.locator('.chat-tools.chat-steers').count(),0);await page.context().close();

 // Just started, nothing said yet and an empty box; and What's new's picture (pictures only)
 if(shots)for(const [w,h,phone] of [[390,844,true],[1440,900,false]])for(const scheme of ['light','dark']){
  reset();live=null;said=[{text:A,at:Date.now()-2e3,steer:'waiting'}];page=await open(w,h,scheme,phone);await until(page,[ASK,'(live)',A+U]);await settled(page);
  await page.screenshot({path:`${shots}/during-start-${w}-${scheme}.png`});
  await page.evaluate(()=>{const d=document.createElement('div');d.className='wn-art';d.style.cssText='position:fixed;inset:0;z-index:99;background:var(--surface);display:grid;place-items:center';document.body.append(d);setHTML(d,html`<div id="whats-new"><div class="wn-arts"><div class="wn-art on" style="width:352px"><svg viewBox="0 0 440 180">${raw(WN_ART.addwhile())}</svg></div></div></div>`)});
  await page.screenshot({path:`${shots}/new-${w}-${scheme}.png`});await page.context().close()}
 // Phone and computer, light and dark: nothing cut off or wider than the screen, the label right under its message
 for(const [w,h,phone,tag] of [[390,844,true,'390'],[390,480,true,'390-keyboard'],[1440,900,false,'1440']])for(const scheme of ['light','dark']){
  reset();const at=Date.now();said=[{text:'Use my work email if you write to someone',at:at-9e4,steer:'read',read_at:at-8e4},{text:A,at:at-4e3,steer:'waiting'},{text:B,at:at-2e3,steer:'waiting'}];
  page=await open(w,h,scheme,phone);await until(page,[ASK,said[0].text,'(live)',A+U,B+U]);assert.ok(await page.evaluate(()=>{const i=document.querySelector('#chat-input'),c=document.createElement('canvas').getContext('2d'),s=getComputedStyle(i);c.font=s.font;return c.measureText(i.placeholder).width<=i.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight)}),tag+': the hint fits');
  await page.locator('#chat-input').fill('And no one from');
  if(tag.endsWith('keyboard')){await page.locator('#chat-input').focus();await page.evaluate(()=>{document.body.classList.add('kb-open');chatToEnd()})}
  await settled(page);if(shots)await page.screenshot({path:`${shots}/during-${tag}-${scheme}.png`});
  const m=await page.evaluate(()=>{const r=n=>n.getBoundingClientRect(),last=[...document.querySelectorAll('.chat-unread')].at(-1),b=r(last.querySelector('.bubble')),n=r(last.querySelector('.chat-noted')),box=r(document.querySelector('.chat-compose')),x=r(document.querySelector('[data-chat-stop]')),s=r(document.querySelector('[data-chat-send]'));
   const [u1,u2]=[...document.querySelectorAll('.chat-unread')].map(r);return {between:u2.top-u1.bottom,wide:document.documentElement.scrollWidth<=innerWidth,right:Math.abs(b.right-n.right),gap:n.top-b.bottom,over:n.bottom<=box.top+1,mid:Math.abs((x.top+x.bottom)-(s.top+s.bottom)),size:[x.width,s.width],apart:s.left-x.right,text:r(document.querySelector('#chat-input')).width}});
  assert.ok(m.wide&&m.over,tag+': all on the screen, the last label above the message box '+JSON.stringify(m));
  assert.ok(m.right<=8&&m.gap>=0&&m.gap<=12&&m.between>=6&&m.between<=16,tag+': the label sits under its message, on its side '+JSON.stringify(m));
  assert.equal(await page.evaluate(()=>[...document.querySelectorAll('.chat-unread .chat-noted')].map(n=>n.getBoundingClientRect().width>1).join()),'false,true',tag+': the label shows once, under the last');
  // What a finger hits around each button's middle: 44px of its own each way, and nothing between the two
  if(phone)assert.deepEqual(await page.evaluate(()=>{const mid=s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]},hit=(x,y)=>{const b=document.elementFromPoint(x,y)?.closest('button');return b?.hasAttribute('data-chat-stop')?'stop':b?.hasAttribute('data-chat-send')?'send':b?'other':'none'};
   const around=([x,y])=>[[-21,0],[21,0],[0,-21],[0,21],[-21,-21],[21,21]].map(([a,b])=>hit(x+a,y+b)),st=mid('[data-chat-stop]'),se=mid('[data-chat-send]');
   return [new Set(around(st)),new Set(around(se)),new Set([hit((st[0]+se[0])/2,st[1])])].map(x=>[...x].join())}),['stop','send','none'],tag+': Stop and Send each have 44px, apart');
  assert.ok(m.mid<=1&&m.size[0]===m.size[1]&&m.apart>=4&&m.text>=150,tag+': the two buttons line up, with room to type '+JSON.stringify(m));
  await page.context().close()}
 assert.deepEqual(errors,[]);
 console.log('chat during dashboard ok');
}finally{await browser?.close();server.close()}
