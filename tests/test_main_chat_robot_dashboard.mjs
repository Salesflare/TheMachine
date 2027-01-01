import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The robot in Chat lives (dashboard/main-chat.js mcRobot, shell-touch.js): in the empty chat and at the end of the thread he blinks and makes a small move
// now and then. He holds still with reduced motion, in a hidden tab, at rest and while the voice is on. The clock stands still except in run(). Made-up data.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),T0=Date.parse('2026-12-31T09:00:00Z');
let lines=[];
const FILES={'avatar.png':'app-icon-192.png'};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname.startsWith('/brand/')){const n=url.pathname.slice(7);try{const data=await readFile(new URL('../brand/'+(FILES[n]||n),import.meta.url));res.setHeader('Content-Type',n.endsWith('png')?'image/png':'image/webp');res.end(data)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,robot_at_work:true,robot_moods:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');res.end(JSON.stringify(r.action==='main_chat_view'?{lines,older:false,todos:{},thinking:false,working:null,mark:'m'+lines.length}:{ok:true}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const open=async(more={})=>{const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,locale:'en-US',serviceWorkers:'block',...more}),page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.clock.install({time:T0});await page.clock.pauseAt(T0+1000);await page.goto(base+'#chat');
 for(let i=0;i<200&&!await page.evaluate(()=>typeof mc!=='undefined'&&!!mc.d&&lazyIn('touch'));i++){await page.clock.runFor(100);await new Promise(r=>setTimeout(r,25))}
 // Each frame and move there is, with the picture it is of
 await page.evaluate(async()=>{for(const f of ['avatar.png','avatar-blink.png','wave.webp','wave-blink.webp','wave-look.webp','wave-hand.webp']){const i=new Image;i.src='brand/'+f;await i.decode()}
  self.log=[];new MutationObserver(l=>{for(const m of l)if(m.target.matches?.('#main-chat img'))log.push([m.target.closest('.mc-robot')?'thread':'hello',m.target.getAttribute('src').slice(6),m.target.className])}).observe(document.querySelector('#main-chat'),{subtree:true,attributes:true,attributeFilter:['src','class']})});
 return page};
const run=async(page,ms)=>{for(let t=0;t<ms;t+=250)await page.clock.runFor(250);return page.evaluate(()=>log.splice(0))};
const blinks=(log,who)=>log.filter(e=>e[0]===who&&e[1].includes('-blink')).length,moves=(log,who)=>log.filter(e=>e[0]===who&&/m-(hop|look|wave)/.test(e[2])).length;
try{
 lines=[];let page=await open(),log=await run(page,9e4);assert.equal(await page.isVisible('.mc-hello .sticker'),true);assert.equal(await page.isVisible('.mc-robot'),false,'one robot');
 assert.ok(blinks(log,'hello')>=5,'he blinks in the empty chat');assert.ok(moves(log,'hello')>=2,'and moves');await page.context().close();
 lines=[{id:1,ident:'line-one',at:new Date(T0).toISOString(),who:'owner',via:'app',text:'Hi'},{id:2,ident:'line-two',at:new Date(T0).toISOString(),who:'machine',via:'app',text:'Hello.'}];
 page=await open();log=await run(page,9e4);assert.ok(blinks(log,'thread')>=5,'he blinks at the end of the thread');assert.ok(moves(log,'thread')>=2,'and moves');
 assert.ok(log.length<120,'a few changes a minute, nothing that runs on');
 // The page's clock stands still here, so no new move starts; one that began in the last moment still ends in real time
 const busy=()=>page.evaluate(()=>document.getAnimations().filter(a=>a.playState==='running'&&a.effect.target?.closest('#main-chat')).length);for(let i=0;i<120&&await busy();i++)await new Promise(r=>setTimeout(r,25));
 assert.equal(await busy(),0,'nothing runs between them');
 await page.evaluate(()=>lazyPart('talk').then(()=>{talk=talkFresh({main:true,state:'live'});talkPaint()}));for(let i=0;i<200&&!await page.isVisible('.mood-talk');i++){await page.clock.runFor(100);await new Promise(r=>setTimeout(r,25))}
 assert.equal(await page.isVisible('.mc-robot'),false,'one robot');await run(page,2e3);log=await run(page,6e4);assert.equal(blinks(log,'thread')+moves(log,'thread'),0,'still while the voice is on');await page.evaluate(()=>talkEnd());await run(page,2e3);assert.equal(await page.isVisible('.mc-robot'),true);
 await page.evaluate(()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))});await run(page,2e3);log=await run(page,6e4);assert.equal(moves(log,'thread'),0,'still in a hidden tab');await page.context().close();
 page=await open({reducedMotion:'reduce'});log=await run(page,9e4);assert.equal(log.length,0,'still with reduced motion');await page.context().close();
 assert.deepEqual(errors,[]);console.log('ok main chat robot')}finally{await browser.close();server.close()}
