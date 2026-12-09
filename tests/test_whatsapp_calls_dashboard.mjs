import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// WhatsApp calls in a chat's thread (dashboard/events-message-call.js, machine/sources/whatsapp.call_events): each a
// bubble on its caller's side, a phone in a circle (orange when missed), "Voice call · 19 sec", "Missed voice call" or
// "Voice call · No answer", then its time. No call button, no Reply on a call. Originals come from the real service
// (dump() in tests/test_whatsapp_calls.py, made-up names). CALLS_SHOTS=dir saves screenshots at 390, light and dark.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_whatsapp_calls as c
with tempfile.TemporaryDirectory() as folder:
    print(c.dump(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),dashboard=await dashboardPage(),shots=process.env.CALLS_SHOTS;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/brand/logos/mono/phone.svg'){res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL('dashboard/logos/mono/phone.svg',root)));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify(url.searchParams.get('event')===String(data.event_id)?{originals:data.originals,around:data.around}:{originals:[]}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of shots?['light','dark']:['dark']){
  const context=await browser.newContext({viewport:{width:390,height:844},colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>typeof openEvent==='function');
  const box=page.locator('#email-content');
  await page.evaluate(ev=>openEvent(String(ev),'x'),data.event_id);await box.locator('.convo-call-ico').first().waitFor();
  const calls=box.locator('.convo-say:has(.convo-call-ico)');
  assert.deepEqual((await calls.allInnerTexts()).map(s=>s.replace(/\s+/g,' ').trim()),['Voice call · 19 sec 11:00','Missed voice call 11:10','Voice call · No answer 11:20']);
  assert.deepEqual(await calls.evaluateAll(n=>n.map(x=>!!x.closest('.convo-turn.me'))),[false,false,true],'on the caller\'s side');
  const [ok,missed]=await calls.locator('.convo-call-ico').evaluateAll(n=>n.slice(0,2).map(i=>getComputedStyle(i).color));
  assert.notEqual(ok,missed,'a missed call\'s phone stands out');
  assert.equal(await calls.locator('.convo-call-ico').first().evaluate(i=>getComputedStyle(i).borderRadius),'50%');
  assert.doesNotMatch(await box.innerText(),/Call back|Tap to call/);
  assert.equal(await box.locator('.convo-say:has(.convo-call-ico) button').count(),0);
  assert.ok(await box.evaluate(n=>n.closest('dialog').scrollWidth<=n.closest('dialog').clientWidth+1),'no sideways scroll');
  assert.match(await calls.locator('.convo-call-ico').first().evaluate(i=>getComputedStyle(i,'::after').maskImage||getComputedStyle(i,'::after').webkitMaskImage),/brand\/logos\/mono\/phone\.svg/,'the phone mark');
  await page.waitForFunction(()=>document.getAnimations().every(a=>a.playState!=='running'));
  if(shots)await page.screenshot({path:`${shots}/calls-390x844-${scheme}.png`});
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('whatsapp calls dashboard ok');
}finally{await browser?.close();server.close()}
