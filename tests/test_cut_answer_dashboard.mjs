import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Machine restarts halfway through a page's first answers. In the Linux app (WebKitGTK, behind an HTTP/2 proxy) the
// rest of such an answer never comes and no error does either: the page stayed on "Connecting…" and "Loading…" until the
// app was restarted, as every later refresh waited for the first (refreshes). Here the server sends half and holds the rest.
const raw=await dashboardPage(),sw=await readFile(new URL('../sw.js',import.meta.url),'utf8');
const SCOPE='b4'.repeat(16),iso=new Date().toISOString(),A='1'.repeat(16);
const status={suggestions:[{id:A,title:'Reply to Robin about the plan',body:'Robin asked for the numbers.',status:'pending',scope:'work',created_at:iso,event_ids:[1]}],
 promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false},ui_version:'v1'};
const page=raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE);
const half=new Set(['/api/status','/api/session','/part.js']),halved=[];
const server=createServer((req,res)=>{const {pathname}=new URL(req.url,'http://fixture.invalid');req.resume();res.setHeader('Cache-Control','no-store');
 if(pathname==='/'){res.setHeader('Content-Type','text/html');res.end(page);return}
 if(pathname==='/sw.js'){res.setHeader('Content-Type','text/javascript');res.end(sw);return}
 if(pathname==='/part.js'){const js='self.partIn=true;'+' '.repeat(9000);res.setHeader('Content-Type','text/javascript');res.setHeader('Content-Length',js.length);
  if(half.delete(pathname))res.write(js.slice(0,4000));else res.end(js);return}
 res.setHeader('Content-Type','application/json');
 const text=JSON.stringify(pathname==='/api/status'?status:pathname==='/api/session'?{csrf:'c'.repeat(64),cache_scope:SCOPE}:{});
 if(half.delete(pathname)){halved.push(pathname);res.setHeader('Content-Length',text.length);res.write(text.slice(0,text.length/2));return}
 res.end(text)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const tab=await browser.newPage(),errors=[];tab.on('pageerror',e=>errors.push(e.message));
 await tab.clock.install();
 await tab.goto('http://127.0.0.1:'+server.address().port+'/');
 for(let i=0;i<100&&halved.length<2;i++)await new Promise(r=>setTimeout(r,50));
 assert.deepEqual(halved.sort(),['/api/session','/api/status'],'both first answers stopped halfway');
 await new Promise(r=>setTimeout(r,300));
 assert.equal(await tab.evaluate(()=>refreshes),1,'the first refresh waits for the rest');
 // About a minute later, with nobody touching the page. In steps, so that real answers land in between
 for(let i=0;i<30;i++){await tab.clock.runFor(2000);await new Promise(r=>setTimeout(r,30))}
 assert.equal(await tab.locator('#suggestions article[id]').count(),1,'the to-dos are in');
 assert.ok(await tab.evaluate(()=>csrfLive),'and the session, which every change waits for');
 assert.match(await tab.locator('#updated').textContent(),/Updated/);
 // A part of the page that stopped halfway: given up after a while, and the next call loads it
 await tab.evaluate(()=>{self.LAZY_FILES={part:'part.js'};lazyPart('part').catch(()=>{self.partGone=true})});
 for(let i=0;i<25;i++){await tab.clock.runFor(2000);await new Promise(r=>setTimeout(r,30))}
 assert.ok(await tab.evaluate(()=>self.partGone),'the half part is given up');
 await tab.evaluate(()=>lazyPart('part'));
 assert.ok(await tab.evaluate(()=>self.partIn),'and loads the next time');
 assert.deepEqual(errors,[],'no page errors');
 console.log('ok: an answer that stops halfway is asked again');
}finally{await browser?.close();server.closeAllConnections();server.close()}
