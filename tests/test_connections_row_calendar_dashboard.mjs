import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections on a hosted Machine. Each kind offers only its own ways in, for every source machine/services.py has (the
// registry the page carries): the tiles in its list and the quick links under it (Connect Google, Connect Microsoft,
// Connect other email: each by the group of the source it opens, so only under Email). Those are whole pills (never split
// over two lines), and the ask for a missing source is its own line under them, in every kind. While a setup shows (the
// WhatsApp sign-in, under Chat) none of that shows: only Back and its form. Teams is one sign-in with two tiles by design
// (its chats under Chat, Teams meetings under Meetings). A calendar's card counts events (kept, next 7 days, last 24h),
// never messages or "not checked". The fixture's cards have no group: Other.
// SHOTS=<folder> saves Email, Chat and Chat with the WhatsApp form at each width and theme.
const dashboard=await dashboardPage();
const SERVICES=JSON.parse(/<script[^>]*id="source-kinds"[^>]*>([^<]*)<\/script>/.exec(dashboard)[1]).services;
const SIGNIN={gmail:'google',calendar:'google',outlook:'microsoft',outlook_calendar:'microsoft',whatsapp:'whatsapp',slack:'slack',teams:'microsoft_teams'};
const sources=Object.entries(SERVICES).filter(([,r])=>r.group).map(([name,r])=>({name,service:name,label:r.sharing||r.short||name,group:r.group,
 what:'Brings in what it has.',connected:0,broker:false,...SIGNIN[name]&&{hosted_signin:SIGNIN[name]}}));
const at=new Date().toISOString();
const card=(id,service,email,more)=>({id,service,email,display_name:email,boundary:'personal',last_success:at,last_sync_signals:2,sync_activity:[],failures_24h:0,read_window:{},...more});
const connectors=[card('mail','gmail','sam@example.org',{total:1240,signals_24h:18,pending:3}),
 card('cal','outlook_calendar','sam@example.org',{total:52,signals_24h:4,pending:2,upcoming_7d:9}),
 card('gcal','calendar','alex@example.org',{total:31,signals_24h:1,pending:0,upcoming_7d:6})];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const logo=/^\/brand\/logos\/([a-z_]+\.(svg|png))$/.exec(url.pathname);
 if(logo){res.setHeader('Content-Type',logo[2]==='svg'?'image/svg+xml':'image/png');res.end(await readFile(new URL('../dashboard/logos/'+logo[1],import.meta.url)));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],manage_url:'https://app.example.org/account'}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action}=JSON.parse(body);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:'https://app.example.org/account',sources,suggested:[],codex:{status:'signed_out'}}));return}
  res.end('{}');return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const shot=async(page,name)=>{if(!shots)return;await page.evaluate(()=>Promise.all([...document.querySelectorAll('#health img')].map(i=>{i.loading='eager';return i.complete?0:new Promise(r=>{i.onload=i.onerror=r})})));
 await page.screenshot({path:`${shots}/${name}.png`,fullPage:true})};
