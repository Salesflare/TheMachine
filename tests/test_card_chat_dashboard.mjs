import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');
const en=await readCatalog('en'),english=key=>catalogText(en,key);

// Card chat: the card's title, its Chat › link or its "Asked" note opens #chat=<id>: a header with back, the title
// and a ⋯ menu, the conversation from the service's card_chat strictly by time (the source first, the card itself as
// the first message with its question and choices, the owner's own taps as quiet lines on the right with repeats
// folded, the steps before the reply, drafts inline with what changed, a coding agent's answers with their files),
// polled once a second while the run goes, one compact bottom (a status line with its one way back, at most two
// suggestions, a slim message box), and the task list beside it (a drawer on a phone). A message is a Change: decide
// with choice other, a chat- decision id and the CSRF token; on a done card Reopen goes first.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),t0=Date.now()-60000;
const cards=[
 {id:'c1c1c1c1c1c1c1c1',title:'Reply to the venue',body:'They asked for a date.',status:'prepared',scope:'work',created_at:now,event_ids:[1],
  latest_feedback:{choice:'other',feedback:'Make it shorter',created_at:now}},
 {id:'c2c2c2c2c2c2c2c2',title:'Renew the passport',body:'It runs out in May.',status:'pending',scope:'personal',created_at:now,event_ids:[2]},
 {id:'c3c3c3c3c3c3c3c3',title:'Old finished task',body:'Done.',status:'completed',scope:'work',created_at:now,event_ids:[3]},
 {id:'c4c4c4c4c4c4c4c4',title:'Pay the deposit',body:'Due Friday.',status:'snoozed',snoozed_until:new Date(Date.now()+86400000).toISOString(),scope:'personal',created_at:now,event_ids:[4]},
 {id:'c5c5c5c5c5c5c5c5',title:'Alex needs your call on the venue',body:'Alex found two dates. I can check both and draft a reply for Alex.',status:'pending',scope:'work',created_at:now,event_ids:[5],
  chat_asks:JSON.stringify(['Offer Tuesday 10:00 instead','Ask Alex for the venue’s price list','A line far too long to be a tap over the message box, so it never shows'])},
 // A draft the Machine can't send (an internal note): Copy draft leads, the draft itself shows, with one line why
 {id:'c6c6c6c6c6c6c6c6',title:'Andrea needs your call on 60 mailboxes',body:'Drafted your note for Andrea. Nothing sent.\n\n[Draft and sources](memory/assistant/note.md)',status:'prepared',scope:'work',created_at:now,event_ids:[6],
  result_files:[{name:'note.md',path:'memory/assistant/note.md'}]},
 // A draft with a send path: Send leads, on the card and on the draft in the chat
 {id:'c8c8c8c8c8c8c8c8',title:'Waiting on Andrea',body:'Sent the nudge.',status:'completed',scope:'work',created_at:now,event_ids:[8]},
 {id:'c7c7c7c7c7c7c7c7',title:'Nudge Andrea about the signup',body:'Drafted a short nudge to Andrea.',status:'prepared',scope:'work',created_at:now,event_ids:[7],
  next_action:{kind:'menu',actions:[{kind:'slack',label:'Send to Andrea',body:'did you get a chance to try it?',revision:'r7',to_name:'andrea',account_id:'work-slack'}]},
  next_actions:[{kind:'slack',label:'Send to Andrea',body:'did you get a chance to try it?',revision:'r7',to_name:'andrea',account_id:'work-slack'}]},
 // An email reply sent from the chat (a fake send: the fixture plays the send queue)
 {id:'c9c9c9c9c9c9c9c9',title:'Reply to Robin about the pilot',body:'Drafted a reply to Robin.',status:'prepared',scope:'work',created_at:now,event_ids:[9],
  next_actions:[{kind:'email',label:'Reply to Robin',to:['robin@example.com'],to_name:'Robin Lee',from:'me@example.com',subject:'Re: Pilot',body:'Hi Robin, Thursday works.',revision:'r9',account_id:'work-mail'}]}];
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[{suggestion_id:'c3c3c3c3c3c3c3c3',choice:'complete',created_at:now}],analyses:[],deliveries:[],
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},agent_tools:[{id:'codex',name:'Codex',place:'local'},{id:'claude',name:'Claude Code',place:'local'}]});
const d0=t0-86400000*2,mail=b=>({kind:'email',to:['Sam'],subject:'Re: Dates',body:b,reply:true});
const history={session:true,status:'ok',active:false,cursor:'k1',items:[
 {kind:'source',from:'Sam Lee',via:'email',title:'Dates',text:'Can we do **Tuesday** instead?',mine:false,at:d0},
 ...[1,2,3].map(n=>({kind:'event',text:'Snoozed',mine:true,at:d0+n*1000})),
 ...Array.from({length:150},(_,n)=>({kind:'event',task_snooze:true,
  text:'Snoozed in '+['Google Tasks','Microsoft To Do','Todoist'][n%3],at:d0+60000+n*300000})),
 {kind:'event',text:'Do it',mine:true,at:t0+500},
 {kind:'steps',steps:['Reading the email','Writing the draft'],at:t0+1000},
 {kind:'reply',text:'Here is a **draft** <b>not bold</b>:\n\n- one\n- two',drafts:[mail('Hi Sam, Monday works.')],noted:true,at:t0+2000},
 {kind:'you',text:'Make it shorter',at:t0+3000},
 {kind:'reply',text:'Changed Monday to Tuesday.',drafts:[mail('Hi Sam, Tuesday works.')],at:t0+4000},
 {kind:'event',text:'Didn’t go out to Sam',mine:false,at:t0+5000},
 {kind:'you',text:'Check the venue site',to:'Codex',via:'agent',at:t0+6000},
 {kind:'agent',id:'aj_1',name:'Codex',text:'Both dates are free.',full:'Both dates are free. I wrote summary.md.',files:['build.log','summary.md','build.pid','.cache/a.json'],nothing_sent:true,at:t0+7000}]};
