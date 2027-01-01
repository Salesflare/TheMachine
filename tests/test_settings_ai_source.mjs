import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Model, AI (dashboard/settings-ai-source.js): a hosted account that offers Included AI shows the choice,
// Included or Your own (who does the work now, and the own plan's limit or a sign-in that ended), with the month's use in the weekly-limit bar's style; a switch is one POST to /_machine/ai; Your
// own is picked in the app's window (data-ai-sheet); a used-up month asks to connect one's own. Without the
// account's `ai` view (a control plane that doesn't offer it, a self-hosted Machine) nothing new shows. At 1280x900 light
// and 430x932 dark. Made-up data only. SHOTS=<dir> for screenshots.
const dashboard=await dashboardPage();
const hours={days:[1,2,3,4,5],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC'};
const summary={email:'alex@example.com',hop:true,plan:null,server:null,connections:[],fleets:[],actions:['account'],links:{}};
const month=Math.round(Date.now()/1000)+12*86400;
let mode,ai,limited={},testing=null,hold=null,refuse=false;const calls=[],told=[];
const view=(over={})=>({offered:true,source:'included',want:'included',used:4.2,cap:10,unit:'usd',resets_at:month,
 models:{main:'gpt-6-luna',drafts:'gpt-6.1-terra'},own:false,error:null,...over});
const model={included:{model:'included/gpt-6-luna',provider:'included',windows:[],checked_at:new Date().toISOString()},
 own:{model:'openai/gpt-6.2-sol',provider:'openai',chatgpt:true,plan:'plus',windows:[{label:'Weekly',used:31,reset:month}],checked_at:new Date().toISOString()}};
// The dashboard's chat_model view (card_chat.chat_model_view): drafts on a model of their own (models.job_model) or not
const chats={included:{known:false,models:[],background:'included/gpt-6-luna',drafts:'included/gpt-6.1-terra'},
 own:{known:false,models:[],background:'openai/gpt-6.2-sol',drafts:null}};
// Each row of the panel's head: the model's name, and its line (what it's for, then the source)
const rows=page=>page.locator('#model-panel .settings-list').first().locator(':scope>div').evaluateAll(ds=>ds.filter(d=>d.querySelector("strong[title]")).map(d=>[d.querySelector('strong').textContent,d.querySelector('.grow small').textContent,!!d.querySelector('.model-checked')]));
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');let body='';for await(const c of req)body+=c;
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 res.setHeader('Content-Type','application/json');
 const hosted=mode!=='selfhosted';
 if(url.pathname==='/_machine/account'){res.end(JSON.stringify(mode==='hosted-old'?summary:{...summary,ai}));return}
 if(url.pathname==='/_machine/ai'&&req.method==='POST'){if(hold)await hold;if(refuse){res.statusCode=502;res.end('{}');return}const b=JSON.parse(body),source=b.source;calls.push(source==='over'||source==='standin'?b:source);ai=source==='standin'?{...ai,standin:{until:b.until}}:source==='over'?{...ai,over:{...ai.over,state:b.on?'going':'back'}}:{...ai,want:source,error:null};res.end(JSON.stringify(ai));return}
 if(url.pathname==='/_machine/ai'){res.end(JSON.stringify(ai));return}
 if(url.pathname==='/api/action'){const x=JSON.parse(body);told.push(x);if(x.action==='ai_test')testing={state:'starting',at:x.args.at};res.end(JSON.stringify({status:'ok',...x.action==='ai_test'?{ai_test:testing}:{}}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],hours,
  skills:{skills:[],waiting:0,targets:[],folder:'skills/the-machine'},model_usage:[],model_status:model[ai?.source==='own'?'own':'included'],chat_model:chats[ai?.source==='own'?'own':'included'],
  source_url:'https://github.com/Salesflare/TheMachine/tree/release-20261202-0900',...limited,...(testing?{ai_test:testing}:{}),meaning:{on:true},
  ...(hosted?{manage_url:'https://account.example/setup',account_url:'https://account.example/account'}:{})}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const errors=[];let browser;
const shot=async(page,name)=>{if(process.env.SHOTS)await page.locator('#settings-model').screenshot({path:`${process.env.SHOTS}/${name}.png`})};
const fits=page=>page.evaluate(()=>{const box=document.querySelector('#settings-model').getBoundingClientRect();return document.documentElement.scrollWidth<=innerWidth&&
 [...document.querySelectorAll('#settings-model :is(button,a,label)')].every(b=>{const x=b.getBoundingClientRect();return!x.width||x.right<=Math.min(innerWidth,box.right)+1})});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[1280,900,'light'],[430,932,'dark']]){
  const tag=`${width}-${scheme}`;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const open=async m=>{mode=m;await page.goto('about:blank');await page.goto(base+'/#settings/model');await page.locator('#settings-tabs [data-settings-tab="model"][aria-selected="true"]').waitFor()};
  const box=page.locator('#ai-source');
  // Included: the choice, what runs where, the month's use with its reset, and the panel's own line says Included AI
  ai=view();calls.length=0;await open('hosted');await box.locator('input[value="included"]:checked').waitFor();
  assert.equal(await box.locator('strong').first().innerText(),'AI');
  assert.ok((await box.innerText()).includes('Included AI is doing the work, with smaller models. Your own uses your ChatGPT, Claude or other AI.'));
  assert.ok((await box.locator('.usage span').innerText()).startsWith('This month: 42% used · resets in '));
  assert.equal(await box.locator('progress').getAttribute('value'),'42');
  // Two models at work: each with what it does, Updated only once
  assert.deepEqual(await rows(page),[['GPT-6 Luna','Reading and to-dos · Included AI',true],['GPT-6.1 Terra','Drafts · Included AI',false]]);
  assert.ok((await page.locator('#model-panel .model-checked').innerText()).startsWith('Updated '));
  assert.ok(!(await page.locator('#model-panel').innerText()).includes('No usage windows reported yet.'));
  assert.ok(await fits(page),tag);await shot(page,`model-included-${tag}`);
  // The chat's model box: no one model's name while The Machine picks it per run, the name once the person picked one
  assert.deepEqual(await page.evaluate(()=>{const was=state.chat_model,names=[],m='included/gpt-6-luna';
   for(const saved of [{},{model:m}]){state.chat_model={known:true,models:[{ref:m,levels:[]}],main:{model:m},default:{model:m},saved};names.push(htmlNodes(cmPill('chat')).textContent.trim())}
   state.chat_model=was;return names}),['Included AI','GPT-6 Luna']);
  // Your own, with nothing of one's own connected: said at once, before the account answers, and never as a switch on
  // its way: one POST, then the way to the account's sign-ins (a hop to its AI step)
  const nothing='Nothing of your own is connected yet. Included AI keeps working until you connect one.';
  let answer;hold=new Promise(r=>answer=r);
  await box.locator('label',{hasText:'Your own'}).click();await box.locator('input[value="own"]:checked').waitFor();
  assert.equal(await box.locator('.grow small').innerText(),nothing);assert.deepEqual(calls,[]);
  answer();hold=null;await page.waitForFunction(()=>!aiSrc.busy);assert.deepEqual(calls,['own']);
  assert.equal(await box.locator('.grow small').innerText(),nothing);
  assert.ok(!(await box.innerText()).includes('Switching to'));
  assert.ok((await box.locator('.usage span').innerText()).startsWith('This month: 42% used'));  // Included AI stays on
  assert.equal(await box.locator('button[data-ai-sheet].primary').count(),1);assert.ok(await fits(page),tag);await shot(page,`model-own-none-${tag}`);
  assert.equal(await box.locator('button[data-ai-sheet]').innerText(),'Connect your own model');
  // Back to Included, and a pick the account didn't take: the choice goes back to what it was
  await box.locator('label',{hasText:'Included'}).click();await box.getByText('Included AI is doing the work, with smaller models.').waitFor();await page.waitForFunction(()=>!aiSrc.busy);
  refuse=true;await box.locator('label',{hasText:'Your own'}).click();await page.waitForFunction(()=>!aiSrc.busy);refuse=false;
  assert.ok(await box.locator('input[value="included"]').isChecked());
  // Whenever Included AI does the work, the way to another AI is there
  assert.equal(await page.locator('#model-panel button[data-ai-sheet="pick"]').innerText(),'Change your AI');
  // Nothing of one's own and no Included AI either (signed out of ChatGPT on a Machine that worked on it)
  ai=view({source:'own',want:'own',own:false});await open('hosted');await box.getByText('No AI is connected. Nothing gets checked until you choose one.').waitFor();
  assert.equal(await box.locator('button[data-ai-sheet]').innerText(),'Connect your own model');assert.ok(await fits(page),tag);await shot(page,`model-no-ai-${tag}`);
  // On one's own sign-in: today's panel (the plan's weekly bar) under the choice, which says who does the work and what the
  // other press does; signing in again is a quiet link on the model's own line, away from the choice
  ai=view({source:'own',want:'own',own:true});await open('hosted');await box.locator('input[value="own"]:checked').waitFor();
  assert.equal(await box.locator('small').innerText(),'Your ChatGPT is doing the work. Included uses smaller models and needs no sign-in.');
  assert.equal(await box.locator('.usage').count(),0);assert.equal(await box.locator('button').count(),0);
  const again=page.locator('#model-panel button[data-ai-sheet="pick"]');
  assert.equal(await again.innerText(),'Change your AI');
  assert.deepEqual(await again.evaluate(b=>{const s=getComputedStyle(b);return[s.borderTopWidth,s.textDecorationLine]}),['0px','underline']);
  // One model does it all: one row
  assert.deepEqual(await rows(page),[['GPT-6.2 Sol','Reading, to-dos and drafts · Signed in with ChatGPT · Plus plan',true]]);
  assert.ok(await fits(page),tag);await shot(page,`model-own-${tag}`);
  // At the plan's limit: the sign-in works, when it resets, and Included AI until then as the one button; the banner and
  // the panel's own limit line don't say it again here, and the banner is back on another tab
  const reset=Math.round(Date.now()/1000)+3*3600,at=await page.evaluate(u=>pauseWhen(u),reset),banner=page.locator('#limit-banner');
  limited={model_pause:{name:'ChatGPT',window:'limit',until:reset,standin:true},model_status:{...model.own,limit_reached:true,limit_resets_at:reset,windows:[{label:'5h',used:100,reset}]}};
  await open('hosted');await box.locator('[data-ai-standin]').waitFor();
  assert.equal(await box.locator('small').innerText(),`Your sign-in works. The limit resets at ${at}.`);
  assert.deepEqual(await page.locator('#settings-model button.primary').allInnerTexts(),[`Use Included AI until ${at}`]);
  assert.equal(await again.innerText(),'Change your AI');assert.equal(await page.locator('#model-panel .limit-note').count(),0);
  assert.ok(!await page.locator('#banners').isVisible());assert.ok(await fits(page),tag);await shot(page,`model-own-limit-${tag}`);
  await page.locator('[data-settings-tab="general"]').click();await banner.waitFor();await page.locator('[data-settings-tab="model"]').click();await banner.waitFor({state:'hidden'});
  calls.length=0;await box.locator('[data-ai-standin]').click();await box.getByText('Setting up Included AI…').waitFor();assert.deepEqual(calls,[{source:'standin',until:reset}]);
  assert.ok(await box.locator('input[value="own"]').isChecked());assert.equal(await box.locator('button').count(),0);
  limited.model_pause={name:'ChatGPT',window:'limit',until:reset,fallback:true,included:true};await open('hosted');
  await box.getByText(`Included AI is doing the work until ${at}. Then your own AI takes over again.`).waitFor();
  // The month of Included AI used up too: nothing to press
  limited.model_pause={name:'ChatGPT',window:'limit',until:reset,standin:true};ai=view({source:'own',want:'own',own:true,used_up:true});await open('hosted');
  await box.getByText(`The limit resets at ${at}.`).waitFor();assert.equal(await box.locator('small').innerText(),`Your sign-in works. The limit resets at ${at}.`);assert.equal(await box.locator('button').count(),0);
  // A sign-in that ended, also with its old windows still full: never "works", and signing in again is the button
  limited.needs_you=[{id:'chatgpt-signed-out',text:'ChatGPT is signed out.',url:'https://account.example/setup?step=model#model',action:'Sign in again',stay:true}];ai=view({source:'own',want:'own',own:true});await open('hosted');
  await box.getByText('Your ChatGPT sign-in ended.').waitFor();assert.deepEqual(await box.locator('button.primary').allInnerTexts(),['Sign in to ChatGPT again']);
  assert.equal(await again.count(),0);assert.equal(await box.locator('[data-ai-standin]').count(),0);assert.ok(await fits(page),tag);await shot(page,`model-own-ended-${tag}`);
  // Included AI steps in by itself on this account: one line says so
  limited={};ai=view({source:'own',want:'own',own:true,auto:true});await open('hosted');await again.waitFor();
  assert.equal(await box.locator('small').innerText(),'Your ChatGPT is doing the work. At its limit, Included AI takes over until the reset.');
  // Just signed in on the account's page: tested once by itself, each step said, and the answer
  const signed={name:'ChatGPT',at:'2026-12-25T10:00:00+00:00'},tests=()=>told.filter(x=>x.action==='ai_test').map(x=>x.args);told.length=0;
  ai=view({source:'own',want:'own',own:true,signed_in:signed});await open('hosted');
  await box.getByText('Signed in. Starting up, about a minute…').waitFor();assert.equal(await box.locator('button').count(),0);await shot(page,`model-own-starting-${tag}`);
  testing={state:'testing',at:signed.at};await box.getByText('Signed in. Asking your AI a short question…').waitFor();
  testing={state:'works',at:signed.at};await box.getByText('It works. Your ChatGPT is doing the work.').waitFor();
  assert.deepEqual(tests(),[{at:signed.at,name:'ChatGPT'}]);await shot(page,`model-own-works-${tag}`);
  testing={state:'failed',why:'timeout',at:signed.at};await open('hosted');await box.getByText('Your AI didn’t answer in time.').waitFor();
  assert.deepEqual(await box.locator('button.primary').allInnerTexts(),['Try again']);await shot(page,`model-own-silent-${tag}`);
  await box.locator('[data-ai-test]').click();await box.getByText('Signed in. Starting up, about a minute…').waitFor();assert.deepEqual(tests().at(-1),{at:signed.at,name:'ChatGPT',again:true});
  testing={state:'failed',why:'auth',at:signed.at};await open('hosted');await box.getByText('Your sign-in didn’t work.').waitFor();
  assert.deepEqual(await box.locator('button.primary').allInnerTexts(),['Sign in to ChatGPT again']);
  // an answer about an earlier sign-in says nothing about this one, which is tested
  testing={state:'works',at:'2026-12-24T10:00:00+00:00'};await open('hosted');await box.getByText('Signed in. Starting up, about a minute…').waitFor();testing=null;
  ai=view({source:'own',want:'own',own:true});await open('hosted');await again.waitFor();
  // the picked tab is in view on a phone, also once its row's words got wider (a translation comes later)
  await page.evaluate(()=>document.querySelectorAll('#settings-tabs button').forEach(b=>b.append(' tab')));
  await page.waitForFunction(()=>{const r=document.querySelector('#settings-tabs').getBoundingClientRect(),b=document.querySelector('#settings-tabs [aria-selected="true"]').getBoundingClientRect();return b.left>=r.left-1&&b.right<=r.right+1});
  await open('hosted');await again.waitFor();
  assert.ok(await page.evaluate(()=>document.querySelector('#model-panel').getBoundingClientRect().top-document.querySelector('#ai-source').getBoundingClientRect().bottom>=8),tag);
  // And back to Included, any time
  calls.length=0;await box.locator('label',{hasText:'Included'}).click();await box.locator('input[value="included"]:checked').waitFor();await page.waitForFunction(()=>!aiSrc.busy);
  assert.deepEqual(calls,['included']);
  // the Machine hears it first, so what starts next waits; the model and plan before it are gone from under Included at once
  assert.deepEqual(told.at(-1),{action:'ai_switch',args:{to:'included'}});
  await box.getByText('Switching to Included AI…').waitFor();await page.waitForFunction(()=>!document.querySelector('#model-panel').textContent);
  // The month used up, as the account says (a refusal for its cap a few cents short of it): the bar full and the way
  // to one's own model
  ai=view({used:9.96,used_up:true});await open('hosted');await box.locator('.usage.full').waitFor();
  assert.ok((await box.innerText()).includes('This month: 100% used'));
  assert.ok((await box.innerText()).includes('Included AI is used up for this month. Connect your own model to keep going.'));
  assert.equal(await box.locator('button[data-ai-sheet].primary').innerText(),'Connect your own model');
  assert.ok(await fits(page),tag);await shot(page,`model-included-used-up-${tag}`);
  // Used up with an AI of their own: that one does the work until the reset, one press stops it or starts it
  const over=(state,more={})=>view({used:9.96,own:true,used_up:state!=='on'&&state!=='back',over:{state,name:'ChatGPT',...more}});
  const note=box.locator('.limit-note'),noted=async()=>(await note.innerText()).replace(/\s+/g,' '),day=await page.evaluate(m=>pauseWhen(m),month);
  ai=over('on');await open('hosted');await box.locator('.usage.full').waitFor();
  assert.equal(await noted(),`Included AI is used up until ${day}. Your ChatGPT is doing the work until then. Stop using ChatGPT`);
  assert.equal(await box.locator('button[data-ai-sheet]').count(),0);assert.ok(await fits(page),tag);await shot(page,`model-over-on-${tag}`);
  calls.length=0;await note.locator('button').click();await box.getByText('Switching to Included AI…').waitFor();assert.deepEqual(calls,[{source:'over',on:false}]);
  ai=over('off');await open('hosted');await note.waitFor();
  assert.equal(await noted(),`Included AI is used up until ${day}. Use your ChatGPT`);await shot(page,`model-over-off-${tag}`);
  // The banner says the same: not twice on one screen, and back on another tab. The own plan's limit meanwhile does show
  const usedUp=page.locator('#limit-banner'),draw=p=>page.evaluate(p=>{state.model_pause=p;renderLimitBanner();aiSourceDraw();limitHide()},p);
  await draw({name:'Included AI',window:'limit',until:month});await usedUp.waitFor({state:'hidden'});
  await page.locator('[data-settings-tab="general"]').click();await usedUp.waitFor();await page.locator('[data-settings-tab="model"]').click();await usedUp.waitFor({state:'hidden'});
  ai=over('on');await open('hosted');await note.waitFor();await draw({name:'ChatGPT',window:'week',until:month});await usedUp.waitFor();
  ai=over('off');await open('hosted');await note.waitFor();
  calls.length=0;await note.locator('button').click();await note.getByText('Switching to your ChatGPT…').waitFor();assert.deepEqual(calls,[{source:'over',on:true}]);
  ai=over('failed',{why:'rate_limit'});await open('hosted');await note.waitFor();
  assert.equal(await noted(),`Included AI is used up until ${day}. Your AI is at its usage limit. Try again`);await shot(page,`model-over-failed-${tag}`);
  ai=over('on',{name:'your own AI'});await open('hosted');await note.waitFor();
  assert.ok((await noted()).endsWith('Your own AI is doing the work until then. Stop using your own AI'));
  // Beforehand: from 80% that it will, nothing sooner
  ai=view({used:8.4,own:true,over:{state:'ready',name:'Claude'}});await open('hosted');await note.waitFor();
  assert.equal(await noted(),`When Included AI is used up, your Claude takes over until ${day}.`);await shot(page,`model-over-soon-${tag}`);
  ai=view({own:true,over:{state:'ready',name:'Claude'}});await open('hosted');await box.locator('.usage').waitFor();assert.equal(await note.count(),0);
  // Your own picked, but the switch didn't finish, so Included AI still runs: its month and a used-up month still show
  // with why it didn't finish (the account's `why`) and Try again, which asks for their own once more
  ai=view({want:'own',own:true,used:10.003,used_up:true,error:'did not answer',why:'rate_limit'});await open('hosted');await box.locator('.usage.full').waitFor();
  assert.equal(await box.locator('.limit-note').innerText(),'Included AI is used up for this month.');  // Try again is the one way on
  assert.equal(await box.locator('button[data-ai-sheet].primary').count(),0);
  assert.equal(await box.locator('.upkeep-error').innerText(),'The switch didn’t finish. Your AI is at its usage limit. Try again');
  // on a phone the choice sits under the text, full width
  if(width<600)assert.ok(await box.evaluate(b=>b.querySelector('.seg').getBoundingClientRect().top>=b.querySelector('.grow').getBoundingClientRect().bottom-1),tag);
  assert.ok(await fits(page),tag);await shot(page,`model-own-unfinished-used-up-${tag}`);
  for(const [why,said] of [['timeout','Your AI didn’t answer in time.'],['auth','Your sign-in didn’t work.'],['not_listed',''],[undefined,'']]){
   ai=view({want:'own',own:true,used:10.003,used_up:true,error:'x',why});await open('hosted');await box.locator('.upkeep-error').waitFor();
   assert.equal(await again.innerText(),'Change your AI');
   assert.equal(await box.locator('.upkeep-error').innerText(),['The switch didn’t finish.',said,why==='auth'?'':'Try again'].filter(Boolean).join(' '),String(why));
   // only a sign-in that really didn't work asks to sign in again
   assert.deepEqual(await box.locator('button[data-ai-sheet]').allInnerTexts(),why==='auth'?['Sign in again']:[],String(why));
   assert.ok(await fits(page),tag)}
  // with some of the month left, the line above says who does the work, not that their own does
  ai=view({want:'own',own:true,error:'x'});await open('hosted');await box.locator('[data-ai-retry]').waitFor();
  assert.equal(await box.locator('small').first().innerText(),'Included AI is still doing the work.');
  calls.length=0;await box.locator('[data-ai-retry]').click();await box.getByText('Switching to your own AI…').waitFor();
  assert.deepEqual(calls,['own']);assert.equal(await box.locator('[data-ai-retry]').count(),0);
  // No answer, while the ChatGPT sign-in they had here is gone: signing in again at once, not a try that can only fail. A key's no
  // answer, or one that never signed in here, stays what it is
  const silent='openai/gpt-6.2-sol did not answer a test message (no_answer), so Included AI stays.',before={offered:true,signed_in:false,background_at:'2026-12-20T10:00:00+00:00'};
  for(const [own,gone] of [[before,true],[{...before,signed_in:true},false],[{...before,background_at:null},false],[undefined,false]]){
   limited=own?{chatgpt_own:own}:{};ai=view({want:'own',own:true,error:silent,why:'no_answer'});await open('hosted');await box.locator('.upkeep-error').waitFor();
   assert.equal(await box.locator('.upkeep-error').innerText(),gone?'The switch didn’t finish. Your sign-in didn’t work.':'The switch didn’t finish. Try again');
   assert.deepEqual(await box.locator('button[data-ai-sheet]').allInnerTexts(),gone?['Sign in again']:[]);assert.equal(await again.innerText(),'Change your AI');
   assert.ok(await fits(page),tag);if(gone)await shot(page,`model-own-signed-out-${tag}`)}
  // That failure is old news once their own does the work, chosen in the window since
  limited={};ai=view({want:'own',source:'own',own:true,error:silent,why:'no_answer'});await open('hosted');await again.waitFor();
  assert.equal(await box.locator('.upkeep-error').count(),0);assert.equal(await box.locator('small').innerText(),'Your ChatGPT is doing the work. Included uses smaller models and needs no sign-in.');
  // The control plane's values are data: none becomes markup
  ai=view({want:'"><img src=x onerror="window.__aiXss=1">',models:{main:'<img src=x onerror="window.__aiXss=1">',drafts:'x'}});await open('hosted');await box.locator('.seg').waitFor();
  assert.equal(await box.locator('img').count(),0);assert.equal(await page.evaluate(()=>window.__aiXss),undefined);
  // A control plane that doesn't offer it, and a self-hosted Machine: no choice, the panel as it was
  ai=view();await open('hosted-old');await page.locator('#model-panel strong').first().waitFor();
  assert.equal(await box.count(),0);
  await open('selfhosted');await page.locator('#model-panel strong').first().waitFor();
  assert.equal(await box.count(),0);
  ai={offered:false};await open('hosted');await page.locator('#model-panel strong').first().waitFor();
  assert.ok(await box.count()===0||await box.isHidden());
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('settings ai source ok');
}finally{await browser?.close();server.close()}
