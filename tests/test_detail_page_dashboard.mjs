import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// How do you know this? on someone's page (dashboard/graph-record.js, machine/people/detail_page.py): nothing extra until a
// detail is pressed, then one line under it; All sources lists them; Not right takes the value away, with Undo; two
// values nobody can choose between show both, one press picks; the Picture dialog says who gave it; an organization's page
// does the same. At 390 and 1440, light and dark. SHOT_DIR=… saves
// screenshots. Made-up people only.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()+n*864e5).toISOString(),Y=new Date().getFullYear();
const PIC='api/person-photo?p='+'0a'.repeat(16);
const ID='email:sam.rivera@globex.example';
const fresh=(on=true)=>({id:ID,kind:'person',name:'Sam Rivera',strength:3.4,closeness:'close',last_at:day(-1),signals:40,
 ids:['+32470000001','sam.rivera@globex.example'],usual_gap_days:3,side:'work',edited:[],org:'org:globex.example',org_name:'Globex',
 phones:[{value:'+32470000001',by:'messages'}],emails:[{value:'sam.rivera@globex.example',by:'messages'}],
 profile:{photo:PIC,title:'Head of Sales',location:'Ghent, Belgium',linkedin_url:'https://www.linkedin.com/in/sam-rivera-example'},fields:[],tags:[],links:[],recent:[],around:[],open:{},
 birthday:{value:'--03-04',month:3,day:4,year:null,source:'google',at:'2026-11-01',...(on?{either:[{value:'--03-04',month:3,day:4,year:null,source:'google'},{value:'--04-03',month:4,day:3,year:null,source:'facebook'}]}:{})},
 ...(on?{details:{on:true,phones:[{value:'+3290000002',place:'work',by:'google'}],places:{'+32470000001':'mobile'},
  addresses:[{value:'{"line":"Kouter 12, 9000 Gent, Belgium"}',line:'Kouter 12, 9000 Gent, Belgium',place:'work'}],either:{}}}:{})});
const TITLE={field:'title',value:'Head of Sales',own:false,can_say_not_right:true,
 values:[{value:'Head of Sales',agrees:true,said:[{source:'linkedin',at:`${Y}-12-12`,event_id:null},{source:'google',at:`${Y}-12-20`,event_id:null}]},
  {value:'Account Executive',agrees:false,said:[{source:'salesforce',at:`${Y}-10-02`,event_id:41}]}],
 before:[{value:'Sales Lead',source:'linkedin',until:`${Y}-11-20`}]};
const GONE={...TITLE,value:'',can_say_not_right:false,values:[{...TITLE.values[0],agrees:false},TITLE.values[1]]};
const ORG='org:globex.example';
const org=on=>({id:ORG,kind:'org',name:'Globex',strength:3,closeness:'close',last_at:day(-1),signals:40,ids:['globex.example'],people:[{id:ID,name:'Sam Rivera'}],side:'work',edited:[],fields:[],tags:[],links:[],recent:[],around:[],open:{},
 profile:{website:'https://globex.example',linkedin_url:'https://www.linkedin.com/company/globex-example',about:'Globex makes pumps for ships and harbors.',industry:'Machinery',city:'Ghent',country:'Belgium'},...(on?{details:{on:true,phones:[{value:'+3292251122'}],addresses:[{value:'{"line":"Meir 5, 2000 Antwerpen"}',line:'Meir 5, 2000 Antwerpen',people:['Ann Maes','Bo Claes','Eva Smet','Tom Baert']},{value:'{"line":"Kouter 12, 9000 Gent"}',line:'Kouter 12, 9000 Gent',people:['Lee Bos','Kim Peeters']}]}}:{})});
