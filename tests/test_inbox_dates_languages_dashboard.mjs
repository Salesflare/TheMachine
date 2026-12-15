import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';

// Dates in the Inbox and the to-do list read in the dashboard's language, in all 11: a row's day ("15. Dez."), a
// snoozed conversation's return ("Zurückgestellt bis heute 12:00", "... bis Di. 19:13") and a to-do coming back later
// are the language's words (Intl with the Machine's date_locale), never English ones around them ("today", " at ").
const LANGS=['en','nl','fr','de','es','it','pt-BR','zh-CN','ja','ko','ru'];
const now='2026-12-11T10:00:00Z',at=h=>new Date(Date.parse(now)+h*3600e3).toISOString();
const [dashboard,scripts]=JSON.parse(execFileSync('python3',['-c','import json; from machine.web.serving import dashboard_files; print(json.dumps(dashboard_files("fixture", "owner", "/")))'],
 {cwd:new URL('../',import.meta.url),encoding:'utf8',maxBuffer:1<<24}));
const catalogs=Object.fromEntries(LANGS.map(l=>[l,readFileSync(new URL(`../i18n/${l}.json`,import.meta.url),'utf8')]));
const dateLocale=l=>l==='en'?'en-GB':l.includes('-')?l:l+'-BE';
const languages={en:'English',nl:'Nederlands',fr:'Français',de:'Deutsch',es:'Español',it:'Italiano','pt-BR':'Português (Brasil)','zh-CN':'简体中文',ja:'日本語',ko:'한국어',ru:'Русский'};
const row=(id,who,hours,more)=>({id,thread:'t'+id,kind:'gmail.message',account:'mail',channel:'email',who,what:'Floor plan',at:at(hours),
 state:'unchecked',conversation_state:'open',waits:[],reply:null,...more});
const rows=[row(1,'Dana Vale',-1),row(2,'Marin Lake',-150),row(3,'Oak Studio',-2,{todo_snoozed_until:at(2)}),
 row(4,'Robin Cole',-3,{conversation_state:'snoozed',snoozed_until:at(2)}),row(5,'Ellis Reed',-4,{conversation_state:'snoozed',snoozed_until:'2026-12-15T19:13:00Z'})];
const todos=[{id:'a1a1a1a1a1a1a1a1',title:'Send the floor plan',body:'',status:'snoozed',snoozed_until:'2026-12-15T09:00:00Z',scope:'work',created_at:now,event_ids:[]},
 {id:'b2b2b2b2b2b2b2b2',title:'Pay the invoice',body:'',status:'snoozed',snoozed_until:'2026-12-16T09:00:00Z',outcome:JSON.stringify({state:'snoozed'}),scope:'work',created_at:now,event_ids:[]}];
let lang='en';
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(Object.hasOwn(scripts,url.pathname.slice(1))){res.setHeader('Content-Type','text/javascript');res.end(scripts[url.pathname.slice(1)]);return}
 const cat=/^\/i18n\/([\w-]+)\.json$/.exec(url.pathname);if(cat){res.setHeader('Content-Type','application/json');res.end(catalogs[cat[1]]||'{}');return}
 if(url.pathname==='/api/status')return json({suggestions:todos,promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},
  locale:{locale:'en-BE',region:'BE',language:lang,language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:dateLocale(lang),languages}});
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){const show=q.get('show'),open=rows.filter(r=>r.conversation_state==='open'),snoozed=rows.filter(r=>r.conversation_state==='snoozed');
  return json({channels:[['email','Email']],next:null,items:show==='snoozed'?snoozed:show==='inbox'?open:[],counts:{me:0,them:0,snoozed:snoozed.length}})}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const {chromium}=await import('./browser.mjs');
let browser;
// English words a date could leave behind: weekdays, months, and the words around them
const ENGLISH=/(?<!\p{L})(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Oct|Nov|Dec|today|tomorrow|at)(?!\p{L})/u;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const l of LANGS){
  lang=l;const loc=dateLocale(l),fmt=(v,o)=>new Intl.DateTimeFormat(loc,o).format(new Date(v));
  const context=await browser.newContext({viewport:{width:1280,height:900},locale:'en-US',timezoneId:'UTC',reducedMotion:'reduce'});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const text=sel=>page.locator(sel).innerText();
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});
  // the to-do coming back later: its day in the language, no English around it
  const later=page.locator('#later-list');await later.waitFor({state:'attached'});
  await later.evaluate(d=>{d.open=true});
  const cards=page.locator('#later-list .card');await cards.nth(1).waitFor();
  for(const [i,day] of [[0,'2026-12-15T09:00:00Z'],[1,'2026-12-16T09:00:00Z']]){const back=await cards.nth(i).innerText();
   assert.ok(back.includes(fmt(day,{weekday:'short',day:'numeric',month:'short'})),`${l}: ${back}`);
   if(l==='en'&&i)assert.match(back,/Snoozed until Wed 16 Dec at 09:00/);
   if(l!=='en')assert.doesNotMatch(back,ENGLISH,`${l}: ${back}`)}
  await page.locator('#tab-inbox').evaluate(el=>el.click());
  const item=id=>`.ib-item:has([data-ib-event="${id}"])`;
  await page.locator(item(2)).waitFor();
  // a row from days ago shows its day and month; a to-do snoozed until today says today in the language
  assert.ok((await text(item(2)+' .ib-at')).includes(fmt(at(-150),{day:'numeric',month:'short'})),l);
  const todoLine=await text(item(3)+' .ib-todo-later');
  if(l!=='en')assert.doesNotMatch(todoLine,ENGLISH,`${l}: ${todoLine}`);
  // the Snoozed view: back today, and back on a weekday this week
  await page.evaluate(()=>ibPick('show','snoozed'));await page.locator(item(5)).waitFor();
  const today=await text(item(4)+' .ib-event'),weekday=await text(item(5)+' .ib-event');
  assert.ok(weekday.includes(fmt('2026-12-15T19:13:00Z',{weekday:'short'})),`${l}: ${weekday}`);
  if(l!=='en')for(const line of [today,weekday])assert.doesNotMatch(line,ENGLISH,`${l}: ${line}`);
  assert.deepEqual(errors,[]);
  await context.close();
 }
 console.log(`inbox and to-do dates ok in ${LANGS.length} languages`);
}finally{await browser?.close();server.close()}
