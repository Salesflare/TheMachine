import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The device's copy (shell-network.js localCache) when its database never opens: the Linux app moved to an older WebKitGTK
// than the one that had made the file, whose every open then ends in UnknownError until the database is deleted. Nothing
// was kept from then on. Here opening fails the same way, until it is deleted.
const raw=await dashboardPage(),sw=await readFile(new URL('../sw.js',import.meta.url),'utf8');
const SCOPE='b5'.repeat(16),iso=new Date().toISOString(),A='1'.repeat(16);
const status={suggestions:[{id:A,title:'Reply to Robin about the plan',body:'Robin asked for the numbers.',status:'pending',scope:'work',created_at:iso,event_ids:[1]}],
 promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false},ui_version:'v1'};
const page=raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE);
const server=createServer((req,res)=>{const {pathname}=new URL(req.url,'http://fixture.invalid');req.resume();res.setHeader('Cache-Control','no-store');
 if(pathname==='/'){res.setHeader('Content-Type','text/html');res.end(page);return}
 if(pathname==='/sw.js'){res.setHeader('Content-Type','text/javascript');res.end(sw);return}
 res.setHeader('Content-Type','application/json');
 res.end(JSON.stringify(pathname==='/api/status'?status:pathname==='/api/session'?{csrf:'c'.repeat(64),cache_scope:SCOPE}:{}))});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const tab=await browser.newPage(),errors=[];tab.on('pageerror',e=>errors.push(e.message));
 await tab.clock.install();
 await tab.addInitScript(()=>{const open=IDBFactory.prototype.open,drop=IDBFactory.prototype.deleteDatabase;self.idbBad='UnknownError';self.idbDrops=0;
  IDBFactory.prototype.open=function(...a){if(!self.idbBad)return open.apply(this,a);
   const r={error:new DOMException('Unable to establish IDB database file',self.idbBad)};queueMicrotask(()=>r.onerror?.());return r};
  IDBFactory.prototype.deleteDatabase=function(...a){self.idbDrops++;if(self.idbBad==='UnknownError')self.idbBad='';return drop.apply(this,a)}});
 const kept=()=>tab.evaluate(async()=>(await localCache.put('status',{suggestions:[{id:'x'}]}),(await localCache.read('status'))?.value?.suggestions?.length||0));
 await tab.goto('http://127.0.0.1:'+server.address().port+'/');
 await tab.locator('#suggestions article[id]').first().waitFor();
 assert.equal(await tab.evaluate(()=>localCache.on),true);

 // It may only be this moment (waiting changes are in there too): nothing goes for a failure that passes
 assert.equal(await kept(),0,'nothing is kept while it does not open');
 await tab.clock.runFor(30000);assert.equal(await kept(),0);
 assert.equal(await tab.evaluate(()=>idbDrops),0,'not deleted for a short failure');
 await tab.evaluate(()=>{idbBad=''});assert.equal(await kept(),1,'it opens again: kept as before');
 await tab.evaluate(()=>{idbBad='AbortError'});await tab.reload();await tab.evaluate(()=>{idbBad='AbortError'});
 await kept();await tab.clock.runFor(61000);await kept();
 assert.equal(await tab.evaluate(()=>idbDrops),0,'not for another error, however long');

 // Still so a minute later: a new one, and what the page keeps is there again
 await tab.reload();await tab.locator('#suggestions article[id]').first().waitFor();
 await kept();await tab.clock.runFor(61000);await kept();
 assert.equal(await tab.evaluate(()=>idbDrops),1,'deleted once');
 assert.equal(await kept(),1,'and kept again from then on');
 assert.deepEqual(errors,[],'no page errors');
 console.log('ok: a copy that never opens is started over');
}finally{await browser?.close();server.closeAllConnections();server.close()}
