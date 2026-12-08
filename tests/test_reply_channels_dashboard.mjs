import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Reply and Follow up open the reply window on every channel The Machine sends on (email, WhatsApp, LinkedIn,
// Telegram, Signal, Teams, Intercom, Slack), from an Inbox row and from the message viewer: the window's title says
// which, and the conversation shows over the box (events-reply-context.js), the box still in reach on a phone with its
// keyboard open. A row the owner wrote last reads "You: ..." and offers Follow up. Answers come from the real handlers
// (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server, so nothing is ever sent.
// REPLY_CHANNELS_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
assert.deepEqual(new Set(rows.map(r=>r.channel)),new Set(['email','whatsapp','linkedin','telegram','signal','teams','intercom','slack']),'every channel');
assert.ok(rows.some(r=>r.mine)&&rows.some(r=>!r.mine),'both Reply and Follow up');
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.REPLY_CHANNELS_SHOTS;
let actions=[],posted=[],refuse=false;
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);actions.push(b.action);
  // the window only: Draft it for me and Send are never pressed here
  const a=b.action==='message_reply'&&!b.args?.draft&&!refuse&&data.reply[b.args?.event];
  if(!a){res.statusCode=400;res.end(JSON.stringify({error:refuse?'This message can’t be answered from here':'Not in this test'}));return}res.end(JSON.stringify(a));return}
 if(req.method==='POST'){posted.push(url.pathname)}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'dark'],[1440,900,'light']];
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),ctx=win.locator('#send-ctx'),viewer=page.locator('#email-dialog');
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  const shut=sel=>page.evaluate(s=>{const d=document.querySelector(s);if(d?.open)d.close()},sel);
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  const list=page.locator('#conversations .ib-item');
  await page.waitForFunction(n=>document.querySelectorAll('#conversations .ib-item').length===n,rows.length,{timeout:8000}).catch(async e=>{
   throw new Error(`${e.message}\n${errors.join('\n')}\n${(await page.locator('#conversations').innerHTML()).slice(0,1500)}`)});
  await shot('inbox');
  // a row the owner wrote last reads as theirs, with Follow up; every other row Reply
  for(const [i,r] of rows.entries()){const item=list.nth(i);
   assert.equal(await item.locator('.ib-what').innerText(),r.mine?`You: ${r.what}`:r.what,r.kind);
   assert.notEqual(await item.locator('.ib-who').innerText(),'Unknown sender',r.kind);
   assert.equal(await item.locator('[data-ib-reply]').innerText(),r.mine?'Follow up':'Reply',r.kind)}
  // the window and the conversation over its box, opened from where it was pressed
  const opened=async(r,where)=>{await win.locator('#send-ctx :is(.convo-say,.email)').first().waitFor();
   assert.equal(await win.locator('#send-title').innerText(),r.mine?'Follow up':'Reply',`${r.kind} from ${where}`);
   assert.match(await win.locator('#send-head').innerText(),new RegExp(data.reply[r.id].to.split(' <')[0]),r.kind);
   const said=await ctx.innerText(),last=data.originals[`event=${r.id}`].originals[0];
   assert.ok(said.includes(String(last.body||'').split(':').at(-1).trim().slice(0,20)),`${r.kind}: the message answered shows over the box`);
   const [c,b]=await page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-rich:not([hidden]) [contenteditable],#send-body-label:not([hidden])>#send-body')].map(e=>{const x=e.getBoundingClientRect();return {top:x.top,bottom:x.bottom,h:x.height}}));
   assert.ok(c.bottom<=b.top&&b.h>=36&&b.bottom<=height&&c.h>=(r.channel==='email'?1:2)*b.h,`${r.kind}: the box is under the conversation, in view: ${JSON.stringify([c,b])}`)};
  for(const r of rows){
   actions=[];await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   if(['whatsapp','email','slack'].includes(r.channel))await shot(`inbox-${r.channel}`);
   await shut('#send-dialog');await page.waitForFunction(()=>!document.querySelector('#send-ctx'),null,{timeout:3000});  // it goes with the window
   // the same from the message viewer
   await list.nth(rows.indexOf(r)).locator('.ib-row').click();const b=viewer.locator('[data-reply]');await b.waitFor();
   assert.equal(await b.innerText(),r.mine?'Follow up':'Reply',r.kind);await b.click();await opened(r,'the viewer');
   if(r.channel==='slack')await shot('viewer-slack');
   await shut('#send-dialog');await shut('#email-dialog');
   assert.deepEqual(actions,['message_reply','message_reply'],`${r.kind}: only the window was asked for, twice`)}
  // a phone's keyboard takes half the screen: the box stays in reach under a shorter conversation
  if(width<=560){const r=rows.find(x=>x.channel==='whatsapp');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   await page.setViewportSize({width,height:430});await page.waitForFunction(()=>document.querySelector('#send-dialog').getBoundingClientRect().bottom<=430);
   const [c,b]=await page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-body')].map(e=>{const x=e.getBoundingClientRect();return {top:x.top,bottom:x.bottom,h:x.height}}));
   assert.ok(c.h>=60&&b.h>=36&&b.bottom<=430,`keyboard open: ${JSON.stringify([c,b])}`);await shot('keyboard-whatsapp');
   await shut('#send-dialog');await page.setViewportSize({width,height})}
  // a long chat opens on its newest, and scrolling up reads older ones (as the viewer's Show earlier), what was in view
  // staying put; its box is a chat app's, a line that grows as it's typed in, the conversation taking the rest
  {const r=rows.find(x=>x.channel==='telegram');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   const atEnd=()=>ctx.evaluate(e=>e.scrollHeight-e.scrollTop-e.clientHeight<2);
   assert.ok(await atEnd(),'it opens on the newest');assert.ok(await ctx.evaluate(e=>e.scrollHeight>e.clientHeight),'more than fits: it scrolls');
   await shot('chat-long');
   // (a tall window reads older ones at once while nothing scrolls yet)
   const had=await ctx.locator('.convo-said',{hasText:/^Planning note 1$/}).count();
   await ctx.evaluate(e=>{e.scrollTop=0});await ctx.locator('.convo-said',{hasText:/^Planning note 1$/}).waitFor();
   if(!had)assert.ok(await ctx.evaluate(e=>e.scrollTop>40),'what was in view stays in view');
   assert.ok(data.originals[Object.keys(data.originals).find(q=>q.startsWith(`event=${r.id}&before=`))],'its older page came from the real handler');
   const size=()=>page.evaluate(()=>[document.querySelector('#send-ctx'),document.querySelector('#send-body')].map(e=>e.getBoundingClientRect().height));
   const [c0,b0]=await size();assert.ok(b0<64&&c0>3*b0,`a chat's box is a line, the conversation has the rest: ${[c0,b0]}`);
   await win.locator('#send-body').fill(Array(40).fill('A line of the reply').join('\n'));
   const [,b1]=await size();assert.ok(b1>b0&&b1<=height*.4+1,`it grows, to 40% of the screen at most: ${[b0,b1]}`);
   await shut('#send-dialog')}
  // an email's box is a mail app's: several lines from the start
  {const r=rows.find(x=>x.channel==='email');await list.nth(rows.indexOf(r)).locator('[data-ib-reply]').click();await opened(r,'the Inbox');
   const h=await win.locator('#send-rich-body').evaluate(e=>e.getBoundingClientRect().height);assert.ok(h>=150,`an email's box: ${h}`);
   await shut('#send-dialog')}
  // when the window can't open, it says why in the window itself, over the viewer (a toast would sit behind it)
  {await list.nth(0).locator('.ib-row').click();const b=viewer.locator('[data-reply]');await b.waitFor();refuse=true;await b.click();
   await page.waitForFunction(()=>document.querySelector('#send-dialog').open&&/can’t be answered/.test(document.querySelector('#send-error').textContent));
   assert.ok(await win.locator('#send-editor').isHidden()&&await win.locator('#send-confirm').isHidden(),'nothing to write or send');
   assert.equal(await win.locator('#send-cancel').innerText(),'Close');
   assert.ok(await page.evaluate(()=>{const e=document.querySelector('#send-error').getBoundingClientRect();return document.elementFromPoint(e.left+4,e.top+4)?.id==='send-error'}),'it is on top, not behind the viewer');
   await shot('reply-error');refuse=false;await shut('#send-dialog');await shut('#email-dialog')}
  await context.close();
 }
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a window changes nothing');
 console.log('reply channels dashboard ok');
}finally{await browser?.close();server.close()}
