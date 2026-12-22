import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do whose picks are on the to-do (machine/todo_kinds.py: Subscriptions and trials, a cleanup) shows those picks in
// its chat too, in the to-do's own message: Keep or Cancel it per subscription, Keep or Unsubscribe per newsletter. Its
// chat used to show only the text that names them ("Keep or cancel each one") with Mark done, Snooze and Not needed, so
// the owner had no way to pick there. A pick in the chat goes through the same action as on the card. All mocked;
// TODO_KIND_CHAT_SHOTS=dir saves phone and desktop screenshots, light and dark.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
let cards,posts=[];
const reset=()=>{posts.length=0;cards=[
 {id:'a1a1a1a1a1a1a1a1',title:'A trial or renewal charges this week',status:'pending',scope:'work',created_at:now,event_ids:[1],
  body:'Keep or cancel each one. Nothing is sent or changed without your OK.\n\n- Fieldkit Pro: 40.00 USD a month, next charge 2030-12-02',
  source_line:'Source: your routine Subscriptions and trials',
  subs:{rows:[{n:0,name:'Fieldkit Pro',amount:'40.00',currency:'USD',period:'month',next:'2030-12-02',change:null,area:'work',choice:null,event:null,link:null,reply:true},
   {n:1,name:'Notely',amount:'5.00',currency:'USD',period:'month',next:'2030-12-05',change:{kind:'trial'},area:'work',choice:null,event:null,link:null,reply:false}]}},
 {id:'b2b2b2b2b2b2b2b2',title:'2 newsletters: keep or unsubscribe?',status:'pending',scope:'work',created_at:now,event_ids:[2],
  body:'Pick Keep or Unsubscribe for each one, then confirm. Nothing changes before that.',
  cleanup:{kind:'newsletters',items:[{n:1,from:'Brightpath Weekly',address:'news@brightpath.example',title:'This week in gardening',count:3,state:'open',plan:'one_click'},
   {n:2,from:'Parcelly Deals',address:'deals@parcelly.example',title:'48 hours only',count:1,state:'open',plan:'page'}]}},
 {id:'c3c3c3c3c3c3c3c3',title:'Time to reorder coffee beans',status:'pending',scope:'personal',created_at:now,event_ids:[3],body:'Bought every 3 weeks.',
  reorder:{title:'Espresso beans 1 kg',variant:'Whole bean',store:'beans.example',store_name:'Beans Co',price:'24.50',currency:'EUR',last_on:'2030-11-01',usual:21,way:{kind:'open',url:'https://beans.example/p/espresso'}}}]};
// The facts' rows, by their top: the grid's columns as laid out
const factRows=scope=>scope.locator('.ro-facts>div').evaluateAll(ds=>new Set(ds.map(d=>Math.round(d.getBoundingClientRect().top))).size);
const items=[];  // nothing said yet: the chat opens with the to-do's own message
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],
  fleet:{on:false,fleets:[]},facts:[],moved:[]}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body);if(action!=='todo_ready')posts.push({action,args});
  if(action==='card_chat'){res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k'+posts.length,items}));return}
  if(action==='subs_pick'){res.end(JSON.stringify({saved:true,choice:args.choice,...(args.choice==='cancel'?{draft:{to:'billing@fieldkit.example',subject:'Cancel my Fieldkit Pro subscription',body:'Hello'}}:{})}));return}
  res.end('{}');return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;const shots=process.env.TODO_KIND_CHAT_SHOTS;
const noSideScroll=async(page,width)=>{
 assert.ok(await page.evaluate(()=>document.scrollingElement.scrollWidth<=document.scrollingElement.clientWidth),'no horizontal scroll at '+width);
 assert.ok(await page.locator('#chat-log').evaluate(e=>e.scrollWidth<=e.clientWidth),'chat log does not overflow sideways at '+width)};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){
  reset();
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'}),page=await context.newPage();
  page.on('pageerror',e=>errors.push(e.message));
  // Subscriptions: each row with Keep and Cancel it, in the to-do's message, once
  await page.goto(`http://127.0.0.1:${server.address().port}/#chat=a1a1a1a1a1a1a1a1`);
  const msg=page.locator('#chat-log .chat-card');await msg.locator('.sb-row').first().waitFor();
  assert.equal(await msg.locator('.sb-row').count(),2);
  assert.match(await msg.locator('.sb-lead').innerText(),/^Keep or cancel each one/);
  assert.equal(await msg.getByRole('button',{name:'Keep'}).count(),2);
  assert.equal(await msg.getByRole('button',{name:'Cancel it'}).count(),2);
  assert.equal(await page.locator('.sb-row').count(),2,'one copy: in the to-do’s message');
  // The rows line up with the text above them, as on the card (no list indent from the chat's bubbles)
  const left=async sel=>(await msg.locator(sel).first().boundingBox()).x;
  assert.equal(await left('.sb-row'),await left('.sb-lead'));
  await noSideScroll(page,width);
  if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/subs-chat-${width}-${scheme}.png`})}
  if(scheme==='light'){
   // Keep in the chat: the card's own action, and the row says Kept with Undo
   await msg.getByRole('button',{name:'Keep'}).first().click();
   await msg.locator('.sb-end',{hasText:'Kept'}).waitFor();
   // Cancel it: the way out (a draft that goes only on Send), still nothing sent
   await msg.getByRole('button',{name:'Cancel it'}).first().click();
   await msg.locator('.sb-draft').waitFor();
   assert.ok(await msg.getByRole('button',{name:'Review and send'}).isVisible());
   assert.deepEqual(posts.filter(p=>p.action==='subs_pick').map(p=>p.args),[{suggestion_id:'a1a1a1a1a1a1a1a1',item:0,choice:'keep'},{suggestion_id:'a1a1a1a1a1a1a1a1',item:1,choice:'cancel'}]);
   assert.equal(posts.filter(p=>p.action==='decide').length,0,'a pick decides nothing else');
   await noSideScroll(page,width);
   if(shots)await page.screenshot({path:`${shots}/subs-chat-picked-${width}.png`});
  }
  // The same for the class: a cleanup's rows show in its chat
  await page.goto(`http://127.0.0.1:${server.address().port}/#chat=b2b2b2b2b2b2b2b2`);
  const clean=page.locator('#chat-log .chat-card');await clean.getByText('Brightpath Weekly').waitFor();
  assert.ok(await clean.getByText('Parcelly Deals').isVisible());
  await noSideScroll(page,width);
  if(shots)await page.screenshot({path:`${shots}/cleanup-chat-${width}-${scheme}.png`});
  // A reorder's facts keep the card's grid in the chat (a box as wide as the column, not shrunk to its words)
  await page.goto(`http://127.0.0.1:${server.address().port}/#chat=c3c3c3c3c3c3c3c3`);
  const ro=page.locator('#chat-log .chat-card');await ro.locator('.ro-facts').waitFor();
  const col=await page.locator('#chat-log .chat-card').first().evaluate(e=>e.getBoundingClientRect().width);
  assert.equal(await ro.locator('.ro-facts').evaluate(e=>Math.round(e.getBoundingClientRect().width)),Math.round(col),'the facts span the column');
  assert.equal(await factRows(ro),width>=1000?1:2,'the facts in a grid, as on the card');
  await noSideScroll(page,width);
  if(shots)await page.screenshot({path:`${shots}/reorder-chat-${width}-${scheme}.png`});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
