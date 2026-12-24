import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {createHash} from 'node:crypto';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Opening the app: until the first real data, a calm outline of the cards (never "All clear", also when the Graph's
// counts come in first); "All clear" only when the Machine says there is nothing. The app's page (sw.js) and the last
// cards, the open card's chat and the Graph's lists stay on the device so the app opens with them at once: encrypted
// (AES-GCM, a non-extractable key in IndexedDB), only for the owner the page was served for, without tokens, and wiped
// on Sign out, when the session is gone and for another owner. A copy shown while the Machine can't be reached says so
// ("Offline · updated 10:42"). The page never carries the CSRF token (served without it, so it may go compressed): a
// change waits for api/session, which has it.
const raw=await dashboardPage(),sw=await readFile(new URL('../sw.js',import.meta.url),'utf8');
const CSRF='c'.repeat(64),S1='a1'.repeat(16),S2='b2'.repeat(16),now=new Date().toISOString();
let policy="frame-ancestors 'none'",scope=S1,mode='ok',cards=null,holdStatus=null,ver='v1',holdPage=null,pageDown=false;
const card=(n,title)=>({id:String(n).repeat(16),title,body:'Robin asked for the numbers.',status:'pending',scope:'work',created_at:now,event_ids:[n]});
const full=[card(1,'Reply to Robin about the plan'),card(2,'Book the venue')];
// Served as the Machine serves it (machine/web/serving.py dashboard_script): its main script a file of its own, named by
// its contents and kept a year, which the app's copy keeps too
const cut=raw.lastIndexOf('<script>\n'),script=raw.slice(cut+9,raw.lastIndexOf('</script></html>'));
const scriptName='app-'+createHash('sha256').update(script).digest('hex').slice(0,16)+'.js';
const page=()=>(raw.slice(0,cut)+'<script src="'+scriptName+'"></script></html>\n').replace('__CSRF__','').replaceAll('__UI_VERSION__',ver).replace('__BASE__','/').replace('__CACHE_SCOPE__',scope);
const status=()=>({suggestions:cards??full,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},
 connectors:[],fleet:{on:false},ui_version:ver,csrf:CSRF,agents_settings:{session_token:'tok-never-kept',device:'Desk'}});
