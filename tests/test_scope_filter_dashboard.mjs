import assert from 'node:assert/strict';
import {catalogText,fillCatalogText} from './i18n-catalog.mjs';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {scopeClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter} from './page-calls.mjs';
const scopeSaved=c=>c.action==='set_locale'&&'todo_scope' in c.args;
const {chromium}=await import('./browser.mjs');

// The To-dos filter (All, Work, Personal) lives on the Machine (locale_prefs todo_scope), so a phone and a computer show
// the same list: a filter a browser kept from before goes to the Machine once and the browser forgets it, a change on
// another device arrives with the next refresh, and a filter that is on says so at the top of the list ("Personal only
// · Show all", "No personal to-dos · Show all" when it hides everything), in the owner's language. The greeting's counts
// ("1 to-do for you", "2 to-dos for you") read translated, with their plural, too. SHOTS=<folder> saves screenshots at 1440x900 and 390x844, en and nl.
const dashboard=await dashboardPage();
const cats={};for(const l of ['en','nl'])cats[l]=await readFile(new URL(`../i18n/${l}.json`,import.meta.url),'utf8');
const now=new Date().toISOString();
const card=(id,scope,title,status='pending')=>({id:id.repeat(16),status,title,body:'A useful suggestion.',created_at:now,scope,result_files:[],original_urls:[]});
let suggestions,locale,saved;
const view=(language,todo_scope)=>({locale:'en-BE',region:'BE',language,language_set:true,clock:'auto',hour12:false,auto_hour12:false,
 date_locale:language==='en'?'en-GB':language+'-BE',languages:{en:'English',nl:'Nederlands'},todo_scope,saveable:true});
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const cat=/^\/i18n\/(\w\w)\.json$/.exec(url.pathname);if(cat){res.end(cats[cat[1]]||'{}');return}
 if(url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c);req.on('end',()=>{const {action,args}=JSON.parse(body);
  if(action!=='set_locale'){res.end('{}');return}saved.push(args);if('todo_scope' in args)locale={...locale,todo_scope:args.todo_scope};res.end(JSON.stringify(locale))});return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions,promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  hours:{days:[1,2,3,4,5],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC',saveable:true},locale}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const errors=[];let browser;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const shot=async(page,name)=>{if(shots)await page.screenshot({path:`${shots}/${name}.png`})};
const open=async({width=1440,height=900,kept=null}={})=>{const context=await browser.newContext({viewport:{width,height},timezoneId:'UTC',locale:'en-US'}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 if(kept)await context.addInitScript(v=>{if(!sessionStorage.getItem('seeded')){sessionStorage.setItem('seeded','1');localStorage.setItem('scope-filter',v)}},kept);
 page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'/');await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});return [context,page]};
