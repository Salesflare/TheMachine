import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Messenger and Instagram chats through the phone's notifications (machine/sources/phone_threads.py): the phone's card
// turns them on in the app on the phone only, and only on a Machine with the flag; an answer that couldn't go out says so
// with the app to open instead, a sent one says where it went. SHOTS=<folder> saves each state.
const dashboard=await dashboardPage();
const at=new Date().toISOString();
const phone={service:'android',email:'',boundary:'personal:phone',group:'other',read_window:{},failures_24h:0,pending:0,poll_seconds:15,card_subtitle:'Personal',
 id:'phone',transport:'app-feed',app:'The Machine',display_name:'phone',card_title:'Moto G',last_success:at,last_sync_signals:4,sync_activity:[],total:80,signals_24h:8,state:'{}',
 phones:[{id:'ph_00000000000000aa',label:'Moto G',last_seen:at,access_off:false,declined:false,chats:false}]};
const without=phone,off={...phone,phone_chats:true},on={...off,phones:[{...phone.phones[0],chats:true}]};
const both={...on,phones:[...on.phones,{...on.phones[0],id:'ph_00000000000000bb',label:'Pixel 9'}]};
const gone='The Messenger notification is gone from your phone, so this answer can’t go out from here. Nothing was sent.';
const todo=(id,kind,status,state)=>({id:id.repeat(16),title:'Answer Sam about lunch',body:'Sam asks if noon works.',scope:'personal',origin:'review',status,created_at:at,updated_at:at,event_ids:[41],
 preparation_result:'Here is the answer.',next_actions:[{kind,revision:'r'+id,label:'Send reply',account_id:'phone',chat_id:'pn:'+id.repeat(32),to_name:'Sam Lee',body:'Noon works, see you there!',max_length:2000,app_url:`https://www.${kind}.com/`,state}]});
const stopped=todo('a','messenger','prepared',{status:'blocked',error:gone});
const sent=todo('b','instagram','completed',{status:'sent',message_id:'instagram:job-1',sent_at:at});
const said=(id,m,text,mine)=>({id,event_id:id,kind:'Messenger',chat:'Sam Lee',title:'Sam Lee',from:mine?'You':'Sam Lee',occurred_at:new Date(Date.now()-m*60000).toISOString(),body:text,
 url:'https://www.messenger.com/',metadata:{chat_name:'Sam Lee',chat_kind:'dm',from_me:mine,sender_display:mine?'You':'Sam Lee'}});
const originals=[said(39,9,'Lunch tomorrow?',false),said(40,8,'Sure! Where?',true),said(41,2,'The place on the corner. Does noon work?',false)];
let connectors=[phone];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const logo=url.pathname==='/brand/avatar.png'?'brand/app-icon-192.png':url.pathname.match(/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png))$/)?.[1];
 if(logo){try{const file=await readFile(new URL('../'+(logo.startsWith('logos/')?'dashboard/':'')+logo,import.meta.url));
  res.setHeader('Content-Type',logo.endsWith('.svg')?'image/svg+xml':'image/png');res.end(file)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const a=JSON.parse(body).action;
  res.end(JSON.stringify(/original|messages/.test(a)?{originals}:a==='connect_sources'?{saveable:true,sources:[]}:{}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[stopped,sent],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],needs_you:[]}));return}
 if(/original|source|conversation/.test(url.pathname)){res.end(JSON.stringify({originals}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,app] of shots?[[390,844,true],[1440,900,false],[1440,700,false]]:[[390,844,true],[1440,900,false]]){
  const context=await browser.newContext({viewport:{width,height},isMobile:app,hasTouch:app,locale:'en-US',
   ...app?{userAgent:'Mozilla/5.0 (Linux; Android 15; Pixel 9) Mobile TheMachineApp/16'}:{}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  if(app)await context.addInitScript(()=>{window.asked=[];window.machinePhone={phoneId:()=>'ph_00000000000000aa',chatState:async()=>sessionStorage.chats||'off',
   settings:async()=>({state:'ok'}),noteState:async()=>'on',callState:async()=>'off',
   chatAccess:async want=>{window.asked.push(want);return sessionStorage.chats=want?'on':'off'}}});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}.png`})};
  const card=page.locator('#connectors article[data-conn="phone"]');
  const open=async c=>{connectors=[c];await page.goto('about:blank');await page.goto(url+'/#connections=other');
   await card.locator('[data-conn-open]').click();await card.locator('.crm-sync-list li').first().waitFor()};
  await open(without);
  assert.equal(await card.getByText('Messenger').count(),0,'without the flag nothing of it shows');
  await open(off);
  assert.equal(await card.locator('[data-phone-chats]').count(),app?1:0,'turned on in the app on the phone only');
  await shot('card-off');
  if(app){
   await card.getByRole('button',{name:'Turn on'}).click();
   await page.waitForFunction(()=>window.asked.length===1);assert.deepEqual(await page.evaluate(()=>window.asked),[true]);
   await page.getByText('Turned on',{exact:true}).waitFor();
  }
  await open(on);
  await card.getByText('Messenger and Instagram chats come in, and answers you approve go out through their notifications.').waitFor();
  assert.equal(await card.getByRole('button',{name:'Turn off'}).count(),app?1:0);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  assert.equal(await card.getByText('Chats also come in from').count(),0);
  await card.scrollIntoViewIfNeeded();await shot('card-on');
  if(app){
   // Two phones: Turn off is this phone's own, and the other one, which still sends, is named
   await open(both);
   await card.getByRole('button',{name:'Turn off'}).click();
   await page.waitForFunction(()=>window.asked.at(-1)===false);
   await card.getByRole('button',{name:'Turn on'}).waitFor();
   await card.getByText('Chats also come in from Pixel 9. Turn it off in the app there.').waitFor();
   await card.scrollIntoViewIfNeeded();await shot('card-two');
   await open({...both,phones:[both.phones[1],{...both.phones[0],chats:false}]});
   await card.getByRole('button',{name:'Turn on'}).waitFor();assert.equal(await card.getByRole('button',{name:'Turn off'}).count(),0);
  }

  // an answer whose notification is gone: said plainly, with Messenger to open instead
  await page.goto('about:blank');await page.goto(url+'/#todo='+stopped.id);
  const task=page.locator('#task-'+stopped.id);await task.waitFor();
  const link=task.locator('a[href="https://www.messenger.com/"]').filter({hasText:'Open Messenger'});
  await link.waitFor();assert.match(await task.innerText(),/is gone from your phone[^]*Nothing was sent/);
  assert.equal(await link.getAttribute('target'),'_blank');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  await link.scrollIntoViewIfNeeded();await shot('stopped');
  // its chat reads like Messenger: the owner's messages on their own side, the app's name and mark on top
  await task.getByText('Read message',{exact:true}).click();
  const viewer=page.locator('#email-dialog[open]');await viewer.getByText('Does noon work?').waitFor();
  assert.ok(await viewer.locator('.convo-im').count(),'bubbles, as in a messenger app');
  assert.match(await viewer.innerText(),/Messenger/);
  await shot('viewer');await page.keyboard.press('Escape');
  assert.match(await page.evaluate(a=>String(actionNote(a.state,a.kind,a)),sent.next_actions[0]),/^Instagram message sent/);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('phone chats dashboard ok');
