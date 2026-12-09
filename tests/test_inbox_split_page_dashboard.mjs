import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {alignAudit,checkAlign} from './align_audit.mjs';
const {chromium}=await import('./browser.mjs');

// The Inbox side by side (inbox-split.js) is an app view as tall as the window: the page itself never scrolls and has
// no bar of its own, no footer under it, the title stays in view; only the list and the open conversation scroll, each
// in its pane. Moving between a short chat, a long chat and a long email thread (by tap and by key) keeps it so. A phone
// keeps the page as it was: the list, the footer under it, a tap opens the pushed screen. A person's photo shows in
// their row and the window's head (else initials); an email's head is a chat's, its long thread folded as Gmail's; a
// chat's own bubbles are green in dark mode too, readable (AA).
// Answers come from the real handlers (tests/test_message_reply.py dump_channels, made-up messages), the threads made
// longer here; a stand-in server, so nothing is ever sent. INBOX_SPLIT_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
const mail=rows.findIndex(r=>r.channel==='email'),wa=rows.findIndex(r=>r.channel==='whatsapp'),li=rows.findIndex(r=>r.channel==='linkedin');
assert.ok(mail>=0&&wa>=0&&li>=0);
// a long email thread and a long chat; the WhatsApp one stays two lines
const para='The venue moved the load-in to the morning, so the booth has to be up by nine. '.repeat(6);
const at=(i,base)=>new Date(Date.parse(base)-(41-i)*60000).toISOString().replace('.000Z','+00:00');
{const a=data.originals[`event=${rows[mail].id}`].around,first=a.before[0];
 a.before=Array.from({length:30},(_,i)=>({...first,event_id:1000+i,key:`long${i}@x.example`,occurred_at:at(i,first.occurred_at),body:`${i+1}. ${para}`,url:`https://mail.google.com/mail/u/0/#all/long${i}`}))}
{const o=data.originals[`event=${rows[li].id}`],first=o.originals[0];
 o.around={event_id:first.event_id,earlier:false,after:[],before:Array.from({length:40},(_,i)=>({...first,event_id:2000+i,key:`li${i}`,from:i%2?'You':rows[li].who,occurred_at:at(i,first.occurred_at),body:`Line ${i+1}: when works for a call about the booth?`}))}}
