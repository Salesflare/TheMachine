import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A hosted Machine with no working AI (Needs you links to the account's AI step): where the account offers Included AI
// (GET /_machine/ai) and its month isn't used up, that line gets Use Included AI, which posts {source:'included'} once,
// then says it is setting up. When the account says which sign-in ran out (`lapsed`), the line says so, with Sign in
// again. One such line: a second one that links there goes. Not offered, used up, on Included AI already or self-hosted:
// Needs you as before. In light and dark at 1440 and 390 wide. Made-up data only. SHOTS=<dir> for screenshots.
const dashboard=await dashboardPage(),shots=process.env.SHOTS;
const NOW=Date.parse('2026-12-07T10:00:00-05:00');
// `free`: a free-tier key at its limit (model_check.free_tier), 'look' while the first look waits on its check, 'on' once
// checks run (model_pause): Needs you says what helps, with the account's AI step and Use Included AI
let ai=null,hosted=true,signedOut=false,free=null,card=false;const posted=[];
// 'key': the owner's own API key refused (model_check.key_refused): the first look waits for a new key or another AI
const FL={look:{state:'waiting',why:'model_check',error:'needs a short break',limit:'limit',free_tier:true},on:{state:'done'},
 key:{state:'waiting',why:'model_check',error:'HTTP 401: Incorrect API key provided.',key_refused:true},
 model:{state:'waiting',why:'model_check',error:'model_not_found',no_model:'GPT-6.1 Sol',provider:'openai'},
 unreached:{state:'waiting',why:'model_check',error:'Gateway not reachable at ws://127.0.0.1:18789 (ECONNREFUSED).',unreached:true}};
let ownSignin=false;
const live=()=>({runs:[],queue:null,first_look:ownSignin?null:FL[free]||{state:'waiting',why:'model'},first_dig:null,first_eta:null,cards:{count:0,newest:null}});
const manage='https://account.example/setup';
const status=()=>({suggestions:[],promises:[],connectors:[{id:'work',display_name:'Work mail',service:'gmail'}],suggestion_counts:{},decisions:[],analyses:[],
 deliveries:[],review_health:{},review_runs:[],reviews_on:free==='on',reviews_auto:hosted,review_live:live(),review_pause:null,
 model_pause:free==='on'?{window:'limit',until:(NOW/1000|0)+1800,name:'Gemini Test',free_tier:true}:null,
 needs_you:ownSignin?[{id:'chatgpt-signed-out',text:'ChatGPT ended your sign-in.',url:'#settings/model',action:'Sign in again',stay:true}]:signedOut?[{id:'model-signed-out',text:'Your main model, openai/gpt-6-sol, can’t run: nothing is signed in for it. Nothing gets checked until it can.',
  url:hosted?manage+'#model':null,action:hosted?'Fix it':'Run: openclaw models auth login',stay:true}]:[],
 ...(card?{setup_card:{closed:false,dismissed:[],phones:0,whatsapp:false,calendar:true,mail_accounts:1,more:false,memory:true,since:new Date(NOW).toISOString()}}:{}),
 ...(hosted?{manage_url:manage,account_url:'https://account.example/account'}:{})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');let body='';for await(const c of req)body+=c;
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(/^\/brand\/[\w.-]+\.(webp|png)$/.test(url.pathname)){readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url))
  .then(b=>{res.setHeader('Content-Type','image/'+url.pathname.split('.').pop());res.end(b)},()=>{res.statusCode=404;res.end()});return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(url.pathname==='/_machine/ai'){if(!ai){res.statusCode=404;res.end('');return}
  if(req.method==='POST'){const b=JSON.parse(body);if(b.action!=='todo_ready')posted.push(b);ai={...ai,want:b.source}}
  res.end(JSON.stringify(ai));return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const view=(over={})=>({offered:true,source:'own',want:'own',used:0,cap:10,unit:'usd',resets_at:(NOW/1000|0)+20*86400,
 models:{main:'gpt-6-luna',drafts:'gpt-6.1-terra'},own:false,error:null,lapsed:null,...over});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of shots?[[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']]:[[390,844,'dark']]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,isMobile:width<600,hasTouch:width<600,locale:'en-US',timezoneId:'America/New_York'}),page=await context.newPage();
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  ai=view({lapsed:'ChatGPT'});hosted=true;signedOut=false;
  await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>typeof renderNeedsYou==='function');
  // The line as it settles: its lazy part loaded, the account's view read, then Needs you drawn again
  const show=async(over={})=>{({ai=ai,hosted=hosted,signedOut=signedOut}=over);
   await page.evaluate(async()=>{if(typeof aiOffered!=='undefined')Object.assign(aiOffered,{v:null,at:0});await refresh()});
   if(hosted)await page.waitForFunction(()=>typeof aiOffer==='function');
   await page.evaluate(async()=>{if(typeof aiOffer==='function'&&document.querySelector('#needs-you a[href$="#model"]'))await aiOffer()});
   return page.evaluate(()=>{const b=document.querySelector('#needs-you'),lis=[...b.querySelectorAll('li:not([hidden])')];
    return {lines:lis.map(l=>l.textContent),button:!!b.querySelector('[data-ai-offer]'),wide:document.documentElement.scrollWidth>innerWidth,
     link:b.querySelector('a[href$="#model"]')?.getAttribute('href')}})};
  const shot=async name=>{if(shots){await page.waitForFunction(()=>[...document.images].every(i=>i.complete));await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})}};
  // A sign-in that ran out, with the model's own line too: one line, which sign-in, Sign in again and Use Included AI
  let r=await show({signedOut:true});
  assert.deepEqual(r.lines,['Your ChatGPT sign-in didn’t finish.Sign in againUse Included AI']);
  assert.ok(r.button&&!r.wide&&r.link===manage+'#model',`${width}: the offer fits`);
  assert.equal(await page.locator('#needs-you a[data-ai-sheet="chatgpt"]').count(),1,'Sign in again opens the sheet here, not the account pages');await shot('lapsed');
  // The press: Included AI for good, posted once, then it is set up
  posted.length=0;await page.click('#needs-you [data-ai-offer]');
  await page.waitForFunction(()=>document.querySelector('#needs-you li').textContent==='Setting up Included AI…');
  assert.deepEqual(posted,[{source:'included'}]);await shot('setting-up');
  // No sign-in that ran out (an older account, or none tried): the step's own words, with the button
  // Only The Machine's own ChatGPT sign-in ran out: its line goes to Settings here, and has the button too
  ownSignin=true;ai=view();signedOut=false;await page.reload();await page.locator('#needs-you [data-ai-offer]').waitFor();
  assert.equal(await page.locator('#needs-you a[href="#settings/model"]').count(),1);ownSignin=false;await page.reload();
  r=await show({ai:view(),signedOut:false});
  assert.deepEqual(r.lines,['Pick your AI to get your first to-dos.Pick your AIUse Included AI']);await shot('pick');
  // Not offered, used up, on Included AI already, or self-hosted: Needs you as before
  const before=['Pick your AI to get your first to-dos.Pick your AI'];
  r=await show({ai:null});assert.deepEqual(r.lines,before);assert.ok(!r.button);
  r=await show({ai:view({used:9.96,used_up:true,lapsed:'Claude'})});assert.deepEqual(r.lines,before);
  r=await show({ai:view({source:'included',want:'included'})});assert.deepEqual(r.lines,before);
  r=await show({ai:view({lapsed:'ChatGPT'}),hosted:false,signedOut:true});assert.ok(!r.button&&!r.link);
  // A free-tier key at its limit: waiting never helps, so the line says what does, before and after the first look
  const freeLine='Your AI key keeps hitting its limits, as free-tier keys do. Use a key with billing turned on.';
  free='look';r=await show({ai:view(),hosted:true,signedOut:false});
  assert.deepEqual(r.lines,[freeLine+'Pick your AIUse Included AI']);await shot('free-look');
  free='on';r=await show();
  assert.deepEqual(r.lines,[freeLine+'Pick your AIUse Included AI']);assert.ok(!r.wide);await shot('free-on');
  r=await show({hosted:false});assert.deepEqual(r.lines,[freeLine+'Show']);assert.ok(!r.button&&!r.link);
  // A refused key: no retry fixes it, so the line asks for a new key, with the AI step and Use Included AI
  free='key';r=await show({ai:view(),hosted:true,signedOut:false});
  assert.deepEqual(r.lines,['Your API key stopped working. Check its credits, add a new key or use another AI.Pick your AIUse Included AI']);
  assert.ok(r.button&&!r.wide&&r.link===manage+'#model');await shot('key-refused');
  // A key that works, but not for this model: what to allow, never that the key stopped working
  free='model';r=await show({ai:view(),hosted:true,signedOut:false});
  assert.deepEqual(r.lines,['Your OpenAI key can’t use GPT-6.1 Sol. Allow it in your OpenAI project, or use another AI.Pick your AIUse Included AI']);
  assert.ok(r.button&&!r.wide);await shot('key-model');
  // A check that never reached the AI (the Gateway still starting): it tries again by itself, so no step to take
  free='unreached';r=await show({ai:view(),hosted:true,signedOut:false});
  assert.ok(!r.lines.some(l=>l.includes('Pick your AI'))&&!r.button,JSON.stringify(r.lines));
  assert.equal(await page.evaluate(()=>flWait(state.review_live.first_look)),'Your AI didn’t answer yet. It tries again in a few minutes.');
  free=null;
  // A Machine that sends its setup card has the step there, once: Use Included AI as the main button while no AI was picked,
  // their own a link beside it; an AI that failed the other way around; and its own words while it is being set up
  card=true;const step=async(over,name)=>{await show({hosted:true,signedOut:false,...over});await page.waitForFunction(()=>document.querySelector('#setup-card.sf-step'));
   const c=await page.evaluate(()=>{const c=document.querySelector('#setup-card'),x=e=>e?.textContent??null;return {head:x(c.querySelector('strong')),main:x(c.querySelector('.primary')),other:x(c.querySelector('.setup-more')),
    needs:!document.querySelector('#needs-you').hidden,wide:document.documentElement.scrollWidth>innerWidth}});await shot('card-'+name);return c};
  assert.deepEqual(await step({ai:view()},'pick'),{head:'Pick your AI to get your first to-dos.',main:'Use Included AI',other:'Pick your AI',needs:false,wide:false});
  assert.deepEqual(await step({ai:view({lapsed:'Claude'})},'lapsed'),{head:'Your Claude sign-in didn’t finish.',main:'Use Included AI',other:'Sign in again',needs:false,wide:false});assert.equal(await page.locator('#setup-card a[data-ai-sheet="claude"]').count(),1);
  free='key';assert.deepEqual(await step({ai:view()},'key'),{head:'Your API key stopped working. Check its credits, add a new key or use another AI.',main:'Pick your AI',other:'Use Included AI',needs:false,wide:false});
  free=null;await step({ai:view()},'again');posted.length=0;await page.click('#setup-card [data-ai-offer]');
  await page.waitForFunction(()=>document.querySelector('#setup-card strong').textContent==='Setting up Included AI…'&&!document.querySelector('#setup-card .primary'));
  assert.deepEqual(posted,[{source:'included'}]);card=false;
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ai offer dashboard ok');
}finally{await browser?.close();server.close()}
