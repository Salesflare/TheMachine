import assert from 'node:assert/strict';
import {readFile,mkdir,writeFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What a Machine still lacks to make its to-dos leads the top of To-dos (dashboard/setup-card.js, setupFirst): no mail
// and no calendar, "Connect your mail and calendar to get your first to-dos."; no mail, "Connect your mail to get your
// first to-dos."; both with Gmail, Outlook and Other email, each straight to its own sign-in under Connections. Mail but
// no calendar, "Connect your calendar" with Connect to the calendar of the mail they have. Its × puts it away for good,
// kept on the Machine (setup_dismiss 'mail' and 'calendar'). Only chats connected: the mail step still shows, with the
// same ×. On a self-hosted Machine that isn't paired, the sign-in says to pair first, with "Use your own app" open
// beside it. A hosted Machine still missing its AI or mail has that step on the card, and a frame shows nothing.
// SHOTS=<folder> saves screenshots (390 and 1280, light and dark) and the card's measurements (measurements.json).
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const MAIL={id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'};
const OUTLOOK={id:'ol',service:'outlook',email:'owner@example.org',display_name:'Mail',status:'ok'};
const CAL={id:'cal',service:'calendar',email:'owner@example.org',display_name:'Calendar',status:'ok'};
const ICS={id:'ics',service:'ics',display_name:'Calendar feed',status:'ok'};
const CHAT={id:'wa',service:'whatsapp',display_name:'WhatsApp',status:'ok'};
const TODO={id:'ab'.repeat(8),title:'Reply to Robin about the garden plan',body:'Robin asked for the dates.',status:'pending',scope:'personal',created_at:now,event_ids:[1]};
let kept=null,connectors=[],suggestions=[],manage=null,paired=false,reviewsOn=true,live={runs:[]},setup={},lang='en';
const CALS=['calendar','outlook_calendar','ics'];
const fresh=o=>({closed:false,dismissed:[],phones:0,whatsapp:false,calendar:connectors.some(c=>CALS.includes(c.service)),
 mail_accounts:connectors.filter(c=>['gmail','outlook'].includes(c.service)).length,add:o?.add||'google',more:false,memory:true,since:now});
const status=()=>({suggestions,promises:[],connectors,suggestion_counts:{pending:suggestions.length},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
 review_live:live,reviews_on:reviewsOn,setup_card:setup,locale:{language:lang,language_set:true,languages:{en:'English',de:'Deutsch',ru:'Русский'}},...(manage?{manage_url:manage,reviews_auto:true}:{})});
const SOURCES=[['gmail','Gmail','gmail','google'],['calendar','Google Calendar','calendar','google'],['outlook','Outlook','outlook','microsoft'],['outlook_calendar','Outlook Calendar','outlook_calendar','microsoft']]
 .map(([name,label,service,signin])=>({name,label,service,what:'Yours.',connected:0,form:{fields:[]},signin}));
const actions=[];let late=false;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'||url.pathname==='/frame'){res.setHeader('Content-Type','text/html');res.end(url.pathname==='/'?dashboard:'<!doctype html><iframe src="/" style="width:1200px;height:800px"></iframe>');return}
 if(url.pathname==='/api/status'){if(kept){const was=kept;kept=null;res.end(JSON.stringify({...status(),...was,_kept:60}));return}
  if(late){late=false;await new Promise(r=>setTimeout(r,1500))}res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);if(r.action!=='todo_ready')actions.push(r);
  if(r.action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:null,paired,pair_url:'https://app.example.test/pair',sources:SOURCES}));return}
  // the Machine keeps a step put away (setup_card.setup_dismiss): every device gets it with its next state
  if(r.action==='setup_dismiss'){setup={...setup,dismissed:[...new Set([...setup.dismissed,r.args.step])].sort()};res.end(JSON.stringify({setup_card:setup}));return}
  if(r.action==='setup_restore'){setup={...setup,dismissed:setup.dismissed.filter(x=>x!==r.args.step)};res.end(JSON.stringify({setup_card:setup}));return}
  res.end('{}');return}
 // the catalogs, for the owner's language (i18n/)
 {const m=/^\/i18n\/([a-z]{2}(?:-[A-Z]{2})?)\.json$/.exec(url.pathname);if(m){try{res.end(await readFile(new URL(`../i18n/${m[1]}.json`,import.meta.url)))}catch{res.statusCode=404;res.end('{}')}return}}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2)$/.test(url.pathname)){try{const f=await readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url));res.setHeader('Content-Type',url.pathname.endsWith('.png')?'image/png':url.pathname.endsWith('.webp')?'image/webp':'font/woff2');res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const measured={};
