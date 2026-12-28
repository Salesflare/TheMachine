import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Someone who left their organization (machine/people/departures.py): one line on their page, with its source, Not right and who to write to
// instead; and the same line, quiet, on a draft to that address, in the send sheet and in a new email. Made-up people, nothing sent.
// SHOT_DIR=... saves screenshots.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()+n*864e5).toISOString(),date=n=>day(n).slice(0,10);
const PAT='pat@oak.example',KIM='kim@oak.example',ID='1234567890abcdef',REV='1234567890ab',BOTH='0011223344556677',REV2='abcdefabcdef';
const left={address:PAT,organization:'Oak Ltd',organization_id:'org:oak.example',last_day:date(-3),said_on:date(-2),event_id:7,write_to_instead:[{name:'Kim Doe',email:KIM,id:'email:'+KIM}]};
const base={kind:'person',strength:3.1,closeness:'close',last_at:day(-1),signals:80,usual_gap_days:3,quiet:false,role:null,role_by:null,org:'org:oak.example',org_name:'Oak Ltd',org_by:'email',side:'work',edited:[],phones:[],
 profile:{title:'Head of purchasing'},links:[],recent:[],around:[],open:{},details:{on:true,phones:[],addresses:[],either:{},hidden:[]}};
const pat={...base,id:'email:'+PAT,name:'Pat Moor',emails:[{value:PAT,by:'messages'}],left:[left]};
const kim={...base,id:'email:'+KIM,name:'Kim Doe',emails:[{value:KIM,by:'messages'}]};
const mail={kind:'email',label:'Send email',revision:REV,account_id:'mail',from:'sam@acme.example',to:[PAT],cc:[],bcc:[],subject:'The spring order',body:'Hi Pat,\n\nShall we plan the spring order?\n\nSam',left:{[PAT]:left}};
const both={...mail,revision:REV2,to:['lou@fern.example',PAT],subject:'The meeting on Friday',left:{[PAT]:{...left,last_day:date(20),write_to_instead:[]}}};
const card=(id,title,a)=>({id,title,body:'Drafted the email.',status:'prepared',event_ids:[1],next_action:a,next_actions:[a],outcome:JSON.stringify({state:'needs_you',needs:'Check the email and send it'}),scope:'work',created_at:day(0)});
const calls=[];let gone=false;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card(ID,'Plan the spring order',mail),card(BOTH,'Agree on Friday',both)],promises:[],connectors:[],suggestion_counts:{prepared:2},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const node=url.searchParams.get('node');res.end(JSON.stringify(node===kim.id?kim:node?{...pat,left:gone?undefined:pat.left}:{projects:[],people:[pat,kim],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){let b='';for await(const c of req)b+=c;const call=JSON.parse(b);if(call.action!=='todo_ready')calls.push(call);
  if(call.action==='graph_detail'){res.end(JSON.stringify({field:'left',value:PAT,values:[{value:PAT,agrees:true,said:[{source:'automatic_reply',at:left.said_on,event_id:7}]}],before:[],own:false,can_say_not_right:true}));return}
  if(call.action==='graph_not_right')gone=!call.args.undo;
  if(call.action==='compose_from'){res.end(JSON.stringify({from:[{account_id:'mail',from:'sam@acme.example',area:''}],default:'sam@acme.example',to_name:'Pat Moor',node_id:pat.id,left:{[PAT]:left}}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOT_DIR;if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,700,'light'],[1440,900,'dark']]){
  gone=false;calls.length=0;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-GB'}),page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const root='http://127.0.0.1:'+server.address().port+'/',shot=name=>shots&&page.screenshot({path:`${shots}/${name}-${scheme}-${width}x${height}.png`});
  const fits=async what=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`no sideways scroll: ${what} ${width}`);
  // Their page
  await page.goto(root+'#graph/'+encodeURIComponent(pat.id));
  const line=page.locator('.person-left');await line.waitFor();
  assert.match(await line.textContent(),/^Left Oak Ltd, last day .+ · Write to Kim Doe instead$/);
  await fits('page');await shot('page');
  await line.locator('[data-known]').click();
  await page.locator('.known-box').waitFor();
  assert.match(await page.locator('.known-box').textContent(),/^Their automatic reply, /);
  await page.locator('[data-known-all]').click();assert.equal(await page.locator('.known-box [data-quote-event="7"]').count(),1);
  await shot('page-source');
  await page.locator('[data-known-wrong]').click();await line.waitFor({state:'detached'});
  assert.deepEqual(calls.find(c=>c.action==='graph_not_right'),{action:'graph_not_right',args:{node_id:pat.id,field:'left',value:PAT}});
  await page.locator('#toast button').click();await line.waitFor();
  await line.locator('[data-node]').click();await page.waitForFunction(()=>document.querySelector('#people-view h2, #people-view h1, #people-view .name-row')?.textContent.includes('Kim Doe'));
  assert.equal(calls.some(c=>/compose|confirm|send/.test(c.action)),false,'the link only opens their page');
  // The draft and the send sheet
  await page.goto('about:blank');await page.goto(root);await page.evaluate(()=>refresh());
  const why=page.locator(`#task-${ID} .draft-why`);await why.waitFor();
  assert.match(await why.textContent(),/^Left Oak Ltd, last day .+ · Write to Kim Doe \(kim@oak\.example\) instead$/);
  await fits('draft');await shot('draft');
  await page.locator(`#task-${ID} [data-smart="${REV}"]`).click();await page.locator('#send-dialog').waitFor({state:'visible'});
  const note=page.locator('#send-bounce');
  assert.equal(await note.textContent(),await why.textContent());assert.ok(await note.evaluate(e=>e.classList.contains('quiet')));
  assert.ok(await page.locator('#send-confirm').isEnabled(),'never in the way of Send');
  await fits('sheet');await shot('sheet');
  await page.keyboard.press('Escape');await page.locator('#send-dialog').waitFor({state:'hidden'});
  await page.locator(`#task-${BOTH} [data-smart="${REV2}"]`).click();await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.match(await note.textContent(),/^pat@oak\.example · Leaves Oak Ltd, last day [^·]+$/);
  await page.keyboard.press('Escape');await page.locator('#send-dialog').waitFor({state:'hidden'});
  // A new email to that address
  await page.evaluate(to=>lazyRun('compose',()=>openCompose(to)),PAT);await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.match(await note.textContent(),/^Left Oak Ltd/);await shot('compose');
  assert.equal(calls.some(c=>/confirm|compose_email/.test(c.action)),false);
  assert.deepEqual(errors,[]);await context.close();
 }
 // The last day itself, in the evening west of Greenwich: it isn't over yet
 {const context=await browser.newContext({locale:'en-US',timezoneId:'America/Los_Angeles'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await page.clock.install({time:Date.parse('2026-12-31T04:00:00Z')});await page.goto('http://127.0.0.1:'+server.address().port+'/');
  assert.match(await page.evaluate(()=>leftLine({organization:'Oak Ltd',last_day:'2026-12-31'})),/^Leaves Oak Ltd, last day /);await context.close()}
 console.log('departures: all checks passed');
}finally{await browser?.close();server.close()}
