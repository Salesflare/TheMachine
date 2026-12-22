import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Shared Graph on the dashboard (machine/shared_graph/core.py): Mine / Team on People, a quiet "via <name>", a thread's Team or
// Only you label that changes with one tap, Keep private, the teammates' lines and Ask <name>, and the member prompt on
// the Fleet tab, a member's ask to stop sharing (Approve) and the owner's own Stop sharing my Work, and a teammate's
// thread with its attachments (one to open, one too large to share). No sideways scroll at 390 and 1440.
const dashboard=await dashboardPage();
const FL='fl_'+'c'.repeat(16),day=new Date().toISOString().slice(0,10),at=new Date().toISOString();
const later=new Date(Date.now()+20*3600e3).toISOString();
// an element screenshot that waits out a re-render of the pane
const fleetPaneReload=async page=>{await page.evaluate(async()=>{await fleetView(true);const p=document.querySelector('[data-shared-fleet]');if(p)await sharedLoad(p.dataset.sharedFleet,true)})};
const shot=async(loc,path)=>{for(let i=0;;i++){try{return await loc.screenshot({path})}catch(err){if(i>4)throw err;await new Promise(r=>setTimeout(r,400))}}};
const sharing=[{fleet:FL,name:'Acme',admin:true,confirmed:true,prompts:[],off:null,waiting:0,week:null,teammates:1,started:false,paused:null,require:['mail'],
 connections:[{id:'work',service:'gmail',email:'olive@acme.example',kind:'mail',work:true,company:true,personal:false,required:true,on:true},{id:'cal',service:'calendar',email:'olive@acme.example',kind:'calendar',work:true,company:true,personal:false,required:false,on:true},
  {id:'gh',service:'github',email:'olive@acme.example',kind:'other',work:true,company:true,personal:false,required:false,on:true},
  {id:'side',service:'gmail',email:'olive@sideco.example',kind:'mail',work:true,company:false,personal:false,required:false,on:false},
  {id:'home',service:'gmail',email:'olive@home.example',kind:'mail',work:false,company:false,personal:true,required:false,on:false}],
 people:[{member:'m_kim',name:'Kim Lee',state:'not_started'},{member:'m_tom',name:'Tom Ray',state:'sharing'},{member:'m_old',name:'Pat Old',state:'removed'}],
 new_devices:[{member:'m_kim2',name:'Kim Lee',fp:'ef56 ab12 cd34 ef56 ab12 cd34',from:later}]}];
const T=(id,title,company,why,view='team')=>({event_id:id,title,with:company,company,at,view,share:'team',why});
const overview={sorted:{client:1113,sensitive:265,internal:41,personal:262,unsure:12,other:138},unsorted:4,shared:1100,waiting:3,held:265,sent:0,more:0,
 threads:[T(51,'Renewal quote for 40 seats','Northwind','Goes within the hour: client thread with Northwind'),T(52,'Onboarding call notes','Globex','Goes within the hour: client thread with Globex','wait')],
 unsure:[{...T(61,'Listy x Umbrella','Umbrella','Only you: not sure it\'s client work','ask'),group:'Partner and listing exchanges',suggest:'team'},
  {...T(62,'Rankr x Umbrella','Hooli','Only you: not sure it\'s client work','ask'),group:'Partner and listing exchanges',suggest:'team'},
  {...T(63,'Quick catch-up','Northfund','Only you: not sure it\'s client work','ask'),group:'Investors and buyers',suggest:'people'}],unsure_more:0,
 groups:[{name:'Partner and listing exchanges',suggest:'team',count:2},{name:'Investors and buyers',suggest:'people',count:1}],
 teammates:[{fleet:FL,member:'m_kim',name:'Kim Lee'},{fleet:FL,member:'m_tom',name:'Tom Ray'}],
 by_hand:[{...T(71,'Board pack draft','Vandelay','Only you: you chose this','private'),share:'only_you',shared_with:['Kim Lee']}],records:[{node_id:'org:initech',name:'Initech',kind:'org'}],
 rules:[{key:'@stark.example',choice:'private',name:'Stark',at}],preview:{threads:1113,orgs:[{name:'Northwind',key:'@northwind.example',threads:84},{name:'Globex',key:'@globex.example',threads:61},{name:'Umbrella',key:'@umbrella.example',threads:12}],more:212}};