// the Graph's photo of the one person in the WhatsApp chat and the email (message_view.event_photos)
const PIC='api/person-photo?p='+'c'.repeat(32);
for(const i of [wa,mail]){rows[i].pic=PIC;data.reply[rows[i].id].pic=PIC}
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
// INBOX_ALIGN_CROPS=dir saves 3x crops of each composer, head and the rows, and the audit's numbers (align.json);
// INBOX_ALIGN_REPORT=file measures without failing (for a before) and saves the numbers there; INBOX_ALIGN_DPR=1.5
// runs at that pixel ratio (a laptop's, or a scaled desktop's)
const dashboard=await dashboardPage(),shots=process.env.INBOX_SPLIT_SHOTS,crops=process.env.INBOX_ALIGN_CROPS,posted=[],audits=[];
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[`event=${url.searchParams.get('event')}`];
  if(!a||url.searchParams.has('before')){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/person-photo'){res.setHeader('Content-Type','image/png');res.end(readFileSync(new URL('../brand/avatar-blink.png',import.meta.url)));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){let s='';req.on('data',c=>s+=c);req.on('end',()=>{let b={};try{b=JSON.parse(s)}catch{}
  const a=b.action==='message_reply'&&!b.args?.draft&&data.reply[b.args?.event];  // the window only: nothing is sent here
  if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(a))});return}
 if(req.method==='POST')posted.push(url.pathname);
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 // the app's own robot and typefaces (machine/config.py BRAND_ASSETS): the page as the owner sees it, its text measured
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots||crops?[[1024,768,'light'],[1024,768,'dark'],[1440,900,'light'],[1440,900,'dark'],[2000,1080,'light'],[2000,1080,'dark'],[390,844,'light'],[390,844,'dark']]:[[1024,768,'dark'],[1440,900,'light'],[2000,1080,'dark'],[390,844,'light']];
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',deviceScaleFactor:+process.env.INBOX_ALIGN_DPR||(crops?3:1)});
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const list=page.locator('#ib-list .ib-item'),win=page.locator('#send-dialog');
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  // the alignment audit (align_audit.mjs) where it stands, and its 3x crops
  const audit=async what=>{await page.evaluate(()=>document.fonts.ready);const r=await alignAudit(page,`${what} ${width} ${scheme}`);audits.push(...r);
   if(crops)for(const [name,sel] of [['composer','#send-dialog[open] .reply-pill'],['toolbar','#send-dialog[open] #send-rich .mail-tools'],['head','#send-dialog[open] .snooze-heading'],['rows','#ib-list']]){
    const b=await page.locator(sel).first().boundingBox().catch(()=>null);if(!b||!await page.locator(sel).first().isVisible())continue;
    const pad=name==='composer'?12:4,h=name==='rows'?Math.min(b.height,3*66):b.height;
    await page.screenshot({path:`${crops}/${what.replace(/\W+/g,'-')}-${name}-${width}-${scheme}.png`,clip:{x:Math.max(0,b.x-pad),y:Math.max(0,b.y-pad),width:Math.min(b.width+2*pad,width),height:h+2*pad}})}
   if(!process.env.INBOX_ALIGN_REPORT)checkAlign(r,`${what} at ${width} ${scheme}`)};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  await page.waitForFunction(n=>document.querySelectorAll('#ib-list .ib-item').length===n,rows.length,{timeout:8000});
  if(width<900){  // a phone: the page as before, the footer under the list, a tap opens the pushed screen
   assert.ok(await page.evaluate(()=>!document.querySelector('#conversations.ib-split')&&!document.documentElement.classList.contains('ib-wide')));
   assert.ok(await page.locator('.site-footer').isVisible(),'the footer stays on a phone');await shot('page-phone-list');
   await list.nth(wa).locator('[data-ib-reply]').click();
   await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&!d.closest('#ib-pane')&&document.querySelector('#send-ctx')});
   await shot('page-phone-open');await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await audit('phone chat');
   await context.close();continue}
  await page.waitForFunction(()=>document.querySelector('#conversations.ib-split'));
  // the page is the window: nothing to scroll, no footer, the title in view, each pane scrolling by itself
  const still=async why=>{await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   const m=await page.evaluate(()=>{const s=document.scrollingElement,f=document.querySelector('.site-footer'),h=document.querySelector('#ib-head');
    return {top:s.scrollTop,y:scrollY,tall:s.scrollHeight,inner:innerHeight,footer:!!f&&!!f.offsetParent,title:h.getBoundingClientRect().top,pane:document.querySelector('#ib-pane').getBoundingClientRect().bottom}});
   assert.ok(m.top===0&&m.y===0,`${why}: the page scrolled ${JSON.stringify(m)}`);
   assert.ok(m.tall<=m.inner,`${why}: the page is taller than the window ${JSON.stringify(m)}`);
   assert.ok(!m.footer,`${why}: no footer under the Inbox`);
   assert.ok(m.title>=0,`${why}: the title in view ${JSON.stringify(m)}`);
   assert.ok(m.pane<=m.inner&&m.pane>m.inner-60,`${why}: the pane down to the window's edge ${JSON.stringify(m)}`)};
  await still('empty');await shot('page-empty');
  const shown=i=>page.waitForFunction(id=>{const d=document.querySelector('#ib-pane>#send-dialog');return d?.open&&document.querySelector('#send-ctx')&&location.hash==='#conversations/'+id},rows[i].id);
  const tap=async(i,why)=>{await list.nth(i).locator('.ib-row').click();await shown(i);await still(why)};
  await tap(wa,'a short chat');await shot('page-chat');await audit('inbox chat');
  // the photo in the row and the head, initials where there's none
  assert.ok(await list.nth(wa).locator('.person-pic img').count()&&!await list.nth(li).locator('.person-pic img').count());
  assert.equal(await win.locator('#send-title .reply-av img').count(),1);
  // the open row stays marked under the mouse, and a hovered one is lighter than it
  const fill=i=>list.nth(i).evaluate(e=>getComputedStyle(e).backgroundColor),alpha=s=>+(s.match(/[\d.]+/g)[3]??1);
  const sel=await fill(wa);await list.nth(li).hover();await still('a row hovered');const hov=await fill(li);
  assert.ok(alpha(sel)>=.08&&alpha(hov)>0&&alpha(hov)<=alpha(sel)-.03,`selected ${sel}, hovered ${hov}`);
  // and the open row under the mouse keeps its fill: no button's own hover paints over it
  await list.nth(wa).hover();await still('the open row hovered');
  assert.deepEqual([await fill(wa),await list.nth(wa).locator('.ib-row').evaluate(e=>getComputedStyle(e).backgroundColor)],[sel,'rgba(0, 0, 0, 0)']);
  if(scheme==='dark'){  // their bubbles and the owner's apart, the owner's a green, its words AA on it
   const c=await page.evaluate(()=>{const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(v=>s.startsWith('color(')?v*255:+v),lum=c=>{const [r,g,b]=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*r+.7152*g+.0722*b},
     me=document.querySelector('#send-ctx .convo-turn.me .convo-say'),them=document.querySelector('#send-ctx .convo-turn:not(.me) .convo-say'),
     a=rgb(getComputedStyle(me).backgroundColor),b=rgb(getComputedStyle(them).backgroundColor),t=rgb(getComputedStyle(me).color),[hi,lo]=[lum(t),lum(a)].sort((x,y)=>y-x);
    return {me:a,them:b,ratio:(hi+.05)/(lo+.05)}});
   assert.ok(c.me[1]>c.me[0]+15&&c.me[1]>c.me[2]+15,`the owner's bubble is green ${JSON.stringify(c)}`);
   assert.ok(Math.abs(c.me[1]-c.them[1])>25,`the two bubbles apart ${JSON.stringify(c)}`);
   assert.ok(c.ratio>=4.5,`AA on the owner's bubble ${JSON.stringify(c)}`)}
  await tap(mail,'a long email thread');await win.locator('#send-thread .reply-last').waitFor();await still('the thread drawn');
  // the head as a chat's: their photo with the mail mark, the subject, "Email · who" or "Email · N people"
  assert.equal(await win.locator('#send-title .reply-av img').count(),1);
  assert.match(await win.locator('#send-title .reply-sub').innerText(),/^Email · (\d+ people|\S.*)$/);
  // folded as Gmail's: the first, "N earlier messages", the last two, the newest open
  assert.equal(await win.locator('#send-thread .reply-near').count(),3);
  const folded=+(await win.locator('#send-thread .reply-fold').innerText()).match(/^(\d+) earlier messages$/)?.[1];assert.ok(folded>20,'the ones between folded');
  await shot('page-email-folded');
  // ⋮ on an email being read: Open in only (Send later waits for a reply with something in it), its menu right under it
  await win.locator('.reply-kebab').click();await win.locator('.reply-menu').waitFor();
  assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.reply-menu [role=menuitem]')].filter(x=>!x.hidden).map(x=>x.textContent.trim())),['Open in Gmail ↗'],'no Send later while reading');
  const [k,m]=await page.evaluate(()=>['.reply-kebab','.reply-menu'].map(s=>{const x=document.querySelector(s).getBoundingClientRect();return {right:x.right,top:x.top,bottom:x.bottom}}));
  assert.ok(Math.abs(k.right-m.right)<=1&&m.top>=k.bottom&&m.top<=k.bottom+10,`the menu under ⋮ at ${width} ${JSON.stringify([k,m])}`);
  await shot('page-email-menu');await page.keyboard.press('Escape');
  await win.locator('#send-thread .reply-fold').click();await still('the folded ones opened');
  assert.equal(await win.locator('#send-thread .reply-near').count(),folded+3);assert.equal(await win.locator('#send-thread .reply-fold').count(),0);
  assert.ok(await win.evaluate(d=>{const s=[d,...d.querySelectorAll('*')].find(x=>x.scrollHeight>x.clientHeight+40&&/auto|scroll/.test(getComputedStyle(x).overflowY));return !!s}),'the thread scrolls in its pane');
  await shot('page-email');
  await win.locator('#send-thread [data-reply]').last().click();await win.locator('.mail-more').waitFor();await still('the email reply box');await audit('inbox email');
  await tap(li,'a long chat');await tap(wa,'back to the short chat');await tap(mail,'the email again');await tap(0,'the top one');
  // the last row, from the list scrolled down, and the keys walking the whole list
  await page.evaluate(()=>{const l=document.querySelector('#ib-list');l.scrollTop=l.scrollHeight});
  await tap(rows.length-1,'the last row');
  await list.nth(0).locator('.ib-row').focus();
  for(let i=1;i<rows.length;i++){await page.keyboard.press('ArrowDown');await shown(i);await still(`key to row ${i}`)}
  await page.keyboard.press('Enter');await still('Enter: the box');
  await page.mouse.move(width/2,height/2);await page.mouse.wheel(0,2000);await still('a wheel over the pane');
  // a banner coming in above: the split moves down and gets shorter, the page still the window
  await page.evaluate(()=>{const b=document.querySelector('#limit-banner');b.textContent='A banner over the page';b.hidden=false});
  await page.waitForFunction(()=>document.querySelector('#ib-pane').getBoundingClientRect().bottom<=innerHeight);await still('a banner above');
  await shot('page-keys');
  // the Reply window over a to-do (outside the Inbox): its composer and head, as the Inbox's
  await page.evaluate(()=>document.querySelector('#send-dialog').close());await page.evaluate(()=>document.querySelector('[data-tab="inbox"]').click());
  await page.evaluate(id=>lazyRun('replywin',()=>openReply(id)),rows[wa].id);
  await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&!d.closest('#ib-pane')&&document.querySelector('#send-ctx')&&document.querySelector('.reply-pill')});
  await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await audit('reply window chat');
  await context.close();
 }
 for(const f of [crops&&`${crops}/align.json`,process.env.INBOX_ALIGN_REPORT].filter(Boolean)){const {writeFileSync}=await import('node:fs');writeFileSync(f,JSON.stringify(audits,null,1))}
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a conversation changes nothing');
 console.log('inbox split page dashboard ok');
}finally{await browser?.close();server.close()}
