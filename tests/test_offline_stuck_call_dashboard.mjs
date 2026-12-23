import assert from 'node:assert/strict';
import {EventEmitter,once} from 'node:events';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A call that never settles must not keep the page "Offline" or hold the owner's changes (shell-network.js, inTime).
// On a phone, a connection that died while its network or VPN switched can leave a request open with no answer and no
// error. The status refresh then never ended (refreshes stayed 1), so every later poll, the device coming back online
// and Try now did nothing, and the banner said Offline while the Machine answered. A decision that went through didn't
// clear it either, and a waiting change whose send hung held every later one behind it.
// Also: the Machine app's phone account (id "phone", no name) reads "Your phone is not connected", never "phone is ...".
const raw=await dashboardPage(),sw=await readFile(new URL('../sw.js',import.meta.url),'utf8');
const SCOPE='b3'.repeat(16),iso=new Date().toISOString(),A='1'.repeat(16),B='2'.repeat(16);
const card=(id,title)=>({id,title,body:'Robin asked for the numbers.',status:'pending',scope:'work',created_at:iso,event_ids:[1]});
const phone={id:'phone',service:'android',transport:'app-feed',app:'The Machine',display_name:'Android phone',error:'android_offline',phones:[{id:'ph_1',label:'Moto G',away:true}],status:'connected'};
const status=()=>({suggestions:[card(A,'Reply to Robin about the plan'),card(B,'Call Sam back')],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[phone],fleet:{on:false},ui_version:'v1'});
const page=()=>raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE);
// Hold exactly one request open without answering. A recovery read or retry can reach the Machine immediately.
const held=new EventEmitter(),decided=[];
let hangStatus=false,hangAction=false;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Cache-Control','no-store');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(page());return}
 if(url.pathname==='/sw.js'){res.setHeader('Content-Type','text/javascript');res.end(sw);return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){if(hangStatus){hangStatus=false;held.emit('status');return}res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/action'){const a=JSON.parse(body||'{}');if(a.action==='decide'){if(hangAction){hangAction=false;held.emit('decision',a.args.decision_id);return}decided.push(a.args.decision_id)}
  res.end(JSON.stringify({ok:true,status:'completed'}));return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
const until=async(p,fn,arg,label,timeout=15000)=>{try{await p.waitForFunction(fn,arg,{timeout})}catch(cause){throw Error('timed out: '+label,{cause})}};
const banner=p=>p.evaluate(()=>{const b=document.querySelector('#offline-bar');return b.hidden?'':b.textContent});
const clear=()=>!netDown&&!netOut&&document.querySelector('#offline-bar').hidden;
// New requests fail while offline, but the request already at the server stays open during the switch.
let linkUp=true;
const link=(p,online)=>{linkUp=online;return p.evaluate(online=>{Object.defineProperty(navigator,'onLine',{configurable:true,value:online});
 dispatchEvent(new Event(online?'online':'offline'))},online)};
const deviceOffline=async p=>{await link(p,false);await until(p,()=>netOut,null,'device offline banner');
 assert.match(await banner(p),/Offline/,'the device is offline')};
const machineOffline=p=>p.evaluate(()=>{netSet(true);netSet(true);netFailAt=Date.now()-NET_GRACE;netOutCheck();netPaint()});
const received=kind=>once(held,kind,{signal:AbortSignal.timeout(15000)});
// Age only the request the fixture has held. The browser still runs the real grace, retry, and deadline timers.
const ageCall=async p=>assert.equal(await p.evaluate(()=>{
 if(callsWaiting.size!==1)return false;
 callsWaiting.set(callsWaiting.keys().next().value,Date.now()-NET_SLOW);return true;
}),true,'exactly one request is still pending');
const hangRead=async p=>{
 hangStatus=true;await Promise.all([received('status'),p.evaluate(()=>{refreshWhenReady()})]);await ageCall(p);
};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:412,height:915},isMobile:true,hasTouch:true});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'&&linkUp?route.continue():route.abort());
 const tab=await context.newPage();tab.on('pageerror',e=>errors.push(e.message));
 await tab.goto(base);await tab.locator('#suggestions article[id]').first().waitFor();
 await until(tab,()=>csrfLive&&!refreshes,null,'the first status and session have answered');
 assert.equal(await banner(tab),'','online: no banner');

 // 0. The phone account without a name of its own: "Your phone", never its id at the start of the line
 const needs=await tab.locator('#needs-you').innerText();
 assert.match(needs,/Your phone is not connected\. Open The Machine on it\./,'the phone line names the phone');
 assert.doesNotMatch(needs,/(^|\n)phone is not connected/,'never the account id');

 // 1. A status read that never answers is in flight when the device drops and comes back: the banner goes by itself
 await hangRead(tab);await deviceOffline(tab);
 assert.equal(await tab.evaluate(()=>refreshes),1,'the old status read is still pending before going online');
 await link(tab,true);
 await until(tab,clear,null,'back online clears Offline though a read was left hanging',20000);

 // 2. The same with Try now
 await until(tab,()=>!refreshes,null,'the refresh after reconnecting is done');
 await hangRead(tab);await machineOffline(tab);
 assert.match(await banner(tab),/Offline/,'offline with the read still hanging');
 await tab.evaluate(()=>document.querySelector('#offline-bar [data-net-retry]').click());
 await until(tab,clear,null,'Try now clears Offline though a read was left hanging',20000);

 // 3. A decision that goes through says the Machine is reached: Offline goes
 await until(tab,()=>!refreshes&&!document.querySelector('#suggestions').ariaBusy,null,'the refresh after Try now is done');await tab.evaluate(()=>refresh());
 await machineOffline(tab);assert.notEqual(await banner(tab),'','offline before the decision');
 const r=await tab.evaluate(id=>decideOrWait(id,[{choice:'complete'}],'complete'),A);
 assert.equal(r.waiting,undefined,'sent, not kept to wait');
 await until(tab,clear,null,'an answered decision clears Offline');

 // 4. A waiting change whose send hangs: back online it goes once, with the same decision ID
 await until(tab,()=>!refreshes,null,'the refresh after it is done');
 hangAction=true;const before=decided.length;
 await deviceOffline(tab);
 const w=await tab.evaluate(id=>decideOrWait(id,[{choice:'snooze',until:'2099-01-01T08:00:00Z'}],'snooze'),B);assert.equal(w.waiting,true,'kept on the device while offline');
 const [[decisionId]]=await Promise.all([received('decision'),link(tab,true)]);
 await until(tab,()=>!refreshes,null,'the status read after reconnecting is done');await ageCall(tab);
 await link(tab,true);
 await until(tab,()=>!outbox.items.length,null,'the waiting change is sent',20000);
 assert.deepEqual(decided.slice(before),[decisionId],'one saved decision with the same ID as the hung send');
 await until(tab,clear,null,'and the page is live again',20000);
 assert.deepEqual(errors,[],'no page errors');
 console.log('ok: a call that never settles leaves the page live and the changes sent');
}finally{await browser?.close();server.close()}
