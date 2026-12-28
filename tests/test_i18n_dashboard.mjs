import assert from 'node:assert/strict';
import {catalogText,fillCatalogText} from './i18n-catalog.mjs';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Languages (i18n/, the i18n script in dashboard.html): a Machine whose language was never chosen takes the browser's on
// the first load and saves it once; Settings, General, Language switches the whole page at once, text that renders later
// included, and back to English without a reload. Words around filled-in parts ("{} · {} today") and plurals read
// translated too, and rows of parts joined by " · " part by part; t() is the same lookup for code. English is untouched when the language is English.
const dashboard=await dashboardPage();
const cats={};for(const l of ['en','nl','fr','de','es','it','pt-BR','zh-CN','ja','ko','ru'])cats[l]=await readFile(new URL(`../i18n/${l}.json`,import.meta.url),'utf8');
const [de,fr,nl,pt]=['de','fr','nl','pt-BR'].map(lang=>JSON.parse(cats[lang]));
const french=(key,...args)=>catalogText(fr,key,...args);
const languages={en:'English',nl:'Nederlands',fr:'Français',de:'Deutsch',es:'Español',it:'Italiano','pt-BR':'Português (Brasil)','zh-CN':'简体中文',ja:'日本語',ko:'한국어',ru:'Русский'};
const view=(language,set=true)=>({locale:'en-BE',region:'BE',language,language_set:set,clock:'auto',hour12:false,auto_hour12:false,
 date_locale:language==='en'?'en-GB':language.includes('-')?language:language+'-BE',languages,saveable:true});
