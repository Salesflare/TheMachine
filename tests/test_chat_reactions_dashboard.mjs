import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Reactions in Chat (machine/app/chat_reactions.py, mcReact in dashboard/events-react-picker.js): the picker of the message viewer on The Machine's
// lines, a badge on both sides. Made-up messages. REACTION_SHOTS=dir saves pictures at 390 and 1440, light and dark.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),shots=process.env.REACTION_SHOTS,at=new Date(Date.now()-60000).toISOString();
const LINES=[{who:'owner',via:'app',text:'The hall for the offsite is booked!'},{who:'owner',via:'app',text:'And we got the contract too',react:['🎉',at]},
 {who:'owner',via:'app',text:'Who still has to answer?'},{who:'machine',via:'app',text:'Only Avery. I asked again this morning, and there is a to-do for Thursday if nothing came by then.',react:['❤️',at]},
 {who:'owner',via:'telegram',text:'Is the train booked?'},{who:'machine',via:'telegram',text:'Yes, two seats on the 8:12.'}].map((l,i)=>({id:i+1,ident:'line-'+i,at,...l}));
let lines,on=true,rev=0,refuse=false;const reacted=[];
function posted(r,json,res){if(r.action!=='main_chat_react')return false;reacted.push(r.args);if(refuse){res.statusCode=400;json({error:'Couldn’t change the reaction.'});return true}
 const now=new Date().toISOString();lines=lines.map(l=>l.id===r.args.id?{...l,react:[r.args.emoji,now]}:l);rev++;json({ok:true,at:now});return true}
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const p=new URL(req.url,'http://fixture.invalid').pathname;
 const json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(p==='/api/session')return json({csrf:'c'.repeat(64),cache_scope:SCOPE});
 if(p==='/api/status')return json({main_chat:true,robot_at_work:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
 if(p==='/api/events')return json([]);
 if(p==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='main_chat_view'){const mark='m'+rev;return json(r.args?.mark===mark?{same:true,mark}:{lines:on?lines:lines.map(({react,...l})=>l),...(on?{reactions:true}:{}),older:false,todos:{},thinking:false,working:null,mark})}}
 if(p==='/api/action'&&posted(JSON.parse(body||'{}'),json,res))return;
 if(p.startsWith('/brand/')){const file=await readFile(brandFile(p)).catch(()=>null);if(!file)res.statusCode=404;if(p.endsWith('.svg'))res.setHeader('Content-Type','image/svg+xml');res.end(file||'');return}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const [width,colorScheme] of shots?[[390,'light'],[390,'dark'],[1440,'light'],[1440,'dark']]:[[390,'dark'],[1440,'light']]){
 const phone=width<600,context=await browser.newContext({viewport:{width,height:phone?844:900},isMobile:phone,hasTouch:phone,colorScheme,reducedMotion:'reduce',locale:'en-US',serviceWorkers:'block',deviceScaleFactor:shots?2:1}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));
 lines=LINES;on=true;rev++;reacted.length=0;
 const badge=n=>page.$eval(`#mc-log [data-line="${n}"]`,e=>e.querySelector('[data-rx-badge]')?.textContent.trim()||''),has=(n,text)=>page.waitForFunction(([n,text])=>(document.querySelector(`#mc-log [data-line="${n}"] [data-rx-badge]`)?.textContent||'').includes(text),[n,text]),
  gone=n=>page.waitForFunction(n=>!document.querySelector(`#mc-log [data-line="${n}"] [data-rx-badge]`),n),
  open=async n=>{const b=page.locator(`#mc-log [data-line="${n}"] .bubble`);if(!phone)await b.hover();else{const r=await b.boundingBox(),touch=await context.newCDPSession(page),p={x:r.x+40,y:r.y+r.height/2};
   await touch.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[p]});await page.waitForSelector('.rx-menu');await touch.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})}
   await page.waitForSelector('.rx-menu')};
 await page.goto(base+'#chat');await page.waitForSelector('#mc-log [data-line="6"]');await has(2,'🎉');await has(4,'❤️');
 assert.equal(await page.locator('#mc-log .you .rx-open').count(),0,'nothing to press on their own');
 const sides=await page.evaluate(()=>[2,4].map(n=>{const row=document.querySelector(`#mc-log [data-line="${n}"]`),b=row.querySelector('[data-rx-badge]').getBoundingClientRect(),u=row.querySelector('.bubble').getBoundingClientRect();return [u.right-b.right,b.left-u.left,b.top-u.bottom]}));
 assert.ok(sides[0][0]>=0&&sides[0][0]<20,'The Machine’s on their message stands at its right: '+sides[0]);assert.ok(sides[1][1]>=0&&sides[1][1]<20,'theirs at the left: '+sides[1]);
 await open(6);
 if(shots)await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}.png`});
 // Drawn again while the picker is open: the choice still counts
 await page.evaluate(()=>{mc.pick=6;mcPaint()});
 assert.ok(await page.evaluate(()=>document.querySelector('#mc-log .mc-robot').getBoundingClientRect().top>=document.querySelector('#mc-log [data-line="6"] .mc-told').getBoundingClientRect().bottom),'the robot stands clear of the last line’s Delete');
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
 // Off: none of it
 on=false;rev++;await page.evaluate(()=>mcPoll());await page.waitForFunction(()=>!document.querySelector('#mc-log [data-rx-badge],#mc-log .rx-open'));
 await context.close()}
 assert.deepEqual(errors,[])}
finally{await browser.close();server.close()}
console.log('ok');
