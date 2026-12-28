import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings > Model: the model in use, the plan's windows with when each starts over, the usage limit resets with
// "Use a reset" behind a confirm, and a failed run on a usage limit says when it lifts. All mocked; nothing is sent.
const dashboard=await dashboardPage();
const t=Date.now()/1000|0;
let status={model:'openai/example-model',provider:'openai',chatgpt:true,plan:'pro',limit_reached:true,limit_resets_at:t+2*3600+14*60,
 windows:[{label:'5h',used:100,reset:t+2*3600+14*60+20},{label:'Week',used:40,reset:t+3*86400+3700}],
 resets:{available:2,credits:[{title:'Full reset',expires:t+20*86400}],allowed:false},can_reset:true,usage_page:'https://chatgpt.com/codex/cloud/settings/usage',checked_at:new Date().toISOString()};
const posts=[];let back=null,trials;
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],
   review_runs:[{run_id:'r1',status:'error',error:'rate_limited',error_phase:'provider',started_at:new Date().toISOString(),attempts:1}],
   model_usage:[{provider:'openai',name:'OpenAI',windows:status?.windows||[]}],model_status:status,model_trials:trials,...(back?{stepped_back:back}:{})}));return}
 if(url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c);req.on('end',()=>{const {action,args}=JSON.parse(body);if(action!=='todo_ready')posts.push({action,args});
   if(action==='model_trial'){trials=trials.map(r=>r.model===args.model?{model:r.model,state:'testing',uses:'key'}:r);res.end(JSON.stringify({model_trials:trials}));return}
   if(action==='model_reset'){status={...status,limit_reached:false,limit_resets_at:null,windows:status.windows.map(w=>({...w,used:0})),resets:{...status.resets,available:1},can_reset:true};
     res.end(JSON.stringify({outcome:'reset',model_status:status}));return}
   res.end(JSON.stringify({model_status:status}))});return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);
 await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="model"]').click();
 await page.locator('#model-panel strong').first().waitFor();
 const panel=await page.locator('#model-panel').textContent();
 assert.match(panel,/^Example Model/);  // the name as people say it; the id on hover
 assert.equal(await page.locator('#model-panel strong').first().getAttribute('title'),'openai/example-model');
 assert.match(panel,/Reading, to-dos and drafts · Signed in with ChatGPT · Pro plan/);  // one model does it all: one row
 assert.match(panel,/5-hour limit: 100% used · resets in 2h\u00a014m/);
 assert.match(panel,/Weekly limit: 40% used · resets in 3d\u00a01h/);
 assert.match(panel,/ChatGPT limit reached, resets at/);
 assert.match(panel,/Resets available: 2/);
 assert.equal(await page.locator('#model-panel [data-model-reset]').count(),1,'one Use a reset: in the resets row, not after the limit note');
 assert.doesNotMatch(await page.locator('#model-panel .limit-note').textContent(),/·/,'no dangling separator');
 assert.equal(await page.locator('#model-panel progress').count(),2);
 assert.ok(await page.evaluate(()=>document.querySelector('#model-panel').getBoundingClientRect().right<=innerWidth));
 // Canceling the confirm sends nothing.
 let asked='';page.once('dialog',d=>{asked=d.message();d.dismiss()});
 await page.locator('#model-panel [data-model-reset]').first().click();
 assert.match(asked,/This uses 1 of your 2 resets/);
 assert.equal(posts.filter(p=>p.action==='model_reset').length,0);
 // One whose answer got lost: the next press sends the same key, so it can't use a second reset.
 let lost;await page.route('**/api/action',route=>{const {action,args}=route.request().postDataJSON();if(action!=='model_reset'||lost)return route.fallback();lost=args.key;return route.abort()});
 page.once('dialog',d=>d.accept());
 await page.locator('#model-panel [data-model-reset]').first().click();
 await page.waitForFunction(()=>!document.querySelector('#model-panel [data-model-reset]').disabled&&!document.querySelector('#notice').hidden);
 assert.ok(lost);
 // Accepting it uses one, with a key so a repeat is the same request.
 page.once('dialog',d=>d.accept());
 await page.locator('#model-panel [data-model-reset]').first().click();
 await page.locator('#notice',{hasText:'Usage reset'}).waitFor();
 const reset=posts.find(p=>p.action==='model_reset');assert.match(reset.args.key,/^[0-9a-f-]{36}$/);assert.equal(reset.args.key,lost);
 assert.match(await page.locator('#model-panel').textContent(),/Resets available: 1/);
 assert.doesNotMatch(await page.locator('#model-panel').textContent(),/limit reached/);
 // The reading updates by itself (the server checks every few minutes); when, sits in the model row, not under the panel.
 assert.equal(await page.locator('[data-model-refresh]').count(),0);
 assert.match(await page.locator('#model-panel .settings-list').first().textContent(),/Updated /);
 assert.doesNotMatch(await page.locator('#model-panel').textContent(),/Checked /);
 // A model none of us checked: that it will be tested, and then when and how it went
 trials=[{model:'mistral/made-up-1',state:'waits',uses:'key'},{model:'claude-cli/made-up-2',state:'waits',uses:'plan'},{model:'mistral/made-up-3',state:'passed',uses:'key',at:new Date().toISOString()},
  {model:'mistral/made-up-4',state:'failed',uses:'key',at:new Date().toISOString(),why:'no_tools'},{model:'home/made-up-5',state:'failed',uses:'home',at:new Date().toISOString(),why:'something_new'},
  {model:'openai/made-up-6',state:'passed',uses:'key',at:new Date().toISOString(),unsearched:true},{model:'home/made-up-7',state:'dear',uses:'key',at:new Date().toISOString()},{model:'openai/made-up-8',state:'passed',uses:'key',at:new Date().toISOString(),looked_with:'gpt-6-luna'}];
 await page.evaluate(()=>refresh());
 await page.locator('#model-panel strong[title="mistral/made-up-1"]').waitFor();
 const tried=await page.locator('#model-panel small').allTextContents(),line=w=>assert.equal(tried.filter(s=>w.test(s)).length,1,w+' in '+tried.join(' | '));
 line(/^Will be tested once while you’re away, for 10 cents at most on your key\.$/);line(/^Will be tested once while you’re away, with a small part of your plan\.$/);
 line(/^Tested on .+\. It works with The Machine’s own engine\.$/);line(/^Tested on .+\. It didn’t pass, so its work goes on as before\. This model can’t use tools well\. Run the whole test$/);line(/^Tested on .+ This model gave no good answer\. Run the whole test$/);
 line(/own engine\. Web search wasn’t tested, to stay under 10 cents, so to-dos and routines go on as before\. Run the whole test$/);line(/^Not tested yet: that may cost more than 10 cents on your key\. Run the whole test$/);
 line(/own engine\. Web search was tested with GPT-6 Luna, on the same key\.$/);
 assert.equal(await page.locator('#model-panel [data-model-trial]').count(),4,'a button where something is left to test');
 assert.ok(await page.evaluate(()=>document.querySelector('#model-panel').getBoundingClientRect().right<=innerWidth));
 if(process.env.SHOT){await page.locator('#model-panel').screenshot({path:process.env.SHOT})}
 await page.locator('[data-model-trial="openai/made-up-6"]').click();
 await page.locator('#model-panel small',{hasText:/^Testing…$/}).waitFor();
 assert.deepEqual(posts.filter(p=>p.action==='model_trial').map(p=>p.args),[{model:'openai/made-up-6'}]);
 trials=trials.map(r=>r.state==='testing'?{model:r.model,state:'passed',uses:'key',at:new Date().toISOString()}:r);
 await page.locator('#model-panel small',{hasText:/^Testing…$/}).waitFor({state:'detached'});
 trials=undefined;await page.evaluate(()=>refresh());
 await page.locator('#model-panel strong[title="mistral/made-up-1"]').waitFor({state:'detached'});
 // No reset possible from here: the way to ChatGPT instead.
 status={...status,limit_reached:true,limit_resets_at:t+3600,can_reset:false,resets:null};
 await page.evaluate(()=>refresh());
 await page.locator('#model-panel a',{hasText:'See resets in ChatGPT'}).first().waitFor();
 // Work that kept failing in our own engine and that OpenClaw does for a day (machine/engine/steps_back.py): one line, gone once it is over.
 assert.doesNotMatch(await page.locator('#model-panel').textContent(),/OpenClaw/);
 back=['preparation','routine'];await page.evaluate(()=>refresh());
 await page.locator('#model-panel strong',{hasText:'OpenClaw does some work for now'}).waitFor();
 assert.match(await page.locator('#model-panel').textContent(),/To-dos and their chats · RoutinesIt failed here twice in a row\. The Machine tries again within a day, or with its next update\./);
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 if(process.env.SHOT_DIR)for(const [w,h] of [[390,844],[1440,900],[1440,700]]){await page.setViewportSize({width:w,height:h});await page.screenshot({path:`${process.env.SHOT_DIR}/back-${w}x${h}.png`})}
 await page.setViewportSize({width:390,height:844});
 back=null;await page.evaluate(()=>refresh());await page.waitForFunction(()=>!document.querySelector('#model-panel').textContent.includes('OpenClaw'));
 // A link that looks like a button: no underline, its text centered in it, as tall as a button.
 {const a=await page.locator('#model-panel a',{hasText:'See resets in ChatGPT'}).first().evaluate(el=>{const s=getComputedStyle(el),r=el.getBoundingClientRect(),t=document.createRange();t.selectNodeContents(el);const q=t.getBoundingClientRect();
  return {line:s.textDecorationLine,h:r.height,dx:Math.abs((q.left-r.left)-(r.right-q.right)),dy:Math.abs((q.top-r.top)-(r.bottom-q.bottom))}});
  assert.equal(a.line,'none');assert.ok(a.h>=30&&a.dx<=2&&a.dy<=2,JSON.stringify(a))}
 assert.equal(await page.evaluate(()=>[modelName('acme/lm-2.5-swift'),modelName('example-model'),modelName('')].join('|')),'LM-2.5 Swift|Example Model|');
 // Dated ids read without the release date, version parts with dots
 assert.equal(await page.evaluate(()=>['acme/sonnet-4-5-20250929','acme/lm-3-1','acme/lm-2-mini-2025-08-07','acme/lm-6.1-sol','acme/lm-4-latest','hub/vendor/lm-2.5-flash-lite','local/lm-oss:20b'].map(modelName).join('|')),
  'Sonnet 4.5|LM-3.1|LM-2 Mini|LM-6.1 Sol|LM-4|LM-2.5 Flash Lite|LM Oss 20b');
 assert.equal(await page.locator('#model-panel a').first().getAttribute('href'),'https://chatgpt.com/codex/cloud/settings/usage');
 assert.doesNotMatch(await page.locator('#model-panel').textContent(),/unknown|cannot read/);
 assert.match(await page.locator('#model-panel').textContent(),/Usage limit resetsChatGPT shows them\./);
 status={...status,plan:'team'};await page.evaluate(()=>refresh());
 await page.locator('#model-panel',{hasText:'ChatGPT shows them under your team workspace.'}).waitFor();
 // Where a run failed on the limit, Connections says so and offers the same way out.
 await page.evaluate(()=>{for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='health';document.querySelector('#review-run-history').open=true});
 const runs=await page.locator('#review-runs').textContent();
 assert.match(runs,/ChatGPT limit reached, resets at/);
 assert.equal(await page.locator('#review-runs a',{hasText:'See resets in ChatGPT'}).count(),1);
 // A hosted Machine whose Codex isn't signed in to the same account: Turn on resets, to its setup page's Codex step.
 status={...status,reset_setup:'https://app.example.com/setup#codex'};await page.evaluate(()=>refresh());
 await page.locator('#review-runs a',{hasText:'Turn on resets'}).waitFor({state:'attached'});
 assert.equal(await page.locator('#review-runs a',{hasText:'See resets in ChatGPT'}).count(),0);
 await page.evaluate(()=>{for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='settings'});
 await page.locator('#model-panel',{hasText:'Sign in to Codex on your Machine to see and use them here.'}).waitFor();
 assert.deepEqual(await page.locator('#model-panel a',{hasText:'Turn on resets'}).first().evaluate(a=>[a.getAttribute('href'),a.target]),['https://app.example.com/setup#codex','']);
 assert.equal(await page.locator('#model-panel a',{hasText:'Turn on resets'}).count(),1,'once, in the resets row');
 // A Claude plan through Claude Code says so, and offers no ChatGPT reset.
 status={model:'anthropic/claude-sonnet-9-1',provider:'anthropic',chatgpt:false,claude_plan:true,windows:[],resets:null,can_reset:false,usage_page:null,checked_at:new Date().toISOString()};
 await page.evaluate(()=>refresh());
 await page.evaluate(()=>{for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='settings'});
 await page.locator('#model-panel',{hasText:'Uses your Claude plan'}).waitFor();
 assert.doesNotMatch(await page.locator('#model-panel').textContent(),/ChatGPT/);
 assert.doesNotMatch(await page.locator('#model-panel').textContent(),/does the work/);
 // The plan lacks the chosen model: the line says which one is really used.
 status={...status,instead:'claude-haiku-9-1'};
 await page.evaluate(()=>refresh());
 await page.evaluate(()=>{for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='settings'});
 await page.locator('#model-panel',{hasText:'Your plan doesn’t have it, so Claude Haiku 9.1 does the work.'}).waitFor();
 // A Mistral API key says so, and shows no limits or "no windows yet" (a key has none).
 status={model:'mistral/mistral-large-latest',provider:'mistral',chatgpt:false,claude_plan:false,windows:[],resets:null,can_reset:false,usage_page:null,checked_at:new Date().toISOString()};
 await page.evaluate(()=>refresh());
 await page.evaluate(()=>{for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='settings'});
 await page.locator('#model-panel',{hasText:'Uses your Mistral API key'}).waitFor();
 const mistral=await page.locator('#model-panel').textContent();
 assert.match(mistral,/^Mistral Large/);
 assert.doesNotMatch(mistral,/ChatGPT|No usage windows/);
 // Nothing known: no Model section at all.
 status=null;await page.evaluate(()=>refresh());
 await page.evaluate(()=>{for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='settings'});
 assert.equal(await page.locator('#settings-model').isHidden(),true);
 assert.deepEqual(errors,[]);
 console.log('model dashboard ok');
}finally{await browser?.close();server.close()}