const errors=[];let browser;
const reset=(o={})=>{lang=o.lang||'en';connectors=o.connectors||[];suggestions=o.suggestions||[];manage=o.manage||null;paired=!!o.paired;reviewsOn=o.reviewsOn??true;live=o.live||{runs:[]};setup=fresh(o);actions.length=0};
const open=async({width=1280,height=800,scheme='light',url=base}={})=>{const mobile=width<600;
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,colorScheme:scheme,locale:'en-US'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.addInitScript(()=>{try{sessionStorage.setItem('device-session',String(Date.now()-120000))}catch{}});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
 await page.goto(url);if(url===base)await page.waitForFunction(()=>typeof state!=='undefined'&&state?.suggestions);await page.waitForTimeout(150);return {context,page}};
const card=page=>page.evaluate(()=>{const el=document.querySelector('#setup-card');const shown=!!el&&!el.hidden&&el.getBoundingClientRect().height>0;
 const first=!!el&&(el.classList.contains('sf-mail')||el.classList.contains('sf-one'));
 return {shown,first,head:shown?(el.querySelector('.setup-head strong')||el.querySelector('.sf-one .setup-label'))?.innerText.replace(/\s+/g,' ').trim()??'':'',
  buttons:shown?[...el.querySelectorAll('.setup-mail button,.sf-one .setup-go')].map(b=>[b.textContent,b.dataset.connectOpen||b.dataset.setupGo]):[],close:shown&&first?el.querySelector('.setup-x.setup-main')?.dataset.setupDismiss??null:null,
  rows:shown?[...el.querySelectorAll('.setup-row')].map(r=>r.dataset.step):[]}});
// The card's left edge against the to-dos', its text against its first button, the buttons' bottoms, and its × against
// the head's text and the card's right edge (pixels, rounded to tenths)
const measure=page=>page.evaluate(()=>{const r=e=>e?.getBoundingClientRect(),el=document.querySelector('#setup-card'),c=r(el),head=r(el.querySelector('.setup-head strong')),x=r(el.querySelector('.setup-head .setup-x')),
 bs=[...el.querySelectorAll('.setup-mail button')].map(r),list=r(document.querySelector('#suggestions')),f=n=>Math.round(n*10)/10,pad=parseFloat(getComputedStyle(el).paddingRight)+parseFloat(getComputedStyle(el).borderRightWidth);
 const range=document.createRange();range.selectNodeContents(el.querySelector('.setup-head strong'));const line=range.getClientRects()[0];
 return {card_left:f(c.left),list_left:f(list.left),text_left:f(line.left),button_left:f(bs[0].left),button_bottoms:bs.map(b=>f(b.bottom)),button_tops:bs.map(b=>f(b.top)),
  x_right:f(x.right),card_inner_right:f(c.right-pad),x_center_y:f(x.top+x.height/2),first_line_center_y:f(line.top+line.height/2),head_center_y:f(head.top+head.height/2)}});
const shot=async(page,name)=>{if(shots){await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(150);await page.screenshot({path:`${shots}/${name}.png`});
 if(await page.evaluate(()=>!!document.querySelector('#setup-card.sf-mail:not(.sf-step) .setup-x')))measured[name]=await measure(page)}};
const signin=page=>page.evaluate(()=>{const p=document.querySelector('#connect-add .connect-signin');return p?{head:p.querySelector('h3')?.textContent,text:p.innerText.replace(/\s+/g,' '),
 other:p.querySelector('details.connect-other')?.open??null,primary:p.querySelector('button.primary')?.textContent}:null});
// The card's own ×: its center this far inside the card's border, the line "Today so far" has its × on
const xInset=page=>page.evaluate(()=>{const el=document.querySelector('#setup-card'),c=el.getBoundingClientRect(),x=el.querySelector('.setup-x.setup-main').getBoundingClientRect();
 return Math.round(c.right-parseFloat(getComputedStyle(el).borderRightWidth)-(x.left+x.width/2))});