// What the open kind offers: the kind, its visible tiles (by the source each opens) and pills (by data-of), and the ask
const offered=page=>page.evaluate(()=>{const seen=n=>n.getClientRects().length>0,more=document.querySelector('#connect-more');
 const tiles=[...document.querySelectorAll('#health .connect-source')].filter(seen).map(n=>({name:n.dataset.connect||n.dataset.connectSignin||n.dataset.connectCard||(n.matches('[data-codex-signin]')?'codex':n.matches('[data-gbrain]')?'gbrain':''),label:n.querySelector('b')?.textContent}));
 const pills=[...more.querySelectorAll('a.manage')].filter(seen).map(a=>{const r=a.getBoundingClientRect();return {of:a.dataset.of,text:a.textContent,lines:a.getClientRects().length,h:r.height,bottom:r.bottom,right:r.right}});
 const ask=more.querySelector('.connect-ask'),r=ask&&seen(ask)?ask.getBoundingClientRect():null;
 return {cat:document.querySelector('#health-tabs .conn-cat[aria-selected="true"]')?.dataset.healthPane||null,tiles,pills,ask:r&&{text:ask.textContent,top:r.top},
  back:[...document.querySelectorAll('#connect-add [data-connect-back]')].filter(seen).length,width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth}});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,mobile] of [[360,780,true],[390,844,true],[1440,900,false]])for(const scheme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,colorScheme:scheme,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const tag=`${width}-${scheme}`;
  await page.goto(base+'/#connections=other');
  await page.locator('#connect-more .connect-ask').waitFor();await page.locator('#health-tabs .conn-cat[data-health-pane="chat"]').waitFor({state:'attached'});
  await page.evaluate(()=>{for(const a of document.querySelectorAll('#connectors>article:not([hidden])'))cardShow(a.dataset.conn)});
  const tiles=await page.evaluate(()=>Object.fromEntries([...document.querySelectorAll('#connectors article[data-conn]')].map(a=>[a.dataset.conn,[...a.querySelectorAll('.figures div')].map(d=>d.textContent.trim().replace(/\s+/,' '))])));
  assert.deepEqual(tiles.cal,['52events','9next 7 days','4last 24h'],`${tag} Outlook Calendar: ${tiles.cal}`);
  assert.deepEqual(tiles.gcal,['31events','6next 7 days','1last 24h'],`${tag} Google Calendar: ${tiles.gcal}`);
  assert.deepEqual(tiles.mail,['1,240messages','18last 24h','3not checked'],`${tag} Gmail: ${tiles.mail}`);
  // every kind, registry-wide: nothing it offers belongs to another kind
  const kinds=await page.evaluate(()=>CONNECT_GROUPS.map(([k])=>k));
  for(const kind of kinds){
   await page.evaluate(k=>showHealthPane(k),kind);
   await page.waitForFunction(k=>document.querySelector('#health-tabs .conn-cat[aria-selected="true"]')?.dataset.healthPane===k,kind);
   const row=await offered(page),t=`${tag} ${kind}`;
   assert.equal(row.cat,kind,t);
   for(const x of row.tiles){const g=x.name==='codex'?'work':x.name==='gbrain'?'other':x.label==='Teams meetings'?'meetings':SERVICES[x.name]?.group;
    assert.equal(g,kind,`${t}: the ${x.label} tile belongs to ${g}`)}
   if(sources.some(x=>x.group===kind))assert.ok(row.tiles.length,`${t}: its sources show`);
   for(const p of row.pills)assert.equal(SERVICES[p.of]?.group,kind,`${t}: "${p.text}" opens ${p.of}, of ${SERVICES[p.of]?.group}`);
   assert.deepEqual(row.pills.map(p=>p.text),kind==='mail'?['Connect Google','Connect Microsoft','Connect other email']:[],t);
   for(const p of row.pills){assert.equal(p.lines,1,`${t}: "${p.text}" is one box`);assert.ok(p.h<40,`${t}: "${p.text}" is one line (${p.h}px)`);assert.ok(p.right<=row.width,`${t}: "${p.text}" fits`)}
   assert.equal(row.ask?.text,'Missing a source? Ask for it.',t);
   if(row.pills.length)assert.ok(row.ask.top>=Math.max(...row.pills.map(p=>p.bottom)),`${t}: the ask is under the pills`);
   assert.ok(row.scroll<=row.width,`${t}: no sideways scroll (${row.scroll} > ${row.width})`);
   if(kind==='mail'||kind==='chat')await shot(page,`${kind}-${tag}`)}
  // a setup under way (WhatsApp's sign-in, from its link): Back and its form only
  await page.goto('about:blank');await page.goto(base+'/#connect=whatsapp');
  await page.locator('#connect-add [data-connect-back]').waitFor();
  const flow=await offered(page);
  assert.deepEqual([flow.cat,flow.tiles,flow.pills,flow.ask,flow.back],['chat',[],[],null,1],`${tag}: the WhatsApp form shows alone (${JSON.stringify(flow)})`);
  await shot(page,`chat-whatsapp-${tag}`);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('connections row and calendar tiles dashboard ok');
