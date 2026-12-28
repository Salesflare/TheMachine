import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {focusOn} from './nav-click.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// The command palette and the keyboard shortcuts (made-up data). ⌘K on a Mac and Ctrl+K elsewhere open and close it;
// / opens it too; fuzzy match over one action registry, plus cards and the Graph's own search (api/graph?q=, stale
// answers dropped); arrows, Enter runs, Esc puts focus back; recent commands first; no key fires while typing or
// composing; g-sequences; the ? sheet; J/K and E/S/D on a card; and send-type actions only open the review.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const id=n=>(n+'').padStart(2,'0').repeat(8);
const base0=()=>[
 {id:id(1),title:'Send Sam the signed contract',body:'Sam asked on Monday.',status:'pending',scope:'work',created_at:now,event_ids:[1]},
 {id:id(2),title:'Reply to Pat about the offsite',body:'Draft ready.',status:'prepared',scope:'work',created_at:now,event_ids:[2],
  next_actions:[{kind:'email',label:'Send reply',revision:'ab12cd34ef56',to:['pat@acme.example'],subject:'Offsite',body:'Hi Pat, Thursday works.'}]},
 {id:id(3),title:'Book the dentist',body:'',status:'pending',scope:'personal',created_at:now,event_ids:[3]},
 {id:id(4),title:'Renew the kayak permit',body:'',status:'snoozed',snoozed_until:new Date(Date.now()+3*864e5).toISOString(),scope:'personal',created_at:now,event_ids:[4]}];
let cards,actions,graphQueries,lateAnswer;
const reset=()=>{cards=base0();actions=[];graphQueries=[]};reset();
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const NODES=[{id:'email:pat@acme.example',kind:'person',name:'Pat Doe',ids:['pat@acme.example']},{id:'org:acme.example',kind:'org',name:'Acme',domain:'acme.example'},{id:'project:offsite',kind:'project',name:'Acme offsite'}];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/graph'){const q=url.searchParams.get('q');if(q==null){res.end(JSON.stringify({counts:{}}));return}graphQueries.push(q);
  // "ac" and "doe" answer late (when the test lets them)
  if(['ac','doe'].includes(q))await lateAnswer;
  res.end(JSON.stringify({found:NODES.filter(n=>n.name.toLowerCase().includes(q.toLowerCase())||(q==='ac'&&n.kind==='person'))}));return}
 // the owner's search: a message, then their own browsing (search_browsing), for "kettle"
 if(url.pathname==='/api/events'){const at=new Date(Date.now()-36e5).toISOString(),q=url.searchParams.get('q');
  if(q==='doe'&&!url.searchParams.has('words')){await lateAnswer;res.end(JSON.stringify([{id:73,kind:'gmail.message',account_id:'mail',title:'Lunch with Pat',body:'Pat Doe',occurred_at:at,metadata:{from:'Pat Doe <pat@acme.example>'}}]));return}
  res.end(JSON.stringify(q!=='kettle'?[]:[{id:71,kind:'gmail.message',account_id:'mail',title:'Your kettle order',body:'Shipped',occurred_at:at,metadata:{from:'Shop <orders@shop.example>'}},
   {id:72,kind:'browser.visit',account_id:'browser',title:'Quiet kettles compared',body:'https://shop.example/kettles',occurred_at:at,metadata:{host:'shop.example'}}]));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);if(!['card_chat','todo_ready'].includes(r.action))actions.push(r);
  if(r.action==='decide'){const c=cards.find(x=>x.id===r.args.suggestion_id);if(r.args.choice==='complete')c.status='completed';res.end(JSON.stringify({status:c.status}));return}
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,cursor:'k1',items:[]}:{}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
const open=async(width,height,platform='Linux x86_64')=>{const mobile=width<600;reset();
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels'});
 await context.addInitScript(p=>Object.defineProperty(Navigator.prototype,'platform',{get:()=>p}),platform);
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
 await page.goto(base);await page.locator('#task-'+id(1)).waitFor();return {context,page}};
