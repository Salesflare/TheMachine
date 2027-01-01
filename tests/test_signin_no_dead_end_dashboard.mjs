import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The ChatGPT sign-in sheet in another browser than The Machine's app never ends in a spinner: an app that doesn't open, one
// that opens and does nothing, a page that loads again, and a link that ran out each go on to the steps that work here.
// A stand-in server and page: nothing is signed in to. SHOTS=<folder> also saves a picture of every state.
const dashboard=await dashboardPage(process.env.DASHBOARD),posts=[];
const OUT={offered:true,signed_in:false,plan:false,background:false,email:null,welcome:false,failing:false,ended:true,waiting:false,limited:false,problem:null};
let own,late=false,phones=0;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/openai'){res.setHeader('Content-Type','text/html');res.end('<title>OpenAI stand-in</title>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],
  model_status:{model:'openai/example-model',provider:'openai',chatgpt:true,plan:'plus',windows:[]},chatgpt_own:own,
  phone_app_store:{ios:'https://apps.example/ios',android:'https://apps.example/android',phones},desktop_app:{on:'linux',get:'https://apps.example/desktop'}}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body);if(action!=='chatgpt_own'){res.end('{}');return}posts.push(args.do);
  if(args.do==='answer'&&late){own={...OUT,problem:'expired'};res.statusCode=400;res.end(JSON.stringify({error:'This sign-in has ended. Start again.'}));return}
  if(args.do==='sign_in')own={...OUT,waiting:true,away:true};
  res.end(JSON.stringify({chatgpt_own:own,...(args.do==='sign_in'?{url:'/openai'}:{})}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const at=`http://machine.example:${server.address().port}/#connect=chatgpt`,shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--host-resolver-rules=MAP machine.example 127.0.0.1']});
 for(const [width,height,colorScheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light']]){
  const phone=width<600;
  const open=async({known=0,userAgent,app}={})=>{own={...OUT};late=false;phones=known;posts.length=0;
   const context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,locale:'en-US',colorScheme,deviceScaleFactor:shots?2:1,...(userAgent?{userAgent}:{})});
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='machine.example'?route.continue():route.abort());
   await context.addInitScript(()=>{window.went=[];window.away=false;window.looks=0;const has=document.hasFocus.bind(document);document.hasFocus=()=>{looks++;return !window.away&&has()};
    navigation.addEventListener('navigate',e=>{if(e.destination.url.startsWith('computer.')){went.push(e.destination.url);e.preventDefault()}})});
   if(app)await context.addInitScript(()=>{window.machinePhone={signIn:true}});
   const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const sheet=page.locator('#ai-sheet');
   const press=n=>sheet.getByRole('button',{name:n,exact:true}),says=n=>sheet.getByText(n,{exact:true}).waitFor({timeout:15000});
   const calm=async()=>assert.equal(await sheet.locator('.spin').count(),0,'no spinner');
   const shot=async n=>{assert.ok(await sheet.evaluate(e=>e.scrollWidth<=e.clientWidth),n+': no sideways scroll');if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/${n}-${width}-${colorScheme}.png`,animations:'disabled'})}};
   const signIn=async()=>{const [tab]=await Promise.all([context.waitForEvent('page'),press('Sign in with ChatGPT').click()]);await tab.close();await sheet.locator('[data-as-address]').waitFor()};
   await page.goto(at);await sheet.waitFor();return {context,page,sheet,press,says,calm,shot,signIn}};
  const GONE='The app didn’t open. You can sign in here.',BACK='Not signed in yet. You can also do it here.',LATE='That link ran out. Sign in once more to get a new one.';
  const store='https://apps.example/'+(phone?'android':'desktop');

  if(phone){ // no phone with the app is known here: the steps first, the app as a link, and nothing ends in a spinner when it isn't there
   const {context,page,sheet,press,says,calm,shot,signIn}=await open();
   await press('Sign in with ChatGPT').waitFor();await calm();await shot('1-steps-first');
   await press('Open in The Machine’s app').click();await says(GONE);await calm();assert.equal((await page.evaluate(()=>went)).length,1);
   await press('Sign in with ChatGPT').waitFor();await context.close()}

  { // the app first; it doesn't open: the same steps by themselves, and where to get it
   const {context,page,sheet,press,says,calm,shot,signIn}=await open({known:1});
   await press('Open in The Machine’s app').waitFor();assert.equal(await press('Sign in with ChatGPT').count(),0);await shot('2-app-first');
   await press('Open in The Machine’s app').click();await says('Go on in the app.');await shot('3-opening');
   await says(GONE);await calm();assert.equal(await sheet.getByRole('link',{name:'Get the app'}).getAttribute('href'),store);assert.equal(await press('Open in The Machine’s app').count(),0);await shot('4-did-not-open');
   await signIn();await says('The link works for 30 minutes.');await calm();await shot('5-paste');
   // the phone put this page away meanwhile: it comes back at the field, not at the app
   await page.goto('about:blank');await page.goto(at.split('#')[0]);await sheet.locator('[data-as-address]').waitFor();assert.equal(await press('Open in The Machine’s app').count(),0);
   late=true;await sheet.locator('[data-as-address]').fill('http://127.0.0.1:23456/auth/callback?code=c&state='+'s'.repeat(64));
   await says(LATE);await calm();assert.equal(await sheet.locator('[data-as-address]').count(),0);await shot('6-link-ran-out');
   late=false;await signIn();assert.deepEqual(posts,['sign_in','answer','sign_in']);assert.equal(await sheet.getByText(LATE).count(),0);await context.close()}

  { // the app opens and nothing comes of it (not connected to this Machine, or an old one): back here, the steps. Then it does start there
   const {context,page,sheet,press,says,calm,shot}=await open({known:1});
   await press('Open in The Machine’s app').click();await page.evaluate(()=>{away=true;looks=0});await page.waitForFunction(()=>looks>7);  // the page looks every half second whether they are back
   assert.equal(await sheet.getByText(GONE).count(),0,'away: nothing changes');await page.evaluate(()=>{away=false});
   await says(BACK);await calm();assert.equal(await press('Sign in with ChatGPT').count(),1);await shot('7-came-back');
   own={...OUT,waiting:true,away:true};await says('Go on in the app.');own={...OUT,ended:false,signed_in:true,plan:true,answered:true,without:'none'};await page.locator('#toast.show').getByText('ChatGPT does the work').waitFor({timeout:15000});await sheet.waitFor({state:'hidden'});await context.close()}

  { // it goes on in the app: said without a spinner, and this page follows
   const {context,page,sheet,press,says,calm,shot}=await open({known:1});
   await press('Open in The Machine’s app').click();await page.evaluate(()=>{away=true;looks=0});own={...OUT,waiting:true,away:true};await page.waitForFunction(()=>looks>1);await page.evaluate(()=>{away=false});
   await sheet.locator('.spin').waitFor({state:'detached',timeout:15000});await says('Go on in the app.');await shot('8-goes-on-there');
   own={...OUT,ended:false,signed_in:true,plan:true,answered:true,without:'none'};await page.locator('#toast.show').getByText('ChatGPT does the work').waitFor({timeout:15000});await sheet.waitFor({state:'hidden'});await context.close()}

  if(phone){ // our app from before it heard the answer: the steps, without a promise it can't keep. Today's: when it stops listening, the field
   const old=await open({userAgent:'Mozilla/5.0 (Linux; Android 14) TheMachineApp/1'});
   await old.press('Sign in with ChatGPT').waitFor();assert.equal(await old.sheet.getByText('In The Machine’s app you skip steps 2 and 3.').count(),0);assert.equal(await old.press('Open in The Machine’s app').count(),0);await old.context.close();
   const now=await open({app:true});own={...OUT,waiting:true,away:true};await now.page.evaluate(()=>refresh().then(()=>asDraw()));await now.says('Waiting for ChatGPT…');
   await now.page.evaluate(()=>dispatchEvent(new CustomEvent('machinesignin',{detail:null})));await now.sheet.locator('[data-as-address]').waitFor();await now.calm();await now.context.close()}
 }
 assert.deepEqual(errors,[]);
 console.log('ok - the ChatGPT sign-in sheet always goes on: no app, nothing from the app, a page loaded again, a link that ran out');
}finally{await browser?.close();server.close()}
