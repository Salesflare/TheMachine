import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir, readFile} from 'node:fs/promises';
import {brandFile, dashboardPage, screenshot} from './dashboard-page.mjs';
import {quiet,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Signing in to ChatGPT, Claude or Codex again on a hosted Machine (dashboard/shell-ai-signin.js): one sheet over the page, one
// main button per step, only the provider's own page beside it. A page that loads again and an app that comes back go on where
// they were, a code that ran out gives a new one with one press, and an account that can't do this yet gets its own page.
// A stand-in account and Machine: nothing is signed in to. SHOTS=<folder> saves pictures, WIDTH=390 at one size; LANG_UI=nl for another language.
const dashboard=await dashboardPage(),shots=process.env.SHOTS,ui=process.env.LANG_UI||'en';if(shots)await mkdir(shots,{recursive:true});
const words=ui==='en'?{}:JSON.parse(await readFile(new URL(`../i18n/${ui}.json`,import.meta.url))),en=ui==='en';
const T=(k,...a)=>{let s=words[k]||k;for(const x of a)s=s.replace('{}',x);return s};
const DEVICE='https://auth.openai.com/codex/device',CLAUDE='https://claude.ai/oauth/authorize?code=true&client_id=stand-in';
const now=Date.now(),ago=m=>new Date(now-m*6e4).toISOString(),MANAGE='https://account.example/setup';
const need=p=>({id:p+'-signed-out',text:`${p==='claude'?'Claude':'ChatGPT'} is signed out, so nothing new gets checked or prepared.`,url:MANAGE+'?step=model#model',action:'Sign in again',sheet:p,stay:true});
let needs=[need('chatgpt')],state={state:'none'},next=null,status=200,posts=[],tests=[],hops=[],test=null,testing=null,mark='first',hang=0,own=null,broken=0,ai=null,ais=[],switched=[];
// GET /_machine/ai, as the account tells it (its included_ai.view)
const AI=more=>({offered:true,source:'included',want:'included',used_up:false,over:{state:'off',name:''},standin:null,error:null,own:'ChatGPT',...more});
const answer=()=>({suggestions:[{id:'a1'.repeat(8),title:'Answer Dana about the workshop on Thursday',body:'Dana asks whether fourteen chairs are enough.',status:'pending',scope:'work',created_at:ago(40),event_ids:[1],source_line:'Gmail'},...Array.from({length:held},(_,i)=>({id:('b'+i).repeat(8),title:'Draft the note for Kim '+(i+1),body:'A short one.',status:'accepted',preparation_status:'queued',preparation_hold:{why:'signin',name:'ChatGPT'},scope:'work',created_at:ago(50),event_ids:[2+i],source_line:'Gmail'}))],
 promises:[],suggestion_counts:{pending:1},decisions:[],analyses:[],deliveries:[],review_health:{last_completed:ago(4)},review_runs:[],review_live:{runs:[]},reviews_on:true,check:{reviewed:ago(4),waiting:0},setup_hints:[],
 connectors:[{id:'mail',service:'gmail',email:'robin@larkspur.example',display_name:'Gmail',status:'ok'}],manage_url:MANAGE,needs_you:needs,chatgpt_own:own,ai_test:testing,
 model_status:{model:'openai/gpt-6.2-sol',provider:'openai',chatgpt:true,plan:'plus',windows:[],checked_at:ago(1)},
 locale:{locale:'en-US',region:'US',language:ui,language_set:true,clock:'24',date_locale:'en-US',languages:{en:'English',nl:'Nederlands'},saveable:true}});
let held=2;
let polls=0;  // times the sheet asked how a sign-in goes
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){const file=url.pathname.startsWith('/brand/logos/')?new URL('../dashboard/'+url.pathname.slice(7),import.meta.url):brandFile(url.pathname);
  try{const b=await readFile(file),ext=url.pathname.split('.').pop();res.setHeader('Content-Type',{svg:'image/svg+xml',png:'image/png',woff2:'font/woff2'}[ext]||'application/octet-stream');res.end(b)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/i18n'||url.pathname.startsWith('/i18n')){res.end(JSON.stringify(words));return}
 if(url.pathname==='/_machine/account-hop'){hops.push(body);res.setHeader('Content-Type','text/html');res.end('<title>account</title>');return}
 if(url.pathname==='/_machine/ai-signin'){res.statusCode=status;if(status!==200||broken&&req.method==='POST'){if(status===200)res.statusCode=502;res.end('<h1>Bad gateway</h1>');return}
  if(req.method!=='POST')polls++;
  if(req.method==='POST'){const b=JSON.parse(body);posts.push(b);if(b.do==='stop')state={state:'none'};else if(next){state=next;next=null}else if(b.do==='start')state={state:'starting'}}
  if(hang&&req.method==='POST'){hang--;return}  // the connection dropped: it got there, no answer ever comes back
  res.end(JSON.stringify({provider:url.searchParams.get('p'),...state,...state.state==='none'?{}:{mark}}));return}
 if(url.pathname==='/_machine/ai'){if(req.method==='POST'){ais.push(JSON.parse(body));ai=AI({want:'own'})}if(!ai)res.statusCode=404;res.end(JSON.stringify(ai||{}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(answer()));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body||'{}');if(action==='ai_switch')switched.push(args);if(action==='ai_test'){tests.push(args);testing=test&&{...test,at:args.at};res.end(JSON.stringify({ai_test:testing}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
try{
 const sizes=[[390,844],[1440,900],[320,640]].filter(([w])=>!process.env.WIDTH||w===+process.env.WIDTH);
 for(const [width,height] of sizes)for(const scheme of width===320?['light']:['light','dark']){
  browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
  held=2;needs=[need('chatgpt')];state={state:'none'};next=null;status=200;posts=[];tests=[];hops=[];test=null;testing=null;mark='first';hang=0;own=null;ai=null;ais=[];switched=[];
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,colorScheme:scheme,locale:'en-US',deviceScaleFactor:shots?2:1,permissions:['clipboard-read','clipboard-write']});
  await context.route('**/*',route=>{const h=new URL(route.request().url()).hostname;return h==='127.0.0.1'?route.continue():/openai|claude/.test(h)?route.fulfill({contentType:'text/html',body:'<title>provider stand-in</title>'}):route.abort()});
  await context.addInitScript(()=>{try{sessionStorage.setItem('device-session',String(Date.now()-120000))}catch{}});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(`${width}: ${e.message}`));
  const sheet=page.locator('#ai-sheet'),press=k=>sheet.getByRole('button',{name:T(k),exact:true}),says=(k,...a)=>sheet.getByText(T(k,...a),{exact:true}).waitFor({timeout:15000});
  const title=(k,...a)=>sheet.getByRole('heading',{name:T(k,...a),exact:true}).waitFor({timeout:15000});
  const shot=async n=>{await page.mouse.move(2,2);  // no button under the pointer, in its darker green
   const r=await page.evaluate(()=>{const d=document.querySelector('#ai-sheet'),b=d.getBoundingClientRect();return {wide:document.documentElement.scrollWidth>innerWidth,left:b.left,right:innerWidth-b.right,bottom:innerHeight-b.bottom,
    main:d.querySelectorAll('.primary').length,out:[...d.querySelectorAll('button,a,p,input,.as-code')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.left<b.left||r.right>b.right+.5)}).map(e=>e.textContent)}});
   assert.ok(!r.wide&&r.left>=0&&r.right>=0&&r.bottom>=0&&!r.out.length,`${n} ${width} ${JSON.stringify(r)}`);assert.ok(r.main<=1,n+': one main button');
   if(shots&&width>320){if(n!=='1-starting')await quiet(page,undefined,{frames:3});await screenshot(page,`${shots}/${n}-${width}-${scheme}.png`)}};
  // it worked: the window is gone by itself, and the toast says what is different
  const ends=async(k,...a)=>{await page.locator('#toast.show').getByText(T(k,...a)).waitFor({timeout:15000});await sheet.waitFor({state:'hidden'});assert.equal(await page.evaluate(()=>localStorage.getItem('ai-sheet')),null)};
  const shotPage=async n=>{if(shots&&width>320){await page.mouse.move(2,2);await quiet(page,undefined,{frames:3});await screenshot(page,`${shots}/${n}-${width}-${scheme}.png`)}assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),n)};
  await page.goto(base+'/');
  // ChatGPT: from the line in Needs you, a code, OpenAI's page, and the short question at the end
  const line=page.locator('#needs-you a[data-ai-sheet]');await line.click();await says('Getting a sign-in code from OpenAI…');
  // it first asks how it stands
  await settled(()=>posts.length>0,true,'asked for a code');
  assert.deepEqual(posts,[{provider:'chatgpt',do:'start'}]);await shot('1-starting');
  state={state:'code',code:'QX7K-M42TD',url:DEVICE};const open=sheet.getByRole('link',{name:T('Copy code and open OpenAI')});await open.waitFor();
  assert.equal(await sheet.locator('.as-code').innerText(),'QX7K-M42TD');
  await says('OpenAI’s page mentions Codex and a terminal. That’s expected for this code.');assert.equal(await sheet.locator('details').getAttribute('open'),null);await shot('2-code');
  const [tab]=await Promise.all([context.waitForEvent('page'),open.click()]);await tab.waitForLoadState();assert.equal(tab.url(),DEVICE);await tab.close();
  assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),'QX7K-M42TD');await says('Waiting for OpenAI. This goes on by itself.');await shot('3-waiting');
  await sheet.getByText(T('OpenAI turns the code down?')).click();
  for(const u of ['https://chatgpt.com/settings/security','https://chatgpt.com/admin/permissions','https://themachine.computer/help/chatgpt#work-plans'])assert.equal(await sheet.locator(`a[href="${u}"]`).count(),1);await shot('4-turned-down');
  assert.equal(await page.evaluate(()=>/QX7K/.test(JSON.stringify(localStorage)+JSON.stringify(sessionStorage)+location.href)),false,'the code is kept nowhere');
  // the page loads again (an app the phone put away): the same code, no new one
  await page.goto('about:blank');await page.goto(base+'/');await sheet.getByText('QX7K-M42TD').waitFor({timeout:15000});await says('Waiting for OpenAI. This goes on by itself.');assert.equal(posts.length,1);
  await context.setOffline(true);await says('You’re offline. This goes on by itself once you’re back.');await shot('5-offline');
  state={state:'connecting'};await context.setOffline(false);await says('Signed in. Connecting it now.');
  test={state:'testing'};state={state:'done',at:new Date().toISOString()};await says('Signed in. Asking {} a short question. This can take a minute.','ChatGPT');await title('Signed in to {}','ChatGPT');await shot('6-testing');
  assert.equal(tests[0].name,'ChatGPT');assert.equal(tests[0].at,state.at);test=testing={...testing,state:'works'};needs=[];held=0;await ends('{} does the work again.','ChatGPT');await page.locator('#toast').getByText(T('The {} to-dos that waited go on now.',2)).waitFor();await shotPage('7-works');
  // A code that ran out while they were away says so, and one press gives a new one
  needs=[need('chatgpt')];test=testing=null;state={state:'none'};next={state:'code',code:'QX7K-M42TD',url:DEVICE};await page.evaluate(()=>refresh());await line.click();await open.waitFor();
  state={state:'expired'};await page.goto('about:blank');await page.goto(base+'/');await says('This code ran out. Get a new one to go on.');assert.equal(await sheet.locator('[role=alert],.alert').count(),0);await shot('8-expired');
  next={state:'code',code:'RR22-88888',url:DEVICE};await press('Get a new code').click();await sheet.getByText('RR22-88888').waitFor();
  state={state:'failed'};await says('The sign-in didn’t finish. Try again.');await shot('9-failed');
  // Not now stops it
  next={state:'code',code:'RR22-88888',url:DEVICE};await press('Try again').click();await sheet.getByText('RR22-88888').waitFor();await press('Not now').click();await sheet.waitFor({state:'hidden'});
  await settled(()=>posts.at(-1),{provider:'chatgpt',do:'stop',mark},'Stop is told');
  await page.waitForFunction(()=>!document.documentElement.outerHTML.includes('RR22-88888'),null,{timeout:5000});  // a closed sheet leaves no code in the page
  // any page but OpenAI's own is never linked
  next={state:'code',code:'RR22-88888',url:'https://evil.example/codex/device'};const asked=posts.length;await line.click();await settled(()=>posts.length>asked,true,'asked for a code');const seen=polls;await settled(()=>polls>=seen+2,true,'the sheet had that address twice');assert.equal(await sheet.locator('a[href*="evil"]').count(),0);await press('Close').click();
  // a sign-in that failed on the test: sign in again; Included AI in between: nothing to test
  state={state:'none'};test={state:'failed',why:'auth'};next={state:'done',at:new Date().toISOString()};await line.click();await says('Your sign-in didn’t work.');await press('Sign in again').waitFor();await press('Close').click();
  // Included AI does the work: who does it from now on is the account's to say, and only a press switches
  const signedIn=async a=>{test=testing=null;ai=a;state={state:'none'};next={state:'done',at:new Date(Date.now()+Math.random()*1e3).toISOString()};await line.click()};
  const takes=async()=>{await ends('Signed in. Your {} takes over from Included AI by itself.','ChatGPT');await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'))};
  const still=T('You’re signed in to {}.','ChatGPT')+' '+T('Included AI is still doing the work.'),use=sheet.getByRole('button',{name:T('Use your {}','ChatGPT'),exact:true});
  await signedIn(AI({want:'own',standin:{until:ago(-90)}}));await takes();  // a stand-in for their own at its limit
  await signedIn(AI({want:'own',own:''}));await takes();                    // or while they had none of their own
  await signedIn(AI({used_up:true,over:{state:'ready',name:'ChatGPT'}}));await takes();  // chosen, but its month is used up
  await signedIn(AI({used_up:true}));await use.waitFor({timeout:15000});await says('You’re signed in to {}.','ChatGPT');await title('Use your {} now?','ChatGPT');await page.waitForFunction(()=>!document.querySelector('#toast.show'),null,{timeout:2000});await press('Not now').click();  // used up, and they said no to that: nothing does the work now
  await signedIn(null);await ends('You’re signed in to {}.','ChatGPT');  // no answer: no more than is known
  await signedIn(AI());await sheet.getByText(still,{exact:true}).waitFor({timeout:15000});await shot('17-included-chosen');
  await page.evaluate(()=>dispatchEvent(new Event('online')));await page.evaluate(()=>refresh());assert.ok(await use.isVisible());assert.deepEqual([ais,switched],[[],[]],'nothing switches by itself');
  await press('Not now').click();await sheet.waitFor({state:'hidden'});assert.deepEqual([ais,switched],[[],[]]);
  await signedIn(AI());await use.click();await says('Switching to your own AI…');await shot('18-switching');await settled(()=>[ais,switched],[[{source:'own'}],[{to:'own'}]],'the switch Settings makes');
  ai=AI({want:'own',error:'It did not answer.'});await sheet.getByText(T('The switch didn’t finish.')+' '+T('Included AI is still doing the work.'),{exact:true}).waitFor({timeout:15000});await title('Your AI stays as it was');await shot('19-switch-failed');
  await press('Try again').click();await settled(()=>ais.length,2,'once more');test={state:'works'};ai=AI({want:'own',source:'own'});await ends('{} does the work from now on.','ChatGPT');assert.equal(ais.length,2);await shotPage('21-from-now-on');test=testing=null;
  // Claude: its page, then its code, which goes on once and stays nowhere
  needs=[need('claude')];posts=[];state={state:'none'};next={state:'link',url:CLAUDE};await page.evaluate(()=>refresh());await line.click();const claude=sheet.getByRole('link',{name:T('Open Claude'),exact:true});await claude.waitFor();await shot('10-claude');
  assert.deepEqual(posts,[{provider:'claude',do:'start',renew:true}]);const [two]=await Promise.all([context.waitForEvent('page'),claude.click()]);await two.close();
  const field=sheet.locator('input[name=code]');await field.waitFor();await shot('11-claude-code');next={state:'link',url:CLAUDE,refused:true};await field.fill('nope');await press('Sign in').click();await sheet.getByRole('alert').waitFor();
  state={state:'link',url:CLAUDE};next={state:'checking'};await field.fill('one-time-7391#stand-in');await press('Sign in').click();await says('Checking the code…');await settled(()=>posts.at(-1),{provider:'claude',do:'code',code:'one-time-7391#stand-in',mark},'the code goes on');
  assert.ok(!await page.evaluate(()=>(document.documentElement.outerHTML+JSON.stringify(localStorage)).includes('one-time-7391')));
  // another tab started a newer one: this sheet shows that one's page first, and Not now names the one it shows
  mark='second';state={state:'link',url:CLAUDE};await claude.waitFor();assert.equal(await field.count(),0);
  state={state:'expired'};await says('This sign-in ran out. Start a new one to go on.');await press('Close').click();
  // signed in, but no answer: says just that, and Try again asks once more, without a new sign-in; a plan at its limit does work
  test={state:'failed',why:'timeout'};state={state:'none'};next={state:'done',at:new Date(Date.now()+2).toISOString()};await line.click();await says('Signed in, but {} didn’t answer.','Claude');await title('{} isn’t doing the work yet','Claude');await shot('12-no-answer');
  const starts=posts.length;test={state:'limit'};await press('Try again').click();await ends('Your sign-in works. Only its limit is reached.');assert.equal(tests.at(-1).again,true);assert.equal(posts.length,starts);test=testing=null;
  // a link from an email or Telegram, and a tapped notification, open the sheet; an old one with nothing to do says so
  needs=[need('chatgpt')];next={state:'code',code:'QX7K-M42TD',url:DEVICE};state={state:'none'};
  await page.goto('about:blank');await page.goto(base+'/#signin-ai=chatgpt');await sheet.getByText('QX7K-M42TD').waitFor({timeout:15000});
  // a link in the very moment the sheet closes
  await page.evaluate(()=>{document.querySelector('#ai-sheet .snooze-heading button').click();location.hash='chat=ai-signin-chatgpt';dispatchEvent(new HashChangeEvent('hashchange'))});
  await sheet.getByText('QX7K-M42TD').waitFor();await press('Close').click();
  needs=[];await page.evaluate(()=>refresh());await page.evaluate(()=>{location.hash='signin-ai=claude'});await page.getByText(T('You’re signed in to {} already.','Claude')).waitFor();assert.ok(await sheet.isHidden());
  // a notification tapped on a page that was open, which doesn't know yet: it looks first, then opens
  needs=[need('claude')];state={state:'none'};next={state:'link',url:CLAUDE};await page.evaluate(()=>{location.hash='signin-ai=claude'});await claude.waitFor();assert.equal(await page.evaluate(()=>location.hash),'');await press('Not now').click();await sheet.waitFor({state:'hidden'});
  // Codex by a link waits for a press
  posts=[];state={state:'none'};await page.evaluate(()=>{location.hash='signin-ai=codex'});await says('Coding to-dos on your ChatGPT plan');await shot('13-codex-by-link');assert.deepEqual(posts,[]);
  next={state:'code',code:'QX7K-M42TD',url:DEVICE};await press('Sign in').click();await open.waitFor();assert.deepEqual(posts,[{provider:'codex',do:'start'}]);await press('Not now').click();await sheet.waitFor({state:'hidden'});
  // The Machine's own ChatGPT sign-in: its own sheet, nothing asked of the account
  posts=[];own={signed_in:false,dead:true,ended:true,waiting:false};needs=[need('chatgpt')];await page.evaluate(()=>refresh());await line.click();await sheet.getByRole('button',{name:T('Sign in with ChatGPT')}).waitFor();assert.deepEqual([posts,hops],[[],[]]);await press('Not now').click();await sheet.waitFor({state:'hidden'});own=null;
  if(width===390&&scheme==='light'){  // a start whose answer never comes: after a while it asks how it stands, and goes on
   state={state:'none'};next={state:'code',code:'QX7K-M42TD',url:DEVICE};hang=1;posts=[];await page.evaluate(()=>refresh());await line.click();await open.waitFor({timeout:30000});assert.equal(posts.length,1);await press('Close').click();await sheet.waitFor({state:'hidden'})}
  // too many codes, and an account without this: its own page, as before
  needs=[need('chatgpt')];await page.evaluate(()=>refresh());state={state:'none'};next={state:'wait'};await line.click();await says('That was a lot of new codes. Try again in an hour.');await press('Close').last().click();
  // never by itself: it says where it goes, and one press goes there
  status=404;await line.click();await says('You sign in to {} on your account page.','ChatGPT');assert.deepEqual(hops,[]);await shot('20-on-the-account');
  await press('Not now').click();await sheet.waitFor({state:'hidden'});
  // a Machine with a ChatGPT sign-in of its own does that one, here
  own={signed_in:false,ended:false,waiting:false,move:null};await page.evaluate(()=>refresh());await line.click();await sheet.getByRole('button',{name:T('Sign in with ChatGPT')}).waitFor();assert.deepEqual(hops,[]);await press('Not now').click();await sheet.waitFor({state:'hidden'});own=null;await page.evaluate(()=>refresh());
  await line.click();await press('Go to your account').click();await settled(()=>hops,['to=ai'],'goes to the account pages');await page.waitForURL('**/account-hop');
  // an account that answers with an error page: tried again, then its own page is offered; never "You're offline", which only the browser knows
  const away=sheet.getByRole('button',{name:T('Manage on your account'),exact:true}),down=sheet.getByText(T('Can’t reach your account right now.'),{exact:true});
  const never=async()=>assert.equal(await sheet.getByText(T('You’re offline. This goes on by itself once you’re back.')).count(),0);
  hops=[];status=502;await page.goto(base+'/');await line.click();await down.waitFor({timeout:20000});await never();await shot('14-account-down');
  // it answers again: the sheet goes on by itself
  state={state:'none'};next={state:'code',code:'QX7K-M42TD',url:DEVICE};status=200;await open.waitFor({timeout:15000});await away.waitFor({state:'hidden'});
  // the same with a code in view: the code stays
  status=503;await down.waitFor({timeout:20000});await sheet.getByText('QX7K-M42TD').waitFor();await never();await shot('15-account-down-code');
  // a no from the account: Try again, and its own page
  status=200;state={state:'failed',error:'Your Machine is not running right now.'};await press('Try again').waitFor({timeout:15000});await shot('16-failed');await away.click();await settled(()=>hops,['to=ai'],'failed: the account pages');await page.waitForURL('**/account-hop');
  // only the start gets an error page: offered as well
  hops=[];state={state:'none'};broken=1;await page.goto(base+'/');await line.click();await down.waitFor({timeout:20000});await away.click();await settled(()=>hops,['to=ai'],'a start: the account pages');await page.waitForURL('**/account-hop');broken=0;
  await browser.close()}  // each its own: a second context in the same one sometimes hung
 assert.deepEqual(errors,[]);console.log('ok');
}finally{await browser?.close();server.close()}