const sent=name=>actions.filter(a=>a.action===name);
// Posts the page makes by itself, never for a to-do: bookkeeping (the browser's region, an error report, a seen line)
// and reads (voice input's state, loaded when Settings or a mic gets ready). They don't count as a to-do's action
// draft_seen: a prepared draft on screen for 1.5 s is told to the Machine (todos-chat-talk.js) on a timer, so a slow run posts it
const PAGE_BOOKKEEPING=new Set(['set_locale','client_error','card_report_seen','tip_done','whats_new_seen','voice_status','talk_status','draft_seen']);
const pal=page=>page.locator('#palette');
const isOpen=page=>page.evaluate(()=>!!document.querySelector('#palette')?.open);
const labels=page=>page.locator('#pal-list .pal-item .pal-label').allTextContents();
const groups=page=>page.locator('#pal-list .pal-group').allTextContents();
const tab=page=>page.evaluate(()=>[...document.querySelectorAll('main>section')].find(s=>!s.hidden)?.id);
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // Fuzzy match: start of the label first, then a word, then letters in order; nothing for letters out of order
 {const {context,page}=await open(1440,900);
  const s=await page.evaluate(()=>[palScore('set','Settings'),palScore('ings','Settings'),palScore('stg','Settings'),palScore('gts','Settings'),palScore('light','Switch to light mode'),palScore('sw li','Switch to light mode'),palScore('','x')]);
  assert.ok(s[0]>s[1]&&s[1]>s[2]&&s[2]>0,'prefix > inside > letters: '+s);assert.equal(s[3],-1);assert.ok(s[4]>=70&&s[5]>0);assert.equal(s[6],1);
  // Board and List on Projects are listed once there is a board
  assert.deepEqual(await page.evaluate(()=>{const ids=()=>actsFor(kbCtx()).map(a=>a.id).filter(x=>x.startsWith('go-projects-'));const a=ids();graphBoards=[{id:1,name:'Hiring',projects:[]}];const b=ids();graphBoards=[];return [a,b]}),[[],['go-projects-board','go-projects-list']]);
  await context.close()}
 // Linux and Windows: Ctrl+K. ⌘ does nothing there. Labels say Ctrl K.
 {const {context,page}=await open(1440,900);
  assert.equal(await page.locator('#pal-open kbd').textContent(),'Ctrl K');
  await page.evaluate(()=>{const i=document.createElement('input');i.id='t-field';i.style.cssText='position:fixed;top:0;left:300px;z-index:9';document.body.append(i)});
  await focusOn(page.locator('#t-field'));await page.keyboard.press('Meta+k');assert.ok(!(await isOpen(page)),'⌘K is not Linux’s key');
  await page.keyboard.press('Control+k');await pal(page).waitFor();assert.equal(await page.evaluate(()=>document.activeElement.id),'pal-q');
  assert.deepEqual((await groups(page)).slice(0,2),['Actions','Go to']);
  // focus stays in the palette (Tab), Esc closes and focus goes back where it was
  await page.keyboard.press('Tab');assert.equal(await page.evaluate(()=>document.activeElement.id),'pal-q');
  await page.keyboard.press('Escape');assert.ok(!(await isOpen(page)));assert.equal(await page.evaluate(()=>document.activeElement.id),'t-field');
  // Ctrl+K toggles it closed too
  await page.keyboard.press('Control+k');await pal(page).waitFor();await page.keyboard.press('Control+k');assert.ok(!(await isOpen(page)));
  // / opens it, but not in a field: there it types a /
  await page.locator('#t-field').fill('');await page.locator('#t-field').press('/');assert.ok(!(await isOpen(page)));assert.equal(await page.locator('#t-field').inputValue(),'/');
  await page.locator('#t-field').fill('');await page.locator('body').click({position:{x:700,y:5}});await page.keyboard.press('/');await pal(page).waitFor();
  // Type, arrows, Enter runs: "conn" → Connections; Esc puts focus back
  await page.keyboard.type('conn');assert.equal((await labels(page))[0],'Connections');
  await page.keyboard.press('ArrowDown');await page.keyboard.press('ArrowUp');assert.equal(await page.locator('#pal-list [aria-selected="true"] .pal-label').textContent(),'Connections');
  assert.match(await page.locator('#pal-list [aria-selected="true"] .pal-keys').textContent(),/GthenN/);
  await page.keyboard.press('Enter');assert.ok(!(await isOpen(page)));assert.equal(await tab(page),'health');
  // Recent commands come first, remembered in this browser
  await page.keyboard.press('Control+k');await pal(page).waitFor();assert.equal((await groups(page))[0],'Recent');assert.equal((await labels(page))[0],'Connections');
  assert.deepEqual(await page.evaluate(()=>JSON.parse(localStorage.getItem('palette-recent'))),['go-connections']);
  // "new" → New card; it opens the composer and nothing is saved
  await page.keyboard.type('new');assert.equal((await labels(page))[0],'New to-do');await page.keyboard.press('Enter');await page.locator('#new-card').waitFor();
  await page.keyboard.press('Escape');await page.locator('#new-card').waitFor({state:'hidden'});
  // Cards from the list, People / Organizations / Projects from the Graph's search; typing on ends the search for "ac"
  let late;lateAnswer=new Promise(r=>late=r);
  await page.keyboard.press('Control+k');await page.keyboard.type('ac');await settled(()=>graphQueries.includes('ac'),true,'"ac" is asked');
  const ended=page.waitForEvent('requestfailed',r=>new URL(r.url()).pathname==='/api/graph'&&new URL(r.url()).searchParams.get('q')==='ac');await page.keyboard.type('me');await ended;
  await page.locator('#pal-list .pal-group',{hasText:'Organizations'}).waitFor();
  late();await page.evaluate(()=>new Promise(r=>setTimeout(r)));
  // To-dos: Pat's reply goes to pat@acme.example (a to-do matches by who it goes to); no Messages heading over See all results alone
  assert.deepEqual(await groups(page),['To-dos','Organizations','Projects'],'no People from the search that ended');
  assert.match(await page.locator('#pal-list .pal-item').last().textContent(),/See all results/);
  assert.ok(graphQueries.includes('acme'));
  // An answer that takes long shows when it comes, as long as its words are still what is typed
  lateAnswer=new Promise(r=>late=r);await page.locator('#pal-q').fill('doe');await settled(()=>graphQueries.includes('doe'),true,'"doe" is asked');
  assert.ok(!(await labels(page)).some(l=>['Pat Doe','Lunch with Pat'].includes(l)),'not answered yet');late();
  await page.locator('#pal-list .pal-item',{hasText:'Pat Doe'}).first().waitFor();await page.locator('#pal-list .pal-item .pal-label',{hasText:'Lunch with Pat'}).waitFor();
  const late2=await groups(page);assert.ok(late2.includes('People')&&late2.includes('Messages'),'both late answers show: '+late2);
  // A search that fails says so
  await page.route('**/api/events?*',route=>route.abort());await page.locator('#pal-q').fill('zebra crossing');
  await page.locator('#pal-list .pal-item small',{hasText:'Couldn’t search. Try again.'}).waitFor();await page.unroute('**/api/events?*');
  await page.locator('#pal-q').fill('contract');await page.locator('#pal-list .pal-group',{hasText:'To-dos'}).waitFor();
  assert.ok((await labels(page)).includes('Send Sam the signed contract'));
  // a Later to-do is found while Later is folded, its rows not drawn yet (they are as it opens)
  assert.deepEqual(await page.evaluate(i=>[document.querySelector('#later-list').open,!!document.getElementById('task-'+i)],id(4)),[false,false]);
  // the owner's pages and searches in a group of their own, never among the messages
  await page.locator('#pal-q').fill('kettle');await page.locator('#pal-list .pal-group',{hasText:'Browser history'}).waitFor();
  await page.locator('#pal-list .pal-group',{hasText:'Messages'}).waitFor();
  assert.deepEqual((await groups(page)).filter(g=>['Browser history','Messages'].includes(g)),['Browser history','Messages']);
  assert.deepEqual((await labels(page)).filter(l=>/kettle/i.test(l)).slice(0,2),['Quiet kettles compared','Your kettle order']);
  assert.match(await page.locator('#pal-list .pal-item',{hasText:'Quiet kettles compared'}).textContent(),/shop\.example/);
  await page.locator('#pal-q').fill('kayak');await page.locator('#pal-list .pal-item',{hasText:'Renew the kayak permit'}).waitFor();
  await page.locator('#pal-q').fill('pat');await page.locator('#pal-list .pal-group',{hasText:'People'}).waitFor();
  await page.locator('#pal-list .pal-item',{hasText:'Pat Doe'}).click();assert.ok(!(await isOpen(page)));
  await page.waitForFunction(()=>location.hash==='#graph/'+encodeURIComponent('email:pat@acme.example'));assert.equal(await tab(page),'people');
  // IME: Enter while composing doesn't run
  await page.keyboard.press('Control+k');await page.keyboard.type('settings');
  await page.locator('#pal-q').evaluate(i=>i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',isComposing:true,bubbles:true})));assert.ok(await isOpen(page));
  await page.keyboard.press('Escape');
  // g-sequences; nothing fires in a field, a textarea or contenteditable, or while composing
  await page.locator('body').click({position:{x:700,y:5}});
  for(const [k,want] of [['c','calendar'],['e','events'],['b','feedback'],['n','health'],['s','inbox']]){await page.keyboard.press('g');await page.keyboard.press(k);assert.equal(await tab(page),want,'g '+k)}
  await page.keyboard.press('g');await page.keyboard.press(',');assert.equal(await tab(page),'settings');
  await page.keyboard.press('g');await page.keyboard.press('p');assert.equal(await tab(page),'people');
  await page.keyboard.press('g');await page.keyboard.press('f');assert.equal(await tab(page),'people','no Fleet: g f does nothing');
  await page.keyboard.press('g');await page.keyboard.press('s');
  await focusOn(page.locator('#t-field'));await page.keyboard.type('gc');assert.equal(await tab(page),'inbox');assert.equal(await page.locator('#t-field').inputValue(),'gc');
  await page.locator('#t-field').fill('');
  await page.evaluate(()=>{const d=document.createElement('div');d.id='ce';d.contentEditable='true';document.body.append(d)});await focusOn(page.locator('#ce'));
  for(const k of ['n','c','?','/','g','e','j','d'])await page.keyboard.press(k);
  assert.ok(!(await isOpen(page))&&!(await page.locator('#new-card').isVisible())&&!(await page.locator('#keys-sheet').count()),'nothing fired in contenteditable');
  await page.evaluate(()=>document.querySelector('#ce').remove());
  await page.evaluate(()=>document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'n',isComposing:true,bubbles:true})));assert.ok(!(await page.locator('#new-card').isVisible()),'not while composing');
  // The ? sheet: grouped, platform-aware
  await page.locator('body').click({position:{x:700,y:5}});await page.keyboard.press('?');const sheet=page.locator('#keys-sheet');await sheet.waitFor();
  assert.deepEqual(await sheet.locator('h3').allTextContents(),['General','Go to','Calendar','Lists and to-dos']);
  const st=await sheet.textContent();assert.match(st,/Search and commandsCtrlKor\//);assert.match(st,/SettingsGthen,/);assert.match(st,/New to-doN/);assert.match(st,/SnoozeS/);assert.ok(!st.includes('⌘'));
  await page.keyboard.press('Escape');await sheet.waitFor({state:'hidden'});
  // Hints: tooltips on the sidebar and the card's buttons (a quiet key after a label in a menu)
  assert.equal(await page.locator('nav [data-tab="calendar"]').getAttribute('title'),'Calendar (G then C)');
  assert.equal(await page.locator('#open-settings').getAttribute('aria-keyshortcuts'),'G Comma');
  await settled(()=>page.locator(`#task-${id(1)} .actions>[data-choice="snooze"]`).getAttribute('title'),'Snooze (S)');  // the hints come with each redraw; in sight, a tooltip
  assert.equal(await page.locator(`#task-${id(1)} .actions>[data-choice="snooze"]`).textContent(),'Snooze','the key is not part of its name');
  // J/K through the cards (and the heads of their lists); S opens the snooze picker for the picked one, E renames, D marks it done
  const order=await page.evaluate(()=>kbItems().map(a=>a.id));assert.ok(order[0].startsWith('section-'),'a list head is the first stop');
  await page.keyboard.press('j');assert.equal(await page.evaluate(()=>document.activeElement.id),order[0]);
  await page.keyboard.press('j');assert.equal(await page.evaluate(()=>document.activeElement.id),order[1]);
  await page.keyboard.press('k');assert.equal(await page.evaluate(()=>document.activeElement.id),order[0]);
  await settled(()=>page.locator('#'+order[0]).evaluate(a=>a.classList.contains('kb-on')),true);
  const jTo=async n=>{for(let i=0;i<8&&await page.evaluate(()=>document.activeElement.id)!=='task-'+id(n);i++)await page.keyboard.press('j');
   assert.equal(await page.evaluate(()=>document.activeElement.id),'task-'+id(n),'J gets to the to-do')};
  await jTo(1);await page.keyboard.press('s');await page.locator('#snooze-dialog').waitFor();await page.keyboard.press('Escape');await page.locator('#snooze-dialog').waitFor({state:'hidden'});
  assert.equal(sent('decide').length,0,'S only opens the picker');
  await focusOn(page.locator('#task-'+id(1)));await page.keyboard.press('e');await page.locator('.rename-box textarea').waitFor();await page.keyboard.press('Escape');
  // the done to-do leaves the list before J walks on: from where it was, J only goes down and never reaches the one above
  await focusOn(page.locator('#task-'+id(1)));await page.keyboard.press('d');await page.locator('#task-'+id(1)).waitFor({state:'hidden'});
  await settled(()=>sent('decide').length,1,'the card hides before its request lands');
  assert.deepEqual([sent('decide')[0].args.suggestion_id,sent('decide')[0].args.choice],[id(1),'complete']);
  // Send-type actions: no key, and from the palette only the Send dialog opens; nothing is confirmed or sent
  await page.locator('#task-'+id(2)).waitFor();await page.locator('body').click({position:{x:700,y:5}});
  await jTo(2);
  assert.deepEqual(await page.evaluate(()=>ACTIONS.filter(a=>a.review&&a.keys).map(a=>a.id)),[],'no review action has a key');
  const before=actions.length;await page.keyboard.press('Control+k');await page.keyboard.type('review');
  assert.equal((await labels(page))[0],'Review the email…');await page.keyboard.press('Enter');await page.locator('#send-dialog').waitFor();
  // (the page's own bookkeeping and reads may post meanwhile on a busy machine)
  const acted=actions.slice(before).filter(a=>!PAGE_BOOKKEEPING.has(a.action));assert.deepEqual(acted,[],'opening the review posts nothing');assert.match(await page.locator('#send-preview').textContent(),/Thursday works/);
  await page.locator('#send-dialog [aria-label="Cancel send"]').click();assert.equal(sent('confirm_action').length,0);
  // In a chat: R writes in the chat's box; J goes to the next card
  await page.locator(`#side-cards a[href="#chat=${id(3)}"]`).click();await page.locator('#chat-log').waitFor();await page.locator('body').click({position:{x:700,y:5}});
  await page.keyboard.press('r');assert.equal(await page.evaluate(()=>document.activeElement.id),'chat-input');
  await page.keyboard.type('s');assert.ok(!(await page.locator('#snooze-dialog').isVisible()),'typing s in the chat box types');
  await context.close()}
 // macOS: ⌘K; Ctrl+K is not it; labels say ⌘K
 {const {context,page}=await open(1440,900,'MacIntel');
  assert.equal(await page.locator('#pal-open kbd').textContent(),'⌘K');
  await page.locator('body').click({position:{x:700,y:5}});await page.keyboard.press('Control+k');assert.ok(!(await isOpen(page)));
  await page.keyboard.press('Meta+k');await pal(page).waitFor();await page.keyboard.press('Meta+k');assert.ok(!(await isOpen(page)));
  const why=await page.evaluate(()=>[document.querySelector('dialog[open]')?.id,document.activeElement?.tagName+'#'+document.activeElement?.id]);
  await page.keyboard.press('?');await page.locator('#keys-sheet').waitFor({timeout:3000}).catch(()=>{throw Error('no sheet: '+JSON.stringify(why))});assert.match(await page.locator('#keys-sheet').textContent(),/Search and commands⌘K/);
  await context.close()}
 // Phone (390): no Search and commands row in the menu, no card search in it either; the top bar's search icon opens
 // the palette, and everything it held stays reachable (the menu still has New card and every page)
 {const {context,page}=await open(390,844);
  await page.locator('#drawer-open').tap();await page.waitForFunction(()=>document.documentElement.dataset.drawer==='open'&&!document.querySelector('#app-side').getAnimations().length);
  assert.equal(await page.locator('#side-cmd').count(),0,'no Search and commands row');assert.ok(!(await page.locator('#app-side').innerText()).includes('Search and commands'));
  assert.ok(!(await page.locator('#side-find').isVisible()),'no card search in the menu');assert.ok(await page.locator('#side-new').isVisible(),'New card stays in the menu');
  await page.keyboard.press('Escape');await page.waitForFunction(()=>document.documentElement.dataset.drawer!=='open'&&!document.querySelector('#app-side').getAnimations().length);
  await page.locator('#find-open').tap();await pal(page).waitFor();
  assert.equal(await page.locator('#pal-q').getAttribute('placeholder'),'Search');
  const all=await labels(page);for(const l of ['New to-do','Calendar','People','Settings','Keyboard shortcuts'])assert.ok(all.includes(l),'reachable from the palette: '+l);
  const b=await pal(page).boundingBox();assert.ok(b.x>=0&&b.x+b.width<=390.5,'fits');
  // The sheet sits under the top bar, which stays in sight; with the keyboard open (a shorter window, as Android
  // Chrome makes it) it shrinks to what is left and the field stays at the top, under the bar
  const under=()=>page.evaluate(()=>{const t=document.querySelector('#topbar').getBoundingClientRect(),p=document.querySelector('#palette').getBoundingClientRect(),q=document.querySelector('#pal-q').getBoundingClientRect();
   return {bar:[t.top,t.bottom],top:p.top,bottom:p.bottom,field:q.top,h:innerHeight}});
  {const u=await under();assert.ok(u.bar[0]===0&&u.top>=u.bar[1]-1&&u.top<=u.bar[1]+2,'the sheet starts under the top bar '+JSON.stringify(u));assert.ok(u.bottom<=u.h,'and ends on the screen '+JSON.stringify(u))}
  await page.setViewportSize({width:390,height:430});await page.waitForFunction(()=>innerHeight===430&&document.querySelector('#palette').getBoundingClientRect().bottom<=430);
  {const u=await under();assert.ok(u.bar[0]===0&&u.top>=u.bar[1]-1,'the top bar stays with the keyboard open '+JSON.stringify(u));assert.ok(u.bottom<=u.h,'the sheet fits above the keyboard '+JSON.stringify(u));assert.ok(u.field>=u.bar[1]&&u.field<u.bar[1]+60,'the field right under the bar '+JSON.stringify(u))}
  await page.setViewportSize({width:390,height:844});
  await page.locator('#pal-q').fill('cal');assert.equal((await labels(page))[0],'Calendar');await page.locator('#pal-list .pal-item').first().tap();assert.equal(await tab(page),'calendar');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('palette dashboard ok');
