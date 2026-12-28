import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The people around someone on their page (people_relations, machine/graph/together.py), for four made-up kinds of people: a close
// friend nobody named yet (Friend, Family, Other), a colleague, a customer and a parent at school. Nothing to say, no
// section. At 390 and 1440, light and dark. SHOT_DIR=… saves screenshots.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()+n*864e5).toISOString(),date=n=>day(n).slice(0,10);
const who=(id,name)=>({id:'wa:'+id,name});
const base={kind:'person',strength:3.1,closeness:'close',last_at:day(-1),signals:80,usual_gap_days:3,quiet:false,role:null,role_by:null,org:null,edited:[],phones:[],emails:[],
 profile:{},links:[{id:'wa:9',kind:'person',name:'An old link'}],recent:[],around:[],open:{},role_worked:null,role_ask:false,near:{}};
const PEOPLE={
 friend:{...base,id:'wa:1',name:'Tilde Maren',side:'personal',role_ask:true,phones:[{value:'+32 470 00 00 01',by:'messages'}],
  near:{groups:[{name:'Sunday climbers',people:[who(11,'Joris Vale'),who(12,'Ama Rook')]}]}},
 colleague:{...base,id:'email:ivo@home.example',name:'Ivo Hartmann',side:'work',org:'org:home.example',org_name:'Tideline',org_by:'email',profile:{title:'Head of operations'},role_worked:{colleague:true},
  near:{together:[{id:'email:pia@home.example',name:'Pia Sund',days:41,last:date(-2),both_at:'Tideline'},{id:'email:lou@northwind.example',name:'Lou Abara',days:12,last:date(-9)},
   {id:'email:max@northwind.example',name:'Maximiliane von Hohenstein-Rosenberg',days:5,last:date(-30)}]}},
 customer:{...base,id:'email:lou@northwind.example',name:'Lou Abara',side:'work',org:'org:northwind.example',org_name:'Northwind',org_by:'email',profile:{title:'Purchasing lead'},
  role_worked:{org:'Northwind',role:'customer'},open:{known:[{id:1,text:'Prefers French, also in mail.',part:'about'},{id:2,text:'You give Lou ten percent off from the third order on.',part:'write'},
   {id:3,text:'Off on Wednesdays.'},{id:4,text:'Invoices go to Kit, with Lou in copy.',part:'write'}]},near:{together:[{id:'email:ivo@home.example',name:'Ivo Hartmann',days:12,last:date(-9)}],
   same_org:{name:'Northwind',people:[{id:'email:max@northwind.example',name:'Maximiliane von Hohenstein-Rosenberg'},{id:'email:kit@northwind.example',name:'Kit Oyelaran'}]}}},
 parent:{...base,id:'wa:4',name:'Noor Dekker',side:'personal',role:'mother of a classmate',role_by:'review',role_quote:'I am Finn’s mum, he is in class 3B too',role_event_id:7,
  near:{groups:[{name:'Parents 3B',people:[who(41,'Sam Okoro'),who(42,'Elif Aydin'),who(43,'Bea Lindqvist')]},{name:'School run Tuesday',people:[]}]}},
 stranger:{...base,id:'email:una@northwind.example',name:'Una Bright',side:'work',org:'org:northwind.example',org_name:'Northwind',org_by:'email',near:{},
  known:{introduce:[{id:'email:ivo@home.example',name:'Ivo Hartmann',days:12,last:date(-9)},{id:'email:max@northwind.example',name:'Maximiliane von Hohenstein-Rosenberg',days:3,last:date(-40)},{id:'email:ira@northwind.example',name:'Ira Kovacs',days:2,last:date(-12),at:'Northwind'}]}},
 brought:{...base,id:'email:kit@northwind.example',name:'Kit Oyelaran',side:'work',near:undefined,links:[],known:{first_through:{id:'email:ivo@home.example',name:'Ivo Hartmann',on:date(-90),event_id:7}}},
 company:{...base,kind:'org',id:'org:northwind.example',name:'Northwind',links:[],near:undefined,domain:'northwind.example',
  known:{known:[{id:'email:lou@northwind.example',name:'Lou Abara',last:date(-3)},{id:'email:max@northwind.example',name:'Maximiliane von Hohenstein-Rosenberg',last:date(-30)}]}},
 closed:{...base,kind:'org',id:'org:fernhill.example',name:'Fernhill',links:[],near:undefined,domain:'fernhill.example',
  known:{through:[{id:'email:ivo@home.example',name:'Ivo Hartmann',days:12,last:date(-9),with:{id:'email:lou@northwind.example',name:'Lou Abara'}}]}},
 quiet:{...base,id:'wa:5',name:'Remy Falk',side:'personal'}};