let person=fresh();const calls=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('node')===ORG?org(true):url.searchParams.get('node')?person:{projects:[],people:[person],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);if(action.startsWith('graph_'))calls.push({action,args});
  if(action==='graph_detail'){res.end(JSON.stringify(args.field==='title'?(person.profile.title?TITLE:GONE):{field:args.field,value:args.value||'x',own:false,can_say_not_right:args.field!=='name',before:[],
   values:[{value:args.field==='address'?'Kouter 12, 9000 Gent, Belgium':args.value||'Sam Rivera',agrees:true,said:[{source:args.field==='name'?'messages':args.node_id===ORG?'lookup':'google',at:`${Y}-12-20`,event_id:null}]}]}));return}
  if(action==='graph_not_right')person={...person,profile:{...person.profile,title:args.undo?'Head of Sales':''},details:{...person.details,hidden:args.undo?[]:['title']}};
  if(action==='graph_birthday')person={...person,birthday:{value:'--04-03',month:4,day:3,year:null,source:'owner',at:'2026-12-01'}};
  res.end('{}');return}
 if(url.pathname==='/api/person-photo'){res.setHeader('Content-Type','image/webp');res.end(await readFile(new URL('../brand/wave-look.webp',import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){try{const data=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').at(-1)]||'application/octet-stream');res.end(data)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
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
  assert.deepEqual((await box.locator('li').allTextContents()).map(x=>x.replace(/\s+/g,' ')),['Head of Sales LinkedIn, December 12 · Google contacts, December 20','Account Executive Salesforce, October 2 Read','Sales Lead LinkedIn, until November 20']);
  await wide();await shot('3-all');
  // By keyboard: the detail shows its ring, Tab goes into the line and on to what follows the detail, Escape closes it
  const at=()=>page.evaluate(()=>{const e=document.activeElement;return e.dataset.known||(e.closest('.known-box')?'box':'on')}),title=card.locator('[data-known=title]');
  await title.click();await box.waitFor({state:'detached'});await page.keyboard.press('Enter');await box.waitFor();
  assert.notEqual(await title.evaluate(e=>getComputedStyle(e).boxShadow+getComputedStyle(e).outlineStyle),'nonenone','a ring');await shot('9-ring');
  await page.keyboard.press('Tab');assert.equal(await at(),'box');await page.keyboard.press('Shift+Tab');assert.equal(await at(),'title');
  await page.keyboard.press('Tab');await page.keyboard.press('Tab');assert.equal(await at(),'box');await page.keyboard.press('Tab');assert.notEqual(await at(),'box');assert.notEqual(await at(),'title');
  await page.keyboard.press('Shift+Tab');assert.equal(await at(),'title','what follows the detail');
  await page.keyboard.press('Tab');await page.keyboard.press('Escape');assert.equal(await box.count(),0);assert.equal(await at(),'title');assert.ok(await card.isVisible());
  await title.click();await box.waitFor();
  // Another detail: the first line goes; the same again: closed
  await card.locator('[data-known=address]').click();await card.locator('.kv+.known-box').waitFor();assert.equal(await box.count(),1);
  assert.equal(calls.at(-1).args.value,'{"line":"Kouter 12, 9000 Gent, Belgium"}');await shot('4-address');
  await card.locator('[data-known=address]').click();assert.equal(await box.count(),0);
  // Not right: gone, with Undo
  await card.locator('[data-known=title]').click();await box.locator('[data-known-wrong]').click();
  await page.locator('#toast',{hasText:'Removed. It won’t come back.'}).waitFor();
  assert.deepEqual(calls.at(-1),{action:'graph_not_right',args:{node_id:ID,field:'title',value:'Head of Sales'}});
  await card.locator('.person-job [data-known=title]').waitFor({state:'detached'});
  await page.waitForFunction(()=>getComputedStyle(document.querySelector('#toast')).opacity==='1');await shot('5-not-right');
  const [said,undo]=await page.evaluate(()=>{const r=document.createRange(),t=document.querySelector('#toast');r.selectNodeContents(t.firstChild);const a=r.getBoundingClientRect(),b=t.querySelector('button').getBoundingClientRect();return [a.top+a.height/2,b.top+b.height/2]});
  assert.ok(Math.abs(said-undo)<4,'Undo on the same line at '+tag);
  // What is older is only in Edit, under All sources
  await card.locator('[data-org-edit]').first().click();await card.locator('.pf-from [data-known=title]').click();await card.locator('.pf-form .known-box li').first().waitFor();
  assert.deepEqual((await card.locator('.pf-form .known-box li').allTextContents()).map(x=>x.replace(/\s+/g,' '))[1],'Account Executive Salesforce, October 2 Read');
  await wide();await shot('6-edit');await card.locator('[data-org-cancel]').click();
  await page.locator('#toast button',{hasText:'Undo'}).click();await card.locator('[data-known=title]',{hasText:'Head of Sales'}).waitFor();
  assert.equal(calls.at(-1).args.undo,true);
  // Two dates: one press picks
  await card.locator('[data-pick=birthday]').nth(1).click();await card.locator('.bday-row [data-known=birthday]').waitFor();assert.equal(await card.locator('.bday-row .sub').count(),0);  // its source is one press away, as every detail's
  assert.deepEqual(calls.at(-1),{action:'graph_birthday',args:{node_id:ID,month:4,day:3,year:''}});
  // The Picture dialog: one line on who gave it
  await card.locator('[data-pic-edit]').first().click();await page.locator('#crm-form [data-pic-known]',{hasText:/^Google contacts, December 20$/}).waitFor();
  assert.ok(calls.some(c=>c.action==='graph_detail'&&c.args.node_id===ID&&c.args.field==='picture'));await wide();await shot('7-picture');
  await page.keyboard.press('Escape');
  // An organization's page
  await page.evaluate(id=>people(id),ORG);const other=page.locator('#people-view .org-page');await other.waitFor();
  // What its people's email signatures have in common: the number, and each office with whose it is
  assert.deepEqual((await other.locator('.person-contact .kv').allInnerTexts()).slice(2).map(x=>x.replace(/\s+/g,' ').trim()),['Phone +32 9 225 11 22 Copy','Address Meir 5, 2000 Antwerpen Ann Maes, Bo Claes and 2 more Copy','Address Kouter 12, 9000 Gent Lee Bos, Kim Peeters Copy']);
  await other.locator('[data-known=website]').click();await other.locator('.known-box',{hasText:'December 20'}).waitFor();
  assert.equal(calls.at(-1).args.node_id,ORG);await wide();await shot('8-organization');
  assert.deepEqual(errors,[]);await context.close();
 }
 console.log('detail page dashboard ok');
}finally{await browser?.close();server.close()}
