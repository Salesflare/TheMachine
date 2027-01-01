import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir, readFile} from 'node:fs/promises';
import {brandFile, dashboardPage, screenshot} from './dashboard-page.mjs';
import {quiet,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Choosing the AI on a hosted Machine (dashboard/shell-ai-pick.js): one window from Needs you and Settings, Model, every button
// in it, and how each choice ends. The AI in use stays until the new one answered. A stand-in account and Machine: nothing is
// signed in to and no key is real. SHOTS=<folder> saves pictures, WIDTH=390 at one size, LANG_UI=nl for another language.
const dashboard=await dashboardPage(),shots=process.env.SHOTS,ui=process.env.LANG_UI||'en';if(shots)await mkdir(shots,{recursive:true});
const words=ui==='en'?{}:JSON.parse(await readFile(new URL(`../i18n/${ui}.json`,import.meta.url)));
const T=(k,...a)=>{let s=words[k]||k;for(const x of a)s=s.replace('{}',x);return s};
const CLAUDE='https://claude.ai/oauth/authorize?code=true&client_id=stand-in',MANAGE='https://account.example/setup',KEY='made-up-example-value-only',ago=m=>new Date(Date.now()-m*6e4).toISOString();
const NAMES={included:'Included AI',chatgpt:'ChatGPT',claude:'Claude',openai:'OpenAI',anthropic:'Anthropic',mistral:'Mistral'};
let using,have,ended,going,refused,posts,signins,login,status,hops,why,own,full,hold,busy,old;
const reset=()=>{using=null;have=new Set;ended=null;going=null;refused=null;posts=[];signins=[];login={state:'none'};status=200;hops=[];why=null;own=null;full=false;hold=null;busy=false;old=null};reset();
const row=ai=>({ai,...ai==='chatgpt'&&own?{own:true}:{},state:ended===ai?'ended':using===ai?'in_use':ai==='included'?full?'used_up':'use':have.has(ai)?'use':'sign_in',...ai==='included'&&full?{resets_at:Date.UTC(new Date().getUTCFullYear(),new Date().getUTCMonth()+1,1)/1e3}:{}});
const view=()=>({using,name:NAMES[using]||'',rows:['included','chatgpt','claude'].map(row),keys:['openai','anthropic','mistral'].map(id=>({id,name:NAMES[id]})),going});
const box=()=>{const source=using==='included'?'included':'own';return {offered:true,source,want:source,used:1,cap:20,unit:'usd',used_up:false,own:!!using&&using!=='included',error:null,...old}};
const start=ai=>{going={ai,name:NAMES[ai],step:'trying'}},end=()=>{going=why?{...going,step:'failed',why}:{...going,step:'done'};if(!why){using=going.ai;have.add(going.ai);if(ended===going.ai)ended=null}};
const answer=()=>({suggestions:[{id:'a1'.repeat(8),title:'Answer Dana about the workshop on Thursday',body:'Dana asks whether fourteen chairs are enough.',status:'pending',scope:'work',created_at:ago(40),event_ids:[1],source_line:'Gmail'}],
 promises:[],suggestion_counts:{pending:1},decisions:[],analyses:[],deliveries:[],review_health:{last_completed:ago(4)},review_runs:[],review_live:{runs:[]},reviews_on:true,check:{reviewed:ago(4),waiting:0},setup_hints:[],
 connectors:[{id:'mail',service:'gmail',email:'robin@larkspur.example',display_name:'Gmail',status:'ok'}],manage_url:MANAGE,account_url:'https://account.example/account',chatgpt_own:own,hours:{days:[1,2,3,4,5],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC'},
 skills:{skills:[],waiting:0,targets:[],folder:'skills/the-machine'},model_usage:[],chat_model:{known:false,models:[],background:'openai/gpt-6.2-sol',drafts:null},
 needs_you:using?[]:[{id:'no-ai',text:'Choose your AI. Nothing gets checked until your Machine has one.',url:MANAGE+'?step=model#model',action:'Choose',sheet:'pick',stay:true}],
 model_status:{model:'openai/gpt-6.2-sol',provider:'openai',chatgpt:using==='chatgpt',windows:[],checked_at:ago(1)},
 locale:{locale:'en-US',region:'US',language:ui,language_set:true,clock:'24',date_locale:'en-US',languages:{en:'English',nl:'Nederlands'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){const file=url.pathname.startsWith('/brand/logos/')?new URL('../dashboard/'+url.pathname.slice(7),import.meta.url):brandFile(url.pathname);
  try{const b=await readFile(file),ext=url.pathname.split('.').pop();res.setHeader('Content-Type',{svg:'image/svg+xml',png:'image/png',woff2:'font/woff2'}[ext]||'application/octet-stream');res.end(b)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/i18n'||url.pathname.startsWith('/i18n')){res.end(JSON.stringify(words));return}
 if(url.pathname==='/_machine/account-hop'){hops.push(body);res.setHeader('Content-Type','text/html');res.end('<title>account</title>');return}
 if(url.pathname==='/_machine/account'){res.end(JSON.stringify({email:'robin@larkspur.example',hop:true,plan:null,server:null,connections:[],fleets:[],actions:['account'],links:{},ai:box()}));return}
 if(url.pathname==='/_machine/ai-pick'){res.statusCode=status;if(status!==200){res.end('');return}
  if(req.method==='POST'){const b=JSON.parse(body);posts.push(b);if(hold)await hold;if(busy){res.end(JSON.stringify({...view(),busy:true}));return}if(b.key){if(refused){res.end(JSON.stringify({...view(),refused}));return}start(b.provider)}else start(b.ai)}
  res.end(JSON.stringify(view()));return}
 if(url.pathname==='/_machine/ai-signin'){if(req.method==='POST'){const b=JSON.parse(body);signins.push(b);login=b.do==='stop'?{state:'none'}:b.do==='code'?{state:'done',at:new Date().toISOString()}:{state:'link',url:CLAUDE};if(b.do==='code')start(b.provider)}
  res.end(JSON.stringify({provider:'claude',...login,...login.state==='none'?{}:{mark:'first'}}));return}
 if(url.pathname==='/_machine/ai'){res.end(JSON.stringify(box()));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(answer()));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
try{
 const sizes=[[390,844],[1440,900],[320,640]].filter(([w])=>!process.env.WIDTH||w===+process.env.WIDTH);
 for(const [width,height] of sizes)for(const scheme of width===320?['light']:['light','dark']){reset();
  browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,colorScheme:scheme,locale:'en-US',deviceScaleFactor:shots?2:1});
  await context.route('**/*',route=>{const h=new URL(route.request().url()).hostname;return h==='127.0.0.1'?route.continue():/claude/.test(h)?route.fulfill({contentType:'text/html',body:'<title>provider stand-in</title>'}):route.abort()});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(`${width}: ${e.message}`));
  const sheet=page.locator('#ai-sheet'),press=k=>sheet.getByRole('button',{name:T(k),exact:true}),says=(k,...a)=>sheet.getByText(T(k,...a),{exact:true}).waitFor({timeout:15000}),title=(k,...a)=>sheet.getByRole('heading',{name:T(k,...a),exact:true}).waitFor({timeout:15000});
  const ends=async(k,...a)=>{await page.locator('#toast.show').getByText(T(k,...a),{exact:true}).waitFor({timeout:15000});await sheet.waitFor({state:'hidden'})},quietToast=()=>page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));
  const close=()=>sheet.locator('.snooze-heading button').click(),goesOn=n=>sheet.getByText(T('{} keeps doing the work until then.',n)).waitFor({timeout:15000});
  const on=(ai,k)=>sheet.locator('.ap-list').getByRole('button',{name:`${NAMES[ai]}: ${T(k)}`,exact:true}),rows=()=>sheet.locator('.ap-list li').evaluateAll(l=>l.map(e=>[e.querySelector('b').textContent,(e.querySelector('button,.ap-used')||{}).textContent||'']));
  const shot=async n=>{await page.mouse.move(2,2);
   const r=await page.evaluate(()=>{const d=document.querySelector('#ai-sheet'),b=d.getBoundingClientRect();return {wide:document.documentElement.scrollWidth>innerWidth,left:b.left,right:innerWidth-b.right,main:d.querySelectorAll('.primary').length,
    acts:[...d.querySelectorAll('.ap-list :is(button,.ap-used)')].map(e=>Math.round(e.getBoundingClientRect().left)),out:[...d.querySelectorAll('button,a,p,input,select,small')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.left<b.left||r.right>b.right+.5)}).map(e=>e.textContent)}});
   assert.ok(!r.wide&&r.left>=0&&r.right>=0&&!r.out.length&&new Set(r.acts).size<=1,`${n} ${width} ${JSON.stringify(r)}`);assert.ok(r.main<=(/^(choose|change|ended|used)/.test(n)?0:1),n);
   if(shots&&width>320){await page.evaluate(()=>document.activeElement?.blur?.());await quiet(page,undefined,{frames:3});await screenshot(page,`${shots}/${n}-${width}-${scheme}.png`)}};
  const shotBox=async n=>{if(shots&&width>320)await page.locator('#settings-model').screenshot({path:`${shots}/${n}-${width}-${scheme}.png`})};
  const settings=page.locator('#ai-source'),change=page.locator('#settings-model [data-ai-sheet="pick"]').first();
  await page.goto(base+'/');
  // From Needs you: the first time. Escape and × close it, and the focus goes back to what opened it
  const line=page.locator('#needs-you a[data-ai-sheet="pick"]');await line.waitFor();await line.click();await title('Pick your AI');
  assert.deepEqual(await rows(),[['Included AI',T('Use it')],['ChatGPT',T('Sign in')],['Claude',T('Sign in')]]);await shot('choose');
  await close();await sheet.waitFor({state:'hidden'});await line.click();await title('Pick your AI');
  // Included AI: one press, the question, then it works
  await on('included','Use it').click();await says('Trying {} with a short question. This can take a minute.','Included AI');assert.deepEqual(posts,[{ai:'included'}]);end();
  await ends('{} does the work from now on.','Included AI');await quietToast();await line.waitFor({state:'detached'});
  // From Settings, Model, with one that works: Claude, signed in to in the same window; the one in use is said to go on
  using='chatgpt';have=new Set(['chatgpt']);going=null;await page.goto(base+'/#settings/model');await page.reload();await change.click();await title('Change your AI');
  assert.deepEqual(await rows(),[['Included AI',T('Use it')],['ChatGPT',T('In use')],['Claude',T('Sign in')]]);await shot('change');
  await on('claude','Sign in').click();await title('Sign in to {}','Claude');const away=context.waitForEvent('page');await sheet.getByText(T('Open Claude'),{exact:true}).click();await (await away).close();
  await sheet.locator('input[name=code]').fill('stand-in-code');await press('Sign in').click();await says('Trying {} with a short question. This can take a minute.','Claude');await goesOn('ChatGPT');await shot('trying');
  assert.deepEqual(signins.map(b=>[b.do,b.use]),[['start',true],['code',undefined]]);why='rate_limit';end();
  await says('{} is at its usage limit, so nothing changed.','Claude');await title('Your AI stays as it was');await shot('stays');have.add('claude');
  // Try again asks it again; closed meanwhile, the change goes on, and the next window follows it
  await press('Try again').click();await goesOn('ChatGPT');assert.deepEqual(posts.at(-1),{ai:'claude'});await close();await sheet.waitFor({state:'hidden'});
  why=null;await change.click();await says('Trying {} with a short question. This can take a minute.','Claude');end();await ends('{} does the work from now on.','Claude');if(shots&&width>320)await screenshot(page,`${shots}/works-${width}-${scheme}.png`);await quietToast();
  // A key: Back, one the provider refuses stays in its field, then one that works
  await change.click();await on('chatgpt','Use it').waitFor();await press('Use an API key').click();await title('Use an API key');await shot('key');await press('Back').click();await title('Change your AI');await press('Use an API key').click();
  const field=sheet.locator('input[name=key]'),count=posts.length;await press('Connect').click();await field.fill(KEY);await press('Connect').click();assert.equal(await sheet.locator('select').inputValue(),'');assert.equal(posts.length,count,'no key typed or no service chosen: nothing sent');
  await sheet.locator('select').selectOption('anthropic');refused={text:'That key didn’t work. Check it and paste it again.',names:[]};let free;hold=new Promise(r=>{free=r});await press('Connect').click();await says('Trying your key with a short question…');await shot('key-trying');hold=null;free();
  await says('{} didn’t accept this key. Copy it again, or make a new one.','Anthropic');assert.equal(await field.inputValue(),KEY);assert.equal(await sheet.locator('select').inputValue(),'anthropic');await shot('key-refused');
  refused={text:'Your {} account has no credits, or it reached its spending limit. Add credits or raise the limit, then save the key again.',names:['Anthropic']};await press('Connect').click();await says(refused.text,'Anthropic');
  refused=null;await press('Connect').click();await says('Trying {} with a short question. This can take a minute.',T('{} key','Anthropic'));assert.deepEqual(posts.at(-1),{provider:'anthropic',key:KEY});why='no_answer';end();
  await says('{} didn’t answer, so nothing changed.',T('{} key','Anthropic'));assert.equal((await page.evaluate(()=>JSON.stringify({...localStorage,...sessionStorage})+document.documentElement.outerHTML)).includes(KEY),false,'the key stays nowhere');
  // Try again keeps the service of that try, also in a window that only followed it
  await press('Try again').click();await title('Use an API key');assert.equal(await sheet.locator('select').inputValue(),'anthropic');assert.equal(await field.inputValue(),'');
  await close();start('anthropic');await change.click();await says('Trying {} with a short question. This can take a minute.',T('{} key','Anthropic'));end();await press('Try again').click();assert.equal(await sheet.locator('select').inputValue(),'anthropic');await press('Back').click();await title('Change your AI');going=null;why=null;
  // Another try goes on already, from another tab: said, and that one is followed
  using='chatgpt';busy=true;going=null;await close();await change.click();await on('included','Use it').waitFor();start('claude');await on('included','Use it').click();await says('Already trying another AI');await goesOn('ChatGPT');await shot('already');busy=false;why='no_answer';end();await press('Use another AI').click();await title('Change your AI');assert.equal(await sheet.getByText(T('Already trying another AI'),{exact:true}).count(),0);going=null;why=null;
  // A key that works: the window goes, and the line names it
  await close();going=null;why=null;using='chatgpt';await change.click();await press('Use an API key').click();await sheet.locator('select').selectOption('openai');await field.fill(KEY);await press('Connect').click();await says('Trying {} with a short question. This can take a minute.',T('{} key','OpenAI'));end();await ends('Your {} key does the work from now on.','OpenAI');await quietToast();
  // One key does the work: said above the choice. A sign-in that ended, and Included AI used up
  going=null;using='openai';await change.click();await says('Your {} key is doing the work.','OpenAI');
  await close();using='claude';ended='claude';full=true;await change.click();await says('Your sign-in ended.');assert.deepEqual((await rows()).map(r=>r[1]),['',T('Use it'),T('Sign in again')]);await shot('ended');
  // A switch to their own that failed before: the window is there, and closed halfway Settings follows the choice by itself until it is settled
  await close();going=null;ended=null;why=null;using='included';have=new Set(['claude','chatgpt']);old={want:'own',own:true,error:'x (timeout)',why:'timeout'};await page.goto('about:blank');await page.goto(base+'/#settings/model');
  const failed=settings.getByText(T('The switch didn’t finish.'));await failed.waitFor();await shotBox('unfinished');await change.click();await on('claude','Use it').click();await says('Trying {} with a short question. This can take a minute.','Claude');await close();await sheet.waitFor({state:'hidden'});
  const again=()=>page.waitForResponse(r=>r.url().endsWith('/_machine/ai-pick'));await again();assert.ok(await failed.isVisible());const last=again();old=null;end();await last;await ends('{} does the work from now on.','Claude');await failed.waitFor({state:'detached',timeout:15000});await settings.locator('input[value="own"]:checked').waitFor();await shotBox('followed');
  assert.ok(!await sheet.isVisible());assert.ok(!await page.waitForRequest(r=>r.url().endsWith('/_machine/ai-pick'),{timeout:5600}).catch(()=>null),'settled: not asked any more');await change.click();await title('Change your AI');
  // Their account doesn't answer: said, with Try again; then a link in a message opens the same window
  await close();status=502;await change.click();await says('Can’t reach your account right now.');await shot('down');status=200;ended=null;await press('Try again').click();await on('chatgpt','Use it').waitFor();
  await page.goto('about:blank');await page.goto(base+'/#signin-ai=pick');await title('Change your AI');
  // The Machine's own ChatGPT sign-in has its own steps; an account that can't do any of this gets its own page
  if(width!==320){await page.goto('about:blank');status=404;await page.goto(base+'/#signin-ai=pick');await settled(()=>hops,['to=ai'],'goes to the account');await page.waitForURL('**/account-hop')}
  await browser.close();browser=null}
 assert.deepEqual(errors,[]);console.log('ok: every choice of AI in one window')
}finally{await browser?.close();server.close()}
