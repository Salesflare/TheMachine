import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
import {settled,waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// The button left of the message box (dashboard/shell-attach.js) in Chat, a to-do's chat and New to-do. On a phone or tablet it is a + with Camera,
// Photos and Files, and the camera is a live view inside the app; on a computer it is a paperclip for the file chooser. Chromium's own fake cameras
// (two of them) stand in for the phone's. Made-up data. SHOT_DIR=<folder> saves pictures (SHOT_LANG=de, SHOT_SCHEME=dark).
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16),SHOTS=process.env.SHOT_DIR,LANG=process.env.SHOT_LANG;
let calls,lines,n;const reset=()=>{calls=[];lines=[];n=0};reset();
const line=x=>lines.push({id:++n,ident:'line-'+n,at:new Date().toISOString(),via:'app',text:'',...x});
const card=()=>({id:ID,title:'Order the shelves',body:'They asked for the sizes.',status:'pending',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1]});
const did={main_chat_view:()=>({lines,older:false,todos:{},thinking:false,working:null,mark:String(n)}),
 main_chat_say:a=>{line({ident:a.id,who:'owner',text:a.text,files:['Photo']});return {ok:true}},
 chat_upload:a=>({id:'cf_'+String(++n).padStart(20,'0'),name:a.name,type:'image/jpeg',size:Buffer.from(a.data,'base64').length}),
 card_chat:()=>({session:false,active:false,cursor:null,items:[{kind:'source',from:'Dana',via:'email',title:'Shelves',text:'Which sizes do you need?',at:Date.now()-6e4}]}),
 talk_status:()=>({ready:true}),talk_start:()=>({id:'feedfeedfeed0001',gpt:true,limit:1800,warn:1740,tools:[],main:true,languages:['en'],notes:{},instructions:'x'}),talk_offer:()=>({sdp:'v=0\r\nanswer\r\n'})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,talk_ready:true,first_name:'Pat',suggestions:[card()],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');calls.push({action:r.action,args:r.args||{}});res.end(JSON.stringify(did[r.action]?.(r.args||{})||{ok:true}));return}
 const cat=/^\/i18n\/([\w-]+)\.json$/.exec(url.pathname);if(cat){res.end(await readFile(new URL(`../i18n/${cat[1]}.json`,import.meta.url)));return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],of=name=>calls.filter(c=>c.action===name).map(c=>c.args);
// Every stream the page opens is kept, to see that it was stopped; the microphone is a silent one, the camera Chromium's fake
const WATCH=()=>{window.cams=[];window.mics=[];window.asks=[];const real=navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);
 navigator.mediaDevices.getUserMedia=async c=>{asks.push(c);if(c.audio&&!c.video){const d=new AudioContext().createMediaStreamDestination();mics.push(d.stream);return d.stream}if(window.refuse)throw new DOMException('No','NotAllowedError');const s=await real(c);cams.push(s);return s};
 window.RTCPeerConnection=class{constructor(){this.connectionState='new';this.iceGatheringState='complete'}addTrack(){}async getStats(){return new Map()}
  createDataChannel(){return this.dc={readyState:'connecting',send(){},close(){this.readyState='closed'}}}async createOffer(){return {type:'offer',sdp:'v=0\r\n'}}async setLocalDescription(d){this.localDescription=d}
  async setRemoteDescription(){setTimeout(()=>{this.connectionState='connected';this.dc.readyState='open';this.dc.onopen?.();this.dc.onmessage({data:'{"type":"session.started"}'})},30)}close(){this.connectionState='closed'}}};
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-fake-device-for-media-stream=device-count=2','--autoplay-policy=no-user-gesture-required']});
const open=async({width=390,height=844,allow=true,before}={})=>{reset();const phone=width<900||height<500;
 const context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',deviceScaleFactor:SHOTS?3:1,colorScheme:process.env.SHOT_SCHEME||'light',permissions:allow?['camera']:[]});
 await context.addInitScript(WATCH);if(before)await context.addInitScript(before);const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'#chat');await page.waitForSelector('#mc-input');
 if(LANG)await page.evaluate(async l=>i18nUse(l,await(await fetch('i18n/'+l+'.json')).json()),LANG);
 return {context,page,press:q=>phone?page.tap(q):page.click(q),shot:async name=>{if(!SHOTS)return;await page.waitForFunction(()=>document.getAnimations().every(a=>a.playState!=='running'||a.effect.getComputedTiming().endTime===Infinity));await screenshot(page,`${SHOTS}/${name}-${width}-${process.env.SHOT_SCHEME||'light'}${LANG?'-'+LANG:''}.png`)}}};
