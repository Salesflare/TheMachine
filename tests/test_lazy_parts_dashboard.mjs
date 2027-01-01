import assert from 'node:assert/strict';
import {quiet} from './page-calls.mjs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {createServer} from 'node:http';
const {chromium}=await import('./browser.mjs');

// The parts that load when first needed (dashboard_parts.py LAZY), served as the Machine serves them
// (machine/web/serving.py dashboard_files): the page loads and is drawn whole without them (the load event doesn't wait
// for them), and they're fetched after that. Calendar, Learning and Help opened while they're on their way open once
// they're in, and then Help, the game, Calendar and Learning work as before. The Graph's rules are in before its pages
// draw, and the Fleet tab draws once its views are in. Settings opened while its panels are on their way opens once
// they're in, drawn (Skills and Connected AIs too). They're fetched one at a time, not all at once with the page's data. A link straight to Calendar opens it once its part is in. When they can't load, the rest is drawn
// all the same, and Calendar, the Graph, Settings, the Fleet, Connections, Routines, Talk and the game say so. Connections
// draws once its views are in, its cards too; tapped in the nav, it asks for its part at once. Learning and Connections in while another tab shows are drawn as they
// open, in that same task; a link straight to one, and the way back to it, show it drawn. Routines opened while its part is on its way draws once it's in, and a
// conversation by Talk starts with its session's part. A follow-up group's Review tapped while its part is on its way
// opens once it's in, and so do New to-do and Search. The to-dos with a paused batch of follow-ups draw, and the
// follow-ups' review opens with its drafts, while the Graph's part is still on its way. The same redraw asked many times while its part is on its way
// runs once when it's in.
const [source,lazy]=JSON.parse(execFileSync('python3',['-c','import json,dashboard_parts;print(json.dumps(dashboard_parts.assemble_split()))'],{encoding:'utf8',maxBuffer:1<<26}));
const named=s=>createHash('sha256').update(s).digest('hex').slice(0,16)+'.js';
const files=Object.fromEntries(Object.entries(lazy).map(([group,script])=>['lazy-'+group+'-'+named(script),script]));
const cut=source.lastIndexOf('<script>\n'),script=source.slice(cut+9,source.lastIndexOf('</script></html>')),main='app-'+named(script);
const lazyNames=Object.fromEntries(Object.keys(files).map(f=>[f.split('-')[1],f]));
const page=(source.slice(0,cut)+`<script>self.LAZY_FILES=${JSON.stringify(lazyNames)}</script><script src="${main}"></script></html>\n`)
 .replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__','s'.repeat(32));
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[{id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'}],fleet:{on:false,fleets:[]},skills:{skills:[],hints:[]}};
const photo='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==';
const todo={id:'2'.repeat(16),title:'Check the attachment',body:'Photo received.',status:'pending',scope:'work',event_ids:[1],
 created_at:new Date().toISOString(),photos:[{src:photo,alt:'Sample photo'}]};
const original={event_id:1,kind:'WhatsApp',chat:'Sample chat',body:'https://shop.example/items/small-desk-lamp',occurred_at:todo.created_at,reactMode:'replace'};
// holdOnly: only the part a block is about waits (a browser asks for at most 6 at a time from one host, so with the
// others held too, that part might never be asked for)
let hold=null,holdOnly=null,refuse=false;const asked=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),name=url.pathname.slice(1);
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(page);return}
 if(name===main){res.setHeader('Content-Type','text/javascript');res.end(script);return}
 if(files[name]){asked.push(name);if(hold&&(!holdOnly||name.startsWith(holdOnly)))await hold;if(refuse){res.statusCode=404;res.end('{}');return}res.setHeader('Content-Type','text/javascript');res.end(files[name]);return}
 res.setHeader('Content-Type','application/json');if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/routines'){res.end(JSON.stringify({routines:[],suggested:[]}));return}
 if(url.pathname==='/api/events'){res.end('[]');return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify({originals:[original]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname==='/sw.js'?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
// drawn whole: the page's whole render ran (Learning, Connections and Settings wait until they're opened)
const wholeDrawn=page=>page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&!!drawnWhole);
try{
 assert.deepEqual(Object.keys(lazyNames).sort(),Object.keys(lazy).sort());
 for(const s of Object.values(lazy))assert.ok(!script.includes(s),'a lazy group is not in the main script');
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440]){
  const context=await browser.newContext({viewport:{width,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push(width+': '+e.message+' '+e.stack));
  // Held back: the page loads (the load event doesn't wait for them) and is drawn whole, then asks for each of them
  let release;hold=new Promise(r=>release=r);asked.length=0;
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  // one at a time: the next is asked for once the one before is in (it's held, so none other comes)
  for(const until=Date.now()+20000;!asked.length;){assert.ok(Date.now()<until,'the parts are asked for once the page is drawn');await new Promise(r=>setTimeout(r,50))}
  await new Promise(r=>setTimeout(r,1500));assert.equal(asked.length,1,'one part at a time');
  assert.equal(await p.evaluate(()=>typeof helpOpen+typeof openGame+typeof pjOpen+typeof routinesLoad+typeof talkStart+typeof openClearRun+typeof splOpen+typeof frOpen+typeof fuOpen
   +typeof ncOpen+typeof palShow+typeof sendOpen+typeof signinOpen+typeof emailOpen+typeof micStart+typeof talkPaint+typeof renderNotify+typeof renderShare
   +typeof evAnswer+typeof snoozeOpen+typeof openPhoto+typeof linkCard),'undefined'.repeat(22));
  const graphRules=()=>p.evaluate(()=>[document.querySelector('style[data-lazy-css="graph-pages.css"]').textContent.includes('.graph-list{'),getComputedStyle(document.body.appendChild(Object.assign(document.createElement('div'),{className:'graph-list'}))).display]);
  assert.deepEqual(await graphRules(),[false,'block']);
  await p.locator('#suggestions .all-clear .poke').click();
  assert.ok((await p.locator('#suggestions .poke-line').innerText()).length>0);
  // Calendar, Learning and Help opened while their parts are on their way: they open once the parts are in
  await p.evaluate(()=>showTab('calendar'));assert.equal(await p.locator('#calendar-view').innerHTML(),'');
  await p.evaluate(()=>showTab('feedback'));assert.equal(await p.locator('#learn-tabs').innerHTML(),'');
  await p.evaluate(()=>showTab('people'));assert.equal(await p.locator('#people-view').innerHTML(),'');
  await p.evaluate(()=>showTab('health'));assert.equal(await p.locator('#health-tabs').innerHTML(),'');assert.equal(await p.locator('#connectors').innerHTML(),'');
  // The Fleet's data in, its tab's views wait for their part
  await p.evaluate(()=>{fleetData={on:false,fleets:[]};fleetShown=fleetView(false,true)});assert.equal(await p.locator('#fleet-view').innerHTML(),'');
  await p.evaluate(()=>showTab('routines'));assert.equal(await p.locator('#routines-view').innerHTML(),'');
  await p.evaluate(()=>showTab('calendar'));await p.evaluate(()=>document.querySelector('#open-help').click());
  // A follow-up group's Review tapped while its part is on its way: the review opens once it's in
  await p.evaluate(()=>{const b=document.createElement('button');b.id='fu-held';b.dataset.fuReview='board:held';document.body.append(b);b.click()});
  assert.equal(await p.evaluate(()=>fr),null);
  release();hold=null;holdOnly=null;
  await p.waitForFunction(()=>fr?.g==='board:held');await p.evaluate(()=>document.querySelector('#fu-held').remove());
  // #help-panel is made by Help's part: until it's in, there's none (the check waits, it doesn't throw). Settings has a
  // block of its own below: opened here too, whichever part came last would decide what shows.
  await p.waitForFunction(()=>document.querySelector('#calendar-view').children.length>0&&document.querySelector('#help-panel')?.open&&document.querySelector('#people-view').innerHTML!==''&&document.querySelector('#fleet-view').textContent.includes('not in a Fleet')&&typeof learnDraw==='function'&&typeof drawConnectors==='function');
  // Learning and Connections, in while Calendar is on screen, wait for their tab; opened, they're drawn in that same
  // task (nothing paints in between)
  assert.deepEqual(await p.evaluate(()=>[document.querySelector('#connectors').children.length,document.querySelector('#facts').innerHTML]),[0,'']);
  assert.ok(await p.evaluate(()=>{showTab('health');return document.querySelector('#health-tabs').children.length>0&&document.querySelector('#connectors').children.length>0}),'Connections drawn as it opens');
  assert.ok(await p.evaluate(()=>{showTab('feedback');return document.querySelector('#learn-tabs').children.length>0&&document.querySelector('#facts').innerHTML!==''}),'Learning drawn as it opens');
  await p.evaluate(()=>showTab('calendar'));
  assert.deepEqual(await graphRules(),[true,'grid']);
  await p.evaluate(()=>showTab('routines'));await p.locator('#routines-view .rt-empty').waitFor();
  await p.waitForFunction(()=>typeof talkStart==='function');  // in by itself, in its turn
  await p.evaluate(()=>{document.querySelector('#help-panel').close();showTab('inbox')});
  // In: Help opens, and the fourth poke's game plays
  const idleFiles=Object.keys(files).filter(name=>name!==lazyNames.cpop).sort();
  for(const until=Date.now()+20000;asked.length<idleFiles.length;){assert.ok(Date.now()<until,'the rest are asked for, one after another');await new Promise(r=>setTimeout(r,50))}
  assert.deepEqual(asked.sort(),idleFiles,'each background part is asked for once; the popover waits for a click');
  await p.evaluate(()=>document.querySelector('#open-help').click());await p.locator('#help-panel[open]').waitFor();
  await p.evaluate(()=>document.querySelector('#help-panel').close());
  for(let i=0;i<3;i++)await p.locator('#suggestions .all-clear .poke').click();
  await p.locator('#suggestions .all-clear .play').click();await p.locator('#game-dialog[open]').waitFor();
  await context.close();
 }
 // Connections tapped in the nav before its part came by itself: the tap asks for it at once (not in its turn, a part
 // every few quiet seconds), and its cards are drawn once it's in
 for(const width of [390,1440]){let release;hold=new Promise(r=>release=r);holdOnly='lazy-connections-';asked.length=0;const context=await browser.newContext({viewport:{width,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('nav tap '+width+': '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  await p.evaluate(()=>document.querySelector('nav [data-tab="health"]').click());
  for(const until=Date.now()+1500;!asked.some(n=>n.startsWith('lazy-connections-'));){assert.ok(Date.now()<until,'the tap asks for Connections at once');await new Promise(r=>setTimeout(r,25))}
  release();hold=null;holdOnly=null;
  await p.waitForFunction(()=>document.querySelector('#connectors [data-conn="mail"]')&&document.querySelector('#health-tabs').children.length>0,null,{timeout:3000});
  await context.close()}
 // A link straight to Calendar, its part held back: Calendar opens once the part is in
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-calendar-';asked.length=0;const context=await browser.newContext({viewport:{width:390,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('link: '+e.message+' '+e.stack));
  await p.goto(base+'#calendar',{waitUntil:'domcontentloaded'});
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-calendar-'));){assert.ok(Date.now()<until,'the calendar part is asked for');await new Promise(r=>setTimeout(r,50))}
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>!document.querySelector('#calendar').hidden&&document.querySelector('#calendar-view').children.length>0);
  await context.close()}
 // Talk pressed while its part is on its way, and the phone's assistant gesture (assist.js): its view opens and stays once it's in
 for(const go of [()=>talkMain(),()=>{csrfLive='x';machineAssist(false)}]){let release;hold=new Promise(r=>release=r);holdOnly='lazy-talk-';asked.length=0;state.talk_ready=true;const context=await browser.newContext({viewport:{width:390,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('talk: '+e.message+' '+e.stack));
  await p.addInitScript(()=>{navigator.mediaDevices.getUserMedia=()=>new Promise(()=>{})});  // the phone still asks about the microphone
  await p.goto(base,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>typeof talkOk==='function'&&talkOk());await p.evaluate(go);
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-talk-'));){assert.ok(Date.now()<until,'the talk part is asked for');await new Promise(r=>setTimeout(r,50))}
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>!!talk?.main&&talkViewOn()&&location.hash==='#talk');await quiet(p);
  assert.ok(await p.evaluate(()=>talkViewOn()&&location.hash==='#talk'),'the view stays');await context.close();delete state.talk_ready}
 // Settings opened while its panels are on their way: it opens on Writing once they're in
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-settings-';asked.length=0;const context=await browser.newContext({viewport:{width:390,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('settings: '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-settings-'));){assert.ok(Date.now()<until,'the settings part is asked for');await new Promise(r=>setTimeout(r,50))}
  await p.evaluate(()=>showSettings('writing'));assert.equal(await p.locator('#settings').isHidden(),true);assert.equal(await p.locator('#voices').innerHTML(),'');
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>!document.querySelector('#settings').hidden&&settingsNow==='writing'&&document.querySelector('#voices').innerHTML!=='');
  // Skills (Learning, Skills since 2026-12) is a part of its own: it loads and draws as its tab first shows
  await p.evaluate(()=>showTab('feedback','skills'));
  await p.waitForFunction(()=>!document.querySelector('#learn-skills').hidden&&document.querySelector('#skills-list').textContent.includes('No skills yet.'));
  // Connected AIs is in too, with its rules (this fixture has no session, so its list is filled in here)
  await p.evaluate(()=>showSettings('apps'));await p.waitForFunction(()=>settingsNow==='apps');
  assert.equal(await p.evaluate(()=>{aiView={reach:{},connections:[{id:'c1',name:'Claude',level:'read',area:'both',expires_at:'2030-01-01T00:00:00Z'}]};renderAi();return getComputedStyle(document.querySelector('#ai-list .ai-end')).display}),'flex');
  await context.close()}
 // A to-do that carries a family invite, its part held back: the to-do draws without the line, and with it once the part is in
 {const was=state.suggestions;state.suggestions=[{id:'5'.repeat(16),title:'Who does the school run?',body:'Text.',status:'pending',scope:'personal',created_at:new Date().toISOString(),event_ids:[1],
   family_invite:{name:'Sasha Lane',first:'Sasha',email:'sasha@mail.example',question:'Invite Sasha?',line:'Your Machines can sort this out.',url:'https://app.example.test/account?to=sasha%40mail.example'}}];
  let release;hold=new Promise(r=>release=r);holdOnly='lazy-faminvite-';asked.length=0;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('family invite: '+e.message+' '+e.stack));
  // its first draw asks for the part, before the load event, which then waits for it: so not waited for here
  await p.goto(base,{waitUntil:'domcontentloaded'});await p.locator('#task-'+'5'.repeat(16)).waitFor();
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-faminvite-'));){assert.ok(Date.now()<until,'the family invite part is asked for');await new Promise(r=>setTimeout(r,50))}
  assert.equal(await p.locator('.family-invite').count(),0);
  release();hold=null;holdOnly=null;await p.locator('.family-invite [data-family-invite="later"]').waitFor();
  state.suggestions=was;await context.close()}
 const fleetBefore=state.fleet;
 // Support access comes with Settings and with Help, whichever of the two arrives first: neither opens without it, it is
 // read as Settings opens, and it stands between Share and Activity in both orders
 for(const late of ['lazy-support-','lazy-settings-']){let release;hold=new Promise(r=>release=r);holdOnly=late;asked.length=0;state.fleet={...fleetBefore,on:false};
  const context=await browser.newContext({viewport:{width:390,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('support: '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  await p.evaluate(()=>{const other=request;request=(url,o)=>/"support_access"/.test(o?.body||'')?Promise.resolve({until:new Date(Date.now()+86400000).toISOString(),hours:24,accesses:[]}):other(url,o)});
  await p.evaluate(()=>showSettings('security'));
  await p.waitForFunction(first=>first==='support'?typeof supportAccessLoad==='function':typeof actLoad==='function',late==='lazy-support-'?'settings':'support');
  assert.equal(await p.locator('#settings').isHidden(),true,late+' still on its way');
  if(late==='lazy-support-')assert.equal(await p.evaluate(()=>lazyIn('help')),false,'Help waits for it too');
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>!document.querySelector('#settings').hidden&&settingsNow==='security');
  await p.locator('#settings-support').waitFor();assert.equal(await p.locator('#sa-toggle').innerText(),'Turn off');
  assert.deepEqual(await p.evaluate(()=>[...document.querySelector('#settings').children].map(x=>x.id).filter(id=>['settings-share','settings-support','settings-activity'].includes(id))),['settings-share','settings-support','settings-activity'],late);
  await context.close()}
 state.fleet=fleetBefore;
 // The coding tools in Settings, Apps, their part held back: the rest of the section draws, and the fold once the part is in
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-aitools-';asked.length=0;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('coding tools: '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  await p.evaluate(()=>showSettings('apps'));await p.waitForFunction(()=>!document.querySelector('#settings').hidden&&settingsNow==='apps');
  await p.evaluate(()=>{aiView={reach:{shared:'https://mcp.example.test/mcp'},connections:[]};renderAi()});
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-aitools-'));){assert.ok(Date.now()<until,'the coding tools part is asked for');await new Promise(r=>setTimeout(r,50))}
  assert.equal(await p.locator('#ai-tools-fold').count(),0);assert.ok(await p.locator('#ai-official>div').count()>0);
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>document.querySelectorAll('#ai-tools>div').length===4&&!document.querySelector('#ai-tools-fold').hidden);
  assert.equal(await p.evaluate(()=>getComputedStyle(document.querySelector('#ai-tools code')).whiteSpace),'nowrap');  // its rules came with it
  await p.evaluate(()=>renderAi());assert.equal(await p.locator('#ai-tools-fold').count(),1);
  await context.close()}
 // A link straight to Settings, Writing, its panels held back: Settings opens on Writing once they're in
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-settings-';asked.length=0;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('settings link: '+e.message+' '+e.stack));
  await p.goto(base+'#settings/writing',{waitUntil:'domcontentloaded'});
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-settings-'));){assert.ok(Date.now()<until,'the settings part is asked for');await new Promise(r=>setTimeout(r,50))}
  assert.equal(await p.locator('#settings').isHidden(),true);
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>!document.querySelector('#settings').hidden&&settingsNow==='writing'&&document.querySelector('#voices').innerHTML!=='');
  await context.close()}
 // New to-do and Search tapped while their parts are on their way: each opens once its part is in
 for(const [group,open,shown] of [['newtodo',()=>newTodo(),'#new-card[open]'],['palette',()=>palOpen({todos:true}),'#palette[open]']]){
  let release;hold=new Promise(r=>release=r);holdOnly='lazy-'+group+'-';asked.length=0;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push(group+': '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  await p.evaluate(open);
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-'+group+'-'));){assert.ok(Date.now()<until,'the '+group+' part is asked for');await new Promise(r=>setTimeout(r,50))}
  assert.equal(await p.locator(shown).count(),0);
  release();hold=null;holdOnly=null;await p.locator(shown).waitFor();
  await context.close()}
 // A cold Messages link, Snooze, a thumbnail tap and a message viewer each wait for their own parts.
 {const was=state.suggestions;state.suggestions=[todo];
  for(const group of ['messages','snooze','photozoom','msgmedia','reactpick']){
   let release;hold=new Promise(r=>release=r);holdOnly='lazy-'+group+'-';
   const context=await browser.newContext({viewport:{width:390,height:844}});
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
   const p=await context.newPage();p.on('pageerror',e=>errors.push(group+': '+e.message+' '+e.stack));
   await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
   const request=p.waitForRequest(r=>r.url()===base+lazyNames[group]);
   let drawn;
   switch(group){
    case 'messages':
     await p.evaluate(()=>{location.hash='#messages'});drawn=p.locator('#results strong',{hasText:'No matching messages.'});break;
    case 'snooze':
     await p.evaluate(id=>{location.hash='#snooze-custom='+id},todo.id);drawn=p.locator('#snooze-dialog[open] #snooze-days [data-day]').first();break;
    case 'photozoom':
     await p.locator('#task-'+todo.id+' .wa-photo').click();drawn=p.locator('#wa-photo-view[open] img');break;
    case 'msgmedia':
     await p.evaluate(()=>{openOriginal(1,'Sample chat')});
     // The main renderer can arrive while its helper is held, but it must wait before drawing the thread.
     await p.waitForFunction(()=>typeof chatThreadHTML==='function');
     drawn=p.locator('#email-content .convo-link-name',{hasText:'Small desk lamp'});break;
    case 'reactpick':
     await p.evaluate(()=>{openOriginal(1,'Sample chat')});
     await p.waitForFunction(()=>typeof rxBadge==='function');
     drawn=p.locator('#email-content .convo-say');break;
   }
   await request;assert.equal(await drawn.count(),0);
   release();hold=null;holdOnly=null;await drawn.waitFor();
   if(group==='photozoom')assert.equal(await drawn.getAttribute('src'),photo);
   if(group==='reactpick')assert.equal(await drawn.locator('.rx-open').count(),1);
   await context.close();
  }
  state.suggestions=was}
 // Emoji codes come with the message helpers: text drawn before they are in keeps its codes, asks for them at once and
 // shows the emoji by itself when they land; the Inbox waits for them, so its rows never show a code first
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-msgmedia-';
  const context=await browser.newContext({viewport:{width:390,height:844}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('emoji: '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  const request=p.waitForRequest(r=>r.url()===base+lazyNames.msgmedia);
  await p.evaluate(()=>{const d=document.createElement('div');d.id='said';setHTML(d,chatMarkdown('Done :tada: at 10:30:45 :no_such_code: ok'));document.body.append(d);lazyPart('inbox')});
  await request;await p.waitForFunction(()=>lazyIn('receiptart'));
  assert.equal(await p.locator('#said').innerText(),'Done :tada: at 10:30:45 :no_such_code: ok');
  assert.equal(await p.evaluate(()=>lazyIn('inbox')),false);
  release();hold=null;holdOnly=null;
  await p.waitForFunction(()=>document.querySelector('#said').innerText==='Done 🎉 at 10:30:45 :no_such_code: ok');
  await p.waitForFunction(()=>lazyIn('inbox'));
  await context.close()}
 // The Graph's part held back: a paused batch of follow-ups shows over the to-dos, and a board's review opens with its drafts
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-graph-';const was=state.suggestions;
  state.suggestions=[{id:'4'.repeat(16),title:'Follow up',body:'Text.',status:'prepared',scope:'work',created_at:new Date().toISOString(),preparation_status:'done',event_ids:[1],
   next_action:{kind:'email',revision:'d'.repeat(64),label:'Send',to:['lee@client.example'],to_name:'Lee',from:'me@acme.example',subject:'Pilot',body:'Hi Lee, any news?'},
   follow_up:{project:'Pilot',project_id:'project:1',board:'Testers',group:'board:1',n:1,max:3,channel:'email',auto:false,state:'open'}}];
  state.follow_up_progress=[{group:'board:2',board:'Partners',batch:'b1',total:3,done:1,sent:1,going:true,paused:true}];
  for(const width of [1440,390]){const context=await browser.newContext({viewport:{width,height:900}});
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
   const p=await context.newPage();p.on('pageerror',e=>errors.push('follow-ups: '+e.message+' '+e.stack));
   await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
   const chip=p.locator('.fu-sending .fu-chip',{hasText:'Paused'});await chip.waitFor();assert.equal(await chip.evaluate(x=>getComputedStyle(x).borderTopStyle),'solid');
   await p.locator('button[data-fu-review="board:1"]').last().click();await p.locator('#fu-review[open] .fr-meta',{hasText:'Email'}).waitFor();
   assert.ok(!await p.evaluate(()=>lazyIn('graph')));
   await context.close()}
  state.suggestions=was;delete state.follow_up_progress;release();hold=null;holdOnly=null}
 // A to-do's pickers come at the page's first touch, wherever that is; the area picker asked for while they're still on their
 // way opens once they're in
 {const was=state.suggestions;state.areas=[{id:'work:acme',name:'Acme'},{id:'personal',name:'Personal'}];state.suggestions=[{id:'5'.repeat(16),title:'Read the plan',body:'The plan is ready.',status:'pending',scope:'work',area:'work:acme',event_ids:[1],created_at:new Date().toISOString()}];
  let release;hold=new Promise(r=>release=r);holdOnly='lazy-press-';const context=await browser.newContext({viewport:{width:390,height:844}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('press: '+e.message+' '+e.stack));
  await p.goto(base);const pick=p.locator('#suggestions [data-card-area]').first();await pick.waitFor({state:'attached'});
  // (the page asks for its parts in the background too, in its own time: this one is asked for by the touch)
  await p.evaluate(()=>{lazyAllRun=Promise.resolve()});asked.length=0;
  await p.locator('#suggestions h3').first().dispatchEvent('pointerdown');
  for(const until=Date.now()+5000;!asked.some(n=>n.startsWith('lazy-press-'));){assert.ok(Date.now()<until,'the first touch asks for it');await new Promise(r=>setTimeout(r,25))}
  await pick.dispatchEvent('click');assert.equal(await p.locator('.area-picker').count(),0);
  release();hold=null;holdOnly=null;await p.locator('.area-picker select').waitFor();
  assert.equal(asked.filter(n=>n.startsWith('lazy-press-')).length,1,'asked for once');
  state.suggestions=was;delete state.areas;await context.close()}
 // A link straight to someone in the Graph, its part held back: the Graph opens on them, and draws them once the part is in
 {let release;hold=new Promise(r=>release=r);asked.length=0;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('graph link: '+e.message+' '+e.stack));
  await p.goto(base+'#graph/person%3Aada%40example.com',{waitUntil:'domcontentloaded'});
  for(const until=Date.now()+20000;!asked.some(n=>n.startsWith('lazy-graph-'));){assert.ok(Date.now()<until,'the graph part is asked for');await new Promise(r=>setTimeout(r,50))}
  assert.equal(await p.evaluate(()=>graphLoadedAt),0);
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>!document.querySelector('#people').hidden&&graphNode==='person:ada@example.com'&&graphLoadedAt>0);
  await context.close()}
 // A link straight to Connections draws it once its part is in. A change while it's hidden waits, and the way back to it
 // (back, then forward) shows it drawn with that change
 {const context=await browser.newContext({viewport:{width:390,height:844}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('tab links: '+e.message+' '+e.stack));
  await p.goto(base+'#connections');await p.waitForFunction(()=>document.querySelector('#connectors [data-conn="mail"]'));
  await p.evaluate(()=>{location.hash='#todos'});await p.waitForFunction(()=>document.querySelector('#health').hidden);
  await p.evaluate(()=>{state.connectors=[...state.connectors,{id:'cal',service:'gmail',email:'work@example.org',display_name:'Work',status:'ok'}];render()});
  assert.equal(await p.locator('#connectors [data-conn="cal"]').count(),0,'hidden: the cards wait');
  await p.goBack();await p.waitForFunction(()=>!document.querySelector('#health').hidden);
  assert.equal(await p.locator('#connectors [data-conn="cal"]').count(),1,'back on Connections: drawn with the change');
  await p.goForward();await p.waitForFunction(()=>document.querySelector('#health').hidden);await p.goBack();
  await p.waitForFunction(()=>!document.querySelector('#health').hidden&&document.querySelector('#connectors [data-conn="cal"]'));
  await context.close()}
 // The same redraw asked again and again while its part is on its way (each to-do that needs a part asks on every draw)
 // runs once when the part is in, and at once after that; a different one still runs too
 {let release;hold=new Promise(r=>release=r);holdOnly='lazy-help-';asked.length=0;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('redraw once: '+e.message+' '+e.stack));
  await p.goto(base,{waitUntil:'load'});await wholeDrawn(p);
  assert.equal(await p.evaluate(()=>{window.drawn=0;window.draw=()=>{window.drawn++};for(let i=0;i<5;i++)lazyRun('help',draw);lazyRun('help',()=>{window.drawn+=10});return drawn}),0);
  release();hold=null;holdOnly=null;await p.waitForFunction(()=>lazyIn('help')&&window.drawn>=11);
  assert.equal(await p.evaluate(()=>new Promise(r=>setTimeout(()=>{lazyRun('help',draw);r(drawn)},100))),12);
  await context.close()}
 // Can't load (offline without a kept copy): the rest is drawn all the same, and the game says so
 {refuse=true;const context=await browser.newContext({viewport:{width:1440,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push('refused: '+e.message));
  await p.goto(base);await wholeDrawn(p);
  for(let i=0;i<4;i++)await p.locator('#suggestions .all-clear .poke').click();
  await p.locator('#suggestions .all-clear .play').click();
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();
  assert.equal(await p.locator('#game-dialog[open]').count(),0);
  await p.evaluate(()=>{document.querySelector('#toast').className='';showTab('calendar')});
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();
  await p.evaluate(()=>{document.querySelector('#toast').className='';showTab('people')});
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();
  await p.evaluate(()=>{document.querySelector('#toast').className='';document.querySelector('#open-settings').click()});
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();assert.equal(await p.locator('#settings').isHidden(),true);
  await p.evaluate(()=>{document.querySelector('#toast').className='';showTab('health')});
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();assert.equal(await p.locator('#health-tabs').innerHTML(),'');
  await p.evaluate(()=>{fleetData={on:false,fleets:[]};return fleetView(false,true)});assert.equal(await p.locator('#fleet-view .error').innerText(),'Offline.');
  await p.evaluate(()=>{document.querySelector('#toast').className='';showTab('routines')});
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();assert.equal(await p.locator('#routines-view').innerHTML(),'');
  await p.evaluate(()=>{document.querySelector('#toast').className='';document.body.insertAdjacentHTML('beforeend','<button type="button" data-talk id="talk-try">Talk</button>');document.querySelector('#talk-try').click()});
  await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();assert.equal(await p.evaluate(()=>talk),null);
  await context.close();refuse=false}
 assert.deepEqual(errors,[]);
 console.log('ok lazy parts');
}finally{await browser?.close();server.close()}
