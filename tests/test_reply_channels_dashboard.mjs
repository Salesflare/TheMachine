import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Reply and Follow up open the reply window on every channel The Machine sends on (email, WhatsApp, LinkedIn,
// Telegram, Signal, Teams, Intercom, Slack), from an Inbox row and from the message viewer: the window's title is the
// conversation's (a chat's person or group with its channel's mark, as WhatsApp's; an email's subject, as Gmail's), a
// chat's conversation over its box, the box still in reach on a phone with its keyboard open, an email's thread read
// first with the compose under it once Reply is pressed (events-reply-context.js, events-reply-more.js). No footer: Draft
// it for me is a small sparkle, Send later in a menu on Send. A row the owner wrote last reads "You: ..." and offers Follow up. Answers come from the real handlers
// (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server, so nothing is ever sent.
// REPLY_CHANNELS_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
assert.deepEqual(new Set(rows.map(r=>r.channel)),new Set(['email','whatsapp','linkedin','telegram','signal','teams','intercom','slack']),'every channel');
assert.ok(rows.some(r=>r.mine)&&rows.some(r=>!r.mine),'both Reply and Follow up');
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.REPLY_CHANNELS_SHOTS;
let actions=[],posted=[],sends=[],refuse=false;
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);actions.push(b.action);
  // Send: what it was asked to keep, then held here, so nothing is ever confirmed or sent
  if(b.action==='message_reply_send'){sends.push(b.args);res.statusCode=400;res.end('{"error":"Held in this test"}');return}
  // the window only: Draft it for me and Send are never pressed here
  const a=b.action==='message_reply'&&!b.args?.draft&&!refuse&&data.reply[b.args?.event];
  if(!a){res.statusCode=400;res.end(JSON.stringify({error:refuse?'This message can’t be answered from here':'Not in this test'}));return}res.end(JSON.stringify(a));return}
 if(req.method==='POST'){posted.push(url.pathname)}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[860,900,'light'],[860,900,'dark']]:[[390,844,'dark'],[860,900,'light']];  // wider, the Inbox is side by side (test_inbox_split_dashboard.mjs)
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),ctx=win.locator('#send-ctx'),viewer=page.locator('#email-dialog');
  const shot=async name=>{if(shots){await page.waitForFunction(()=>!document.getAnimations().some(a=>a instanceof CSSTransition&&a.playState==='running'));await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})}};
  const shut=sel=>page.evaluate(s=>{const d=document.querySelector(s);if(d?.open)d.close()},sel);
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  const list=page.locator('#conversations .ib-item');
  await page.waitForFunction(n=>document.querySelectorAll('#conversations .ib-item').length===n,rows.length,{timeout:8000}).catch(async e=>{
   throw new Error(`${e.message}\n${errors.join('\n')}\n${(await page.locator('#conversations').innerHTML()).slice(0,1500)}`)});
  await shot('inbox');
  // a row the owner wrote last reads as theirs, with Follow up; every other row Reply
  for(const [i,r] of rows.entries()){const item=list.nth(i);
   assert.equal(await item.locator('.ib-what').innerText(),r.mine?`You: ${r.what}`:r.what,r.kind);
   assert.notEqual(await item.locator('.ib-who').innerText(),'Unknown sender',r.kind);
   assert.equal(await item.locator('[data-ib-reply]').innerText(),r.mine?'Follow up':'Reply',r.kind)}
  // the window and the conversation over its box, opened from where it was pressed
  const opened=async(r,where)=>{const mail=r.channel==='email',rep=data.reply[r.id];
   await win.locator(mail?'#send-ctx .mail-quote':'#send-ctx .convo-say').first().waitFor({state:'attached'});
   if(mail){await win.locator('#send-thread .reply-last').waitFor();
    // the thread first, as Gmail's: the newest open, the older ones folded, the compose closed till Reply
    const kept=await win.locator('#send-editor').isVisible();
    if(!kept){assert.ok(await page.evaluate(()=>{const d=document.querySelectorAll('#send-thread details.reply-near');return d.length>0&&[...d].every(x=>!x.open)}),`${r.kind}: the older ones folded`);
     await shot(`thread-${r.mine?'follow-up':'reply'}`);await win.locator('#send-thread [data-reply]').last().click()}
    await win.locator('.mail-more').waitFor()}
   else{await win.locator('#send-ctx .convo-say').first().waitFor();await win.locator('#send-title .reply-mark .via-ico').waitFor({state:'attached'})}
   assert.equal(await win.locator('#send-title').innerText(),mail?rep.subject.replace(/^(?:re|fwd?):\s*/i,''):rep.to,`${r.kind} from ${where}: the conversation's title`);
   if(mail)assert.match(await win.locator('#send-head').innerText(),new RegExp(rep.to.split(' <')[0]),r.kind);
   else assert.ok(await win.locator('.send-top').isHidden(),`${r.kind}: no To row, the title names them`);
   assert.ok(await win.locator('#send-act').isHidden(),`${r.kind}: no footer`);
   const ask=await win.locator('#send-draft').evaluate(e=>{const x=e.getBoundingClientRect();return {w:x.width,tools:!!e.closest('.mail-tools'),label:e.ariaLabel}});
   assert.ok(ask.w<=40&&ask.label==='Draft it for me'&&ask.tools===mail,`${r.kind}: Draft it for me a small sparkle ${mail?'in the toolbar':'by the box'}: ${JSON.stringify(ask)}`);
   const said=await ctx.textContent(),last=data.originals[`event=${r.id}`].originals[0];
   assert.ok(said.includes(String(last.body||'').split(':').at(-1).trim().slice(0,20)),`${r.kind}: the message answered is in the window`);
   const [c,b]=await page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-rich:not([hidden]) [contenteditable],#send-body-label:not([hidden])>#send-body')].map(e=>{const x=e.getBoundingClientRect();return {top:x.top,bottom:x.bottom,h:x.height}}));
   // a chat's box is under its thread, as a messaging app's; an email's page is typed in at its top, the thread folded under it
   if(r.channel==='email')assert.ok(b.h>=90&&b.top>=0&&b.top<height-90&&await ctx.isHidden(),`${r.kind}: the page in view, the quoted thread folded: ${JSON.stringify([c,b])}`);
   else assert.ok(c.bottom<=b.top&&b.h>=36&&b.bottom<=height&&c.h>=2*b.h,`${r.kind}: the box is under the conversation, in view: ${JSON.stringify([c,b])}`);
   // no label over it: its words in it, for a screen reader too; a chat's Send only once something is typed
   assert.ok(await page.evaluate(()=>!/Message/.test([document.querySelector('#send-body-label'),document.querySelector('#send-rich-label')].filter(e=>e.checkVisibility()).map(e=>e.innerText).join(''))),`${r.kind}: no Message label`);
   const hint=r.channel==='slack'?`Message ${data.reply[r.id].to}`:'Message';
   assert.ok(await page.evaluate(h=>{const p=document.querySelector('#send-rich:not([hidden]) #send-rich-body');return p?p.dataset.hint==='Compose email'&&p.classList.contains('reply-blank')&&getComputedStyle(p,'::before').content==='"Compose email"'&&p.getAttribute('aria-labelledby')==='send-rich-label'
    :document.querySelector('#send-body').placeholder===h&&document.querySelector('#send-body').getAttribute('aria-label')==='Message'},hint),`${r.kind}: its words in the box`);
   assert.ok(await win.locator('#send-confirm').isHidden(),'Send is the window\'s own');
   assert.equal(await win.locator('.reply-go').isVisible(),r.channel==='email',`${r.kind}: Send in the head for an email, beside a chat's field once typed in`)};
  await page.waitForFunction(()=>document.querySelector('#email-dialog').classList.contains('push-screen'));  // its part is in
  // a chat opens on its newest message just above Reply, however long it is; scrolled to the top, the older ones load
  const newest=async r=>{if(r.channel!=='email')assert.ok(await page.waitForFunction(()=>{const d=document.querySelector('#email-dialog'),main=[...d.querySelectorAll('.convo-main,.convo-from')].at(-1),thread=main?.closest('.convo')||d.querySelector('.convo'),said=[...thread.querySelectorAll('.convo-say')].at(-1).getBoundingClientRect(),bar=d.querySelector('.ed-actions').getBoundingClientRect();
    return said.bottom<=bar.top+1&&(said.bottom>bar.top-60||thread.getBoundingClientRect().top>=d.querySelector(".snooze-heading").getBoundingClientRect().bottom)},null,{timeout:3000}).then(()=>true,()=>false),`${r.kind}: the viewer opens on the newest`);};
  for(const r of rows){
   actions=[];await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   if(['whatsapp','email','slack'].includes(r.channel))await shot(`inbox-${r.channel}`);
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('#send-ctx'),null,{timeout:3000});  // it goes with the window
   // the same from the message viewer
   await list.nth(rows.indexOf(r)).locator('.ib-row').click();const b=viewer.locator('[data-reply]');await b.waitFor();
   assert.equal(await b.innerText(),r.mine?'Follow up':'Reply',r.kind);
   await newest(r);
   if(r.channel==='intercom')await shot('viewer-intercom');
   await b.click();await opened(r,'the viewer');
   if(r.channel==='slack')await shot('viewer-slack');
   await shut('#send-dialog');await shut('#email-dialog');
   assert.deepEqual(actions,['message_reply','message_reply'],`${r.kind}: only the window was asked for, twice`)}
  // a phone's keyboard takes half the screen: the box stays in reach under a shorter conversation
  if(width<=560){const r=rows.find(x=>x.channel==='whatsapp');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   await page.setViewportSize({width,height:430});await page.waitForFunction(()=>document.querySelector('#send-dialog').getBoundingClientRect().bottom<=430);
   const [c,b]=await page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-body')].map(e=>{const x=e.getBoundingClientRect();return {top:x.top,bottom:x.bottom,h:x.height}}));
   assert.ok(c.h>=60&&b.h>=36&&b.bottom<=430,`keyboard open: ${JSON.stringify([c,b])}`);await shot('keyboard-whatsapp');
   await shut('#send-dialog');await page.setViewportSize({width,height})}
  {const r=rows.find(x=>x.channel==='telegram');await page.setViewportSize({width,height:420});
   await list.nth(rows.indexOf(r)).locator('.ib-row').click();await viewer.locator('[data-reply]').waitFor();
   assert.ok(await viewer.evaluate(d=>d.scrollHeight>d.clientHeight+100),'long enough to scroll');await newest(r);await shot('viewer-newest');
   const n=await viewer.locator('.convo-say').count();
   if(await viewer.locator('.convo [data-convo-earlier]').count()){await viewer.evaluate(d=>{d.scrollTop=0});await page.waitForFunction(n=>document.querySelectorAll('#email-dialog .convo-say').length>n,n)}
   await shut('#email-dialog');await page.setViewportSize({width,height})}
  // a phone's message is a screen pushed over the list: the whole screen, in from the right, the back arrow at the top
  // left beside its title; Back (the phone's, the browser's) closes the top one only, the list where it was, a reply's
  // words kept
  if(width<=560){const r=rows.find(x=>x.channel==='whatsapp'),still=()=>page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   await page.waitForFunction(()=>document.querySelector('#email-dialog').classList.contains('push-screen'));
   await page.evaluate(()=>scrollTo(0,120));const at=await page.evaluate(()=>[scrollY,location.href,history.state?.layer]);
   await list.nth(rows.indexOf(r)).locator('.ib-row').click();await viewer.locator('[data-reply]').waitFor();
   assert.ok(await page.evaluate(()=>getComputedStyle(document.querySelector('#email-dialog')).transitionProperty.includes('translate')),'it slides');
   await still();const back=viewer.locator('.snooze-heading>button:last-child');
   assert.equal(await back.getAttribute('aria-label'),'Back');
   assert.ok(await page.evaluate(()=>{const d=document.querySelector('#email-dialog').getBoundingClientRect(),b=document.querySelector('#email-dialog .snooze-heading>button:last-child').getBoundingClientRect(),h=document.querySelector('#email-title').getBoundingClientRect();
    return d.left===0&&d.top===0&&d.width===innerWidth&&d.height===innerHeight&&b.right<=h.left&&b.left<40}),'the whole screen, Back left of the title');
   await shot('pushed-open');
   await viewer.locator('[data-reply]').click();await opened(r,'the viewer');await still();
   assert.equal(await win.locator('.snooze-heading>button:last-child').getAttribute('aria-label'),'Back');
   await win.locator('#send-body').fill('On my way');await win.locator('#send-body').dispatchEvent('input');
   await page.goBack();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
   assert.ok(await viewer.evaluate(d=>d.open),'Back closes the reply only');
   await viewer.locator('[data-reply]').click();
   await page.waitForFunction(()=>document.querySelector('#send-ctx')&&document.querySelector('#send-body').value==='On my way');  // kept
   await win.locator('#send-body').fill('');await win.locator('#send-body').dispatchEvent('input');
   await win.locator('.snooze-heading>button:last-child').click();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
   await page.goBack();await page.waitForFunction(()=>!document.querySelector('#email-dialog').open);await still();
   assert.deepEqual(await page.evaluate(()=>[scrollY,location.href,history.state?.layer]),at,'the list where it was, on the step it was on');await shot('pushed-closed');
   // without motion it's there at once
   await page.emulateMedia({reducedMotion:'reduce'});await list.nth(rows.indexOf(r)).locator('.ib-row').click();await viewer.locator('[data-reply]').waitFor();
   assert.equal(await viewer.evaluate(d=>getComputedStyle(d).translate),'none');await back.click();
   await page.waitForFunction(()=>!document.querySelector('#email-dialog').open);await page.emulateMedia({reducedMotion:null})}
  else assert.equal(await viewer.locator('.snooze-heading>button:last-child').getAttribute('aria-label'),'Close email','a computer keeps ×');
  // a long chat opens on its newest, and scrolling up reads older ones (as the viewer's Show earlier), what was in view
  // staying put; its box is a chat app's, a line that grows as it's typed in, the conversation taking the rest
  {const r=rows.find(x=>x.channel==='telegram');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   const atEnd=()=>ctx.evaluate(e=>e.scrollHeight-e.scrollTop-e.clientHeight<2);
   assert.ok(await atEnd(),'it opens on the newest');assert.ok(await ctx.evaluate(e=>e.scrollHeight>e.clientHeight),'more than fits: it scrolls');
   await shot('chat-long');
   // (a tall window reads older ones at once while nothing scrolls yet)
   const had=await ctx.locator('.convo-said',{hasText:/^Planning note 1$/}).count();
   await ctx.evaluate(e=>{e.scrollTop=0});await ctx.locator('.convo-said',{hasText:/^Planning note 1$/}).waitFor();
   if(!had)assert.ok(await ctx.evaluate(e=>e.scrollTop>40),'what was in view stays in view');
   assert.ok(data.originals[Object.keys(data.originals).find(q=>q.startsWith(`event=${r.id}&before=`))],'its older page came from the real handler');
   const size=()=>page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-body')].map(e=>e.getBoundingClientRect().height));
   const [c0,b0]=await size();assert.ok(b0<64&&c0>3*b0,`a chat's box is a line, the conversation has the rest: ${[c0,b0]}`);
   await win.locator('#send-body').fill(Array(40).fill('A line of the reply').join('\n'));
   const [,b1]=await size();assert.ok(b1>b0&&b1<=height*.4+1,`it grows, to 40% of the screen at most: ${[b0,b1]}`);
   await shut('#send-dialog')}
  // an email's window is a mail app's reply: From, To and Cc as chips (Reply all, as the message had a Cc), a page typed
  // in at its top with the signature under it, the thread quoted under that behind •••, newest first, each older one
  // inside the next, the page and the thread scrolling as one; Send in the head sends the recipients shown
  {const r=rows.find(x=>x.channel==='email');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   const chips=f=>win.locator(`[data-f="${f}"] .to-chip`).allInnerTexts().then(x=>x.map(y=>y.replace(/×$/,'').trim()));
   assert.deepEqual([await chips('to'),await chips('cc'),await win.locator('[data-all]').inputValue()],[['Mila Under'],['Theo Park'],'1'],'Reply all, its Cc open');
   assert.ok(await win.locator('.reply-sig').isVisible(),'the signature under the page');
   await shot('email-reply');
   await win.locator('[data-all]').selectOption('');assert.deepEqual(await chips('cc'),[],'Reply: no Cc');
   await win.locator('[data-all]').selectOption('1');assert.deepEqual(await chips('cc'),['Theo Park']);
   await win.locator('[data-more]').click();assert.ok(await win.locator('[data-f="bcc"]').isHidden(),'the chevron folds Cc and Bcc');
   await win.locator('[data-more]').click();
   await win.locator('[data-f="bcc"] [data-add]').fill('ops@acme.example');await page.keyboard.press('Enter');
   await win.locator('[data-f="cc"] [data-add]').fill('lee@north.example');await page.keyboard.press('Enter');
   await win.locator('[data-f="cc"] .to-chip',{hasText:'lee@north.example'}).locator('button').click();
   assert.deepEqual([await chips('cc'),await chips('bcc')],[['Theo Park'],['ops@acme.example']],'added and taken out');
   await win.locator('.mail-more').click();await ctx.waitFor();
   const wrote=await ctx.locator('.mail-wrote').allInnerTexts();
   assert.ok(wrote.length>=2&&wrote.every(x=>/^On .+ wrote:$/.test(x))&&/mila@north\.example/.test(wrote[1]),`quoted: ${wrote}`);
   assert.equal(await ctx.locator('.mail-quote .mail-quote').count(),wrote.length-1,'each older one inside the next');
   assert.ok(await page.evaluate(()=>{const d=document.querySelector('#send-dialog');return getComputedStyle(d).overflowY==='auto'&&d.contains(document.querySelector('#send-thread'))&&document.querySelector('#send-editor').contains(document.querySelector('#send-ctx'))}),'the thread, the page and its quote scroll as one');
   // Send later in a menu on Send, as Gmail's schedule send
   if(await page.evaluate(()=>SOURCE_KINDS.sends.email?.send_later)){await win.locator('.snooze-heading .reply-later').click();
    assert.deepEqual(await win.locator('.reply-menu [role=menuitem]').allInnerTexts(),['Send later']);await shot('email-send-menu');
    await page.keyboard.press('Escape');assert.ok(await win.locator('.reply-menu').isHidden()&&await win.evaluate(d=>d.open),'Escape closes the menu only')}
   await win.locator('#send-rich-body').click();await page.keyboard.type('Thanks');
   assert.ok(await win.locator('#send-rich-body').evaluate(e=>!e.classList.contains('reply-blank')),'its words go once it is typed in');
   await shot('email-quoted');
   sends=[];await win.locator('.snooze-heading .reply-go').click();await page.waitForFunction(()=>/Held in this test/.test(document.querySelector('#send-error').textContent));
   assert.deepEqual([sends[0].to,sends[0].cc,sends[0].bcc,/Thanks/.test(sends[0].body)],[['Mila Under <mila@north.example>'],['Theo Park <theo@north.example>'],['ops@acme.example'],true],'it sends to the chips shown');
   // closed unsent, it is kept: Reply there again brings it back
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('#send-dialog').classList.contains('reply-mail'));
   assert.ok(await page.evaluate(()=>document.querySelector('#send-rich-label').textContent==='Message'&&!document.querySelector('.reply-go,.mail-more,.reply-sig')),'undone as it closes');
   await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox again').catch(()=>{});
   await page.waitForFunction(()=>/Thanks/.test(document.querySelector('#send-rich-body').textContent));
   await shut('#send-dialog')}
  // a chat's Send shows once something is typed; Enter sends with a keyboard, Shift+Enter is a new line; kept per chat
  {const r=rows.find(x=>x.channel==='whatsapp');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   const box=win.locator('#send-body');await box.click();await page.keyboard.type('See you');
   assert.ok(await page.evaluate(()=>{const a=document.querySelector('#send-draft').getBoundingClientRect(),f=document.querySelector('#send-body').getBoundingClientRect();return a.right<=f.left+1&&a.bottom>=f.top}),'Draft it for me beside the box');
   assert.ok(await win.locator('.reply-go').isVisible(),'Send once typed in');assert.ok(await page.evaluate(()=>{const f=document.querySelector('#send-body').getBoundingClientRect(),g=document.querySelector('.reply-go').getBoundingClientRect(),e=document.querySelector('#send-editor').getBoundingClientRect(),a=document.querySelector('#send-draft').getBoundingClientRect(),m=document.querySelector('.reply-later')?.getBoundingClientRect().width||0;return f.width>e.width-g.width-a.width-m-40}),'the field takes the width between the sparkle and Send');await shot('chat-typed');
   await page.keyboard.press('Shift+Enter');await page.keyboard.type('at 8');assert.equal(await box.inputValue(),'See you\nat 8');
   sends=[];await page.keyboard.press('Enter');await page.waitForFunction(()=>/Held in this test/.test(document.querySelector('#send-error').textContent));
   assert.equal(sends[0].body,'See you\nat 8');
   await shut('#send-dialog');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();
   await page.waitForFunction(()=>document.querySelector('#send-body').value==='See you\nat 8');await shut('#send-dialog')}
  // when the window can't open, it says why in the window itself, over the viewer (a toast would sit behind it)
  {await list.nth(0).locator('.ib-row').click();const b=viewer.locator('[data-reply]');await b.waitFor();refuse=true;await b.click();
   await page.waitForFunction(()=>document.querySelector('#send-dialog').open&&/can’t be answered/.test(document.querySelector('#send-error').textContent));
   assert.ok(await win.locator('#send-editor').isHidden()&&await win.locator('#send-confirm').isHidden(),'nothing to write or send');
   assert.equal(await win.locator('#send-cancel').innerText(),'Close');
   assert.ok(await page.evaluate(()=>{const e=document.querySelector('#send-error').getBoundingClientRect();return document.elementFromPoint(e.left+4,e.top+4)?.id==='send-error'}),'it is on top, not behind the viewer');
   await shot('reply-error');refuse=false;await shut('#send-dialog');await shut('#email-dialog')}
  await context.close();
 }
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a window changes nothing');
 console.log('reply channels dashboard ok');
}finally{await browser?.close();server.close()}
