import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Open between you and Known about on someone's page: what is set aside comes last with its day; health first, one list, how to
// write to them apart; both sources of a joined fact; one press on two that contradict; a bank account masked, whole only on Copy.
const dashboard=await dashboardPage(),calls=[],errors=[];
const node={id:'email:lou@home.example',kind:'person',name:'Lou Hart',strength:2,signals:9,ids:['lou@home.example'],emails:[{value:'lou@home.example',by:'messages'}],links:[],recent:[],
 accounts:[{id:9,masked:'BE68 •••• 7034',source:'history:whatsapp',event_id:12,said_on:'2026-09-03'}],
 open:{you_promised:[{id:3,who:'Lou',what:'plan the walk',due:null,back:'2027-01-08T08:00:00+00:00'}],cards:[{id:'a'.repeat(16),title:'Bring the keys',status:'pending',due:null}],
  known:[{id:1,text:'Lou lives in Ghent.',part:'about',differs:{id:4,text:'Lou lives in Porto.'}},{id:2,text:'Write to Lou in French.',part:'write'},
   {id:5,text:'Lou is allergic to walnuts.',part:'care',source:'notes:MEMORY.md',also:[{source:'history:email',quote:'no walnuts for Lou',said_on:'2026-09-03',event_id:7}]},{id:6,text:'Lou paints.'}]}};
const server=createServer(async(req,res)=>{let body='';for await(const b of req)body+=b;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('node')?node:{projects:[],people:[node],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){const call=JSON.parse(body);if(/^(fact_settle|person_account)$/.test(call.action))calls.push(call);res.end(JSON.stringify(call.action==='person_account'?{value:'BE68539007547034'}:{}));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844},locale:'en-US',timezoneId:'Europe/Brussels',permissions:['clipboard-read','clipboard-write']}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));await page.goto(base);await page.waitForFunction(()=>!!state?.suggestions);
 await page.evaluate(id=>{location.hash='#graph/'+encodeURIComponent(id)},node.id);await page.locator('.graph-known-head').waitFor();
 const rows=(await page.locator('.graph-open .promise .grow').allTextContents()).map(x=>x.replace(/\s+/g,' ').trim());
 assert.deepEqual(rows,['To-do: Bring the keys','You promised: plan the walkBack on Fri, Jan 8']);
 const lists=await page.locator('.graph-known').evaluateAll(all=>all.map(l=>[...l.children].map(li=>li.querySelector('span').firstChild.textContent)));
 assert.deepEqual(lists,[['Lou is allergic to walnuts.','Lou lives in Ghent.','Lou paints.'],['Write to Lou in French.']]);
 assert.equal(await page.locator('.known-write').textContent(),'When you write to Lou');
 const both=page.locator('.graph-known li').first().locator('.fact-meta');assert.equal(await both.count(),2);  // both sources
 assert.equal(await both.first().textContent(),'From your notes');  // never a file's name, and one press from changing it
 await both.first().getByRole('button').click();await page.locator('[data-known-save="5"] textarea').waitFor();await page.locator('[data-known-cancel]').click();
 const copies=await page.locator('.person-contact .acts button',{hasText:'Copy'}).evaluateAll(all=>all.map(b=>Math.round(b.getBoundingClientRect().right)));
 assert.ok(copies.length>1&&new Set(copies).size===1,String(copies));  // one column
 // the account: masked, its message one press away, and the whole number nowhere in the page until Copy
 const bank=page.locator('.person-contact .kv',{hasText:'Bank'});
 assert.equal(await bank.locator('[data-fact-forget="9"]').count(),1);  // a wrong one can go
 assert.match(await bank.innerText(),/BE68 •••• 7034\s+Your message on WhatsApp, Sep 3/);
 assert.equal(await bank.locator('[data-quote-event="12"]').count(),1);
 assert.ok(!(await page.content()).includes('5390'));
 await bank.getByRole('button',{name:'Copy'}).click();await page.locator('#toast',{hasText:'Copied.'}).waitFor({state:'attached'});
 assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),'BE68539007547034');
 assert.deepEqual(calls.pop(),{action:'person_account',args:{node_id:node.id,fact_id:9}});
 // two that can't both be true: the other under the first, one press settles it
 const differs=page.locator('.known-differs');assert.match(await differs.textContent(),/^Also noted: Lou lives in Porto\./);
 await differs.getByRole('button',{name:'Use this one'}).click();await page.locator('#toast',{hasText:'Saved.'}).waitFor({state:'attached'});
 assert.deepEqual(calls.pop(),{action:'fact_settle',args:{shown:1,other:4,keep:'other'}});
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 assert.deepEqual(errors,[]);console.log('person sections: all checks passed');
}finally{await browser?.close();server.close()}
