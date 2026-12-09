import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Reactions in the message viewer (dashboard/events-reactions.js, machine/reactions.py): never a bubble or a mail of
// their own. In a WhatsApp group each sits as a badge on the lower corner of the message it reacts to (left on the
// owner's, right on others'), grouped with counts, the latest per person (a changed one replaces theirs, one taken
// back is gone), and the badge opens to who put which. One on a message not shown is one short line. An email's
// reaction (Gmail's) is a badge under the mail it reacts to. Originals come from the real service (fixture() in
// tests/test_reactions.py, made-up names). REACTIONS_SHOTS=dir saves screenshots at 390 and 1440, light and dark.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_reactions as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),dashboard=await dashboardPage(),shots=process.env.REACTIONS_SHOTS;
const byEvent=Object.fromEntries(Object.values(data).map(v=>[String(v.event_id),v]));
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/originals'){const v=byEvent[url.searchParams.get('event')];res.end(JSON.stringify(v?{originals:v.originals,around:v.around}:{originals:[]}));return}
 if(url.pathname==='/api/email'){res.end(JSON.stringify({html:''}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'dark'],[1440,900,'light']];
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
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
  // Milo's message: Sasha's 👍 changed to 😂, and Kit's ❤️, as one badge with counts, on its lower right corner
  const milo=box.locator('.convo-say',{hasText:'Me! 10:00'}),badge=milo.locator('.msg-rx');
  // (in the order of each person's latest)
  assert.equal(await badge.locator('summary').innerText(),'❤️ 1 😂 1');
  assert.equal(await badge.locator('summary').getAttribute('title'),'Kit Navarro ❤️, Sasha Brook 😂');
  const [b,m]=await rects(milo);
  assert.ok(b.y+b.height>m.y+m.height&&b.y<m.y+m.height,'the badge sits on the bubble\'s lower edge');
  assert.ok(b.x+b.width<=m.x+m.width&&b.x+b.width>m.x+m.width-40,'on its right corner');
  // the owner's message: Kit's 👍 taken back, Milo's 🙌 stays; its badge on the lower left corner
  const mine=box.locator('.convo-turn.me .convo-say'),own=mine.locator('.msg-rx');
  assert.equal(await own.locator('summary').innerText(),'🙌');
  const [ob,om]=await rects(mine);
  assert.ok(ob.x>=om.x&&ob.x<om.x+40,'on its left corner');
  assert.equal(await box.locator('.msg-rx').count(),2);
  // the badge opens to who put which
  await badge.locator('summary').click();
  assert.deepEqual(await badge.locator('p span').allInnerTexts(),['❤️ Kit Navarro','😂 Sasha Brook']);
  assert.ok(await badge.locator('p').isVisible());
  await shot('group-open');await badge.locator('summary').click();
  // a reaction to a message not shown: one short line, never the whole text again
  assert.deepEqual(await box.locator('.convo-day span[translate]').allInnerTexts(),['Kit Navarro reacted 🎉 to: Booked the wall for the whole group on Saturday morning, se…']);
  assert.ok(await box.evaluate(n=>n.closest('dialog').scrollWidth<=n.closest('dialog').clientWidth+1),'no sideways scroll');
  await shot('group');
  // An email: the reaction is a badge under the mail, not a mail of its own
  await open('email');await box.locator('.email-text').first().waitFor();
  assert.equal(await box.locator('details.email-near').count(),0);
  assert.doesNotMatch(await box.innerText(),/reacted via Gmail/);
  assert.equal(await box.locator('.email-main .msg-rx summary, [data-msg="0"] .msg-rx summary').first().innerText(),'👍');
  await shot('email');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('reactions dashboard ok');
}finally{await browser?.close();server.close()}
