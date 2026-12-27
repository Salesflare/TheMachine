import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {checkAlign} from './align_audit.mjs';
import {inkAudit} from './ink_audit.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Every channel The Machine sends on (email, WhatsApp, LinkedIn, Telegram, Signal, Teams, Intercom, Slack) opens in the
// reply window from its Inbox row (no Reply button on the row: the row opens it, as WhatsApp's and Gmail's lists) and
// from anywhere a message opens (openEvent: a Graph timeline, Search): a chat as a chat app's, its head the person's
// initials or photo with the channel's mark, the name and the channel under it, ⋮ with Open in its app and Send later,
// its conversation over one pill (Draft it for me inside) and a round Send, there from the start and off till something
// is typed, the box in reach on a phone with its keyboard open; an email's thread read first, Reply under it (the
// viewer's Reply too), the compose under it once pressed (events-reply-chat.js, events-reply-context.js,
// events-reply-more.js). The first frame is the new screen: never the viewer's "X with Y", its Reply, a footer's Send now
// or a "Draft it for me" text button. A phone doesn't focus the box (no keyboard till it's tapped), a computer does.
// A row the owner wrote last reads "You: ...". Answers come from the real handlers
// (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server, so nothing is ever sent.
// Files: a paperclip only on a channel whose send path carries them (SOURCE_KINDS.sends files): a WhatsApp chat's (a
// camera too on a phone) inside its pill, an email's (and its camera on a phone) in its toolbar, each file a chip with ×
// over the box that Send takes; an email's Forward under its thread (events-reply-attach.js). ⋮ starts with
// Conversation info, the viewer's too.
// REPLY_CHANNELS_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url),PHOTO=readFileSync(new URL('../shots/wear-add-added.png',import.meta.url));
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
// links to the source's own app, for ⋮'s Open in
const OPEN={whatsapp:['https://web.whatsapp.com/','Open in WhatsApp ↗'],email:['https://mail.google.com/mail/u/?authuser=owner%40acme.example#all/m1','Open in Gmail ↗']};
for(const r of rows)if(OPEN[r.channel])data.originals[`event=${r.id}`].originals[0].url=OPEN[r.channel][0];
assert.deepEqual(new Set(rows.map(r=>r.channel)),new Set(['email','whatsapp','linkedin','telegram','signal','teams','intercom','slack']),'every channel');
assert.ok(rows.some(r=>r.mine)&&rows.some(r=>!r.mine),'both Reply and Follow up');
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.REPLY_CHANNELS_SHOTS;
let actions=[],posted=[],sends=[],uploads=[],removed=[],refuse=false,noReply=false,fwdGate=null,fwdFail=false,fwdClip=false,infoFail=false,sendGate=null;  // infoFail: Conversation info's load fails;  // fwd*: Forward's lookup held, failing, cut  // noReply: as a message that can't be answered
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(noReply?{...a,originals:a.originals.map(o=>({...o,reply:null}))}:a));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);actions.push(b.action);
  // Send: what it was asked to keep, then held here, so nothing is ever confirmed or sent
  if(b.action==='message_reply_send'){sends.push(b.args);await sendGate;res.statusCode=400;res.end('{"error":"Held in this test"}');return}
  // a file the window uploads (machine/chat_files.py), and taken back
  if(b.action==='chat_upload'){uploads.push(b.args);res.end(JSON.stringify({id:'cf_'+String(uploads.length).padStart(20,'0'),name:b.args.name,type:/\.png$/.test(b.args.name)?'image/png':'application/pdf',size:99}));return}
  if(b.action==='chat_file_remove'){removed.push(b.args);res.end('{"removed":true}');return}
  // Conversation info (message_info): one made-up person
  if(b.action==='message_info'&&infoFail){res.statusCode=500;res.end('{"error":"Held in this test"}');return}
  if(b.action==='message_info'){res.end(JSON.stringify({people:[{id:'p:robin',name:'Robin Vale',role:'Friend'}]}));return}
  if(b.action==='message_reply'&&b.args?.forward){await fwdGate;if(fwdFail){res.statusCode=400;res.end('{"error":"Couldn’t read the email"}');return}
   res.end(JSON.stringify({...data.reply[b.args.event],files:[{id:'p1',name:'Pilot plan.pdf',size:48213}],clipped:fwdClip,
    quote:{wrote:'---------- Forwarded message ---------',forward:['From: Sam Lee <sam@client.example>','Date: Tue, Dec 8, 2026 at 14:00','Subject: Booth quote'],text:'Sent it this morning.'}}));return}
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
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[860,900,'light'],[860,900,'dark']]:[[360,780,'light'],[390,844,'dark'],[860,900,'light']];  // wider, the Inbox is side by side (test_inbox_split_dashboard.mjs)
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),ctx=win.locator('#send-ctx'),viewer=page.locator('#email-dialog');
  const shot=async name=>{if(shots){await page.waitForFunction(()=>!document.getAnimations().some(a=>a instanceof CSSTransition&&a.playState==='running'));await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})}};
  const shut=sel=>page.evaluate(s=>{const d=document.querySelector(s);if(d?.open)d.close()},sel);
  // a send, held by the test server: its own answer, not the words still shown from the one before
  const held=async go=>{const r=page.waitForResponse(q=>q.request().postData()?.includes('"message_reply_send"')),button=win.locator('.reply-go');let release;
   sendGate=new Promise(resolve=>{release=resolve});
   try{await go();assert.equal(await button.getAttribute('aria-label'),'Sending…');assert.ok(await button.isDisabled());
    assert.equal(await button.evaluate(b=>getComputedStyle(b,'::after').content),'"Sending…"');
    await page.evaluate(()=>sendGo());await shot('sending');
   }finally{release();sendGate=null}
   await r;await page.waitForFunction(()=>/Held in this test/.test(document.querySelector('#send-error').textContent));
   await settled(()=>button.getAttribute('aria-label'),'Send','the answer is in');assert.ok(await button.isEnabled())};  // the words above can still be the last send's
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  const list=page.locator('#conversations .ib-item');
  await page.waitForFunction(n=>document.querySelectorAll('#conversations .ib-item').length===n,rows.length,{timeout:8000}).catch(async e=>{
   throw new Error(`${e.message}\n${errors.join('\n')}\n${(await page.locator('#conversations').innerHTML()).slice(0,1500)}`)});
  await shot('inbox');
  // a row the owner wrote last reads as theirs; no Reply button on a row: the row opens it, its second line the full width
  for(const [i,r] of rows.entries()){const item=list.nth(i);
   assert.equal(await item.locator('.ib-what').innerText(),r.mine?`You: ${r.what}`:r.what,r.kind);
   assert.notEqual(await item.locator('.ib-who').innerText(),'Unknown sender',r.kind);
   assert.deepEqual(await item.locator('button').evaluateAll(b=>b.map(x=>x.dataset.ibAct||x.className)),['ib-row','snooze','done'],r.kind);
   assert.ok(await item.evaluate(x=>!x.querySelector('.ib-out')||x.querySelector('.ib-out>span').getBoundingClientRect().right>=x.querySelector('.ib-out').getBoundingClientRect().right-1),`${r.kind}: the line has the width`)}
  // the window and the conversation over its box, opened from where it was pressed
  const opened=async(r,where)=>{const mail=r.channel==='email',rep=data.reply[r.id];
   await win.locator(mail?'#send-ctx .mail-quote':'#send-ctx .convo-say').first().waitFor({state:'attached'});
   if(mail){await win.locator('#send-thread .reply-last').waitFor();
    // the thread first, as Gmail's: the newest open, the older ones folded, the compose closed till Reply
    const kept=await win.locator('#send-editor').isVisible();
    if(!kept){assert.ok(await page.evaluate(()=>{const d=document.querySelectorAll('#send-thread details.reply-near');return d.length>0&&[...d].every(x=>!x.open)}),`${r.kind}: the older ones folded`);
     await shot(`thread-${r.mine?'follow-up':'reply'}`);await win.locator('#send-thread [data-reply]').last().click()}
    await win.locator('.mail-more').waitFor()}
   else{await win.locator('#send-ctx .convo-say').first().waitFor();
    // a chat app's head: initials (or a photo) with the channel's mark on it, the name, the channel under it
    assert.ok(await win.locator('#send-title .reply-av .person-pic').isVisible()&&await win.locator('#send-title .reply-badge .via-ico').count(),`${r.kind}: its avatar and mark`);
    // a group's or channel's says which it is, as its info's top does ("Slack channel", "WhatsApp group")
    const k=await page.evaluate(k=>SOURCE_KINDS.sends[k].name,rep.kind);
    assert.equal(await win.locator('#send-title .reply-sub').innerText(),rep.group?`${k} ${rep.kind==='slack'?'channel':'group'}`:k,r.kind)}
   // an email's head as a chat's: initials (or a photo) with the mail mark, the subject, Email and who it's with under it
   // (Gmail's compose hides the head behind its own bar, so an email's head is read, not looked at)
   if(mail)assert.ok(await win.locator('#send-title .reply-av .person-pic').count()&&/^Email · \S/.test(await win.locator('#send-title .reply-sub').textContent()),`${r.kind}: its avatar and Email line`);
   // an email's head names who it's with as a chat's does; its subject is the thread's title under it (Gmail's)
   assert.equal((await win.locator('#send-title .reply-name').textContent()).trim(),mail?rep.group?.join(', ')||rep.to.split(' <')[0]:rep.to,`${r.kind} from ${where}: the conversation's title`);
   if(mail)assert.equal(await win.locator('#send-thread .mg-subject').textContent(),rep.subject.replace(/^(?:re|fwd?):\s*/i,''),`${r.kind}: the subject over the thread`);
   if(mail)assert.match(await win.locator('#send-head').innerText(),new RegExp(rep.to.split(' <')[0]),r.kind);
   else assert.ok(await win.locator('.send-top').isHidden(),`${r.kind}: no To row, the title names them`);
   // a paperclip only where its send path carries files (Slack, Telegram, Signal, Teams, LinkedIn: none)
   assert.equal(await win.locator('.reply-clip:not(.reply-cam)').count(),await page.evaluate(k=>SOURCE_KINDS.sends[k].files?1:0,rep.kind),`${r.kind}: a paperclip where files go`);
   assert.ok(await win.locator('#send-act').isHidden(),`${r.kind}: no footer`);
   const ask=await win.locator('#send-draft').evaluate(e=>{const x=e.getBoundingClientRect();return {w:x.width,tools:!!e.closest('.mail-tools'),label:e.ariaLabel}});
   assert.ok(ask.w<=41&&ask.label==='Draft it for me'&&ask.tools===mail,`${r.kind}: Draft it for me a small sparkle ${mail?'in the toolbar':'in the pill'}: ${JSON.stringify(ask)}`);
   if(!mail)assert.equal(await page.evaluate(()=>{const p=document.querySelector('.reply-pill'),a=document.querySelector('#send-draft').getBoundingClientRect(),f=document.querySelector('#send-body').getBoundingClientRect(),g=document.querySelector('.reply-go').getBoundingClientRect(),P=p.getBoundingClientRect();
    const m=x=>Math.round((x.top+x.bottom)/2);return p.contains(document.querySelector('#send-draft'))&&p.contains(document.querySelector('#send-body'))&&!p.contains(document.querySelector('.reply-go'))&&g.left>=P.right&&Math.abs(m(a)-m(f))<=2&&Math.abs(m(g)-m(P))<=2||JSON.stringify([P,a,f,g].map(x=>[x.left,x.right,x.top,x.bottom].map(Math.round)))}),true,`${r.kind}: one pill, the sparkle in it, Send round outside, on one line`);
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
   assert.ok(await win.locator('.reply-go').isVisible(),`${r.kind}: Send at the bottom left for an email, beside a chat's pill from the start`);
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));  // (a phone's slides in)
   assert.deepEqual(await page.evaluate(()=>{const d=document.querySelector('#send-dialog'),D=d.getBoundingClientRect(),out=[...d.querySelectorAll('.snooze-heading *,.reply-go,.reply-pill,.convo-say,.convo-t,#send-thread .reply-acts button')].filter(e=>e.checkVisibility()&&e.getBoundingClientRect().right>Math.min(D.right,innerWidth)+1).map(e=>e.className||e.tagName);
    return [d.scrollWidth<=d.clientWidth+1,document.documentElement.scrollWidth<=innerWidth,out]}),[true,true,[]],`${r.kind}: nothing wider than the screen at ${width}`);
   if(!mail&&!await win.locator('#send-body').inputValue())assert.ok(await win.locator('.reply-go').isDisabled(),`${r.kind}: Send off till something is typed`);
   // ⋮: Conversation info, Open in its app (no longer a line in the thread), and Send later only once there's something
   // to send
   const items=()=>page.evaluate(()=>[...document.querySelectorAll('.reply-menu [role=menuitem]')].filter(x=>!x.hidden).map(x=>[x.textContent.trim(),x.getAttribute('href')]));
   const later=await page.evaluate(k=>!!SOURCE_KINDS.sends[k]?.send_later,rep.kind),open=OPEN[r.channel]?[[OPEN[r.channel][1],OPEN[r.channel][0]]]:[];
   const typed=await page.evaluate(()=>!!(document.querySelector('#send-body:not([hidden])')?.value.trim()||document.querySelector('#send-rich:not([hidden]) #send-rich-body')?.textContent.trim()));
   // (an email being written adds Discard draft, as Gmail's compose ⋮ does)
   // and last, in the Inbox, its Move to Work or Personal (inbox-move.js), which loads as it opens
   const move=r.area&&where==='the Inbox'?[[r.area==='work'?'Move to Personal':'Move to Work',null]]:[];if(move.length)await page.locator('.reply-menu [data-ib-move]').waitFor({state:'attached'});
   assert.deepEqual(await items(),[['Conversation info',null],...open,...later&&typed?[['Send later',null]]:[],...mail?[['Discard draft',null]]:[],...move],`${r.kind}: ⋮ holds Conversation info, Open in, Send later only with something to send`);
   assert.ok(await win.locator('.reply-kebab').isVisible(),`${r.kind}: ⋮ always, with Conversation info`);
   if(later&&!typed){await page.evaluate(m=>{const b=document.querySelector(m?'#send-rich-body':'#send-body');if(m)b.textContent='See you then';else b.value='See you then';b.dispatchEvent(new Event('input',{bubbles:true}))},mail);
    assert.deepEqual(await items(),[['Conversation info',null],...open,['Send later',null],...mail?[['Discard draft',null]]:[],...move],`${r.kind}: Send later once something is typed`);
    // ⋮'s menu right under it, their right edges in line (a computer's window, the Inbox's pane, a phone's screen)
    await win.locator('.reply-kebab').click();await win.locator('.reply-menu[role=menu]').waitFor();
    const [k,m]=await page.evaluate(()=>['.reply-kebab','.reply-menu[role=menu]'].map(s=>{const x=document.querySelector(s).getBoundingClientRect();return {right:x.right,top:x.top,bottom:x.bottom}}));
    assert.ok(Math.abs(k.right-m.right)<=1&&m.top>=k.bottom&&m.top<=k.bottom+10,`${r.kind}: the menu under ⋮ at ${width} ${JSON.stringify([k,m])}`);
    await page.keyboard.press('Escape');
    await page.evaluate(m=>{const b=document.querySelector(m?'#send-rich-body':'#send-body');if(m)b.textContent='';else b.value='';b.dispatchEvent(new Event('input',{bubbles:true}));b.focus()},mail)}  // back where it was
   // its Open in with the app's own mark, as the link it stands for has (openItem)
   if(OPEN[r.channel])assert.equal(await page.evaluate(()=>document.querySelector('.reply-menu [role=menuitem] .via-ico')?.className),
    {whatsapp:'via-ico via-whatsapp',email:'via-ico via-gmail'}[r.channel],`${r.kind}: Open in carries its app's mark`);
   assert.equal(await win.locator('.reply-kebab').count(),1,r.kind);
   assert.ok(await page.evaluate(()=>![...document.querySelectorAll('#send-ctx .convo-source,#send-ctx .email-open')].some(e=>e.checkVisibility())),`${r.kind}: no Open in in the thread`)};
  // the first frame after it opens is the new screen: never the viewer's "X with Y" title, its Reply, a footer's Send now
  // or a "Draft it for me" text button (a frame sampler from before the tap till the window is whole)
  const firstFrames=async(open,r,viewerOk)=>{await page.evaluate(ok=>{window.__frames=[];const seen=e=>!!e?.checkVisibility?.(),look=()=>{const v=document.querySelector('#email-dialog'),w=document.querySelector('#send-dialog'),bad=[];
    if(!ok&&v.open)bad.push('the viewer: '+document.querySelector('#email-title').textContent);
    if(!ok&&v.open&&[...v.querySelectorAll('[data-reply]')].some(seen))bad.push('the viewer\'s Reply');
    if(w.open){if(seen(document.querySelector('#send-confirm')))bad.push('Send now');if([...w.querySelectorAll('button')].some(b=>seen(b)&&b.textContent.trim()==='Draft it for me'))bad.push('a Draft it for me text button');
     if(!w.querySelector('#send-ctx'))bad.push('the window without its conversation')}
    window.__frames.push(bad.join(', '));if(!(w.open&&w.querySelector('#send-ctx')))requestAnimationFrame(look)};requestAnimationFrame(look)},!!viewerOk);
   await open();await win.locator('#send-ctx').waitFor({state:'attached'});
   const bad=(await page.evaluate(()=>window.__frames)).filter(Boolean);assert.deepEqual(bad,[],`${r.kind}: the first frames`)};
  await page.waitForFunction(()=>document.querySelector('#email-dialog').classList.contains('push-screen'));  // its part is in
  for(const r of rows){const mail=r.channel==='email';
   actions=[];await firstFrames(()=>list.nth(rows.indexOf(r)).locator('.ib-row').click(),r);if(shots&&r.channel==='whatsapp')await page.screenshot({path:`${shots}/first-frame-${width}x${height}-${scheme}.png`});  // as it opens, no waiting (on a phone, sliding in)
   await opened(r,'the Inbox');
   // a computer's box is ready to type in (a phone's waits for a tap: test_reply_focus below)
   if(!mail)assert.ok(await page.waitForFunction(()=>document.activeElement?.id==='send-body',null,{timeout:3000}).then(()=>true,()=>false),
    `${r.kind}: a computer focuses the box (${await page.evaluate(()=>document.activeElement?.id||document.activeElement?.tagName)} has it)`);
   if(['whatsapp','email','slack'].includes(r.channel))await shot(`inbox-${r.channel}`);
   if(OPEN[r.channel]){await win.locator('.reply-kebab').click();await win.locator('.reply-menu[role=menu]').waitFor();await shot(`menu-${r.channel}`);await page.keyboard.press('Escape');
    assert.ok(await win.locator('.reply-menu[role=menu]').isHidden()&&await win.evaluate(d=>d.open),'Escape closes the menu only')}
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('#send-ctx'),null,{timeout:3000});  // it goes with the window
   // the same from anywhere a message opens (a Graph timeline's "X with Y", Search): a chat as its chat, an email as
   // its thread with Reply under it, never the viewer first
   await firstFrames(()=>page.evaluate(id=>openEvent(String(id),'Robin with Owner'),r.id),r);assert.ok(!await viewer.evaluate(d=>d.open),`${r.kind}: no viewer`);
   await opened(r,'anywhere');
   const checkSend=['linkedin','slack'].includes(r.channel);
   if(checkSend){await win.locator('#send-body').fill('Checking the reply');sends=[];
    await held(()=>win.locator('.reply-go').click());assert.equal(sends.length,1);
    await win.locator('#send-body').fill('')}
   await shut('#send-dialog');await shut('#email-dialog');
   assert.deepEqual(actions,['message_reply','message_reply',...(checkSend?['message_reply_send']:[])],`${r.kind}: no extra save or send`)}
  // the first frame without the slide in: the whole screen as it opens
  if(shots&&width<=560){const r=rows.find(x=>x.channel==='whatsapp');await page.emulateMedia({reducedMotion:'reduce'});
   await firstFrames(()=>list.nth(rows.indexOf(r)).locator('.ib-row').click(),r);await page.screenshot({path:`${shots}/first-frame-still-${width}x${height}-${scheme}.png`});
   await shut('#send-dialog');await page.emulateMedia({reducedMotion:null})}
  // a phone's keyboard takes half the screen: the box stays in reach under a shorter conversation
  if(width<=560){const r=rows.find(x=>x.channel==='whatsapp');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   await page.setViewportSize({width,height:430});await page.waitForFunction(()=>document.querySelector('#send-dialog').getBoundingClientRect().bottom<=430);
   const [c,b]=await page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-body')].map(e=>{const x=e.getBoundingClientRect();return {top:x.top,bottom:x.bottom,h:x.height}}));
   assert.ok(c.h>=60&&b.h>=36&&b.bottom<=430,`keyboard open: ${JSON.stringify([c,b])}`);await shot('keyboard-whatsapp');
   await shut('#send-dialog');await page.setViewportSize({width,height})}
  // a phone's chat is a screen pushed over the list: the whole screen, in from the right, the back arrow at the top left
  // beside its head; Back (the phone's, the browser's) closes it, the list where it was, its words kept
  if(width<=560){const r=rows.find(x=>x.channel==='whatsapp'),still=()=>page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   // the Inbox's views a hair too long for their line here, so one more goes behind the pill; with the scrollbar a dialog
   // hides it would fit again: opening and closing a chat must not refit it, which redrew the row and once moved the list
   const fold=await page.evaluate(()=>{ib.fold=0;ibBar();const was=ib.fold,row=document.querySelector('#ib-bar').firstChild,chip=row.firstChild,style=document.createElement('style');
    const used=row.lastElementChild.getBoundingClientRect().right-row.getBoundingClientRect().left;
    style.textContent=`#ib-bar:not(#_) .scope-filter>button:first-child{width:${chip.offsetWidth+row.clientWidth-used+7}px}`;document.head.append(style);ib.fold=0;ibBar();return [was,ib.fold]});
   assert.ok(fold[1]>fold[0],`the view row folds: ${fold}`);
   await page.evaluate(()=>scrollTo(0,120));const at=await page.evaluate(()=>[scrollY,location.href,history.state?.layer]);
   await list.nth(rows.indexOf(r)).locator('.ib-row').click();await opened(r,'the Inbox');
   assert.ok(await page.evaluate(()=>getComputedStyle(document.querySelector('#send-dialog')).transitionProperty.includes('translate')),'it slides');
   await still();const back=win.locator('.snooze-heading>button:last-child');
   assert.equal(await back.getAttribute('aria-label'),'Back');
   assert.ok(await page.evaluate(()=>{const d=document.querySelector('#send-dialog').getBoundingClientRect(),b=document.querySelector('#send-dialog .snooze-heading>button:last-child').getBoundingClientRect(),h=document.querySelector('#send-title').getBoundingClientRect();
    return d.left===0&&d.top===0&&d.width===innerWidth&&d.height===innerHeight&&b.right<=h.left&&b.left<40}),'the whole screen, Back left of the head');
   await shot('pushed-open');
   await win.locator('#send-body').fill('On my way');await win.locator('#send-body').dispatchEvent('input');await shot('typed-whatsapp');
   await page.goBack();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);await still();
   assert.deepEqual(await page.evaluate(()=>[scrollY,location.href,history.state?.layer]),at,'the list where it was, on the step it was on');await shot('pushed-closed');
   assert.equal(await page.evaluate(()=>ib.fold),fold[1],'the view row stays folded');
   await list.nth(rows.indexOf(r)).locator('.ib-row').click();
   await page.waitForFunction(()=>document.querySelector('#send-ctx')&&document.querySelector('#send-body').value==='On my way');  // kept
   await win.locator('#send-body').fill('');await win.locator('#send-body').dispatchEvent('input');
   await back.click();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
   // without motion it's there at once
   await page.emulateMedia({reducedMotion:'reduce'});await list.nth(rows.indexOf(r)).locator('.ib-row').click();await win.locator('#send-ctx').waitFor({state:'attached'});
   assert.equal(await win.evaluate(d=>getComputedStyle(d).translate),'none');await back.click();
   await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);await page.emulateMedia({reducedMotion:null})}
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
  // an email's window is a mail app's reply: From, To and Cc as chips (Reply all, pressed under the thread), a page typed
  // in at its top with the signature under it, the thread quoted under that behind •••, newest first, each older one
  // inside the next, the page and the thread scrolling as one; Send sends the recipients shown
  {const r=rows.find(x=>x.channel==='email');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   // a computer's opens as a card under the thread (tests/test_email_inline_reply_dashboard.mjs): popped out here
   if(await win.locator('.mg-card').isVisible()){await win.locator('.mg-mode').first().click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Pop out'}).click()}
   const chips=f=>win.locator(`[data-f="${f}"] .to-chip`).allInnerTexts().then(x=>x.map(y=>y.replace(/×$/,'').trim()));
   // the reply mode an icon at To's start (Reply, Reply all, Forward), never a select
   assert.deepEqual([await chips('to'),await chips('cc'),await win.locator('[data-all]').count()],[['Mila Under'],['Theo Park'],0],'Reply all, its Cc shown');
   assert.ok(await win.locator('.reply-sig').isVisible(),'the signature under the page');
   await shot('email-reply');
   const mode=async m=>{await win.locator('[data-f="to"] .mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:new RegExp(`^${m}$`)}).click()};
   await mode('Reply');assert.deepEqual(await chips('cc'),[],'Reply: no Cc');
   await mode('Reply all');assert.deepEqual(await chips('cc'),['Theo Park']);
   assert.ok(await win.locator('[data-f="bcc"]').isHidden(),'Bcc behind the chevron');
   await win.locator('[data-more]').click();
   await win.locator('[data-f="bcc"] [data-add]').fill('ops@acme.example');await page.keyboard.press('Enter');
   await win.locator('[data-f="cc"] [data-add]').fill('lee@north.example');await page.keyboard.press('Enter');
   await win.locator('[data-f="cc"] .to-chip',{hasText:'lee@north.example'}).locator('[data-rm]').click();
   assert.deepEqual([await chips('cc'),await chips('bcc')],[['Theo Park'],['ops@acme.example']],'added and taken out');
   await win.locator('.mail-more').click();await ctx.waitFor();
   const wrote=await ctx.locator('.mail-wrote').allInnerTexts();
   assert.ok(wrote.length>=2&&wrote.every(x=>/^On .+ wrote:$/.test(x))&&/mila@north\.example/.test(wrote[1]),`quoted: ${wrote}`);
   assert.equal(await ctx.locator('.mail-quote .mail-quote').count(),wrote.length-1,'each older one inside the next');
   assert.ok(await page.evaluate(()=>{const d=document.querySelector('#send-dialog');return getComputedStyle(d).overflowY==='auto'&&d.contains(document.querySelector('#send-thread'))&&document.querySelector('#send-editor').contains(document.querySelector('#send-ctx'))}),'the thread, the page and its quote scroll as one');
   // ⋮ at the top right: Conversation info, Open in Gmail, Send later once there's something to send, and Discard draft
   // (the Inbox's Move to Work or Personal is checked above)
   const visible=()=>page.evaluate(()=>[...document.querySelectorAll('.reply-menu [role=menuitem]')].filter(x=>!x.hidden&&!x.dataset.ibMove).map(x=>x.textContent.trim()));
   await win.locator('.reply-kebab').click();assert.deepEqual(await visible(),['Conversation info','Open in Gmail ↗','Discard draft'],'nothing written: no Send later');await page.keyboard.press('Escape');
   await win.locator('#send-rich-body').click();await page.keyboard.type('Thanks');
   assert.ok(await win.locator('#send-rich-body').evaluate(e=>!e.classList.contains('reply-blank')),'its words go once it is typed in');
   if(await page.evaluate(()=>SOURCE_KINDS.sends.email?.send_later)){await win.locator('.reply-kebab').click();
    assert.deepEqual(await visible(),['Conversation info','Open in Gmail ↗','Send later','Discard draft']);await shot('email-send-menu');
    await page.keyboard.press('Escape');assert.ok(await win.locator('.reply-menu[role=menu]').isHidden()&&await win.evaluate(d=>d.open),'Escape closes the menu only')}
   await shot('email-quoted');
   sends=[];await held(()=>win.locator('.mg-tools .mg-send').click());
   assert.deepEqual([sends[0].to,sends[0].cc,sends[0].bcc,/Thanks/.test(sends[0].body)],[['Mila Under <mila@north.example>'],['Theo Park <theo@north.example>'],['ops@acme.example'],true],'it sends to the chips shown');
   // closed unsent, it is kept: Reply there again brings it back
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('#send-dialog').classList.contains('reply-mail'));
   assert.ok(await page.evaluate(()=>document.querySelector('#send-rich-label').textContent==='Message'&&!document.querySelector('.reply-go,.mail-more,.reply-sig')),'undone as it closes');
   await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox again').catch(()=>{});
   await page.waitForFunction(()=>/Thanks/.test(document.querySelector('#send-rich-body').textContent));
   await win.locator('#send-rich-body').evaluate(e=>{e.replaceChildren();e.dispatchEvent(new Event('input'))});  // nothing kept: its thread opens first again
   await shut('#send-dialog')}
  // a chat's Send is on once something is typed; Enter sends with a keyboard, Shift+Enter is a new line; kept per chat
  {const r=rows.find(x=>x.channel==='whatsapp');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   const box=win.locator('#send-body');await box.click();await page.keyboard.type('See you');
   assert.ok(await page.evaluate(()=>{const a=document.querySelector('#send-draft').getBoundingClientRect(),f=document.querySelector('#send-body').getBoundingClientRect();return a.right<=f.left+1&&a.bottom>=f.top}),'Draft it for me beside the box');
   assert.ok(await win.locator('.reply-go').isEnabled(),'Send once typed in');assert.ok(await page.evaluate(()=>{const f=document.querySelector('#send-body').getBoundingClientRect(),g=document.querySelector('.reply-go').getBoundingClientRect(),e=document.querySelector('#send-editor').getBoundingClientRect(),a=document.querySelector('#send-draft').getBoundingClientRect(),m=document.querySelector('.reply-later')?.getBoundingClientRect().width||0,c=document.querySelector('.reply-clip')?.getBoundingClientRect().width||0;return f.width>e.width-g.width-a.width-m-c-40}),'the field takes the width between the sparkle and the paperclip');await shot('chat-typed');
   await page.keyboard.press('Shift+Enter');await page.keyboard.type('at 8');assert.equal(await box.inputValue(),'See you\nat 8');
   sends=[];await held(()=>page.keyboard.press('Enter'));
   assert.equal(sends[0].body,'See you\nat 8');
   await shut('#send-dialog');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();
   await page.waitForFunction(()=>document.querySelector('#send-body').value==='See you\nat 8');
   await win.locator('#send-body').fill('');await win.locator('#send-body').dispatchEvent('input');await shut('#send-dialog')}  // nothing kept for what follows
  // A save that fails after switching chats belongs to the first chat. It can't touch the new editor or its Send.
  {const a=rows.find(x=>x.channel==='whatsapp'),b=rows.find(x=>x.channel==='telegram'),box=win.locator('#send-body');
   const open=async r=>{await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();
    await page.waitForFunction(id=>document.querySelector('#send-dialog').open&&sendDraft?.event===id&&document.querySelector('.reply-go')&&ktIn,r.id)};
   await open(a);await box.fill('First chat draft');let release;sendGate=new Promise(resolve=>{release=resolve});
   const failed=page.waitForResponse(q=>q.request().postData()?.includes('First chat draft')).catch(e=>e);
   try{
    await Promise.all([page.waitForRequest(q=>q.postData()?.includes('First chat draft')),win.locator('.reply-go').click()]);
    await shut('#send-dialog');await open(b);
    await box.fill('Second chat draft');assert.equal(await win.locator('.reply-go').getAttribute('aria-label'),'Send');
    assert.ok(await win.locator('#send-confirm').isEnabled());
   }finally{release();sendGate=null}
   assert.equal((await failed).status?.(),400);await page.locator('#toast.show',{hasText:'Reply not sent.'}).waitFor();
   assert.equal(await box.inputValue(),'Second chat draft');assert.equal(await win.locator('#send-error').innerText(),'');
   await shot('reply-save-failed-after-switch');
   await box.fill('');await shut('#send-dialog');await open(a);
   await page.waitForFunction(()=>document.querySelector('#send-body').value==='First chat draft');
   await box.fill('');await shut('#send-dialog')}
  // files: a WhatsApp chat's paperclip inside its pill on the right, a file a chip over the box, Send on with the file
  // alone, what's typed its caption; × takes it back. One file a message: another takes its place
  {const r=rows.find(x=>x.channel==='whatsapp');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   uploads=[];removed=[];const clip=win.locator('.reply-pill .reply-clip');await clip.waitFor();
   assert.ok(await page.evaluate(()=>{const c=document.querySelector('.reply-pill .reply-clip').getBoundingClientRect(),f=document.querySelector('#send-body').getBoundingClientRect(),p=document.querySelector('.reply-pill').getBoundingClientRect();return c.left>=f.right-1&&c.right<=p.right+1}),'the paperclip inside the pill, right of the field');
   assert.equal(await win.locator('.reply-cam').count(),0,'a camera on a phone only');
   const attach=async files=>{const [fc]=await Promise.all([page.waitForEvent('filechooser'),clip.click()]);await fc.setFiles(files)};
   await win.locator('#send-body').fill('');await win.locator('#send-body').dispatchEvent('input');assert.ok(await win.locator('.reply-go').isDisabled());
   await attach({name:'garden.png',mimeType:'image/png',buffer:PHOTO});await win.locator('.reply-tray .chat-att.img:not(.up)').waitFor();
   assert.ok(await win.locator('.reply-go').isEnabled(),'Send on with a file alone');
   assert.ok(await page.evaluate(()=>document.querySelector('.reply-tray').getBoundingClientRect().bottom<=document.querySelector('.reply-pill').getBoundingClientRect().top+1),'the chip over the box');
   await win.locator('#send-body').fill('The layout');await page.mouse.move(0,0);await shot('attach-whatsapp');
   const back=()=>page.waitForResponse(q=>q.request().postData()?.includes('chat_file_remove'));let gone=back();await attach({name:'plan.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4\n')});await gone;await win.locator('.reply-tray .chat-att:not(.img):not(.up)').waitFor();
   assert.equal(await win.locator('.reply-tray .chat-att').count(),1,'one file a WhatsApp message');assert.equal(removed.length,1,'the one it replaced taken back');
   sends=[];await held(()=>win.locator('.reply-go').click());
   assert.deepEqual([sends[0].body,sends[0].files,/^[0-9a-f]{16}$/.test(sends[0].draft),sends[0].forward],['The layout',['cf_'+'2'.padStart(20,'0')],true,undefined],'Send takes the file, the words its caption');
   gone=back();await win.locator('.reply-tray .chat-att-x').click();assert.equal(await win.locator('.reply-tray').isHidden(),true);await gone;assert.equal(removed.length,2,'× takes it back');
   await win.locator('#send-body').fill('');await win.locator('#send-body').dispatchEvent('input');assert.ok(await win.locator('.reply-go').isDisabled(),'nothing to send again');
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('.reply-clip,.reply-tray'))}  // undone as it closes
  // an Intercom reply: the same paperclip, up to five files, always with words (its connector sends no file alone)
  {const r=rows.find(x=>x.channel==='intercom');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   uploads=[];removed=[];const clip=win.locator('.reply-pill .reply-clip');await clip.waitFor();await win.locator('#send-body').fill('');await win.locator('#send-body').dispatchEvent('input');
   const [fc]=await Promise.all([page.waitForEvent('filechooser'),clip.click()]);await fc.setFiles(['one.pdf','two.pdf'].map(name=>({name,mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4\n')})));
   await page.waitForFunction(()=>document.querySelectorAll('.reply-tray .chat-att:not(.up)').length===2);assert.ok(await win.locator('.reply-go').isDisabled(),'files alone are no Intercom reply');
   await win.locator('#send-body').fill('Here is the list');assert.ok(await win.locator('.reply-go').isEnabled());await page.mouse.move(0,0);await shot('attach-intercom');
   sends=[];await held(()=>win.locator('.reply-go').click());assert.deepEqual([sends[0].body,sends[0].files.length],['Here is the list',2],'the words and both files');
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('.reply-clip,.reply-tray'))}
  // Forward under an email's thread: a new email, To empty, "Fwd:" before the subject, the email's own files as chips
  // (Send takes exactly those still shown, and waits for them); an email's paperclip in its top bar, as Gmail's
  {const r=rows.find(x=>x.channel==='email'),rep=data.reply[r.id];await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();
   await win.locator('#send-thread .reply-acts [data-fwd]').waitFor();
   assert.deepEqual(await win.locator('#send-thread .reply-acts button').allInnerTexts(),['Reply','Reply all','Forward']);
   await shot('thread-forward');let open;fwdGate=new Promise(ok=>open=ok);await win.locator('[data-fwd]').click();
   const off=()=>page.evaluate(()=>['.mg-tools .mg-send','#send-confirm','#send-later'].map(s=>document.querySelector(s).disabled));
   await page.waitForFunction(()=>document.querySelector('#send-subject').value.startsWith('Fwd: '));
   // a computer's opens as a card (tests/test_email_inline_reply_dashboard.mjs): popped out here
   if(await win.locator('.mg-card').isVisible()){await win.locator('.mg-mode').first().click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Pop out'}).click();
    await page.waitForFunction(()=>document.activeElement?.closest('[data-f]')?.dataset.f==='to')}
   assert.deepEqual(await off(),[true,true,true],'Send and Send later wait for the email and its files');
   open();fwdGate=null;await win.locator('.reply-tray .chat-att',{hasText:'Pilot plan.pdf'}).waitFor();assert.deepEqual(await off(),[false,false,false]);
   const chips=f=>win.locator(`[data-f="${f}"] .to-chip`).count();
   assert.deepEqual([await chips('to'),await chips('cc'),await win.locator('[data-all]').count()],[0,0,0],'To empty, no Reply all');
   assert.equal(await win.locator('#send-subject').inputValue(),'Fwd: '+rep.subject.replace(/^(?:re|fwd?):\s*/i,''));
   assert.ok(await win.locator('.snooze-heading .reply-clip').isVisible(),'the paperclip in the top bar, beside ⋮');
   assert.equal(await page.evaluate(()=>document.activeElement?.closest('[data-f]')?.dataset.f),'to','who it goes to, first');
   await page.keyboard.type('kim@north.example');await page.keyboard.press('Enter');
   await win.locator('#send-rich-body').click();await page.keyboard.type('FYI');
   assert.ok(await win.locator('[data-f="cc"]').isHidden(),'Cc and Bcc folded');await win.locator('.mail-more').click();
   assert.equal(await ctx.locator('.reply-fwd').innerText(),'---------- Forwarded message ---------\nFrom: Sam Lee <sam@client.example>\nDate: Tue, Dec 8, 2026 at 14:00\nSubject: Booth quote\n\nSent it this morning.','under ••• the email as it goes (the server\'s quote)');
   assert.ok(await page.locator('#send-fine').isHidden(),'all of it goes');await shot('forward-email');
   sends=[];await held(()=>win.locator('.mg-tools .mg-send').click());
   assert.deepEqual([sends[0].forward,sends[0].to,sends[0].cc,sends[0].keep,sends[0].drop,sends[0].subject.startsWith('Fwd: ')],[true,['kim@north.example'],[],['p1'],undefined,true],'a forward to who the window names, with the files shown');
   await win.locator('.reply-tray .chat-att-x').click();sends=[];await held(()=>win.locator('.mg-tools .mg-send').click());
   assert.deepEqual(sends[0].keep,[],'a file taken out stays behind');
   await shut('#send-dialog');assert.ok(!await page.evaluate(()=>document.querySelector('#send-later').disabled));
   // its words are kept apart from a reply's: the window opens on the thread again (no reply kept), Forward brings them back
   fwdClip=true;await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await win.locator('#send-thread .reply-acts [data-fwd]').waitFor();
   assert.ok(!await win.locator('#send-editor').isVisible(),'nothing kept for a reply');assert.equal((await win.locator('#send-rich-body').innerText()).trim(),'');
   await win.locator('[data-fwd]').click();await page.waitForFunction(()=>document.querySelector('#send-rich-body').textContent.includes('FYI'));
   await page.locator('#send-fine',{hasText:'Only the first part of the email goes with it.'}).waitFor();  // said before Send when the copy is cut
   await win.locator('#send-rich-body').evaluate(e=>{e.replaceChildren();e.dispatchEvent(new Event('input'))});await shut('#send-dialog');fwdClip=false;
   // a lookup that fails keeps Send off
   fwdFail=true;await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await win.locator('[data-fwd]').click();
   await page.waitForFunction(()=>/Couldn’t read the email/.test(document.querySelector('#send-error').textContent));
   assert.deepEqual(await off(),[true,true,true],'nothing goes without its files');fwdFail=false;await shut('#send-dialog')}
  noReply=true;await page.evaluate(()=>originals.clear());
  for(const c of ['email','whatsapp']){const r=rows.find(x=>x.channel===c);await page.evaluate(id=>openEvent(String(id),''),r.id);
   await viewer.locator('.reply-kebab').waitFor();
   assert.ok(await page.evaluate(()=>![...document.querySelectorAll('#email-content :is(.convo-source,.email-open)')].some(e=>e.checkVisibility())),`${c}: no Open in in the viewer's thread`);
   assert.ok(await page.evaluate(()=>!document.querySelector('#email-dialog .snooze-heading button:focus-visible')),`${c}: no ring on open`);
   await viewer.locator('.reply-kebab').click();
   assert.deepEqual(await viewer.locator('.reply-menu [role=menuitem]').evaluateAll(a=>a.map(x=>[x.textContent.trim(),x.getAttribute('href')])),[['Conversation info',null],[OPEN[c][1],OPEN[c][0]]],`${c}: the viewer's ⋮`);
   await shot(`viewer-menu-${c}`);
   // its Conversation info: that message's, over the viewer (a window of its own, never a pane behind it); Escape
   // closes it, the viewer still there
   actions=[];await viewer.locator('.reply-menu [role=menuitem]').first().click();const ci=page.locator('#conv-info[open] .ci-body[aria-busy=false]');await ci.waitFor();
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   assert.ok(await page.evaluate(()=>{const b=document.querySelector('#conv-info .ci-row').getBoundingClientRect();return document.elementFromPoint(b.left+8,b.top+8)?.closest('#conv-info')&&!document.querySelector('#conv-info').classList.contains('ci-pane')}),`${c}: the info on top`);
   assert.deepEqual([await ci.locator('.ci-row b').allInnerTexts(),actions],[['Robin Vale'],['message_info']],`${c}: the viewer's message's info`);
   await shot(`viewer-info-${c}`);await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open&&document.querySelector('#email-dialog').open);
   // A load that fails says so in the info and never stays busy (a CI run once waited 30 s on a busy one).
   if(c==='whatsapp'){infoFail=true;await viewer.locator('.reply-kebab').click();await viewer.locator('.reply-menu [role=menuitem]').first().click();await ci.waitFor();
    assert.equal(await ci.innerText(),'Couldn’t load this page.','a failed info load says so');infoFail=false;
    await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open&&document.querySelector('#email-dialog').open)}
   await shut('#email-dialog');
   await page.waitForFunction(()=>!document.querySelector('#email-dialog .reply-kebab'))}  // its close has run: the next one's ⋮ is its own
  noReply=false;await page.evaluate(()=>originals.clear());
  // when the window can't open, it says why in the window itself, over the viewer (a toast would sit behind it)
  {const r=rows.find(x=>x.channel==='email');refuse=true;await page.evaluate(id=>openEvent(String(id),''),r.id);
   await page.waitForFunction(()=>document.querySelector('#send-dialog').open&&/can’t be answered/.test(document.querySelector('#send-error').textContent));
   assert.ok(await win.locator('#send-editor').isHidden()&&await win.locator('#send-confirm').isHidden(),'nothing to write or send');
   assert.deepEqual(await win.locator('button:visible').allInnerTexts().then(l=>l.filter(x=>/\w/.test(x))),['Try again'],'the one thing to do; Back or × closes it');
   refuse=false;await win.locator('#send-error button').click();await page.locator('#send-dialog.reply-mail').waitFor();assert.ok(await win.evaluate(d=>!d.classList.contains('reply-failed')),'Try again opens it');
   await shut('#send-dialog');refuse=true;await page.evaluate(id=>openReply(id),r.id);await page.locator('#send-error button').waitFor();await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   assert.ok(await page.evaluate(()=>{const e=document.querySelector('#send-error').getBoundingClientRect();return document.elementFromPoint(e.left+4,e.top+4)?.id==='send-error'}),'it is on top, not behind the viewer');
   await shot('reply-error');refuse=false;await shut('#send-dialog');await shut('#email-dialog')}
  await context.close();
 }
 for(const scheme of shots?['light','dark']:['light']){const context=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  const r=rows.find(x=>x.channel==='whatsapp'),row=page.locator('#conversations .ib-row').nth(rows.indexOf(r));await row.tap();
  await page.locator('#send-ctx .convo-say').first().waitFor();await page.locator('.reply-menu[role=menu]').waitFor({state:'attached'});
  assert.notEqual(await page.evaluate(()=>document.activeElement?.id),'send-body','a phone: no keyboard till the box is tapped');
  await page.locator('#send-body').tap();assert.equal(await page.evaluate(()=>document.activeElement?.id),'send-body','a tap focuses it');
  assert.ok(await page.evaluate(()=>{const c=document.querySelector('.reply-pill .reply-cam');return c&&c.checkVisibility()&&c.previousElementSibling?.classList.contains('reply-clip')}),'a phone: the camera beside the paperclip');
  // its ink on the pill's middle as the paperclip's and the sparkle's, measured at 3x as the Inbox's (ink_audit.mjs). The
  // icons only: this page has no Inter, so text and initials are measured where it has (test_inbox_split_page_dashboard.mjs)
  await page.evaluate(()=>document.fonts.ready);
  const ink=(await inkAudit(page,`phone composer ${scheme}`)).filter(x=>/^composer (sparkle|paperclip|camera|send)/.test(x.item));
  assert.ok(ink.some(x=>x.item.includes('camera')),'the camera is measured: '+JSON.stringify(ink.map(x=>x.item)));checkAlign(ink,`phone composer ${scheme}`);
  // gone while there are words in the box, as in WhatsApp, so the pill keeps room to type; back once it's empty
  const camShown=()=>page.locator('.reply-pill .reply-cam').isVisible();
  await page.locator('#send-body').fill('On my way');assert.equal(await camShown(),false,'no camera while typing');
  assert.ok(await page.locator('.reply-pill .reply-clip:not(.reply-cam)').isVisible(),'the paperclip stays');
  await page.locator('#send-body').fill('');assert.equal(await camShown(),true,'the camera back in an empty box');
  if(shots)await page.screenshot({path:`${shots}/camera-phone-390x844-${scheme}.png`});
  const [clip]=await Promise.all([page.waitForEvent('filechooser'),page.locator('.reply-pill .reply-clip:not(.reply-cam)').tap()]);
  assert.equal(await clip.element().getAttribute('capture'),null,'the chat paperclip opens the picker');
  const [fc]=await Promise.all([page.waitForEvent('filechooser'),page.locator('.reply-cam').tap()]);
  assert.ok(await fc.element().evaluate(i=>i.accept==='image/*'&&i.getAttribute('capture')==='environment'),'it takes a photo');await fc.setFiles({name:'garden.png',mimeType:'image/png',buffer:PHOTO});await page.locator('.reply-tray .chat-att.img:not(.up)').waitFor();
  await page.locator('#send-body').fill('The layout');await page.locator('#send-body').tap();if(shots)await page.screenshot({path:`${shots}/attach-phone-390x844-${scheme}.png`});
  // an email's camera too, beside its paperclip in the top bar
  await page.evaluate(()=>document.querySelector('#send-dialog').close());await page.waitForFunction(()=>!document.querySelector('.reply-clip'));
  await page.locator('#conversations .ib-row').nth(rows.findIndex(x=>x.channel==='email')).tap();await page.locator('#send-thread [data-reply]').last().tap();
  const cam=page.locator('.snooze-heading .reply-cam');await cam.waitFor();
  assert.ok(await page.evaluate(()=>document.querySelector('.snooze-heading .reply-cam').previousElementSibling?.matches('.reply-clip')),'an email: the camera beside the paperclip');
  const [emailClip]=await Promise.all([page.waitForEvent('filechooser'),page.locator('.snooze-heading .reply-clip:not(.reply-cam)').tap()]);
  assert.equal(await emailClip.element().getAttribute('capture'),null,'the email paperclip opens the picker');
  const [fm]=await Promise.all([page.waitForEvent('filechooser'),cam.tap()]);
  assert.ok(await fm.element().evaluate(i=>i.accept==='image/*'&&i.getAttribute('capture')==='environment'),'it takes a photo');await fm.setFiles({name:'garden.png',mimeType:'image/png',buffer:PHOTO});
  await page.locator('#send-rich .reply-tray .chat-att.img:not(.up)').waitFor();if(shots)await page.screenshot({path:`${shots}/camera-email-phone-390x844-${scheme}.png`});
  await context.close()}
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a window changes nothing');
 console.log('reply channels dashboard ok');
}finally{await browser?.close();server.close()}
