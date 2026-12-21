import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {writeFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');
const en=await readCatalog('en');

// Reactions in the message viewer (dashboard/events-reactions.js, machine/reactions.py): never a bubble or a mail of
// their own. In a WhatsApp group each sits as a badge on the lower corner of the message it reacts to (right on the
// owner's, left on others', as WhatsApp has it), grouped with counts, the latest per person (a changed one replaces
// theirs, one taken back is gone), and the badge opens to who put which. One on a message not shown is one short
// line. An email's reaction (Gmail's) is a badge under the mail it reacts to. Originals come from the real service (fixture() in
// tests/test_reactions.py, made-up names). REACTIONS_SHOTS=dir saves screenshots at 390 and 1440, light and dark.
const root=new URL('../',import.meta.url);
const py=`import json,sys,tempfile
sys.path[:0]=['.','tests']
import test_reactions as r
from machine.web.serving import dashboard_files
with tempfile.TemporaryDirectory() as folder:
    page, scripts = dashboard_files('fixture', 'owner', '/')
    print(json.dumps([json.loads(r.dump(folder)), page, scripts]))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8',maxBuffer:1<<24});
assert.equal(run.status,0,run.stderr);
const [data,served,scripts]=JSON.parse(run.stdout),preview=process.env.REACTIONS_PREVIEW_HOST,
 dashboard=preview?await dashboardPage():served,shots=process.env.REACTIONS_SHOTS;
const byEvent=Object.fromEntries(Object.values(data).map(v=>[String(v.event_id),v]));
let calls=[],failNext=false;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),script=url.pathname.slice(1);
 if(Object.hasOwn(scripts,script)){res.setHeader('Content-Type','text/javascript');res.end(scripts[script]);return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');const sample=url.searchParams.get('fixture');
  res.end(!preview?dashboard:Object.hasOwn(data,sample)?dashboard.replace('</body>',
   '<script>addEventListener("load",()=>openEvent("'+data[sample].event_id+'","Preview"))</script></body>'):
   '<meta name="viewport" content="width=device-width"><title>Reaction preview</title><h1>Reaction preview</h1>'+
   '<p>Made-up messages. Nothing is sent.</p><ul><li><a href="?fixture=group">WhatsApp</a><li><a href="?fixture=slack">Slack</a>'+
   '<li><a href="?fixture=mail_send">Gmail</a></ul>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/session'){res.end('{"csrf":"fixture"}');return}
 if(url.pathname==='/api/originals'){const v=byEvent[url.searchParams.get('event')];res.end(JSON.stringify(v?{originals:v.originals,around:v.around}:{originals:[]}));return}
 if(url.pathname==='/api/email'){res.end(JSON.stringify({html:url.searchParams.get('event')==='9002'?'<p>Here is the quote for the fair.</p>':''}));return}
 if(url.pathname==='/api/action'){let body='';for await(const chunk of req)body+=chunk;
  const request=JSON.parse(body);if(request.action==='message_react'){calls.push(request.args);if(failNext){failNext=false;res.writeHead(400);res.end(JSON.stringify({error:'Reaction refused'}));return}}}
 res.end('{}')});
await new Promise(r=>server.listen(preview?Number(process.env.REACTIONS_PREVIEW_PORT):0,preview||'127.0.0.1',r));
if(preview)await new Promise(resolve=>server.once('close',resolve));
const errors=[],alignment=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[1440,700,'dark']]:[[390,844,'dark'],[1440,900,'light']];
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},hasTouch:width<500,colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>typeof openEvent==='function');
  const box=page.locator('#email-content');
  const open=async k=>{await page.evaluate(ev=>{const d=document.querySelector('#email-dialog');if(d.open)d.close();return openEvent(String(ev),'x')},data[k].event_id);
   await box.locator('.convo-say,.email-text,.email').first().waitFor()};
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  // A message's badge and its bubble, read in one frame: on a phone the viewer still slides in (~250 ms) when the
  // badge appears, and two boundingBox() calls caught it at two places, the badge's corner up to 40 px off its bubble's
  const rects=say=>say.evaluate(n=>[n.querySelector('.msg-rx'),n].map(e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}}));
  // A WhatsApp group: five messages as bubbles, never "Reacted ..." as one
  await open('group');await box.locator('.msg-rx').first().waitFor();
  assert.deepEqual(await box.locator('.convo-say .convo-said').allInnerTexts(),['Who is in for Saturday?','Me! 10:00 at the usual wall?','Count me in','I can drive']);
  assert.doesNotMatch(await box.locator('.convo-say').allInnerTexts().then(t=>t.join('\n')),/Reacted/);
  // Milo's message: Sasha's 👍 changed to 😂, and Kit's ❤️, as one badge with counts, on its lower left corner
  const milo=box.locator('.convo-say',{hasText:'Me! 10:00'}),badge=milo.locator('.msg-rx');
  // (in the order of each person's latest)
  assert.equal(await badge.locator('summary').innerText(),'❤️ 1 😂 1');
  assert.equal(await badge.locator('summary').getAttribute('title'),'Kit Navarro ❤️, Sasha Brook 😂');
  const [b,m]=await rects(milo);
  assert.ok(b.y+b.height>m.y+m.height&&b.y<m.y+m.height,'the badge sits on the bubble\'s lower edge');
  assert.ok(b.x>=m.x&&b.x<m.x+40,'on its left corner');
  // the owner's message: Kit's 👍 taken back, Milo's 🙌 stays; its badge on the lower right corner, as WhatsApp has it
  const mine=box.locator('.convo-turn.me .convo-say'),own=mine.locator('.msg-rx');
  assert.equal(await own.locator('summary').innerText(),'🙌');
  const [ob,om]=await rects(mine);
  assert.ok(ob.x+ob.width<=om.x+om.width&&ob.x+ob.width>om.x+om.width-40,'on its right corner');
  // with room under it before the next bubble
  const next=await mine.evaluate(n=>{const s=n.closest('.convo-turn').nextElementSibling;return s&&s.getBoundingClientRect().top});
  if(next!=null)assert.ok(next-(ob.y+ob.height)>=4,'the next bubble stays clear of the badge');
  assert.equal(await box.locator('.msg-rx').count(),2);
  // the badge opens to who put which
  await badge.locator('summary').click();
  assert.deepEqual(await badge.locator('p span').allInnerTexts(),['❤️ Kit Navarro','😂 Sasha Brook']);
  assert.ok(await badge.locator('p').isVisible());
  await shot('group-open');await badge.locator('summary').click();
  // a reaction to a message not shown: one short line, never the whole text again
  assert.deepEqual(await box.locator('.convo-day span[translate]').allInnerTexts(),[
   catalogText(en,'{} reacted {} to “{}”','Kit Navarro','🎉','Booked the wall for the whole group on Saturday morning, se…')]);
  assert.ok(await box.evaluate(n=>n.closest('dialog').scrollWidth<=n.closest('dialog').clientWidth+1),'no sideways scroll');
  await shot('group');
  // An email: the reaction is a badge under the mail, not a mail of its own
  await open('email');await box.locator('.email-text').first().waitFor();
  assert.equal(await box.locator('details.email-near').count(),0);
  assert.doesNotMatch(await box.innerText(),/reacted via Gmail/);
  assert.equal(await box.locator('.email-main .msg-rx summary, [data-msg="0"] .msg-rx summary').first().innerText(),'👍');
  await shot('email');
  const picker=page.locator('.rx-menu'),tests=[['group','Me! 10:00','WhatsApp'],['slack','draft designs','Slack'],['mail_send','quote for the fair','Gmail']];
  for(const [key,label,channel] of tests){
   await open(key);calls=[];
   const parent=key==='mail_send'?box.locator('.email[data-msg="0"]'):box.locator('.convo-say',{hasText:label}).first();
   const trigger=parent.locator('.rx-open');
   await trigger.waitFor({state:'attached'});
   const event=await trigger.getAttribute('data-rx-event'),settled=()=>page.waitForFunction(id=>!rxBusy.has(id),event);
   if(key==='mail_send')await parent.locator('iframe').waitFor();
   await quiet(page);
   const openPicker=async()=>{
    if(width>=1440)await parent.hover();
    else {
     await parent.scrollIntoViewIfNeeded();await quiet(page);
     const cdp=await context.newCDPSession(page);
     const {x,y}=await parent.evaluate(e=>{const frame=e.querySelector('iframe');if(frame){const r=frame.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+22}}
      const r=e.getBoundingClientRect(),x=r.x+r.width/2;
      for(let y=r.y+15;y<Math.min(r.bottom,innerHeight-30);y+=8)
       if(e.contains(document.elementFromPoint(x,y))&&!document.elementFromPoint(x,y).closest('button,a,summary'))return {x,y};
      return {x,y:r.y+r.height/2}});
     const touchEvents=await page.evaluateHandle(()=>{
      const seen=[],types=['pointerdown','pointerup','pointercancel','scroll','contextmenu'],controller=new AbortController();
      for(const type of types)document.addEventListener(type,e=>seen.push([type,e.pointerType,e.target?.className]),{capture:true,signal:controller.signal});
      return {seen,controller}});
     await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});
     try{await picker.waitFor({timeout:4500})}
     catch(error){throw Error(`${channel} long press at ${x},${y}: ${JSON.stringify(await touchEvents.evaluate(a=>a.seen))}`,{cause:error})}
     finally{await touchEvents.evaluate(a=>a.controller.abort());await touchEvents.dispose()}
     await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
     await cdp.detach()
    }
    await picker.waitFor();
   };
   const before=await parent.locator('.msg-rx').count()?await rects(parent):null;
   if(channel==='Gmail')assert.equal(before,null);
   await shot(channel+'-before');
   await openPicker();
   const [m,p]=await Promise.all([parent.boundingBox(),picker.boundingBox()]);
   assert.ok(p.x>=m.x-1&&p.x+p.width<=m.x+m.width+1,'the picker fits the message width');
   const after=before?await rects(parent):null;
   if(before)for(const axis of ['x','y'])assert.ok(Math.abs(before[0][axis]-before[1][axis]-after[0][axis]+after[1][axis])<0.6,'the picker does not move the badge');
   if(shots)alignment.push({channel,width,height,scheme,picker:p,message:m,before,after});
   await shot(channel+'-picker');
   if(channel==='Slack'&&width===1440){
    await picker.getByRole('button',{name:'Thumbs up',exact:true}).evaluate(b=>b.click());
    assert.equal(calls.length,0,'only a trusted tap or key can send');
    await picker.getByRole('button',{name:'More reactions'}).press('Enter');
    assert.ok(await picker.getByRole('button',{name:'Thinking',exact:true}).isVisible());
   }
   await picker.getByRole('button',{name:'Thumbs up',exact:true}).click();
   await parent.locator('.msg-rx summary').filter({hasText:'👍'}).waitFor();
   await page.waitForFunction(()=>!document.querySelector('.rx-menu')||!document.querySelector('.rx-menu').matches(':popover-open'));
   await settled(); // the badge changes before the send finishes; the next choice must wait for the request
   await shot(channel+'-sent');
   if(channel==='Gmail'){
    await trigger.waitFor({state:'hidden'});assert.equal(calls.length,1);
    await shot('Gmail-delivered-no-recall');
    continue
   }
   await trigger.focus();await trigger.press('Enter');
   await picker.getByRole('button',{name:'Thumbs up',exact:true}).click();
   await parent.locator('.msg-rx summary').filter({hasText:'👍'}).waitFor({state:'detached'});
   await settled();
   await shot(channel+'-removed');
   failNext=true;await trigger.focus();await trigger.press('Enter');
   await picker.getByRole('button',{name:'Heart',exact:true}).click();
   await parent.locator('.rx-error').filter({hasText:'Reaction refused'}).waitFor();
   assert.deepEqual(calls.map(({emoji,previous})=>[emoji,previous]),[['👍',''],['','👍'],['❤️','']]);
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 if(shots)await writeFile(`${shots}/alignment.json`,JSON.stringify(alignment,null,2));
 console.log('reactions dashboard ok');
}finally{await browser?.close();server.close()}
