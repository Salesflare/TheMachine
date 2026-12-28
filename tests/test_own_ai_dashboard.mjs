import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Model on a Machine that never had OpenClaw (machine/app/own_ai.py): Needs you leads there while no AI is chosen; ChatGPT, a
// Claude plan or an API key, on a computer and on a phone; a key is sent once and never shown; one that doesn't answer says why and
// changes nothing; nothing on the page names OpenClaw. A stand-in server: no AI is asked. SHOT_DIR=<folder> also saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD),posts=[],KEY='sk-made-up-0123456789abcdef';
const KEYS=[['anthropic','Anthropic'],['openai','OpenAI'],['google','Google Gemini'],['mistral','Mistral'],['openrouter','OpenRouter']].map(([provider,name])=>({provider,name,link:`https://${provider}.example/keys`}));
const OUT={offered:true,signed_in:false,plan:false,background:false,email:null,welcome:false,failing:false,ended:false,waiting:false,limited:false,problem:null};
let ai,own,model;
const reset=()=>{ai={uses:null,claude:true,trying:null,problem:null,failed:null,keys:KEYS};own={...OUT};model=null;posts.length=0};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/logos/')){try{const bytes=await readFile(new URL('../'+url.pathname.replace('/brand/','dashboard/'),import.meta.url));res.setHeader('Content-Type','image/svg+xml');res.end(bytes)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],model_status:model,chatgpt_own:own,own_ai:ai,
  needs_you:ai.uses?[]:[{id:'no-ai',text:'Choose your AI. Nothing gets checked until your Machine has one.',url:'#settings/model',action:'Choose',stay:true}]}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body);if(action!=='own_ai'){res.end('{}');return}posts.push(args);ai={...ai,trying:args.provider,problem:null,failed:null};res.end(JSON.stringify({own_ai:ai}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,tag,scheme] of [[1440,900,'desktop','light'],[390,844,'phone','light'],[1440,900,'desktop','dark'],[320,700,'small','light']]){
  reset();
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#own-ai'),read=()=>page.evaluate(()=>refresh()),button=n=>box.getByRole('button',{name:n,exact:true}),field=box.getByRole('textbox',{name:'API key'}).or(box.locator('input[name="key"]')).first();
  const shot=async n=>{if(!process.env.SHOT_DIR)return;if(n!=='needs-you')await page.locator('#settings-model').scrollIntoViewIfNeeded();await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}-${scheme}.png`,animations:'disabled'})};
  await page.goto('http://127.0.0.1:'+server.address().port);
  const item=page.getByText('Choose your AI. Nothing gets checked until your Machine has one.').first();await item.waitFor();await shot('needs-you');
  await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="model"]').click();
  await page.getByText('Choose one. Your Machine needs an AI to work.').waitFor();await page.locator('#chatgpt-own').getByText('Your Machine works with it.').waitFor();await shot('choose');
  const text=await page.locator('#settings-model').innerText();assert.ok(!/openclaw/i.test(text),text);
  // ChatGPT first, then Claude and the keys
  assert.ok(await page.evaluate(()=>document.querySelector('#chatgpt-own').compareDocumentPosition(document.querySelector('#own-ai'))&Node.DOCUMENT_POSITION_FOLLOWING));
  await button('Use Claude').click();await box.getByText('Trying it with a short question.').waitFor();assert.deepEqual(posts.at(-1),{provider:'claude'});assert.ok(await button('Use this key').isDisabled());await shot('trying');
  ai={...ai,trying:null,failed:'claude',problem:'Claude Code is not signed in to a Claude plan. Run: claude auth login'};await read();await box.getByText('Run: claude auth login').waitFor();await shot('failed');
  ai={...ai,failed:null,problem:null,claude:false};await read();await box.getByRole('link',{name:'Get Claude Code ↗'}).waitFor();assert.equal(await button('Use Claude').count(),0);
  await box.locator('select').selectOption('google');assert.equal(await box.locator('[data-oa-link]').getAttribute('href'),'https://google.example/keys');
  await field.fill(KEY);await read();assert.equal(await field.inputValue(),KEY);  // a refresh leaves what is being typed
  // The Machine doesn't take it: the pasted key is still there
  const lost=r=>r.request().postData().includes('own_ai')?r.abort():r.fallback();await page.route('**/api/action',lost);
  await button('Use this key').click();await page.locator('#toast.show.error').waitFor();assert.equal(await field.inputValue(),KEY);await page.unroute('**/api/action',lost);
  await button('Use this key').click();await box.getByText('Trying it with a short question.').waitFor();assert.deepEqual(posts.at(-1),{provider:'google',key:KEY});
  assert.ok(!(await page.content()).includes(KEY));assert.equal(await field.inputValue(),'');
  ai={...ai,trying:null,uses:'google'};model={model:'google/gemini-3.8-flash',provider:'google',windows:[],checked_at:new Date().toISOString()};await read();await box.getByText('Your Machine uses your Google Gemini key.').waitFor();await shot('in-use');
  assert.equal(await box.locator('select').inputValue(),'google');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#own-ai *')].every(e=>e.getBoundingClientRect().right<=innerWidth)));
  // Only with an OpenAI key: where its monthly credits come from
  assert.equal(await box.getByText('monthly API credits').count(),0);ai={...ai,uses:'openai'};await read();await box.getByText('monthly API credits, which also cover Talk.').waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('openai-key');
  ai={...ai,uses:'chatgpt'};own={...OUT,signed_in:true,plan:true,email:'robin@northfold.example'};await read();await page.getByText('While this is off, your Machine only works when you ask it to.').waitFor();await shot('chatgpt');
  // Another AI since: the sign-in stays, and one press goes back to it
  ai={...ai,uses:'google'};await read();await page.locator('#chatgpt-own').getByRole('button',{name:'Use ChatGPT',exact:true}).click();await page.locator('#chatgpt-own').getByText('Trying it with a short question.').waitFor();assert.deepEqual(posts.at(-1),{provider:'chatgpt'});await shot('back-to-chatgpt');
  await context.close();
 }
 assert.deepEqual(errors,[]);console.log('own AI: ok');
}finally{await browser?.close();server.close()}
