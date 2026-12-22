import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Text written for one conversation never shows in another's box and is never sent there: a to-do's chat (typed, waiting
// behind a slow message, refused, or dictated while the owner moves on to the next chat) and a reply (two chats of one
// name, a draft from The Machine that comes back late, one kept under the name by an older version). Made-up data.
const page=(await dashboardPage()).replace('__CSRF__','f'.repeat(64)).replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__','');
const A='a'.repeat(16),B='b'.repeat(16),iso=new Date().toISOString();
const card=(id,title)=>({id,title,body:title,status:'pending',scope:'work',created_at:iso,event_ids:[],next_actions:[]});
const state={ui_version:'v1',suggestions:[card(A,'First job'),card(B,'Second job')],promises:[],suggestion_counts:{pending:2},decisions:[],analyses:[],deliveries:[],
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],inbox:true,check:{},fleet:{on:false}};
// The conversations, by message: two WhatsApp chats called Alex, #general in two Slack workspaces
const CHATS={1:['whatsapp','Alex'],2:['whatsapp','Alex'],3:['slack','#general'],4:['slack','#general']};
let calls=[],hold=null,refuse=false,alone=false;
const server=createServer(async(q,s)=>{let raw='';for await(const c of q)raw+=c;const u=new URL(q.url,'http://fixture.invalid');
 const json=(v,code=200)=>{s.statusCode=code;s.setHeader('Content-Type','application/json');s.end(JSON.stringify(v))};
 if(u.pathname==='/'){s.setHeader('Content-Type','text/html');return s.end(page)}
 if(u.pathname==='/api/status')return json(state);
 if(u.pathname==='/api/session')return json({csrf:'f'.repeat(64)});
 if(u.pathname==='/api/originals'){const id=+u.searchParams.get('event'),[kind,chat]=CHATS[id]||[];
  return json(u.searchParams.has('after')?{after:[]}:{originals:[{event_id:id,view:'chat',kind,source:kind+'.message',chat,from:chat,occurred_at:iso,title:chat,body:'hello from number '+id,format:'text',attachments:[],reply:'reply'}]})}
 if(u.pathname==='/api/action'){const {action,args}=JSON.parse(raw||'{}');if(action!=='todo_ready')calls.push({action,args});
  if(action==='card_chat')return json({session:true,status:'ok',active:false,items:[]});
  if(action==='decide'){await hold;return refuse?json({error:'This to-do changed. Look again.'},400):json({status:'instructions'})}
  if(action==='message_reply'){if(args.named)return json({alone});if(args.draft){await hold;return json({body:'Drafted for number '+args.event})}
   const [kind,to]=CHATS[args.event];
   return json({kind,to,reply_thread:'thread-'+args.event,...(kind==='slack'?{slack_channel:true,group:true,why:'',broadcast:'<!(here|channel)>'}:{})})}
  if(action==='message_reply_send'){await hold;return json({error:'Not now.'},400)}
  return json({})}
 if(u.pathname.startsWith('/api/'))return json(u.pathname==='/api/events'?[]:{});
 s.statusCode=404;s.end()});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const held=()=>{let free;hold=new Promise(r=>{free=()=>{hold=null;r()}});return free};
