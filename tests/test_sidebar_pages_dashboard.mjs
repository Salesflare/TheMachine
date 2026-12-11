import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The sidebar's pages (made-up data): To-dos (was Suggestions), Learning (was Feedback) with its tabs, and Messages
// (was Events) reached from search, not from a sidebar row. Old links and keys keep working: #suggestions, #feedback,
// #events, G then S, B and E. The palette's Messages group asks api/events like the results page; See all results opens
// that page with the words in its field. How it's going says what each number means, and plainly when there is too little.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const ago=d=>new Date(Date.now()-d*864e5).toISOString();
const ev=(id,title,from)=>({id,account_id:'mail',kind:'gmail.message',title,body:title,occurred_at:ago(id/10),metadata:{from}});
const EVENTS=[ev(1,'Invoice 4821 overdue','Robin Example <robin@acme.example>'),ev(2,'Invoice paid','billing@acme.example'),ev(3,'Invoice copy','Pat Doe <pat@acme.example>'),ev(4,'Invoice question','Sam Roe <sam@acme.example>'),ev(5,'Invoice again','Kim <kim@acme.example>')];
// A trend as the Machine sends it: 14 local days and 8 weeks from Monday, with decisions from `first` days ago on
// (none before it), and one empty period inside the range
const ymd=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
const trendOf=firstAgo=>{const today=new Date();today.setHours(12,0,0,0);const shift=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
 const first=shift(today,-firstAgo),mon=shift(today,-((today.getDay()+6)%7));
 const row=(start,end,i,gap)=>{const has=end>first&&i!==gap,w=has?3+i%4:0,d=has?2:0;return {start:ymd(start),worth_it:w,dismissed:d,open:0,hit_rate:w+d?Math.round(100*w/(w+d)):null,do_it:0,done_rate:null,first_time_rate:null}};
 return {first:ymd(first),daily:[...Array(14)].map((_,k)=>row(shift(today,k-13),shift(today,k-12),k,11)),weekly:[...Array(8)].map((_,k)=>row(shift(mon,7*(k-7)),shift(mon,7*(k-6)),k,6))}};
const QUALITY={cards:12,worth_it:9,dismissed:3,open:2,hit_rate:75,do_it:5,settled:4,done:4,done_rate:100,first_time:3,first_time_rate:75,sent_as_written:3,sent_edited:1,
 outcomes:{confirmed:2,owner_done:1,elsewhere:1,not_needed:0,expired:0,open:1,reopened:0},
 previous:{hit_rate:60,done_rate:80,first_time_rate:75},notes:{},by_source:{Email:{worth_it:8,dismissed:2},Slack:{worth_it:1,dismissed:1},WhatsApp:{worth_it:0,dismissed:0}},
 trend:trendOf(33)};
