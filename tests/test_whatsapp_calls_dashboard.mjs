import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// WhatsApp calls in a chat's thread (dashboard/events-message-call.js, machine/sources/whatsapp.call_events), in the
// reply window a chat opens in and in the viewer when it can't be answered: each a bubble on its caller's side, a phone
// in a circle (orange when missed) beside two lines, "Voice call" over "19 sec" ("Missed voice call" alone, "No answer"
// for one the owner made), its time at the bottom right. Spaced as text bubbles are; no call button, no "Tap to call".
// Originals and the reply window come from the real handlers (dump() in tests/test_whatsapp_calls.py, made-up names); a
// stand-in server, so nothing is ever sent. CALLS_SHOTS=dir saves screenshots at 390 and 1440, light and dark.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_whatsapp_calls as c
with tempfile.TemporaryDirectory() as folder:
    print(c.dump(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),dashboard=await dashboardPage(),shots=process.env.CALLS_SHOTS;
let noReply=false;  // as a chat that can't be answered: the viewer
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`dashboard/logos/mono/${mark[1]}.svg`,root)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/originals'){const mine=url.searchParams.get('event')===String(data.event_id)&&!url.searchParams.get('before');
  res.end(JSON.stringify(mine?{originals:data.originals.map(o=>noReply?{...o,reply:null}:o),around:data.around}:{originals:[]}));return}
 if(req.method==='POST'&&url.pathname==='/api/action'){let s='';for await(const c of req)s+=c;const b=JSON.parse(s||'{}');
  // the window only: Draft it for me and Send are never pressed here
  if(b.action==='message_reply'&&!b.args?.draft){res.end(JSON.stringify(data.reply));return}
  res.statusCode=400;res.end('{"error":"Not in this test"}');return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
const look=async(page,box,where)=>{
 const calls=box.locator('.convo-say:has(.convo-call)');
 assert.deepEqual((await calls.allInnerTexts()).map(s=>s.replace(/\s+/g,' ').trim()),['Voice call 19 sec 11:00','Missed voice call 11:10','Voice call No answer 11:20'],where);
 assert.deepEqual(await calls.evaluateAll(n=>n.map(x=>!!x.closest('.convo-turn.me'))),[false,false,true],`${where}: on the caller's side`);
 const [ok,missed]=await calls.locator('.convo-call-ico').evaluateAll(n=>n.slice(0,2).map(i=>getComputedStyle(i).color));
 assert.notEqual(ok,missed,`${where}: a missed call's phone stands out`);
 assert.equal(await calls.locator('.convo-call-ico').first().evaluate(i=>getComputedStyle(i).borderRadius),'50%');
 assert.match(await calls.locator('.convo-call-ico').first().evaluate(i=>getComputedStyle(i,'::after').maskImage||getComputedStyle(i,'::after').webkitMaskImage),/brand\/logos\/mono\/phone\.svg/,'the phone mark');
 // two lines, the circle centered against both, the time at the bottom right
 for(const b of await calls.elementHandles()){const g=await b.evaluate(s=>{const r=e=>e.getBoundingClientRect(),i=r(s.querySelector('.convo-call-ico')),l=r(s.querySelector('.convo-call>span')),t=r(s.querySelector('.convo-t')),o=r(s);
   return {mid:Math.abs((i.top+i.bottom)/2-(l.top+l.bottom)/2),timeBottom:o.bottom-t.bottom,timeRight:o.right-t.right,timeLow:t.bottom>=l.bottom-2}});
  assert.ok(g.mid<=2,`${where}: the circle centered on its lines (${g.mid})`);assert.ok(g.timeLow&&g.timeBottom<=10&&g.timeRight<=14,`${where}: the time at the bottom right ${JSON.stringify(g)}`)}
 // a turn's call bubbles spaced as its text bubbles
 const gaps=await box.evaluate(b=>[...b.querySelectorAll('.convo-turn')].flatMap(t=>{const s=[...t.querySelectorAll(':scope>.convo-say')];return s.slice(1).map((x,i)=>Math.round(x.getBoundingClientRect().top-s[i].getBoundingClientRect().bottom))}));
 assert.ok(gaps.length&&gaps.every(g=>g===gaps[0]&&g>=2),`${where}: one gap between bubbles ${gaps}`);
 assert.doesNotMatch(await box.innerText(),/Call back|Tap to call/);
 assert.equal(await calls.locator('button').count(),0)};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'dark'],[1440,900,'light']]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>typeof openEvent==='function');
  const still=()=>page.waitForFunction(()=>document.getAnimations().every(a=>a.playState!=='running'));
  // a chat that can be answered: its reply window, where calls are seen
  noReply=false;
  await page.evaluate(ev=>openEvent(String(ev),'x'),data.event_id);
  const ctx=page.locator('#send-dialog #send-ctx');await ctx.locator('.convo-call-ico').first().waitFor();
  await look(page,ctx,`reply ${width}`);
  assert.ok(await page.evaluate(()=>{const d=document.querySelector('#send-dialog');return d.scrollWidth<=d.clientWidth+1}),'no sideways scroll');
  await still();if(shots)await page.screenshot({path:`${shots}/calls-${width}x${height}-${scheme}.png`});
  await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#send-dialog')?.open);
  // one that can't: the viewer, its head the chat's, no empty mark slot
  noReply=true;
  await page.evaluate(ev=>openEvent(String(ev),'x'),data.event_id);
  const box=page.locator('#email-content');await box.locator('.convo-call-ico').first().waitFor();
  await look(page,box,`viewer ${width}`);
  assert.ok(await page.evaluate(()=>{const d=document.querySelector('#email-dialog');return d.scrollWidth<=d.clientWidth+1}),'no sideways scroll');
  await still();if(shots)await page.screenshot({path:`${shots}/calls-viewer-${width}x${height}-${scheme}.png`});
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('whatsapp calls dashboard ok');
}finally{await browser?.close();server.close()}