const calls=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const node=url.searchParams.get('node');
  res.end(JSON.stringify(node?Object.values(PEOPLE).find(p=>p.id===node)||PEOPLE.quiet:{projects:[],people:Object.values(PEOPLE),quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const call=JSON.parse(body);if(call.action!=='todo_ready')calls.push(call);res.end('{}');return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 if(process.env.SHOT_DIR)await mkdir(process.env.SHOT_DIR,{recursive:true});
 for(const [width,height,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:process.env.SHOT_DIR?3:1}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  const open=async kind=>{await page.goto('about:blank');await page.goto('http://127.0.0.1:'+server.address().port+'/#graph/'+encodeURIComponent(PEOPLE[kind].id));
   const card=page.locator('#people-view .person-page');await card.waitFor();
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`no sideways scroll: ${kind} ${width} ${scheme}`);
   if(process.env.SHOT_DIR)await card.screenshot({path:`${process.env.SHOT_DIR}/around-${kind}-${width}-${scheme}.png`});
   return card};
  // "To you" on the first line's baseline, however many lines are under it
  const level=async card=>{const off=await card.locator('.kv-role').evaluate(row=>{const base=el=>{const m=document.createElement('span');m.style.cssText='display:inline-block;width:0;height:0';el.prepend(m);const y=m.getBoundingClientRect().bottom;m.remove();return y};
   return Math.abs(base(row.querySelector('.k'))-base(row.querySelector('.v>:first-child')))});assert.ok(off<1,`To you is ${off} px off its first line at ${width}`)};
  let card=await open('friend');
  assert.deepEqual(await card.locator('.kv-role [data-role-tap]').allTextContents(),['Friend','Family','Other']);
  const taps=await card.locator('[data-role-tap]').evaluateAll(all=>all.map(b=>{const r=b.getBoundingClientRect(),s=getComputedStyle(b);return [r.height,s.borderTopWidth,s.borderBottomWidth,s.borderInlineEndWidth]}));
  for(const [high,...edges] of taps){assert.ok(width>480?high<=32:high>=40,`a tap of ${high} at ${width}`);assert.deepEqual(edges,['1px','1px','1px'])}
  await level(card);
  assert.match(await card.locator('.person-near').textContent(),/Sunday climbersGroup you share, also with Joris Vale, Ama Rook/);
  assert.equal(await card.locator('.near-note').count(),0);  // nothing said about two people: no line on what it can't see
  assert.equal(await card.getByText('An old link').count(),0);  // the section takes the place of the linked people
  await card.locator('[data-role-tap="friend"]').click();
  await page.waitForFunction(()=>true);await page.locator('#toast',{hasText:'Saved.'}).waitFor({state:'attached'});
  assert.deepEqual(calls.at(-1),{action:'graph_role',args:{node_id:'wa:1',role:'friend'}});
  await card.locator('[data-role-tap=""]').click();
  assert.ok(await page.evaluate(()=>document.activeElement?.name==='role'));  // Other: in your words
  card=await open('colleague');await level(card);
  assert.match(await card.locator('.kv-role').textContent(),/Colleague/);assert.equal(await card.locator('[data-role-tap]').count(),0);
  assert.match(await card.locator('.near-row').first().textContent(),/^Pia SundSeen together on 41 days, last on .+ · Both at Tideline$/);
  assert.equal(await card.locator('.near-row').count(),3);
  assert.equal(await card.locator('.near-note').textContent(),'Only from the past year, and only where you were there too.');
  card=await open('customer');
  assert.match(await card.locator('.kv-role').textContent(),/At Northwind \(customer\)/);
  assert.match(await card.locator('.person-near').textContent(),/You also know them at Northwind/);
  // about them first, then how to write to them; one nobody sorted stays with the first
  assert.deepEqual(await page.locator('#people-view .graph-known').evaluateAll(all=>all.map(l=>l.children.length)),[2,2]);
  assert.match(await page.locator('#people-view .graph-known').first().textContent(),/Prefers French.*Off on Wednesdays/s);
  assert.equal(await page.locator('#people-view .known-write').textContent(),'When you write to Lou');
  if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/facts-${width}-${scheme}.png`,fullPage:true});
  card=await open('parent');
  assert.match(await card.locator('.kv-role').textContent(),/Mother of a classmate/);
  assert.match(await card.locator('.near-row').last().textContent(),/^School run TuesdayGroup you share$/);
  // who the owner knows at an organization, who could introduce the owner, and the first mail (people_known, machine/graph/who_knows.py)
  card=await open('stranger');
  assert.match(await card.locator('.person-known').textContent(),/^Who could introduce youIvo HartmannSeen together on 12 days, last on /);
  assert.match(await card.locator('.person-known').textContent(),/Ira KovacsBoth at Northwind, on the same mail on 2 days$/);
  card=await open('brought');
  assert.match(await card.locator('.person-about').textContent(),/First in touchThrough a mail from Ivo Hartmann, /);
  card=await open('company');
  assert.match(await card.locator('.person-known').textContent(),/^Who you know thereLou AbaraIn touch both ways, last on .+Maximiliane.+$/);
  assert.equal(await card.locator('.person-known .near-row').count(),2);
  card=await open('closed');
  assert.match(await card.locator('.person-known').textContent(),/^Who could introduce youIvo HartmannSeen together on 12 days with Lou Abara$/);
  card=await open('quiet');assert.equal(await card.locator('.person-near').count(),0);
  assert.deepEqual(errors,[]);await context.close();
 }
 console.log('people around: all checks passed');
}finally{await browser?.close();server.close()}