let noTeam=false;  // nobody OK'd yet: nothing from the team, and nothing goes
let overviewHeld=null;  // a slow What's shared overview: answered once this resolves
let fleetStamp=null;  // the status's Fleet change marker: it moves when an admin's OK reached this Machine
const TID=FL+':m_ada:'+'e'.repeat(32),FILE='f'.repeat(32);
const thread={subject:'Rollout timeline',at,via:'Ada',messages:[{at,from:'Ada <ada@acme.example>',body:'Here is the plan.',attachments:[{name:'rollout-plan.pdf',size:182000,file:FILE},{name:'all-hands.mp4',size:48000000,too_large:true}]}]};
const lee={id:'email:lee@client.example',kind:'person',name:'Lee Client',strength:3,closeness:'close',last_at:day,signals:2,ids:['lee@client.example'],via:'via Ada'};
const robin={id:'team:'+'d'.repeat(32),kind:'person',name:'Robin Shore',strength:1,closeness:'regular',last_at:day,signals:0,team_only:true,role:'Founder',org_name:'Shore Co',via:'via Ada'};
let share={share:'team',fixed:false,why:'Client'};
const detail=()=>({...lee,links:[],open:{you_promised:[],they_promised:[],cards:[],facts:[]},around:[],keep_private:false,
 timeline:{whose:'team',has_team:true,total:6},
 recent:[{id:41,kind:'gmail.message',account_id:'work',from:'Lee Client',from_me:false,occurred_at:at,title:'Renewal',preview:'Can you send the quote?',share},
  {id:TID,subject:'Rollout timeline',at,messages:1},{id:FL+':m_ada:'+'a'.repeat(32),subject:'Due diligence call',at,messages:1,kind:'meetings'},{id:FL+':m_ada:'+'b'.repeat(32),subject:'Can we test the API?',at,messages:3,kind:'intercom'}].map(r=>r.id===41?r:{...r,team:'thread',via:['Ada']}).concat(
  [{at,line:'Lee asked for the renewal quote',via:['Ada']},{at,line:'Lee signed the order form.',via:['Ada','Kim','Tom']}].map(r=>({...r,team:'line'}))),
 team:{via:'via Ada',people:[{fleet:FL,member:'m_ada',name:'Ada',score:2,left:false}]}});
const fleet={on:true,kinds:{},kind_rules:{},no_details:[],scoped:[],scopes:{},waiting:[],asked:[],log:[],notices:[],
 fleets:[{id:FL,kind:'work',label:'Work Fleet',name:'Acme',asks:[],people:[{member_id:'me',name:'Sam Doe',role:'owner',me:true,email:'sam@acme.example'},
  {member_id:'m_kim',name:'Kim Lee',role:'member',email:'kim@acme.example'}],members:[],rules:{},exceptions:{}}],
 shared:{prompts:[{id:'p1',kind:'member',fleet:FL,fleet_name:'Acme',name:'Kim Lee',email:'kim@acme.example',fp:'ab12 cd34 ef56 ab12 cd34 ef56'},
  {id:'p2',kind:'optout',fleet:FL,fleet_name:'Acme',name:'Tom Ray',email:'tom@acme.example',fp:'cd34 ef56 ab12 cd34 ef56 ab12'}],shares:[],accounts:[],can_share:[],graph:sharing}};
