import assert from 'node:assert/strict';
import {mkdirSync,readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {chromium} from './browser.mjs';
import {dashboardPage} from './dashboard-page.mjs';

const dashboard=await dashboardPage(),shots=process.env.CONVERSATION_BOTTOM_SHOTS;
if(shots)mkdirSync(shots,{recursive:true});
const at=i=>new Date(Date.UTC(2026,11,10,10,i)).toISOString();
const photo=i=>({id:'wp_'+String(i).repeat(20),...(i===3?{width:600,height:400}:{})});
const chat=(i,body=`Message ${i}`,pic)=>({event_id:i,kind:'WhatsApp',chat:'Garden group',body,from:i%2?'Reader':'You',occurred_at:at(i),photo:pic});
const mail=(i,body)=>({event_id:i,kind:'email',title:'The room booking',body,from:'Reader',occurred_at:at(i)});
const chatHistory=Array.from({length:30},(_,i)=>chat(i+1,undefined,i>=27?photo(i-26):undefined));
const last=chatHistory.at(-1),letter=mail(50,Array(30).fill('The room is ready for the booking.').join('\n\n'));
const row=(o,channel,reply=true)=>({id:o.event_id,thread:String(o.event_id),who:o.chat||o.from,what:o.body,at:o.occurred_at,channel,reply,kind:channel==='email'?'gmail.message':'whatsapp.message'});
let arrivals=[],delay=()=>0;
const locale={locale:'en-US',region:'US',language:'en',language_set:true,languages:{en:'English'}};
const status={inbox:true,suggestions:[],promises:[],connectors:[],decisions:[],analyses:[],deliveries:[],check:{},fleet:{on:false},locale};
const originals=(first,before)=>({originals:[first],around:{event_id:first.event_id,before,after:[],earlier:false}});
const assets={'/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2',
 '/brand/avatar.png':'app-icon-192.png'};
const server=createServer(async(req,res)=>{
 const u=new URL(req.url,'http://fixture.invalid'),event=+u.searchParams.get('event');
 const json=value=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(value))};
 if(u.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(u.pathname==='/api/status')return json(status);
 if(u.pathname==='/api/inbox')return json({items:[row(last,'whatsapp'),row(letter,'email')],next:null});
 if(u.pathname==='/api/originals'){
  if(u.searchParams.has('after'))return json({after:arrivals.filter(o=>o.kind===(event===50?'email':'WhatsApp')&&o.event_id>+u.searchParams.get('after'))});
  return json(event===50?originals(letter,[mail(49,'Could we book a room?')]):originals(last,chatHistory.slice(0,-1)));
 }
 if(u.pathname==='/api/action'&&req.method==='POST'){
  let raw='';for await(const chunk of req)raw+=chunk;
  const {action,args}=JSON.parse(raw);
  if(action!=='message_reply'){res.statusCode=400;return json({error:'Not available in the fixture'})}
  return json({kind:args.event===50?'email':'whatsapp',to:'Reader',from:'owner@example.com',group:['Reader','Guest'],people:{to:['reader@example.com'],cc:[]}});
 }
 if(u.pathname==='/api/whatsapp-photo'){
  const i=+u.searchParams.get('id').slice(-1);
  // A synthetic PNG generated in the browser before the test. Delay only the media responses.
  return setTimeout(()=>{res.setHeader('Content-Type','image/png');res.setHeader('Cache-Control','no-store');res.end(png)},delay(i));
 }
 if(assets[u.pathname]){const asset=assets[u.pathname];res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');
  return res.end(readFileSync(new URL('../brand/'+asset,import.meta.url)))}
 if(u.pathname.startsWith('/brand/logos/mono/')){try{res.setHeader('Content-Type','image/svg+xml');
  return res.end(readFileSync(new URL('../dashboard/logos/mono/'+u.pathname.split('/').at(-1),import.meta.url)))}catch{}}
 json({});
});
let png,browser;
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const url=`http://127.0.0.1:${server.address().port}/`;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]]){
  const context=await browser.newContext({viewport:{width,height},locale:'en-US'});
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.clock.install({time:Date.parse(at(0))});
  await page.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  png??=Buffer.from(await page.evaluate(()=>{const c=document.createElement('canvas');c.width=600;c.height=400;const g=c.getContext('2d');
   g.fillStyle='#668a69';g.fillRect(0,0,600,400);g.fillStyle='#d1d9bc';g.fillRect(60,50,480,300);return c.toDataURL().split(',')[1]}),'base64');
  const sc=page.locator('#send-ctx'),chatRow=page.locator('#ib-list [data-ib-event="30"]'),pill=sc.getByRole('button',{name:'New messages'});
  const pos=()=>sc.evaluate(s=>({top:s.scrollTop,gap:s.scrollHeight-s.scrollTop-s.clientHeight}));
  const loaded=i=>page.waitForFunction(i=>document.querySelector(`#send-ctx img[src$="${String(i).repeat(20)}"]`)?.naturalWidth>0,i);
  const frame=()=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
  const shot=name=>shots&&page.screenshot({path:`${shots}/${name}-${width}x${height}.png`});
  const inbox=async()=>{await page.waitForFunction(()=>state?.inbox);await page.locator('#tab-inbox').evaluate(b=>b.click())};
  const open=async()=>{await chatRow.click();await sc.getByText('Message 30',{exact:true}).waitFor()};
  arrivals=[];delay=i=>i===1?300:1500;
  await page.goto(url);await inbox();await open();
  const sized=sc.locator('img[width="600"]');
  assert.ok(await sized.evaluate(img=>{const {width,height}=img.getBoundingClientRect();return width>100&&Math.abs(height-width*2/3)<1}),'a known ratio reserves space');
  for(const i of [1,2,3]){await loaded(i);await frame();assert.ok((await pos()).gap<=1,`pinned after image ${i} at ${width}×${height}`)}
  await shot('pinned');
  arrivals=[chat(32,'The sent message came through')];
  await page.clock.fastForward(30000);await sc.locator('.me').getByText('The sent message came through').waitFor();
  assert.ok((await pos()).gap<=1,'sent echo at the bottom');assert.equal(await pill.count(),0);

  // Reopen in a fresh page so a photo still has to arrive while the reader is up.
  arrivals=[];await page.reload();if(width<900)await inbox();
  if(width<900)await open();else await sc.getByText('Message 30',{exact:true}).waitFor();
  await loaded(1);
  await sc.evaluate(s=>{s.scrollTop=Math.max(1,s.scrollTop-300)});
  await frame();const before=await pos();
  assert.ok(before.gap>=100,'scrolled away before the slow photo arrived');
  await loaded(2);await frame();
  assert.equal((await pos()).top,before.top,'growth below the reader leaves the scroll position alone');
  assert.equal(await pill.count(),0,'media alone is not a new message');
  arrivals=[chat(31,'A new message arrived')];
  await page.clock.fastForward(30000);await pill.waitFor();
  assert.equal((await pos()).top,before.top,'arrival does not move the reader');
  await shot('new-messages');await pill.click();await frame();
  assert.ok((await pos()).gap<=1,'the pill jumps to the newest message');assert.equal(await pill.count(),0);
  const dialog=page.locator('#send-dialog'),mailRow=page.locator('#ib-list [data-ib-event="50"]');
  if(width<900){await dialog.evaluate(d=>d.close());await sc.waitFor({state:'detached'})}
  await mailRow.click();await dialog.locator('#send-thread .reply-last .email-text').waitFor();
  const emailGap=()=>dialog.evaluate(d=>d.scrollHeight-d.scrollTop-d.clientHeight);
  // an email opens as Gmail's: the newest message's top under the head, also after its body is drawn
  await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
  await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return Math.abs(d.querySelector('#send-thread .reply-last').getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom)<=1&&d.scrollTop>0});
  assert.ok(await emailGap()>100,'the long newest email is read from its top');
  // the reader scrolls up (a real wheel: that ends the top-keeping)
  const box=await dialog.boundingBox(),opened=await dialog.evaluate(d=>d.scrollTop);
  await page.mouse.move(box.x+box.width/2,box.y+box.height/2);await page.mouse.wheel(0,-150);
  await page.waitForFunction(at=>document.querySelector('#send-dialog').scrollTop<at,opened);
  let emailTop;do{emailTop=await dialog.evaluate(d=>d.scrollTop);await frame()}while(emailTop!==await dialog.evaluate(d=>d.scrollTop));
  arrivals=[mail(51,'Can we add one more seat?')];await page.clock.fastForward(30000);
  const mailPill=dialog.getByRole('button',{name:'New messages'});await mailPill.waitFor();
  assert.equal(await dialog.evaluate(d=>d.scrollTop),emailTop,'email stays on the part being read');
  await shot('email-new-messages');
  await mailPill.click();assert.ok(await emailGap()<=1,'email pill jumps to the end');
  await dialog.locator('.reply-last').getByText('Can we add one more seat?').waitFor();
  await shot('email-newest');
  assert.deepEqual(errors,[]);
  await context.close();
 }
 console.log('conversation bottom dashboard ok');
}finally{await browser?.close();server.close()}