const MAIL_BUTTONS=[['Gmail','gmail'],['Outlook','outlook'],['Other email','imap']];
const BOTH='Connect your mail and calendar to get your first to-dos.',MAIL_ONLY='Connect your mail to get your first to-dos.';
const sizes=[[1280,800],[390,844]],schemes=['light','dark'];
const dismissed=()=>actions.filter(a=>a.action==='setup_dismiss').map(a=>a.args.step);
// until the Machine got n of them (the page posts one step at a time)
const posted=async(action,n)=>{for(let i=0;i<200&&actions.filter(a=>a.action===action).length<n;i++)await new Promise(r=>setTimeout(r,25))};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});

 // A brand-new self-hosted Machine, not paired, nothing connected: the one first step for mail and calendar, above the
 // empty list, at every size, with its ×.
 for(const [width,height] of sizes)for(const scheme of schemes){reset();
  const {context,page}=await open({width,height,scheme});
  const c=await card(page);
  assert.deepEqual(c,{shown:true,first:true,head:BOTH,buttons:MAIL_BUTTONS,close:'mail,calendar',rows:[]});
  assert.equal(await xInset(page),20,'its × on the line of the other cards\'');
  assert.ok(await page.evaluate(()=>{const n=document.querySelector('#setup-card').getBoundingClientRect(),e=document.querySelector('#suggestions').getBoundingClientRect();
   return n.bottom<=e.top+1&&document.documentElement.scrollWidth<=innerWidth&&n.left>=0&&n.right<=innerWidth}),'above the list, fits the screen');
  // nothing to check without mail: no robot, no line, no Check now under the card
  assert.equal(await page.evaluate(()=>[...document.querySelectorAll('#suggestions .all-clear,#suggestions [data-check-now]')].some(e=>e.getClientRects().length>0)),false,'the empty state hides');
  await shot(page,`missing-both-${width}-${scheme}`);
  if(width===1280&&scheme==='light'){
   // Gmail: straight to Google's sign-in; not paired, so pairing first with the other way open beside it
   await page.locator('[data-connect-open="gmail"]').click();await page.locator('#connect-add .connect-signin').waitFor();
   const s=await signin(page);assert.equal(s.head,'Google');assert.equal(s.primary,'Pair this Machine');assert.equal(s.other,true,'Use your own app is open');
   assert.match(s.text,/Use your own app/)}
  await context.close()}

 // In the owner's language each case is its own whole sentence: no English word in the card (brand names aside), never
 // an English sentence read half into a frame like "Connect {}" (shell-i18n.js keeps an untranslated sentence whole).
 for(const lang of ['de','ru'])for(const [o,why] of [[{},'mail and calendar'],[{connectors:[ICS]},'mail'],[{connectors:[MAIL],suggestions:[TODO],paired:true},'calendar']]){
  reset({...o,lang});const {context,page}=await open({width:390,height:844});
  // drawn in the owner's language: its last button (from the same draw as the sentence) no longer English
  await page.waitForFunction(l=>{const b=[...document.querySelectorAll('#setup-card:is(.sf-mail,.sf-one) :is(.setup-mail button,.setup-go)')].at(-1);
   return document.documentElement.lang===l&&!!b&&!['Other email','Connect'].includes(b.textContent.trim())},lang);
  const text=await page.evaluate(()=>document.querySelector('#setup-card').innerText.replace(/\s+/g,' ').trim());
  const english=text.replace(/\b(Gmail|Outlook|E-Mail)\b/g,'').match(/\b(connect|your|mail|calendar|and|to|get|first|to-dos|other|email)\b/gi);
  assert.equal(english,null,`${lang}, missing ${why}: no English in "${text}"`);
  if(shots)await page.locator('#setup-card').screenshot({path:`${shots}/first-${lang}-${why.replace(/ /g,'-')}.png`});
  await context.close()}

 // Paired: Outlook goes straight to Sign in with Microsoft, its other way folded.
 {reset({paired:true});const {context,page}=await open();
  await page.locator('[data-connect-open="outlook"]').click();await page.locator('#connect-add .connect-signin').waitFor();
  const s=await signin(page);assert.equal(s.head,'Microsoft');assert.equal(s.primary,'Sign in with Microsoft');assert.equal(s.other,false);
  await context.close()}

 // A calendar but no mail: only the mail is asked for.
 {reset({connectors:[ICS]});const {context,page}=await open();
  assert.deepEqual(await card(page),{shown:true,first:true,head:MAIL_ONLY,buttons:MAIL_BUTTONS,close:'mail',rows:[]});await context.close()}

 // Mail in, no calendar: the same top card asks for the calendar of the mail they have, as one line like the setup
 // to-do's rows (icon, text, Connect, ×), on a computer and a phone; the rest of the setup to-do waits.
 for(const [width,height] of sizes)for(const scheme of schemes){reset({connectors:[MAIL],suggestions:[TODO],paired:true});
  const {context,page}=await open({width,height,scheme});await page.locator('#task-'+TODO.id).waitFor();
  assert.deepEqual(await card(page),{shown:true,first:true,head:'Connect your calendar',buttons:[['Connect','calendar']],close:'calendar',rows:['calendar']});
  assert.equal(await page.evaluate(()=>document.querySelector('#inbox').classList.contains('mail-first')),false,'the to-dos show under it');
  assert.ok(await page.evaluate(()=>{const row=document.querySelector('#setup-card .setup-row'),parts=[...row.children].map(e=>e.getBoundingClientRect());
   return parts.every(p=>p.top>=row.getBoundingClientRect().top&&Math.abs((p.top+p.height/2)-(parts[0].top+parts[0].height/2))<1.5)}),'one line');
  assert.equal(await xInset(page),20,'its × on the line of the other cards\'');
  await shot(page,`missing-calendar-${width}-${scheme}`);
  if(width===1280&&scheme==='light'){await page.locator('#setup-card [data-setup-go="calendar"]').click();await page.locator('#connect-add .connect-signin').waitFor();
   assert.equal((await signin(page)).primary,'Sign in with Google')}
  await context.close()}
 // Outlook's mail: Outlook's calendar.
 {reset({connectors:[OUTLOOK],suggestions:[TODO],add:'microsoft',paired:true});const {context,page}=await open();await page.locator('#task-'+TODO.id).waitFor();
  await page.locator('#setup-card [data-setup-go="calendar"]').click();await page.locator('#connect-add .connect-signin').waitFor();
  assert.equal((await signin(page)).primary,'Sign in with Microsoft');await context.close()}

 // Mail and calendar in: no first step, the usual setup to-do without a calendar row.
 {reset({connectors:[MAIL,CAL],suggestions:[TODO]});const {context,page}=await open();await page.locator('#task-'+TODO.id).waitFor();
  const c=await card(page);assert.equal(c.first,false);assert.ok(!c.rows.includes('calendar'));await context.close()}

 // Put away for good: the × keeps it on the Machine, and it stays away on the next open (any device).
 for(const [width,height] of sizes)for(const scheme of schemes){reset({connectors:[MAIL],suggestions:[TODO]});
  const {context,page}=await open({width,height,scheme});await page.locator('#task-'+TODO.id).waitFor();
  await page.locator('#setup-card .setup-main[data-setup-dismiss]').click();
  await page.waitForFunction(()=>!document.querySelector('#setup-card').classList.contains('sf-mail'));
  await posted('setup_dismiss',1);
  assert.deepEqual(dismissed(),['calendar']);
  const c=await card(page);assert.equal(c.first,false);assert.ok(!c.rows.includes('calendar'),'not a row either');
  assert.equal(await xInset(page),20,'the setup to-do\'s own × on the same line');
  await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));
  await shot(page,`put-away-${width}-${scheme}`);
  if(width===1280&&scheme==='light'){const again=await open({width,height,scheme});await again.page.locator('#task-'+TODO.id).waitFor();
   assert.equal((await card(again.page)).first,false,'still away after a reload');await again.context.close()}
  await context.close()}
 // Mail and calendar put away together: both steps kept, and Undo brings both back.
 {reset();const {context,page}=await open();
  await page.locator('#setup-card .setup-main[data-setup-dismiss]').click();
  await posted('setup_dismiss',2);
  assert.deepEqual(dismissed(),['mail','calendar']);assert.equal((await card(page)).first,false);
  await page.locator('#toast [data-setup-undo]').click();await page.waitForFunction(()=>document.querySelector('#setup-card').classList.contains('sf-mail'));
  await posted('setup_restore',2);
  assert.equal((await card(page)).head,BOTH);await context.close()}

 // Only a chat brings messages in (WhatsApp here): the mail step still shows, with its ×, and the empty state is back.
 {reset({connectors:[CHAT]});const {context,page}=await open();
  assert.deepEqual(await card(page),{shown:true,first:true,head:BOTH,buttons:MAIL_BUTTONS,close:'mail,calendar',rows:[]});
  assert.equal(await page.evaluate(()=>document.querySelector('#inbox').classList.contains('mail-first')),false,'the empty state is back');
  // put away, it gives way to the usual setup to-do
  await page.locator('#setup-card .setup-main[data-setup-dismiss]').click();await posted('setup_dismiss',2);
  const c=await card(page);assert.equal(c.first,false);assert.ok(c.shown&&c.rows.length>0,'the usual setup to-do');await context.close()}

 // A hosted Machine still missing its AI or its mail: that one step on the same card, no ×; the AI one main button to its
 // place on the setup page, mail its three buttons right here; not said again in Needs you on To-dos (Connections keeps the line), and nothing "while you wait".
 for(const [width,height] of sizes)for(const scheme of schemes)for(const [name,first_look,cs,text,action,at] of [
   ['ai',{state:'waiting',why:'model'},[MAIL,CAL],'Pick your AI to get your first to-dos.','Pick your AI','#model'],
   ['ai-failed',{state:'waiting',why:'model_check',error:'HTTP 401'},[MAIL,CAL],'Your AI didn’t answer a short test. Sign in again or use another AI.','Pick your AI','#model'],
   ['mail',{state:'waiting',why:'sources'},[],MAIL_ONLY,'Gmail',null]]){
  reset({manage:'https://app.example.test/setup',reviewsOn:false,connectors:cs,live:{runs:[],first_look}});const {context,page}=await open({width,height,scheme});
  const s=await page.evaluate(()=>{const seen=e=>!!e&&e.getClientRects().length>0,c=document.querySelector('#setup-card'),b=[...c.querySelectorAll('.primary')];
   return {head:c.querySelector('.setup-head strong').textContent,main:b.map(x=>[x.textContent,x.getAttribute('href')]),tall:b[0].getBoundingClientRect().height,x:!!c.querySelector('.setup-x'),
    needs:seen(document.querySelector('#needs-you')),empty:[...document.querySelectorAll('#suggestions .all-clear,#first-look')].some(seen),wait:[...document.querySelectorAll('[data-memory-import]')].some(seen),wide:document.documentElement.scrollWidth>innerWidth}});
  assert.deepEqual(s,{head:text,main:[[action,at&&'https://app.example.test/setup'+at]],tall:width<600?44:40,x:false,needs:false,empty:false,wait:false,wide:false},name+width);
  await shot(page,`hosted-${name}-${width}-${scheme}`);
  await page.evaluate(()=>showTab('health'));assert.ok((await page.locator('#needs-you').innerText()).includes(text),'on Connections the line stays');await context.close()}

 // Mail connected in the sign-up, and the page opens on the status the Machine made just before that (_kept): nothing about
 // connecting mail is said, neither on To-dos nor on Connections, until the current status is in. With no mail in that one either, it is said then.
 for(const [width,height] of sizes)for(const [name,cs] of [['in',[MAIL,CAL]],['none',[]]]){
  reset({manage:'https://app.example.test/setup',reviewsOn:false,connectors:cs,live:{runs:[],first_look:{state:'waiting',why:cs.length?'mail':'sources'}}});
  kept={connectors:[],setup_card:{...setup,calendar:false},review_live:{runs:[],first_look:{state:'waiting',why:'sources'}}};late=true;
  const {context,page}=await open({width,height});
  assert.equal(await page.evaluate(()=>shownCached),true,'still the copy');
  const said=()=>page.evaluate(()=>/Connect (your )?mail/.test(document.querySelector('#setup-card').textContent+document.querySelector('#needs-you').textContent+document.querySelector('#suggestions').textContent));
  assert.ok(!await page.locator('#first-look').isVisible(),'no line about reading the mail either');
  assert.equal(await said(),false,name+' said from a copy');await shot(page,`copy-${name}-${width}`);
  await page.waitForFunction(()=>!shownCached);await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
  assert.equal(await said(),!cs.length);assert.equal((await card(page)).head,cs.length?'':MAIL_ONLY);await shot(page,`after-copy-${name}-${width}`);await context.close()}

 // In a frame: nothing.
 {reset();const {context,page}=await open({url:base+'frame'});const frame=page.frames().find(f=>f!==page.mainFrame());
  await frame.waitForFunction(()=>typeof state!=='undefined'&&state?.suggestions);await frame.waitForFunction(()=>document.readyState==='complete');
  assert.equal(await frame.evaluate(()=>!document.querySelector('#setup-card')||document.querySelector('#setup-card').hidden),true);await context.close()}

 assert.deepEqual(errors,[]);
 if(shots)await writeFile(`${shots}/measurements.json`,JSON.stringify(measured,null,1));
 console.log('setup mail first dashboard ok');
}finally{await browser?.close();server.close()}