const live=page=>page.waitForSelector('#attach-camera .at-shoot:not([disabled])');
const gone=page=>page.waitForSelector('#attach-camera',{state:'detached'});
const running=page=>page.evaluate(()=>cams.flatMap(s=>s.getTracks()).filter(t=>t.readyState==='live').length);
const camera=async(page,press,button='[data-mc-attach]')=>{await press(button);await press('#attach-menu [data-at=camera]')};
try{
 // A computer keeps its paperclip and one press for the file chooser
 {const {context,page,press,shot}=await open({width:1440,height:900});const chooser=page.waitForEvent('filechooser');await press('[data-mc-attach]');
  assert.ok((await chooser).isMultiple());assert.equal(await page.locator('#attach-menu').count(),0);assert.ok(await page.evaluate(()=>document.querySelector('[data-mc-attach] path').getAttribute('d')!=='M12 5v14M5 12h14'));await shot('chat');await context.close()}

 {const {context,page,press,shot}=await open();
  // The menu: right over its button, big enough to press, closed by a tap beside it, Esc and a phone's back
  assert.equal(await page.evaluate(()=>document.querySelector('[data-mc-attach] path').getAttribute('d')),'M12 5v14M5 12h14','a + where it opens the menu');
  await press('[data-mc-attach]');await page.waitForSelector('#attach-menu[open]');await shot('menu-chat');
  const at=await page.evaluate(()=>{const r=e=>e.getBoundingClientRect(),m=r(document.querySelector('#attach-menu')),b=r(document.querySelector('[data-mc-attach]'));return {over:b.top-m.bottom,left:Math.abs(m.left-b.left),inside:m.left>=8&&m.right<=innerWidth-8,rows:[...document.querySelectorAll('#attach-menu button')].map(x=>r(x).height)}});
  assert.ok(at.over>8&&at.over<24&&at.left<12&&at.inside,JSON.stringify(at));assert.ok(at.rows.length===3&&at.rows.every(h=>h>=44));
  await page.touchscreen.tap(350,200);await page.waitForSelector('#attach-menu',{state:'detached'});
  await press('[data-mc-attach]');await page.keyboard.press('Escape');await page.waitForSelector('#attach-menu',{state:'detached'});
  await press('[data-mc-attach]');await page.goBack();await page.waitForSelector('#attach-menu',{state:'detached'});assert.equal(await page.isVisible('#mc-input'),true,'back closes the menu only');
  // Photos: pictures only, several at once; Files: as ever
  await press('[data-mc-attach]');let chooser=page.waitForEvent('filechooser');await press('#attach-menu [data-at=photos]');let c=await chooser;assert.ok(c.isMultiple());
  assert.equal(await c.element().getAttribute('accept'),'image/png,image/jpeg,image/gif,image/webp');await c.setFiles([{name:'IMG_1.jpg',mimeType:'image/jpeg',buffer:Buffer.from('x')}]);await page.waitForSelector('#mc-tray .chat-att:not(.up)');
  await press('#mc-tray .chat-att-x');
  await press('[data-mc-attach]');chooser=page.waitForEvent('filechooser');await press('#attach-menu [data-at=files]');c=await chooser;assert.equal(await c.element().getAttribute('id'),'mc-file');
  // Camera: video only, the rear one first; two pictures, each in the tray, then ✓
  calls.length=0;await camera(page,press);await live(page);await shot('camera');
  const ask=await page.evaluate(()=>asks.at(-1));assert.equal(!!ask.audio,false,'no sound');assert.equal(ask.video.facingMode.ideal,'environment');
  const box=await page.evaluate(()=>{const r=document.querySelector('#attach-camera').getBoundingClientRect();return {top:r.top/innerHeight,bottom:innerHeight-r.bottom,wide:r.width/innerWidth,ratio:r.width/r.height}});
  assert.ok(box.top>.2&&box.bottom>=0&&box.bottom<20&&box.wide>.9,'over the lower part: '+JSON.stringify(box));
  await press('#attach-camera .at-shoot');await page.waitForSelector('#attach-camera .at-shots img');await press('#attach-camera .at-shoot');await page.waitForFunction(()=>document.querySelectorAll('#attach-camera .at-shots img').length===2);
  assert.equal(await running(page),1,'still on for the next one');await shot('camera-two');
  // The other camera: the first one stops
  await press('#attach-camera .at-flip');await page.waitForFunction(()=>cams.length===2);await live(page);assert.equal(await page.evaluate(()=>asks.at(-1).video.facingMode.ideal),'user');assert.equal(await running(page),1);
  await press('#attach-camera .at-x');await gone(page);assert.equal(await running(page),0,'closing stops it');
  await settled(()=>of('chat_upload').length,2);await page.waitForFunction(()=>document.querySelectorAll('#mc-tray .chat-att.img:not(.up)').length===2);await shot('tray');
  const [up]=of('chat_upload');assert.match(up.name,/^IMG_\d{8}_\d{6}\.jpg$/);
  // The picture is what the view showed: its shape, and nothing beside it
  const size=await page.evaluate(async d=>{const b=await createImageBitmap(await(await fetch('data:image/jpeg;base64,'+d)).blob());return b.width/b.height},up.data);assert.ok(Math.abs(size-box.ratio)<.02,`${size} against ${box.ratio}`);
  assert.equal(of('main_chat_say').length,0,'nothing is sent by itself');
  await press('#mc-tray .chat-att-x');await waitForAction(calls,'chat_file_remove');assert.equal(await page.locator('#mc-tray .chat-att').count(),1);
  // Room for four more: the last one closes the camera
  await camera(page,press);await live(page);for(let i=0;i<4;i++)await press('#attach-camera .at-shoot');await gone(page);assert.equal(await running(page),0);await page.waitForFunction(()=>document.querySelectorAll('#mc-tray .chat-att:not(.up)').length===5);
  await camera(page,press);await page.waitForFunction(()=>document.querySelector('#toast').textContent.includes('5'));assert.equal(await page.locator('#attach-camera').count(),0);
  await press('[data-mc-send]');await waitForAction(calls,'main_chat_say');assert.equal(of('main_chat_say')[0].files.length,5);
  // The page goes to the background, Esc, back, a tap beside it, and the camera taken away: each stops it at once
  for(const how of ['hidden','Escape','back','beside','ended']){await camera(page,press);await live(page);assert.equal(await running(page),1);
   if(how==='hidden')await page.evaluate(()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'));if(cams.at(-1).active)throw Error('still on');delete document.hidden});
   else if(how==='Escape')await page.keyboard.press('Escape');else if(how==='back')await page.goBack();else if(how==='beside')await page.touchscreen.tap(195,270);
   else await page.evaluate(()=>{const [t]=cams.at(-1).getTracks();t.dispatchEvent(new Event('ended'))});
   await gone(page);assert.equal(await running(page),0,how)}
  // Closed before the camera came: it stops as it comes
  await page.evaluate(()=>{const real=navigator.mediaDevices.getUserMedia;navigator.mediaDevices.getUserMedia=async c=>{await new Promise(r=>{window.letCome=r});navigator.mediaDevices.getUserMedia=real;return real(c)}});
  const before=await page.evaluate(()=>cams.length);await camera(page,press);await page.waitForFunction(()=>!!window.letCome);await press('#attach-camera .at-x');await gone(page);await page.evaluate(()=>letCome());await page.waitForFunction(n=>cams.length>n,before);await settled(()=>running(page),0);
  await context.close()}

 // No live view: the phone's own camera, without a word in between. Refused now, refused before, one of our apps from before it could, no camera at all
 for(const [why,o] of Object.entries({refused:{before:()=>{window.refuse=true}},denied:{allow:false,before:()=>{navigator.permissions.query=async()=>({state:'denied'})}},app:{before:()=>{window.machinePhone={}}},none:{before:()=>{Object.defineProperty(navigator,'mediaDevices',{value:undefined})}}})){
  const {context,page,press}=await open(o);const chooser=page.waitForEvent('filechooser');await camera(page,press);const c=await chooser;
  assert.deepEqual([await c.element().getAttribute('capture'),await c.element().getAttribute('accept'),c.isMultiple()],['environment','image/*',false],why);assert.equal(await page.locator('#attach-camera[open]').count(),0);
  if(why!=='refused'&&why!=='none')assert.equal(await page.evaluate(()=>asks.length),0,why+': not asked');
  await c.setFiles([{name:'image.jpg',mimeType:'image/jpeg',buffer:Buffer.from('x')}]);await page.waitForSelector('#mc-tray .chat-att:not(.up)');assert.equal((await page.textContent('#toast')).trim(),'',why);await context.close()}
 // The app that says it can gets the live view
 {const {context,page,press}=await open({before:()=>{window.machinePhone={camera:true}}});await camera(page,press);await live(page);await context.close()}
 // After a No there, the phone's own camera is closed to it too: where to turn it on
 {const {context,page,press,shot}=await open({before:()=>{window.refuse=true;window.machinePhone={camera:true,settings:async()=>{window.went=true}}}});await camera(page,press);await page.waitForSelector('.at-own',{state:'visible'});await shot('camera-off');
  assert.equal(await page.isVisible('.at-shoot'),false);await press('.at-own');await gone(page);assert.equal(await page.evaluate(()=>window.went),true);await context.close()}
 // A No that came too long after the press for the browser to open anything by itself: one button
 {const {context,page,press,shot}=await open({before:()=>{window.refuse=true;Object.defineProperty(navigator,'userActivation',{value:{isActive:false}})}});await camera(page,press);await page.waitForSelector('.at-own',{state:'visible'});await shot('camera-own');
  const chooser=page.waitForEvent('filechooser');await press('.at-own');await chooser;await gone(page);await context.close()}

 // The same menu and camera in a to-do's chat and in New to-do, over its window
 {const {context,page,press,shot}=await open();await page.evaluate(id=>{location.hash='chat='+id},ID);await page.waitForSelector('[data-chat-attach]');
  await press('[data-chat-attach]');await page.waitForSelector('#attach-menu[open]');await shot('menu-todo');await press('#attach-menu [data-at=camera]');await live(page);await press('#attach-camera .at-shoot');await page.waitForSelector('.at-shots img');await press('#attach-camera .at-x');await gone(page);
  await page.waitForSelector('#chat-tray .chat-att.img:not(.up)');assert.equal(of('chat_upload')[0].suggestion_id,ID);assert.equal(await running(page),0);
  // Going to another to-do closes it, so no picture lands there
  await camera(page,press,'[data-chat-attach]');await live(page);await page.evaluate(()=>{location.hash='chat'});await gone(page);assert.equal(await running(page),0);
  await page.evaluate(()=>ncOpen());await page.waitForSelector('#new-card[open]');await press('#nc-attach');await page.waitForSelector('#attach-menu[open]');await shot('menu-new');
  await press('#attach-menu [data-at=camera]');await live(page);await shot('camera-new');await press('#attach-camera .at-shoot');await page.waitForSelector('.at-shots img');await press('#attach-camera .at-x');await gone(page);
  await page.waitForSelector('#nc-tray .chat-att.img:not(.up)');assert.equal(await page.isVisible('#new-card'),true);await shot('new');await context.close()}

 // On its side the view and its buttons stay on the screen
 {const {context,page,press,shot}=await open({width:844,height:390});await camera(page,press);await live(page);await shot('camera-side');
  assert.ok(await page.evaluate(()=>{const r=document.querySelector('#attach-camera').getBoundingClientRect(),b=document.querySelector('.at-shoot').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&b.top>=r.top&&b.bottom<=r.bottom}));await context.close()}

 // While they talk: the microphone stays on and the talk goes on; the picture goes as a message, answered in writing
 {const {context,page,press}=await open();await press('#main-chat [data-talk-main]');await page.waitForFunction(()=>talk?.state==='live');
  await camera(page,press);await live(page);await press('#attach-camera .at-shoot');await page.waitForSelector('.at-shots img');await press('#attach-camera .at-x');await gone(page);
  assert.deepEqual(await page.evaluate(()=>[talk?.state,mics.at(-1).getAudioTracks().every(t=>t.readyState==='live'&&t.enabled&&!t.muted),mics.length]),['live',true,1]);
  await page.waitForSelector('#mc-tray .chat-att:not(.up)');await page.fill('#mc-input','What does this say?');await press('[data-mc-send]');const said=await waitForAction(calls,'main_chat_say');
  assert.equal(said.args.text,'What does this say?');assert.equal(said.args.files.length,1);assert.equal(await page.evaluate(()=>talk?.state),'live');await context.close()}
 assert.deepEqual(errors,[]);console.log('ok attach menu and camera')}finally{await browser.close();server.close()}
