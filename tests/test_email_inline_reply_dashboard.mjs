import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {alignAudit,checkAlign} from './align_audit.mjs';
import {inkAudit,inkIn,INK_TOLERANCE} from './ink_audit.mjs';
const {chromium}=await import('./browser.mjs');

// An email answered on a computer as in Gmail on the web (events-reply-inline.js gmCompose and gmBox; the thread's
// layout in events-reply-gmail.js):
// - The thread: each open message's date with how long ago at its right before Reply and ⋮, the address muted by the
//   name; a folded one on one line (photo, name, what it says, date); the middle ones as "N more messages"; a readable
//   width on a wide window.
// - Reply opens a card under the last message in the pills' place, the thread in view, the owner's photo left of it in
//   the messages' photo column, the cursor in the words; the head as it was (its ✕ still closes).
// - Its people a line, "Name (address)", after the mode's icon; a click makes them chips with Cc and Bcc. From only with
//   several mailboxes. The mode's menu: Reply, Reply all, Forward, Edit subject, Pop out; the subject only after Edit
//   subject or on a forward. Switching the mode keeps the words.
// - Its bottom row: Send (named, the accent) first, the toolbar, the paperclip, the trash at the far right.
// - Ctrl+Enter sends; Esc closes the card (the Draft row focused), a second Esc the list's; the trash discards with
//   Undo on its toast, which brings the words back in the card.
// - Pop out: the whole pane, Back to the thread; the next Reply a card again.
// - A window narrowed to a phone's turns the card into the whole-screen compose, the words and focus kept; widened
//   again, the card.
// - A phone: Reply opens the whole-screen compose, the subject and a line of the message answered over the words, which a
//   tap opens.
// Answers from the real handlers (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server, so
// nothing is ever sent. INLINE_SHOTS=dir saves screenshots (1440x900 and 1024x768 in four states, 2000x1080, 390x844,
// light and dark) and runs every size; the ink and alignment audit runs on each state.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z'),mail=rows.findIndex(r=>r.channel==='email'),ID=rows[mail].id;
assert.ok(mail>=0);
// a thread of nine: the first, five folded as "5 more messages", the last two before the newest
const say=['Could you send the booth quote?','Sure, it is on its way.','Does it include the banner?','It does, and the stand.','What about the load-in?',
 'Nine in the morning.','Can we move it to ten?','The venue says nine.','Fine, nine it is.'];
{const a=data.originals[`event=${ID}`].around,first=a.before[0];
 a.before=say.slice(0,8).map((body,i)=>({...first,event_id:1000+i,key:`m${i}@x.example`,occurred_at:new Date(NOW-(9-i)*86400000).toISOString().replace('.000Z','+00:00'),body,url:`https://mail.google.com/mail/u/0/#all/m${i}`}))}
