import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {toastOnTop} from './toast-seen.mjs';
const {chromium}=await import('./browser.mjs');

// The toast never covers buttons (a card's actions at the bottom of the screen, the chat box), on a phone or a desktop:
// it moves just above them, or to the top under the bar when buttons fill the bottom of the screen, and back down for
// the next one when nothing is in the way. The send
// confirm (Confirm / Edit / Cancel) is a bottom sheet on a phone, like the other editors.
const dashboard=await dashboardPage();
const shots=process.env.SHOTS||'';
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 res.setHeader('Content-Type','application/json');res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
const rect=(page,sel)=>page.evaluate(s=>{const r=document.querySelector(s).getBoundingClientRect();return {top:r.top,bottom:r.bottom,left:r.left,right:r.right,width:r.width}},sel);
const shown=page=>page.waitForFunction(()=>{const t=document.querySelector('#toast');return t.classList.contains('show')&&getComputedStyle(t).opacity==='1'});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440]){
  const phone=width<600,context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone}),page=await context.newPage();
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>typeof toast==='function');
  // Placement must not wait for a frame: a throttled frame can otherwise leave the visible toast over buttons.
  if(phone){await page.evaluate(()=>toast('Initial.'));await shown(page);const fit=await page.evaluate(()=>{const native=requestAnimationFrame;window.requestAnimationFrame=()=>0;
   const d=document.createElement('div');d.id='instant-bar';d.style.cssText='position:fixed;left:0;right:0;bottom:10px;display:flex;padding:0 16px';
   d.innerHTML='<button style="flex:1;height:44px">Do it</button>';document.body.append(d);
   try{toast('Saved.');const t=document.querySelector('#toast').getBoundingClientRect(),b=d.getBoundingClientRect();return t.bottom<=b.top}
   finally{window.requestAnimationFrame=native;d.remove()}});assert.equal(fit,true,'toast placement does not depend on the next animation frame')}
  // A row of buttons where the toast would go, like an open card's actions
  await page.evaluate(()=>{const d=document.createElement('div');d.id='bar';d.style.cssText='position:fixed;left:0;right:0;bottom:10px;display:flex;gap:8px;padding:0 16px;z-index:1';
   d.innerHTML='<button style="flex:1;height:44px">Do it</button><button style="flex:1;height:44px">Snooze</button>';document.body.append(d);toast('Handed off. The to-do shows how it goes.')});
  await shown(page);const t=await rect(page,'#toast'),bar=await rect(page,'#bar');
  assert.ok(t.bottom<=bar.top,`${width}: the toast sits above the buttons ${JSON.stringify({t,bar})}`);
  if(shots)await page.screenshot({path:`${shots}/toast-lift-${width}.png`});
  // Buttons filling the bottom of the screen (a card with its Why chips, note and Decline): the toast goes to the top
  if(width<1024){await page.evaluate(()=>{const d=document.querySelector('#bar');d.style.cssText+=';flex-direction:column;height:360px;gap:4px';d.innerHTML=Array.from({length:7},(_,i)=>`<button style="height:44px">B${i}</button>`).join('');toast('Declined. They see your note.')});
   await shown(page);await page.waitForTimeout(250);const t2=await rect(page,'#toast'),bar2=await rect(page,'#bar'),top=await rect(page,'#topbar');
   assert.ok(t2.bottom<=bar2.top&&t2.top>=top.bottom-1&&t2.top<844*.5,`${width}: near the top, under the bar ${JSON.stringify({t2,bar2,top})}`);
   if(shots)await page.screenshot({path:`${shots}/toast-top-${width}.png`});
   // A card right under the top bar: the toast covers neither its header line, its title nor its buttons
   await page.evaluate(()=>{const a=document.createElement('article');a.className='card';a.id='topcard';a.style.cssText=`position:fixed;left:16px;right:16px;top:${document.querySelector('#topbar').getBoundingClientRect().bottom+4}px;z-index:1;margin:0`;
    a.innerHTML='<div class="meta"><div class="card-badges"><span class="chip scope">Work</span></div><span>3 hours ago</span></div><h3>Rotate the shared webhook secret</h3><p>A short body line.</p><button>Do it</button>';document.body.append(a);toast('Declined. They see your note.')});
   await shown(page);await page.waitForTimeout(250);const t3=await rect(page,'#toast'),over=await page.evaluate(t=>[...document.querySelectorAll('#topcard>.meta,#topcard>h3,#topcard>p,#topcard button,#bar button')].filter(e=>{const r=e.getBoundingClientRect();return r.bottom>t.top&&r.top<t.bottom}).map(e=>e.textContent),t3);
   assert.deepEqual(over,[],`${width}: the toast covers no header line, title or button`);
   if(shots)await page.screenshot({path:`${shots}/toast-card-${width}.png`});await page.evaluate(()=>document.querySelector('#topcard').remove())}
  // Nothing in the way: back at its usual place, the same gap from the screen's edge as above a bar (below). The page is
  // short here: on a phone its footer reaches the bottom, and the toast sits above that
  await page.evaluate(()=>{document.querySelector('#bar').remove();toast('Saved.')});await shown(page);await page.waitForTimeout(250);
  const again=await rect(page,'#toast'),GAP=16,floor=await page.evaluate(()=>{const f=document.querySelector('.site-footer').getBoundingClientRect();return f.top<innerHeight&&f.bottom>=innerHeight-2?f.top:innerHeight});
  assert.equal(Math.round(floor-again.bottom),GAP,`${width}: back at the bottom (${floor})`);
  // What sits at the bottom: the page footer scrolled into view, a chat-like bar (a bordered box in a padded sticky bar),
  // a pill floating over the bottom: the toast overlaps none, and sits the same gap above its drawn edge every time
  const gapAbove=async(edge,setup,label)=>{await page.evaluate(setup);await page.evaluate(()=>toast('Marked done.',false,'1234567890abcdef'));await shown(page);
   // placed at once, and placed the same once the page has drawn (the second lift)
   await page.evaluate(()=>toastLift(document.querySelector('#toast')));
   const t=await rect(page,'#toast'),e=await rect(page,edge);assert.equal(Math.round(e.top-t.bottom),GAP,`${width} ${label}: ${GAP}px above it ${JSON.stringify({t,e})}`);
   if(shots)await page.screenshot({path:`${shots}/toast-${label}-${width}.png`})};
  await gapAbove('.site-footer',()=>{const s=document.createElement('div');s.id='spacer';s.style.height='2000px';document.querySelector('main').append(s);scrollTo(0,document.documentElement.scrollHeight)},'footer');
  await page.evaluate(()=>{document.querySelector('#spacer').remove();scrollTo(0,0)});
  await gapAbove('#cbox',()=>{const d=document.createElement('div');d.id='cbar';d.style.cssText='position:fixed;left:0;right:0;bottom:0;padding:14px 16px 20px;background:inherit;z-index:1';
   d.innerHTML='<div id="cbox" style="border:1px solid #888;border-radius:22px;padding:12px;display:flex"><textarea style="flex:1;border:0"></textarea><button>Send</button></div>';document.body.append(d)},'chatbar');
  await page.evaluate(()=>document.querySelector('#cbar').remove());
  await gapAbove('#pill',()=>{document.querySelector('.site-footer').style.display='none';const b=document.createElement('button');b.id='pill';b.textContent='Update ready';b.style.cssText='position:fixed;left:50%;bottom:18px;transform:translateX(-50%);width:200px;height:36px';document.body.append(b)},'pill');
  await page.evaluate(()=>{document.querySelector('#pill').remove();document.querySelector('.site-footer').style.display=''});
  // The send confirm: a bottom sheet on a phone
  await page.evaluate(()=>{const d=document.querySelector('#send-dialog');d.showModal()});
  const d=await rect(page,'#send-dialog');
  if(phone){assert.equal(Math.round(d.width),width,'full width');assert.ok(Math.abs(d.bottom-844)<2,'at the bottom')}
  else assert.ok(d.width<width-100,'desktop: a centered dialog');
  if(shots)await page.screenshot({path:`${shots}/send-sheet-${width}.png`});
  // Over an open window the toast is on top of it, not behind it, and its button works there: before, during and after
  // one, over a second one, when the window redraws, and once they close (an Undo is never lost)
  await page.evaluate(()=>{document.querySelector('#send-dialog').close();window.undone=0;
   window.say=(text,undo)=>{toast(text);clearTimeout(toastTimer);toastTimer=setTimeout(()=>document.querySelector('#toast').classList.remove('show'),30000);if(undo){const b=document.createElement('button');b.type='button';b.textContent='Undo';b.onclick=()=>{undone++};document.querySelector('#toast').append(' ',b)}};
   window.win=(id,open)=>{const d=document.querySelector(id);open?d.showModal():d.close()}});
  const undo=page.locator('#toast button',{hasText:'Undo'}),home=()=>page.waitForFunction(()=>{const t=document.querySelector('#toast');return t.parentNode.matches('main')&&!t.popover}),
   pressed=async what=>{const n=await page.evaluate(()=>undone);await undo.click({timeout:3000});assert.equal(await page.evaluate(()=>undone),n+1,`${width} ${what}: Undo works`)};
  for(const act of [true,false]){const seen=async(text,what)=>{await toastOnTop(page,text);assert.equal(await undo.count(),act?1:0);if(act)await pressed(what)};
   await page.evaluate(act=>{say('Before.',act);win('#send-dialog',true)},act);await seen('Before.','a window opened after it');
   await page.evaluate(()=>win('#send-dialog',false));await home();await seen('Before.','that window closed');
   await page.evaluate(act=>{win('#send-dialog',true);say('During.',act)},act);await seen('During.','it came over the window');
   if(shots&&act)await page.screenshot({path:`${shots}/toast-dialog-${width}.png`});
   await page.evaluate(()=>win('#snooze-dialog',true));await seen('During.','a second window');
   await page.evaluate(()=>win('#snooze-dialog',false));await page.waitForFunction(()=>document.querySelector('#toast').parentNode.id==='send-dialog');await seen('During.','the second closed');
   await page.evaluate(()=>win('#send-dialog',false));await home();await seen('During.','both closed');
   await page.evaluate(act=>{win('#send-dialog',true);win('#send-dialog',false);say('After.',act)},act);await home();await seen('After.','after one');
   // a window that draws itself again with the toast in it
   await page.evaluate(act=>{const d=document.createElement('dialog');d.id='redrawn';document.body.append(d);d.innerHTML='<p>One</p>';d.showModal();say('Kept.',act);d.innerHTML='<p>Two</p>'},act);
   await seen('Kept.','the window redrew');await page.evaluate(()=>{win('#redrawn',false);document.querySelector('#redrawn').remove()});await home();await seen('Kept.','the redrawn one closed')}
  // gone by itself while a window is open: nothing of it stays there
  await page.evaluate(()=>{win('#send-dialog',true);toast('Short.')});await page.waitForFunction(()=>!document.querySelector('#toast').classList.contains('show'));
  await page.evaluate(()=>win('#send-dialog',false));await home();
  // an error stays at least 6 s, also a short one
  const stays=await page.evaluate(()=>{const own=window.setTimeout,ms=[];window.setTimeout=(f,n,...a)=>{ms.push(n);return own(f,n,...a)};try{toast('Open it again.',true)}finally{window.setTimeout=own}return Math.max(...ms)});
  assert.ok(stays>=6000,`${width}: an error stays ${stays} ms`);
  // its button looks the same in every window (that shows: one on a hidden page draws nothing): no window's own button style reaches it
  const looks=await page.evaluate(()=>{const b=()=>{const x=document.querySelector('#toast button'),c=getComputedStyle(x);return ['paddingTop','paddingLeft','marginTop','marginLeft','borderTopWidth','backgroundColor','fontWeight','minHeight','boxShadow','textDecorationLine','display','position'].map(k=>k+': '+c[k]).join('; ')+'; wide: '+(x.offsetWidth>innerWidth/2)};
   say('Same.',true);const own=b(),other=[];for(const d of document.querySelectorAll('dialog[id]')){d.showModal();const is=b();if(d.offsetWidth&&is!==own)other.push(d.id+' '+is);d.close()}return {own,other}});
  assert.deepEqual(looks.other,[],`${width}: the button's look at home: ${looks.own}`);await home();
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('toast lift dashboard ok');
}finally{await browser?.close();server.close()}