const hits={page:0,notModified:0,status:0,session:0,script:0},posts=[];let graphDown=false;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');res.setHeader('Cache-Control','no-store');
 if(url.pathname==='/'){if(holdPage)await holdPage;if(pageDown){req.socket.destroy();return}const html=page(),etag='"'+html.length+scope+ver+'"';if(req.headers['if-none-match']===etag){hits.notModified++;res.writeHead(304,{ETag:etag});res.end();return}
  hits.page++;if(policy)res.setHeader('Content-Security-Policy',policy);res.setHeader('Content-Type','text/html');res.setHeader('ETag',etag);res.end(html);return}
 if(url.pathname==='/'+scriptName){if(pageDown){req.socket.destroy();return}hits.script++;res.setHeader('Content-Type','text/javascript');res.setHeader('Cache-Control','private, max-age=31536000, immutable');res.end(script);return}
 if(url.pathname==='/sw.js'){res.setHeader('Content-Type','text/javascript');res.end(sw);return}
 if(url.pathname==='/bye'){res.setHeader('Content-Type','text/html');res.end('<p>Signed out</p>');return}
 if(url.pathname==='/_machine/logout'){posts.push('logout');res.writeHead(303,{Location:'/bye'});res.end();return}
 if(url.pathname==='/api/session'){hits.session++;if(mode==='down'){res.statusCode=502;res.end('{}');return}
  if(mode==='gone'){res.writeHead(302,{Location:'http://signin.invalid/open'});res.end();return}
  res.end(JSON.stringify({csrf:CSRF,cache_scope:scope}));return}
 if(url.pathname==='/api/status'){hits.status++;if(holdStatus)await holdStatus;
  if(mode==='down'){res.statusCode=502;res.end('{"error":"down"}');return}
  if(mode==='gone'){res.writeHead(302,{Location:'http://signin.invalid/open'});res.end();return}
  res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/graph'){if(graphDown){res.statusCode=502;res.end('{}');return}
  res.end(JSON.stringify({counts:{person:2,org:0,project:0},list_counts:{people:2,quiet:0,new:0,orgs:0,warmup:0,projects:0,projects_done:0},whos_who:[],waiting:0}));return}
 if(url.pathname==='/api/graph/list'){if(graphDown){res.statusCode=502;res.end('{}');return}
  res.end(JSON.stringify({items:url.searchParams.get('list')==='people'?[{id:'person:1',kind:'person',name:'Robin Example',strength:2,last_at:now,signals:4,ids:[]}]:[],next:null,total:1}));return}
 if(url.pathname==='/api/action'&&/"action":"client_error"/.test(body)){res.end('{"ok":true,"counted":0}');return}  // an error report (test_client_errors_dashboard.mjs), not a change
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');posts.push({action:r.action,csrf:req.headers['x-csrf-token']});
  if(r.action==='card_chat'){if(mode==='down'){res.statusCode=502;res.end('{}');return}res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k1',items:[{kind:'reply',text:'Drafted the numbers for Robin.',at:Date.now()}]}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
// What the device keeps, read the way the page itself can: the raw rows, and the plain text with the page's own key
const kept=p=>p.evaluate(async()=>{const dbs=await indexedDB.databases();if(!dbs.some(d=>d.name==='tm-cache'))return null;
 // The wipe can land between databases() and open(): a reader must never create an empty replacement database.
 const db=await new Promise(r=>{const q=indexedDB.open('tm-cache');q.onupgradeneeded=()=>q.transaction.abort();q.onerror=()=>r(null);q.onsuccess=()=>r(q.result)});if(!db)return null;
 db.onversionchange=()=>db.close();
 try{const get=(s,k)=>new Promise((r,no)=>{const q=db.transaction(s).objectStore(s).get(k);q.onsuccess=()=>r(q.result);q.onerror=()=>no(q.error)});
 const keys=await new Promise(r=>{const q=db.transaction('data').objectStore('data').getAllKeys();q.onsuccess=()=>r(q.result)});const meta=await get('meta','key'),out={scope:meta?.scope,extractable:meta?.key?.extractable,alg:meta?.key?.algorithm?.name,rows:{}};
 for(const k of keys){const row=await get('data',k);const plain=await crypto.subtle.decrypt({name:'AES-GCM',iv:row.iv,additionalData:new TextEncoder().encode(meta.scope+'\n'+k)},meta.key,row.ct).then(b=>new TextDecoder().decode(b),()=>null);
  out.rows[k]={rawHasText:new TextDecoder('latin1').decode(row.ct).includes('Robin'),isBuffer:row.ct instanceof ArrayBuffer,plain}}
 return out}finally{db.close()}});
const shellCopy=p=>p.evaluate(async()=>{const c=await caches.open('tm-shell-3');const r=await c.match(location.origin+'/');return r?await r.text():null});
const until=async(p,fn,arg,label)=>{try{await p.waitForFunction(fn,arg,{timeout:15000})}catch{throw Error('timed out: '+label)}};
// Waits until what the device keeps passes test (it is written a moment after the page shows it), then returns it
const keptWhen=async(p,test,label)=>{for(const end=Date.now()+30000;;){const k=await kept(p).catch(()=>null);if(test(k))return k;if(Date.now()>end)throw Error('timed out: '+label);await new Promise(r=>setTimeout(r,100))}};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:1100,height:900}});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 // Every text the page shows before its first card, and whether the loading outline was there from the start
 await context.addInitScript(()=>{window.__before=[];window.__outline=null;const look=()=>{const s=document.querySelector('#suggestions');if(window.__outline===null&&s)window.__outline=!!s.querySelector('.skeleton');
  if(s?.querySelector('article[id]'))return;const t=document.querySelector('main')?.innerText||'';if(/All clear/.test(t))window.__before.push(t.slice(0,120))};
  new MutationObserver(look).observe(document,{subtree:true,childList:true,characterData:true,attributes:true})});
 const tab=await context.newPage();tab.on('pageerror',e=>errors.push(e.message));

 // 1. A slow first status, past when the Graph's counts used to come in before it (what used to put "All clear" under
 // the tagline; they come with the status now)
 let release;
 holdStatus=new Promise(r=>release=r);await tab.goto(base);
 await tab.waitForTimeout(2500);
 assert.ok(await tab.locator('#suggestions .skeleton').isVisible(),'the loading outline shows while the first status loads');
 assert.equal(await tab.locator('#suggestions').getAttribute('aria-busy'),'true');
 assert.ok(!/All clear/.test(await tab.locator('main').innerText()));
 release();holdStatus=null;
 await tab.locator('#suggestions article[id]').first().waitFor();
 assert.equal(await tab.evaluate(()=>__outline),true,'the outline is in the page from its first paint');
 assert.deepEqual(await tab.evaluate(()=>__before),[],'never "All clear" before the first data');
 assert.equal(await tab.locator('#suggestions').getAttribute('aria-busy'),null);
 assert.equal((await tab.locator('#section-foryou .count').innerText()).trim(),'2');

 // 2. Kept on the device: encrypted, a non-extractable AES-GCM key, for this owner, no tokens
 await until(tab,async()=>(await indexedDB.databases()).some(d=>d.name==='tm-cache'),null,'the device cache');
 let k=await keptWhen(tab,k=>k?.rows.status,'the cards are kept');
 assert.ok(k?.rows.status,'the cards are kept');assert.equal(k.scope,S1);assert.equal(k.extractable,false);assert.equal(k.alg,'AES-GCM');
 assert.equal(k.rows.status.isBuffer,true);assert.equal(k.rows.status.rawHasText,false,'stored encrypted, not as text');
 const plain=JSON.parse(k.rows.status.plain);assert.equal(plain.suggestions.length,2);assert.equal(plain.csrf,undefined,'never the CSRF token');
 assert.equal(plain.agents_settings.session_token,undefined,'never a token');assert.equal(plain.agents_settings.device,'Desk');
 // The app's page (the service worker's copy): asked for again on every start, so a release shows at once
 await tab.evaluate(()=>navigator.serviceWorker.ready);await tab.reload();await tab.locator('#suggestions article[id]').first().waitFor();
 await until(tab,()=>!!navigator.serviceWorker.controller,null,'the service worker controls the page');
 let shell;for(const end=Date.now()+30000;!(shell=await shellCopy(tab))&&Date.now()<end;)await new Promise(r=>setTimeout(r,100));
 assert.ok(shell,'the page is kept');assert.ok(!shell.includes(CSRF),'the kept page has no CSRF token');assert.ok(shell.includes("const csrf=''"));
 assert.ok(shell.endsWith('<script src="'+scriptName+'"></script></html>\n'),'the page names its script');
 assert.ok(await tab.evaluate(async n=>!!await (await caches.open('tm-shell-3')).match(location.origin+'/'+n),scriptName),'the script is kept with the page');

 // 3. The Machine can't be reached: the app still opens, from the device, with the cards and when they were read
 mode='down';const pages=hits.page;await tab.reload();
 await tab.locator('#suggestions article[id]',{hasText:'Reply to Robin about the plan'}).waitFor();
 assert.equal(hits.page,pages,'the page came from the device');
 await until(tab,()=>/^Offline · updated \d\d:\d\d$/.test(document.querySelector('#updated').textContent),null,'the offline line');
 assert.ok(await tab.locator('#live.stale').count());
 assert.deepEqual(await tab.evaluate(()=>__before),[]);

 // 4. A change made on the page from the device waits for api/session, then carries the CSRF token
 assert.equal(await tab.evaluate(()=>csrf),'','the page copy has no token of its own');
 const sent=tab.evaluate(()=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'ping',args:{}})}));
 await tab.waitForTimeout(300);assert.ok(!posts.some(p=>p.action==='ping'),'nothing is sent without the token');
 mode='ok';await tab.evaluate(()=>refresh());await sent;
 assert.equal(posts.find(p=>p.action==='ping').csrf,CSRF);
 await until(tab,()=>/^Updated/.test(document.querySelector('#updated').textContent),null,'live again');

 // 4b. A release while the app is closed: the next start (or reload) is the new page at once, never the old copy, and
 // the copy is replaced; nothing changed: a short 304 and the copy
 const at304=hits.notModified;await tab.goto(base+'bye');ver='v2';const fresh=hits.page;
 await tab.goto(base);assert.equal(await tab.evaluate(()=>UI_VERSION),'v2','the first start after a release is the new page');
 assert.equal(hits.page,fresh+1,'the page loaded once, no second reload');
 for(const end=Date.now()+30000;!(await shellCopy(tab))?.includes("UI_VERSION='v2'")&&Date.now()<end;)await new Promise(r=>setTimeout(r,100));
 assert.ok((await shellCopy(tab)).includes("UI_VERSION='v2'"),'the copy is the new page now');
 await tab.reload();assert.equal(await tab.evaluate(()=>UI_VERSION),'v2');assert.equal(hits.page,fresh+1,'unchanged: no page sent');assert.ok(hits.notModified>at304,'a 304');
 // The Machine is slow to answer: the copy opens after a short wait, and the answer replaces it for the next start
 let let_go,status_go;holdPage=new Promise(r=>let_go=r);holdStatus=new Promise(r=>status_go=r);ver='v3';await tab.reload();
 // (the page's answer is held back until let_go(): the reload ends without it; the worker's wait for it is short)
 assert.equal(await tab.evaluate(()=>UI_VERSION),'v2','no answer in time: the copy');assert.ok(+sw.match(/\bSHELL_WAIT = (\d+);/)[1]<=2000,'the wait is short');
 let_go();holdPage=null;
 for(const end=Date.now()+30000;!(await shellCopy(tab).catch(()=>''))?.includes("UI_VERSION='v3'")&&Date.now()<end;)await new Promise(r=>setTimeout(r,100));
 assert.ok((await shellCopy(tab)).includes("UI_VERSION='v3'"),'the late answer replaced the copy');
 // and the page, just opened and not touched yet, sees the release in the status and loads it by itself
 status_go();holdStatus=null;
 await until(tab,()=>typeof UI_VERSION!=='undefined'&&UI_VERSION==='v3',null,'the copy loads the new release by itself');
 await tab.locator('#suggestions article[id]').first().waitFor();
 // The Machine can't be reached at all (no page): the copy opens
 pageDown=true;const scripts=hits.script;await tab.reload();assert.equal(await tab.evaluate(()=>UI_VERSION),'v3','offline: the copy');
 await tab.locator('#suggestions article[id]').first().waitFor();assert.equal(await tab.evaluate(()=>typeof render),'function','its script came from the device');
 assert.equal(hits.script,scripts);
 // and the copy keeps the page's own policy: another page can't put it in a frame
 await tab.goto(base+'bye');
 assert.equal(await tab.evaluate(async u=>{const f=document.createElement('iframe');f.src=u;await new Promise(r=>{f.onload=r;document.body.append(f)});
  await new Promise(r=>setTimeout(r,500));try{return !!f.contentDocument?.querySelector('#suggestions')}catch{return false}},base),false,'the kept page opened in a frame');
 await tab.goto(base);pageDown=false;
 ver='v1';await tab.reload();await tab.locator('#suggestions article[id]').first().waitFor();

 // 5. The open card's chat and the Graph's lists open from the device too
 await tab.goto(base+'#chat='+'1'.repeat(16));await tab.locator('#chat-log',{hasText:'Drafted the numbers for Robin.'}).waitFor();
 await tab.goto(base+'#graph');await tab.locator('#people-view',{hasText:'Robin Example'}).waitFor();
 // the chat, the Graph's counts and its People list, all kept before going offline
 await keptWhen(tab,k=>k?.rows['chat:'+'1'.repeat(16)]&&k.rows['get:api/graph?part=lists']&&Object.keys(k.rows).some(r=>r.startsWith('get:api/graph/list?list=people')),'the chat and the Graph kept');
 mode='down';graphDown=true;
 await tab.goto(base+'#chat='+'1'.repeat(16));await tab.reload();await tab.locator('#chat-log',{hasText:'Drafted the numbers for Robin.'}).waitFor();
 // #graph opens People, whose own link (#graph=people) the page puts in the address once it shows: the reload opens that
 await tab.goto(base+'#graph');await until(tab,()=>location.hash==='#graph=people',null,'People open');
 await tab.reload();await tab.locator('#people-view',{hasText:'Robin Example'}).waitFor();
 // A copy from before the lists were asked apart (kept as the whole Graph) opens them too: the first open after an update
 const moved=await tab.evaluate(async()=>{const name='get:api/graph',old=(await localCache.read(name+'?part=lists')).value;await localCache.put(name,{...old,boards:[]});
  await new Promise((ok,no)=>{const r=indexedDB.open('tm-cache');r.onerror=()=>no(r.error);r.onsuccess=()=>{const tx=r.result.transaction('data','readwrite');tx.objectStore('data').delete(name+'?part=lists');tx.oncomplete=()=>{r.result.close();ok()};tx.onerror=()=>no(tx.error)}});
  return !await localCache.read(name+'?part=lists')&&!!await localCache.read(name)});assert.ok(moved,'only the whole copy is left');
 await tab.reload();await tab.locator('#people-view',{hasText:'Robin Example'}).waitFor();
 await until(tab,()=>/^Offline · updated \d\d:\d\d$/.test(document.querySelector('#updated').textContent),null,'the offline line on the Graph');
 mode='ok';graphDown=false;

 // 6. Kept cards with nothing open: still the outline until the Machine itself says "All clear"
 cards=[];await tab.goto(base);await tab.locator('#suggestions .all-clear',{hasText:'All clear'}).waitFor();
 await keptWhen(tab,k=>JSON.parse(k?.rows.status?.plain||'{}').suggestions?.length===0,'the kept "nothing"');
 mode='down';await tab.reload();await until(tab,()=>/^Offline · updated/.test(document.querySelector('#updated').textContent),null,'the kept "nothing" shown offline');
 assert.ok(await tab.locator('#suggestions .skeleton').isVisible(),'a kept "nothing" shows the outline');
 assert.deepEqual(await tab.evaluate(()=>__before),[],'a kept "nothing" is not "All clear"');
 mode='ok';cards=null;await tab.evaluate(()=>refresh());await tab.locator('#suggestions article[id]').first().waitFor();

 // 7. Sign out wipes the device before it goes
 // Settings' Sign out (shown on a hosted Machine): Settings first, since it's drawn as it shows (that hides a self-hosted one)
 await tab.evaluate(()=>{$('#settings').hidden=false});await tab.evaluate(()=>{$('#sign-out').hidden=false});
 await Promise.all([tab.waitForURL(base+'bye'),tab.click('#sign-out button')]);
 assert.ok(posts.includes('logout'));
 assert.equal(await kept(tab),null,'no data left after Sign out');
 // (the brand files' warm-up, still under way, may open its empty cache again: nothing is in it)
 assert.deepEqual(await tab.evaluate(async()=>{const left=[];for(const k of await caches.keys())if(k.startsWith('tm-')&&(k.startsWith('tm-shell')||(await (await caches.open(k)).keys()).length))left.push(k);return left}),[],'no page copy left after Sign out');

 // 8. The session is gone (the sign-in gate redirects the status): wiped, and the gate gets the next load
 await tab.goto(base);await tab.locator('#suggestions article[id]').first().waitFor();
 await keptWhen(tab,k=>k?.rows.status,'the cards are kept');
 // Refresh deliberately reloads after wiping the cache: do not await its promise in the old document.
 mode='gone';const reloaded=tab.waitForEvent('domcontentloaded');await tab.evaluate(()=>{void refresh()});await reloaded;
 await until(tab,async()=>!(await indexedDB.databases()).some(d=>d.name==='tm-cache'),null,'wiped when the session is gone');
 mode='ok';await tab.goto(base);await tab.locator('#suggestions article[id]').first().waitFor();

 // 9. Another owner: what the device kept for the old one goes
 await keptWhen(tab,k=>k?.rows.status,'the cards are kept');
 scope=S2;await tab.reload();
 k=await keptWhen(tab,k=>k?.scope===S2,'kept for the new owner');
 assert.equal(k?.scope,S2,'the device now keeps for the new owner only');
 assert.ok(!Object.values(k.rows).some(r=>r.plain===null),'nothing of the old owner is left');

 // 10. In a frame (the site's demo, whose page allows it) nothing is kept
 policy='';
 await tab.goto(base+'bye');await tab.evaluate(async()=>{for(const k of await caches.keys())await caches.delete(k);await new Promise(r=>{const q=indexedDB.deleteDatabase('tm-cache');q.onsuccess=q.onerror=q.onblocked=r})});
 const framed=await browser.newContext({viewport:{width:900,height:700},serviceWorkers:'block'});const fp=await framed.newPage();
 await fp.goto(base+'bye');await fp.evaluate(u=>{const f=document.createElement('iframe');f.src=u;f.style.cssText='width:800px;height:600px';document.body.append(f)},base);
 await fp.frameLocator('iframe').locator('#suggestions article[id]').first().waitFor();await fp.waitForTimeout(800);
 assert.equal(await fp.evaluate(async()=>(await indexedDB.databases()).some(d=>d.name==='tm-cache')),false,'nothing kept in a frame');
 await framed.close();

 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({page_errors:errors,hits}));
}finally{if(browser)await browser.close();await new Promise(r=>server.close(r))}
