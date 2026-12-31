import assert from 'node:assert/strict';
import {isDeepStrictEqual} from 'node:util';

// The dashboard's calls to its Machine (POST api/action, {action, args}), for the browser tests. The page also calls on
// its own timers (status polls, voice_status, client_error, card_chat), so "the last call" after a click can be one of
// those under load. A test names the call it expects and waits for it to be answered, never for a fixed time or by order
// (page.waitForTimeout: tests/test_fixed_waits.py counts them per file, and the counts only come down).
//
//   const call=await callAfter(page,'security_setting',()=>page.locator('[data-sec="save_logins"]').click());
//   assert.deepEqual(call,{action:'security_setting',args:{key:'save_logins',value:'on'}});
//
// match: an action name, or a function of the call ({action, args}) that says whether it is the one.
const which=match=>typeof match==='function'?match:call=>call.action===match;
const body=request=>{try{return JSON.parse(request.postData()||'null')}catch{return null}};
const isCall=(request,want)=>{if(request.method()!=='POST'||!new URL(request.url()).pathname.endsWith('/api/action'))return false;const b=body(request);return !!b&&want(b)};

// Runs run() and returns the first matching call it led to, once the Machine (the fixture server) has answered it.
export async function callAfter(page,match,run,{timeout=30000}={}){const want=which(match);
 const [response]=await Promise.all([page.waitForResponse(r=>isCall(r.request(),want),{timeout}),run()]);
 return body(response.request())}

// The first call in calls (the list a fixture server keeps of the calls it got, {action, args, ...}) that matches,
// once it is there: waits for it instead of a fixed time, and fails, naming it, when it never comes.
//   const removed=await waitForAction(actions,'chat_file_remove');
export async function waitForAction(calls,match,{timeout=15000}={}){const want=which(match),end=Date.now()+timeout;
 for(;;){const found=calls.find(call=>call&&want(call));if(found)return found;
  if(Date.now()>end)assert.fail(`no ${typeof match==='string'?match+' ':''}call within ${timeout} ms`);
  await new Promise(r=>setTimeout(r,20))}}

// The page's requests in flight, for quiet(): call it when the page is made, before it loads anything. quiet(page)
// then counts them by itself. Chromium never says how a request ended that was in flight when the page went to another
// address, so once the new page is in, only that one's own count (framenavigated comes for a #hash too: nothing left then).
const TRACKED=new WeakMap();
export function trackRequests(page){const open=new Set();let going=null;const done=r=>{open.delete(r);if(r===going)going=null};
 page.on('request',r=>{open.add(r);if(r.isNavigationRequest()&&r.frame()===page.mainFrame())going=r});page.on('requestfinished',done);page.on('requestfailed',done);
 page.on('framenavigated',f=>{if(going&&f===page.mainFrame())for(const r of open)if(r!==going)open.delete(r)});
 const count=()=>open.size;TRACKED.set(page,count);return count}

// The page has settled: no request in flight (from trackRequests), and for `frames` animation frames in a
// row no change to the page, no scroll and no animation running (an endless one, a spinner, doesn't count). For a check that
// measures where things are after something happened (nothing jumped, nothing shifted).
export async function quiet(page,requests=TRACKED.get(page)||(()=>0),{frames=8,timeout=15000}={}){const end=Date.now()+timeout;
 const still=n=>new Promise(done=>{let changed=false,left=n;const mark=()=>{changed=true},watch=new MutationObserver(mark);
  watch.observe(document,{subtree:true,childList:true,attributes:true,characterData:true});document.addEventListener('scroll',mark,{capture:true});
  const stop=()=>{watch.disconnect();document.removeEventListener('scroll',mark,{capture:true})};
  const moving=()=>document.getAnimations().some(a=>a.playState==='running'&&a.effect?.getComputedTiming().iterations!==Infinity);
  const frame=()=>{if(changed||moving()){stop();return done(false)}if(--left<=0){stop();return done(true)}requestAnimationFrame(frame)};
  requestAnimationFrame(frame)});
 for(;;){if(!requests()&&await page.evaluate(still,frames)&&!requests())return;
  if(Date.now()>end)assert.fail(`the page kept changing for ${timeout} ms`);
  await new Promise(r=>setTimeout(r,20))}}

// A form with something typed: close() asks once and keeps it when the answer is no, and closes it when it is yes
export async function leaveAsks(page,form,close){const said=[],no=d=>{said.push(d.message());return d.dismiss()};
 page.on('dialog',no);await close();await settled(()=>said,['Close without saving your changes?'],'closing asks once');page.off('dialog',no);
 assert.ok(await form.isVisible(),'No keeps the form');page.once('dialog',d=>d.accept());await close();await form.waitFor({state:'hidden'})}

// What the page shows once it has caught up: get() again until it deep-equals want (or the time is up, then the usual
// assertion with the last value). For a check right after a call is answered, while the page may still redraw.
export async function settled(get,want,message,{timeout=30000}={}){const end=Date.now()+timeout;let got;
 for(;;){got=await get();if(isDeepStrictEqual(got,want)||Date.now()>end)break;await new Promise(r=>setTimeout(r,50))}
 assert.deepEqual(got,want,message)}

// Playwright's clicks and waits end after 30 s with what they waited for, but evaluate, count and close have no limit: one
// that never comes back holds the test, without a word, until the whole file is killed. After limitSteps(page) each call on
// a page of this file fails within `seconds`, with what was asked and the test's line.
const STEPS=['goto','goBack','reload','evaluate','evaluateAll','count','all','allInnerTexts','isVisible','isHidden','screenshot','setViewportSize',
 'scrollIntoViewIfNeeded','click','tap','hover','fill','waitFor','innerText','textContent','getAttribute','boundingBox','newContext','newPage','close'];
const LIMITED=new WeakSet();
export function limitSteps(page,seconds=45){
 for(const [kind,one] of Object.entries({page,locator:page.locator('html'),context:page.context(),browser:page.context().browser()})){const proto=Object.getPrototypeOf(one);
  if(LIMITED.has(proto))continue;LIMITED.add(proto);
  for(const name of STEPS){const call=proto[name];if(!call)continue;
   proto[name]=function(...args){const late=new Error(`stuck for ${seconds} s: ${kind==='locator'?this:kind}.${name}(${['string','function'].includes(typeof args[0])?String(args[0]).slice(0,120):''})`);let timer;
    return Promise.race([call.apply(this,args),new Promise((_,fail)=>{timer=setTimeout(fail,seconds*1000,late)})]).finally(()=>clearTimeout(timer))}}}
 return page}