let data,queries;
const base0=()=>({suggestions:[{id:'aa'.repeat(8),title:'Send Sam the contract',body:'',status:'pending',scope:'work',created_at:now,event_ids:[1]}],promises:[],
 connectors:[{id:'mail',service:'gmail',display_name:'mail',email:'owner@example.org',boundary:'work',state:'{}'}],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
 review_health:{},review_runs:[],review_live:{runs:[]},inbox:true,fleet:{on:false,fleets:[]},quality:QUALITY,
 facts:[{id:9,kind:'fact',text:'Vendor newsletters never need a to-do.',created_at:now,merged:0}],learning_changes:[]});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(data));return}
 if(url.pathname==='/api/events'){const q=url.searchParams.get('q')||'';queries.push([url.searchParams.get('account'),q]);res.end(JSON.stringify(q?EVENTS.filter(e=>e.title.toLowerCase().includes(q.toLowerCase())):EVENTS));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('q')==null?{counts:{}}:{found:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
const open=async(width,height,hash='',patch={})=>{data={...base0(),...patch};queries=[];
 const mobile=width<600,context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
 await page.goto(base+hash);await page.locator('#task-'+'aa'.repeat(8)).waitFor({state:'attached'});await page.waitForTimeout(150);return {context,page}};
const shown=page=>page.evaluate(()=>[...document.querySelectorAll('main>section')].find(s=>!s.hidden)?.id);
const learnTabs=page=>page.locator('#learn-tabs [role="tab"]').allTextContents();
const learnPane=page=>page.evaluate(()=>[...document.querySelectorAll('#feedback [data-learn-pane]')].filter(p=>!p.hidden).map(p=>p.dataset.learnPane));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // The rows: To-dos first, no Messages row, Learning with its book icon; the sidebar's own list has no second "To-dos" heading
 {const {context,page}=await open(1440,900);
  assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.app-side nav [data-tab]')].filter(b=>b.offsetHeight).map(b=>b.querySelector('.nl').textContent)),['To-dos','Inbox','Calendar','Routines','Graph','Learning','Connections']);
  assert.equal(await page.title(),'The Machine · To-dos');
  assert.equal(await page.locator('#side-cards .side-label').innerText(),'All\nWork\nPersonal');
  assert.equal(await page.locator('#side-cards .side-label').getAttribute('aria-label'),'To-dos');
  // Old and new links
  for(const [hash,tab] of [['#todos','inbox'],['#messages','events'],['#learning','feedback'],['#suggestions','inbox'],['#events','events'],['#feedback','feedback']]){
   await page.evaluate(h=>{location.hash='';location.hash=h},hash);await page.waitForTimeout(80);assert.equal(await shown(page),tab,hash)}
  assert.equal(await page.locator('#page-head .page-title').textContent(),'Learning');
  // G then a letter, the old letters too; the ? sheet lists only the new ones
  for(const [keys,tab] of [['gt','inbox'],['gl','feedback'],['gs','inbox'],['gb','feedback'],['ge','events']]){
   await page.locator('body').click({position:{x:700,y:5}});for(const k of keys)await page.keyboard.press(k);await page.waitForTimeout(80);assert.equal(await shown(page),tab,keys)}
  await page.keyboard.press('?');await page.locator('#keys-sheet,dialog[open]').first().waitFor();
  const sheet=await page.locator('dialog[open]').innerText();assert.match(sheet,/To-dos/);assert.match(sheet,/Learning/);assert.doesNotMatch(sheet,/Suggestions|Feedback/);
  await page.keyboard.press('Escape');
  await context.close()}
 // The palette's Messages: two letters or more, at most four, who by name only; See all results opens the results page with the words
 {const {context,page}=await open(1440,900);
  await page.keyboard.press('ControlOrMeta+k');await page.locator('#palette').waitFor();await page.keyboard.type('i');await page.waitForTimeout(400);
  assert.ok(!(await page.locator('#pal-list .pal-group').allTextContents()).includes('Messages'),'not on one letter');
  await page.keyboard.type('nvoice');await page.locator('#pal-list .pal-item',{hasText:'Invoice 4821 overdue'}).waitFor();
  assert.deepEqual(queries.at(-1),['all','invoice']);
  const rows=await page.evaluate(()=>{const g=[...document.querySelectorAll('#pal-list .pal-group')].find(x=>x.textContent==='Messages');const out=[];for(let n=g.nextElementSibling;n&&!n.matches('.pal-group');n=n.nextElementSibling)out.push(n.querySelector('.pal-label').textContent);return out});
  assert.deepEqual(rows,['Invoice 4821 overdue','Invoice paid','Invoice copy','Invoice question','See all results for “invoice”']);
  assert.match(await page.locator('#pal-list .pal-item',{hasText:'Invoice 4821 overdue'}).innerText(),/Robin Example/);
  assert.doesNotMatch(await page.locator('#pal-list .pal-item',{hasText:'Invoice 4821 overdue'}).innerText(),/robin@acme/);
  await page.locator('#pal-list .pal-item',{hasText:'See all results'}).click();
  await page.waitForFunction(()=>!document.querySelector('#palette')?.open);assert.equal(await shown(page),'events');
  assert.equal(await page.locator('#query').inputValue(),'invoice');assert.equal(await page.locator('#page-head .page-title').textContent(),'Messages');
  await page.locator('#events-list,#events').getByText('Invoice copy').first().waitFor();
  // A message from the palette opens in the reader
  await page.keyboard.press('ControlOrMeta+k');await page.keyboard.type('invoice paid');await page.locator('#pal-list .pal-item',{hasText:'Invoice paid'}).first().waitFor();
  await page.locator('#pal-list .pal-item',{hasText:'Invoice paid'}).first().click();await page.waitForFunction(()=>!document.querySelector('#palette')?.open);
  await context.close()}
 // On a phone the top bar's search icon opens the same palette, Messages included
 {const {context,page}=await open(390,844);
  await page.locator('#find-open').click();await page.locator('#palette').waitFor();await page.keyboard.type('invoice');
  await page.locator('#pal-list .pal-item',{hasText:'See all results for “invoice”'}).waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await context.close()}
 // Learning's tabs: a tab with nothing is left out; Shared only while something waits; opens on What I've learned; the last one opened comes back
 {const {context,page}=await open(1440,900,'#learning');
  assert.deepEqual(await learnTabs(page),['What I’ve learned','How it’s going']);assert.deepEqual(await learnPane(page),['learned']);
  await page.locator('#learn-tab-going').click();assert.deepEqual(await learnPane(page),['going']);
  // How it's going: what each number means, compared with the 30 days before; the weekly bars once two weeks have decisions
  const going=await page.locator('#quality').innerText();
  assert.match(going,/Last 30 days\. Higher is better\./);
  assert.match(going,/Worth it\s+75%\s+Of 12 to-dos you decided: acted on, not dismissed\s+Up from 60% the 30 days before/);
  // Done counts only the Do it to-dos that closed; the one still on its way is named, not counted as done
  assert.match(going,/Done\s+100%\s+Of 4 to-dos closed after Do it: done\s+Up from 80% the 30 days before\s+1 still open/);
  assert.match(going,/First try\s+75%\s+Of 4 to-dos done after Do it: no correction needed\s+Same as the 30 days before/);
  assert.doesNotMatch(going,/Finished|without a nudge/);
  assert.match(going,/Sent as is\s+75%\s+Of 4 drafts sent: no edit or Change first/);
  // the chart starts at the first decided to-do: no empty weeks before it; an empty week inside is a baseline, its count only in the label
  const bars=page.locator('#quality .bars [role="listitem"]'),n=await bars.count();
  assert.match(going,/Worth it, week by week\s+Since .+\. Each bar is that week’s Worth it\./);assert.ok(n>=5&&n<8,'weeks since the first: '+n);
  assert.match(await bars.first().getAttribute('aria-label'),/^Week of .+: \d+% worth it, \d+ decided$/);
  assert.match(await bars.nth(n-2).getAttribute('aria-label'),/^Week of .+: nothing decided$/);assert.doesNotMatch((await bars.nth(n-2).innerText()).trim(),/%|\d+ decided/,'only its date');  // "9", or "Nov 2" when a month starts there
  assert.doesNotMatch(going,/Rules changed|◆/);
  // a first week that starts mid-week is labeled with the first day itself, as "Since" says
  assert.equal(await bars.first().locator('.w').innerText(),await page.evaluate(f=>new Date(f+'T12:00').toLocaleDateString(DL,{day:'numeric',month:'short'}),QUALITY.trend.first));
  assert.match(going,new RegExp('Since '+(await bars.first().locator('.w').innerText())+'\\.'));
  assert.match(going,/Worth it per source\s+Where to-dos came from, and how many you acted on of those you decided\.\s+Source\s+Acted on\s+Email\s+8 of 10 80%/);
  assert.match(going,/WhatsApp\s+None decided yet/);
  await page.reload();await page.locator('#task-'+'aa'.repeat(8)).waitFor({state:'attached'});
  await page.locator('.app-side nav [data-tab="feedback"]').click();assert.deepEqual(await learnPane(page),['going'],'the last tab opened');
  // an old stored Team tab comes back as Shared, or the first tab when Shared is empty
  await page.evaluate(()=>localStorage.setItem('learn-pane','team'));await page.reload();await page.locator('#task-'+'aa'.repeat(8)).waitFor({state:'attached'});
  await page.locator('.app-side nav [data-tab="feedback"]').click();assert.deepEqual(await learnPane(page),['learned']);
  await context.close()}
 {const {context,page}=await open(1440,900,'#learning=team',{decisions:[{id:1,created_at:now,choice:'reject',title:'Newsletter',note:'not needed'}],
   learning_changes:[{id:3,at:now,kind:'fact',text:'Prefers calls after 10:00.',before:null,why:null,undone:false}],
   team_learnings:{offer:true,vote:true,vote_mode:'ask',network:true,ask:null,votes_waiting:[{id:'c1',text:'Group meeting prep into one to-do.',example:null,vote:'up',reason:'Fits.',use_case:null}],shared:[]}});
  assert.deepEqual(await learnTabs(page),['What I’ve learned','Changes','Decisions','Shared 1','How it’s going']);assert.deepEqual(await learnPane(page),['shared'],'#learning=team is the old link');
  assert.equal(await page.locator('#learn-tab-shared').getAttribute('aria-selected'),'true');
  await page.evaluate(()=>{location.hash='#learning=decisions'});await page.waitForFunction(()=>!document.querySelector('#learn-pane-decisions').hidden);
  await page.evaluate(()=>{location.hash='#learning=shared'});await page.waitForFunction(()=>!document.querySelector('#learn-pane-shared').hidden);
  await page.evaluate(()=>{location.hash='#learning=changes'});await page.waitForFunction(()=>!document.querySelector('#learn-pane-changes').hidden);
  assert.match(await page.locator('#learn-changes').innerText(),/Prefers calls after 10:00\./);
  await context.close()}
 // The chart follows how long the Machine has had decisions: days at first, then weeks since the first, then the last 8 weeks
 for(const [firstAgo,head,bars] of [[4,/Worth it, day by day\s+Since .+\. Each bar is that day’s Worth it\./,5],[200,/Worth it, week by week\s+Last 8 weeks\. Each bar is that week’s Worth it\./,8]]){
  const {context,page}=await open(390,844,'#learning=going',{quality:{...QUALITY,trend:trendOf(firstAgo)}});
  assert.match(await page.locator('#quality').innerText(),head);assert.equal(await page.locator('#quality .bars [role="listitem"]').count(),bars);
  if(firstAgo<14)assert.match(await page.locator('#quality .bars [role="listitem"]').first().getAttribute('aria-label'),/^\w{3}, .+: \d+% worth it, \d+ decided$|^\w{3} .+: \d+% worth it, \d+ decided$/);
  // labels never wrap: each line of a label is one line high
  assert.ok(await page.evaluate(()=>[...document.querySelectorAll('#quality .bars .w')].every(w=>[...(w.children.length?w.children:[w])].every(s=>s.getClientRects().length===1))),'labels on one line');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await context.close()}
 {const {context,page}=await open(1440,900,'#learning=going',{quality:{...QUALITY,trend:trendOf(0)}});
  assert.match(await page.locator('#quality').innerText(),/The chart starts after a few more days\./);assert.equal(await page.locator('#quality .bars').count(),0);
  await context.close()}
 // Too little to show: the waiting line (tests/test_quality_wait_dashboard.mjs); What I've learned still holds its Import
 // from another AI (learning-import.js), so a new Machine has both tabs
 {const {context,page}=await open(390,844,'#learning',{quality:{cards:0,by_source:{},previous:{},trend:{daily:[],weekly:[]}},facts:[]});
  assert.deepEqual(await learnTabs(page),['What I’ve learned','How it’s going']);
  assert.ok(await page.locator('#facts [data-memory-import]').isVisible());
  await page.locator('#learn-tab-going').click();
  assert.match(await page.locator('#quality').innerText(),/Too early for numbers\.[\s\S]*0 of 3 to-dos decided/);
  await context.close()}
 // The sidebar's All / Work / Personal: the pick stands out in light and dark (a tint like the selected nav row, full ink,
 // heavier type), and every option keeps text at 4.5:1 or more on the sidebar
 {const {context,page}=await open(1440,900);
  await page.locator('#side-cards .side-label button[data-scope="work"]').click();
  await page.locator('#side-cards .side-label button[data-scope="work"][aria-pressed="true"]').waitFor();await page.mouse.move(900,880);
  for(const scheme of ['light','dark']){
   await page.emulateMedia({colorScheme:scheme});await page.waitForFunction(s=>document.documentElement.dataset.theme===s,scheme);await page.waitForTimeout(400);  // past the colors' ease
   const m=await page.evaluate(()=>{const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
    const rgba=c=>{cv.clearRect(0,0,1,1);cv.fillStyle='#000';cv.fillStyle=c;cv.fillRect(0,0,1,1);return [...cv.getImageData(0,0,1,1).data]};
    const over=(top,bot)=>{const a=top[3]/255;return [0,1,2].map(i=>Math.round(top[i]*a+bot[i]*(1-a)))};
    const lum=c=>{const [r,g,b]=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*r+.7152*g+.0722*b};
    const ratio=(a,b)=>{const [x,y]=[lum(a),lum(b)].sort((p,q)=>q-p);return (x+.05)/(y+.05)};
    const side=rgba(getComputedStyle(document.querySelector('.app-side')).backgroundColor);
    return [...document.querySelectorAll('#side-cards .side-label button')].map(b=>{const s=getComputedStyle(b),bg=over(rgba(s.backgroundColor),side);
     return {pressed:b.getAttribute('aria-pressed')==='true',text:ratio(over(rgba(s.color),bg),bg),fill:ratio(bg,side),weight:+s.fontWeight}})});
   const on=m.filter(x=>x.pressed),off=m.filter(x=>!x.pressed);
   assert.equal(on.length,1,scheme);
   assert.ok(on[0].fill>=1.2&&on[0].weight>=600,scheme+': the pick is marked '+JSON.stringify(on[0]));
   for(const x of off)assert.ok(x.fill<1.01&&x.weight<600,scheme+': the others are plain '+JSON.stringify(x));
   for(const x of m)assert.ok(x.text>=4.5,scheme+': text contrast '+JSON.stringify(x))}
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('sidebar pages dashboard ok');
}finally{await browser?.close();server.close()}