const actions=[];let live=null,newTodo=false;
const robinCard=cards.at(-1),robinDraft=robinCard.next_actions[0],cancelKey={job_id:'job-9',approval_id:'approval-9'},
 secondKey={job_id:'job-10',approval_id:'approval-10'},secondDraft={...robinDraft,revision:'r10',to:['lee@example.com'],to_name:'Lee',state:{status:'queued',cancel_send:secondKey}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/result'){res.end(JSON.stringify({text:'# Acme: draft internal answer for Andrea\n\n> Each person who uses the CRM needs their own seat;\n>\n> the mailbox count alone does not.\n\n## Verification\n- [Pricing](https://example.com/pricing): per user.'}));return}
 if(url.pathname==='/api/action'&&/"action":"client_error"/.test(body)){res.end('{"ok":true,"counted":0}');return}  // an error report (test_client_errors_dashboard.mjs), not a change
 if(url.pathname==='/api/action'){const r=JSON.parse(body);if(r.action!=='todo_ready')actions.push({...r,csrf:req.headers['x-csrf-token']});
  if(r.action==='card_chat'){
   if(r.args.suggestion_id==='c6c6c6c6c6c6c6c6'){res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k6',items:[{kind:'source',from:'Andrea',via:'intercom',note:true,text:'We need to ask J.',mine:false,at:t0-1000},{kind:'reply',text:'Drafted your note for Andrea. Nothing sent.',drafts:[],files:[{label:'Draft and sources',path:'memory/assistant/note.md'}],at:t0}]}));return}
   if(r.args.suggestion_id==='c8c8c8c8c8c8c8c8'){const m={kind:'slack',to:['Andrea'],subject:'',body:'how did it go?',reply:false};res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k8',items:[
    {kind:'reply',text:'Drafted a nudge.',drafts:[m],at:t0},{kind:'event',text:'Send canceled',mine:true,at:t0+1000},{kind:'reply',text:'Fixed her name.',drafts:[m],at:t0+2000},
    {kind:'event',text:'Sent to Andrea on Slack',sent:'how did it go?',mine:true,at:t0+3000}]}));return}
   if(r.args.suggestion_id===robinCard.id){res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k9',items:newTodo?[{kind:'event',text:robinDraft.state?.owner_cancelled?english('Canceled'):'Sending…',mine:true,at:t0}]:[{kind:'reply',text:'Drafted a reply to Robin.',drafts:robinCard.next_actions.map(a=>({kind:a.kind,to:[a.to_name.split(' ')[0]],subject:a.subject,body:a.body,reply:true})),at:t0}]}));return}
   if(r.args.suggestion_id==='c7c7c7c7c7c7c7c7'){res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k7',items:[{kind:'reply',text:'Drafted a short nudge to Andrea.',drafts:[{kind:'slack',to:['andrea'],subject:'',body:'did you get a chance to try it?',reply:false}],at:t0}]}));return}
   if(['c2c2c2c2c2c2c2c2','c5c5c5c5c5c5c5c5'].includes(r.args.suggestion_id)){res.end(JSON.stringify({session:false,active:false,status:null,items:[],cursor:null}));return}
   if(live){const step=live.shift();res.end(JSON.stringify(r.args.cursor?{session:true,active:true,status:'running',cursor:'k2',unchanged:true,live:{text:step}}:{...history,active:true,status:'running',live:{text:step}}));if(!live.length)live=null;return}
   res.end(JSON.stringify(history));return}
  if(r.action==='agent_draft'){res.end(JSON.stringify({suggestion_id:r.args.suggestion_id,brief:'Reply to the venue\n\nLinks:\n- https://mail.google.com/mail/u/?authuser=x#all/1a167\n\nFiles from the card, in your folder: card/messages.md',
   line:'Picks up “Reply to the venue” and reports back here. Sends nothing itself.',gets:[{kind:'mail',label:'5 emails'},{kind:'file',label:'messages.md'}]}));return}
  if(r.action==='agent_send'){res.end(JSON.stringify({id:'aj_x',name:'Codex',status:'sent'}));return}
  if(r.action==='confirm_action'){const a=cards.find(c=>c.id===r.args.suggestion_id).next_actions[0];a.state={status:'queued',revision:a.revision};res.end(JSON.stringify({status:'queued'}));return}
  if(r.action==='cancel_send'){const draft=r.args.job_id===secondKey.job_id?secondDraft:robinDraft;
   assert.deepEqual(r.args,draft.state.cancel_send);draft.state={status:'cancelled',owner_cancelled:true};res.end('{"status":"cancelled"}');return}
  if(r.action==='decide'){live=['Sure, a shorter one','Sure, a shorter one: Hi, Tuesday works.'];res.end(JSON.stringify({status:'instructions'}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:1280,height:900},locale:'en-US',timezoneId:'Europe/Brussels'});
 await context.route('**/*',route=>(new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort()).catch(e=>{if(!/already handled/.test(e.message))throw e}));  // one the test's own route had while it was taken off
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-c1c1c1c1c1c1c1c1').waitFor();
 const shot=async n=>{if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/${n}.png`})};
 // The small Chat link at the end of the Details row opens the chat (on a computer a click on the title renames the card;
 // a tap on a phone opens the chat)
 assert.equal(await page.locator('#task-c1c1c1c1c1c1c1c1 .card-foot a.card-chat-link[href="#chat=c1c1c1c1c1c1c1c1"]').count(),1);
 await page.locator('#task-c1c1c1c1c1c1c1c1 .card-foot a.card-chat-link').click();
 await page.locator('.chat-layout .chat-head').waitFor();
 assert.equal(new URL(page.url()).hash,'#chat=c1c1c1c1c1c1c1c1');
 // The header: back, the title and a ⋯ menu with the card's other actions
 assert.equal(await page.locator('#suggestions article.card').count(),0);
 assert.equal(await page.locator('.chat-head>*').count(),3);
 assert.equal(await page.locator('.chat-head h2.chat-title').textContent(),'Reply to the venue');
 assert.ok(!(await page.locator('#suggestion-stats').isVisible()));
 assert.equal(await page.locator('.chat-menu-list [data-choice="snooze"]').count(),1);
 assert.equal(await page.locator('.chat-menu-list [data-choice="change"]').count(),0);
 assert.equal(await page.locator('#chat-menu').evaluate(n=>getComputedStyle(n).visibility),'visible');
 // The task list in the sidebar on a computer, with this task marked; Done starts folded and opens
 assert.equal(await page.locator('.side-cards a[aria-current="page"]').textContent(),'Reply to the venue');
 assert.equal(await page.locator('[data-side-fold="done"]').getAttribute('aria-expanded'),'false');await page.locator('[data-side-fold="done"]').click();
 assert.ok((await page.locator('.side-cards a').allTextContents()).includes('Old finished task'));
 assert.ok(await page.locator('#side-cards').evaluate(n=>{n.style.maxHeight='90px';const ok=[...n.querySelectorAll('a')].every(a=>a.getBoundingClientRect().height>=24);n.style.maxHeight='';return ok}),'list rows keep their height when the list scrolls');
 // The conversation, by time: who wrote what first, day lines, 24 h times in Belgium
 await page.locator('#chat-log .chat-msg.machine .bubble ul').waitFor();
 assert.equal(await page.locator('#chat-log>*').first().getAttribute('class'),'chat-day');
 assert.match(await page.locator('#chat-log .chat-source .chat-from').textContent(),/^Sam Lee · Email/);
 assert.equal(await page.locator('#chat-log .chat-source .bubble strong').textContent(),'Tuesday');
 assert.ok((await page.locator('#chat-log .chat-day').count())>=2);
 for(const t of await page.locator('#chat-log .chat-time').allTextContents())assert.match(t,/^\d\d:\d\d$/);
 // The owner's own taps are quiet lines on the right, the same one in a row folded with a count; others' in the middle; their time shows on hover
 assert.match(await page.locator('#chat-log .chat-event.mine').first().textContent(),/^Snoozed it 3 times›\d\d:\d\d/);
 assert.ok((await page.locator('#chat-log .chat-event.mine').allTextContents()).some(t=>/^Chose Do it\d\d:\d\d$/.test(t)));
 // No event line starts with "You" (the side says who): every tap word, and any other line that would
 for(const t of await page.locator('#chat-log .chat-event').allTextContents())assert.doesNotMatch(t,/^You\s/);
 for(const text of ['Do it','Reopened','Snoozed','Unsnoozed','Marked done','Not needed','Try again','Snoozed in Telegram','You asked for a shorter draft'])
  assert.doesNotMatch(await page.evaluate(text=>chatEventText({kind:'event',mine:true,text}),text),/^You\s/,text);
 // Every event line, the owner's own too, is centered the same way; the hover time sits beside it without moving it
 {const ev=await page.evaluate(()=>[...document.querySelectorAll('#chat-log .chat-event')].map(e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect(),log=e.parentElement.getBoundingClientRect(),t=e.querySelector('.chat-time');
   return {align:s.textAlign+' '+s.alignSelf,off:Math.abs((r.left+r.right)/2-(log.left+log.right)/2),time:t?getComputedStyle(t).position:'absolute'}}));
  for(const e of ev)assert.ok(e.align==='center center'&&e.off<1&&e.time==='absolute',JSON.stringify(e))}
 await page.locator('#chat-log .chat-event.mine summary').click();
 assert.equal(await page.locator('#chat-log .chat-event.mine li').count(),3);
 const appSnoozes=page.locator('#chat-log .chat-event:not(.mine) details');
 assert.equal(await appSnoozes.count(),1);
 assert.match(await appSnoozes.locator('summary').textContent(),/^Snoozed 150 times›/);
 assert.equal(await appSnoozes.locator('li').first().isVisible(),false);
 await appSnoozes.locator('summary').click();
 const appHistory=await appSnoozes.locator('li').allTextContents();
 assert.equal(appHistory.length,150);
 for(const [n,app] of ['Google Tasks','Microsoft To Do','Todoist'].entries())
  assert.ok(appHistory[n].endsWith('Snoozed in '+app));
 await appSnoozes.locator('summary').click();
 assert.match(await page.locator('#chat-log .chat-event:not(.mine)').last().textContent(),/^Didn’t go out to Sam\d\d:\d\d$/);
 // The steps come before the reply they led to, folded into one quiet line
 const order=await page.locator('#chat-log>*').evaluateAll(ns=>ns.map(n=>n.classList.contains('chat-work')?'steps':n.matches('.chat-msg.machine')?'reply':n.matches('.chat-msg.you')?'you':''));
 assert.ok(order.indexOf('steps')>=0&&order.indexOf('steps')<order.indexOf('reply'));
 assert.equal(await page.locator('#chat-log .chat-steps summary').textContent(),'Checked 2 things');
 // Markdown (no HTML gets in), what the run learned under the reply's text, the owner's note on the right
 assert.equal(await page.locator('#chat-log .chat-msg.machine .bubble strong').first().textContent(),'draft');
 assert.equal(await page.locator('#chat-log .chat-msg.machine .bubble b').count(),0);
 assert.equal(await page.locator('#chat-log .chat-msg.machine .bubble li').count(),2);
 // The learning is the Machine's: said in its words right under the reply's text (before its files and choices) and
 // linked to What I've learned. At the reply's foot, a bare "Noted for next time" sat just above the owner's next
 // message and read as a label on it (an agent user took their instruction for a saved note).
 const learnedLine=page.locator('#chat-log .chat-noted',{hasText:'Saved to what I’ve learned'});
 assert.equal(await learnedLine.count(),1);
 assert.equal(await learnedLine.locator('a').getAttribute('href'),'#learning=learned');
 assert.equal(await learnedLine.evaluate(n=>n.previousElementSibling?.classList.contains('bubble')),true,'right under the reply\'s text');
 assert.equal(await page.locator('#chat-log',{hasText:'Noted for next time'}).count(),0);
 assert.match(await page.locator('#chat-log .chat-msg.you .bubble').first().textContent(),/^Make it shorter/);
 // Drafts inline after the reply that made them: the earlier one marked, the newest with what changed
 assert.equal(await page.locator('#chat-log .chat-draft').count(),2);
 assert.match(await page.locator('#chat-log .chat-draft').first().textContent(),/Reply to Sam.*Earlier draft/);
 assert.ok(await page.locator('#chat-log .chat-draft').last().evaluate(n=>n.classList.contains('current')));
 await page.locator('#chat-log .chat-draft button',{hasText:'Show what changed'}).click();
 assert.equal(await page.locator('#chat-log .chat-diff ins').textContent(),'Tuesday');
 assert.equal(await page.locator('#chat-log .chat-diff del').textContent(),'Monday');
 // The card's choices on the Machine's latest message, the accent only on the main one
 assert.equal(await page.locator('#chat-log .chat-options button.primary').count(),1);
 // A message to a coding agent says to whom; its answer leads with what it found, its files as chips
 assert.equal(await page.locator('#chat-log .chat-msg.you .chat-to').textContent(),'to Codex');
 // An agent's answer is plain text like any reply (never a raised card), its name small above it
 const agent=page.locator('#chat-log .chat-msg.machine',{hasText:'Both dates are free.'});
 assert.equal(await agent.locator('.chat-agent-name').textContent(),'Codex');
 assert.equal(await page.locator('#chat-log .chat-result',{hasText:'Both dates are free.'}).count(),0);
 // The open draft is the one raised result; the earlier one steps back
 assert.equal(await page.locator('#chat-log .chat-result.current').count(),1);
 assert.ok(await page.locator('#chat-log .chat-result.current .chat-draft.current').count());
 assert.deepEqual(await agent.locator('.chat-files .agent-file').allTextContents(),['summary.md','+3 more']);  // what it made, not its logs
 await agent.locator('[data-agent-files]').click();
 assert.deepEqual(await agent.locator('details.chat-allfiles[open] a.agent-file').allTextContents(),['build.log','summary.md','build.pid','a.json']);
 assert.equal(await agent.locator('.chat-files .chat-noted').textContent(),'Codex sent nothing');
 // A shortened answer has More, which shows the whole answer
 await agent.locator('.chat-more').click();
 await page.locator('#chat-log .chat-msg.machine',{hasText:'I wrote summary.md.'}).waitFor();
 assert.equal(await page.locator('#chat-log .chat-msg.machine',{hasText:'I wrote summary.md.'}).locator('.chat-more').textContent(),'Less');
 // No canned quick picks: this to-do has no asks of its own and ends on no offer, so there are none
 await page.locator('#chat-input').focus();
 assert.equal(await page.locator('#chat-picks [data-chat-say]').count(),0);
 await page.locator('#chat-input').blur();
 const reads=actions.filter(a=>a.action==='card_chat');
 assert.deepEqual(reads[0].args,{suggestion_id:'c1c1c1c1c1c1c1c1'});assert.equal(reads[0].csrf,'__CSRF__');
 // An opened step list stays open through a poll
 await page.locator('#chat-log .chat-steps summary').click();
 await page.waitForTimeout(1200);
 assert.ok(await page.locator('#chat-log .chat-steps').last().evaluate(d=>d.open));
 // The composer: one line, "Ask or change something", a send icon
 assert.equal(await page.locator('#chat-input').getAttribute('placeholder'),'Ask or change something');
 assert.equal(await page.locator('#chat-input').getAttribute('rows'),'1');
 // The placeholder is the field's own, so the caret, the placeholder and typed text start at the same x, with no overlay
 const field=await page.locator('#chat-input').evaluate(t=>{const c=getComputedStyle(t),p=getComputedStyle(t,'::placeholder'),r=t.getBoundingClientRect(),box=t.closest('.chat-box');
  return {indent:c.textIndent,phIndent:p.textIndent,phPad:p.paddingLeft,align:c.textAlign,overlays:[...box.children].filter(n=>n!==t&&!n.matches('.chat-tools,.chat-attach,input[type=file]')).length,mid:Math.abs((r.top+r.bottom)/2-(box.getBoundingClientRect().top+box.getBoundingClientRect().bottom)/2)<2,send:Math.abs(box.querySelector('[data-chat-send]').getBoundingClientRect().height-r.height)<1}});
 assert.deepEqual(field,{indent:'0px',phIndent:'0px',phPad:'0px',align:'left',overlays:0,mid:true,send:true});
 // A refresh while you type keeps the same field with its text and caret, and its focus
 await page.locator('#chat-input').fill('Half a thought');await page.locator('#chat-input').evaluate(t=>{window.__field=t;t.setSelectionRange(4,4)});
 await page.evaluate(async()=>{render();await refresh();paintChat()});await page.waitForTimeout(1200);
 assert.deepEqual(await page.evaluate(()=>{const t=document.querySelector('#chat-input');return {same:t===window.__field,focus:document.activeElement===t,value:t.value,caret:t.selectionStart,send:!document.querySelector('[data-chat-send]').disabled}}),
  {same:true,focus:true,value:'Half a thought',caret:4,send:true});
 assert.equal(await page.locator('#chat-log .chat-steps').last().evaluate(d=>d.open),true);
 await page.locator('#chat-input').fill('');await page.locator('#chat-input').blur();
 // A data refresh never moves the thread: scrolled to the middle with a "More" open, the item in view stays put and stays open
 {await page.setViewportSize({width:1280,height:560});await page.waitForTimeout(200);
  const before=await page.evaluate(()=>{const l=document.querySelector('#chat-log');l.scrollTop=Math.round((l.scrollHeight-l.clientHeight)/2);
   const top=l.getBoundingClientRect().top,n=[...l.children].findIndex(c=>c.getBoundingClientRect().bottom>top+1);
   return {max:l.scrollHeight-l.clientHeight,scroll:l.scrollTop,n,y:l.children[n].getBoundingClientRect().top,text:l.children[n].textContent.slice(0,40),open:[...l.querySelectorAll('.chat-more')].filter(b=>b.textContent==='Less').length}});
  assert.ok(before.max>100&&before.scroll>0,'the thread scrolls: '+JSON.stringify(before));assert.ok(before.open>=1,'a More is open');
  await page.evaluate(async()=>{render();await refresh();paintChat()});await page.waitForTimeout(1300);
  const after=await page.evaluate(n=>{const l=document.querySelector('#chat-log');return {y:l.children[n].getBoundingClientRect().top,text:l.children[n].textContent.slice(0,40),scroll:l.scrollTop,open:[...l.querySelectorAll('.chat-more')].filter(b=>b.textContent==='Less').length}},before.n);
  assert.ok(Math.abs(after.y-before.y)<1&&after.text===before.text&&after.open===before.open,'the thread kept its place: '+JSON.stringify({before,after}));
  await page.setViewportSize({width:1280,height:900})}
 // On a computer the page stays put: the thread and the sidebar over Help and Settings (the list has no box of its own) scroll on their
 // own, and a scroll past the end stays inside
 const box=await page.evaluate(()=>{const l=getComputedStyle(document.querySelector('#chat-log')),d=getComputedStyle(document.querySelector('.side-scroll')),c=getComputedStyle(document.querySelector('#side-cards'));
  return {page:document.documentElement.scrollHeight<=innerHeight+1,log:l.overflowY,logOver:l.overscrollBehaviorY,side:d.overflowY,sideOver:d.overscrollBehaviorY,list:c.overflowY}});
 assert.deepEqual(box,{page:true,log:'auto',logOver:'contain',side:'auto',sideOver:'contain',list:'visible'});
 await shot('desktop');
 // Send (Enter with a keyboard): the Change path, then the reply grows while the run goes (polled with the cursor)
 await page.locator('#chat-input').fill('Shorter please, and say Tuesday');
 await page.locator('#chat-input').press('Enter');
 await page.locator('#chat-log .chat-msg.chat-live .bubble',{hasText:'Tuesday works'}).waitFor({timeout:8000});
 const decide=actions.find(a=>a.action==='decide');
 assert.equal(decide.args.choice,'other');assert.equal(decide.args.feedback,'Shorter please, and say Tuesday');
 assert.match(decide.args.decision_id,/^chat-[0-9a-f-]{36}$/);assert.equal(decide.csrf,'__CSRF__');
 assert.equal(await page.locator('#chat-input').inputValue(),'');
 assert.ok(actions.some(a=>a.action==='card_chat'&&a.args.cursor),'polls with the cursor');
 // A pending task with no session yet: the card itself is the first message, with its choices
 await page.locator('.side-cards a',{hasText:'Renew the passport'}).click();
 await page.locator('h2.chat-title',{hasText:'Renew the passport'}).waitFor();
 await page.locator('#chat-log .chat-card').waitFor();
 assert.match(await page.locator('#chat-log .chat-card .bubble').textContent(),/It runs out in May/);
 assert.ok((await page.locator('#chat-log .chat-card .chat-options button').count())>=2);
 // A card that waits on a call ends with it in one line; its offer becomes a suggestion
 await page.locator('.side-cards a',{hasText:'Alex needs your call'}).click();
 await page.locator('h2.chat-title',{hasText:'Alex needs your call'}).waitFor();
 await page.locator('#chat-log .chat-card').waitFor();
 // The call it needs is the card's result: the raised card under its message
 assert.equal(await page.locator('#chat-log .chat-result.current .chat-q').textContent(),'Your call: the venue?');
 assert.doesNotMatch(await page.locator('#chat-log .chat-card .bubble').textContent(),/I can check/);
 // its offer is a tap, then the review's asks for it (chat_asks), never a canned line; a tap fills the box
 assert.deepEqual(await page.locator('#chat-picks [data-chat-say]').allTextContents(),['Check both and draft a reply for Alex','Offer Tuesday 10:00 instead','Ask Alex for the venue’s price list']);
 await page.locator('#chat-picks [data-chat-say]').nth(1).click();
 assert.equal(await page.locator('#chat-input').inputValue(),'Offer Tuesday 10:00 instead');
 // Another tap takes its place; words of the owner's own stay above it
 await page.locator('#chat-picks [data-chat-say]').nth(2).click();
 assert.equal(await page.locator('#chat-input').inputValue(),'Ask Alex for the venue’s price list');
 await page.locator('#chat-input').fill('Not before noon');await page.locator('#chat-picks [data-chat-say]').nth(1).click();
 assert.equal(await page.locator('#chat-input').inputValue(),'Not before noon\nOffer Tuesday 10:00 instead');
 await page.locator('#chat-input').fill('');
 // A draft result shows the draft: copy-only leads with Copy draft (and says why); the result file is a chip, never a bare title
 await page.locator('.side-cards a',{hasText:'60 mailboxes'}).click();await page.locator('#chat-log .chat-result.current').waitFor();
 await page.locator('#chat-log .chat-result.current',{hasText:'Each person who uses the CRM needs their own seat'}).waitFor();
 assert.equal(await page.locator('#chat-log .chat-result.current .chat-result-title').textContent(),'Internal answer for Andrea · Intercom note');
 // Only the draft shows, as a quote-free text: no heading, no raw ">", no sources section (that is behind Open)
 {const d=await page.locator('#chat-log .chat-result.current .chat-draft-text').innerText();assert.match(d,/^Each person who uses the CRM/);assert.doesNotMatch(d,/>|Verification|Pricing|Acme/)}
 assert.equal(await page.evaluate(()=>{const t=document.createElement('div');t.innerHTML=chatMarkdown('Before\n> quoted\nAfter');return t.querySelector('blockquote')?.textContent+'|'+t.textContent.includes('>')}),'quoted|false');
 assert.equal(await page.locator('#chat-log .chat-result.current .chat-why').count(),1);
 assert.equal(await page.locator('#chat-log .chat-result.current .chat-options button.primary').textContent(),'Copy draft');
 assert.equal(await page.locator('#chat-log .bubble',{hasText:/^\s*Draft and sources\s*$/}).count(),0);
 await page.locator('.side-cards a',{hasText:'Nudge Andrea'}).click();await page.locator('#chat-log .chat-draft.current').waitFor();
 assert.match(await page.locator('#chat-log .chat-draft.current').textContent(),/did you get a chance to try it\?/);
 assert.match(await page.locator('#chat-log .chat-draft.current .chat-draft-foot button.primary').textContent(),/send to Andrea/i);
 // The header: back, the title's text and ⋮ (its dots centered in its box) on one center line (tests/test_chat_header_center_dashboard.mjs measures it with the real font)
 {const m=await page.evaluate(()=>{const q=s=>document.querySelector(s),c=r=>r.top+r.height/2,g=document.createRange();g.selectNodeContents(q('.chat-title'));
  return {title:c(g.getBoundingClientRect()),back:c(q('.chat-back svg').getBoundingClientRect()),menu:c(q('.chat-menu>summary').getBoundingClientRect())}});
  assert.ok(Math.abs(m.title-m.back)<=1&&Math.abs(m.back-m.menu)<0.5,JSON.stringify(m))}
 // A snooze whose time passed is back before the service's wake-up reaches the page; the Browser pill shows only with a browser view
 assert.deepEqual(await page.evaluate(()=>{const st=wakeSnoozed({suggestions:[{status:'snoozed',snoozed_until:new Date(Date.now()-60000).toISOString(),resume_status:'prepared'},{status:'snoozed',snoozed_until:new Date(Date.now()+3600000).toISOString()}]});
  return st.suggestions.map(s=>s.status)}),['prepared','snoozed']);
 assert.deepEqual(await page.evaluate(()=>{const a=document.querySelector('#open-browser'),r=[];browserPill({browser_link:'https://machine.example/browser'});r.push(a.hidden,a.getAttribute('href'),a.target);browserPill({browser_link:'javascript:alert(1)'});r.push(a.hidden);browserPill(state);return r}),[false,'https://machine.example/browser','_blank',true]);
 // Emoji shortcodes render; unknown ones and times stay as typed
 assert.equal(await page.evaluate(()=>chatEmoji('Oki doki :face_with_hand_over_mouth: :tada: :not_a_code: 10:30:45')),'Oki doki 🤭 🎉 :not_a_code: 10:30:45');
 // Only the draft that went out says Sent; the canceled one before it, with the same text, says Not sent
 await page.locator('.side-cards a',{hasText:'Waiting on Andrea'}).click();await page.locator('#chat-log .chat-draft .went-tag').first().waitFor();
 assert.deepEqual(await page.locator('#chat-log .chat-draft .went-tag').allTextContents(),['Not sent','Sent']);
 assert.equal(await page.locator('#chat-log',{hasText:'#DM'}).count(),0);
 // Hand to Codex from the chat, behind Hand off… as on the card: a compact sheet in the message box's place, not in the thread; Cancel brings the box back
 await page.locator('.side-cards a',{hasText:'Reply to the venue'}).click();await page.locator('h2.chat-title',{hasText:'Reply to the venue'}).waitFor();
 await page.locator('#chat-menu summary').click();await page.locator('#chat-menu [data-mm-open]').click();await page.locator('#chat-menu [data-agent-hand="codex"]').click();
 const sheet=page.locator('.chat-compose .agent-sheet');await sheet.waitFor();
 assert.equal(await page.locator('#chat-log .agent-sheet,.chat-panel .agent-sheet').count(),0);
 assert.equal(await page.locator('.chat-compose .chat-box').isVisible(),false);
 assert.deepEqual(await sheet.locator('.agent-get').allTextContents(),['5 emails','messages.md']);
 assert.doesNotMatch(await sheet.innerText(),/https?:|card\/messages\.md|The job, as it will get it/);
 await shot('handoff-open');
 await sheet.locator('textarea.agent-note').fill('Ask for Tuesday only');await page.evaluate(()=>refresh());  // a refresh keeps what you typed
 assert.equal(await sheet.locator('textarea.agent-note').inputValue(),'Ask for Tuesday only');
 await sheet.locator('[data-agent-edit-cancel]').click();await sheet.waitFor({state:'detached'});
 assert.equal(await page.locator('.chat-compose .chat-box').isVisible(),true);
 assert.equal(actions.filter(a=>a.action==='agent_send').length,0);
 // A send from the chat says what it is doing: Sending… with the bar (no next step offered yet), then who it went to,
 // how and when, with Mark done as the next step; a failed one says so with Try again. Fake send only.
 await page.locator('.side-cards a',{hasText:'Reply to Robin'}).click();await page.locator('#chat-log .chat-draft.current').waitFor();
 await page.locator('#chat-log .chat-draft-foot [data-smart]').click();await page.locator('#send-dialog[open]').waitFor();
 await page.locator('#send-confirm').click();await page.locator('#chat-log .chat-sendstate',{hasText:'Sending…'}).waitFor();
 assert.equal(await page.locator('#chat-log .chat-draft .send-progress').count(),1);
 assert.equal(await page.locator('#chat-log .chat-options,#chat-log .chat-draft [data-smart]').count(),0,'no choices at all while it goes out');
 await shot('send-sending');
 const robin=cards.find(c=>c.id==='c9c9c9c9c9c9c9c9').next_actions[0],sentAt=new Date(Date.now()-1000).toISOString();
 robin.state={status:'sent',revision:'r9',message_id:'m-1',sent_at:sentAt};  // the queue sends it; the page sees it by itself within seconds
 await page.locator('#chat-log .chat-sendstate.ok').waitFor({timeout:5000});
 const hm=await page.evaluate(t=>chatHM(Date.parse(t)),sentAt);
 assert.equal(await page.locator('#chat-log .chat-sendstate.ok').textContent(),'Sent to Robin by email · '+hm);
 assert.equal(await page.locator('#chat-log .chat-options .primary').textContent(),'Mark done');
 assert.equal(await page.locator('#chat-log .chat-draft .send-progress').count(),0);
 await shot('send-sent');
 robin.state={status:'failed',revision:'r9',error:'Gmail refused the message.'};await page.evaluate(()=>refresh());
 await page.locator('#chat-log .chat-sendstate.failed').waitFor();
 assert.equal(await page.locator('#chat-log .chat-sendstate.failed').textContent(),'Didn’t go out. Gmail refused the message.');
 assert.equal(await page.locator('#chat-log .chat-draft-foot [data-smart]').textContent(),'Try again');
 await shot('send-failed');
 newTodo=true;robin.state={status:'queued',cancel_send:cancelKey};
 await page.evaluate(async()=>{chat.cursor=null;await chatPoll();await refresh()});
 const stop=page.locator('#chat-log [data-todo-send]').getByRole('button',{name:english('Cancel'),exact:true});
 await stop.waitFor();
 assert.equal(await stop.locator('../..').getByRole('status').textContent(),english('Waiting to send'));
 assert.equal(await stop.locator('..').getByRole('button').count(),1);
 await shot('todo-queued');await stop.click();
 const edit=page.locator('#chat-log .chat-sendstate').getByRole('button',{name:english('Edit'),exact:true});
 await edit.waitFor();await page.locator('#chat-log .chat-event',{hasText:english('Canceled')}).waitFor();
 assert.equal(await stop.count(),0);
 await shot('todo-canceled');await edit.click();
 await page.locator('#send-dialog[open]').waitFor();
 assert.equal(await page.locator('#send-rich-body').innerText(),'Hi Robin, Thursday works.');
 await page.locator('#send-dialog').evaluate(d=>d.close());newTodo=false;
 robinDraft.state={status:'queued',cancel_send:cancelKey};robinCard.next_actions.push(secondDraft);
 await page.evaluate(async()=>{chat.cursor=null;await chatPoll();await refresh()});
 const pending=address=>page.locator('#chat-log .chat-draft').filter({hasText:address}).getByRole('button',{name:english('Cancel'),exact:true});
 await pending('robin@example.com').waitFor();await pending('lee@example.com').click();
 await pending('lee@example.com').waitFor({state:'detached'});
 assert.deepEqual(actions.findLast(a=>a.action==='cancel_send').args,secondKey);
 await pending('robin@example.com').waitFor();robinCard.next_actions.pop();
 delete robin.state;await page.evaluate(()=>refresh());
 // The cards agree: Copy draft leads a copy-only draft (Mark done steps back, one line why); Send leads one with a send path
 const lead=await page.evaluate(()=>Object.fromEntries(['c6c6c6c6c6c6c6c6','c7c7c7c7c7c7c7c7'].map(id=>{const t=document.createElement('template');t.innerHTML=suggestionCard(state.suggestions.find(x=>x.id===id),'Ready');
  return [id,{primary:[...t.content.querySelectorAll('.actions .primary')].map(b=>b.textContent),why:!!t.content.querySelector('.copy-why'),copyLink:t.content.querySelectorAll('.foot-links [data-result="copy"]').length}]})));
 assert.deepEqual(lead.c6c6c6c6c6c6c6c6,{primary:['Copy draft'],why:true,copyLink:0});
 assert.match(lead.c7c7c7c7c7c7c7c7.primary.join('|'),/send to Andrea/i);assert.equal(lead.c7c7c7c7c7c7c7c7.why,false);
 // A snoozed task: the status line with Unsnooze as a text button; a message still goes (it brings the task back)
 await page.locator('.side-cards a',{hasText:'Pay the deposit'}).click();
 await page.locator('h2.chat-title',{hasText:'Pay the deposit'}).waitFor();
 assert.match(await page.locator('.chat-status').textContent(),/^Snoozed until .+·Unsnooze$/);
 assert.equal(await page.locator('.chat-status button.chat-inline[data-choice="accept"]').textContent(),'Unsnooze');
 assert.equal(await page.locator('#chat-log .chat-options').count(),0);
 assert.equal(await page.locator('#chat-input').count(),1);
 // A done task keeps the message box: a message reopens it first, then goes as a Change
 await page.locator('.side-cards a',{hasText:'Old finished task'}).click();
 await page.locator('h2.chat-title',{hasText:'Old finished task'}).waitFor();
 assert.match(await page.locator('.chat-status').textContent(),/^Done·Reopen$/);
 // Its Reopen is in the ⋯ too, never an empty box (every state: test_chat_menu_states_dashboard.mjs)
 assert.equal(await page.locator('.chat-menu-list [data-choice="reopen"]').count(),1);
 const before=actions.length;
 await page.locator('#chat-input').fill('One more thing');
 await page.locator('[data-chat-send]').click();
 await page.waitForTimeout(800);
 const sent=actions.slice(before).filter(a=>a.action==='decide').map(a=>a.args.choice);
 assert.deepEqual(sent,['reopen','other']);
 // Back leaves the chat and shows the card in its list
 await page.locator('.chat-back').click();
 await page.locator('#suggestions .chat-layout').waitFor({state:'detached'});
 if(!await page.locator('#finished-list').evaluate(d=>d.open))await page.locator('#finished-head').click();  // Done, folded, draws its rows as it opens
 assert.ok(await page.locator('#task-c3c3c3c3c3c3c3c3').count()===1);
 assert.ok(await page.locator('#page-head').isVisible(),'the overview and its title come back');
 // The "Asked" note (behind Details) opens the chat too
 await page.locator('#task-c1c1c1c1c1c1c1c1 .card-foot [data-details]').click();
 // (a tap right after a scroll is the one that stops a fling, never an open: scroll first, then tap)
 await page.locator('#task-c1c1c1c1c1c1c1c1 .saved-feedback').scrollIntoViewIfNeeded();await page.waitForTimeout(400);
 await page.locator('#task-c1c1c1c1c1c1c1c1 .saved-feedback').click();
 await page.locator('h2.chat-title',{hasText:'Reply to the venue'}).waitFor();
 await page.evaluate(()=>{location.hash=''});await page.locator('#suggestions .chat-layout').waitFor({state:'detached'});
 // A Change sent from the card stays on the card: the chat never opens by itself
 // A decision's Ask for changes, in sight on the card
 await page.locator('#task-c2c2c2c2c2c2c2c2 .actions>[data-choice="change"]:not([hidden])').click();
 await page.locator('#feedback-c2c2c2c2c2c2c2c2').fill('Use the new address');
 await page.locator('#task-c2c2c2c2c2c2c2c2 [data-choice="other"]').click();
 await page.locator('#feedback-c2c2c2c2c2c2c2c2').waitFor({state:'detached'});
 assert.equal(actions.filter(a=>a.action==='decide').at(-1).args.feedback,'Use the new address');
 assert.notEqual(new URL(page.url()).hash,'#chat=c2c2c2c2c2c2c2c2');assert.equal(await page.locator('#suggestions .chat-layout').count(),0);
 // The card's More menu: items on one line at menu density, the menu as wide as its longest one and inside a phone's screen
 for(const width of [1280,390]){await page.setViewportSize({width,height:800});await page.waitForTimeout(150);
  const more=page.locator('#task-c2c2c2c2c2c2c2c2 .more-actions');await more.locator('summary').click();
  const m=await more.evaluate(d=>{const menu=d.querySelector('.more-menu'),b=document.createElement('button');b.textContent='Hand to Claude Code';menu.append(b);
   const bs=[...menu.querySelectorAll('button')].map(x=>x.getBoundingClientRect()),r=menu.getBoundingClientRect(),out={left:r.left,right:r.right,vw:innerWidth,tall:Math.max(...bs.map(x=>x.height)),
    wraps:[...menu.querySelectorAll('button')].some(x=>x.scrollWidth>x.clientWidth+1||x.getClientRects().length>1||x.getBoundingClientRect().height>40)};b.remove();return out});
  if(process.env.SHOT_DIR&&width===390){await more.evaluate(d=>{const b=document.createElement('button');b.textContent='Hand to Claude Code';b.dataset.shot='1';d.querySelector('.more-menu').append(b)});await more.screenshot({path:process.env.SHOT_DIR+'/more-menu-390.png'}).catch(()=>{});await page.screenshot({path:process.env.SHOT_DIR+'/more-menu-390-page.png'});await more.evaluate(d=>d.querySelector('[data-shot]')?.remove())}
  // On a computer a small menu inside the screen; on a phone a bottom sheet across it, with taller rows to tap
  assert.ok(!m.wraps||width<600&&m.tall<=52,`menu items on one line (${width}: ${m.tall}px)`);assert.ok(m.tall<=(width<600?52:34),`menu density at ${width}: ${m.tall}px`);
  assert.ok(width<600?m.left===0&&m.right>=m.vw-16:m.left>=8&&m.right<=m.vw-8,`menu inside the screen at ${width}: ${m.left}–${m.right} of ${m.vw}`);
  await more.locator('summary').click()}
 await page.setViewportSize({width:1280,height:900});
 // On a phone: the page header steps aside, the app's drawer (the card list) opens from ⋯
 await page.setViewportSize({width:390,height:800});
 await page.evaluate(()=>{location.hash='#chat=c1c1c1c1c1c1c1c1'});
 await page.locator('h2.chat-title',{hasText:'Reply to the venue'}).waitFor();await page.waitForTimeout(1500);
 assert.ok(!(await page.locator('#app-side').isVisible()));
 assert.ok(!(await page.locator('.chat-side').evaluate(n=>n.getBoundingClientRect().right>0)));
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'nothing wider than the phone');
 await page.evaluate(()=>scrollTo(0,0));await shot('phone-top');
 // A long title stays on one line on a phone too, ending in an ellipsis before ⋯, with the full text on hover; the back
 // arrow and ⋯ are 44px boxes whose glyphs sit on the chat's gutters (the chevron's stroke over the text, the dots' edge
 // over the bubbles), all three on the title's cap-height center; a tap still renames
 {const long='A mutual NDA from the vendor is ready for review before the call on Thursday';
  await page.evaluate(t=>{const h=document.querySelector('.chat-title');h.firstChild.textContent=t;h.title=t;chatFades()},long);
  for(const width of [390,360]){await page.setViewportSize({width,height:800});await page.waitForTimeout(150);await page.evaluate(()=>chatFades());
   // the chat's redraw (a poll) swaps its header back to the card's own title: the long one goes in again right here
   const m=await page.evaluate(t=>{const q=s=>document.querySelector(s),R=n=>n.getBoundingClientRect(),c=r=>r.top+r.height/2,h=q('.chat-title');if(h.firstChild.textContent!==t){h.firstChild.textContent=t;h.title=t}chatFades();const L=parseFloat(getComputedStyle(h).lineHeight);
    return {lines:Math.round(R(h).height/L),fade:h.classList.contains('fade'),title:h.title,mid:c(R(h)),back:c(R(q('.chat-back'))),menu:c(R(q('.chat-menu>summary')))}},long);
   assert.equal(m.lines,1,'one line at '+width);assert.ok(m.fade,'fades out at the right edge at '+width);assert.equal(m.title,long);
   assert.ok(Math.abs(m.mid-m.back)<=2&&Math.abs(m.back-m.menu)<=1,'one row at '+width+': '+JSON.stringify(m))
   const g=await page.evaluate(()=>{const q=s=>document.querySelector(s),R=n=>n.getBoundingClientRect(),h=q('.chat-title'),cs=getComputedStyle(h),cv=document.createElement('canvas').getContext('2d');cv.font=cs.font;
    const f=cv.measureText('H'),probe=document.createElement('span');probe.style.cssText='display:inline-block;width:0;height:0';h.append(probe);  // its bottom is the baseline
    const base=R(probe).bottom,cap=base-f.actualBoundingBoxAscent/2;probe.remove();
    const box=R(q('.chat-back')),menu=R(q('.chat-menu>summary')),path=R(q('.chat-back path')),k=R(q('.chat-back svg')).width/24,pad=parseFloat(getComputedStyle(q('.chat-menu>summary')).paddingRight),dots=[{right:menu.right-pad,top:menu.top+menu.height/2-2,bottom:menu.top+menu.height/2+2}];  // ⋮'s middle dot: CSS, centered, its edge at the padding
    const range=document.createRange();range.selectNodeContents(h);
    return {box:[box.width,box.height,menu.width,menu.height],chev:path.left-k,text:R(q('.chat-log .chat-msg:not(.you)')).left,dots:Math.max(...dots.map(r=>r.right)),bubble:R(q('.chat-log .chat-msg.you')).right,
     cap:[path.top+path.height/2-cap,(dots[0].top+dots[0].bottom)/2-cap],ellipsis:cs.textOverflow,end:Math.min(range.getBoundingClientRect().right,R(h).right),menuLeft:menu.left}});
   assert.deepEqual(g.box,[44,44,44,44],'44px boxes at '+width);
   assert.ok(Math.abs(g.chev-g.text)<=0.5&&Math.abs(g.dots-g.bubble)<=0.5,'the glyphs on the gutters at '+width+': '+JSON.stringify(g));
   assert.ok(g.cap.every(d=>Math.abs(d)<=0.5),'on the title\'s cap center at '+width+': '+JSON.stringify(g.cap));
   assert.equal(g.ellipsis,'ellipsis');assert.ok(g.end<=g.menuLeft,'the title ends before ⋮ at '+width)}
  await page.setViewportSize({width:390,height:800});await page.locator('.chat-title').click();await page.locator('.rename-box textarea').waitFor();
  await page.keyboard.press('Escape');await page.locator('.rename-box').waitFor({state:'detached'})}
 await page.evaluate(()=>scrollTo(0,document.documentElement.scrollHeight));await shot('phone-bottom');
 // The last message clears the bottom, and nothing but the safe area is left under the message box
 const fit=await page.evaluate(()=>{const l=[...document.querySelectorAll('#chat-log>*')].at(-1).getBoundingClientRect().bottom,c=document.querySelector('.chat-compose').getBoundingClientRect();return {clear:l<=c.top,under:document.documentElement.scrollHeight-scrollY-c.bottom}});
 assert.ok(fit.clear,'the last message is not under the message box');
 assert.ok(fit.under<=1,'no space under the message box: '+fit.under);
 await page.locator('.chat-menu summary').click();
 await page.locator('.chat-menu-list [data-chat-drawer]').click();
 await page.waitForFunction(()=>document.documentElement.dataset.drawer==='open');  // All to-dos opens the app's drawer
 await page.locator('.side-cards a',{hasText:'Renew the passport'}).click();
 await page.locator('h2.chat-title',{hasText:'Renew the passport'}).waitFor();
 assert.ok(!(await page.evaluate(()=>document.documentElement.dataset.drawer)));
 // A cut-off or failed status answer is "offline": the quiet pill only, never a raw error; the next good one clears it
 for(const bad of [{status:200,body:'{"suggestions":[{"id',contentType:'application/json'},{status:502,body:'<html>Bad gateway</html>',contentType:'text/html'},{status:502,body:''},
  {status:503,body:'{"error":"The Machine is restarting…","restarting":true}',contentType:'application/json',headers:{'Retry-After':'5'},pill:/Restarting · retrying/}]){
  await page.route('**/api/status',r=>r.fulfill(bad));await page.evaluate(()=>refresh());
  // One failed call stays quiet (a phone's first call after reopening often fails); offline shows once a few failed
  // over several seconds (test_offline_resume_dashboard.mjs). A restart the Machine says is under way shows at once.
  // A good answer to one of the chat's own calls in between starts the count again, as it should: so until it shows.
  if(!bad.pill){assert.match(await page.locator('#updated').textContent(),/^Updated /);await page.evaluate(async()=>{for(let n=0;n<5&&!netOut;n++){netFailAt-=NET_GRACE;await refresh()}})}
  assert.equal(await page.locator('#notice').textContent(),'');assert.match(await page.locator('#updated').textContent(),bad.pill||/^Offline · updated \d\d:\d\d$/);
  if(bad.headers)assert.equal(await page.evaluate(()=>retryIn),5000);
  await page.unroute('**/api/status');await page.evaluate(()=>refresh())}
 await page.evaluate(()=>refresh());assert.match(await page.locator('#updated').textContent(),/Updated/);
 assert.deepEqual(errors,[]);
 await context.close();
}finally{await browser?.close();server.close()}
console.log('card chat dashboard ok');
