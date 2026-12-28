import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
const cat=await readCatalog('en'),english=(key,...args)=>catalogText(cat,key,...args);

const preview=process.env.INBOX_PREVIEW_HOST;
const now=preview?new Date().toISOString():'2026-12-11T10:00:00Z',until=new Date(Date.parse(now)+7200e3).toISOString();
const [dashboard,scripts]=JSON.parse(execFileSync('python3',['-c','import json; from machine.web.serving import dashboard_files; print(json.dumps(dashboard_files("fixture", "owner", "/")))'],
 {cwd:new URL('../',import.meta.url),encoding:'utf8',maxBuffer:1<<24}));
const state={suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24'}};
const messages=[
 ['Dana Vale','Can you confirm Thursday?','whatsapp','me'],['Marin Lake','Workshop floor plan','email','them'],
 ['Oak Studio','The workshop agenda is ready','email','me'],['Ellis Reed','Thanks for checking in','whatsapp'],
 ['Robin Cole','Updated delivery estimate','email'],['Avery Moss','The studio opens at nine.','whatsapp']
].map(([who,what,channel,side],i)=>({id:i+1,thread:'thread'+(i+1),kind:channel==='email'?'gmail.message':'whatsapp.message',
 account:channel==='email'?'mail':'chat',channel,who,what,at:new Date(Date.parse(now)-3600e3*i).toISOString(),
 state:'unchecked',conversation_state:'open',waits:side?[side]:[],reply:i===1?'reply':null,
 ...(i===3?{mine:true,delivery:'read'}:{})}));
// INBOX_ACTION_SHOTS=dir saves the Inbox, picker, toasts and open email in both themes.
const channels=[['email','Email'],['whatsapp','WhatsApp']],shots=process.env.INBOX_ACTION_SHOTS;
let rows,prior,posted=[],big=0;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(Object.hasOwn(scripts,url.pathname.slice(1))){res.setHeader('Content-Type','text/javascript');res.end(scripts[url.pathname.slice(1)]);return}
 if(url.pathname==='/api/status')return json(state);
 const cat=/^\/i18n\/([\w-]+)\.json$/.exec(url.pathname);if(cat){res.setHeader('Content-Type','application/json');res.end(readFileSync(new URL(`../i18n/${cat[1]}.json`,import.meta.url)));return}
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){if(q.has('event'))return json({row:rows.find(r=>r.id===+q.get('event'))});
  const show=q.get('show'),selected=rows.filter(r=>!q.get('channel')||q.get('channel')===r.channel),open=selected.filter(r=>r.conversation_state==='open');
  const sides=Object.fromEntries(['me','them'].map(k=>[k,open.filter(r=>r.waits.includes(k))])),snoozed=selected.filter(r=>r.conversation_state==='snoozed');
  return json({channels,next:null,items:({inbox:open,...sides,snoozed,done:selected.filter(r=>r.conversation_state==='done'),all:selected})[show]||[],
   counts:big?{me:1234,them:1234,snoozed:1234}:{me:sides.me.length,them:sides.them.length,snoozed:snoozed.length}})}
 if(url.pathname==='/api/action'&&req.method==='POST'){
  let body='';for await(const part of req)body+=part;const {action,args}=JSON.parse(body);
  if(action==='message_reply'&&args.event===2)return json({kind:'email',from:'owner@example.com',to:`${rows[1].who} <plan@studio.example>`,subject:rows[1].what});
  if(action!=='inbox_change')return json({});
  posted.push([args.choice,args.event]);assert.ok(req.headers['x-csrf-token']!==undefined);
  const row=rows.find(r=>r.id===(args.event===93?3:args.event));
  if(args.choice==='times')return json({choices:[['2h',english('2 hours')],['tomorrow',english('Tomorrow')]],until:row.snoozed_until});
  if(args.choice==='undo'){Object.assign(row,prior);return json({status:'open'})}
  if(args.choice==='reopen'){row.conversation_state='open';return json({status:'open'})}
  prior={...row};row.conversation_state=args.choice==='done'?'done':'snoozed';row.snoozed_until=args.choice==='snooze'?until:null;
  return json({status:row.conversation_state,until:row.snoozed_until,undo:'fixture-undo',linked:0})}
 const asset={'/brand/avatar.png':'../brand/app-icon-192.png','/brand/avatar-blink.png':'../brand/avatar-blink.png','/brand/sans.woff2':'../brand/fonts/inter-latin.woff2',
  '/brand/serif.woff2':'../brand/fonts/source-serif-4-latin.woff2'}[url.pathname];
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark||asset){try{res.setHeader('Content-Type',mark?'image/svg+xml':asset.endsWith('.png')?'image/png':'font/woff2');res.end(readFileSync(new URL(asset||`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)));return}catch{}}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname==='/api/originals'){
  if(q.has('after'))return json({after:[]});
  const row=rows.find(r=>r.id===+q.get('event')),mail=row.channel==='email';
  return json({originals:[{event_id:row.id,view:mail?'email':'chat',kind:mail?'email':row.kind,source:row.kind,
   occurred_at:row.at,from:mail?`${row.who} <plan@studio.example>`:row.who,to:'owner@example.com',title:row.what,
   body:mail?'The floor plan is ready for review. Can you check the workshop layout before Thursday?':row.what,format:'text',attachments:[],reply:row.reply}]})}
 json({});
});
await new Promise(r=>server.listen(preview?+process.env.INBOX_PREVIEW_PORT:0,preview||'127.0.0.1',r));
if(preview){
 rows=structuredClone(messages);rows[4].conversation_state='snoozed';rows[4].snoozed_until=until;
}else{
 const {chromium}=await import('./browser.mjs');
 let browser;
 try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const [width,height,theme] of shots?[[1440,900,'dark'],[1440,900,'light'],[1440,700,'dark'],[1440,700,'light'],[1280,650,'dark'],[390,844,'light'],[390,844,'dark']]:[[1440,900,'dark'],[390,844,'light']]){
  rows=structuredClone(messages);posted=[];rows[4].conversation_state='snoozed';rows[4].snoozed_until=until;
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,
   locale:'en-US',timezoneId:'UTC',deviceScaleFactor:shots?3:1,reducedMotion:'reduce'});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const item=id=>page.locator(`.ib-item:has([data-ib-event="${id}"])`);
  const chip=id=>page.locator(`[data-ib-show="${id}"]`);
  const shot=async (name,crop)=>{if(shots){await quiet(page);await page.evaluate(()=>document.fonts.ready);
   await page.waitForFunction(()=>[...document.images].every(i=>!i.getClientRects().length||i.naturalWidth>0));
   assert.equal(await page.locator('#notice').innerText(),'');
   const path=`${shots}/${name}-${width}x${height}-${theme}`;
   await page.screenshot({path:path+'.png',animations:'disabled',scale:'css'});
   if(crop)await crop.screenshot({path:path+'-3x.png',animations:'disabled',scale:'device'})}};
  const toast=text=>page.locator('#toast.show').filter({hasText:english(text)});
  // Inbox, To do and Waiting are chips and the rest sit behind the ⋯ pill (Waiting too when the row is short): the row
  // The views don't spill. Channel and search sit on one center line beside the title.
  // The pills are drawn equally high: on touch the select's box is taller by a clear border, its room for a finger.
  const more=()=>page.locator('#ib-bar .ib-more>summary');
  const fits=async(want=3)=>{const f=await page.evaluate(()=>{const b=document.querySelector('#ib-bar'),row=b.querySelector('.scope-filter'),s=b.querySelector('select'),search=b.querySelector('.ib-search-toggle');
   const a=row.getBoundingClientRect(),z=s.getBoundingClientRect(),icon=search.getBoundingClientRect(),els=[...row.querySelectorAll(':scope>button,.ib-more>summary')],rs=els.map(c=>c.getBoundingClientRect()),mid=r=>r.top+r.height/2;
   const apart=(p,q)=>p.right<=q.left+.5||q.right<=p.left+.5||p.bottom<=q.top+.5||q.bottom<=p.top+.5;
   return {ok:row.scrollWidth<=row.clientWidth+1&&document.documentElement.scrollWidth<=innerWidth&&rs.every(r=>r.left>=a.left-.5&&r.right<=a.right+.5&&Math.abs(r.height-s.clientHeight)<.5&&apart(r,z))&&
     z.left>=0&&icon.right<=innerWidth&&[...els,s,search].every(e=>e.scrollWidth<=e.clientWidth+1)&&Math.abs(mid(icon)-mid(z))<.5&&
     apart(icon,z)&&rs.every(r=>r.top>=z.bottom-.5)&&rs.slice(0,-1).every((r,i)=>r.right<=rs[i+1].left),
    chips:row.querySelectorAll(':scope>button').length,text:row.innerText}});
   assert.ok(f.ok,JSON.stringify(f));if(want)assert.equal(f.chips,want,f.text)};
  // a view from the menu: the pill opens it, and the pick shows on the pill
  const pick=async id=>{if(!await page.locator(`#ib-bar .scope-filter>[data-ib-show="${id}"]`).count()){await more().click();await page.locator('#ib-bar .ib-more[open]').waitFor()}await chip(id).click()};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});
  await page.locator('#tab-inbox').evaluate(el=>el.click());
  await item(1).waitFor();await page.locator('.ib-channel').waitFor();
  await item(4).locator('.msg-tick[data-delivery="read"]').waitFor();
  await fits();
  assert.equal(await more().getAttribute('aria-label'),english('More'));assert.equal(await more().getAttribute('aria-haspopup'),'menu');
  assert.equal(await chip('me').locator('small').textContent(),'2');
  assert.equal(await chip('them').locator('small').textContent(),'1');
  // the menu: Snoozed, Done and All, the same as a ⋯ menu elsewhere; a click outside closes it
  await more().click();const menu=page.locator('#ib-bar .ib-more [role=menu]');await menu.waitFor();
  const listed=await menu.locator('[role=menuitemradio]').evaluateAll(b=>b.map(x=>x.dataset.ibShow));
  assert.deepEqual(listed,['snoozed','done','all']);
  assert.ok(await menu.evaluate(m=>{const r=m.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth}),'the menu is on screen');
  // each view's words sit in the middle of its row, on a phone's taller rows too (they once hung at the top)
  const off=await menu.locator('[role=menuitemradio]').evaluateAll(b=>b.map(x=>{const r=document.createRange();r.selectNodeContents(x);const w=r.getBoundingClientRect(),o=x.getBoundingClientRect();return Math.abs(w.top+w.height/2-o.top-o.height/2)}));
  assert.ok(off.every(x=>x<=1.5),'words off the middle of their rows: '+off);
  await shot('menu');{const b=await page.locator('#ib-list').boundingBox();await page.mouse.click(b.x+b.width/2,page.viewportSize().height*.7)}await menu.waitFor({state:'hidden'});
  await shot('inbox');
  await chip('me').click();await item(3).waitFor();assert.equal(await page.locator('#ib-list .ib-item').count(),2);await shot('to-do');
  await pick('them');await item(2).waitFor();assert.equal(await page.locator('#ib-list .ib-item').count(),1);
  assert.equal(await chip('snoozed').locator('small').textContent(),'1');
  // by keyboard: Enter on the pill opens the menu on its first view, the arrows move (and wrap), Escape closes it
  // back on the pill, an arrow on the pill opens it too, and Enter picks: the pill then names the view and keeps the focus
  await more().focus();await page.keyboard.press('Enter');await menu.waitFor();
  const focused=()=>page.evaluate(()=>document.activeElement.dataset.ibShow||document.activeElement.tagName);
  // (the menu takes the focus as it opens, its toggle event: a moment after the key)
  const inMenu=()=>page.waitForFunction(()=>document.activeElement.matches('[role=menuitemradio]'));
  await inMenu();
  // (the picked view has the focus when it's in the menu: Waiting, where the row is short)
  const views=await menu.locator('[role=menuitemradio]').evaluateAll(b=>b.map(x=>x.dataset.ibShow)),first=views.find(id=>id==='them')||views[0],last=views.at(-1);
  assert.equal(await focused(),first);await page.keyboard.press('ArrowDown');assert.equal(await focused(),views[views.indexOf(first)+1]);
  await page.keyboard.press('End');assert.equal(await focused(),last);await page.keyboard.press('ArrowDown');assert.equal(await focused(),views[0]);
  await page.keyboard.press('ArrowUp');assert.equal(await focused(),last);await page.keyboard.press('Home');assert.equal(await focused(),views[0]);
  await page.keyboard.press('Escape');await menu.waitFor({state:'hidden'});assert.equal(await focused(),'SUMMARY');
  assert.equal(await page.locator('#ib-list .ib-item').count(),1,'Escape in the menu leaves the list as it was');
  await page.keyboard.press('ArrowDown');await menu.waitFor();await inMenu();assert.equal(await focused(),first);
  if(first!=='snoozed'){await page.keyboard.press('ArrowDown');assert.equal(await focused(),'snoozed')}
  await page.keyboard.press('Enter');await item(5).waitFor();
  assert.equal(await focused(),'SUMMARY');assert.equal((await more().innerText()).replace(/\s+/g,' '),`${english('Snoozed')} 1 ▾`);
  assert.equal(await more().getAttribute('aria-label'),null);assert.equal(await chip('snoozed').getAttribute('aria-checked'),'true');
  assert.equal(await page.locator('#ib-bar [aria-pressed=true]').count(),0,'no chip shows as picked');
  assert.equal(await item(5).locator('.ib-event').innerText(),english('Snoozed until {}','today 12:00'));
  await fits(0);
  await page.mouse.move(10,100);await shot('snoozed',page.locator('#ib-bar .scope-filter'));
  // opened again, the picked view has the focus
  await page.keyboard.press('Enter');await menu.waitFor();await inMenu();assert.equal(await focused(),'snoozed');await page.keyboard.press('Escape');
  await chip('inbox').click();await item(1).waitFor();assert.equal(await more().getAttribute('aria-label'),english('More'));
  if(mobile){
   // A finger swipes a row (inbox-swipe.js), through the phone's real touch path (CDP touches, timed): a scroll,
   // the touch-action and the click a release makes are the browser's own
   const cdp=await context.newCDPSession(page),t0=Date.now()/1e3;let at=0;
   const touch=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}],timestamp:t0+(at+=.016)});
   // from (x,y) by dx,dy in steps 16 ms apart (a slow drag); ms: the whole move's time instead (a fling); hold: not let go.
   // A fling's touches go out at once, not each after the last one's answer: Chrome on macOS stamps them when they
   // arrive rather than with the time given, and a round trip each on a busy computer made the fling a slow drag
   const drag=async(x,y,dx,dy,{steps=12,ms,hold}={})=>{if(ms)at-=.016-ms/1e3/steps;const sent=[touch('touchStart',x,y)];if(!ms)await sent[0];
    for(let i=1;i<=steps;i++){if(ms)at+=ms/1e3/steps-.016;const move=touch('touchMove',x+dx*i/steps,y+dy*i/steps);if(ms)sent.push(move);else await move}
    if(!hold)sent.push(touch('touchEnd'));await Promise.all(sent)};
   const mid=async id=>{const b=await item(id).boundingBox();return [b.x+b.width/2,b.y+30,b.width]};
   const swiping=()=>page.locator('.ib-swiping').count(),opened=()=>page.locator('#email-dialog[open],#send-dialog[open]').count();
   // the icon in the middle of the uncovered color's height, 24 px in from the row's edge (the grown icon measured unscaled)
   const iconAt=async side=>{const m=await item(1).evaluate(el=>{const r=el.getBoundingClientRect(),i=el.querySelector('.ib-swipe-bg svg'),b=i.getBoundingClientRect(),
     s=new DOMMatrix(getComputedStyle(i).transform).a,cx=(b.left+b.right)/2,half=b.width/s/2;
    return {dy:Math.abs((b.top+b.bottom)/2-(r.top+r.bottom)/2),right:cx-half-r.left,left:r.right-(cx+half)}},side);
    assert.ok(m.dy<.5,`the ${side} icon sits in the middle of the row (${m.dy})`);
    assert.ok(Math.abs(m[side]-24)<.5,`the ${side} icon is 24 px in from the edge (${m[side]})`)};
   await page.evaluate(()=>{self.buzz=0;navigator.vibrate=()=>++self.buzz>0});
   // a press shows no buttons over the words any more
   {const [x,y]=await mid(1);await touch('touchStart',x,y);await touch('touchEnd');await page.locator('#email-dialog[open]').waitFor();
    assert.equal(await item(1).locator('.ib-actions').evaluate(el=>getComputedStyle(el).opacity),'0','a tap shows no row buttons');
    await page.keyboard.press('Escape');await page.locator('#email-dialog[open]').waitFor({state:'detached'})}
   // short of the commit point: back where it was, nothing done, nothing opened
   {const [x,y,w]=await mid(1);await drag(x-60,y,w*.25,0,{hold:1});
    assert.equal(await page.locator('.ib-swiping:not(.ib-swipe-go)').count(),1,'the row follows the finger, short of the commit point');
    await touch('touchEnd');await page.waitForFunction(()=>!document.querySelector('.ib-swiping'));
    assert.equal(await opened(),0,'a swipe opens no conversation');assert.deepEqual(posted,[])}
   // a scroll stays a scroll, and a swipe from the screen's edge is the phone's Back
   {const [x,y,w]=await mid(2);await drag(x,y,14,-120,{hold:1});assert.equal(await swiping(),0,'a vertical move is a scroll');await touch('touchEnd');
    await drag(8,y,w*.7,0,{hold:1});assert.equal(await swiping(),0,'a swipe from the edge is left to the phone');await touch('touchEnd');
    // (it opened the side menu, the app's own edge swipe)
    assert.deepEqual(posted,[]);await page.evaluate(()=>drawerClose());await page.waitForFunction(()=>!drawerIs())}
   // left past the commit point: the clock on amber, then the Later picker; closed without a pick, the row comes back
   {const [x,y,w]=await mid(1);await drag(x+80,y,-w*.5,0,{hold:1});
    assert.equal(await item(1).locator('.ib-swipe-bg').getAttribute('data-kind'),'snooze');
    assert.ok(await item(1).evaluate(el=>el.classList.contains('ib-swipe-go')),'past the commit point');
    assert.equal(await page.evaluate(()=>self.buzz),1,'one tick at the commit point');
    assert.equal(await item(1).locator('.ib-actions').evaluate(el=>getComputedStyle(el).visibility),'hidden','no buttons on a moving row');
    await iconAt('left');
    await shot('swipe-snooze',item(1));await touch('touchEnd');
    await page.locator('#snooze-dialog[open]').waitFor();await page.locator('#snooze-dialog [aria-label="Close picker"]').click();
    await page.waitForFunction(()=>!document.querySelector('.ib-swiping'));assert.equal(await opened(),0)}
   // a fast fling commits short of the commit point too
   // (the release runs the swipe's end at once: the row is on its way out, or the moves the page saw say why not)
   {const [x,y,w]=await mid(1);
    await page.evaluate(()=>{self.seen=[];for(const type of ['pointerdown','pointermove','pointerup'])addEventListener(type,e=>self.seen.push([type,Math.round(e.timeStamp),Math.round(e.clientX)]),{capture:true})});
    await drag(x+80,y,-w*.2,0,{steps:4,ms:40});
    const out=await item(1).evaluate(el=>el.classList.contains('ib-swipe-out')),seen=await page.evaluate(()=>self.seen),span=seen.at(-1)[1]-seen[0][1];
    // Chrome on macOS stamps touches when the page takes them, not with the time sent: on a busy runner the 40 ms fling
    // reached the page over more than twice that, a slow drag by its own stamps, so the row rightly sprang back. There
    // the rest goes on from a swipe past the commit point (the fling itself is checked where the stamps hold)
    if(!out&&span>80){console.log(`the fling reached the page over ${span} ms: not a fling there, skipped`);
     await page.waitForFunction(()=>!document.querySelector('.ib-swiping'));await drag(x+80,y,-w*.5,0)}
    else assert.ok(out,'the fling did not commit: '+JSON.stringify(seen))}
   const preset=page.locator('#snooze-dialog[open]').getByRole('button',{name:english('2 hours')});
   await preset.waitFor();await preset.click();
   await item(1).waitFor({state:'detached'});
   const undo=toast('Snoozed it').getByRole('button',{name:english('Undo')});
   await undo.waitFor();await undo.click();await item(1).waitFor();
   // (Undo's own "Back on the list." gone first, so the shot shows the swipe alone)
   await page.locator('#toast.show').waitFor({state:'detached'});
   // right past the commit point: the check on green, Mark done with its Undo
   {const [x,y,w]=await mid(1);await drag(x-80,y,w*.5,0,{hold:1});
    assert.equal(await item(1).locator('.ib-swipe-bg').getAttribute('data-kind'),'done');
    await iconAt('right');
    await shot('swipe-done',item(1));await touch('touchEnd')}
   await item(1).waitFor({state:'detached'});  }else{
   await item(1).hover();
   await page.waitForFunction(()=>getComputedStyle(document.querySelector('.ib-item .ib-actions')).opacity==='1');
   // the buttons sit where the time was: the name and the preview end before them
   const clear=await item(1).evaluate(el=>{const a=el.querySelector('.ib-actions').getBoundingClientRect().left;
    return ['.ib-who','.ib-what'].map(s=>el.querySelector(s).getBoundingClientRect().right<=a)});
   assert.deepEqual(clear,[true,true],'no words under the hover buttons');
   await shot('row-actions',item(1));
   // The picker opens at the press; its times come when the Machine answers
   let go;const slow=new Promise(r=>go=r),times=async route=>{if(route.request().postData().includes('"times"'))await slow;await route.fallback()};await page.route('**/api/action',times);
   await item(1).getByRole('button',{name:english('Snooze'),exact:true}).click();
   await page.locator('#snooze-dialog[open] .snooze-presets [role=status]').waitFor();go();
   const preset=page.locator('#snooze-dialog[open]').getByRole('button',{name:english('2 hours')});
   await preset.waitFor();await shot('snooze-dialog');await preset.click();
   await item(1).waitFor({state:'detached'});
   const undo=toast('Snoozed it').getByRole('button',{name:english('Undo')});
   await undo.waitFor();await shot('snooze-toast');await undo.click();await item(1).waitFor();
   await item(1).hover();
   await item(1).getByRole('button',{name:english('Mark done'),exact:true}).click();await item(1).waitFor({state:'detached'});
  }
  const done=toast('Marked done').getByRole('button',{name:english('Undo')});
  await done.waitFor();await shot('mark-done-toast');
  await pick('done');await item(1).waitFor();await fits(0);assert.equal((await more().innerText()).replace(/\s+/g,' '),english('Done')+' ▾');await shot('done');
  await chip('inbox').click();await item(2).waitFor();
  await item(2).locator('.ib-row').click();
  const email=page.locator('#send-dialog[open]');await email.locator('.mg-subject').waitFor();
  await shot('open-email');
  await email.locator('.snooze-heading').getByRole('button',{name:english('Mark done'),exact:true}).click();
  await email.waitFor({state:'hidden'});await item(2).waitFor({state:'detached'});
  await done.waitFor();await shot('open-email-mark-done-toast');
  await item(3).locator('.ib-row').click();
  // someone wrote while the read-only window was open: Done is about what it shows by now
  await page.locator('#email-dialog[open] .snooze-heading [data-ib-act=done]').waitFor();
  await page.evaluate(()=>around.set('event=3',{before:[],...around.get('event=3'),after:[{event_id:93}]}));
  const third=page.waitForResponse(r=>r.url().includes('/api/action')&&JSON.parse(r.request().postData()||'{}').args?.event===93);
  await page.locator('#email-dialog[open] .snooze-heading').getByRole('button',{name:english('Mark done'),exact:true}).click();
  await item(3).waitFor({state:'detached'});await third;
  assert.deepEqual(posted,[...mobile?[['times',1]]:[],['times',1],['snooze',1],['undo',1],['done',1],['done',2],['done',93]]);
  assert.deepEqual(errors,[]);
  await context.close();
 }
  // German, with four-figure counts: the row still fits at each width (Waiting behind the pill, or the channel on a line
  // of its own, where it has to), the pill naming a long view too
  state.locale={...state.locale,locale:'de-DE',language:'de'};big=1;
  for(const [width,height] of [[1280,800],[1024,768],[390,844]]){
   rows=structuredClone(messages);rows[4].conversation_state='snoozed';rows[4].snoozed_until=until;
   const mobile=width<900,context=await browser.newContext({viewport:{width,height},hasTouch:mobile,isMobile:mobile,locale:'de-DE',timezoneId:'UTC',reducedMotion:'reduce'});
   await context.clock.setFixedTime(new Date(now));
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
   const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
   const row=()=>page.evaluate(()=>{const b=document.querySelector('#ib-bar'),r=b.querySelector('.scope-filter'),a=r.getBoundingClientRect(),z=b.querySelector('select').getBoundingClientRect();
    return {over:r.scrollWidth-r.clientWidth,page:document.documentElement.scrollWidth-innerWidth,out:[...b.querySelectorAll('.scope-filter>button,summary,select')].filter(e=>{const x=e.getBoundingClientRect(),own=e.tagName==='SELECT';
     return e.scrollWidth>e.clientWidth+1||x.right>innerWidth||x.left<0||!own&&(x.right>a.right+.5||x.left<a.left-.5||!(x.right<=z.left+.5||z.right<=x.left+.5||x.bottom<=z.top+.5||z.bottom<=x.top+.5))}).length,
     chips:r.querySelectorAll(':scope>button').length,text:r.innerText.replace(/\s+/g,' ')}});
   await page.goto(`http://127.0.0.1:${server.address().port}/`);
   await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});await page.locator('#tab-inbox').evaluate(el=>el.click());
   await page.locator('.ib-item').first().waitFor();await page.waitForFunction(()=>document.querySelector('[data-ib-count="me"]')?.textContent==='1234');
   // a count that grows in place (a fresh load) past the row folds it, as a first drawing does
   await page.evaluate(()=>{const c=ib.counts;ib.counts={};ib.fold=0;ibBar();ib.counts=c;for(const e of document.querySelectorAll('[data-ib-count]'))e.textContent='1234'});
   await page.waitForFunction(()=>{const r=document.querySelector('#ib-bar .scope-filter');return r.scrollWidth<=r.clientWidth},null,{timeout:5000});
   for(const view of ['inbox','snoozed']){
    if(view!=='inbox'){await page.locator('#ib-bar .ib-more>summary').click();await page.locator(`[data-ib-show="${view}"]`).click();await page.locator('#ib-bar summary.ib-on').waitFor()}
    const r=await row();assert.ok(r.over<=1&&r.page<=0&&!r.out,`${width} ${view}: ${JSON.stringify(r)}`);
    assert.ok(r.chips>=1,`${width}: ${r.text}`)}
   assert.match(await page.locator("#ib-bar summary").innerText(),/Zurückgestellt\s+1234/);
   assert.deepEqual(errors,[]);await context.close()}
  console.log('inbox actions dashboard ok');
 }finally{await browser?.close();server.close()}
}
