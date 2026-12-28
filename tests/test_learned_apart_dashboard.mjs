import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What was learned comes by itself (api/learned): the status only counts it and names it by a mark. Learning asks when
// it opens, again only when the mark is another, keeps what it had until the new one is in, says when it didn't come and
// asks again. Without a copy on the device nothing asks before Learning opens; with one it's kept there, so Learning shows it
// while the Machine is away, and a page that has the newest doesn't ask. All mocked.
const dashboard=await dashboardPage();
const row=(id,text,kind='fact')=>({id,text,kind,created_at:'2026-06-0'+id+'T00:00:00+00:00',merged:0,about:[]});
let facts=[row(1,'Likes tea'),row(2,'Calls before ten'),row(3,'Keep it short','draft')],mark='m1',asked=0,fail=true,held=null,down=false,scope='';
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(scope?dashboard.replace('__CACHE_SCOPE__',scope):dashboard);return}
 if(url.pathname==='/api/status'&&!down){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],voices:[],facts_count:facts.length,facts_mark:mark}));return}
 if(down&&url.pathname.startsWith('/api/')){res.statusCode=502;res.end('{"error":"down"}');return}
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
 // Edit on another fact, with this one changed: asks first, and No keeps what was typed
 await box.locator('[data-edit-fact]').first().click();await box.locator('[data-fact-edit] textarea').fill('Likes green tea');
 const said=[],no=d=>{said.push(d.message());return d.dismiss()};page.on('dialog',no);await box.locator('[data-edit-fact]').first().click();page.off('dialog',no);
 assert.deepEqual([said,await box.locator('[data-fact-edit] textarea').inputValue()],[['Close without saving your changes?'],'Likes green tea']);
 await box.locator('[data-edit-cancel]').click();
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
 // On the device: asked for after the first list without Learning open, kept, and shown while the Machine is away
 scope='a1'.repeat(16);asked=0;
 const kept=async(p,m)=>{for(const end=Date.now()+15000;Date.now()<end;){if(await p.evaluate(async m=>(await localCache.read('learned'))?.value?.facts_mark===m&&!!(await localCache.read('status')),m).catch(()=>false))return;await new Promise(r=>setTimeout(r,100))}throw Error('not kept: '+m)};
 await page.goto('http://127.0.0.1:'+server.address().port+'/?kept=1');await kept(page,'m3');
 assert.equal(asked,1);
 await page.reload();await page.waitForFunction(()=>state.facts_mark&&!shownCached&&factsRead);await page.evaluate(()=>refresh());
 assert.equal(asked,1,'the device has the newest: not asked for');
 facts=[...facts,row(5,'Added at night')];mark='m4';
 await page.evaluate(()=>refresh());await kept(page,'m4');
 assert.equal(asked,2);
 // (the status there may be a little older: kept at most every 15 seconds)
 down=true;await page.reload();await page.waitForFunction(()=>shownCached&&factsRead);
 await page.evaluate(()=>showTab('feedback','learned'));
 await page.locator('#facts').getByText('Added at night').waitFor();
 assert.equal(await page.locator('#facts').getByText('Loading…').count(),0);
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