let locale=view('en',false),saved=[],asked=[],todos=[],deliveries=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const cat=/^\/i18n\/(\w\w(?:-[A-Z]{2})?)\.json$/.exec(url.pathname);if(cat){asked.push(cat[1]);res.end(cats[cat[1]]||'{}');return}
 if(url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c);req.on('end',()=>{const {action,args}=JSON.parse(body);
  if(action!=='set_locale'){res.end('{}');return}saved.push(args);if(args.language)locale=view(args.language);res.end(JSON.stringify(locale))});return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:todos,promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries,review_health:{},review_runs:[],
  hours:{days:[1,2,3,4,5],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC',saveable:true},locale}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const errors=[];let browser;
const open=async(lang)=>{const context=await browser.newContext({viewport:{width:1440,height:900},timezoneId:'UTC',locale:lang}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'/');await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});return [context,page]};
const settingsLabel=page=>page.locator('#open-settings').innerText();
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // Never chosen: the browser's language (de-DE), saved once, and the page reads German.
 let [context,page]=await open('de-DE');
 await page.waitForFunction(()=>document.documentElement.lang==='de');
 assert.deepEqual(saved,[{language:'de'}]);
 assert.equal((await settingsLabel(page)).trim(),catalogText(de,'Settings'));
 // Settings, General: French, then back to English, without a reload.
 await navClick(page.locator('#open-settings'));
 await page.locator('#settings-tabs [data-settings-tab="general"]').click();
 assert.equal(await page.locator('#locale-language').inputValue(),'de');
 assert.equal(await page.locator('#locale-language option[value="fr"]').innerText(),'Français');
 await page.locator('#locale-language').selectOption('fr');
 await page.waitForFunction(()=>document.documentElement.lang==='fr');
 assert.deepEqual(saved.at(-1),{language:'fr'});
 assert.equal((await settingsLabel(page)).trim(),french('Settings'));
 assert.equal(await page.locator('#settings-locale strong').first().innerText(),french('Language'));
 assert.equal(await page.locator('#locale-language-note').innerText(),'');
 // Text rendered later, with filled-in parts and plurals, and t() for code.
 const later=await page.evaluate(()=>{const p=document.createElement('p');p.textContent='Forgot 1 saved sign-in.';document.body.append(p);
  const q=document.createElement('p');q.textContent='Forgot 3 saved sign-ins.';document.body.append(q);
  return new Promise(r=>setTimeout(()=>r([p.textContent,q.textContent,t('Language'),t('Forgot {} saved sign-ins.',2),t('Not in a catalog {}',4),i18nLookup('Connected account · Your calendar · alex@example.com')]),50))});
 const forgot=fr['Forgot {} saved sign-ins.'];
 assert.deepEqual(later,[fillCatalogText(forgot.one,1),fillCatalogText(forgot.other,3),french('Language'),fillCatalogText(forgot.other,2),
  'Not in a catalog 4',[french('Connected account'),french('Your calendar'),'alex@example.com'].join(' · ')]);
 // Where a decision came from reads in the page's language too, not "via dashboard" (an unknown source keeps its word).
 assert.deepEqual(await page.evaluate(()=>['dashboard','telegram','assistant','fleet','owner-chat','signed_in','agent','elsewhere','cli'].map(decisionVia)),
  [...['on the dashboard','on Telegram','automatically','from the Fleet','in the chat','after a sign-in','by an agent','elsewhere'].map(key=>french(key)),french('via {}','cli')]);
 // Which {} entry reads a text never depends on the catalog file's order: the most specific one wins.
 const order=await page.evaluate(()=>{const keys=ps=>ps.map(p=>p.f).join('\n');
  return [keys(i18nPatterns(I18N.cat))===keys(i18nPatterns(Object.fromEntries(Object.entries(I18N.cat).reverse()))),i18nLookup('Sign in to Acme on your Machine')]});
 assert.deepEqual(order,[true,french('Sign in to {} on your Machine','Acme')]);
 // A whole string wins over a frame around it; someone's own words never match a frame of the app's
 assert.deepEqual(await page.evaluate(()=>[i18nLookup('Open in Gmail ↗'),i18nLookup('Open in new tab ↗'),i18nLookup('Sending you the photos from the weekend tonight')]),
  [french('Open in {} ↗','Gmail'),french('Open in new tab ↗'),null]);
 await page.locator('#locale-language').selectOption('en');
 await page.waitForFunction(()=>document.documentElement.lang==='en');
 assert.equal((await settingsLabel(page)).trim(),'Settings');
 assert.equal(await page.locator('#settings-locale strong').first().innerText(),'Language');
 assert.equal(await page.locator('#locale-language-note').innerText(),'');
 await context.close();
 // Chosen already (English) with a Dutch browser: stays English, nothing saved, no catalog fetched.
 locale=view('en');saved=[];asked=[];
 [context,page]=await open('nl-BE');
 await page.waitForTimeout(300);
 assert.deepEqual(saved,[]);assert.deepEqual(asked,[]);
 assert.equal((await settingsLabel(page)).trim(),'Settings');
 await context.close();
 // Never chosen, a browser from Portugal: Brazilian Portuguese for now, saved once.
 locale=view('en',false);saved=[];
 [context,page]=await open('pt-PT');
 await page.waitForFunction(()=>document.documentElement.lang==='pt-BR');
 assert.deepEqual(saved,[{language:'pt-BR'}]);
 assert.equal((await settingsLabel(page)).trim(),catalogText(pt,'Settings'));
 await context.close();
 // Chosen Dutch: the next start reads Dutch at once, from the copy kept on the device.
 locale=view('nl');
 [context,page]=await open('en-US');
 await page.waitForFunction(()=>document.documentElement.lang==='nl');
 assert.equal((await settingsLabel(page)).trim(),catalogText(nl,'Settings'));
 await page.reload();
 assert.equal(await page.evaluate(()=>document.documentElement.lang),'nl');  // before any state arrives
 await context.close();
 // Calendar text built in code: a week range in the language's own order, a time range with a dash, counts by its
 // plural rules, and a row of parts (" · ") part by part, never one count swallowing the rest.
 const cal={nl:['26 okt – 1 nov 2026','26–30 okt 2026'],fr:['26 oct. – 1 nov. 2026','26–30 oct. 2026'],de:['26. Okt. – 1. Nov. 2026','26.–30. Okt. 2026']};
 for(const [lang,dates] of Object.entries(cal)){locale=view(lang);
  const guests=JSON.parse(cats[lang])['{} guests'],one=fillCatalogText(guests.one,1),many=fillCatalogText(guests.other,3);
  const want=[...dates,one,many,'Wren · '+one];
  [context,page]=await open('en-US');await page.waitForFunction(l=>document.documentElement.lang===l,lang);
  assert.deepEqual(await page.evaluate(()=>[calSpan(new Date(2026,9,26)),calSpan(new Date(2026,9,26),5),t(['{} guest','{} guests'],1),t(['{} guest','{} guests'],3),i18nLookup('Wren · 1 guest')]),want,lang);
  assert.equal(await page.evaluate(()=>rangeText('09:45','10:30')),'09:45–10:30',lang);
  // text already in the language is read as it is: "nu een to-do" holds no count, so "{} to-do" never makes it "to-do's"
  if(lang==='nl')assert.deepEqual(await page.evaluate(()=>[i18nLookup('nu een to-do'),i18nLookup('Je zei het di 27 okt · nu een to-do'),i18nLookup('3 to-dos')]),[null,null,fillCatalogText(nl['{} to-dos'].other,3)]);
  await context.close()}
 locale=view('en');[context,page]=await open('en-US');
 assert.deepEqual(await page.evaluate(()=>[calSpan(new Date(2026,9,26)),rangeText('09:45','10:30'),t(['{} guest','{} guests'],1),t(['{} guest','{} guests'],3)]),['26 Oct – 1 Nov 2026','09:45 to 10:30','1 guest','3 guests']);
 // English week ranges follow the region's date order (Settings), as the day headings do: day first here (en-GB),
 // US order in the US. Never one order in the range and the other in the headings under it.
 assert.deepEqual(await page.evaluate(()=>{const w=d=>[calSpan(new Date(2026,10,9)),calSpan(new Date(2026,11,28)),calDate('2026-11-13')],gb=w();DL='en-US';const us=w();DL='en-GB';return [gb,us]}),
  [['9 – 15 Nov 2026','28 Dec 2026 – 3 Jan 2027','Fri 13 Nov'],['Nov 9 – 15, 2026','Dec 28, 2026 – Jan 3, 2027','Fri, Nov 13']]);
 // A sync count reads in the language; a lone sync, good or failed, draws no bars, nor do failures before a first good sync
 const syncs=()=>[String(spark({last_success:'2026-10-26T10:00:00Z',sync_activity:[0,1,2,3,4].map(i=>({status:i<2?'error':'success',signals:1,at:'2026-10-26T10:00:00Z'}))})).match(/aria-label="([^"]*)/)[1],t(['{} signal','{} signals'],1)];
 assert.deepEqual(await page.evaluate(syncs),['Last 5 syncs: 2 failed','1 signal']);
 const fail={status:'error',signals:0,at:'2026-10-26T10:00:00Z'};
 assert.deepEqual(await page.evaluate(f=>[spark({last_success:f.at,sync_activity:[{...f,status:'success',signals:3}]}),spark({last_success:f.at,sync_activity:[f]}),spark({sync_activity:[f,f,f]})].map(String),fail),['','','']);
 await context.close();
 locale=view('pt-BR');[context,page]=await open('en-US');await page.waitForFunction(()=>document.documentElement.lang==='pt-BR');
 assert.deepEqual(await page.evaluate(syncs),[catalogText(pt,'Last {} syncs: {} failed',5,2),fillCatalogText(pt['{} signals'].one,1)]);
 assert.equal(await page.evaluate(()=>t('Last signal {}','seg., 26 de out.')),catalogText(pt,'Last signal {}','seg., 26 de out.'));
 await context.close();
 // A sentence without a translation yet stays whole English on the page, never half read into another frame ("Back to {}", "{} left")
 locale=view('de');[context,page]=await open('en-US');await page.waitForFunction(()=>document.documentElement.lang==='de');
 assert.equal(de['Back to {}'],'Zurück zu {}');
 assert.deepEqual(await page.evaluate(()=>new Promise(done=>{const p=document.createElement('p');p.textContent=t('Back to {} so far, a line nobody translated',9);document.body.append(p);setTimeout(()=>done([p.textContent,i18nLookup('Back to 9')]),50)})),['Back to 9 so far, a line nobody translated','Zurück zu 9']);
 await context.close();
 // A to-do's title reads as written in every language, wherever it shows: a frame like "Send {}" or "Prepare for {}"
 // never translates its first words ("Отправить the team ..."), also not in a spot that isn't marked translate="no"
 const titles=['Send the team the weekly numbers','Prepare for the demo with the new team','Review'];
 todos=titles.map((title,i)=>({id:String(i+1).repeat(16),title,body:'Ready.',status:'prepared',preparation_status:'ok',scope:'work',created_at:'2026-11-14T09:00:00Z',event_ids:[i+1]}));
 deliveries=todos.map((s,i)=>({id:i+1,suggestion_id:s.id,status:'sent',updated_at:'2026-11-14T09:30:00Z'}));
 for(const lang of ['ru','zh-CN','ja','ko','fr']){locale=view(lang);
  [context,page]=await open('en-US');await page.waitForFunction(l=>document.documentElement.lang===l,lang);
  // Connections is drawn when it first shows: in the language already chosen
  await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);await page.evaluate(()=>showTab('health'));
  await page.waitForFunction(()=>document.querySelectorAll('#deliveries>div').length===3);
  const checks=await page.evaluate(()=>[i18nLookup('Checks'),document.querySelector('#health-tabs').textContent]);
  assert.ok(checks[0]&&checks[1].includes(checks[0])&&!checks[1].includes('Checks'),lang+': '+checks);
  const seen=await page.evaluate(ts=>{const p=document.createElement('p');p.textContent=ts[0];document.body.append(p);
   return new Promise(r=>setTimeout(()=>{const changed=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
    for(let n;(n=w.nextNode());){const en=(I18N.orig.get(n)??n.nodeValue).replace(/\s+/g,' ').trim();if(ts.includes(en)&&n.nodeValue.replace(/\s+/g,' ').trim()!==en)changed.push(n.nodeValue)}
    r({changed,rows:[...document.querySelectorAll('#deliveries>div .grow')].map(x=>x.textContent),added:p.textContent,lookup:ts.map(x=>i18nLookup(x))})},50))},titles);
  assert.deepEqual(seen,{changed:[],rows:titles,added:titles[0],lookup:[null,null,null]},lang);
  // times and other coding-font text in another script fall back to the language's sans, never a system monospace
  const fonts=await page.evaluate(()=>{const s=document.createElement('span');s.className='mono';document.body.append(s);
   return [getComputedStyle(document.querySelector('#deliveries time')).fontFamily,getComputedStyle(s).fontFamily]});
  if(lang!=='fr'){assert.doesNotMatch(fonts[0],/mono/i,lang);assert.match(fonts[1],/^"Mono Latin",/,lang);assert.doesNotMatch(fonts[1],/monospace/,lang)}
  // the frames still read UI text that is no to-do's title
  assert.notEqual(await page.evaluate(()=>i18nLookup('Prepare for {}'.replace('{}','the meeting'))),null,lang);
  await context.close()}
 todos=[];deliveries=[];
 assert.deepEqual(errors,[]);
 console.log('i18n dashboard: ok');
}finally{await browser?.close();server.close()}
