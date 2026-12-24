import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readdirSync, readFileSync} from 'node:fs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A page nobody uses does next to nothing. The pulsing dot of a to-do being prepared and the holiday flakes each had the
// whole window drawn again without end (60 and 20 times a second), for hours, on computers and phones. No test saw it:
// the flakes stay away from a browser under automation. Here the page takes this browser for a person's, with both on.
const FEW=4;  // frames a second: a running clock and the odd change
const dashboard=await dashboardPage();
const now=Date.now(),iso=ms=>new Date(ms).toISOString();
const cards=Array.from({length:4},(_,i)=>({id:String(i).repeat(16),title:`Painting to-do ${i}`,body:'They asked for a new date for the painting.',status:'pending',scope:'personal',created_at:iso(now-i*60000),event_ids:[i+1]}));
Object.assign(cards[0],{status:'accepted',preparation_status:'working',preparation_started_at:iso(now-60000)});
const state={first_name:'Sam',suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}};
const server=createServer(async(req,res)=>{for await(const c of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));

// Endless motion says how often through --endless, so it stops with the page. Not: a spinner or a bar for a moment's
// wait, a recording's dot, the game.
const SHORT=/\b(spin|mic-pulse|mic-busy|chat-up|send-slide|reply-draft|pal-dot|sk-breathe|pager-breathe|zg-[a-z]+)\b/,folder=new URL('../dashboard/',import.meta.url);
for(const name of readdirSync(folder).filter(n=>n.endsWith('.css')))for(const [rule] of readFileSync(new URL(name,folder),'utf8').matchAll(/animation(?:-iteration-count)?:[^;}]*\binfinite\b[^;}]*/g))
 assert.match(rule,SHORT,`dashboard/${name}: "${rule}" never stops; write var(--endless) for infinite (base-tokens.css)`);

const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const cdp=await browser.newBrowserCDPSession();
 const frames=async(page,ms=4000)=>{let n=0;const take=e=>{for(const v of e.value)if(v.name==='Display::DrawAndSwap'&&v.ph!=='E')n++};cdp.on('Tracing.dataCollected',take);
  await cdp.send('Tracing.start',{traceConfig:{includedCategories:['viz']},transferMode:'ReportEvents'});await page.evaluate(ms=>new Promise(r=>setTimeout(r,ms)),ms);
  const done=new Promise(r=>cdp.once('Tracing.tracingComplete',r));await cdp.send('Tracing.end');await done;cdp.off('Tracing.dataCollected',take);return n/ms*1000};
 const open=async(phone,clock)=>{
  const context=await browser.newContext({viewport:phone?{width:390,height:844}:{width:1235,height:900},isMobile:phone,hasTouch:phone,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(()=>{let seed=7;Math.random=()=>(seed=seed*16807%2147483647)/2147483647; // the flakes fall in the same places every run: by chance none showed on a phone
   Object.defineProperty(Navigator.prototype,'webdriver',{get:()=>false});let away=false;Document.prototype.hasFocus=()=>!away;
   self.leave=on=>{away=on;dispatchEvent(new Event(on?'blur':'focus'))};
   self.flakes=self.reads=0;const draw=CanvasRenderingContext2D.prototype.drawImage,style=getComputedStyle;
   CanvasRenderingContext2D.prototype.drawImage=function(...a){if(this.canvas.className.startsWith('snow'))self.flakes++;return draw.apply(this,a)};self.getComputedStyle=(...a)=>{self.reads++;return style(...a)};
   try{localStorage.setItem('look','holiday')}catch{}});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));if(clock)await page.clock.install();
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('canvas.snow').waitFor({state:'attached'});await page.locator('.busy-dot:visible,.chip.busy:visible').first().waitFor();return page};
 const moving=page=>page.evaluate(()=>document.getAnimations().filter(a=>a.playState==='running'&&a.effect.getComputedTiming().iterations===Infinity).length);
 const rests=page=>page.evaluate(()=>document.documentElement.hasAttribute('data-rest'));
 for(const phone of [false,true]){
  const kind=phone?'phone':'desktop',page=await open(phone);await page.waitForFunction(()=>self.flakes>200);
  assert.equal(await rests(page),false,`${kind}: in use at first`);assert.ok(await moving(page)>0,`${kind}: the dot pulses while the page is in use`);
  // the flakes: drawn, at most about 12 times a second, without reading the page again when nothing changed
  const snow=await page.evaluate(async()=>{let n=0;const c=document.querySelector('canvas.snow').getContext('2d'),clear=c.clearRect;let last=-1;c.clearRect=function(...a){const t=performance.now();if(t-last>20)n++;last=t;return clear.apply(this,a)};
   const f=self.flakes,r=self.reads;await new Promise(d=>setTimeout(d,3000));return{ticks:n/3,flakes:self.flakes-f,reads:self.reads-r,all:document.body.querySelectorAll('*').length}});
  assert.ok(snow.flakes>0,`${kind}: flakes fall while the page is in use`);assert.ok(snow.ticks<=14,`${kind}: flakes drawn ${snow.ticks} times a second`);
  assert.ok(snow.reads<snow.all*2.5,`${kind}: the page is read only after a change (${snow.reads} reads of ${snow.all} elements in 3 s)`);
  // another window gets the focus: it all stands still, and the flakes stay on screen
  await page.evaluate(()=>leave(true));await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
  assert.equal(await rests(page),true,`${kind}: at rest`);assert.equal(await moving(page),0,`${kind}: nothing pulses at rest`);
  const drawn=await page.evaluate(()=>self.flakes),rate=await frames(page);
  assert.ok(rate<=FEW,`${kind}: ${rate} frames a second at rest (at most ${FEW})`);assert.ok(await page.evaluate(()=>self.flakes)-drawn<400,`${kind}: the flakes hang still`);
  assert.ok(await page.evaluate(()=>{const c=document.querySelector('canvas.snow');return c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(Boolean)}),`${kind}: the flakes are still there`);
  await page.evaluate(()=>leave(false));assert.equal(await rests(page),false,`${kind}: back in use with the focus`);assert.ok(await moving(page)>0);
  await page.context().close()}
 // Left alone for two minutes with the focus: the same, until it is touched
 const page=await open(false,true);await page.clock.runFor(110e3);assert.equal(await rests(page),false,'in use for two minutes');
 await page.clock.runFor(15e3);assert.equal(await rests(page),true,'at rest after two minutes alone');assert.equal(await moving(page),0);
 await page.mouse.move(300,300);await page.mouse.move(320,310);assert.equal(await rests(page),false,'a moving mouse wakes it');
 await page.context().close();
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok: an idle page stands still');
