import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Reactions in Chat (machine/app/chat_reactions.py, mcReact in dashboard/events-react-picker.js): the picker of the message viewer on The Machine's
// lines, a badge on both sides, and in the same box a line's time, Copy and Delete. Made-up messages. REACTION_SHOTS=dir saves pictures at 390 and 1440, light and dark.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),shots=process.env.REACTION_SHOTS,at=new Date(Date.now()-60000).toISOString();
const LINES=[{who:'owner',via:'app',text:'The hall for the offsite is booked!'},{who:'owner',via:'app',text:'And we got the contract too',react:['🎉',at]},
 {who:'owner',via:'app',text:'Who still has to answer?'},{who:'machine',via:'app',text:'Only **Avery**. I asked again this morning, and there is a to-do for Thursday if nothing came by then.',react:['❤️',at]},
 {who:'owner',via:'telegram',text:'Is the train booked?'},{who:'machine',via:'telegram',text:'Yes, two seats on the 8:12.'}].map((l,i)=>({id:i+1,ident:'line-'+i,at,...l}));
let lines,on=true,rev=0,refuse=false;const reacted=[];
function posted(r,json,res){if(r.action==='main_chat_remove'){lines=lines.filter(l=>l.id!==r.args.id);rev++;json({ok:true});return true}if(r.action!=='main_chat_react')return false;reacted.push(r.args);if(refuse){res.statusCode=400;json({error:'Couldn’t change the reaction.'});return true}
 const now=new Date().toISOString();lines=lines.map(l=>l.id===r.args.id?{...l,react:[r.args.emoji,now]}:l);rev++;json({ok:true,at:now});return true}
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const p=new URL(req.url,'http://fixture.invalid').pathname;
 const json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(p==='/api/session')return json({csrf:'c'.repeat(64),cache_scope:SCOPE});
 if(p==='/api/status')return json({main_chat:true,robot_at_work:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
 if(p==='/api/events')return json([]);
 if(p==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='main_chat_view'){const mark='m'+rev;return json(r.args?.mark===mark?{same:true,mark}:{lines:on?lines:lines.map(({react,...l})=>l),...(on?{reactions:true}:{}),older:!!process.env.REACTION_SHOTS,todos:{},thinking:false,working:null,mark})}}
 if(p==='/api/action'&&posted(JSON.parse(body||'{}'),json,res))return;
 if(p.startsWith('/brand/')){const file=await readFile(brandFile(p)).catch(()=>null);if(!file)res.statusCode=404;if(p.endsWith('.svg'))res.setHeader('Content-Type','image/svg+xml');res.end(file||'');return}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const [width,colorScheme] of shots?[[390,'light'],[390,'dark'],[1440,'light'],[1440,'dark']]:[[390,'dark'],[1440,'light']]){
 const phone=width<600,context=await browser.newContext({viewport:{width,height:phone?844:900},isMobile:phone,hasTouch:phone,colorScheme,reducedMotion:'reduce',locale:'en-US',serviceWorkers:'block',deviceScaleFactor:shots?2:1}),page=await context.newPage();await context.grantPermissions(['clipboard-read','clipboard-write'],{origin:base.slice(0,-1)});
 page.on('pageerror',e=>errors.push(e.message));
 lines=LINES;on=true;rev++;reacted.length=0;
 const badge=n=>page.$eval(`#mc-log [data-line="${n}"]`,e=>e.querySelector('[data-rx-badge]')?.textContent.trim()||''),has=(n,text)=>page.waitForFunction(([n,text])=>(document.querySelector(`#mc-log [data-line="${n}"] [data-rx-badge]`)?.textContent||'').includes(text),[n,text]),
  gone=n=>page.waitForFunction(n=>!document.querySelector(`#mc-log [data-line="${n}"] [data-rx-badge]`),n),
  open=async n=>{const b=page.locator(`#mc-log [data-line="${n}"] .bubble`);await page.waitForSelector(`#mc-log [data-line="${n}"] .rx-open`,{state:'attached'});if(!phone)await b.click();else{const r=await b.boundingBox(),touch=await context.newCDPSession(page),p={x:r.x+40,y:r.y+r.height/2};
   await touch.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[p]});await page.waitForSelector('.rx-menu');await touch.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})}
   await page.waitForSelector('.rx-menu')};
 await page.goto(base+'#chat');await page.waitForSelector('#mc-log [data-line="6"]');await has(2,'🎉');await has(4,'❤️');
 const sides=await page.evaluate(()=>[2,4].map(n=>{const row=document.querySelector(`#mc-log [data-line="${n}"]`),b=row.querySelector('[data-rx-badge]').getBoundingClientRect(),u=row.querySelector('.bubble').getBoundingClientRect();return [u.right-b.right,b.left-u.left,b.top-u.bottom]}));
 assert.ok(sides[0][0]>=0&&sides[0][0]<20,'The Machine’s on their message stands at its right: '+sides[0]);assert.ok(sides[1][1]>=0&&sides[1][1]<20,'theirs at the left: '+sides[1]);
 const box=()=>page.evaluate(()=>{const m=document.querySelector('.rx-menu');if(!m)return null;const r=m.getBoundingClientRect(),row=m.querySelector('.rx-line').getBoundingClientRect();return {emojis:m.querySelectorAll('[aria-pressed]').length,inside:r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,below:[...m.querySelectorAll('[data-emoji]')].every(b=>b.getBoundingClientRect().bottom<=row.top+1),row:[...m.querySelector('.rx-line').children].map(e=>e.tagName==='TIME'?'time':e.textContent)}}),
  clear=n=>page.evaluate(n=>{const m=document.querySelector('.rx-menu').getBoundingClientRect(),b=document.querySelector(`#mc-log [data-line="${n}"] .bubble`).getBoundingClientRect();return m.bottom<=b.top||m.top>=b.bottom},n),
  press=async n=>{const b=page.locator(`#mc-log [data-line="${n}"] .bubble`);await(phone?b.tap():b.click())},shut=()=>page.waitForFunction(()=>!document.querySelector('.rx-menu'));
 await page.waitForSelector('#mc-log .rx-open',{state:'attached'});
 // A press on one of their own: only the time, Copy and Delete. The first and the last line too, whole on the screen and never over the line itself
 for(const [n,emojis] of [[1,0],[6,5],[4,5]]){await press(n);await page.waitForSelector('.rx-menu');assert.deepEqual(await box(),{emojis,inside:true,below:true,row:['time','Copy text','Delete message']},'line '+n);assert.ok(await clear(n),'line '+n+' stays in sight');
  if(shots&&n===1)await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}-own.png`});await page.keyboard.press('Escape');await shut()}
 // A point at a line opens nothing by itself; a second click, or one elsewhere, shuts it
 if(!phone){await page.hover('#mc-log [data-line="6"] .bubble');await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));assert.equal(await page.locator('.rx-menu').count(),0);await press(6);await press(6);await shut();await press(6)}else await press(6);
 await(phone?page.touchscreen.tap(width/2,90):page.mouse.click(width-20,90));await shut();
 await open(6);
 if(shots)await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}.png`});
 // Drawn again while the picker is open: the choice still counts
 await page.evaluate(()=>{mc.pick=6;mcPaint()});
 await page.click('.rx-menu [data-emoji="👍"]');await has(6,'👍');
 await page.waitForFunction(()=>mc.d.lines[5].react?.[0]==='👍');assert.deepEqual(reacted,[{id:6,emoji:'👍'}]);
 if(shots){await page.mouse.move(5,5);await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}-after.png`})}
 // Another one takes its place, the same one again takes it back
 await open(6);await page.click('.rx-menu [data-emoji="😂"]');await has(6,'😂');await page.waitForFunction(()=>mc.d.lines[5].react?.[0]==='😂');
 await open(6);await page.click('.rx-menu [data-emoji="😂"]');await gone(6);await page.waitForFunction(()=>mc.d.lines[5].react?.[0]==='');
 assert.deepEqual(reacted.slice(1),[{id:6,emoji:'😂'},{id:6,emoji:''}]);
 // Refused: it goes back to what it was
 refuse=true;await open(4);await page.click('.rx-menu [data-emoji="👍"]');await page.waitForSelector('#mc-log [data-line="4"] .rx-error:not(:empty)');assert.match(await badge(4),/❤️/);refuse=false;
 // Added in Telegram: it shows here
 lines=lines.map(l=>l.id===6?{...l,react:['🔥',new Date(Date.now()+1000).toISOString()]}:l);rev++;await page.evaluate(()=>mcPoll());await has(6,'🔥');
 // The one picked is marked and can be taken back in words; a tap on the badge opens the box as well, also once the page drew itself again. Then one taken back in Telegram goes here too
 const tap=s=>phone?page.tap(s):page.click(s),line6='#mc-log [data-line="6"] ',react=emoji=>{lines=lines.map(l=>l.id===6?{...l,react:[emoji,new Date(Date.now()+2000).toISOString()]}:l);rev++;return page.evaluate(()=>mcPoll())};
 reacted.length=0;await tap(line6+'[data-rx-badge] summary');await page.waitForSelector('.rx-menu .rx-back');assert.equal(await page.locator(line6+'details[open]').count(),0);
 assert.deepEqual(await page.$$eval('.rx-menu [aria-pressed=true]',a=>a.map(e=>e.dataset.emoji)),['🔥'],'also one that is not among the first five');
 const mark=await page.evaluate(()=>['true','false'].map(x=>getComputedStyle(document.querySelector(`.rx-menu [aria-pressed=${x}]`)).backgroundColor));assert.notEqual(mark[0],mark[1]);
 if(shots)await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}-chosen.png`});
 await tap(line6+'[data-rx-badge] summary');await shut();
 await tap(line6+'[data-rx-badge] summary');await page.waitForSelector('.rx-menu');await page.evaluate(()=>{mc.pick=6;mcPaint()});await tap('.rx-menu .rx-back');await gone(6);await page.waitForFunction(()=>mc.d.lines[5].react?.[0]==='');
 assert.deepEqual(reacted,[{id:6,emoji:''}]);await press(6);await page.waitForSelector('.rx-menu');assert.equal(await page.locator('.rx-menu .rx-back').count(),0);
 await tap('.rx-menu [data-emoji="👍"]');await has(6,'👍');await page.waitForFunction(()=>mc.d.lines[5].react?.[0]==='👍');await react('');await gone(6);await react('🔥');await has(6,'🔥');
 // Copy: its words without their markup, one of The Machine's and one of their own
 for(const [n,words] of [[4,LINES[3].text.replaceAll('**','')],[2,LINES[1].text]]){await press(n);await(phone?page.tap('[data-rx-copy]'):page.click('[data-rx-copy]'));await page.locator('#toast',{hasText:'Copied.'}).waitFor();await shut();assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),words)}
 // Off: no reactions, and the box has only the time, Copy and Delete. With the keyboard alone, and the box for words has the focus after it
 on=false;rev++;await page.evaluate(()=>mcPoll());await page.waitForFunction(()=>!document.querySelector('#mc-log [data-rx-badge]'));
 await press(6);{const {emojis,row}=await box();assert.deepEqual([emojis,row],[0,['time','Copy text','Delete message']])}if(shots)await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}-off.png`});await page.keyboard.press('Escape');await shut();
 await page.focus('#mc-log [data-line="6"] .rx-open');await page.keyboard.press('Enter');await page.waitForSelector('.rx-menu [data-rx-copy]:focus');await page.keyboard.press('Enter');await page.waitForSelector('#mc-log [data-line="6"] .rx-open:focus');assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),LINES[5].text);
 await page.keyboard.press('Enter');await page.waitForSelector('.rx-menu [data-rx-copy]:focus');await page.keyboard.press('Tab');await page.waitForSelector('.rx-menu [data-rx-delete]:focus');await page.keyboard.press('Enter');
 await page.waitForFunction(()=>!document.querySelector('#mc-log [data-line="6"]'));assert.equal(await page.evaluate(()=>document.activeElement.id),'mc-input');
 await press(1);await(phone?page.tap('[data-rx-delete]'):page.click('[data-rx-delete]'));await page.waitForFunction(()=>!document.querySelector('#mc-log [data-line="1"]'));await shut();assert.deepEqual(lines.map(l=>l.id),[2,3,4,5]);
 await context.close()}
 assert.deepEqual(errors,[])}
finally{await browser.close();server.close()}
console.log('ok');