const calls=[],opened=[];
let connWait=0,connFail=false;  // a slow or failing save of a connection's switch
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 // the page's own images (the logo, the empty states' stickers), as machine/config.py's BRAND_ASSETS serves them
 const art=url.pathname.match(/^\/brand\/([a-z0-9-]+\.(png|webp))$/);
 if(art){try{const b=await readFile(new URL('../brand/'+({'avatar.png':'app-icon-192.png','favicon-32.png':'app-icon-192.png'}[art[1]]||art[1]),import.meta.url));res.setHeader('Content-Type','image/'+art[2]);return res.end(b)}catch{res.statusCode=404;return res.end()}}
 if(url.pathname==='/api/status')return res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],fleet:{on:true,waiting:0,stamp:fleetStamp}}));
 if(url.pathname==='/api/graph'){
  if(url.searchParams.get('node'))return res.end(JSON.stringify(detail()));
  if(url.searchParams.get('thread')===TID)return res.end(JSON.stringify(thread));
  if(url.searchParams.get('view')==='shared'){assert.equal(url.searchParams.get('fleet'),FL);await overviewHeld;return res.end(JSON.stringify(overview))}
  const team=url.searchParams.get('view')==='team';
  return res.end(JSON.stringify({projects:[],quiet:[],new:[],orgs:[],boards:[],sharing,people:team?(noTeam?[]:[lee,robin]):[{...lee,via:undefined}],...(team?{team:true,held:[]}:{})}))}
 if(url.pathname==='/api/fleet')return res.end(JSON.stringify(fleet));
 if(url.pathname==='/api/originals'){opened.push(url.searchParams.get('event'));return res.end(JSON.stringify({originals:[]}))}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const call=JSON.parse(body);if(call.action!=='todo_ready')calls.push(call);
  if(call.action==='graph_share'){share={share:call.args.share,fixed:false,why:'By hand'};if(call.args.event_id===41&&call.args.share==='only_you')return res.end(JSON.stringify({ok:true,suggest:{key:'@client.example',name:'Client Co',choice:'private'}}))}
  if(call.action==='graph_start')sharing[0].started=true;
  if(call.action==='graph_connection'){await new Promise(r=>setTimeout(r,connWait));if(connFail){res.statusCode=400;return res.end(JSON.stringify({error:'Could not save that.'}))}sharing[0].connections.find(c=>c.id===call.args.account).on=call.args.on}
  if(call.action==='graph_policy')sharing[0].require=call.args.require;
  if(call.action==='graph_pause')sharing[0].paused=call.args.on?{by:'Ada',at:'2026-10-24T09:00:00+00:00',removed:!!call.args.remove}:null;
  if(call.action==='graph_optout')sharing[0].off=call.args.off?'asked':null;
  return res.end(JSON.stringify({ok:true}))}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 // Just joined, not confirmed by an admin's Machine yet: no Mine / Team; the Graph's lists and the Fleet say whose OK it
 // waits for, by name. Once an admin OKs it, Mine / Team shows within seconds, without a reload. Light and dark.
 for(const [width,scheme] of [[390,'light'],[1440,'light'],[390,'dark'],[1440,'dark']]){
  const was={...sharing[0]},shared=fleet.shared.prompts,crew=fleet.fleets[0].people;
  Object.assign(sharing[0],{confirmed:false,admin:false,admins:['Olive Park','Ada Stone'],teammates:0,people:[],new_devices:[]});fleet.shared.prompts=[];
  // a plain member who just joined; the two admins it waits for are in People with their badge
  fleet.fleets[0].people=[{member_id:'me',name:'Sam Doe',role:'member',me:true,email:'sam@acme.example'},
   {member_id:'m_olive',name:'Olive Park',role:'owner',email:'olive@acme.example'},{member_id:'m_ada',name:'Ada Stone',role:'admin',email:'ada@acme.example'}];
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/#graph=projects');
  const note=page.locator('[data-graph-panel="projects"] .team-wait');await note.waitFor();
  // an empty list says it in place of its empty state; a list with rows has it above them
  assert.equal((await note.innerText()).replace(/\s+/g,' ').trim(),"Waiting for Olive Park or Ada Stone to share the team's data with you. The team's records show here then.");
  assert.equal(await page.locator('[data-graph-panel="projects"]').getByText('No projects yet.').count(),0);
  // the sticker loads: the line is there before its image is
  await page.waitForFunction(()=>{const i=document.querySelector('[data-graph-panel="projects"] img.sticker');return i&&i.complete&&i.naturalWidth>0},null,{timeout:15000});
  assert.equal(await page.locator('[data-graph-team]').count(),0);
  assert.equal(await page.locator('[data-graph-panel="people"] .team-wait').count(),1);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/graph-waiting-${width}-${scheme}.png`});
  await page.goto('http://127.0.0.1:'+server.address().port+'/#fleet');
  const wait=page.locator('.graph-own.team-wait');await wait.waitFor();
  assert.equal(await wait.innerText(),"Waiting for Olive Park or Ada Stone to share the team's data with you. The team's records show in your Graph then.");
  assert.match(await page.locator('#fleet-m-m_ada').innerText(),/Ada Stone\s*Admin/);
  assert.doesNotMatch(await page.locator('#fleet-m-me').innerText(),/owner|admin/);
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/fleet-waiting-${width}-${scheme}.png`});
  // The admin OKs: the Machine's directory changes (status fleet.stamp), and Mine / Team shows without a reload
  await page.goto('http://127.0.0.1:'+server.address().port+'/#graph=projects');
  await note.waitFor();
  const asked=Date.now();Object.assign(sharing[0],was);fleetStamp='ok-'+width+scheme;
  await page.locator('[data-graph-team]').first().waitFor({timeout:15000});
  await page.locator('#people .team-wait').first().waitFor({state:'detached',timeout:5000});
  assert.ok(Date.now()-asked<8000,'Mine / Team within seconds of the OK');
  assert.deepEqual(errors,[]);
  await context.close();
  fleet.shared.prompts=shared;fleet.fleets[0].people=crew;fleetStamp=null;
 }
 // The admin's side: the new member's OK waits under To-dos as well as in the Fleet tab, light and dark
 for(const [width,scheme] of [[390,'light'],[1440,'light'],[390,'dark'],[1440,'dark']]){
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  await page.locator('#suggestions #fleet-share-p1').waitFor();
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/admin-ask-todos-${width}-${scheme}.png`});
  await page.goto('http://127.0.0.1:'+server.address().port+'/#fleet');
  await page.locator('#fleet-view [data-share-ok="p1"]').first().waitFor();
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/admin-ask-fleet-${width}-${scheme}.png`});
  assert.deepEqual(errors,[]);
  await context.close();
 }
 // Before an admin OKs a teammate's Machine: Team says nothing came yet and when sharing starts, not that it already does
 for(const width of [390,1440]){
  noTeam=true;sharing[0].teammates=0;
  const context=await browser.newContext({viewport:{width,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/#graph=people');
  await page.locator('[data-graph-team="team"]').click();
  await page.locator('.empty',{hasText:'Nothing from the team yet.'}).waitFor();
  assert.match(await page.locator('.share-note').innerText(),/^Sharing starts once you OK a teammate's Machine\. Personal never\. See what's shared$/);
  await page.goto('http://127.0.0.1:'+server.address().port+'/#fleet');
  await page.locator('.graph-own').waitFor({state:'attached'});
  assert.match(await page.locator('.graph-own').textContent(),/Your Work goes to the team once you OK a teammate's Machine\./);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.deepEqual(errors,[]);
  await context.close();
  noTeam=false;sharing[0].teammates=1;
 }
 for(const width of [390,1440]){
  share={share:'team',fixed:false,why:'Client'};calls.length=0;sharing[0].off=null;
  const context=await browser.newContext({viewport:{width,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('dialog',d=>d.accept());
  // no card that asks each person to start: being in the Work Fleet is the choice, the first share goes within the hour
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  await page.locator('#suggestions').waitFor({state:'attached'});
  await new Promise(r=>setTimeout(r,300));
  assert.equal(await page.locator('#fleet-start-'+FL).count(),0);
  // the admin's Team Graph OKs wait under To-dos too, not only in the Fleet tab: one answer counts for the team
  await page.locator('#suggestions #fleet-share-p1').waitFor();
  assert.match(await page.locator('#fleet-share-p1').innerText(),/Kim Lee joined Acme\. Share the team's Graph with them\?\s+Needs you\s+Fleet[\s\S]*?kim@acme\.example\s+Only admins decide this, once for the whole team\.[\s\S]*Share\s+Not now$/);
  assert.match(await page.locator('#fleet-share-p2').innerText(),/Tom Ray asks to stop sharing their Work with the team\.[\s\S]*Approve\s+Not now$/);
  if(width===1440)await page.locator('#fleet-share-p1').screenshot({path:(process.env.SHOTS||'/tmp')+'/graph-ask-suggestion-1440.png'});
  await page.goto('http://127.0.0.1:'+server.address().port+'/#graph=people');
  await page.locator('[data-graph-team="team"]').waitFor();
  // Mine has no via; Team has the teammates' people with a quiet "via Ada"
  assert.equal(await page.locator('.via').count(),0);
  await page.locator('[data-graph-team="team"]').click();
  await page.locator('article[data-node]',{hasText:'Robin Shore'}).waitFor();
  assert.match(await page.locator('article[data-node]',{hasText:'Robin Shore'}).innerText(),/via Ada/);
  assert.match(await page.locator('.share-note').innerText(),/^Work goes to Acme within the hour\. Personal never\. See what's shared$/);
  assert.equal(await page.locator('[data-share-now]').count(),0);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  // A record: the thread's label changes with one tap, Keep private, the team's line and Ask Ada
  await page.locator('article[data-node]',{hasText:'Lee Client'}).click();
  const chip=page.locator('[data-share-event="41"]');await chip.waitFor();
  assert.equal((await chip.innerText()).trim(),'Team');
  // the marker says why, and switches in its own small panel; a pattern asks once to make it a rule
  await chip.click();
  await page.locator('#share-pop').waitFor();
  assert.match(await page.locator('#share-pop').innerText(),/^Client\s+Keep private\s+See what's shared$/);  // before the first share nothing went, so nothing to unshare
  if(width===390)await page.screenshot({path:(process.env.SHOTS||'/tmp')+'/shared-pop-390.png'});
  await page.locator('#share-pop [data-pop-set]').click();
  await page.waitForFunction(()=>document.querySelector('[data-share-event="41"]')?.textContent.trim()==='Only you');
  assert.deepEqual(calls.find(c=>c.action==='graph_share'),{action:'graph_share',args:{event_id:41,share:'only_you'}});
  await page.locator('#share-pop',{hasText:'Always keep threads with Client Co private?'}).waitFor();
  await page.locator('#share-pop [data-pop-rule]').click();
  for(let i=0;i<30&&!calls.find(c=>c.action==='graph_rule');i++)await new Promise(r=>setTimeout(r,100));
  assert.deepEqual(calls.find(c=>c.action==='graph_rule'),{action:'graph_rule',args:{key:'@client.example',choice:'private',name:'Client Co'}});
  await page.locator('#share-pop').waitFor({state:'detached'});
  assert.match(await page.locator('.keep-private').innerText(),/Not shared with your team yet\./);
  // The team's line and threads are in the Timeline, each saying who it came from, under Mine · Team
  const tl=page.locator('.graph-timeline');assert.equal(await page.locator('.team-block').count(),0);
  assert.match(await tl.locator('.ge-team',{hasText:'Lee asked for the renewal quote'}).innerText(),/via Ada/);
  // one event several teammates had is one line that names them all
  assert.equal(await tl.locator('.ge-team',{hasText:'Lee signed the order form'}).count(),1);
  const via=tl.locator('.ge-team',{hasText:'Lee signed the order form'}).locator('.ge-via');
  assert.equal(await via.innerText(),'via Ada, Kim +1');
  assert.match(await via.getAttribute('title'),/via Ada, Kim,? and Tom$/);
  await via.click();
  assert.match(await page.locator('#share-pop').innerText(),/via Ada, Kim,? and Tom$/);
  await page.keyboard.press('Escape');
  // an event line reads like a title: no closing period, from a Machine that still writes one too
  assert.equal(await tl.locator('.ge-team h4',{hasText:'Lee signed the order form'}).innerText(),'Lee signed the order form');
  // A shared board's whole timeline: a meeting and an Intercom conversation say what they are
  assert.equal(await tl.locator('[data-team-thread]',{hasText:'Due diligence call'}).getAttribute('aria-label'),'Calendar: Due diligence call');
  assert.match(await tl.locator('[data-team-thread]',{hasText:'Can we test the API?'}).innerText(),/3 messages · \d\d?:\d\d( [AP]M)? · via Ada/);
  assert.equal(await tl.locator('[data-team-thread]',{hasText:'Can we test the API?'}).getAttribute('aria-label'),'Intercom: Can we test the API?');
  await shot(tl,(process.env.SHOTS||'/tmp')+'/team-timeline-'+width+'.png');
  await page.locator('[data-keep-private]').first().click();
  await new Promise(r=>setTimeout(r,300));
  assert.equal(calls.some(c=>c.action==='graph_private'&&c.args.node_id===lee.id&&c.args.private===true),true);
  // A shared thread opens like an own one, with its files
  await page.locator('[data-team-thread]',{hasText:'Rollout timeline'}).click();
  await page.locator('#email-dialog[open] .team-files li').nth(1).waitFor();
  const link=page.locator('#email-dialog .team-files a',{hasText:'rollout-plan.pdf'});
  assert.equal(await link.getAttribute('href'),'api/team-file?thread='+encodeURIComponent(TID)+'&file='+FILE);
  assert.match(await page.locator('#email-dialog .team-files li').nth(1).innerText(),/all-hands\.mp4\s+too large to share/);
  assert.equal(await page.locator('#email-dialog .team-files a').count(),1);
  assert.match(await page.locator('#email-dialog .email-text').innerText(),/Here is the plan\./);
  await page.keyboard.press('Escape');await page.locator('#email-dialog[open]').waitFor({state:'detached'});
  await page.locator('.team-ask summary').click();
  await page.locator('.team-ask-form button.primary').click();
  await new Promise(r=>setTimeout(r,300));
  const ask=calls.find(c=>c.action==='graph_ask');
  assert.equal(ask?.args.member_id,'m_ada');assert.equal(ask?.args.fleet,FL);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  // The Fleet tab: OK for a new member's Machine to get the team's Graph
  await navClick(page.locator('nav [data-tab="fleet"]'));
  await page.locator('.fleet-box h3',{hasText:'Team Graph'}).waitFor();
  const box=page.locator('.fleet-box',{hasText:'Team Graph'});
  assert.match(await box.innerText(),/Kim Lee joined Acme\. Share the team's Graph with them\?/);
  assert.match(await box.innerText(),/Kim Lee has a new Machine\. It gets the team's Graph from /);
  if(width===1440)await box.screenshot({path:(process.env.SHOTS||'/tmp')+'/shared-teamgraph-1440.png'});
  assert.match(await box.innerText(),/Tom Ray asks to stop sharing their Work with the team\./);
  await box.locator('[data-share-ok="p2"][data-choice="yes"]').click();
  await new Promise(r=>setTimeout(r,300));
  assert.deepEqual(calls.find(c=>c.action==='fleet_share_ok'),{action:'fleet_share_ok',args:{id:'p2',choice:'yes'}});
  // no more asking an admin to stop: each person picks their connections, except what the Fleet requires
  assert.equal(await box.locator('[data-graph-optout]').count(),0);
  assert.equal(await box.locator('[data-shared-open]',{hasText:'Choose connections'}).count(),1);
  assert.match(await page.locator('.graph-own').innerText(),/Acme requires your Work email\./);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  // What's shared: one place with counts, the first share's look-over, Share these?, what went with why and Unshare, and what stays
  // drawn before the overview comes: the status, the tiles at their size and the connections, its lists one Loading… box;
  // once it is here, the numbers fill in and nothing above the lists moves
  let release;overviewHeld=new Promise(r=>{release=r});
  await page.goto('http://127.0.0.1:'+server.address().port+'/#shared='+FL);
  const pane=page.locator('[data-shared-fleet="'+FL+'"]');
  await pane.locator('.shared-tiles[aria-busy="true"]').waitFor();
  assert.equal(await pane.locator('.shared-conns').count(),1);
  assert.match(await pane.locator('.shared-first[aria-busy="true"]').innerText(),/^Before the first share\s+Loading…$/);
  assert.match(await pane.locator('[aria-busy="true"]').last().innerText(),/^Loading…$/);
  // where each box sits in the pane and how tall it is, read at once (the page may still be scrolling to the pane)
  const rects=()=>pane.evaluate(p=>{const top=p.getBoundingClientRect().top;return ['.shared-status','.shared-conns'].map(s=>{const r=p.querySelector(s).getBoundingClientRect();return [Math.round(r.top-top),Math.round(r.height)]})});
  const placed=await rects();
  release();overviewHeld=null;
  await pane.locator('.shared-tiles:not([aria-busy])').waitFor();
  assert.deepEqual(await rects(),placed);
  assert.match(await pane.locator('.shared-status .sub').innerText(),/^Starts within the hour\. Keep anything private first\.$/);
  assert.deepEqual(await pane.locator('.shared-tile span').allInnerTexts(),['Client','Sensitive','Not sure','Personal','Internal','Not client','Not sorted yet','Sent']);
  assert.match(await pane.locator('.shared-tile').first().innerText(),/1,113|1\.113|1113/);
  assert.match(await pane.locator('.shared-first').innerText(),/1,?113 client threads with these organizations go to the team\. Keep any private first\.[\s\S]*Share now\s+It goes by itself within the hour\. Nothing to confirm\.$/);
  assert.equal(await pane.locator('.shared-how').getAttribute('open'),'');
  assert.match(await pane.locator('.shared-how').innerText(),/Shared boards\s+The people you pick get each project's full timeline: email, meetings, Intercom, chats, to-dos and moves\./);
  await shot(pane.locator('.shared-how'),(process.env.SHOTS||'/tmp')+'/shared-how-'+width+'.png');
  if(width===1440)await page.screenshot({path:(process.env.SHOTS||'/tmp')+'/shared-pane-1440.png',fullPage:true});
  if(width===390)await page.screenshot({path:(process.env.SHOTS||'/tmp')+'/shared-pane-390.png',fullPage:true});
  await pane.locator('.shared-first [data-shared-rule]').first().click();
  await new Promise(r=>setTimeout(r,300));
  assert.deepEqual(calls.filter(c=>c.action==='graph_rule').at(-1),{action:'graph_rule',args:{key:'@northwind.example',choice:'private',name:'Northwind'}});
  // Share these?: one group per kind of thread, the review's suggestion first; plain Share is the whole team, Share with… chosen people
  const groups=pane.locator('.shared-group');
  assert.deepEqual(await groups.locator('.shared-group-head strong').allInnerTexts(),['Partner and listing exchanges','Investors and buyers']);
  assert.match(await pane.locator('.shared-ask').innerText(),/Share with team goes to everyone in the Fleet\. Share with… goes only to the teammates you pick\./);
  assert.deepEqual(await groups.nth(0).locator('.actions button').allInnerTexts(),['Share with team','Share with…','Keep private']);
  assert.deepEqual(await groups.nth(1).locator('.actions button').allInnerTexts(),['Share with…','Share with team','Keep private']);
  // one primary in the box: the first group's suggestion; the next says its own in words
  assert.equal(await pane.locator('.shared-ask button.primary').count(),1);
  assert.equal(await groups.nth(0).locator('.actions button.primary').innerText(),'Share with team');
  assert.match(await groups.nth(1).innerText(),/Suggested: Share with…/);
  assert.equal(await groups.nth(0).locator('[data-shared-pick]').first().isVisible(),false);  // closed: one tap decides the whole group
  await groups.nth(0).locator('summary').click();
  assert.equal(await groups.nth(0).locator('summary').innerText(),'Show 2 threads');
  for(const colorScheme of ['light','dark']){await page.emulateMedia({colorScheme});await shot(pane.locator('.shared-ask'),(process.env.SHOTS||'/tmp')+'/share-these-'+width+'-'+colorScheme+'.png')}
  await page.emulateMedia({colorScheme:'light'});
  for(const x of await groups.nth(0).locator('[data-shared-pick]').all())await x.uncheck();
  assert.equal(await groups.nth(0).locator('[data-shared-many="team"]').isDisabled(),true);
  assert.equal(await groups.nth(1).locator('[data-shared-many="team"]').isDisabled(),false);  // each group on its own
  await groups.nth(0).locator('[data-shared-pick][value="61"]').check();
  await groups.nth(0).locator('[data-shared-many="team"]').click();
  await page.locator('#toast',{hasText:'Shared 1 with your team.'}).waitFor();
  assert.deepEqual(calls.find(c=>c.action==='graph_share_many'),{action:'graph_share_many',args:{event_ids:[61],share:'team'}});
  await new Promise(r=>setTimeout(r,500));
  assert.equal(await pane.locator('.shared-group').nth(0).locator('details').getAttribute('open'),'');  // still open after the reload
  await pane.locator('.shared-group').nth(1).locator('[data-shared-many="people"]').click();
  const sheet=page.locator('#share-people[open]');await sheet.waitFor();
  assert.equal(await sheet.locator('h2').innerText(),'Share 1 thread with…');
  assert.deepEqual(await sheet.locator('.sp-people label').allInnerTexts(),['Kim Lee','Tom Ray']);
  await sheet.locator('.sp-people input').first().check();
  assert.equal(await sheet.locator('.sp-line').innerText(),'Goes to Kim Lee only, also if sensitive. Not to the rest of the team.');
  if(width===390)await shot(sheet,(process.env.SHOTS||'/tmp')+'/share-these-people-390.png');
  await sheet.locator('button.primary').click();
  await page.locator('#toast',{hasText:'Shared 1 thread with Kim Lee only.'}).waitFor();
  assert.deepEqual(calls.filter(c=>c.action==='graph_share_many').at(-1),{action:'graph_share_many',args:{event_ids:[63],share:'people',people:[{fleet:FL,member:'m_kim'}]}});
  assert.match(await pane.locator('.shared-kept').innerText(),/Board pack draft\s+Only you and Kim Lee/);
  // a subject opens the owner's own message, in Share these? and in what went
  for(const list of ['.shared-ask','.shared-out']){const title=pane.locator(list+' [data-shared-read]').first();if(!await title.count())continue;
   const id=await title.getAttribute('data-shared-read');await title.click();await page.locator('#email-dialog[open]').waitFor();
   // the dialog opens before it asks for the message: wait for the answer, not just the dialog
   await page.locator('#email-content',{hasText:'The original is no longer available.'}).waitFor();
   assert.equal(opened.at(-1),id);await page.keyboard.press('Escape');await page.locator('#email-dialog[open]').waitFor({state:'detached'})}
  assert.ok(opened.length>=1);
  await pane.locator('.shared-out [data-shared-set="51"]').click();
  await page.locator('#toast',{hasText:"Kept private. It won't go."}).waitFor();
  assert.deepEqual(calls.filter(c=>c.action==='graph_share').at(-1),{action:'graph_share',args:{event_id:51,share:'only_you'}});
  assert.match(await pane.locator('.shared-kept').innerText(),/Stark\s+Always only you/);
  // the admin's switch for the whole Fleet: Off asks once whether what went stays or is removed everywhere
  await new Promise(r=>setTimeout(r,800));  // the pane reloads after the actions above
  // each connection by its proper name (GitHub, not github): Work on, personal off, the required one can't be turned off
  const conns=pane.locator('.shared-conns');
  assert.match(await conns.innerText(),/^Your connections\s+What feeds Acme's Graph\. Acme's Work starts on\. Other companies' start off\. Personal never goes\.\s+Gmail · olive@acme\.example\s+Required by Acme\s+Google Calendar · olive@acme\.example\s+Work\s+GitHub · olive@acme\.example\s+Work\s+Gmail · olive@sideco\.example\s+Other company, not shared\s+Gmail · olive@home\.example\s+Personal, never shared$/);
  assert.equal(await conns.locator('[data-graph-conn="work"]').isDisabled(),true);
  if(width===1440)await shot(conns,(process.env.SHOTS||'/tmp')+'/shared-connections-1440.png');
  if(width===390)await shot(conns,(process.env.SHOTS||'/tmp')+'/shared-connections-390.png');
  // personal has no switch at all; another company's mailbox is off until its owner turns it on
  assert.equal(await conns.locator('[data-graph-conn="home"]').count(),0);
  // the switch moves at once, before the Machine has saved it (a slow save here)
  connWait=1500;
  await conns.locator('[data-graph-conn="side"]').click();
  assert.equal(await conns.locator('[data-graph-conn="side"]').getAttribute('aria-checked'),'true');
  assert.equal(await conns.locator('[data-graph-conn="side"]').isDisabled(),false);
  await page.locator('#toast',{hasText:'Shared with the team.'}).waitFor();
  assert.deepEqual(calls.filter(c=>c.action==='graph_connection').at(-1),{action:'graph_connection',args:{fleet:FL,account:'side',on:true}});
  assert.equal(await pane.locator('.shared-conns [data-graph-conn="side"]').getAttribute('aria-checked'),'true');
  // a failed save moves it back and says why
  connFail=true;
  await pane.locator('.shared-conns [data-graph-conn="side"]').click();
  assert.equal(await pane.locator('.shared-conns [data-graph-conn="side"]').getAttribute('aria-checked'),'false');
  await page.locator('#toast',{hasText:'Could not save that.'}).waitFor();
  assert.equal(await pane.locator('.shared-conns [data-graph-conn="side"]').getAttribute('aria-checked'),'true');
  connFail=false;connWait=0;
  // an admin requires the Work calendar too
  await new Promise(r=>setTimeout(r,800));
  // requiring something asks the admin to confirm first; Cancel leaves it as it was
  const consent=page.locator('#share-consent');
  // what the window itself says: a message from just before is inside it too, so it isn't behind it
  const ownText=w=>w.evaluate(d=>{const t=d.querySelector('#toast'),all=d.innerText.trim(),said=t?.innerText.trim();return said&&all.endsWith(said)?all.slice(0,-said.length).trim():all});
  await pane.locator('[data-graph-require="calendar"]').check();
  await consent.waitFor({state:'visible'});
  assert.match(await ownText(consent),/^Require everyone's Work calendar\?[\s\S]*As an admin, you confirm Acme has told its people\.\s+Require it\s+Cancel$/);
  await shot(consent,(process.env.SHOTS||'/tmp')+'/shared-require-consent-'+width+'.png');
  await consent.locator('button[value="cancel"]').click();
  await consent.waitFor({state:'hidden'});
  await page.waitForFunction(()=>!document.querySelector('[data-graph-require="calendar"]').checked);
  assert.equal(calls.filter(c=>c.action==='graph_policy').length,0);
  await pane.locator('[data-graph-require="calendar"]').check();
  await consent.locator('#share-consent-ok').click();
  await page.locator('#toast',{hasText:'Required for everyone in the Fleet.'}).waitFor();
  assert.deepEqual(calls.filter(c=>c.action==='graph_policy').at(-1),{action:'graph_policy',args:{fleet:FL,require:['mail','calendar']}});
  await new Promise(r=>setTimeout(r,800));
  const sw=pane.locator('[data-graph-switch]');
  assert.equal(await sw.getAttribute('aria-checked'),'true');
  assert.match(await pane.locator('.shared-switch').innerText(),/^Share the Graph in this Fleet\s*Experimental\s+On for everyone\. New and still changing\.$/);
  const offAsk=pane.locator('.shared-off-ask');
  const openOff=async()=>{for(let i=0;i<4;i++){await pane.locator('[data-graph-switch]').click();try{await offAsk.waitFor({state:'visible',timeout:1500});await new Promise(r=>setTimeout(r,300));if(await offAsk.isVisible())return}catch{}}throw new Error('the Off question did not open')};
  await openOff();
  assert.match(await offAsk.innerText(),/^Turn off sharing for everyone\?\s+Nothing new goes\. What went stays on teammates' Machines, unless you remove it\. Someone may have read it already\.\s+Turn off\s+Turn off and remove shared data\s+Cancel$/);
  if(width===1440)await shot(pane.locator('.shared-status'),(process.env.SHOTS||'/tmp')+'/shared-switch-1440.png');
  await offAsk.locator('[data-off-cancel]').click();
  assert.equal(await offAsk.isHidden(),true);
  await openOff();
  await offAsk.locator('[data-remove]').click();
  await page.locator('#toast',{hasText:"Sharing is off. Teammates' Machines delete what they got."}).waitFor();
  assert.deepEqual(calls.filter(c=>c.action==='graph_pause').at(-1),{action:'graph_pause',args:{fleet:FL,on:true,remove:true}});
  await pane.locator('[data-graph-switch][aria-checked="false"]').waitFor();
  await new Promise(r=>setTimeout(r,800));
  assert.match(await pane.locator('.shared-status .sub').innerText(),/^Off for everyone, turned off by Ada\. Nothing new goes\. What went was removed from the team's Machines\.$/);
  if(width===1440)await shot(pane.locator('.shared-status'),(process.env.SHOTS||'/tmp')+'/shared-switch-off-1440.png');
  // turning it on asks the admin to confirm what goes and that the people were told
  await pane.locator('[data-graph-switch]').click();
  await consent.waitFor({state:'visible'});
  assert.match(await ownText(consent),/^Share the Graph in Acme\?[\s\S]*client email threads, with attachments[\s\S]*As an admin, you confirm Acme may share this Work mail and has told its people\.[\s\S]*Turn on\s+Cancel$/);
  await shot(consent,(process.env.SHOTS||'/tmp')+'/shared-switch-consent-'+width+'.png');
  await consent.locator('#share-consent-ok').click();
  await page.locator('#toast',{hasText:'Sharing is on for everyone.'}).waitFor();
  assert.deepEqual(calls.filter(c=>c.action==='graph_pause').at(-1),{action:'graph_pause',args:{fleet:FL,on:false}});
  await pane.locator('[data-graph-switch][aria-checked="true"]').waitFor();
  await pane.locator('[data-graph-start]').click();
  await new Promise(r=>setTimeout(r,500));
  assert.deepEqual(calls.find(c=>c.action==='graph_start'),{action:'graph_start',args:{fleet:FL}});
  // once started, what went can be unshared, and the toast says honestly what that does
  await pane.locator('.shared-out h3',{hasText:'Shared'}).waitFor();
  await pane.locator('.shared-out [data-shared-set="51"]',{hasText:'Unshare'}).click();
  await page.locator('#toast',{hasText:"Unshared. Teammates' Machines delete their copy. Someone may have read it already."}).waitFor();
  // a member, in a Fleet where nobody turned it on yet: off by default, experimental, only an admin switches it
  if(width===1440){Object.assign(sharing[0],{paused:{default:true},admin:false,people:[]});await fleetPaneReload(page);
   const st=pane.locator('.shared-status');await st.locator('.sub',{hasText:'experimental'}).waitFor();
   assert.match(await st.innerText(),/^What's shared with Acme\s+Off\. Nothing from your Graph is shared with the team\. It's experimental, so it starts off until an admin turns it on\.\s+Share the Graph in this Fleet\s*Experimental\s+Off for everyone\. New and still changing\. Only an admin can change this\.\s+Acme requires your Work email and Work calendar\. They belong to the company\. Threads you keep private stay private\.$/);
   // off: nothing counts, lists or asks about what would go
   assert.equal(await pane.locator('.shared-tiles,.shared-first,.shared-ask,.shared-out').count(),0);
   assert.doesNotMatch(await pane.innerText(),/within the hour|goes to the team|go to the team|Share now/i);
   assert.equal(await pane.locator('[data-graph-switch]').isDisabled(),true);
   await shot(st,(process.env.SHOTS||'/tmp')+'/shared-member-off-1440.png');
   Object.assign(sharing[0],{paused:null,admin:true,people:[{member:'m_kim',name:'Kim Lee',state:'not_started'}]})}
  // a teammate's project tile shows its organization's logo: one this Machine serves (a teammate's picture of the site's logo) or a LinkedIn one
  const tileHtml=await page.evaluate(l=>String(tile({team_only:true,id:'team:p',name:'Renewal',stage:'Talks',org:{name:'Client Co',logo:l}},{},true)),'api/person-photo?p='+'a'.repeat(32));
  assert.match(tileHtml,/<img src="api\/person-photo\?p=a{32}"/);
  sharing[0].started=false;sharing[0].require=['mail'];sharing[0].connections.find(c=>c.id==='side').on=false;
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.deepEqual(errors,[]);
  await context.close();
 }
}finally{await browser.close();server.close()}
console.log('shared graph dashboard ok');
