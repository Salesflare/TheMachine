import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The last check's details under the head's "Checked 16:11" (todos-check.js checkSlot) close with a tap at every width,
// also once a new check starts while they are open: the head then says the robot's line, and that line stays the
// toggle, so the panel never stays open with nothing to close it. Closed, it stays closed when the check ends.
// Made-up names; nothing is sent.
const dashboard=await dashboardPage();
const NOW=Date.parse('2026-11-09T16:20:00Z'),at=m=>new Date(NOW+m*6e4).toISOString();
const mail={at:at(-9),read:2,counts:{email:2},todos:0,held:0,held_until:null,more:0,threads:[
 {from:'Robin Vale',subject:'Re: Trial seats',source:'email',kind:'gmail.message',event:11,why:'Only cc’d'},
 {from:'Yara Oak',subject:'Re: Coffee',source:'email',kind:'gmail.message',event:12,why:'Already set'}]};
let check={reviewed:at(-9),waiting:0};
const state=()=>({suggestions:[{id:'a1'.repeat(8),title:'Answer about API limits',body:'',status:'prepared',scope:'work',created_at:at(-10),event_ids:[1]}],
 promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{last_completed:at(-9)},review_runs:[],review_live:{runs:[]},
 connectors:[{id:'work-gmail',service:'gmail',email:'pat@example.com'}],check,mail_check:mail,
 locale:{locale:'en-GB',region:'GB',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-GB',languages:{en:'English'},saveable:true}});
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900]]){
  check={reviewed:at(-9),waiting:0};
  const context=await browser.newContext({viewport:{width,height},locale:'en-GB',timezoneId:'UTC'});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  const opener=page.locator('#page-head [data-check-open]'),panel=page.locator('#head-panel');
  await opener.waitFor();
  await opener.click();await page.locator('#head-panel .mc-list').waitFor();
  // A check starts while the details are open: the robot's line shows, and it still closes them
  check={reviewed:at(-9),waiting:0,reading:true};await page.evaluate(()=>refresh());
  await page.waitForFunction(()=>/Snooping|Rummaging/.test(document.querySelector('#page-head #head-check')?.textContent||''));
  assert.equal(await opener.count(),1,`${width}: the open details keep their toggle while a check runs`);
  assert.equal(await opener.getAttribute('aria-expanded'),'true');
  assert.match((await opener.innerText()).trim(),/Snooping|Rummaging/,`${width}: the toggle says the robot's line`);
  // on screen, and its tap area reaches past its line (the head's buttons' ::after)
  const box=await opener.boundingBox();assert.ok(box.x>=0&&box.x+box.width<=width,`${width}: on screen ${JSON.stringify(box)}`);
  assert.ok(await page.evaluate(([x,y])=>!!document.elementFromPoint(x,y)?.closest('[data-check-open]'),[box.x+box.width/2,box.y-6]),`${width}: tap area above the line`);
  await opener.click();
  assert.equal(await panel.isHidden(),true,`${width}: a tap closes the details while a check runs`);
  // Closed, it stays closed through the rest of the check and once it ends; the head goes back to its own line
  await page.evaluate(()=>refresh());assert.equal(await panel.isHidden(),true,`${width}: stays closed`);
  assert.equal(await page.locator('#page-head span.hc-open, #page-head [data-check-open]').count(),0,`${width}: no toggle while closed and busy`);
  check={reviewed:at(-1),waiting:0};await page.evaluate(()=>refresh());
  await page.waitForFunction(()=>/Checked/.test(document.querySelector('#page-head [data-check-open]')?.textContent||''));
  assert.equal(await panel.isHidden(),true,`${width}: stays closed after the check`);
  assert.equal(await opener.getAttribute('aria-expanded'),'false');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok: the last check\'s details close with a tap, also while a check runs');
}finally{await browser?.close();server.close()}
