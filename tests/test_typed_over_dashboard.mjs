import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A search typed over stops on the server too (machine/web/newest.py), which answers 409. The page says which of its
// searches is the newest, and one that was stopped and typed again is asked again: never "Nothing found." or an error.
const dashboard=await dashboardPage();
const person=name=>({id:'email:'+name+'@client.example',kind:'person',name,strength:1,last_at:new Date().toISOString().slice(0,10),signals:2,ids:[],links:[],edited:[],joined:[]});
const asked=[];let stopRobin;const robinStopped=new Promise(ok=>stopRobin=ok);let stopWren;const wrenStopped=new Promise(ok=>stopWren=ok);
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){res.end(JSON.stringify({ok:true}));return}
 if(url.pathname==='/api/graph/list'){res.end(JSON.stringify({items:[],next:null,total:0}));return}
 if(url.searchParams.get('q')){const q=url.searchParams.get('q'),turn=url.searchParams.get('turn');asked.push({path:url.pathname,q,turn});
  if(url.pathname!=='/api/graph'){res.end(JSON.stringify(url.pathname==='/api/events'?[]:url.pathname==='/api/inbox'?{names:[],messages:[]}:{cards:[],next:null}));return}
  if(q==='wren'&&asked.filter(a=>a.q===q).length===1){await wrenStopped;res.statusCode=409;res.end('{"error":"Typed over"}');return}
  if(q==='robin'&&asked.filter(a=>a.q===q).length===1){await robinStopped;res.statusCode=409;res.end('{"error":"Typed over"}');return}
  res.end(JSON.stringify({found:[person(q)],next:null}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify({list_counts:{people:2,quiet:0,new:0,work:0,personal:0,orgs:0,warmup:0,projects:0,projects_done:0},counts:{},
  people:[],orgs:[],projects:[],boards:[],owners:[],same_person:[],org_doubles:[],person_names:[],project_names:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
const until=async(ok,what)=>{for(const end=Date.now()+10000;!await ok()&&Date.now()<end;)await new Promise(r=>setTimeout(r,30));assert.ok(await ok(),what)};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:1440,height:844},locale:'en-GB'}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base);await page.waitForFunction(()=>typeof people==='function');
 await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());
 const shown=()=>page.locator('#people-view .graph-found [data-node]').evaluateAll(els=>[...new Set(els.map(e=>e.dataset.node))].join()),has=q=>asked.some(a=>a.q===q);
 await page.fill('#people-query','robin');await until(()=>has('robin'),'the first name is asked');
 await page.fill('#people-query','robin v');await until(async()=>await shown()==='email:robin v@client.example','a newer one never waits for it');
 await page.evaluate(()=>{const draw=people;people=(...a)=>{globalThis.looked=true;return draw(...a)}});  // the page looks for what is typed now
 await page.fill('#people-query','robin');await page.waitForFunction(()=>globalThis.looked);stopRobin();
 await until(async()=>await shown()==='email:robin@client.example','the stopped one is asked again');
 assert.equal(await page.getByText('Nothing found.').count(),0);
 const turns=asked.filter(a=>a.path==='/api/graph').map(a=>a.turn.split('.'));
 assert.equal(new Set(turns.map(t=>t[0])).size,1,'one page');assert.deepEqual(turns.map(t=>+t[1]),turns.map((_,i)=>i+1),'each the newest');
 // The search window: everything it asks for the same words carries one turn, another than the Graph page's
 asked.length=0;await page.keyboard.press('Control+k');await page.fill('#pal-q','vale');
 await until(()=>['/api/graph','/api/cards/done','/api/events'].every(p=>asked.some(a=>a.path===p)),'the window searches');
 assert.equal(new Set(asked.map(a=>a.turn)).size,1);assert.match(asked[0].turn,/^[a-z0-9]{6,20}\.\d+$/);assert.notEqual(asked[0].turn.split('.')[0],turns[0][0]);
 await page.keyboard.press('Escape');
 // A dialog's picker (who a new to-do is about): the same, on a turn of its own
 asked.length=0;await page.evaluate(()=>{ncOpen();ncPick('about')});await page.fill('#nc-find','wren');await until(()=>has('wren'),'the picker asks');
 await page.fill('#nc-find','wren h');await until(()=>has('wren h'),'and asks again');await page.fill('#nc-find','wren');
 const said=[];await page.exposeFunction('pickerSaid',x=>said.push(x));
 await page.evaluate(()=>{new MutationObserver(()=>pickerSaid(document.querySelector('#nc-hits').textContent)).observe(document.querySelector('#nc-hits'),{childList:true,subtree:true})});
 stopWren();await until(async()=>(await page.locator('#nc-hits').textContent()).trim().startsWith('wren')&&asked.filter(a=>a.q==='wren').length===2,'the picker finds them');
 assert.ok(!said.some(x=>x.includes('Nobody')),'a stopped search never says nobody');
 const own=asked.map(a=>a.turn.split('.'));assert.equal(new Set(own.map(t=>t[0])).size,1);assert.ok(own[0][0].endsWith('p'));assert.deepEqual(own.map(t=>+t[1]),[...own.map(t=>+t[1])].sort((x,y)=>x-y));
 await context.close();
 assert.deepEqual(errors,[]);
 console.log('typed over search dashboard ok');
}finally{await browser?.close();server.close()}
