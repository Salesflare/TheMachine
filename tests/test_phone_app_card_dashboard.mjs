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
let connectors=[openclaw,waiting];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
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
  for(const [name,app] of [['waiting',waiting],['heard',heard],['two',two]]){
   connectors=[openclaw,app];
   await page.goto('about:blank');await page.goto(url+'/#connections=other');
   const card=page.locator('#connectors article[data-conn="phone"]');await card.locator('.conn-name').filter({hasText:'Pixel 11 Pro XL'}).waitFor();
   await card.locator('[data-conn-open]').click();await page.locator('#sync-recent-phone').evaluate(d=>{d.open=true});
   assert.equal(await card.locator('.conn-name').innerText(),app.card_title);
   // the phones' rows: one the card is named after isn't named again; two each say which
   await card.locator('.crm-sync-list li').first().waitFor();
   assert.deepEqual(await card.locator('.crm-sync-list li b').allInnerTexts(),name==='two'?['Pixel 11 Pro XL','Moto G']:[]);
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
    assert.match(row,/Connected · 80 last 24h/);
    assert.deepEqual(await card.locator('#sync-recent-phone p').allInnerTexts().then(l=>l.map(x=>x.replace(/^.* · /,''))),['Synced, 80 new or changed']);
   }
   // the Other tile on the list: no help asked of the owner either way
   assert.equal(await page.locator('[data-health-pane="other"] .badge.warn').count(),0);
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   await page.waitForFunction(()=>[...document.images].filter(i=>i.offsetParent).every(i=>i.complete&&i.naturalWidth>0),null,{timeout:5000});
   if(shots){await card.scrollIntoViewIfNeeded();await page.screenshot({path:`${shots}/phone-card-${name}-${width}x${height}.png`})}
  }
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('phone app card dashboard ok');
