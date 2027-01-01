import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Inviting family on a hosted Machine (dashboard/family-invite-window.js): Invite on a to-do opens the app's own window over the
// control plane's answers (/_machine/fleet, /_machine/fleet-costs). Without a Family its name comes first; then the address and
// the email they get, and one invite goes out on Send invite, to the address shown; only then the to-do's line is used up.
// Invited already, in it already and full each say so; a refusal stays in the window. A tap beside it closes it. Starting a
// Fleet, also with none yet, ends at its invite form. A control plane without the email's words: the account's step, with who.
// SHOTS=<folder> saves each step, light and dark, on a phone and a computer.
const dashboard=await dashboardPage();
const FA='fl_'+'f'.repeat(16),FR='fr_'+'b'.repeat(16),now=new Date().toISOString(),until=new Date(Date.now()+7*86400000).toISOString();
const card={id:'c1',title:'Who picks up the kids on Wednesday?',body:'Sasha asked who does the school run.',status:'pending',scope:'personal',created_at:now,event_ids:[1],owner_step:true,
 family_invite:{name:'Sasha Lane',first:'Sasha',email:'sasha@mail.example',question:'Invite Sasha?',line:'Your Machines can sort this out without you asking each other.',
  url:'https://app.example.test/account?tab=fleet&invite=family&to=sasha%40mail.example&name=Sasha+Lane#fleet'}};
const view={on:true,kinds:{},kind_rules:{},no_details:[],scoped:[],scopes:{},intro_offers:[],waiting:[],asked:[],log:[],notices:[],free:[],briefs:{},
 fleets:[{id:FR,kind:'friends',label:'Friends',name:'Friends',asks:[],people:[{member_id:'fp_me',name:'Sam Doe',me:true}],members:[],rules:{},exceptions:{}}],
 friends:{id:FR,username:'sam',in:[],out:[],blocked:[]}};
const MAIL={subject:'Sam Doe invites you to The Does on The Machine',headline:'Join The Does on The Machine',
 lines:['Sam Doe invites you to The Does, a Family Fleet on The Machine.','The Machine is a private assistant that reads your mail and calendar and suggests what to do next. In a Fleet, your Machines ask each other short questions, and yours answers only what you allow.'],
 button:'Join The Does',after:['The link works once, for 7 days. Joining costs you nothing.'],why:'You get this because Sam Doe invited you. Not interested? Just ignore it.'};
const family=(more={})=>({id:FA,name:'The Does',kind:'family',role:'owner',free:false,invite_days:7,max_batch:50,network:0,room:5,invite_mail:MAIL,plans:[{plan:'standard',amount:20,gb:4}],joins:[],removed:[],log:[],
 settings:{ask:true,security:null,company:null},invites:[],
 members:[{id:'fm_1',name:'Sam Doe',email:'sam@mail.example',role:'owner',you:true,machine:'',seat:null,roles:[],remove:false,resize:null}],...more});
