import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {mkdirSync,readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter,quiet,trackRequests} from './page-calls.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do's messages open in the same window as the Inbox's (events-todo-open.js): a Slack DM, a WhatsApp group and an
// email thread that can be answered open in the reply window, never the old viewer titled by the to-do: the person's
// or group's head, the conversation with its Message box (an email's thread with Reply under it), ⋮ with Conversation
// info and Back to the to-do. The to-do's own messages are marked "This to-do" and in view as it opens, also when the
// conversation went on after them. The same message opened from a Graph person's timeline and from Search opens that
// same window, there with nothing marked. Back to the to-do closes it with the to-do in view. Answers come from the real
// handlers (tests/test_todo_open.py dump_todo_open, made-up messages); a stand-in server, so nothing is ever sent.
// TODO_OPEN_SHOTS=dir saves screenshots; TODO_REPLY_SHOTS=dir takes the sent notice.
// INBOX_JUMP_SHOTS=dir takes menus and the opened Inbox header.
// TODO_OPEN_PAGE=<other dashboard.html> takes a before set.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_todo_open as c
with tempfile.TemporaryDirectory() as folder:
    print(c.dump_todo_open(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),NOW=Date.parse('2026-12-08T15:00:00Z');
const SRC={slack:'Source: Slack DM from Rae Fenn',whatsapp:'Source: WhatsApp from Mira Stone',email:'Source: email from Avery Stone'};
const cards=Object.entries(data.todos).map(([k,id])=>({id,title:data.titles[k],body:'',status:'pending',scope:'work',created_at:new Date(NOW-6e5).toISOString(),
 event_ids:data.marked[k],source_line:SRC[k]}));
const original=k=>data.originals[`event=${data.main[k]}`].originals[0];
const person={id:'p:rae',kind:'person',name:'Rae Fenn',strength:2,closeness:'close',last_at:original('slack').occurred_at,signals:9,ids:[],links:[],open:{cards:[]},log:[],
 recent:[{id:data.main.slack,account_id:'sl',kind:'slack.message',occurred_at:original('slack').occurred_at,title:'#DM Rae Fenn',from:'Rae Fenn',from_me:false,dm:true,preview:original('slack').body}]};
const state={suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},
 connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const other=process.env.TODO_OPEN_PAGE,dashboard=await dashboardPage(other||undefined),shots=process.env.TODO_OPEN_SHOTS;
const menuShots=process.env.INBOX_JUMP_SHOTS;
if(menuShots)mkdirSync(menuShots,{recursive:true});
const replyShots=process.env.TODO_REPLY_SHOTS;
if(replyShots)mkdirSync(replyShots,{recursive:true});
let actions=[],sentTodo=null,replyPlace='waiting';
const en=await readCatalog('en');
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){
  const event=url.searchParams.get('event');
  // The Slack row is older than the loaded page; the email row is already there.
  res.end(JSON.stringify(event?{row:data.inbox[event]||null}:{items:[data.inbox[data.main.email]],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('node')?person:{projects:[],people:[person],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/events'){const o=original('slack');
  res.end(JSON.stringify(url.searchParams.get('q')?[{id:o.event_id,account_id:'sl',kind:'slack.message',occurred_at:o.occurred_at,title:'DM',body:o.body,metadata:{}}]:[]));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);actions.push(b.action);
  if(b.action==='message_reply'&&!b.args.draft){res.end(JSON.stringify(data.reply[b.args.event]));return}
  if(b.action==='message_reply_send'){
   sentTodo=b.args.reply_todo;res.end('{"suggestion_id":"reply-record","revision":"v1"}');return}
  if(b.action==='confirm_action'){res.end('{"status":"queued"}');return}
  if(b.action==='message_reply_status'){
   res.end(JSON.stringify({state:'sent',todo_id:sentTodo,todo_state:sentTodo?replyPlace:undefined,
    todo_reason:replyPlace==='open'?'The pricing sheet still needs to be sent.':undefined,synced:true}));return}
  res.statusCode=400;res.end('{"error":"Held in this test"}');return}  // nothing else is done here, nothing sent
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 const asset={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('.png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${asset}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
const SAID={slack:['Could you send me the booth pricing sheet by Friday?','Finance needs it for the budget review.'],
 whatsapp:['Can someone book the parking for Saturday?','We need two spots near the hall.']};
const HEAD={slack:['Rae Fenn','Slack'],whatsapp:['Booth crew','WhatsApp group'],email:['Avery Stone','Email · avery@fair.example']};  // the subject is the thread's title under it (gmThread)
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots||menuShots?[[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[1440,700,'dark'],[1280,650,'light'],[390,844,'light'],[390,844,'dark']]:[[390,844,'dark'],[1440,900,'light'],...(replyShots?[[1440,900,'dark'],[1440,700,'light'],[390,844,'light']]:[]),[1280,650,'light']];
 for(const [width,height,scheme] of sizes){
  state.inbox=false;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',
   hasTouch:width===390,deviceScaleFactor:menuShots?3:1});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),viewer=page.locator('#email-dialog');
  const shot=async k=>{if(shots)await page.screenshot({path:`${shots}/${other?'before':'after'}-${k}-${width}x${height}-${scheme}.png`})};
  const settled=()=>page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'&&a instanceof CSSTransition));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.locator('#task-'+data.todos.slack).waitFor();
  const open=async k=>{await page.locator(`#task-${data.todos[k]} [data-original="read"]`).click();
   if(other&&!menuShots){await viewer.locator('.convo-say,.email-text').first().waitFor();await quiet(page);return}
   await win.locator(k==='email'?'#send-thread [data-todo]':'#send-ctx .convo-main').first().waitFor();await settled();await quiet(page)};
  const shut=async()=>{for(const d of [win,viewer])await d.evaluate(d=>d.open&&d.close())};
  // in view: inside the window's scrolling box, under its head and over its box
  const inView=sel=>page.evaluate(sel=>{const e=document.querySelector(sel),r=e.getBoundingClientRect(),d=e.closest('dialog'),
   top=d.querySelector('.snooze-heading').getBoundingClientRect().bottom,sc=e.closest('#send-ctx')||d,bottom=Math.min(sc.getBoundingClientRect().bottom,(d.querySelector('#send-body-label')||d).getBoundingClientRect().top||1e9);
   return r.height>0&&r.top>=top-1&&r.bottom<=bottom+1},sel);
  for(const k of menuShots?[]:['slack','whatsapp','email']){
   actions=[];await open(k);await shot(`todo-${k}`);
   if(other){await shut();continue}
   assert.ok(!await viewer.evaluate(d=>d.open),`${k}: not the old viewer`);
   assert.deepEqual([await win.locator('#send-title .reply-name').innerText(),await win.locator('#send-title .reply-sub').innerText()],HEAD[k],`${k}: the head the Inbox shows`);
   assert.doesNotMatch(await win.innerText(),new RegExp(data.titles[k]),`${k}: never titled by the to-do`);
   assert.ok(actions.includes('message_reply'),`${k}: the reply window, as the Inbox opens it`);
   if(k==='email'){
    assert.deepEqual(await win.locator('#send-thread .convo-this').allInnerTexts(),['This to-do']);
    assert.ok(await win.locator('#send-thread [data-todo] + details.reply-near[open]').count()===1,'the to-do\'s mail, open under its line');
    assert.match(await win.locator('#send-thread details[open]').innerText(),/lighting option/);
    assert.ok(await inView('#send-thread [data-todo]'),'the to-do\'s mail in view, though the thread went on after it');
    assert.equal(await win.locator('#send-thread .mg-subject').innerText(),'Quote for the booth');
    // its line right under the head, as a thread opens on its newest (and kept there as the mails take their size)
    // (or as far down as the window scrolls, when the thread is short)
    const [gap,end]=await page.evaluate(()=>{const d=document.querySelector('#send-dialog');
     return [document.querySelector('#send-thread [data-todo]').getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom,d.scrollTop+d.clientHeight>=d.scrollHeight-1]});
    assert.ok(gap>=0&&(gap<=16||end),'the to-do\'s line at the top: '+gap);
    assert.ok(await win.locator('#send-thread .reply-acts [data-reply]').first().isVisible(),'Reply under the thread');
   }else{
    assert.deepEqual(await win.locator('#send-ctx .convo-main .convo-said, #send-ctx .convo-main:not(:has(.convo-said))').allInnerTexts(),SAID[k],`${k}: the to-do's messages marked`);
    assert.deepEqual(await win.locator('#send-ctx .convo-this').allInnerTexts(),['This to-do'],'one line over them');
    assert.ok(await inView('#send-ctx .convo-main'),`${k}: the to-do's first message in view, though the chat went on after it`);
    assert.ok(await win.locator('#send-body').isVisible(),'the Message box');
    assert.match(await win.locator('#send-ctx').innerText(),/./);
    assert.doesNotMatch(await win.locator('#send-ctx').innerText(),/DM with/,'no "DM with" line: the head names them');
   }
   // ⋮: Conversation info, and Back to the to-do, which closes the window with the to-do in view
   await win.locator('.reply-kebab').click();const items=win.locator('.reply-menu [role=menuitem]:visible');  // (the compose's own, like Discard draft, hide while reading)
   assert.equal(await items.filter({hasText:'Open in Inbox'}).count(),0,'the menu item is hidden with Inbox off');
   assert.deepEqual((await items.allInnerTexts()).map(s=>s.trim()).filter(s=>!/^Open in /.test(s)&&s!=='Send later'),['Conversation info','Back to the to-do']);
   if(k==='slack')await shot('todo-slack-menu');
   await items.filter({hasText:'Back to the to-do'}).click();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
   assert.ok(await page.locator('#task-'+data.todos[k]).evaluate(e=>{const r=e.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight}),'the to-do in view');
   assert.ok(!page.url().includes('#chat='),'it stays on To-dos');
  }
  if(other&&!menuShots){await context.close();continue}
  if(!menuShots){
   await open('slack');await win.locator('#send-body').fill('Any news on the pricing sheet?');
   const sent=await callAfter(page,'message_reply_send',()=>win.locator('.reply-go').click());
   assert.equal(sent.args.reply_todo,data.todos.slack);
   const toast=page.locator('#toast.show');
   await toast.getByText(catalogText(en,'Sent. Moved to Waiting on others.'),{exact:false}).waitFor();
   assert.equal(await toast.locator('[data-toast-open]').getAttribute('data-toast-open'),data.todos.slack);
   if(replyShots)await page.screenshot({path:`${replyShots}/reply-waiting-${width}x${height}-${scheme}.png`});
   await toast.locator('[data-toast-open]').click();
   await win.waitFor({state:'hidden'});await page.locator('#task-'+data.todos.slack+'.flash').waitFor();
   const card=cards.find(c=>c.id===data.todos.slack),elt=page.locator('#task-'+card.id),reason='The pricing sheet still needs to be sent.';
   const capture=async name=>{if(!replyShots)return;await page.evaluate(async()=>{await document.fonts.ready;
    await Promise.all([...document.images].filter(i=>i.getBoundingClientRect().width).map(i=>i.decode()))});
    await page.screenshot({path:`${replyShots}/${name}-${width}x${height}-${scheme}.png`,animations:'disabled'})};
   try{
    Object.assign(card,{status:'prepared',outcome:JSON.stringify({state:'needs_you',needs:'Can you send the pricing sheet?'})});
    await page.evaluate(()=>refresh());
    await elt.getByRole('button',{name:'Answer',exact:true}).waitFor();
    await open('slack');replyPlace='checking';
    card.conversation_reply={todo_state:'checking',text:'Sent. Checking if this is done…'};
    await win.locator('#send-body').fill('Thanks, I found the front page.');
    await win.locator('.reply-go').click();
    await toast.getByText('Sent. Checking if this is done…',{exact:false}).waitFor();
    await shut();await elt.getByText('Sent. Checking if this is done…',{exact:true}).waitFor();
    assert.equal(await elt.getByRole('button',{name:'Answer',exact:true}).count(),0);
    await capture('checking');
    replyPlace='open';card.conversation_reply={todo_state:'open',text:'Sent. Kept open. '+reason};
    await page.evaluate(()=>refresh());
    await toast.getByText(reason,{exact:false}).waitFor();
    await elt.getByText('Sent. Kept open. '+reason,{exact:true}).waitFor();
    await capture('kept-open');
   }finally{replyPlace='waiting';delete card.outcome;delete card.conversation_reply;card.status='pending'}
  }
  state.inbox=true;
  await page.evaluate(()=>refresh());
  await page.locator('#tab-inbox').waitFor({state:width>=1024?'visible':'attached'});
  const menu=win.locator('.reply-menu:visible'),link=menu.getByRole('menuitem',{name:'Open in Inbox',exact:true});
  for(const k of menuShots?['slack']:['slack','email']){
   const id=data.main[k],row=data.inbox[id];
   assert.notEqual(row.id,id,'the Inbox lists a newer message than the source');
  await open(k);
  await win.locator('.reply-kebab').click();
   const snap=async(where,crop=menu)=>{if(menuShots){
    await quiet(page);
    assert.ok(await page.evaluate(async()=>{await document.fonts.ready;return [...document.images].filter(x=>x.checkVisibility()).every(x=>x.complete&&x.naturalWidth)}),'visible images loaded');
    const path=`${menuShots}/${other?'before':'after'}-${where}-${width}x${height}-${scheme}`;
    await page.screenshot({path:path+'.png'});await crop.screenshot({path:path+'-crop.png'});
   }};
   if(!other){
    await link.waitFor();
    assert.equal(await menu.getByRole('menuitem').first().innerText(),'Open in Inbox');
    assert.equal(await link.locator('svg').innerHTML(),await page.locator('#tab-inbox svg').innerHTML());
   }
   await snap('menu');
   if(other&&!await link.count())continue;
   await link.click();
   await page.locator('#conversations').waitFor({state:'visible'});
   const selected=page.locator(`#ib-list [data-ib-thread="${row.thread}"] .ib-row[aria-current]`);
   await selected.waitFor({state:'attached'});assert.equal(await selected.getAttribute('data-ib-event'),String(row.id));
   const anchored=k==='email'?`#send-thread details[open]:has([data-ev="${id}"])`:'#send-ctx .convo-from';
   await win.locator(anchored).waitFor();await settled();await quiet(page);
   assert.ok(await inView(anchored),'the older source message opens in view');
   if(k==='slack')assert.equal(await win.locator(anchored).innerText(),SAID.slack[0]);
   if(width>=900)assert.ok(await win.evaluate(d=>d.parentElement.id==='ib-pane'&&!d.matches(':modal')),'open on the right');
   else assert.ok(await win.evaluate(d=>d.matches(':modal')&&Math.abs(d.offsetWidth-innerWidth)<1&&Math.abs(d.offsetHeight-innerHeight)<1),'open full screen');
   if(!other){
    const heading=win.locator('.snooze-heading'),done=heading.locator('[data-ib-act="done"]'),more=heading.locator('.reply-kebab');
    await done.waitFor();await more.waitFor();await quiet(page);
    const [d,m]=await Promise.all([done.boundingBox(),more.boundingBox()]);
    const gap=m.x-(d.x+d.width);
    await snap('inbox-header',heading);
    // on a touch screen Mark done stands clear of its neighbors (shell-touch.css)
    const clear=await page.evaluate(()=>matchMedia('(pointer:coarse)').matches);
    assert.ok(clear?gap===14:gap>=0&&gap<=4,`${k} ${width}px: gap between Mark done and menu is ${gap}px`);
   }
   await win.locator('.reply-kebab').click();
   assert.equal(await link.count(),0,'no jump from the Inbox itself');await snap('inbox-menu');await page.keyboard.press('Escape');
   await page.goBack();
   await win.waitFor({state:'hidden'});await page.locator('#conversations').waitFor({state:'hidden'});
   await page.waitForFunction(id=>{const r=document.getElementById('task-'+id)?.getBoundingClientRect();return r&&r.bottom>0&&r.top<innerHeight},data.todos[k]);
  }
  if(menuShots){
   if(!other){
    await page.evaluate(entry=>whatsNewOpen({entries:[entry]}),data.whats_new);
    await page.locator('#whats-new .wn-art.on svg').waitFor();await settled();
    await page.screenshot({path:`${menuShots}/whats-new-${width}x${height}-${scheme}.png`});
   }
   await context.close();continue;
  }
  // A message viewer/reply window alone doesn't mean the conversation belongs in the Inbox.
  const missing='**/api/inbox?event='+data.main.whatsapp;
  await page.route(missing,route=>route.fulfill({json:{row:null}}));
  await open('whatsapp');await win.locator('.reply-kebab').click();await quiet(page);
  assert.equal(await link.count(),0,'no jump when the Inbox has no row');await shut();
  await page.unroute(missing);
  // the same message from a Graph person and from Search: the same window, nothing marked
  const same=async how=>{await win.locator('#send-ctx .convo-say').first().waitFor();await settled();
   assert.ok(!await viewer.evaluate(d=>d.open),`${how}: not the viewer`);
   assert.deepEqual([await win.locator('#send-title .reply-name').innerText(),await win.locator('#send-title .reply-sub').innerText()],HEAD.slack,`${how}: the same head`);
   assert.equal(await win.locator('#send-ctx .convo-this').count(),0,`${how}: nothing marked`);
   assert.ok(await win.locator('#send-body').isVisible());
   await win.locator('.reply-kebab').click();
   assert.ok(!(await win.locator('.reply-menu').innerText()).includes('Back to the to-do'),`${how}: no to-do to go back to`);
   await shut()};
  await page.goto(`http://127.0.0.1:${server.address().port}/#graph/p%3Arae`);await page.locator('.graph-events .graph-event').first().waitFor();
  let reads=0;page.on('request',r=>{if(new URL(r.url()).search===`?event=${data.main.slack}`&&new URL(r.url()).pathname==='/api/originals')reads++});
  await page.locator(`.graph-events .graph-event[data-event="${data.main.slack}"]`).click();await same('Graph');await shot('graph-slack');
  assert.equal(reads,1,'the reply window uses the message read while routing the click');
  await page.evaluate(()=>msgSearch('pricing sheet'));await page.locator(`#results article[data-event="${data.main.slack}"]`).click();await same('Search');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('todo open dashboard ok');
}finally{await browser?.close();server.close()}