const decided=()=>calls.filter(c=>c.action==='decide').map(c=>[c.args.suggestion_id[0],c.args.feedback]);
try{
 const context=await browser.newContext({viewport:{width:1300,height:900},locale:'en-US'}),p=await context.newPage();
 p.on('pageerror',e=>errors.push(e.message));
 await p.goto('http://127.0.0.1:'+server.address().port+'/');await p.waitForFunction(()=>state?.suggestions&&drawnWhole);
 // What the page still does on its own after an answer (drafts put back, a redraw) is done
 const calm=()=>p.evaluate(async()=>{await chatDraftsLoaded;for(let i=0;i<12;i++)await new Promise(r=>requestAnimationFrame(r))});
 const answer=async(action,free)=>{await Promise.all([p.waitForResponse(r=>r.request().postData()?.includes(`"${action}"`)),free()]);await calm()};
 const box=p.locator('#chat-input'),val=()=>box.inputValue();
 const go=async id=>{await p.evaluate(id=>chatGo(id),id);await p.locator(`.chat-layout[data-chat="${id}"] #chat-input`).waitFor();await calm()};

 // Typed in one chat, then the next one from the sidebar: its box has its own text, and Enter sends that there
 await go(A);await box.fill('typed in the first, not sent');
 await p.locator(`#side-cards a[href="#chat=${B}"]`).first().click();await p.locator(`.chat-layout[data-chat="${B}"]`).waitFor();await calm();
 assert.equal(await val(),'','the next chat opens with an empty box');
 await box.press('Enter');await box.fill('typed in the second');await go(A);
 assert.equal(await val(),'typed in the first, not sent','the first one has its own back');
 await go(B);assert.equal(await val(),'typed in the second','and so has the second');assert.deepEqual(decided(),[]);
 await box.fill('');await go(A);await box.fill('');

 // Refused once another chat is open: back in its own draft, before what waits there, and never in the open one
 let free=held();refuse=true;await box.fill('about the first job');await box.press('Enter');await waitForAction(calls,'decide');
 await go(B);assert.ok(!(await p.locator('#chat-log').textContent()).includes('about the first job'));
 free();await p.locator('#toast',{hasText:'This to-do changed'}).waitFor();await calm();
 assert.equal(await val(),'','the open chat stays empty');await go(A);assert.equal(await val(),'about the first job','it waits where it was written');

 // One that waits behind a slow one goes to the to-do it was written on, whatever is open and typed by then
 refuse=false;calls=[];free=held();await box.fill('wish number one');await box.press('Enter');await box.fill('wish number two');await box.press('Enter');
 assert.equal(await val(),'','the box is free for the next');await go(B);await box.fill('half a thought');
 free();await waitForAction(calls,c=>c.args.feedback==='wish number two');await p.waitForFunction(()=>!chatSaves.size);await calm();
 assert.deepEqual(decided(),[['a','wish number one'],['a','wish number two']]);assert.equal(await val(),'half a thought');
 assert.ok(!(await p.locator('#chat-log').textContent()).includes('wish number'),'nor do they show in the open chat');

 // Dictated in one chat, written out after the next one opened: in the first one's draft
 await box.fill('');await go(A);await p.evaluate(()=>lazyPart('voice'));
 await p.evaluate(()=>{const b=document.querySelector('.chat-box');mic={box:b,input:'chat-input',chat:chatId,state:'work',levels:[],secs:1}});
 await go(B);await p.evaluate(()=>{micPaint(mic);micDone(mic,'said to the first')});await calm();
 assert.equal(await val(),'');await go(A);assert.equal(await val(),'said to the first');
 assert.equal(await p.evaluate(()=>mic),null);await box.fill('');

 // Two chats of one name keep a reply each
 const text=p.locator('#send-body'),open=async(id,inbox)=>{await p.evaluate(([id,inbox])=>openReply(id,0,inbox),[id,inbox]);await p.locator('#send-ctx',{hasText:'hello from number '+id}).waitFor();
  await p.waitForFunction(()=>ktIn&&!document.querySelector('#send-body').hidden);await calm()},shut=()=>p.evaluate(()=>document.querySelector('#send-dialog').close());
 for(const [first,other] of [[1,2],[3,4]]){
  await open(first,1);await text.fill('only for number '+first);await shut();
  await open(other,1);assert.equal(await text.inputValue(),'',CHATS[first][0]+': the other one of that name opens empty');await shut();
  await open(first,1);assert.equal(await text.inputValue(),'only for number '+first,CHATS[first][0]+': it waits in its own');await text.fill('');await shut()}

 // Draft it for me, answered after the other one opened
 free=held();await open(1,1);await p.locator('#send-draft').click();await shut();await open(2,1);await answer('message_reply',free);
 assert.equal(await text.inputValue(),'','a draft for the one isn’t put in the other');await shut();

 // Refused after the other one opened: kept for its own
 free=held();await open(1,1);await text.fill('refused for number 1');await p.locator('.reply-go').click();await waitForAction(calls,'message_reply_send');
 await shut();await open(2,1);await answer('message_reply_send',free);assert.equal(await text.inputValue(),'');await shut();
 await open(1,1);assert.equal(await text.inputValue(),'refused for number 1');await text.fill('');await shut();

 // Kept under the name by an older version: it comes back only when no other conversation has that name
 const old=()=>p.evaluate(()=>replyKeep('reply|whatsapp|Alex','from the older version'));
 await old();calls=[];await open(1,1);await waitForAction(calls,c=>c.args.named);await calm();assert.equal(await text.inputValue(),'','it could be the other one’s: left out');await shut();
 alone=true;await open(1,1);await p.waitForFunction(()=>document.querySelector('#send-body').value);assert.equal(await text.inputValue(),'from the older version');await shut();
 await open(2,1);assert.equal(await text.inputValue(),'','it moved, it isn’t there twice');await shut();
 assert.deepEqual(errors,[]);
 console.log('composer own conversation dashboard: ok');
}finally{await browser.close();server.close()}
