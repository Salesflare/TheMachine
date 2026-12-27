import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// How do you know this? on someone's page (dashboard/graph-details-from.js, machine/people/detail_page.py): nothing extra until a
// detail is pressed, then one line under it; All sources lists them; Not right takes the value away, with Undo; two
// values nobody can choose between show both, one press picks. At 390 and 1440, light and dark. SHOT_DIR=… saves
// screenshots. Made-up people only.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()+n*864e5).toISOString(),Y=new Date().getFullYear();
const ID='email:sam.rivera@globex.example';
const fresh=(on=true)=>({id:ID,kind:'person',name:'Sam Rivera',strength:3.4,closeness:'close',last_at:day(-1),signals:40,
 ids:['+32470000001','sam.rivera@globex.example'],usual_gap_days:3,side:'work',edited:[],org:'org:globex.example',org_name:'Globex',
 phones:[{value:'+32470000001',by:'messages'}],emails:[{value:'sam.rivera@globex.example',by:'messages'}],
 profile:{title:'Head of Sales',location:'Ghent, Belgium',linkedin_url:'https://www.linkedin.com/in/sam-rivera-example'},fields:[],tags:[],links:[],recent:[],around:[],open:{},
 birthday:{value:'--03-04',month:3,day:4,year:null,source:'google',at:'2026-11-01',...(on?{either:[{value:'--03-04',month:3,day:4,year:null,source:'google'},{value:'--04-03',month:4,day:3,year:null,source:'facebook'}]}:{})},
 ...(on?{details:{on:true,phones:[{value:'+3290000002',place:'work',by:'google'}],places:{'+32470000001':'mobile'},
  addresses:[{value:'{"line":"Kouter 12, 9000 Gent, Belgium"}',line:'Kouter 12, 9000 Gent, Belgium',place:'work'}],either:{}}}:{})});
const TITLE={field:'title',value:'Head of Sales',own:false,can_say_not_right:true,
 sources:[{source:'linkedin',value:'Head of Sales',agrees:true,at:`${Y}-12-12`,first:`${Y}-11-20`,event_id:null},{source:'google',value:'Head of Sales',agrees:true,at:`${Y}-12-20`,first:`${Y}-12-01`,event_id:null},
  {source:'salesforce',value:'Account Executive',agrees:false,at:`${Y}-10-02`,first:`${Y}-10-02`,event_id:41}],
 before:[{value:'Sales Lead',source:'linkedin',until:`${Y}-11-20`}]};
let person=fresh();const calls=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('node')?person:{projects:[],people:[person],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);if(action.startsWith('graph_'))calls.push({action,args});
  if(action==='graph_detail'){res.end(JSON.stringify(args.field==='title'?TITLE:{field:args.field,value:args.value||'x',own:false,can_say_not_right:args.field!=='name',before:[],
   sources:[{source:args.field==='name'?'messages':'google',value:args.field==='address'?'Kouter 12, 9000 Gent, Belgium':args.value||'Sam Rivera',agrees:true,at:`${Y}-12-20`,first:`${Y}-12-01`,event_id:null}]}));return}
  if(action==='graph_not_right')person={...person,profile:{...person.profile,title:args.undo?'Head of Sales':'Account Executive'}};
  if(action==='graph_birthday')person={...person,birthday:{value:'--04-03',month:4,day:3,year:null,source:'owner',at:'2026-12-01'}};
  res.end('{}');return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;const shots=process.env.SHOT_DIR;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 if(shots)await mkdir(shots,{recursive:true});
 for(const [width,height,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark'],[1440,700,'light']]){
  const tag=`${width}x${height}-${scheme}`;calls.length=0;person=fresh(false);
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:width<500?3:2,isMobile:width<500,hasTouch:width<500}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/detail-${name}-${tag}.png`})};
  const wide=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll at '+tag);
  await page.goto('http://127.0.0.1:'+server.address().port+'/#graph/'+encodeURIComponent(ID));
  const card=page.locator('#people-view .person-page');await card.waitFor();
  assert.equal(await card.locator('[data-known],[data-pick]').count(),0,'off: the page as it was');await shot('0-off');
  const before=await card.locator('.person-head').boundingBox();
  person=fresh();await page.evaluate(()=>people(graphNode,true));await card.locator('[data-known=title]').waitFor();
  assert.equal((await card.locator('.person-head').boundingBox()).height,before.height,'on: the head takes no more room');
  assert.equal(await card.locator('.known-box').count(),0);
  assert.deepEqual(await card.locator('.person-contact .kv .k').allTextContents(),['Phone','Phone','Email','LinkedIn','Address','Birthday']);
  assert.match(await card.locator('.bday-row .bday').textContent(),/^March 4 \(Google contacts\) or April 3 \(Facebook\)$/);
  await wide();await shot('1-page');
  // One press: one line, as said
  await card.locator('[data-known=title]').click();const box=card.locator('.known-box');await box.waitFor();
  assert.equal(await box.locator('p>span').first().textContent(),'LinkedIn, December 12 · Also Google contacts · Before: Sales Lead, until November 20');
  assert.deepEqual(await box.locator('button').allTextContents(),['All sources','Not right']);
  assert.equal((await card.locator('.person-head').boundingBox()).height,before.height,'opened: nothing in the head moves');
  await wide();await shot('2-line');
  await box.locator('[data-known-all]').click();
  assert.deepEqual((await box.locator('li').allTextContents()).map(x=>x.replace(/\s+/g,' ')),['Head of Sales LinkedIn, December 12','Head of Sales Google contacts, December 20','Account Executive Salesforce, October 2 · Read','Sales Lead LinkedIn, until November 20']);
  await wide();await shot('3-all');
  // Another detail: the first line goes; the same again: closed
  await card.locator('[data-known=address]').click();await card.locator('.kv+.known-box').waitFor();assert.equal(await box.count(),1);
  assert.equal(calls.at(-1).args.value,'{"line":"Kouter 12, 9000 Gent, Belgium"}');await shot('4-address');
  await card.locator('[data-known=address]').click();assert.equal(await box.count(),0);
  // Not right: gone, with Undo
  await card.locator('[data-known=title]').click();await box.locator('[data-known-wrong]').click();
  await page.locator('#toast',{hasText:'Taken away. It won’t come back here.'}).waitFor();
  assert.deepEqual(calls.at(-1),{action:'graph_not_right',args:{node_id:ID,field:'title',value:'Head of Sales'}});
  await card.locator('[data-known=title]',{hasText:'Account Executive'}).waitFor();await shot('5-not-right');
  await page.locator('#toast button',{hasText:'Undo'}).click();await card.locator('[data-known=title]',{hasText:'Head of Sales'}).waitFor();
  assert.equal(calls.at(-1).args.undo,true);
  // Two dates: one press picks
  await card.locator('[data-pick=birthday]').nth(1).click();await card.locator('.bday-row .sub',{hasText:'Added by you'}).waitFor();
  assert.deepEqual(calls.at(-1),{action:'graph_birthday',args:{node_id:ID,month:4,day:3,year:''}});
  assert.deepEqual(errors,[]);await context.close();
 }
 console.log('detail page dashboard ok');
}finally{await browser?.close();server.close()}