const note=page=>page.locator('#suggestions .scope-note');
const shown=page=>page.locator('#suggestions article[id^="task-"]').count();
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 suggestions=[card('a','work','Reply to the supplier'),card('b','work','Send the quarterly numbers'),card('c','personal','Book the dentist')];
 const nl=JSON.parse(cats.nl);
 for(const [lang,width,height] of [['en',1440,900],['nl',1440,900],['en',390,844],['nl',390,844]]){
  const label=key=>lang==='nl'?catalogText(nl,key):key;
  const scopeLine=(...keys)=>keys.map(label).join(' · '),count=nl['{} to-dos for you'];
  // A browser that kept Personal from before, on a Machine without a filter yet: the Machine takes it, once.
  locale=view(lang,null);saved=[];
  let [context,page]=await open({width,height,kept:'personal'});
  await page.waitForFunction(()=>document.querySelector('#suggestions .scope-note'));
  await page.waitForFunction(()=>localStorage.getItem('scope-filter')===null);
  assert.deepEqual(saved,[{todo_scope:'personal'}]);assert.equal(locale.todo_scope,'personal');
  if(lang==='nl')await page.waitForFunction(()=>document.documentElement.lang==='nl');
  assert.equal((await note(page).innerText()).replace(/\s+/g,' ').trim(),scopeLine('Personal only','Work','Show all'));
  assert.equal(await note(page).locator('[data-scope="work"]').getAttribute('aria-label'),label('Switch to Work'));
  assert.equal(await shown(page),1);
  if(width>=1440)assert.equal(await page.locator('#page-head .page-sub').innerText(),lang==='nl'?fillCatalogText(count.one,1):'1 to-do for you');
  await shot(page,`${lang}-${width}x${height}-personal`);
  // The line switches to the other area in place: the same filter as the sidebar's, kept on the Machine
  assert.deepEqual((await callAfter(page,scopeSaved,()=>note(page).locator('[data-scope="work"]').click())).args,{todo_scope:'work'});
  await note(page).getByText(label('Work only'),{exact:true}).waitFor();
  assert.equal((await note(page).innerText()).replace(/\s+/g,' ').trim(),scopeLine('Work only','Personal','Show all'));
  assert.equal(await page.locator('.side-label [data-scope="work"]').getAttribute('aria-pressed'),'true');
  assert.equal(await shown(page),2);
  await shot(page,`${lang}-${width}x${height}-work`);
  assert.deepEqual((await callAfter(page,scopeSaved,()=>note(page).locator('[data-scope="personal"]').click())).args,{todo_scope:'personal'});
  await note(page).getByText(label('Personal only'),{exact:true}).waitFor();
  // Another device switches to Work: the next refresh shows it here too.
  locale={...locale,todo_scope:'work'};await page.evaluate(()=>refresh());
  await note(page).getByText(label('Work only'),{exact:true}).waitFor();
  assert.equal(await shown(page),2);
  // Greeting counts read in the owner's language.
  if(width>=1440)assert.equal(await page.locator('#page-head .page-sub').innerText(),lang==='nl'?fillCatalogText(count.other,2):'2 to-dos for you');
  // Show all: the Machine keeps All, and the line goes.
  assert.deepEqual((await callAfter(page,scopeSaved,()=>note(page).locator('[data-scope="all"]').click())).args,{todo_scope:'all'});
  await note(page).waitFor({state:'detached'});assert.equal(await shown(page),3);
  await shot(page,`${lang}-${width}x${height}-all`);
  await context.close();
  // A filter that hides everything says so, instead of All clear.
  locale=view(lang,'personal');saved=[];suggestions[2].status='completed';
  [context,page]=await open({width,height});
  if(lang==='nl')await page.waitForFunction(()=>document.documentElement.lang==='nl');
  await note(page).waitFor();
  assert.equal((await note(page).innerText()).replace(/\s+/g,' ').trim(),scopeLine('No personal to-dos','Work','Show all'));
  assert.equal(await page.locator('#suggestions .all-clear').count(),0);
  if(width>=1440)assert.equal(await page.locator('#page-head .page-sub').count(),0,'no All clear while a filter hides the rest');
  assert.deepEqual(saved,[],'a Machine that has a filter is never overwritten by a browser');
  await shot(page,`${lang}-${width}x${height}-personal-empty`);
  await context.close();suggestions[2].status='pending';
 }
 // The sidebar's own filter saves on the Machine as well.
 locale=view('en','all');saved=[];
 {const [context,page]=await open();assert.deepEqual((await callAfter(page,scopeSaved,()=>scopeClick(page,'Work'))).args,{todo_scope:'work'});await note(page).waitFor();
  assert.equal(await page.evaluate(()=>localStorage.getItem('scope-filter')),null);
  // The filter draws the to-dos and the sidebar in the frame after the click; the rest of the page only once that is painted
  // (counted by a part of the whole drawing that runs every time: hidden tabs wait until they show)
  const drawn=await page.evaluate(async()=>{let n=0;const f=renderModelUsage;renderModelUsage=(...a)=>{n++;return f(...a)};
   try{scopeSet('personal');const at=n;await new Promise(r=>requestAnimationFrame(()=>setTimeout(()=>setTimeout(r))));return [at,n,[...document.querySelectorAll('#suggestions .scope-note')].length]}finally{renderModelUsage=f}});
  assert.deepEqual(drawn,[0,1,1],'the list at once (with its note), the rest just after');
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
