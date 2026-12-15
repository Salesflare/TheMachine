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
  // Over an open window the toast is on top of it, not behind it; once that closes, at its usual place again
  await page.evaluate(()=>toast('That draft changed.',true));await shown(page);
  const over=await page.evaluate(()=>{const t=document.querySelector('#toast'),r=t.getBoundingClientRect();return {open:t.matches(':popover-open'),top:r.top,mid:(r.left+r.right)/2,width:innerWidth}});
  assert.ok(over.open&&over.top>=0&&over.top<40&&Math.abs(over.mid-over.width/2)<10,`${width}: the toast shows over the dialog ${JSON.stringify(over)}`);
  await toastOnTop(page,'That draft changed.');
  if(shots)await page.screenshot({path:`${shots}/toast-dialog-${width}.png`});
  // A second window opened over the first while it shows: still on top; that one closed, over the first; all closed,
  // at its usual place with its button back
  await page.evaluate(()=>document.querySelector('#snooze-dialog').showModal());await toastOnTop(page,'That draft changed.');
  await page.evaluate(()=>document.querySelector('#snooze-dialog').close());await toastOnTop(page,'That draft changed.');
  await page.evaluate(()=>document.querySelector('#send-dialog').close());await page.waitForFunction(()=>!document.querySelector('#toast').popover);
  assert.ok(await page.locator('#toast [data-bug-report]').isVisible(),`${width}: Report a bug is back`);
  // and a toast that was there before a window opens
  await page.evaluate(()=>{toast('Saved.');document.querySelector('#send-dialog').showModal()});await toastOnTop(page,'Saved.');
  await page.evaluate(()=>{document.querySelector('#send-dialog').close();toast('Saved.')});await shown(page);
  assert.ok(await page.evaluate(()=>{const t=document.querySelector('#toast');return !t.popover&&t.getBoundingClientRect().top>innerHeight/2}),`${width}: and at the bottom without one`);
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('toast lift dashboard ok');
}finally{await browser?.close();server.close()}
