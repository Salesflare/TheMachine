import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Other: The Machine app's phone beside the OpenClaw one. Its card is named after the phone's model (as
// names.account_card names it from the phones' labels), never "Android 2". Until a phone has sent anything
// (phone_waiting, phone_app.waiting) it says Waiting for the phone, without a last-24h count, and nothing on the page
// says Connected or asks for help; once heard from it says Connected, and its Recent syncs list only the reads that
// brought something. SHOTS=<folder> saves each state.
const dashboard=await dashboardPage();
const at=new Date().toISOString(),ago=m=>new Date(Date.now()-m*60000).toISOString();
const base={service:'android',email:'',boundary:'personal:phone',group:'other',read_window:{},failures_24h:0,pending:0,poll_seconds:15,card_subtitle:'Personal'};
const openclaw={...base,id:'android',transport:'openclaw-feed',display_name:'Pixel 10 Pro XL',card_title:'Pixel 10 Pro XL',last_success:at,last_sync_signals:4,
 sync_activity:[{at:ago(5),status:'success',signals:4}],total:820,signals_24h:46,state:'{}'};
const phone={id:'ph_00000000000000aa',label:'Pixel 11 Pro XL',last_seen:null,access_off:false,declined:false};
const waiting={...base,id:'phone',transport:'app-feed',app:'The Machine',display_name:'phone',card_title:'Pixel 11 Pro XL',last_success:at,last_sync_signals:null,
 sync_activity:[],total:0,signals_24h:0,phones:[phone],phone_waiting:true,state:'{}'};
const heard={...waiting,phone_waiting:undefined,phones:[{...phone,last_seen:ago(2)}],last_sync_signals:80,total:80,signals_24h:80,
 sync_activity:[{at:ago(2),status:'success',signals:80}]};
// two phones: the card names both, so each row names its own
const two={...heard,card_title:'Pixel 11 Pro XL and Moto G',phones:[heard.phones[0],{...phone,id:'ph_00000000000000ab',label:'Moto G',last_seen:ago(9)}]};
// its calls on too (the phone says so: calls): the same card counts the calls kept (phone_calls.received) apart
const called={...heard,total:110,calls:30,phones:[{...heard.phones[0],calls:true}]};
// calls kept from before, but call log access taken back since: the count stays, the phone sends none now
const revoked={...called,phones:[{...heard.phones[0],calls:false}]};
// two phones, only one of them sending its calls
// said its calls are on, then went quiet past its rhythm (its permission or token gone before it said off): the
// tile says Phone disconnected, as Needs you does, never Connected (phone_calls.away)
const quiet={...called,phones:[{...heard.phones[0],calls:false,away:true}]};
const twoCalls={...two,total:110,calls:30,phones:[two.phones[0],{...two.phones[1],calls:true}]};
let connectors=[openclaw,waiting],listed=null;
// + Add's Android tiles as connect_sources gives them: Android calls Connected by the phones that send them now, by name.
// listed: the card the list was made from, when it came before the card changed
const tiles=()=>{const app=(listed||connectors).find(c=>c.transport==='app-feed'),on=(app?.phones||[]).filter(p=>p.calls).map(p=>p.label),away=(app?.phones||[]).filter(p=>p.away).map(p=>p.label);return [
 {name:'android',service:'android',group:'other',label:'Android notifications',what:'The notifications on your Android phone, through The Machine app.',
  connected:connectors.length,broker:false,phone_app:true},
 {name:'android_calls',service:'android',group:'other',label:'Android calls',what:'The calls on your Android phone, through The Machine app.',connected:on.length,broker:false,phone_app:true,...on.length?{via:[app.id],phones:on}:away.length?{away}:{}}]};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;
  res.end(JSON.parse(body).action==='connect_sources'?JSON.stringify({saveable:true,sources:tiles()}):'{}');return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 // the robot and the services' logos, as the Machine serves them (machine/config.py), so screenshots show them
 const logo=url.pathname==='/brand/avatar.png'?'brand/app-icon-192.png':url.pathname.match(/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png))$/)?.[1];
 if(logo){try{const file=await readFile(new URL('../'+(logo.startsWith('logos/')?'dashboard/':'')+logo,import.meta.url));
  res.setHeader('Content-Type',logo.endsWith('.svg')?'image/svg+xml':'image/png');res.end(file)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],needs_you:[]}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,mobile] of shots?[[390,844,true],[1440,900,false]]:[[390,844,true]]){
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  for(const [name,app] of [['waiting',waiting],['heard',heard],['two',two],['calls',called],['revoked',revoked],['quiet',quiet],['two-calls',twoCalls]]){
   connectors=[openclaw,app];
   await page.goto('about:blank');await page.goto(url+'/#connections=other');
   const card=page.locator('#connectors article[data-conn="phone"]');await card.locator('.conn-name').filter({hasText:'Pixel 11 Pro XL'}).waitFor();
   await card.locator('[data-conn-open]').click();await page.locator('#sync-recent-phone').evaluate(d=>{d.open=true});
   assert.equal(await card.locator('.conn-name').innerText(),app.card_title);
   // the phones' rows: one the card is named after isn't named again; two each say which
   await card.locator('.crm-sync-list li').first().waitFor();
   assert.deepEqual(await card.locator('.crm-sync-list li b').allInnerTexts(),name.startsWith('two')?['Pixel 11 Pro XL','Moto G']:[]);
   // Last sync is the Machine's own read: before a phone sent anything it says nothing of the phone
   assert.equal(/Last sync/.test(await card.locator('.conn-foot').innerText()),name!=='waiting');
   assert.equal(await page.locator('#connectors article[data-conn="android"] .conn-name').innerText(),'Pixel 10 Pro XL');
   assert.doesNotMatch(await page.locator('#connectors').innerText(),/Android \d/);
   const row=await card.locator('.conn-row small').innerText();
   if(name==='waiting'){
    assert.match(row,/Waiting for the phone/);assert.doesNotMatch(row,/Connected|last 24h/,row);
    assert.equal(await card.locator('.state-dot.t-muted').count(),1);
    assert.equal(await card.locator('.figures').count(),0,'no row of zeros before the phone sent anything');
    await card.getByText('Not heard from yet').waitFor();
    assert.equal(await card.locator('#sync-recent-phone').innerText().then(t=>/Synced/.test(t)),false);
   }else{
    assert.match(row,/Connected\s·\s80\slast\s24h/);
    assert.deepEqual(await card.locator('#sync-recent-phone p').allInnerTexts().then(l=>l.map(x=>x.replace(/^.* · /,''))),['Synced, 80 new or changed']);
    // its figures: the calls kept apart once there are any, never a calls figure before
    const kept=!!app.calls;
    assert.deepEqual(await card.locator('.figures span').allInnerTexts(),kept?['notifications','calls','last 24h','not checked']:['notifications','last 24h','not checked']);
    if(kept)assert.deepEqual(await card.locator('.figures b').allInnerTexts(),['80','30','80','0']);
   }
   // + Add's Android calls tile: Connected by the phones that send their calls now, each by its own name
   const callsTile=page.locator('#connect-add [data-connect-signin="android_calls"] small.count');
   await page.locator('#connect-add [data-connect-signin="android_calls"]').waitFor();
   assert.equal(await callsTile.count()?await callsTile.innerText():'',{calls:'Connected: Pixel 11 Pro XL',quiet:'Phone disconnected','two-calls':'Connected: Moto G'}[name]||'',name);
   // the Other tile on the list: no help asked of the owner either way
   assert.equal(await page.locator('[data-health-pane="other"] .badge.warn').count(),0);
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   await page.waitForFunction(()=>[...document.images].filter(i=>i.offsetParent).every(i=>i.complete&&i.naturalWidth>0),null,{timeout:5000});
   if(shots){await card.scrollIntoViewIfNeeded();await page.screenshot({path:`${shots}/phone-card-${name}-${width}x${height}.png`})}
  }
  await context.close()}
 // Set up again from the phone: the list came before the phone's first upload said its calls are on, and the card
 // says so a moment later. Every row through The Machine app (Android notifications, Android calls) then shows the
 // same way: a check on its icon and Connected with the phone's name, as its page does, without leaving the list
 for(const [width,height,mobile] of shots?[[390,844,true],[1440,900,false]]:[[390,844,true]]){
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  connectors=[heard];listed=[heard];
  await page.goto('about:blank');await page.goto(url+'/#connections=other');
  const row=n=>page.locator(`#connect-add [data-connect-signin="${n}"]`),apps=tiles().filter(x=>x.phone_app).map(x=>x.name);
  await row('android_calls').waitFor();
  assert.equal(await row('android_calls').locator('.cs-on').count(),0,'not sending yet');
  connectors=[called];await page.evaluate(()=>refresh(true));
  for(const n of apps){await row(n).locator('.cs-on').waitFor({timeout:5000});
   assert.equal(await row(n).locator('small.count').innerText(),'Connected: Pixel 11 Pro XL',n)}
  if(shots){await row('android_calls').scrollIntoViewIfNeeded();await page.screenshot({path:`${shots}/rows-after-setup-${width}x${height}.png`})}
  // its phone stops sending its calls: that row loses its check the same way, the list unchanged
  listed=[called];connectors=[revoked];await page.evaluate(()=>refresh(true));
  await page.waitForFunction(()=>!document.querySelector('#connect-add [data-connect-signin="android_calls"] .cs-on'),null,{timeout:5000});
  assert.equal(await row('android_calls').locator('small.count').count(),0);
  listed=null;await context.close()}
 // The Android calls page: Open its card leads to the phone's card, which shows the calls. In the app on the phone
 // (the phone says calls are on: a yes and a permission it may have had since before an update), and on a computer
 // (Connected by the calls the Machine has; none yet: how to turn them on instead)
 for(const [width,height,app] of shots?[[390,844,true],[1440,900,false]]:[[390,844,true],[1440,900,false]]){
  const context=await browser.newContext({viewport:{width,height},isMobile:app,hasTouch:app,locale:'en-US',
   ...app?{userAgent:'Mozilla/5.0 (Linux; Android 15; Pixel 9) Mobile TheMachineApp/16'}:{}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  if(app)await context.addInitScript(()=>{window.machinePhone={settings:async()=>({state:'ok'}),callState:async()=>'on',noteState:async()=>'on',
   callAccess:async()=>({state:'on'}),notificationAccess:async()=>({state:'on'})}});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#connect-add'),open=async()=>{await page.goto('about:blank');await page.goto(url+'/#connections=other');
   await box.locator('[data-connect-signin="android_calls"]').click()};
  // on a computer: no calls yet, access taken back since, or the phone removed: how to turn them on, never Connected;
  // two phones: only the one that sends its calls
  if(!app){for(const [why,c] of [['none yet',heard],['revoked',revoked],['quiet',quiet],['removed',{...called,phones:[]}]]){connectors=[openclaw,c];await open();
    await box.getByText('Open The Machine app on your phone and allow call log access.').waitFor();
    assert.equal(await box.getByRole('button',{name:'Open its card'}).count(),0,why);
    assert.equal(await box.locator('[data-connect-back]').count(),1,why)}
   connectors=[openclaw,twoCalls];await open();
   await box.getByText('Connected: Moto G',{exact:true}).waitFor({timeout:10000});
   if(shots)await page.screenshot({path:`${shots}/calls-page-two-${width}x${height}.png`})}
  connectors=[openclaw,called];await open();
  await box.getByText('Connected: Pixel 11 Pro XL').waitFor({timeout:10000});
  if(shots)await page.screenshot({path:`${shots}/calls-page-${width}x${height}.png`});
  await box.getByRole('button',{name:'Open its card'}).click();
  const card=page.locator('#connectors article[data-conn="phone"]');
  await card.locator('.figures').waitFor();
  assert.ok(await card.locator('.conn-body').isVisible(),'its card, open');
  assert.deepEqual(await card.locator('.figures span').allInnerTexts(),['notifications','calls','last 24h','not checked']);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  await page.waitForFunction(()=>[...document.images].filter(i=>i.offsetParent).every(i=>i.complete&&i.naturalWidth>0),null,{timeout:5000});
  // the card's smooth scroll ends first: its top stays put over two frames
  if(shots){await card.evaluate(e=>new Promise(r=>{let y;const f=()=>{const n=e.getBoundingClientRect().top;if(n===y)r();else{y=n;requestAnimationFrame(()=>requestAnimationFrame(f))}};f()}));await page.screenshot({path:`${shots}/calls-card-${width}x${height}.png`})}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('phone app card dashboard ok');
