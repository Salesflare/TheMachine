import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What was learned comes by itself (api/learned): the status only counts it and names it by a mark. Learning asks when
// it opens, again only when the mark is another, keeps what it had until the new one is in, says when it didn't come and
// asks again. Before Learning opens nothing asks. All mocked.
const dashboard=await dashboardPage();
const row=(id,text,kind='fact')=>({id,text,kind,created_at:'2026-06-0'+id+'T00:00:00+00:00',merged:0,about:[]});
let facts=[row(1,'Likes tea'),row(2,'Calls before ten'),row(3,'Keep it short','draft')],mark='m1',asked=0,fail=true,held=null;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],voices:[],facts_count:facts.length,facts_mark:mark}));return}
 if(url.pathname==='/api/learned'){asked++;if(fail){fail=false;res.statusCode=500;res.end('{"error":"Busy"}');return}
  const answer=JSON.stringify({facts,facts_mark:mark});if(held)await held;res.end(answer);return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);
  if(action==='forget_fact'){facts=facts.filter(f=>f.id!==args.id);mark='m2'}res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:1280,height:900}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port+'/');
 await page.waitForFunction(()=>!!self.appStarted||!!state);
 await page.evaluate(()=>refresh());
 assert.equal(asked,0,'nothing asks before Learning opens');
 await navClick(page.locator('[data-tab="feedback"]').first());
 const box=page.locator('#facts');
 await box.getByText('Loading…').waitFor();                       // it didn't come: said, and asked again with the next status
 await page.waitForFunction(()=>factsAsked===undefined&&!factsKept);
 await page.evaluate(()=>learnDraw());
 await box.getByText('Likes tea').waitFor();
 assert.equal(asked,2);
 assert.equal(await box.getByText('Loading…').count(),0);
 assert.equal(await box.locator('#learn-facts .count').textContent(),'2');
 assert.equal(await box.locator('#learn-rules .count').textContent(),'1');
 await page.evaluate(async()=>{await refresh();learnDraw();learnDraw()});
 assert.equal(asked,2,'the same mark: not asked again');
 // Another mark: what was there stays until the new one is in
 let go;held=new Promise(r=>go=r);
 await box.locator('[data-edit-fact="1"]').click();await box.locator('#learned-1 [data-forget="1"]').click();
 await page.waitForFunction(()=>state.facts_mark==='m2'&&factsAsked==='m2');
 assert.equal(await box.getByText('Calls before ten').count(),1);
 go();held=null;
 await box.getByText('Likes tea').waitFor({state:'detached'});
 assert.equal(await box.getByText('Calls before ten').count(),1);
 assert.equal(asked,3);
 // One opened from elsewhere waits for the newest
 facts=[...facts,row(4,'Added in a chat')];mark='m3';
 await page.evaluate(async()=>{showTab('foryou');await refresh();await learnedShow(4)});
 await page.locator('#learned-4').waitFor();
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