const invite=(email,mail)=>({id:'fi_1',status:'open',name:'Sasha Lane',email,joined:'',plan:'own',until,at:until,link:'https://app.example.test/fleet/join?t=x',mail});
let fleets=[],mailState='sent',refuse='',old=false;const posts=[],calls=[],hops=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const say=x=>res.end(JSON.stringify(x));
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return say({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],
  fleet:{on:true,waiting:0,family_invites:true},manage_url:'https://app.example.test/setup',account_url:'https://app.example.test/account'});
 if(url.pathname==='/api/action'){if(body.includes('"family_invite"'))calls.push(JSON.parse(body));return say({ok:true})}
 if(url.pathname==='/_machine/account-hop'){hops.push(Object.fromEntries(new URLSearchParams(body)));res.setHeader('Content-Type','text/html');res.end('<p>hop</p>');return}
 if(url.pathname.startsWith('/api/fleet'))return say(view);
 const all=()=>({mail:true,use:{},offer:null,fleets:old?fleets.map(({invite_mail,...f})=>f):fleets});
 if(url.pathname==='/_machine/fleet'){if(req.method!=='POST')return say(all());
  const d=JSON.parse(body);posts.push(d);if(refuse){res.statusCode=409;return say({error:refuse})}
  if(d.do!=='invite')return say({ok:true,...all()});
  const email=/<(.+)>/.exec(d.emails)?.[1]||d.emails,had=fleets[0].invites.length;if(!had)fleets=[family({room:4,invites:[invite(email,mailState)]})];
  return say({ok:true,made:had?0:1,skipped:had?[{email,why:'has an open invite'}]:[],...all()})}
 if(url.pathname==='/_machine/fleet-costs'){const costs=()=>({fleets:[],start:{kinds:fleets.length?['work']:['work','family'],max_name:60,email:'sam@mail.example'}});if(req.method!=='POST')return say(costs());
  const d=JSON.parse(body);posts.push(d);fleets=[family({name:d.name})];return say({ok:true,fleet:FA,...costs()})}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],shots=process.env.SHOTS;let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [1440,390]){
  const context=await browser.newContext({viewport:{width,height:width<500?844:900},deviceScaleFactor:shots?3:1});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const open=async()=>{const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-c1 [data-family-invite="open"]').waitFor();return page};
  const shot=async(page,name)=>{if(!shots)return;for(const scheme of ['light','dark']){await page.emulateMedia({colorScheme:scheme});await new Promise(r=>setTimeout(r,300));await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})}await page.emulateMedia({colorScheme:'light'})};
  const fits=async(page,what)=>{assert.ok(await page.evaluate(()=>{const d=document.querySelector('#fc-dialog'),r=d.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight&&d.scrollWidth<=d.clientWidth}),what+' fits');
   assert.equal(await page.locator('#fc-dialog .fc-body button.primary').count(),1,what+': one main button')};
  // No Family yet: its name first
  fleets=[];mailState='sent';posts.length=calls.length=hops.length=0;
  let page=await open(),d=page.locator('#fc-dialog');const press=async()=>{await page.locator('#task-c1 [data-family-invite="open"]').click();await d.locator('.fc-body > :not(.muted:only-child)').first().waitFor()};
  await press();assert.equal(await d.locator('h2').innerText(),'Invite to your Family');
  assert.match(await d.innerText(),/First give your Family Fleet a name\. Then you check the invite\./);
  await fits(page,'the name');await shot(page,'start');
  assert.deepEqual([posts,calls],[[],[]]);  // opening it changes nothing
  await d.locator('input[name="name"]').fill('The Does');await d.locator('button.primary').click();
  const mail=d.locator('.fw-mail');await mail.waitFor();
  assert.deepEqual(posts,[{do:'create',kind:'family',name:'The Does'}]);assert.deepEqual(calls,[]);
  for(const words of [MAIL.subject,...MAIL.lines,MAIL.button,...MAIL.after,MAIL.why])assert.ok((await mail.innerText()).includes(words),words);
  assert.equal(await d.locator('input[name="email"]').inputValue(),'sasha@mail.example');
  assert.doesNotMatch(await d.innerText(),/€/);await fits(page,'the invite');await shot(page,'invite');
  // A tap beside it closes it, nothing sent, and the to-do keeps its line; a refusal stays in the window
  if(width>500)await page.mouse.click(5,5);else await d.locator('.snooze-heading button').click();  // a whole screen on a phone: its ×
  await settled(()=>d.evaluate(e=>e.open),false,'a tap beside it closes it');
  assert.equal(posts.length,1);assert.equal(await page.locator('#task-c1 .family-invite').count(),1);
  await press();refuse='You can make up to 20 invites a day; 0 more today.';await d.locator('button.primary').click();await d.locator('#fc-error').waitFor();
  assert.equal(await d.locator('#fc-error').innerText(),refuse);assert.deepEqual(calls,[]);refuse='';posts.length=0;
  // Send invite: to the address shown, once, and the line is used up
  await d.locator('button.primary').click();await settled(()=>d.evaluate(e=>e.open),false,'sent, so it closes');
  assert.deepEqual(posts,[{do:'invite',fleet:FA,emails:'Sasha Lane <sasha@mail.example>',plan:'own',mail:true}]);
  await page.locator('#toast',{hasText:'Invite sent to Sasha.'}).waitFor();
  await settled(()=>calls.length,1,'the line is used up');assert.deepEqual(calls[0].args,{suggestion_id:'c1',do:'open'});
  // Again: invited already
  await press();assert.match(await d.innerText(),/Sasha has an open invite\.\s+sasha@mail\.example · until /);await fits(page,'an open invite');await shot(page,'open');
  posts.length=0;await d.locator('[data-fw-again]').click();await page.locator('#toast',{hasText:'Emailed.'}).waitFor();
  assert.deepEqual(posts,[{do:'invite-mail',fleet:FA,invite:'fi_1'}]);
  // Its email didn't go out: the window says so, with Email it
  fleets=[family()];mailState='failed';await press();await d.locator('button.primary').click();await d.locator('[data-fw-again]').waitFor();
  assert.match(await d.innerText(),/email failed/);assert.equal(await d.locator('[data-fw-again]').innerText(),'Email it');await page.keyboard.press('Escape');
  // In it already; full, with the way to who is in it
  fleets=[family({members:[...family().members,{id:'fm_2',name:'Sasha',email:'Sasha@mail.example',role:'member',you:false,machine:'',seat:null,roles:[],remove:true,resize:null}]})];
  await press();assert.match(await d.innerText(),/Sasha is already in your Family\./);await page.keyboard.press('Escape');
  fleets=[family({room:0,invites:Array.from({length:5},(_,n)=>({...invite(`p${n}@mail.example`,'sent'),id:'fi_'+n}))})];
  await press();assert.match(await d.innerText(),/Your Family is full: 6 people, open invites included\./);await fits(page,'full');await shot(page,'full');
  await d.locator('[data-fw-manage]').click();await page.locator('#fleet-view .fleet-pane[data-pane="manage"]:not([hidden]) .manage-invites').waitFor();
  await page.close();
  // No Fleet at all: Friends has Start a Fleet, which ends at its invite form
  fleets=[];page=await open();d=page.locator('#fc-dialog');await navClick(page.locator('nav [data-tab="fleet"]'));
  await page.evaluate(()=>{showFleetPane('friends')});await page.locator('.fleet-pane:not([hidden]) [data-facct="fleet_start"]').click();
  await d.locator('input[value="family"]').check();await d.locator('input[name="name"]').fill('The Does');await d.locator('button.primary').click();
  await page.locator('.fleet-pane[data-pane="manage"]:not([hidden]) .manage-invite-form textarea').waitFor();
  assert.ok(await page.evaluate(()=>document.activeElement?.name==='emails'),'ready to type an address');await shot(page,'started');await page.close();
  // From a person's page (graph-record.js inviteFamilyGo): the same window
  fleets=[family()];page=await open();d=page.locator('#fc-dialog');
  await page.evaluate(()=>{const b=document.createElement('div');b.id='from-person';b.style='position:fixed;top:90px;left:20px;z-index:99';setHTML(b,inviteFamilyGo({email:'sky@home.example',name:'Sky Rivers'}));document.body.append(b)});
  await page.locator('#from-person button').click();assert.equal(await d.locator('input[name="email"]').inputValue(),'sky@home.example');
  posts.length=calls.length=0;await d.locator('input[name="email"]').fill('sky@other.example');mailState='sent';await d.locator('button.primary').click();await settled(()=>d.evaluate(e=>e.open),false,'sent from a person');
  assert.equal(posts[0].emails,'Sky Rivers <sky@other.example>');assert.deepEqual(calls,[]);await page.close();
  // A control plane without the email's words: the account's own step, with who
  fleets=[family()];old=true;calls.length=hops.length=0;page=await open();await page.locator('#task-c1 [data-family-invite="open"]').click();await page.waitForURL(/account-hop/);
  assert.deepEqual(hops,[{to:'family_invite',email:'sasha@mail.example',name:'Sasha Lane'}]);assert.equal(calls.length,1);old=false;
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('family window dashboard ok');
