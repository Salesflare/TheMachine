import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
import {navClick} from './nav-click.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Notifications: a Telegram bot of The Machine's own (machine/app/telegram_own.py): offered, a token sent once and never shown,
// Start awaited, connected, disconnected; nothing on a Machine without Telegram. A stand-in server: Telegram is never asked. SHOT_DIR=<folder> saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD),TOKEN='12345678:made-up-token-0123456789-abcdef',NAME='larkspur_todo_bot',posts=[];
const OFFERED={name:null,waiting:null,problem:null,links:false};let own,refuse,language='en';
const SHARED={waiting:null,name:null,username:null,linked:false,just:false,problem:null},SAM={...SHARED,name:'Sam Reed',username:'samreed',linked:true},LINK='https://t.me/larkspur_test_bot?start=made-up-code';
const p={phone:true,desktop:true,telegram:true};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.endsWith('.woff2')){res.setHeader('Content-Type','font/woff2');res.end(await readFile(brandFile(url.pathname)));return}
 const lang=url.pathname.match(/^\/i18n\/([\w-]+)\.json$/)?.[1];if(lang){res.end(await readFile(new URL(`../i18n/${lang}.json`,import.meta.url)));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],locale:{locale:'en-US',region:'US',language,language_set:true,date_locale:language,languages:{en:'English',[language]:language},saveable:true},hours:{days:[1,2,3,4,5],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',evening_time:'17:45',saveable:true},promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  notify:{prefs:{todo:p,result:p,reminder:p,digest:p,evening:p},telegram:true,telegram_own:own,email:false,device_kinds:{phone:1,desktop:1},push_ready:true,digest_at:'08:30'}}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body);if(action==='telegram_shared'){posts.push(args);const waiting=args.do==='connect'?LINK:null;own={...own,name:null,shared:{...SHARED,waiting}};res.end(JSON.stringify({telegram_own:own,...(waiting?{url:LINK}:{})}));return}
  if(action!=='telegram_own'){res.end('{}');return}posts.push(args);
  if(refuse){res.statusCode=400;res.end(JSON.stringify({error:refuse}));return}
  own=args.do==='add'?{...own,waiting:NAME,problem:null}:{...OFFERED};res.end(JSON.stringify({telegram_own:own}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,tag,scheme] of [[1440,900,'desktop','light'],[1440,900,'desktop','dark'],[390,844,'phone','light'],[390,844,'phone','dark'],[320,700,'small','light']]){
  own=null;refuse=null;posts.length=0;
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#telegram-own'),read=()=>page.evaluate(()=>refresh()),button=n=>box.getByRole('button',{name:n,exact:true}),field=box.locator('input[name="token"]');
  const fits=()=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#telegram-own *')].every(e=>e.getBoundingClientRect().right<=innerWidth));
  const shot=async n=>{assert.ok(await fits(),n);if(!process.env.SHOT_DIR)return;await box.scrollIntoViewIfNeeded();await screenshot(page,`${process.env.SHOT_DIR}/${n}-${tag}-${scheme}.png`)};
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
  await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="notify"]').click();await page.locator('#notify-more').getByText('This device').waitFor();
  assert.equal(await box.count(),0);  // no Telegram here
  own={...OFFERED,links:true};await read();await box.getByText('To-dos there only have a link now.').waitFor();
  own={...OFFERED};await read();await box.getByText('Your to-dos can come from a bot of their own.').waitFor();await shot('offered');
  assert.equal(await field.count(),0);await button('Set up').click();await field.waitFor();assert.ok(await field.evaluate(e=>e===document.activeElement));await shot('token');
  refuse='That bot already sends your to-dos. Make a new one.';await field.fill(TOKEN);await button('Connect').click();await page.getByText(refuse).waitFor();
  await button('Connect').waitFor();assert.equal(await field.inputValue(),TOKEN,'a token that was not saved is still there');assert.ok(!(await page.content()).includes(TOKEN));refuse=null;
  await field.fill(TOKEN);await read();assert.equal(await field.inputValue(),TOKEN);  // a refresh leaves what is being typed
  await button('Connect').click();await box.getByText(`Press Start in @${NAME}.`).waitFor();assert.deepEqual(posts.at(-1),{do:'add',token:TOKEN});assert.ok(!(await page.content()).includes(TOKEN));
  assert.equal(await box.getByRole('link',{name:'Open Telegram ↗'}).getAttribute('href'),`https://t.me/${NAME}?start=machine`);await shot('start');
  own={...OFFERED,problem:'Nobody pressed Start in time. Paste the token again.'};await box.getByText('Nobody pressed Start in time.').waitFor();await field.waitFor();await shot('problem');  // it looks again by itself
  own={...OFFERED,name:NAME};await read();await box.getByText(`To-dos come from @${NAME}. You can also ask it anything.`).waitFor();assert.equal(await field.count(),0);await shot('connected');
  page.once('dialog',d=>d.dismiss());const before=posts.length;await button('Disconnect').click();assert.equal(posts.length,before);
  page.once('dialog',d=>d.accept());await button('Disconnect').click();await button('Set up').waitFor();assert.deepEqual(posts.at(-1),{do:'disconnect'});
  // The Machine's bot, for everybody (machine/app/telegram_shared.py)
  own={...OFFERED,own:true,shared:SHARED};await read();await box.getByText('Get your to-dos in Telegram and ask anything there.').waitFor();await shot('shared-offered');
  await button('Use a bot of your own').click();await field.waitFor();await shot('shared-own');await button('Use The Machine’s bot').waitFor();
  const opened=[];await context.route('https://t.me/**',r=>{opened.push(r.request().url());return r.fulfill({contentType:'text/html',body:'Telegram'})});
  const tab=context.waitForEvent('page');await button('Use The Machine’s bot').click();const telegram=await tab;await telegram.waitForURL(LINK);await telegram.close();  // in the same press
  assert.deepEqual([posts.at(-1),opened],[{do:'connect'},[LINK]]);await box.getByText('Press Start in Telegram.').waitFor();
  assert.equal(await box.getByRole('link',{name:'Open Telegram ↗'}).getAttribute('href'),LINK);await shot('shared-start');
  await button('Cancel').click();await button('Connect').waitFor();assert.deepEqual(posts.at(-1),{do:'cancel'});
  await page.evaluate(()=>{window.open=()=>null});await button('Connect').click();await box.getByRole('link',{name:'Open Telegram ↗'}).waitFor();  // a blocked pop-up: the row still has the link
  assert.equal(new URL(page.url()).hostname,'127.0.0.1');
  own={...own,shared:{...SAM,just:true}};await box.getByText('Connected to Sam Reed (@samreed) just now.').waitFor();await shot('shared-just');  // seen by itself
  await button('Undo').click();await button('Connect').waitFor();assert.deepEqual(posts.at(-1),{do:'disconnect'});
  own={...own,shared:SAM};await read();await box.getByText('Connected to Sam Reed (@samreed).',{exact:true}).waitFor();await shot('shared-connected');
  page.once('dialog',d=>d.dismiss());const had=posts.length;await button('Disconnect').click();assert.equal(posts.length,had);
  page.once('dialog',d=>d.accept());await button('Disconnect').click();await button('Connect').waitFor();
  own={...own,shared:{...SHARED,problem:'Telegram was disconnected there.'}};await read();await box.getByText('Telegram was disconnected there.').waitFor();await shot('shared-ended');
  own={...OFFERED,own:true,there:true,shared:SHARED};await read();await box.getByText('To-dos come from the bot you have now.').waitFor();await button('Connect').waitFor();await button('Use a bot of your own').waitFor();await shot('shared-there');  // OpenClaw's
  own={...own,name:NAME,shared:SHARED};await read();await box.getByText(`To-dos come from your own bot, @${NAME}.`).waitFor();await button('Use The Machine’s bot').waitFor();await shot('shared-own-bot');
  await context.close();
 }
 // The longest languages on a phone: every state fits, and the offer is in that language
 for(const [lang,width] of [['de',390],['ru',390],['de',320],['ru',320]])for(const scheme of ['light','dark']){
  language=lang;own={...OFFERED,own:true,shared:SHARED};const words=JSON.parse(await readFile(new URL(`../i18n/${lang}.json`,import.meta.url)));
  const context=await browser.newContext({viewport:{width,height:844},isMobile:true,hasTouch:true,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const box=page.locator('#telegram-own');
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
  await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="notify"]').click();
  await box.getByText(words['Get your to-dos in Telegram and ask anything there.']).waitFor();
  for(const [name,state] of [['offered',{}],['own-bot',{name:NAME}],['start',{shared:{...SHARED,waiting:LINK}}],['just',{shared:{...SAM,just:true}}],['connected',{shared:SAM}]]){
   own={...OFFERED,own:true,shared:SHARED,...state};await page.evaluate(()=>refresh());
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#telegram-own *')].every(e=>e.getBoundingClientRect().right<=innerWidth)),`${lang} ${width} ${name}`);
   if(name==='own-bot')assert.equal(await box.locator('.tg-other').innerText(),words['Use The Machine’s bot']);  // not read into "{} Machine"
   if(process.env.SHOT_DIR){await box.scrollIntoViewIfNeeded();await screenshot(page,`${process.env.SHOT_DIR}/${lang}-${name}-${width}-${scheme}.png`)}
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);console.log('own Telegram bot: ok');
}finally{await browser?.close();server.close()}
