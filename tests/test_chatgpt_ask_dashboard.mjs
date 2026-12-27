import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir, readFile} from 'node:fs/promises';
import {brandFile, dashboardPage, screenshot} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// The card at the top of To-dos that asks to sign in with ChatGPT again (dashboard/shell-chatgpt-ask.js, state.chatgpt_own.move):
// one button under one sentence, Later as a text link that puts it away, a work plan's admin setting, and the switch on its way. A stand-in
// server: nothing is signed in to. SHOTS=<folder> saves pictures at 390 and 1440, light and dark; LANG_UI=nl for another language.
const dashboard=await dashboardPage(),shots=process.env.SHOTS,ui=process.env.LANG_UI||'en';if(shots)await mkdir(shots,{recursive:true});
const words=ui==='en'?{}:JSON.parse(await readFile(new URL(`../i18n/${ui}.json`,import.meta.url)));
const now=Date.now(),ago=m=>new Date(now-m*6e4).toISOString(),posts=[];
const OUT={offered:true,signed_in:false,plan:false,background:false,answered:true,email:null,welcome:false,failing:false,ended:false,waiting:false,limited:false,problem:null,move:'sign_in',trying:false,later:false};
const IN={...OUT,signed_in:true,plan:true,background:true,email:'robin@larkspur.example',move:'switching'};
let own=OUT,plan='plus',ai=null;
const todo=(n,title,body)=>({id:n.repeat(8),title,body,status:'pending',scope:'work',created_at:ago(40),event_ids:[1],source_line:'Gmail'});
const status=()=>({suggestions:[todo('a1','Answer Dana about the workshop on Thursday','Dana asks whether fourteen chairs are enough.'),todo('b2','Confirm the site visit with Caspian','He asks whether 10:00 on Friday still works.')],
 promises:[],suggestion_counts:{pending:2},decisions:[],analyses:[],deliveries:[],review_health:{last_completed:ago(4)},review_runs:[],review_live:{runs:[]},reviews_on:true,check:{reviewed:ago(4),waiting:0},setup_hints:[],
 connectors:[{id:'mail',service:'gmail',email:'robin@larkspur.example',display_name:'Gmail',status:'ok'}],chatgpt_own:own,
 model_status:ai||{model:'openai/gpt-6.2-sol',provider:'openai',chatgpt:true,plan,windows:[{label:'5h',used:20}],checked_at:ago(1)},
 locale:{locale:'en-US',region:'US',language:ui,language_set:true,clock:'24',date_locale:'en-US',languages:{en:'English',nl:'Nederlands'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){const file=url.pathname.startsWith('/brand/logos/')?new URL('../dashboard/'+url.pathname.slice(7),import.meta.url):brandFile(url.pathname);
  try{const b=await readFile(file),ext=url.pathname.split('.').pop();res.setHeader('Content-Type',{svg:'image/svg+xml',png:'image/png',woff2:'font/woff2'}[ext]||'application/octet-stream');res.end(b)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/i18n'||url.pathname.startsWith('/i18n')){res.end(JSON.stringify(words));return}
 if(url.pathname==='/openai'){res.setHeader('Content-Type','text/html');res.end('<title>OpenAI stand-in</title>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body||'{}'),more={};if(action==='chatgpt_own'){posts.push(args);
   if(args.do==='sign_in'){own={...own,waiting:true};more.url='/openai'}else if(args.do==='background')own={...own,background:args.on,move:args.on?'switching':'background'};else if(args.do==='told')own={...own,done:false};else if(args.do==='later')own={...own,later:true};
   res.end(JSON.stringify({...more,chatgpt_own:own}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844],[320,700]])for(const scheme of width===320?['light']:['light','dark']){
  own=OUT;plan='plus';posts.length=0;
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,colorScheme:scheme,locale:'en-US',deviceScaleFactor:shots?2:1});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(()=>{try{sessionStorage.setItem('device-session',String(Date.now()-120000))}catch{}});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(`${width}: ${e.message}`));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  const card=page.locator('#chatgpt-ask'),read=()=>page.evaluate(()=>refresh()),act=k=>card.locator(`[data-cg-ask="${k}"]`);
  const shot=async n=>{if(shots&&width>320){await quiet(page);await screenshot(page,`${shots}/${n}-${width}-${scheme}.png`)}};
  const fits=async n=>{const r=await page.evaluate(()=>{const c=document.querySelector('#chatgpt-ask'),b=c.getBoundingClientRect();return {wide:document.documentElement.scrollWidth>innerWidth,out:[...c.querySelectorAll('button,a,strong,span,small')].filter(e=>{const r=e.getBoundingClientRect();return r.left<b.left||r.right>b.right+.5}).length}});assert.deepEqual(r,{wide:false,out:0},`${n} ${width}`)};
  await act('go').waitFor();assert.equal(await card.getByRole('button').count(),2);await fits('ask');await shot('1-ask');
  if(ui==='en')assert.equal(await card.getByText('ChatGPT’s page will say it hasn’t verified The Machine. That’s expected.').count(),1);
  const paid=card.getByText('It needs a paid plan');if(ui==='en')assert.equal(await paid.count(),0);plan=null;await read();if(ui==='en')await paid.waitFor();await fits('unknown plan');await shot('1b-unknown-plan');plan='plus';await read();
  plan='business';await read();await card.locator('[data-cg-note]').waitFor();await fits('work plan');await shot('2-work-plan');plan='plus';await read();
  const [tab]=await Promise.all([context.waitForEvent('page'),act('go').click()]);await tab.close();
  const sheet=page.locator('#ai-sheet');await sheet.getByText(ui==='en'?'Waiting for ChatGPT…':/./).first().waitFor();await shot('2b-sheet');assert.equal(posts[0].do,'sign_in');assert.equal(posts[0].background,true);assert.ok(await card.isHidden());
  own={...OUT};await sheet.locator('.snooze-heading button').click();await page.evaluate(()=>showSettings('model'));await read();await page.locator('#chatgpt-own [data-cg="sign_in"]').waitFor();await page.locator('#chatgpt-own').scrollIntoViewIfNeeded();await shot('3-settings');
  own=IN;await read();await page.locator('#chatgpt-own [role="switch"]').waitFor();await shot('4-settings-signed-in');
  for(const [more,text,name] of [[{move:'model',no_model:'gpt-6.2-sol'},'Your ChatGPT plan doesn’t have gpt-6.2-sol','9-model'],[{move:'family'},'Answers to your family’s questions','9-family']]){
   own={...IN,...more};await read();await page.locator('#chatgpt-own').getByText(text).waitFor();await shot(name)}
  own=IN;await read();
  await page.evaluate(()=>showTab('inbox'));await card.getByText('Your Machine switches over in a few minutes.').waitFor();assert.equal(await card.getByRole('button').count(),0);await fits('switching');await shot('5-switching');
  own={...own,move:null,done:true};await read();await page.getByText('Done. Your Machine now works').waitFor();assert.deepEqual(posts.at(-1),{do:'told'});await shot('6-done');
  own={...OUT,ended:true};await page.reload();await card.getByText('ChatGPT ended your sign-in.').waitFor();await fits('ended');await shot('7-ended');
  // a restart cut the sign-in off and the page was loaded again: the card says so under the same button, until they start again or sign in
  own={...OUT,problem:'restarted'};await page.reload();const cut=card.locator('.cg-cut');await cut.waitFor();if(ui==='en')assert.equal(await cut.textContent(),'Your Machine restarted before the sign-in was done. Try again.');
  assert.equal(await card.locator('.cg-go').count(),1);assert.equal(await card.getByRole('button').count(),2);await fits('cut off');await shot('7b-cut-off');
  {const [again]=await Promise.all([context.waitForEvent('page'),act('go').click()]);await again.close();await sheet.locator('.snooze-heading button').waitFor();assert.ok(await card.isHidden());
   own={...OUT};await sheet.locator('.snooze-heading button').click();await read();await act('go').waitFor();assert.equal(await cut.count(),0)}
  own={...OUT,problem:'restarted'};await read();await cut.waitFor();own=IN;await read();await cut.waitFor({state:'detached'});
  own=OUT;await read();await act('later').click();await card.waitFor({state:'hidden'});assert.deepEqual(posts.at(-1),{do:'later'});
  own={...OUT,stands_in:true};await read();await card.getByText('Included AI does the work until you sign in again.').waitFor();await fits('stands in');await shot('8-stands-in');
  own={...OUT,backup:true};ai={model:'included/gpt-6-luna',provider:'included',windows:[],checked_at:ago(1)};await page.reload();await card.getByText('Keep ChatGPT as your backup').waitFor();
  assert.equal(await card.getByText('Your ChatGPT plan then takes over when Included AI is used up, also for the reviews').count(),1);await card.getByText('Needs a paid plan.').waitFor();await fits('backup');await shot('10-backup');
  await page.evaluate(()=>showSettings('model'));await page.locator('#chatgpt-own').getByText('Keep ChatGPT as your backup').waitFor();await page.locator('#chatgpt-own').scrollIntoViewIfNeeded();await shot('11-backup-settings');
  own={...IN,backup:true,move:null};await read();await page.locator('#chatgpt-own').getByText('Your backup: it takes over when Included AI is used up.').waitFor();await shot('12-backup-signed-in');
  await page.evaluate(()=>showTab('inbox'));assert.ok(await card.isHidden());ai=null;
  own={...OUT,ended:true,dead:true};await read();assert.ok(await card.isHidden(),'Needs you says it');
  own={...IN,background:false,move:'background'};await read();assert.ok(await card.isHidden());
  own=null;await read();assert.ok(await card.isHidden());
  await context.close()}
 assert.deepEqual(errors,[]);console.log('ok');
}finally{await browser?.close();server.close()}
