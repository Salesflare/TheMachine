import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir} from 'node:fs/promises';
import {join} from 'node:path';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What Spam cleanup moved to spam by itself (machine/routines/spam_auto.py), on its card under Routines (dashboard/routines-more.js):
// folded, with how many are in spam; each says who, the subject and why, opens its mail without images from the web, and has Not
// spam, which puts it back. A sender's words are text, never markup.
//   SHOTS=<folder> saves it at 390 and 1440, light and dark.
const SHOTS=process.env.SHOTS;if(SHOTS)await mkdir(SHOTS,{recursive:true});
const dashboard=await dashboardPage(),now=new Date().toISOString(),ID='a1'.repeat(16),posts=[];
const row=(event,from,title,why,back=false)=>({event,from,title,why,at:now,back});
const start=()=>[row(31,'Rank Rockets <b>SEO</b>','Page one on Google in 30 days, guaranteed, for your company','Cold sales pitch'),row(32,'Parcel Desk','Your parcel is on hold','Phishing'),
 row(33,'Lead Lists','Last chance: 10,000 verified leads','Marked as spam before'),row(34,'Kim Vale','A question about your prices','Cold sales pitch',true)];
let moved=start();
const all=()=>JSON.stringify({suggested:[],trying:[],templates:[],routines:[{id:ID,name:'Spam cleanup',template:'spam',instructions:'Find spam from unknown senders since the last run. Move what is surely spam to my spam folder.',
 rule:{unit:'hour',n:1},anchor:'2026-11-09',at:'07:30',state:'on',next_due:'2026-11-16',moved,runs:[{id:'r1',state:'ready',started_at:now,result:'Moved 2 spam emails.'}]}]});
const state=()=>({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/routines'){res.end(all());return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify({originals:[{kind:'email',event_id:32,from:'Parcel Desk <desk@parcel.example>',to:'owner@example.com',occurred_at:now,title:'Your parcel is on hold',body:'Pay the fee today.',reply:'reply'}]}));return}
 if(req.method==='POST'&&body){const b=JSON.parse(body);posts.push(b);
  if(b.action==='spam_back'){moved=moved.map(x=>x.event===b.args.event?{...x,back:true}:x);res.end(all());return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440])for(const scheme of SHOTS?['light','dark']:['light']){moved=start();posts.length=0;
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme,timezoneId:'Europe/Brussels',...(width<500?{isMobile:true,hasTouch:true,deviceScaleFactor:2}:{})});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(SHOTS)await page.screenshot({path:join(SHOTS,`${name}-${width}-${scheme}.png`)})};
  await page.goto('http://127.0.0.1:'+server.address().port+'/#routines');
  const list=page.locator('.rt-moved');await list.waitFor();
  assert.equal(await list.locator('summary').innerText(),'Moved to spam · 3');
  assert.equal(await list.locator('ul').isVisible(),false);await shot('folded');
  assert.match(await page.locator('#routines-view .fine').first().innerText(),/Spam cleanup moves obvious spam/);
  await list.locator('summary').click();
  assert.equal(await list.locator('li').count(),4);
  assert.equal(await list.locator('li b').first().innerText(),'Rank Rockets <b>SEO</b>');
  assert.match(await list.locator('li small').nth(1).innerText(),/^Phishing · /);
  assert.equal(await list.locator('li').nth(3).locator('.ghost').count(),0);await shot('open');
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,'nothing wider than the screen');
  for(const b of await list.locator('li>.ghost').all()){const x=await b.boundingBox(),r=await b.evaluate(e=>{const q=e.closest('article').getBoundingClientRect();return q.right});assert.ok(x.x+x.width<=r,'the button is in the card')}
  await list.locator('[data-rt-notspam="33"]').click();
  await page.waitForFunction(()=>document.querySelector('.rt-moved summary')?.textContent.includes('· 2'));
  assert.deepEqual(posts.filter(p=>p.action).map(p=>[p.action,p.args]).filter(p=>/spam|routine/.test(p[0])),[['spam_back',{event:33}]]);
  assert.equal(await list.locator('ul').isVisible(),true,'it stays open');await shot('back');
  await page.locator('.toast').first().waitFor({state:'hidden'}).catch(()=>{});await list.locator('[data-rt-moved="32"]').click();
  await page.getByText('Pay the fee today.').waitFor();await shot('mail');
  // there, Not spam is the main button, and Reply a quiet one; it closes the mail
  const bar=page.locator('#email-content .ed-actions');assert.equal(await bar.locator('button.primary').innerText(),'Not spam');assert.equal(await bar.locator('button.ghost[data-reply]').innerText(),'Reply');
  posts.length=0;await bar.locator('button.primary').click();await page.locator('#email-dialog').waitFor({state:'hidden'});assert.deepEqual(posts.filter(p=>p.action==='spam_back').map(p=>p.args),[{event:32}]);
  await page.waitForFunction(()=>document.querySelector('.rt-moved summary')?.textContent.includes('· 1'));assert.match(await page.locator('#toast').innerText(),/Back in your inbox/);
  // one already back has no Not spam
  await list.locator('[data-rt-moved="34"]').click();await page.getByText('Pay the fee today.').waitFor();assert.equal(await page.locator('#email-content [data-rt-notspam]').count(),0);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('spam moved: ok');
