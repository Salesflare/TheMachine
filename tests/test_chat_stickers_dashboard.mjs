import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Stickers in Chat (machine/stickers.py, mcSticker in dashboard/main-chat.js): the robot's as a picture without a bubble in the place of his
// message, the owner's own from another pack as its emoji, large. A picture is asked for only when it shows. Made-up messages.
// STICKER_SHOTS=dir saves screenshots at 390 and 1440, light and dark.
const all=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c','import sys,json;sys.path.insert(0,".");from machine import stickers as s;print(json.dumps({n:s.shown(n) for n in s.STICKERS}))'],
 {cwd:fileURLToPath(new URL('..',import.meta.url)),encoding:'utf8'}));
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),shots=process.env.STICKER_SHOTS,at=new Date().toISOString();
const plain=[{who:'owner',via:'app',text:'Is everything ready for the offsite?'},{who:'machine',via:'app',text:'Yes. The hall is booked for Thursday, and Avery has the list of who eats what.'}];
const LINES=[...plain,{who:'owner',via:'app',text:'❤️'},{who:'machine',via:'app',text:'❤️',sticker:all.love},
 {who:'owner',via:'telegram',text:'🥳',sticker:{}},{who:'machine',via:'telegram',text:'🎉',sticker:all.party},
 {who:'owner',via:'telegram',text:'🤔',sticker:all.thinking},{who:'machine',via:'telegram',text:'🤔',sticker:all.thinking},
 {ident:'sticker-x1',who:'machine',via:'app',text:'🎉',sticker:all.party},{ident:'answer-x1',who:'machine',via:'app',text:'For when the offsite is done.'},{who:'machine',via:'app',text:'The hall sent its bill.'}].map((l,i)=>({id:i+1,ident:'line-'+i,at,...l}));
let lines=LINES;const asked=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const p=new URL(req.url,'http://fixture.invalid').pathname;
 const json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(p==='/api/session')return json({csrf:'c'.repeat(64),cache_scope:SCOPE});
 if(p==='/api/status')return json({main_chat:true,robot_at_work:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
 if(p==='/api/events')return json([]);
 if(p==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='main_chat_view'){const mark='m'+lines.length;return json(r.args?.mark===mark?{same:true,mark}:{lines,older:false,todos:{},thinking:false,working:null,mark})}}
 if(p.startsWith('/brand/')){asked.push(p);const file=await readFile(brandFile(p)).catch(()=>null);if(!file)res.statusCode=404;if(p.endsWith('.svg'))res.setHeader('Content-Type','image/svg+xml');res.end(file||'');return}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const [width,colorScheme] of shots?[[390,'light'],[390,'dark'],[1440,'light'],[1440,'dark']]:[[390,'dark'],[1440,'light']]){
 const phone=width<600,context=await browser.newContext({viewport:{width,height:phone?844:900},isMobile:phone,hasTouch:phone,colorScheme,reducedMotion:'reduce',locale:'en-US',serviceWorkers:'block',deviceScaleFactor:shots?2:1}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));
 lines=plain.map((l,i)=>({id:i+1,ident:'line-'+i,at,...l}));asked.length=0;
 await page.goto(base+'#chat');await page.waitForSelector('#mc-log [data-line="2"]');
 assert.deepEqual(asked.filter(p=>/sticker-|party|thinking/.test(p)),[],'no picture before one shows');
 lines=LINES;await page.evaluate(()=>mcPoll());
 await page.waitForFunction(()=>{const x=[...document.querySelectorAll('.mc-sticker')];return x.length===5&&x.every(i=>i.complete&&i.naturalWidth)});
 const row=n=>page.$eval(`#mc-log [data-line="${n}"]`,e=>{const i=e.querySelector('.mc-sticker'),r=i?.getBoundingClientRect(),l=e.parentNode.getBoundingClientRect();
  return {bubble:!!e.querySelector('.bubble'),alt:i?.alt,size:r&&[r.width,r.height],left:r&&r.left-l.left,right:r&&l.right-r.right,emoji:e.querySelector('.mc-emoji')?.textContent,via:!!e.querySelector('.via-telegram')}});
 const robot=await row(4),theirs=await row(5),pack=await row(7),words=await page.$eval('#mc-log [data-line="2"] .bubble',e=>e.getBoundingClientRect().left-e.closest('.chat-log').getBoundingClientRect().left);
 assert.deepEqual([robot.bubble,robot.alt,robot.size],[false,'Heart',[120,120]]);
 assert.ok(Math.abs(robot.left-words)<.6,'where his words stand');
 assert.deepEqual([theirs.bubble,theirs.emoji,theirs.via],[false,'🥳',true]);assert.ok(await page.$eval('.mc-emoji',e=>parseFloat(getComputedStyle(e).fontSize))>=48);
 assert.deepEqual([pack.bubble,pack.alt,pack.via],[false,'Thinking',true]);assert.ok(pack.right<pack.left,'theirs is on their side');
 assert.ok((await row(3)).bubble,'what they typed stays as typed');
 // Words with a sticker stand right under it; another message doesn't
 const gap=n=>page.evaluate(n=>{const r=i=>document.querySelector(`#mc-log [data-line="${i}"]`).getBoundingClientRect();return r(n).top-r(n-1).bottom},n);
 assert.equal(Math.round(await gap(10)),-5);assert.ok(await gap(11)>20);
 // The newest is in sight, and a tap on a sticker has its Delete
 assert.ok(await page.$eval('#mc-log',l=>l.scrollTop+l.clientHeight>=l.scrollHeight-2));
 if(shots)await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}.png`});
 if(shots&&phone){await page.$eval('#mc-log',l=>{l.scrollTop=0});await page.screenshot({path:`${shots}/chat-${width}-${colorScheme}-top.png`})}
 await page.click('#mc-log [data-line="8"] .mc-sticker');await page.waitForSelector('.rx-menu [data-rx-delete]');
 await context.close()}
 assert.deepEqual(errors,[])}
finally{await browser.close();server.close()}
console.log('ok');
