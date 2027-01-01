import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings > Model: The Machine's own ChatGPT sign-in (machine/app/chatgpt_own.py). Off: no trace of it. Someone signed in
// through OpenClaw reads what this adds; OpenAI's page opens in a tab; then one row: the account, the usage link, the first
// word that the plan is in use; the second choice only from then on, off; a used-up plan, the switch and signing out. A stand-in server and page: nothing is signed in to.
// SHOT_DIR=<folder> also saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD),posts=[];
const OUT={offered:true,signed_in:false,plan:false,background:false,email:null,welcome:false,failing:false,ended:false,waiting:false,limited:false,problem:null};
const IN={...OUT,signed_in:true,plan:true,email:'robin@larkspur.example',welcome:true};
let own,through=true,kind='plus',refuse=false,ready=false,hops=[],openai='/openai',stores={};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){const mark=url.pathname.startsWith('/brand/logos/'),name=mark?url.pathname.replace('/brand/','dashboard/'):url.pathname.endsWith('.png')?'brand/app-icon-192.png':'';
  try{const bytes=await readFile(new URL('../'+name,import.meta.url));res.setHeader('Content-Type',mark?'image/svg+xml':'image/png');res.end(bytes)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/_machine/setup-bar'){res.end(JSON.stringify({steps:['Mail','Username','Passkey','AI'].map((label,i)=>({label,state:i<3?'done':'now'})),ready}));return}
 if(url.pathname==='/_machine/account-hop'){hops.push(body);res.setHeader('Content-Type','text/html');res.end('<title>setup</title>Setup');return}
 if(url.pathname==='/openai'){res.setHeader('Content-Type','text/html');res.end('<title>OpenAI stand-in</title>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],
  model_status:{model:'openai/example-model',provider:'openai',chatgpt:through,plan:kind,windows:[{label:'5h',used:20}],usage_page:'https://chatgpt.com/codex/cloud/settings/usage',checked_at:new Date().toISOString()},...(own?{chatgpt_own:own}:{}),...stores}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body),more={};if(action!=='chatgpt_own'){res.end('{}');return}posts.push(args);
  if(args.do==='answer'&&refuse){res.statusCode=400;res.end(JSON.stringify({error:'That isn’t the address of this sign-in. Copy all of it, from http://127.0.0.1 on.'}));return}
  if(args.do==='sign_in'){own={...own,waiting:true,away:args.away===true};more.url=openai}else if(args.do==='answer')own={...IN,welcome:false,answered:true,without:'openclaw'};else if(args.do==='cancel')own={...own,waiting:false};else if(args.do==='background')own={...own,background:args.on};
  else if(args.do==='seen')own={...own,welcome:false};else if(args.do==='use')own={...own,taking:true,not_taken:null};else if(args.do==='test')own={...own,trying:true};else{own=OUT;more.confirmed=true}
  res.end(JSON.stringify({...more,chatgpt_own:own}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
// Every other end of a sign-in: the window goes with a line that is true here, and stays only with something to do
const others=async(page,sheet,press,set,ends)=>{
 const went=async v=>{await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));set({...OUT,waiting:true,away:true});await page.evaluate(()=>refresh());await page.evaluate(()=>aiSheet('own'));await sheet.waitFor();set(v)},done={...IN,welcome:false,answered:true};
 await went({...done,without:'included',backup:true});await ends('Signed in. ChatGPT takes over when Included AI is used up.');
 await went({...done,without:'openclaw',move:'switching'});await ends('Signed in. Your Machine switches over in a few minutes.');
 await went({...done,without:'openclaw',answered:false});await ends('ChatGPT hasn’t answered your Machine yet. It tries again by itself, and everything works as before.');
 await went({...done,without:'other'});await ends('You’re signed in to ChatGPT.');
 // nothing else does the work and it didn't answer: never said to work, and one press asks again
 await went({...done,without:'none',answered:false,trying:true});await sheet.getByText('Trying it with a short question.').waitFor({timeout:15000});set({...done,without:'none',answered:false});
 await sheet.getByText('Signed in, but ChatGPT didn’t answer.').waitFor({timeout:15000});await sheet.getByRole('heading',{name:'ChatGPT isn’t doing the work yet'}).waitFor();
 await press('Try again').click();await sheet.getByText('Trying it with a short question.').waitFor();assert.deepEqual(posts.at(-1),{do:'test'});set({...done,without:'none'});await ends('ChatGPT does the work from now on.');
 // no plan it may use, and a new sign-in that failed beside the one that was there
 await went({...done,plan:false,without:'none'});await sheet.getByText('The Machine isn’t allowed to use your plan yet.').waitFor({timeout:15000});await press('Not now').click();await sheet.waitFor({state:'hidden'});
 await went({...done,without:'none',problem:'kept_before'});await sheet.getByText('The new sign-in didn’t answer, so your Machine keeps the one it had.').waitFor({timeout:15000});await sheet.getByRole('heading',{name:'Your AI stays as it was'}).waitFor();await press('Not now').click();await sheet.waitFor({state:'hidden'});
 set({...done,without:'none'});await page.evaluate(()=>refresh());await page.evaluate(()=>aiSheet('own'));await ends('You’re signed in to ChatGPT already.');posts.length=0};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--host-resolver-rules=MAP machine.example 127.0.0.1']});
 // From another device OpenAI's page comes back to that device: The Machine's app hears it, in a browser without it they paste the address
 for(const [width,height,tag,app] of [[1440,900,'desktop',''],[390,844,'phone',''],[1440,900,'desktop','machineDesktop'],[390,844,'phone','machinePhone']]){
  own={...OUT};through=true;posts.length=0;refuse=false;
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='machine.example'?route.continue():route.abort());
  if(app)await context.addInitScript(name=>{window[name]={signIn:true}},app);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#chatgpt-own'),read=()=>page.evaluate(()=>refresh()),button=n=>box.getByRole('button',{name:n,exact:true}),sheet=page.locator('#ai-sheet'),field=sheet.locator('[data-as-address]'),press=n=>sheet.getByRole('button',{name:n,exact:true}),ends=async text=>{await page.locator('#toast.show').getByText(text,{exact:true}).waitFor({timeout:15000});await sheet.waitFor({state:'hidden'})};
  const shot=async n=>{if(!process.env.SHOT_DIR)return;await page.locator('#model-panel').scrollIntoViewIfNeeded();await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}.png`,animations:'disabled'})};
  const begin=async()=>{await page.goto(`http://machine.example:${server.address().port}`);await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="model"]').click();await button('Continue with ChatGPT').waitFor()};
  const back=`http://127.0.0.1:23456/auth/callback?code=one-time-7391&state=${'s'.repeat(64)}`;
  await begin();await shot(app?'elsewhere-app':'elsewhere-browser');
  if(app){ // the app sends OpenAI's page to the browser itself; the stand-in's address leaves this page as it is
   openai='javascript:void 0';await button('Continue with ChatGPT').click();await press('Paste the address').waitFor();
   assert.equal(await field.count(),0);await shot('elsewhere-app-waiting');
   await page.evaluate(q=>dispatchEvent(new CustomEvent('machinesignin',{detail:q})),back.split('?')[1]);await ends('Signed in. What you ask goes straight to ChatGPT now.');await box.getByText('Using ChatGPT plan').waitFor();
   assert.deepEqual(posts,[{do:'sign_in',another:false,away:true},{do:'answer',address:back.split('?')[1]}]);
   own={...OUT,waiting:true,away:true};await read();await button('Show').click();await press('Paste the address').click();await field.waitFor();
   await page.evaluate(()=>dispatchEvent(new CustomEvent('machinesignin',{detail:''})));await press('Not now').click();await button('Continue with ChatGPT').waitFor();assert.equal(posts.at(-1).do,'cancel');
  }else{openai='/openai';
   // what happens comes before ChatGPT's page opens over it: that page ends on one that doesn't open
   await button('Continue with ChatGPT').click();await sheet.getByText('Your browser then shows a page that doesn’t open. That’s right.').waitFor();assert.deepEqual([posts,context.pages().length],[[],1]);
   const [tab]=await Promise.all([context.waitForEvent('page'),press('Sign in with ChatGPT').click()]);await tab.close();await field.waitFor();assert.equal(await sheet.getByText('Waiting for ChatGPT…').count(),0,'theirs to do, nothing to wait for');await shot('elsewhere-paste');
   refuse=true;await field.fill('https://example.com/something-else');await field.press('Enter');await sheet.getByRole('alert').getByText('That isn’t the address of this sign-in.').waitFor();assert.equal(await field.inputValue(),'');
   refuse=false;await field.fill(back);await ends('Signed in. What you ask goes straight to ChatGPT now.');await box.getByText('Using ChatGPT plan').waitFor();assert.deepEqual(posts.at(-1),{do:'answer',address:back});await shot('elsewhere-in-use');
   assert.ok(!(await page.content()).includes('one-time-7391'));
   // Started on the Machine's own computer: only when nothing comes back (a tunnel to it)
   own={...OUT,waiting:true,away:false};await read();await button('Show').click();await press('Cancel').waitFor();assert.equal(await field.count(),0);await press('Paste the address').click();await field.waitFor();
  }
  await context.close();
 }
 // Another browser, where The Machine's app is to be had: the app first, at this same step; the address behind a link
 stores={phone_app_store:{ios:'https://apps.example/ios',android:'https://apps.example/android',phones:1},desktop_app:{on:'linux',get:'https://apps.example/desktop'}};
 for(const [width,height,tag] of [[1440,900,'desktop'],[320,700,'small']])for(const colorScheme of ['light','dark']){
  own={...OUT};posts.length=0;const small=width<600,context=await browser.newContext({viewport:{width,height},isMobile:small,hasTouch:small,locale:'en-US',colorScheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='machine.example'?route.continue():route.abort());
  await context.addInitScript(()=>{window.went=[];navigation.addEventListener('navigate',e=>{if(e.destination.url.startsWith('computer.')){went.push(e.destination.url);e.preventDefault()}})});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const sheet=page.locator('#ai-sheet'),press=n=>sheet.getByRole('button',{name:n,exact:true}),ends=async text=>{await page.locator('#toast.show').getByText(text,{exact:true}).waitFor({timeout:15000});await sheet.waitFor({state:'hidden'})};
  const shot=async n=>{if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}-${colorScheme}.png`,animations:'disabled'})};
  await page.goto(`http://machine.example:${server.address().port}/#connect=chatgpt`);await press('Open in The Machine’s app').waitFor();
  assert.equal(await sheet.locator('[data-as-address]').count(),0);assert.equal(await sheet.locator('button.primary').count(),1);assert.deepEqual(posts,[]);
  assert.equal(await sheet.getByRole('link',{name:'Get the app'}).getAttribute('href'),'https://apps.example/'+(small?'android':'desktop'));
  assert.ok(await sheet.evaluate(e=>e.scrollWidth<=e.clientWidth),'no sideways scroll');await shot('hand');
  await press('Open in The Machine’s app').click();await sheet.getByText('Go on in the app.').waitFor();await shot('hand-sent');
  assert.deepEqual(await page.evaluate(()=>went),[small?'computer.themachine.app://connected?h=connect%3Dchatgpt':'computer.themachine.desktop://open?connect=chatgpt']);
  assert.equal(await sheet.locator('strong').count(),0);own={...OUT,start:true};await page.evaluate(()=>refresh().then(()=>asDraw()));await sheet.getByText('Your Machine then works on your ChatGPT plan').waitFor();assert.equal(await sheet.getByText('Use your ChatGPT plan').count(),0);  // a first one says what it means, before the press
  own={...IN,welcome:false,start:true,taking:true};await sheet.getByText('Trying it with a short question.').waitFor({timeout:15000});assert.equal(await press('Done').count(),0);  // signed in, not in use yet
  await sheet.getByRole('heading',{name:'Signed in to ChatGPT'}).waitFor();
  own={...own,taking:false,not_taken:'ChatGPT didn’t answer.'};await sheet.getByRole('alert').getByText('ChatGPT didn’t answer.').waitFor({timeout:15000});await sheet.getByText('Try again, or use another AI.').waitFor();await sheet.getByRole('heading',{name:'ChatGPT isn’t doing the work yet'}).waitFor();assert.equal(await sheet.getByText('Your Machine then works on your ChatGPT plan').count(),0);await shot('hand-not-taken');assert.equal(await press('Use another AI').count(),1);
  await press('Try again').click();await sheet.getByText('Trying it with a short question.').waitFor();assert.deepEqual(posts,[{do:'use'}]);
  own={...IN,welcome:false,without:'none'};await ends('ChatGPT does the work from now on.');  // done in the app: this page follows
  if(!small&&colorScheme==='light')await others(page,sheet,press,v=>{own=v},ends);
  own={...OUT};await page.evaluate(()=>refresh());await page.evaluate(()=>{location.hash='#connect=chatgpt'});await press('Paste an address instead').click();
  await sheet.getByText('Copy that page’s address, come back here and paste it.').waitFor();
  const [tab]=await Promise.all([context.waitForEvent('page'),press('Sign in with ChatGPT').click()]);await tab.close();await sheet.locator('[data-as-address]').waitFor();
  own=null;await page.goto('about:blank');await page.goto(`http://machine.example:${server.address().port}/#connect=chatgpt`);await page.getByText('This isn’t available on this Machine.').waitFor();
  await context.close();
 }
 // From setup it is a step of setup: the whole page, its step bar, and every way out leads back there, by itself once the AI works
 for(const [width,height,tag] of [[1440,900,'desktop'],[390,844,'phone'],[320,700,'small']])for(const colorScheme of ['light','dark']){
  const small=width<600,context=await browser.newContext({viewport:{width,height},isMobile:small,hasTouch:small,locale:'en-US',colorScheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='machine.example'?route.continue():route.abort());
  await context.addInitScript(()=>{window.went=[];navigation.addEventListener('navigate',e=>{if(e.destination.url.startsWith('computer.')){went.push(e.destination.url);e.preventDefault()}})});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const sheet=page.locator('#ai-sheet'),press=n=>sheet.getByRole('button',{name:n,exact:true}),link=`http://machine.example:${server.address().port}/#connect=chatgpt_setup`;
  const shot=async n=>{if(process.env.SHOT_DIR){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${process.env.SHOT_DIR}/setup-${n}-${tag}-${colorScheme}.png`,animations:'disabled'})}};
  const back=async()=>{await page.getByText('Setup',{exact:true}).waitFor({timeout:15000});assert.deepEqual(hops.splice(0),['to=ai'])},open=async()=>{await page.goto('about:blank');await page.goto(link);await sheet.waitFor()};
  own={...OUT,start:true};posts.length=0;ready=false;await page.goto(link);await press('Open in The Machine’s app').waitFor();
  assert.equal(await sheet.getByRole('heading',{name:'Sign in with ChatGPT'}).count(),1);await sheet.locator('.asu-bar li').nth(3).waitFor();assert.deepEqual(await sheet.locator('.asu-bar li').evaluateAll(l=>l.map(x=>x.className)),['done','done','done','now']);
  const box=await sheet.boundingBox();assert.deepEqual([box.x,box.y,box.height],[0,0,height]);assert.ok(await sheet.evaluate(e=>e.scrollWidth<=e.clientWidth),'no sideways scroll');
  assert.equal(await sheet.locator('button.primary').count(),1);assert.equal(await press('Not now').count(),0);await shot('1-start');
  await press('Open in The Machine’s app').click();await sheet.getByText('Go on in the app.').waitFor();await shot('2-in-the-app');
  assert.deepEqual(await page.evaluate(()=>went),[small?'computer.themachine.app://connected?h=connect%3Dchatgpt_setup':'computer.themachine.desktop://open?connect=chatgpt_setup']);  // as a step of setup there too
  await press('Paste an address instead').click();await press('Sign in with ChatGPT').waitFor();await shot('3-paste-steps');
  const [tab]=await Promise.all([context.waitForEvent('page'),press('Sign in with ChatGPT').click()]);await tab.close();await sheet.locator('[data-as-address]').waitFor();await shot('4-paste');
  own={...IN,welcome:false,start:true,taking:true};await page.evaluate(()=>refresh().then(()=>asDraw()));await sheet.getByText('Trying it with a short question.').waitFor({timeout:15000});await shot('5-trying');
  own={...own,taking:false,not_taken:'ChatGPT didn’t answer.'};await sheet.getByRole('alert').getByText('ChatGPT didn’t answer.').waitFor({timeout:15000});await shot('7-error');
  await press('Try again').click();await sheet.getByText('Trying it with a short question.').waitFor();
  own={...IN,welcome:false};await sheet.getByText('Setup goes on by itself.').waitFor({timeout:15000});await shot('6-works');assert.deepEqual(hops,[]);  // not before the account knows
  ready=true;await back();
  own={...OUT,start:true};await open();await press('Use another AI').click();await back();  // no AI from here: back to the choice
  await open();await sheet.locator('h1').waitFor();await page.keyboard.press('Escape');await back();
  await open();await sheet.locator('h1').waitFor();await page.goto('about:blank');await page.goto(link.split('#')[0]);await sheet.locator('.asu-bar').waitFor();  // loaded again: still that step
  own=null;await page.evaluate(()=>localStorage.clear());await page.goto('about:blank');await page.goto(link);await back();  // not to be had here
  if(!small){await context.addInitScript(()=>{window.machineDesktop={signIn:1}});own={...IN,welcome:false};await page.goto('about:blank');await page.goto(link);await sheet.getByText('Go on in your browser.').waitFor();await press('Back to setup').click();await back()}  // the desktop app
  await context.close();
 }
 stores={};
 openai='/openai';
 for(const [width,height,tag,scheme] of [[1440,900,'desktop','light'],[390,844,'phone','light'],[1440,900,'desktop','dark'],[390,844,'phone','dark'],[320,700,'small','light']]){
  own=null;through=true;posts.length=0;
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#chatgpt-own'),read=()=>page.evaluate(()=>refresh()),button=n=>box.getByRole('button',{name:n,exact:true}),sheet=page.locator('#ai-sheet'),press=n=>sheet.getByRole('button',{name:n,exact:true}),flip=box.getByRole('switch',{name:'Also for work it does by itself'});
  const shot=async n=>{if(!process.env.SHOT_DIR)return;await box.scrollIntoViewIfNeeded();await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}-${scheme}.png`,animations:'disabled'})};
  await page.goto('http://127.0.0.1:'+server.address().port);await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="model"]').click();
  await page.locator('#model-panel strong').first().waitFor();assert.equal(await box.count(),0);
  own={...OUT};await read();await button('Continue with ChatGPT').waitFor();
  await box.getByText('Faster answers with ChatGPT').waitFor();assert.equal(await flip.count(),0);
  await box.getByText('Your question and the messages needed to answer it go to OpenAI.').waitFor();  // before the press: what goes where
  assert.equal(await box.getByRole('link',{name:'Privacy'}).getAttribute('href'),'https://themachine.computer/privacy');await shot('offer');
  through=false;await read();await box.getByText('Use your ChatGPT plan').waitFor();await shot('offer-other');through=true;await read();
  // The reset row's button stays on the card, in the longest languages too (French, Italian, Korean, Russian)
  for(const words of ['See resets in ChatGPT','Voir les réinitialisations dans ChatGPT','Vedi gli azzeramenti in ChatGPT','ChatGPT에서 초기화 내역 보기','Посмотреть сбросы в ChatGPT']){
   const fits=await page.evaluate(w=>{const row=document.querySelector('#model-panel .mp-resets'),a=row.querySelector('a');a.textContent=w;const r=a.getBoundingClientRect(),c=row.getBoundingClientRect();return {left:r.left-c.left,right:c.right-r.right,cut:a.scrollWidth-a.clientWidth}},words);
   assert.ok(fits.left>=15&&fits.right>=15&&fits.cut<=0,words+JSON.stringify(fits));if(words.startsWith('Voir'))await shot('resets-fr')}
  const [tab]=await Promise.all([context.waitForEvent('page'),button('Continue with ChatGPT').click()]);await tab.waitForURL('**/openai');await tab.close();
  assert.deepEqual(posts,[{do:'sign_in',another:false}]);
  await sheet.getByText('Waiting for ChatGPT…').waitFor();if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/waiting-${tag}-${scheme}.png`,animations:'disabled'});
  // OpenAI says no on its own page and sends nothing back: the way on is here, with who can allow it
  {const [again]=await Promise.all([context.waitForEvent('page'),press('Open ChatGPT again').click()]);await again.waitForURL('**/openai');await again.close();assert.equal(posts.pop().do,'sign_in')}
  await press('Close').click();await box.getByText('Waiting for ChatGPT…').waitFor();await shot('waiting-row');
  // Their admin has to allow it: that one thing, the rest behind More
  own={...OUT,problem:'not_allowed'};await read();await box.getByText('Your work plan needs one setting first: set Use ChatGPT plan to Allowed.').waitFor();const kept=box.getByText('Without it, everything keeps working as it does now.');assert.equal(await kept.isVisible(),false);await shot('not-allowed');await box.getByText('More',{exact:true}).click();await kept.waitFor();await shot('not-allowed-more');
  for(const [problem,line] of [['declined','It wasn’t allowed on ChatGPT’s page. You can try again.'],['expired','That took too long. Try again.'],['openai_unreachable','ChatGPT can’t be reached right now. Try again in a few minutes.'],['not_saved','Your Machine couldn’t save the sign-in. Try again.'],['turned_down','ChatGPT didn’t accept this sign-in, so nothing changed. It needs a paid plan: Go, Plus, Pro or Business. If you have one, try again.'],['identity','The sign-in didn’t finish. Try again.']]){own={...OUT,problem};await read();await box.getByText(line,{exact:true}).waitFor();await button('Continue with ChatGPT').waitFor();if(problem==='not_allowed'){assert.equal(await box.locator('.upkeep-error').count(),0);await shot('not-allowed')}}
  // One setting of a work plan's admin: a personal plan never reads about it, an unknown one only after a try, a Business one before the press
  const setting=box.getByRole('link',{name:'Open the setting ↗'});
  for(const [plan,problem,shows] of [['plus',null,false],['plus','expired',false],['pro 5x','expired',false],[null,'expired',true],['enterprise','expired',true],['business',null,true],['team',null,true]]){kind=plan;own={...OUT,problem};await page.evaluate(()=>{cgTried=false});await read();await button('Continue with ChatGPT').waitFor();assert.equal(await setting.count(),shows?1:0,`${plan} ${problem}`)}
  for(const [plan,line] of [[null,'On a work plan? Set Use ChatGPT plan to Allowed first.'],['business','Your work plan needs one setting first: set Use ChatGPT plan to Allowed.']]){kind=plan;own={...OUT,problem:'expired'};await read();await box.getByText(line).waitFor()}
  // Free can't use it: said before the press where the plan isn't known
  for(const [plan,shows] of [['plus',0],['go',0],['business',0],[null,1]]){kind=plan;own={...OUT};await read();await button('Continue with ChatGPT').waitFor();assert.equal(await box.getByText('It needs a paid plan: Go, Plus, Pro or Business.').count(),shows,plan)}
  for(const [plan,shows] of [['plus',0],['free',1],[null,1]]){kind=plan;own={...OUT,problem:'declined'};await read();await button('Continue with ChatGPT').waitFor();assert.equal(await box.getByText('It wasn’t allowed on ChatGPT’s page. You can try again. It needs a paid plan: Go, Plus, Pro or Business.').count(),shows,'declined '+plan)}
  kind=null;own={...OUT};await read();
  await box.getByText('ChatGPT’s page will say it hasn’t verified The Machine. That’s expected.',{exact:true}).waitFor();
  kind=null;own={...OUT};await read();await setting.waitFor({state:'detached'});own={...OUT,waiting:true};await read();await button('Show').click();await press('Cancel').click();await setting.waitFor();
  kind='business';own={...OUT};await read();assert.equal(await setting.getAttribute('href'),'https://admin.openai.com/external-access?app=dynamic_agent&view=scopes');await shot('work-plan');
  await context.grantPermissions(['clipboard-read','clipboard-write']);await button('Copy a note for them').click();await page.waitForFunction(async()=>(await navigator.clipboard.readText()).includes('dynamic_agent&view=scopes and set “Use ChatGPT plan” to Allowed'));
  kind='plus';posts.length=1;
  own={...OUT,waiting:true};await read();
  await button('Show').click();await press('Cancel').click();await button('Continue with ChatGPT').waitFor();
  own={...OUT,problem:'other_account'};await read();
  const [other]=await Promise.all([context.waitForEvent('page'),button('Use another account').click()]);await other.close();await press('Close').click();
  for(let i=0;i<100&&!posts.at(-1).another;i++)await new Promise(ok=>setTimeout(ok,50));  // the tab opens before the click's request is in
  assert.equal(posts.at(-1).another,true);
  own={...IN};await read();const first=box.getByText('You manage usage in ChatGPT’s settings.');await first.waitFor();assert.equal(await flip.getAttribute('aria-checked'),'false');
  await box.getByText('The messages for these go to OpenAI too.').waitFor();await shot('first');
  await button('Got it').click();await first.waitFor({state:'detached'});await shot('in-use');
  assert.equal(await box.getByRole('link',{name:'Manage usage'}).getAttribute('href'),'https://chatgpt.com/settings/usage');
  await flip.click();await page.waitForFunction(()=>state.chatgpt_own.background);assert.deepEqual(posts.at(-1),{do:'background',on:true});
  own={...own,limited:true};await read();await box.getByText('Usage limit reached').waitFor();await shot('limit');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('#chatgpt-own').getBoundingClientRect().right<=innerWidth));
  // What goes on without it, per Machine
  for(const [without,backup,says] of [['none',false,'Your Machine stops working until you choose an AI again.'],['openclaw',false,'Your Machine keeps working, with answers a little slower.'],['other',false,'Your Machine keeps working with the AI it uses now.'],
   ['included',false,'Included AI keeps doing the work.'],['included',true,'Included AI keeps doing the work, but ChatGPT no longer takes over when it’s used up.']]){
   own={...own,without,backup};await read();let asked='';page.once('dialog',d=>{asked=d.message();d.dismiss()});await button('Sign out').click();assert.equal(asked,'Sign out of ChatGPT here? '+says)}
  own={...own,without:'openclaw',backup:false};await read();
  page.once('dialog',d=>d.accept());await button('Sign out').click();await button('Continue with ChatGPT').waitFor();assert.deepEqual(posts.at(-1),{do:'sign_out'});
  assert.equal(await flip.count(),0);
  own={...IN,plan:false};await read();await button('Continue with ChatGPT').waitFor();await button('Sign out').waitFor();await shot('no-plan');
  own={...OUT,ended:true};await read();await box.getByText('ChatGPT ended this sign-in. Sign in again.').waitFor();
  // A Machine without OpenClaw on another AI: the sign-in makes their plan its AI, so what that means stands above the button and goes along as the yes
  const starts='Your Machine then works on your ChatGPT plan: what you ask it, and the reviews, briefs and drafts it does by itself. The messages for these go to OpenAI.';
  own={...OUT,start:true};through=false;await read();await box.getByText(starts).waitFor();await shot('start');
  {const [tab]=await Promise.all([context.waitForEvent('page'),button('Continue with ChatGPT').click()]);await tab.close();await press('Close').click();assert.deepEqual(posts.at(-1),{do:'sign_in',another:false,background:true})}
  own={...IN,welcome:false,start:true,taking:false,not_taken:'ChatGPT did not answer, so nothing changed.'};await read();await box.getByText('ChatGPT did not answer, so nothing changed.').waitFor();assert.equal(await flip.count(),0);assert.equal(await box.getByText('Using ChatGPT plan').count(),0);await shot('start-again');
  await button('Use ChatGPT').click();for(let i=0;i<100&&posts.at(-1).do!=='use';i++)await new Promise(ok=>setTimeout(ok,50));assert.deepEqual(posts.at(-1),{do:'use'});
  own={...IN,welcome:false,start:true,taking:true};await read();await box.getByText('Trying it with a short question. This can take a minute.').waitFor();assert.ok(await button('Use ChatGPT').isDisabled());
  through=true;
  own=null;await read();await box.waitFor({state:'hidden'});
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok - our own ChatGPT sign-in: off by default, a second choice once signed in that starts off, and one way out');
}finally{await browser?.close();server.close()}
