import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests,waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, a setup open (a source's form, a sign-in, a run): another kind in the side list opens that kind and
// leaves the setup, as its Back does. The setup's form used to keep its kind on screen, so a click in the side list did
// nothing until Back. A run under way stops (connect_cancel), as ‹ Connections stops it. On a phone the side list is
// hidden while a setup is open; ‹ Connections leaves it. A way in from elsewhere to a kind (To-dos' Details, a
// #connections=<kind> link) leaves it too; + Add shows it. SHOTS=<folder> saves each width.
const dashboard=await dashboardPage();
const S=(name,label,group,extra={})=>({name,service:name,label,group,what:'What '+label+' brings in.',connected:0,broker:false,...extra});
const sources=[S('gmail','Gmail','mail',{signin:true}),S('imap','Other email','mail',{form:{ask:[['email','Email address']],secret:'Password',scope:true},last:1}),
 S('linkedin','LinkedIn','chat',{form:{scope:true,company:'Acme'}}),S('zoom','Zoom','meetings'),S('rss','RSS feeds','other')];
// one feed connected and checked, so To-dos shows its all-clear with Details
const checked=new Date(Date.now()-5*60000).toISOString(),connectors=[{id:'f1',service:'rss',group:'other',card_title:'Example feed',display_name:'Example feed',boundary:'personal',
 last_success:checked,last_sync_signals:1,sync_activity:[],failures_24h:0,read_window:{},total:4,signals_24h:1,pending:0}];
const actions=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 // the marks, so the shots show them
 const logo=/^\/brand\/(logos\/[a-z_]+\.(svg|png)|avatar\.png)$/.exec(url.pathname);
 if(logo){const file=logo[1]==='avatar.png'?'../brand/app-icon-192.png':'../dashboard/'+logo[1];res.setHeader('Content-Type',file.endsWith('.svg')?'image/svg+xml':'image/png');
  try{res.end(await readFile(new URL(file,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{total:12,pending:0,last_completed:checked},review_runs:[],
  check:{reviewed:checked,waiting:0,reviewing:false,reading:false,phase:null}}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const call=JSON.parse(body);if(call.action!=='todo_ready')actions.push(call);
  if(call.action==='connect_sources'){res.end(JSON.stringify({saveable:true,sources,suggested:[],codex:{status:'signed_out'}}));return}
  if(call.action==='connect_start'||call.action==='connect_poll'){res.end(JSON.stringify({session:'s1',state:'running',label:'Zoom',source:'zoom',lines:['Checking the account']}));return}
  res.end('{}');return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const look=page=>page.evaluate(()=>{const vis=el=>!!el&&el.getClientRects().length>0,box=document.querySelector('#connect-add');
 return {title:vis(document.querySelector('#conn-title'))?document.querySelector('#conn-title').textContent:null,view:box.dataset.view,
  on:document.querySelector('#health-tabs [aria-selected="true"]')?.dataset.healthPane||null,cats:[...document.querySelectorAll('#health-tabs .conn-cat')].filter(vis).length,
  tiles:[...box.querySelectorAll('.connect-source b')].filter(vis).map(b=>b.textContent),scope:vis(box.querySelector('.connect-scope')),
  width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth}});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,mobile] of [[1440,900,false],[390,844,true]]){
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  const tag=String(width),shot=async name=>{if(!shots)return;
   await page.waitForFunction(()=>[...document.images].filter(i=>i.getClientRects().length).every(i=>i.complete&&i.naturalWidth>0));await page.screenshot({path:`${shots}/${tag}-${name}.png`,fullPage:true})};
  const kind=async id=>{await page.locator(`#health-tabs [data-health-pane="${id}"]`).click();await quiet(page);return look(page)};
  await page.goto(base+'/#connections=chat');await page.locator('#connect-add .connect-source').first().waitFor();await quiet(page);
  // a source's form (LinkedIn: Work or personal, Company)
  await page.locator('#connect-add [data-connect="linkedin"]').click();await quiet(page);let v=await look(page);
  assert.deepEqual([v.title,v.view,v.scope],['Chat','form',true],`${tag}: LinkedIn's form, in Chat`);
  await shot('form');
  if(mobile){
   // a phone: the form is its own page, the side list hidden; ‹ Connections leaves the form for the list
   assert.equal(v.cats,0,`${tag}: no side list beside a setup on a phone`);
   await page.locator('[data-conn-back]').click();await quiet(page);v=await look(page);
   assert.deepEqual([v.title,v.view],[null,'grid'],`${tag}: ‹ Connections leaves the form`);
   await kind('chat');v=await look(page);
   assert.deepEqual([v.title,v.view,v.tiles],['Chat','grid',['LinkedIn']],`${tag}: Chat again shows its sources, not the form`);
   assert.ok(v.scroll<=v.width,`${tag}: no sideways scroll`);
   await shot('after');await context.close();continue}
  v=await kind('mail');
  assert.deepEqual([v.title,v.on,v.view,v.scope],['Email','mail','grid',false],`${tag}: Email in the side list opens Email and leaves the form`);
  assert.deepEqual(v.tiles,['Gmail','Other email'],`${tag}: Email's sources`);
  await shot('after-form');
  v=await kind('chat');
  assert.deepEqual([v.title,v.view,v.tiles],['Chat','grid',['LinkedIn']],`${tag}: back in Chat, the form is closed`);
  // a form with a password (Other email): the same
  await kind('mail');await page.locator('#connect-add [data-connect="imap"]').click();await quiet(page);v=await look(page);
  assert.deepEqual([v.title,v.view],['Email','form'],`${tag}: Other email's form`);
  v=await kind('other');
  assert.deepEqual([v.title,v.on,v.view,v.tiles],['Other','other','grid',['RSS feeds']],`${tag}: Other opens, the form closed`);
  // a sign-in (Gmail)
  await kind('mail');await page.locator('#connect-add [data-connect-signin="gmail"]').click();await quiet(page);v=await look(page);
  assert.deepEqual([v.title,v.view],['Email','signin'],`${tag}: Gmail's sign-in`);
  await shot('signin');
  v=await kind('meetings');
  assert.deepEqual([v.title,v.on,v.view,v.tiles],['Meetings','meetings','grid',['Zoom']],`${tag}: Meetings opens, the sign-in closed`);
  // a run under way (Zoom): another kind stops it, as ‹ Connections does
  await page.locator('#connect-add [data-connect="zoom"]').click();await page.locator('#connect-add[data-view="run"]').waitFor();v=await look(page);
  assert.deepEqual([v.title,v.view],['Meetings','run'],`${tag}: Zoom's run`);
  v=await kind('reviews');
  assert.deepEqual((await waitForAction(actions,'connect_cancel')).args,{session:'s1'},`${tag}: the run is stopped`);
  assert.deepEqual([v.title,v.on],['Checks','reviews'],`${tag}: Checks opens`);
  v=await kind('meetings');
  assert.deepEqual([v.title,v.view,v.tiles],['Meetings','grid',['Zoom']],`${tag}: back in Meetings, no run`);
  assert.ok(v.scroll<=v.width,`${tag}: no sideways scroll`);
  // from elsewhere, with a form left open: To-dos' Details opens Checks, a link opens its kind (+ Add keeps the setup)
  await kind('chat');await page.locator('#connect-add [data-connect="linkedin"]').click();await quiet(page);
  await page.locator('nav [data-tab="inbox"]').click();await page.locator('#suggestions .all-clear [data-clear-more]').click();
  await page.locator('#suggestions .all-clear [data-check-details]').click();await page.locator('#health').waitFor();await quiet(page);v=await look(page);
  assert.deepEqual([v.title,v.on,v.view],['Checks','reviews','grid'],`${tag}: Details opens Checks and leaves the form`);
  await shot('details');
  await kind('chat');await page.locator('#connect-add [data-connect="linkedin"]').click();await quiet(page);
  await page.evaluate(()=>{location.hash='#connections=mail'});await page.locator('#conn-title',{hasText:'Email'}).waitFor();await quiet(page);v=await look(page);
  assert.deepEqual([v.title,v.view,v.tiles],['Email','grid',['Gmail','Other email']],`${tag}: #connections=mail opens Email and leaves the form`);
  await kind('chat');await page.locator('#connect-add [data-connect="linkedin"]').click();await quiet(page);
  await page.evaluate(()=>showTab('health','add'));await quiet(page);v=await look(page);
  assert.deepEqual([v.title,v.view],['Chat','form'],`${tag}: + Add shows the setup under way`);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('connect leave by kind dashboard ok');
