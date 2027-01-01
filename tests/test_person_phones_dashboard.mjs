import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Someone with six numbers (dashboard/graph-record.js): the page shows three, the messages' first, and the rest behind Show
// all; Edit lists the same six in the same order, each with where it comes from; taking one away or adding one sends only
// that. At 390 and 1440, light and dark. SHOT_DIR=… saves screenshots. Made-up people only.
const dashboard=await dashboardPage();
const ID='email:sam.rivera@globex.example',day=n=>new Date(Date.now()+n*864e5).toISOString();
const fresh=()=>({id:ID,kind:'person',name:'Sam Rivera',strength:3.4,closeness:'close',last_at:day(-1),signals:40,ids:['+32470000061','sam.rivera@globex.example'],
 usual_gap_days:3,side:'work',edited:['phones'],org:'org:globex.example',org_name:'Globex',emails:[{value:'sam.rivera@globex.example',by:'messages'}],
 phones:[{value:'+32470000061',by:'messages'},{value:'+32 470 00 00 66',by:'owner'}],profile:{title:'Head of Sales',location:'Ghent, Belgium'},
 details:{on:true,phones:[{value:'+5511900000065',place:null,by:'signature'},{value:'+32470000062',place:'mobile',by:'google'},{value:'+32470000063',place:'home',by:'google'},{value:'+3290000064',place:'work',by:'outlook'}],
  places:{'+32470000061':'mobile'},addresses:[],either:{}},fields:[],tags:[],links:[],recent:[],around:[],open:{}});
const SIX=['+32470000061','+32 470 00 00 66','+5511900000065','+32470000062','+32470000063','+3290000064'];
let person=fresh();const calls=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('node')?person:{projects:[],people:[person],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);
  if(action==='graph_person_edit'){calls.push(args);const gone=args.fields.phones?.remove||[],stay=x=>!gone.includes(x.value);
   person={...person,phones:[...person.phones.filter(stay),...(args.fields.phones?.add||[]).map(value=>({value,by:'owner'}))],details:{...person.details,phones:person.details.phones.filter(stay)}}}
  res.end('{}');return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;const shots=process.env.SHOT_DIR;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 if(shots)await mkdir(shots,{recursive:true});
 for(const [width,height,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]){
  const tag=`${width}-${scheme}`;person=fresh();calls.length=0;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:width<500?3:2,isMobile:width<500,hasTouch:width<500}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/phones-${name}-${tag}.png`})};
  const wide=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll at '+tag);
  await page.goto('http://127.0.0.1:'+server.address().port+'/#graph/'+encodeURIComponent(ID));
  const card=page.locator('#people-view .person-page');await card.waitFor();
  const shown=()=>card.locator('.person-contact a[href^="tel:"]').evaluateAll(all=>all.filter(a=>a.offsetParent).map(a=>a.getAttribute('href').slice(4)));
  const plain=all=>all.map(v=>v.replace(/ /g,''));
  // Three, and the rest behind Show all
  assert.deepEqual(await shown(),plain(SIX.slice(0,3)),tag);await wide();await shot('1-page');
  const more=card.locator('[data-phones-all]');assert.equal(await more.textContent(),'Show all');
  // Edit: the same six, in the page's order, each with where it comes from
  await card.locator('[data-org-edit]').first().click();const list=card.locator('.pf-list[data-kind=phones]');await list.waitFor();
  assert.deepEqual(await list.locator('input').evaluateAll(all=>all.map(i=>i.value)),SIX,tag);
  assert.deepEqual(await list.locator('small').allTextContents(),['Your messages · Mobile','Added by you','Their email signature','Google contacts · Mobile','Google contacts · Home','Outlook contacts · Work']);
  for(const i of await list.locator('input').all())assert.ok(await i.evaluate(e=>e.scrollWidth<=e.clientWidth+1),'the whole number shows at '+tag);
  await wide();await list.evaluate(e=>e.scrollIntoView({block:'center'}));await shot('2-edit');
  // Nothing changed: nothing sent
  await card.locator('[data-org-save]').click();await list.waitFor({state:'hidden'});assert.equal(calls.length,0);
  // One taken away: only that one is sent, and only that one is gone
  await card.locator('[data-org-edit]').first().click();await list.locator('[data-pf-remove]').nth(3).click();await card.locator('[data-org-save]').click();
  await page.locator('#toast',{hasText:'Saved.'}).waitFor();await list.waitFor({state:'hidden'});
  assert.deepEqual(calls,[{node_id:ID,fields:{phones:{add:[],remove:['+32470000062']}}}]);
  await more.click();assert.deepEqual(await shown(),plain(SIX.filter(v=>v!=='+32470000062')),tag);assert.equal(await more.count(),0);
  assert.equal(await page.evaluate(()=>document.activeElement.getAttribute('href')),'tel:+32470000063','the keyboard goes on at the first new one');
  await page.evaluate(()=>people(graphNode,true));await page.waitForTimeout(200);assert.equal((await shown()).length,5,'still open after a refresh');
  await wide();await shot('3-all');
  // One added, one corrected, and a wrong one says why
  await card.locator('[data-org-edit]').first().click();await card.locator('[data-pf-add=phones]').click();await list.locator('input').last().fill('call me');
  await card.locator('[data-org-save]').click();assert.equal(await card.locator('#pe-err-phones').textContent(),'call me is not a phone number');assert.equal(calls.length,1);
  await list.locator('input').last().fill('+32 470 00 00 67');await list.locator('input').nth(1).fill('+32 470 00 00 68');await card.locator('[data-org-save]').click();
  await list.waitFor({state:'hidden'});
  assert.deepEqual(calls.at(-1).fields,{phones:{add:['+32 470 00 00 68','+32 470 00 00 67'],remove:['+32 470 00 00 66']}});
  // Three or fewer: no Show all
  person={...fresh(),details:{on:true,phones:[{value:'+32470000062',place:null,by:'google'}],places:{},addresses:[],either:{}}};
  await page.evaluate(()=>{phonesAll='';return people(graphNode,true)});await card.locator('a[href="tel:+32470000062"]').waitFor();
  assert.equal((await shown()).length,3);assert.equal(await more.count(),0);
  assert.deepEqual(errors,[]);await context.close();
 }
 console.log('person phones dashboard ok');
}finally{await browser?.close();server.close()}
