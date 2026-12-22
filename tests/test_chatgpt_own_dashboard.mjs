import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings > Model: The Machine's own ChatGPT sign-in (machine/app/chatgpt_own.py). Off: no trace of it. The second
// choice starts unticked and goes along only when ticked; OpenAI's page opens in a tab; then the first word that the plan is
// in use, the usage link, a used-up plan, the switch and signing out. A stand-in server and page: nothing is signed in to.
// SHOT_DIR=<folder> also saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD),posts=[];
const OUT={offered:true,signed_in:false,plan:false,background:false,email:null,welcome:false,failing:false,ended:false,waiting:false,limited:false,problem:null};
const IN={...OUT,signed_in:true,plan:true,email:'robin@larkspur.example',welcome:true};
let own;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/openai'){res.setHeader('Content-Type','text/html');res.end('<title>OpenAI stand-in</title>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],
  model_status:{model:'openai/example-model',provider:'openai',chatgpt:true,plan:'plus',windows:[{label:'5h',used:20}],usage_page:'https://chatgpt.com/codex/cloud/settings/usage',checked_at:new Date().toISOString()},...(own?{chatgpt_own:own}:{})}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body),more={};if(action!=='chatgpt_own'){res.end('{}');return}posts.push(args);
  if(args.do==='sign_in'){own={...own,waiting:true};more.url='/openai'}else if(args.do==='cancel')own={...own,waiting:false};else if(args.do==='background')own={...own,background:args.on};
  else if(args.do==='seen')own={...own,welcome:false};else{own=OUT;more.confirmed=true}
  res.end(JSON.stringify({...more,chatgpt_own:own}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,tag,scheme] of [[1440,900,'desktop','light'],[390,844,'phone','light'],[1440,900,'desktop','dark'],[390,844,'phone','dark']]){
  own=null;posts.length=0;
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#chatgpt-own'),read=()=>page.evaluate(()=>refresh()),button=n=>box.getByRole('button',{name:n,exact:true}),flip=box.getByRole('switch',{name:'Also for work it does by itself'});
  const shot=async n=>{if(!process.env.SHOT_DIR)return;await box.scrollIntoViewIfNeeded();await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}-${scheme}.png`,animations:'disabled'})};
  await page.goto('http://127.0.0.1:'+server.address().port);await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="model"]').click();
  await page.locator('#model-panel strong').first().waitFor();assert.equal(await box.count(),0);
  own={...OUT};await read();await button('Continue with ChatGPT').waitFor();
  assert.equal(await flip.getAttribute('aria-checked'),'false');await shot('offer');
  await flip.click();assert.equal(await flip.getAttribute('aria-checked'),'true');assert.deepEqual(posts,[]);
  const [tab]=await Promise.all([context.waitForEvent('page'),button('Continue with ChatGPT').click()]);await tab.waitForURL('**/openai');await tab.close();
  assert.deepEqual(posts,[{do:'sign_in',background:true,another:false}]);
  await box.getByText('Waiting for ChatGPT…').waitFor();await shot('waiting');
  await button('Cancel').click();await button('Continue with ChatGPT').waitFor();
  own={...OUT,problem:'other_account'};await read();
  const [other]=await Promise.all([context.waitForEvent('page'),button('Use another account').click()]);await other.close();assert.equal(posts.at(-1).another,true);
  own={...IN};await read();await box.getByText('You’re using your ChatGPT plan').waitFor();await shot('first');
  await button('Got it').click();await box.getByText('You’re using your ChatGPT plan').waitFor({state:'detached'});
  assert.equal(await box.getByRole('link',{name:'Manage usage'}).getAttribute('href'),'https://chatgpt.com/settings/usage');
  await flip.click();await page.waitForFunction(()=>state.chatgpt_own.background);assert.deepEqual(posts.at(-1),{do:'background',on:true});
  own={...own,limited:true};await read();await box.getByText('Usage limit reached').waitFor();await shot('limit');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('#chatgpt-own').getBoundingClientRect().right<=innerWidth));
  page.once('dialog',d=>d.accept());await button('Sign out').click();await button('Continue with ChatGPT').waitFor();assert.deepEqual(posts.at(-1),{do:'sign_out'});
  assert.equal(await flip.getAttribute('aria-checked'),'false');
  own={...OUT,ended:true};await read();await box.getByText('ChatGPT ended this sign-in. Sign in again.').waitFor();
  own=null;await read();await box.waitFor({state:'hidden'});
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok - our own ChatGPT sign-in: off by default, a second choice that starts unticked, and one way out');
}finally{await browser?.close();server.close()}