// the newest from Mila, answered; Theo on Cc (Reply all adds him)
data.originals[`event=${ID}`].originals[0].from='Mila Under <mila@north.example>';
const R=data.reply[ID];R.people={to:['Mila Under <mila@north.example>'],cc:['Theo Park <theo@north.example>'],all:false};
R.left={'mila@north.example':{address:'mila@north.example',organization:'North',last_day:'2026-12-04',said_on:'2026-12-08',event_id:9,write_to_instead:[{name:'Theo Park',email:'theo@north.example',id:null}]}};
R.subject='Re: The booth quote for the spring fair';R.signatures={work:'Booth team'};
const SENDERS=[{account_id:'work',from:R.from},{account_id:'home',from:'me@home.example'}];
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.INLINE_SHOTS,sent=[];
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[`event=${url.searchParams.get('event')}`];
  if(!a||url.searchParams.has('before')){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end(url.searchParams.get('event')==='1007'?'{"html":"","attachments":[{"part":"2","name":"Deck.pdf","mime":"application/pdf","size":1400000}]}':'{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){let s='';req.on('data',c=>s+=c);req.on('end',()=>{let b={};try{b=JSON.parse(s)}catch{}
  if(b.action==='message_reply_send'){sent.push(b.args);res.statusCode=400;res.end('{"error":"Held in this test"}');return}  // nothing is sent here
  // a forward's quote and files (message_reply with forward)
  if(b.action==='message_reply'&&b.args?.forward){res.end(JSON.stringify({...data.reply[b.args.event],files:[],
   quote:{wrote:'---------- Forwarded message ---------',forward:['From: Mila Under <mila@north.example>','Subject: Re: Booth quote'],text:'Sent it this morning, see the attachment.'}}));return}
  if(b.action==='message_reply'&&b.args?.draft){res.end('{"body":"Nine is fine, see you there."}');return}
  const a=b.action==='message_reply'&&!b.args?.draft&&data.reply[b.args?.event];
  if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(a))});return}
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/api/person-photo')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],audits=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[1440,900,'light'],[1440,900,'dark'],[1024,768,'light'],[1024,768,'dark'],[2000,1080,'light'],[2000,1080,'dark'],[390,844,'light'],[390,844,'dark']]:[[1440,900,'light'],[1024,768,'dark'],[390,844,'light']];
 for(const [width,height,scheme] of sizes){
  const phone=width<600,why=`${width} ${scheme}`;R.senders=SENDERS;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',deviceScaleFactor:3});
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),card=win.locator('.mg-card'),rich=win.locator('#send-rich-body');
  const settle=()=>page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
  const shot=async name=>{if(shots){await settle();await page.screenshot({path:`${shots}/inline-${name}-${width}x${height}-${scheme}.png`})}};
  const audit=async what=>{await page.evaluate(()=>document.fonts.ready);await settle();audits.push(...await alignAudit(page,`${what} ${why}`),...await inkAudit(page,`${what} ${why}`))};
  const seen=s=>win.locator(s).first().isVisible();
  const open=async()=>{if(await win.evaluate(d=>d.open)){await win.evaluate(d=>d.close());await page.waitForFunction(()=>!document.querySelector('#send-dialog').open)}
   await page.locator('#ib-list .ib-item').nth(mail).locator(phone?'[data-ib-reply]':'.ib-row').click();await win.locator('#send-thread .reply-last').waitFor();
   await page.waitForFunction(()=>document.querySelector('#send-thread .reply-last .email-text')&&[...document.querySelectorAll('#send-thread details.mg-msg .reply-gist')].every(g=>g.textContent))};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  await page.waitForFunction(n=>document.querySelectorAll('#ib-list .ib-item').length===n,rows.length,{timeout:8000});
  await open();

  // The thread: "5 more messages"; a computer's heads with the date at the right, folded rows on one line
  assert.equal(await win.locator('#send-thread .reply-fold').innerText(),'5 more messages',`${why}: the fold's label`);
  // an email the thread wasn't opened on shows its files once it's open, one time (they come with its HTML)
  {const m=win.locator('#send-thread details.mg-msg:has([data-ev="1007"])');assert.equal(await m.locator('.mg-file').count(),0);await m.locator('summary').click();await m.locator('.mg-file').waitFor();
   assert.match(await m.locator('.mg-file').innerText(),/Deck\.pdf/);await m.locator('summary').click();await m.locator('summary').click();assert.equal(await m.locator('.mg-file').count(),1,`${why}: its file once`);await m.locator('summary').click()}
  const th=await win.evaluate(d=>{const r=e=>e.getBoundingClientRect(),v=e=>!!e?.checkVisibility(),last=d.querySelector('#send-thread .reply-last'),folded=[...d.querySelectorAll('#send-thread details.mg-msg:not([open])')];
   const when=last.querySelector('.mg-when'),ico=last.querySelector('.mg-top>.mg-ico'),name=last.querySelector('.mg-line b');
   return {when:[v(when),when.textContent,v(last.querySelector('.mg-ago')),v(last.querySelector('.mg-mail')),last.querySelector('.mg-mail').textContent],
    right:v(when)&&r(when).right<=r(ico).left&&r(when).left>r(name).right,
    onIcons:v(when)&&Math.abs((r(when).top+r(when).bottom)/2-(r(ico).top+r(ico).bottom)/2),
    rows:folded.map(f=>{const a=[f.querySelector('.mg-line b'),f.querySelector('.reply-gist'),f.querySelector('.mg-when')].filter(v).map(r);const m=a.map(x=>(x.top+x.bottom)/2);return [a.length,Math.max(...m)-Math.min(...m),Math.round(r(f.querySelector('.mg-top')).height)]}),
    width:Math.round(r(d.querySelector('#send-thread')).width),pane:d.clientWidth}});
  // a thread narrower than 560px (a phone's, the Inbox's pane at 1024px) keeps a phone's heads and folded rows
  const roomy=th.width>=560;
  if(!roomy){assert.deepEqual(th.when.slice(0,4),[false,th.when[1],true,false],`${why}: a narrow thread's head as before, how long ago by the name`);
   assert.ok(th.rows.every(([n,,h])=>n===2&&h>=56),`${why}: a narrow thread's folded rows on two lines ${JSON.stringify(th.rows)}`)}
  else{assert.ok(th.when[0]&&/^Tue, Dec 8, 14:00 \(1 hour ago\)$/.test(th.when[1])&&!th.when[2]&&th.when[3]&&th.when[4]==='mila@north.example',`${why}: the date and how long ago at the right, the address by the name ${JSON.stringify(th.when)}`);
   assert.ok(th.right&&th.onIcons<=1,`${why}: the date before Reply and ⋮, on their middle ${JSON.stringify(th)}`);
   assert.ok(th.rows.length>=2&&th.rows.every(([n,dy])=>n===3&&dy<=4),`${why}: a folded row on one line: name, words, date ${JSON.stringify(th.rows)}`);
   assert.ok(th.width<=760&&(th.pane<760||th.width>=Math.min(760,th.pane)-80),`${why}: a readable width ${JSON.stringify([th.width,th.pane])}`)}
  await shot('closed');if(!phone)await audit('thread');

  if(phone){
   // a phone: the whole-screen compose, as before
   await win.locator('#send-thread .reply-acts [data-reply=""]').click();await rich.waitFor();
   assert.ok(!await seen('#send-thread')&&!await seen('.mg-card')&&await win.evaluate(d=>!d.classList.contains('mg-in')),`${why}: a phone's compose alone`);
   assert.equal(await win.locator('.snooze-heading>button:last-child').getAttribute('aria-label'),'Back',`${why}: Back at the top`);
   // over the words: the subject and one line of the message answered; a tap opens it all, the words under it
   const re=win.locator('.mg-re'),lines=async()=>re.evaluate(e=>[...e.querySelectorAll('summary>*')].filter(x=>x.checkVisibility()).map(x=>[x.textContent,x.getClientRects().length,x.offsetHeight<30]));
   await page.waitForFunction(()=>document.querySelector('.mg-re [data-gist]')?.textContent);
   const said=data.originals[`event=${ID}`].originals[0].body.trim();
   assert.deepEqual(await lines(),[['The booth quote for the spring fair',1,true],[said,1,true]],`${why}: the subject and a line of what it answers`);
   assert.ok(await re.evaluate(e=>e.getBoundingClientRect().bottom<=document.querySelector('#send-rich-body').getBoundingClientRect().top),`${why}: over the words`);
   await shot('compose');await audit('compose');
   // the header's icons, the back arrow too, on one line: their ink, as the arrow is drawn by a mask
   {await win.evaluate(()=>document.activeElement?.blur());const boxes=await win.locator('.snooze-heading button').evaluateAll(l=>l.filter(e=>e.checkVisibility()).map(e=>{const b=e.getBoundingClientRect();return {name:e.ariaLabel,x:b.x+3,y:b.y+3,w:b.width-6,h:b.height-6}}));
    const inks=await inkIn(page,{x:0,y:0,width,height:120},boxes),dots=inks[boxes.findIndex(b=>b.name==='More options')].y;assert.ok(boxes.some(b=>b.name==='Back'));
    inks.forEach((i,n)=>audits.push({where:`compose ${why}`,item:`header ${boxes[n].name} on the menu dots`,off:i.y-dots,tol:INK_TOLERANCE+.01}))}
   await re.locator('summary').click();await re.locator('.email-text').waitFor();
   assert.equal((await re.locator('.email-body').innerText()).trim(),said,`${why}: a tap opens the message`);
   assert.ok(!await seen('.mg-re .reply-gist')&&await rich.isVisible(),`${why}: its line gives way, the words still there`);
   await shot('compose-open');await re.locator('summary').click();
   await context.close();continue}

  // Reply: the card under the last message, the thread in view
  const opener=win.locator('#send-thread .reply-acts [data-reply=""]');await opener.click();await card.waitFor();await settle();
  await shot('open');
  const c=await win.evaluate(d=>{const r=e=>e.getBoundingClientRect(),q=s=>d.querySelector(s),cs=getComputedStyle(q('.mg-cbox')),last=q('#send-thread .reply-last'),pics=[...d.querySelectorAll('#send-thread .mg-top>.person-pic')];
   return {thread:q('#send-thread').checkVisibility(),acts:q('#send-thread .reply-acts').checkVisibility(),below:Math.round(r(q('.mg-card')).top-r(last).bottom),focus:document.activeElement?.id,
    x:q('.snooze-heading>button:last-child').ariaLabel,region:[q('.mg-card').getAttribute('role'),q('.mg-card').ariaLabel],ring:[cs.borderTopWidth,cs.boxShadow!=='none'],
    me:[Math.round(r(q('.mg-me .person-pic')).left),...new Set(pics.map(p=>Math.round(r(p).left)))],left:[Math.round(r(q('.mg-cbox')).left),Math.round(r(last.querySelector('.mg-id')).left)],
    bar:[...q('.mg-cbox .mg-tools').children].filter(e=>e.checkVisibility()).map(e=>e.classList.contains('mg-send')?'send':e.classList.contains('mail-tools')?'tools':e.classList.contains('mg-trash')?'trash':e.ariaLabel),
    trash:Math.round(r(q('.mg-cbox')).right-r(q('.mg-trash')).right),send:getComputedStyle(q('.mg-send')).backgroundColor,accent:getComputedStyle(document.documentElement).getPropertyValue('--c-accent').trim(),
    from:!!q('[data-from]')?.checkVisibility(),line:q('.mg-who')?.textContent,label:q('.mg-who')?.ariaLabel,chips:d.querySelectorAll('.mg-cbox .to-chip').length,subject:q('#send-subject-label').checkVisibility(),
    sig:q('.reply-sig').checkVisibility(),quote:q('.mail-more').checkVisibility(),mode:q('.mg-mode').ariaLabel}});
  assert.ok(c.thread&&!c.acts&&c.below>=0&&c.below<=32,`${why}: the card in the pills' place, the thread in view ${JSON.stringify(c)}`);
  assert.equal(c.focus,'send-rich-body',`${why}: the cursor in the words`);
  assert.notEqual(c.x,'Back',`${why}: the head's ✕ still closes`);
  assert.deepEqual(c.region,['region','Reply'],`${why}: a region named Reply`);
  assert.ok(c.ring[0]==='1px'&&c.ring[1],`${why}: a light border and shadow`);
  // a narrow card the pane's whole width, no photo (its toolbar scrolls sideways)
  if(roomy)assert.equal(c.me.length,2,`${why}: the owner's photo in the messages' photo column ${JSON.stringify(c.me)}`);
  assert.ok(Math.abs(c.left[0]-c.left[1])<=1||!roomy,`${why}: the card from the messages' text edge ${JSON.stringify(c.left)}`);
  assert.deepEqual(c.bar,['send','tools','Attach a file','trash'],`${why}: Send, the toolbar, the paperclip, the trash`);
  assert.ok(c.trash>=4&&c.trash<=20,`${why}: the trash at the far right (${c.trash})`);
  assert.ok(c.from,`${why}: From with two mailboxes`);
  assert.equal(c.line,'Mila Under (mila@north.example)',`${why}: who it goes to as a line`);
  assert.match(c.label,/^Edit recipients, Mila Under/,`${why}: its name for a screen reader`);
  assert.ok(!c.chips&&!c.subject&&c.sig&&c.quote&&c.mode==='Reply mode',`${why}: no chips or subject; the signature and ••• ${JSON.stringify(c)}`);
  assert.ok(!await seen('.mg-re'),`${why}: the thread is in view, so the card doesn't repeat it`);
  await audit('card');

  // the words, then the people as chips with Cc and Bcc
  await page.keyboard.type('Nine works for us.');
  await win.locator('.mg-who').click();
  assert.deepEqual(await win.evaluate(d=>[...d.querySelectorAll('.mg-cbox [data-f]')].map(r=>r.dataset.f)),['to','cc','bcc'],`${why}: the chips with Cc and Bcc`);
  assert.equal(await win.locator('.mg-cbox [data-more]').count(),0,`${why}: no chevron in the card`);
  assert.deepEqual(await win.locator('[data-f=to] .mg-chip>:first-child').allInnerTexts(),['Mila Under']);
  await shot('edit');await audit('chips');
  // Reply all in place: the words stay
  await win.locator('.mg-mode').click();
  assert.deepEqual(await win.locator('.mg-menu [role=menuitem]').allInnerTexts(),['Reply','Reply all','Forward','Edit subject','Pop out'],`${why}: the mode's menu`);
  await page.keyboard.press('Escape');assert.ok(await card.isVisible()&&!await win.locator('.mg-menu').count(),`${why}: Esc closes only the menu`);
  await win.locator('.mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Reply all'}).click();
  assert.deepEqual(await win.locator('[data-f=cc] .mg-chip>:first-child').allInnerTexts(),['Theo Park'],`${why}: Reply all`);
  assert.equal(await rich.innerText(),'Nine works for us.',`${why}: the words stay`);
  // Edit subject
  await win.locator('.mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Edit subject'}).click();
  assert.ok(await seen('#send-subject-label'),`${why}: Edit subject shows it`);

  // Ctrl+Enter sends (here held by the stand-in)
  await rich.click();const n=sent.length;await page.keyboard.press('ControlOrMeta+Enter');
  await page.waitForFunction(()=>/Held in this test/.test(document.querySelector('#send-dialog').textContent));
  assert.equal(sent.length,n+1,`${why}: Ctrl+Enter sends`);
  assert.match(JSON.stringify(sent.at(-1)),/Nine works for us/);

  // a name without an address in Cc: Send says so and nothing goes, the words and what was typed kept
  if(await seen('.mg-who'))await win.locator('.mg-who').click();await win.locator('[data-f=cc] [data-add]').fill('Ann');await win.locator('[data-f=to] [data-add]').fill('sam@north.example');
  await win.locator('.mg-send').click();await page.waitForFunction(()=>/That isn’t an email address/.test(document.querySelector('#send-error').textContent));
  assert.deepEqual([sent.length,await win.locator('[data-f=cc] [data-add]').inputValue()],[n+1,'Ann'],`${why}: an unfinished address holds Send`);
  await page.waitForFunction(()=>{const e=document.querySelector('#send-error').getBoundingClientRect(),x=document.querySelector('[data-f=cc] [data-add]'),c=n=>getComputedStyle(n).color;
   return e.bottom<=innerHeight+1&&c(x)!==c(document.querySelector('[data-f=bcc] [data-add]'))});  // the reason in view, the address marked
  await settle();assert.ok(await win.locator('.mg-send').evaluate(b=>{const p=document.body.appendChild(document.createElement('i'));p.style.background='var(--c-accent-hover)';const want=getComputedStyle(p).backgroundColor;p.remove();return b.matches(':hover')&&getComputedStyle(b).backgroundColor===want}),`${why}: Send stays green under the pointer`);
  await win.locator('[data-f=cc] [data-add]').fill('');await rich.click();

  // Esc: the card closes, the draft kept and focused; a second Esc the Inbox's list (inbox-split.js), the window kept
  await page.keyboard.press('Escape');
  await win.locator('#send-thread .mg-draft').waitFor();
  assert.ok(!await card.isVisible()&&await win.evaluate(d=>d.open),`${why}: Esc closes the card only`);
  assert.equal(await page.evaluate(()=>document.activeElement?.dataset.mgDraft),'',`${why}: the Draft row focused`);
  await page.keyboard.press('Escape');await page.waitForFunction(()=>document.activeElement?.matches('#ib-list .ib-row'));
  assert.ok(await win.evaluate(d=>d.open),`${why}: the list focused, the conversation still shown`);
  // opened again: the Draft row, the words in the card
  await open();await win.locator('#send-thread .mg-draft').click();await card.waitFor();
  assert.match(await rich.innerText(),/Nine works for us\./,`${why}: the draft again`);
  assert.equal(await win.locator('.mg-who').innerText(),'Mila Under (mila@north.example), sam@north.example, Theo Park (theo@north.example)',`${why}: to the people it was changed to`);

  // the trash: gone, with Undo
  await win.locator('.mg-trash').click();await page.locator('#toast.show').waitFor();
  assert.ok(!await card.isVisible()&&!await win.locator('.mg-draft').count(),`${why}: discarded`);
  assert.match(await page.locator('#toast.show').innerText(),/^Draft discarded Undo$/,`${why}: the toast's Undo`);
  await page.locator('#toast.show button',{hasText:'Undo'}).click();await card.waitFor();
  assert.match(await rich.innerText(),/Nine works for us\./,`${why}: Undo brings the words back`);
  assert.match(await win.locator('.mg-who').innerText(),/sam@north\.example/,`${why}: and the people`);

  // Pop out: the whole pane, Back; Back: the thread; the next Reply a card again
  await win.locator('.mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Pop out'}).click();
  assert.deepEqual([await seen('#send-thread'),await card.isVisible(),await win.locator('.snooze-heading>button:last-child').getAttribute('aria-label'),await page.evaluate(()=>document.activeElement?.id)],
   [false,false,'Back','send-rich-body'],`${why}: popped out`);
  assert.ok(await seen('.mg-re'),`${why}: popped out, what it answers over the words`);
  await win.locator('.snooze-heading>button:last-child').click();await win.locator('#send-thread .mg-draft').waitFor();
  await win.locator('#send-thread .mg-draft').click();await card.waitFor();assert.ok(await seen('#send-thread'),`${why}: the next one inline`);
  await win.locator('.mg-trash').click();await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));

  // words kept on an older message of the thread: their Draft card, which opens that message's reply with them
  {const older=data.originals[`event=${ID}`].around.before.findLast(o=>o.event_id).event_id;
   data.reply[older]??={...R,people:{to:['Mila Under <mila@north.example>'],cc:[],all:false}};data.originals[`event=${older}`]??={...data.originals[`event=${ID}`],originals:[data.originals[`event=${ID}`].around.before.findLast(o=>o.event_id)]};
   await page.evaluate(id=>replyKeep('event='+id,'Half a reply from before.'),older);await open();
   assert.equal(await win.locator('.mg-draft').innerText().then(x=>x.replace(/\s+/g,' ')),'Draft Half a reply from before.',`${why}: the older message's draft shows`);
   await win.locator('.mg-draft').click();await page.waitForFunction(id=>sendDraft?.event===id,older);await card.waitFor();
   await page.waitForFunction(()=>document.querySelector('#send-rich-body').innerText.trim()==='Half a reply from before.');
   await page.evaluate(id=>replyKeep('event='+id,''),older);await open()}

  // a mail to thirty people: Reply all has them all, the line says how many, and Send takes every one
  {const crowd=Array.from({length:30},(_,i)=>`Guest ${i+1} <guest${i+1}@club.example>`),was=R.people;R.people={...was,cc:crowd,all:true};
   await open();await win.locator('#send-thread .reply-acts [data-reply="1"]').click();await card.waitFor();
   assert.equal(await win.locator('.mg-who small').innerText(),'31 people',`${why}: how many it goes to`);
   assert.ok(await win.evaluate(()=>{const b=document.querySelector('.mg-who'),r=b.querySelector('small').getBoundingClientRect();return r.right<=b.getBoundingClientRect().right+1&&r.height<30}),`${why}: the count in view`);
   await shot('crowd');await win.locator('.mg-who').click();assert.equal(await win.locator('[data-f=cc] .mg-chip').count(),30);await shot('crowd-open');
   await rich.click();await page.keyboard.type('Count me in.');const n=sent.length;await win.locator('.mg-send').click();
   await page.waitForFunction(()=>/Held in this test/.test(document.querySelector('#send-dialog').textContent));
   assert.deepEqual([sent.length,sent.at(-1).cc.length],[n+1,30],`${why}: everyone goes with it`);
   await win.locator('.mg-trash').click();R.people=was;await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));await open()}

  // Draft it for me over words already typed: Undo brings them back, also once the window closed
  {await win.locator('#send-thread .reply-acts [data-reply=""]').click();await card.waitFor();await page.keyboard.type('My own words.');
   const ask=async()=>{await win.locator('#send-draft').click();await page.waitForFunction(()=>/Nine is fine/.test(document.querySelector('#send-rich-body').innerText));await page.locator('#toast.show button',{hasText:'Undo'}).waitFor()};
   await ask();await shot('drafted');await page.locator('#toast.show button',{hasText:'Undo'}).click();
   assert.equal((await rich.innerText()).trim(),'My own words.',`${why}: Undo, the typed words again`);
   await ask();await win.evaluate(d=>d.close());await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
   await page.locator('#toast.show button',{hasText:'Undo'}).click();await open();
   assert.match(await win.locator('.mg-draft').innerText(),/My own words\./,`${why}: kept after closing`);
   await win.locator('.mg-draft').click();await card.waitFor();await win.locator('.mg-trash').click();await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));await open()}

  // Forward: the subject, To empty and open for typing
  await win.locator('#send-thread .reply-acts [data-fwd]').click();await card.waitFor();
  await page.waitForFunction(()=>document.activeElement?.matches('[data-f=to] [data-add]'));
  assert.ok(await seen('#send-subject-label')&&!await win.locator('.mg-who').count(),`${why}: a forward's subject and To`);
  assert.match(await win.locator('.reply-fwd').innerText(),/Forwarded message/,`${why}: the forward's quote`);
  assert.equal(await win.locator('#send-error').evaluate(e=>e.checkVisibility()&&e.textContent.trim()),false,`${why}: no error`);
  await shot('forward');await audit('forward');
  await win.locator('.mg-trash').click();await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));
  // switched in place from a reply whose people are chips: a forward, the words kept
  await win.locator('#send-thread .reply-acts [data-reply=""]').click();await card.waitFor();await page.keyboard.type('See below.');
  await win.locator('.mg-who').click();await win.locator('.mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Forward'}).click();
  await win.locator('.reply-fwd').waitFor({state:'attached'});
  assert.ok(await seen('#send-subject-label')&&await rich.innerText()==='See below.'&&!await win.locator('[data-f=to] .to-chip').count(),`${why}: a forward in place`);
  await win.locator('.mg-trash').click();await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));

  // one mailbox: no From in the card
  R.senders=SENDERS.slice(0,1);await open();await win.locator('#send-thread .reply-acts [data-reply=""]').click();await card.waitFor();
  assert.match(await win.locator('.mg-cbox .reply-left dd').innerText(),/^Left North, last day Dec 4 · Write to Theo Park \(theo@north\.example\) instead$/,`${why}: they left since`);
  assert.equal(await win.locator('.mg-cbox [data-from]').count()+await win.locator('.mg-cbox #send-head dt',{hasText:'From'}).count(),0,`${why}: no From with one mailbox`);
  // A window outside the Inbox's pane (a to-do's, the message viewer's: a modal) narrowed to a phone's: the whole-screen
  // compose, the words and focus kept; widened, the card again. (The Inbox's own pane closes below its split's width.)
  await win.evaluate(d=>d.close());await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
  await page.locator('[data-tab="calendar"]').first().click();await page.waitForFunction(()=>!document.querySelector('#calendar').hidden);
  await page.evaluate(id=>lazyRun('replywin',()=>openReply(id)),ID);await win.locator('#send-thread .reply-last').waitFor();
  await win.locator('#send-thread .reply-acts [data-reply=""]').click();await card.waitFor();await page.keyboard.type('Ten is fine too.');
  await page.setViewportSize({width:390,height:844});await page.waitForFunction(()=>!document.querySelector('#send-dialog').classList.contains('mg-in'));
  assert.deepEqual([await seen('#send-thread'),await rich.innerText(),await page.evaluate(()=>document.activeElement?.id),await win.locator('.snooze-heading>button:last-child').getAttribute('aria-label')],
   [false,'Ten is fine too.','send-rich-body','Back'],`${why}: narrowed, the compose alone, focus kept`);
  await page.setViewportSize({width,height});await card.waitFor();
  assert.ok(await seen('#send-thread')&&await page.evaluate(()=>document.activeElement?.id)==='send-rich-body',`${why}: widened, the card again`);
  // Esc in a modal: the card, then the window
  await page.keyboard.press('Escape');await win.locator('#send-thread .mg-draft').waitFor();assert.ok(await win.evaluate(d=>d.open),`${why}: Esc closes the card only`);
  await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
  await context.close()}
 checkAlign(audits,'inline reply');
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('email inline reply ok');
