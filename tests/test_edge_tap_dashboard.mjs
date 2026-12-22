import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A finger is wide: a tap that lands by the edge of a to-do's small Chat pill, or just beside it, is moved onto the pill
// by the phone, and its click comes up to 15 px from where the finger went down and lifted. Once, the page measured
// the finger's move to that click, called the tap a drag and swallowed it, so Chat on a phone often did nothing.
// 390x844, touch with a finger's size, the holiday look, a draft and a Preparing… to-do whose steps grow.
const dashboard=await dashboardPage();
const now=Date.now(),iso=ms=>new Date(ms).toISOString();
const long='They asked for a new date for the painting and want to know when the painter can come instead of the eleventh. '.repeat(3);
const mail=id=>({kind:'email',revision:'r-'+id,label:'Send',to:['robin@example.invalid'],to_name:'Robin',subject:'Re: Painting',body:long});
const cards=[];
for(let i=0;i<6;i++){const id=String(i).repeat(16),kind=i%3;
 const c={id,title:`Painting to-do ${i}`,body:long,status:kind===1?'prepared':'pending',scope:i%2?'work':'personal',created_at:iso(now-i*60000),event_ids:[i+1]};
 if(kind===1)c.next_actions=[mail(id)];
 if(kind===2){c.preparation_status='running';c.preparation_started_at=iso(now-90000)}
 cards.push(c)}
let step=1;
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/progress'){step++;res.end(JSON.stringify({status:'running',steps:Array.from({length:Math.min(step,5)},(_,k)=>({title:'Step '+(k+1)}))}));return}
 if(url.pathname==='/api/action'&&JSON.parse(body||'{}').action==='card_chat'){res.end(JSON.stringify({session:false,status:'ok',active:false,cursor:'k',items:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3,colorScheme:'dark',locale:'en-US'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.addInitScript(()=>{try{localStorage.setItem('theme','dark');localStorage.setItem('look','holiday')}catch{}});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+cards[5].id).waitFor();await page.evaluate(()=>document.fonts.ready);
 const cdp=await context.newCDPSession(page);
 const frame=()=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(r)));
 await page.evaluate(()=>{window._taps=[];let down;document.addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY]},true);
  document.addEventListener('click',e=>{if(e.target.closest?.('a.card-chat-link'))_taps.push(Math.hypot(e.clientX-down[0],e.clientY-down[1]))},true)});
 const back=async()=>{if(await page.evaluate(()=>document.body.classList.contains('chat-open'))){await page.evaluate(()=>history.back());await page.waitForFunction(()=>!document.body.classList.contains('chat-open'));await page.locator('#task-'+cards[5].id).waitFor()}};
 const chatOpen=id=>page.waitForFunction(id=>location.hash==='#chat='+id&&document.body.classList.contains('chat-open'),id,{timeout:3000}).then(()=>true,()=>false);
 // One finger tap (12 px across each way from its middle), still: down and up at the same spot
 const tap=async(x,y)=>{await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y,radiusX:12,radiusY:12}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})};
 let moved=0;const beside=[];
 for(const i of [0,1,2,3,4,5])for(const [where,at] of [['by the bottom edge of',b=>[b.x+b.width/2,b.y+b.height-1]],['left of',b=>[b.x-7,b.y+b.height/2]],['right of',b=>[b.x+b.width+6,b.y+b.height/2]]]){
  const id=cards[i].id,chat=page.locator(`#task-${id} a.card-chat-link`);await back();
  await chat.evaluate(el=>scrollTo(0,Math.max(0,el.getBoundingClientRect().top+scrollY-500)));await frame();await page.evaluate(()=>refresh());await frame();
  const b=await chat.boundingBox(),[x,y]=at(b);const before=await page.evaluate(()=>_taps.length);await tap(x,y);
  const open=await chatOpen(id),d=await page.evaluate(n=>_taps[n],before);if(d>8)moved++;
  // beside the pill, only the browser's touch adjustment brings the click onto it: a browser without it (Chrome on
  // macOS) sends no click there at all, which says nothing about the page
  if(where!=='by the bottom edge of'){beside.push(d!==undefined);if(d===undefined)continue}
  assert.ok(open,`a tap just ${where} the Chat pill opens the chat (to-do ${i}, ${['plain','with a draft','being prepared'][i%3]}; the click came ${d?.toFixed(1)} px from the finger)`)}
 // The case this guards: the phone did move clicks more than the 8 px a drag needs (where the browser adjusts taps)
 if(beside.some(Boolean)){
  assert.ok(beside.every(Boolean),`a tap beside the Chat pill sent no click (${beside.filter(x=>!x).length} of ${beside.length})`);
  assert.ok(moved>=12,`the phone moved the click onto the pill more than 8 px (${moved} of 18 taps)`)}
 else console.log('this browser does not adjust taps onto a nearby target: the taps beside the pill are skipped');
 await back();
 // A drag that starts on Chat still opens nothing
 const chat=page.locator(`#task-${cards[3].id} a.card-chat-link`);await chat.scrollIntoViewIfNeeded();const b=await chat.boundingBox(),x=b.x+b.width/2,y=b.y+b.height/2;
 await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y,radiusX:12,radiusY:12}]});
 for(let k=1;k<=6;k++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x,y:y-k*20,radiusX:12,radiusY:12}]});await frame()}
 await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await frame();await frame();
 assert.ok(await page.evaluate(()=>!document.body.classList.contains('chat-open')&&!location.hash.startsWith('#chat=')),'a drag from Chat opens no chat');
 // A mouse that drags from the pill and lets go on it again (selecting, not clicking) opens nothing either
 await page.mouse.move(b.x+4,y);await page.mouse.down();await page.mouse.move(b.x+b.width-4,y,{steps:5});await page.mouse.up();await frame();
 assert.ok(await page.evaluate(()=>!location.hash.startsWith('#chat=')),'a mouse drag across Chat opens no chat');
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok: a tap by the edge of the Chat pill, moved onto it by the phone, opens the chat');
