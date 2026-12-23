import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Checks, Delivery: the status brings the 30 newest and a count (Store.deliveries_page); Show more goes on
// into the older ones, a page at a time, each once and in order, also when new ones came in meanwhile. A page that
// didn't come says so, and the next press asks again. All mocked.
const dashboard=await dashboardPage();
const at=n=>new Date(Date.UTC(2026,5,1)+n*36e5).toISOString().replace('Z','+00:00');
let all=Array.from({length:75},(_,n)=>({suggestion_id:'s'+n,status:'sent',updated_at:at(n),error:null,needs_edit:0,title:'Note '+n})).reverse();
const page_=(cursor)=>{const from=cursor?all.findIndex(d=>d.suggestion_id===cursor)+1:0,rows=all.slice(from,from+30);
 return{deliveries:rows,deliveries_count:all.length,deliveries_next:from+30<all.length?rows.at(-1).suggestion_id:null}};
let asked=[],fail=true;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],...page_(),review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/deliveries'){asked.push(url.searchParams.get('cursor'));if(fail){fail=false;res.statusCode=500;res.end('{"error":"Busy"}');return}
  res.end(JSON.stringify(page_(url.searchParams.get('cursor'))));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/');
 await page.waitForFunction(()=>state?.deliveries_count);
 await page.evaluate(()=>{$('#health').hidden=false});
 const rows=()=>page.evaluate(()=>[...document.querySelectorAll('#deliveries>div .grow')].map(x=>x.textContent));
 const more=page.locator('#deliveries [data-more]'),wait=n=>page.waitForFunction(n=>document.querySelectorAll('#deliveries>div').length===n,n);
 const press=()=>page.evaluate(()=>document.querySelector('#deliveries [data-more]').click());
 await wait(3);
 assert.deepEqual(await rows(),['Note 74','Note 73','Note 72']);
 for(const n of [13,23]){await press();await wait(n)}
 assert.deepEqual(asked,[],'nothing asked for what the status brought');
 await press();await wait(30);  // the older ones didn't come: what is here shows
 await page.waitForFunction(()=>/Busy/.test(document.body.textContent));
 assert.equal(asked.length,1);assert.equal(await more.innerText(),'Show 10 more');
 all=[...[75,76].map(n=>({suggestion_id:'s'+n,status:'sent',updated_at:at(n),error:null,needs_edit:0,title:'Note '+n})).reverse(),...all];
 await page.evaluate(()=>refresh());await page.waitForFunction(()=>state.deliveries_count===77);
 await press();await wait(40);  // the two that fell off the newest 30 are still there
 for(const n of [50,60,70]){await press();await wait(n)}
 assert.equal(await more.innerText(),'Show 7 more');
 await press();await wait(77);assert.equal(await more.count(),0);
 assert.deepEqual(await rows(),Array.from({length:77},(_,n)=>'Note '+(76-n)));
 assert.equal(asked.length,3);
 await page.evaluate(()=>render());assert.equal((await rows()).length,77);
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('deliveries dashboard ok');
