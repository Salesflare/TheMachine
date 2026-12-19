import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// On a phone, the first tap on a to-do's controls does what it says: Chat opens the chat, Details and Show more open,
// Snooze asks when. Also right after a touch scroll (a phone's glide still sends scroll events when the page looks
// still) and while the list refreshes under a live Preparing… to-do. Once, a Chat tap within 250 ms of any scroll did
// nothing, so it took two or three taps. A drag that starts on Chat still opens nothing. 390x844, touch, dark.
const dashboard=await dashboardPage();
const now=Date.now(),iso=ms=>new Date(ms).toISOString();
const long='They asked for a new date for the painting and want to know when the painter can come instead of the eleventh. '.repeat(4);
const mail=id=>({kind:'email',revision:'r-'+id,label:'Send',to:['robin@example.invalid'],to_name:'Robin',subject:'Re: Painting',body:(long+'\n\n').repeat(3)+'Greetings,'});
const cards=[];
for(let i=0;i<8;i++){const id=String(i).repeat(16),kind=i%3;
 const c={id,title:`Painting to-do ${i}`,body:long,status:kind===1?'prepared':'pending',scope:i%2?'work':'personal',created_at:iso(now-i*60000),event_ids:[i+1]};
 if(kind===1)c.next_actions=[mail(id)];
 if(kind===2){c.preparation_status='running';c.preparation_started_at=iso(now-90000)}
 cards.push(c)}
let step=1;
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 // the Preparing… to-dos' steps grow while the test runs
 if(url.pathname==='/api/progress'){step++;res.end(JSON.stringify({status:'running',steps:Array.from({length:Math.min(step,5)},(_,k)=>({title:'Step '+(k+1)}))}));return}
 if(url.pathname==='/api/action'&&JSON.parse(body||'{}').action==='card_chat'){res.end(JSON.stringify({session:false,status:'ok',active:false,cursor:'k',items:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3,colorScheme:'dark',locale:'en-US'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.addInitScript(()=>{try{localStorage.setItem('theme','dark')}catch{}});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+cards[7].id).waitFor();await page.evaluate(()=>document.fonts.ready);
 const cdp=await context.newCDPSession(page);
 const frame=()=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(r)));
 // The finger scrolls the page until the control sits mid-screen, lifts, the page glides a last pixel, the list
 // refreshes, and the same finger taps the control at once: one tap, nothing waited for
 const tapAfterScroll=async loc=>{await loc.evaluate(el=>scrollTo(0,Math.max(0,el.getBoundingClientRect().top+scrollY-600)));await frame();
  await cdp.send('Input.synthesizeScrollGesture',{x:195,y:600,yDistance:-200,gestureSourceType:'touch',speed:2000});
  await page.evaluate(()=>{scrollBy(0,1);refresh()});await frame();
  // on a busy runner the refresh's redraw can still be under way here (the control not laid out for a frame): wait for
  // it frame by frame, then tap at once
  const box=()=>loc.evaluateAll(([el])=>{if(!el)return null;const r=el.getBoundingClientRect();return r.width&&r.height?{x:r.x,y:r.y,width:r.width,height:r.height}:null});
  let b=await box();for(const until=Date.now()+3000;!(b&&b.y>60&&b.y+b.height<844)&&Date.now()<until;b=await box())await frame();
  assert.ok(b&&b.y>60&&b.y+b.height<844,'the control is on screen: '+JSON.stringify(b));
  await page.touchscreen.tap(b.x+b.width/2,b.y+b.height/2)};
 const back=async()=>{if(await page.evaluate(()=>document.body.classList.contains('chat-open'))){await page.evaluate(()=>history.back());await page.waitForFunction(()=>!document.body.classList.contains('chat-open'));await page.locator('#task-'+cards[7].id).waitFor()}};
 const chatOpen=id=>page.waitForFunction(id=>location.hash==='#chat='+id&&document.body.classList.contains('chat-open'),id,{timeout:3000}).then(()=>true,()=>false);
 // Chat, on a plain to-do, one with a draft and one being prepared, from both ends of the list
 for(const i of [6,1,5,0,2,7,4]){const id=cards[i].id;await back();
  await tapAfterScroll(page.locator(`#task-${id} a.card-chat-link`));
  assert.ok(await chatOpen(id),`the first tap on Chat opens the chat (to-do ${i}, ${['plain','with a draft','being prepared'][i%3]})`)}
 await back();
 // Details, Show more on a draft, and Snooze
 const details=page.locator(`#task-${cards[3].id} button.details-toggle`);await tapAfterScroll(details);
 assert.equal(await details.getAttribute('aria-expanded'),'true','the first tap on Details opens it');
 const more=page.locator(`#task-${cards[4].id} button.more[aria-expanded="false"]`).first(),moreKey=await more.getAttribute('data-more');await tapAfterScroll(more);
 assert.equal(await page.locator(`#task-${cards[4].id} button.more[data-more="${moreKey}"]`).getAttribute('aria-expanded'),'true','the first tap on Show more opens it');
 await tapAfterScroll(page.locator(`#task-${cards[3].id} [data-choice="snooze"]`).first());
 assert.ok(await page.locator('#snooze-dialog').evaluate(d=>d.open),'the first tap on Snooze asks when');
 await page.keyboard.press('Escape');await page.locator('#snooze-dialog').waitFor({state:'hidden'});
 // A drag that starts on Chat scrolls the page and opens nothing
 const chat=page.locator(`#task-${cards[5].id} a.card-chat-link`);await chat.scrollIntoViewIfNeeded();const b=await chat.boundingBox(),x=b.x+b.width/2,y=b.y+b.height/2;
 await page.evaluate(()=>{window._clicks=0;document.addEventListener('click',()=>window._clicks++,{capture:true})});
 await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});
 for(let k=1;k<=6;k++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x,y:y-k*20}]});await frame()}
 await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await frame();await frame();
 assert.equal(await page.evaluate(()=>window._clicks),0,'a drag is no click');
 assert.ok(await page.evaluate(()=>!document.body.classList.contains('chat-open')&&!location.hash.startsWith('#chat=')),'a drag from Chat opens no chat');
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok: the first tap opens Chat, Details, Show more and Snooze, also right after a scroll and a refresh');
