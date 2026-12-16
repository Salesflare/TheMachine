import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Inbox on a wide screen (inbox-split.js): the list on the left, the open conversation and its box on the right,
// no window over the page. The open row is marked; Up/Down and j/k move and open, Enter goes to the box, Escape back
// to the list, nothing taken while typing. The address names the open one: Back and a reload work. Each keeps its own
// unsent words. One nothing here can answer opens on the right too, read, with a line saying why where the box would
// be (on a phone at its screen's foot). New messages come into the list with the open one still marked and the list where it was. A message
// opened from anywhere else is still a window; a narrower screen keeps the list. A channel's head stays the channel's
// whoever wrote last, a new message in or not. Answers come from the real handlers
// (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server, so nothing is ever sent.
// INBOX_SPLIT_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder, alias_mail=True, own_channel=True))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
assert.ok(rows.every(r=>/^[0-9a-f]{12}$/.test(r.thread)),'each row names its thread');
assert.equal(new Set(rows.map(r=>r.thread)).size,rows.length);
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.INBOX_SPLIT_SHOTS;
let inbox=data.inbox,posted=[];
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[decodeURIComponent(url.search.slice(1))];
  if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);
  if(b.action==='message_info'){res.end(JSON.stringify(data.info[b.args?.event]||{}));return}  // Conversation info, as the real handler has it
  const a=b.action==='message_reply'&&!b.args?.draft&&data.reply[b.args?.event];  // the window only: nothing is sent here
  if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(a));return}
 if(req.method==='POST'){posted.push(url.pathname)}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 // the app's own robot and typefaces (machine/config.py BRAND_ASSETS): the page as the owner sees it, its text measured
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[1440,900,'light'],[1440,900,'dark'],[1024,768,'light'],[1024,768,'dark']]:[[1440,900,'light'],[1024,768,'dark']];
 for(const [width,height,scheme] of sizes){
  inbox=data.inbox;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const win=page.locator('#send-dialog'),pane=page.locator('#ib-pane'),list=page.locator('#ib-list .ib-item');
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${name.startsWith('phone')?'390x844':`${width}x${height}`}-${scheme}.png`})};
  const sel=()=>page.evaluate(()=>[...document.querySelectorAll('#ib-list .ib-item')].findIndex(x=>x.classList.contains('ib-sel')));
  const at=i=>`#conversations/${rows[i].id}`,hash=()=>page.evaluate(()=>location.hash);
  const shown=i=>page.waitForFunction(id=>{const d=document.querySelector('#ib-pane>#send-dialog');return d?.open&&!d.matches(':modal')&&document.querySelector('#send-ctx')&&location.hash==='#conversations/'+id},rows[i].id);
  const ready=async()=>{await page.waitForFunction(n=>document.querySelectorAll('#ib-list .ib-item').length===n&&document.querySelector('#conversations.ib-split'),rows.length,{timeout:8000})};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);await page.evaluate(()=>document.querySelector('#tab-inbox').click());await ready();
  // side by side, as tall as the screen, a quiet word on the right till one is picked
  const box=await page.evaluate(()=>[document.querySelector('#ib-list'),document.querySelector('#ib-pane')].map(e=>{const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom}}));
  assert.ok(box[0].r<=box[1].l&&box[1].b<=height&&box[1].b>height-60&&box[1].r-box[1].l>(width<1200?320:600),JSON.stringify(box));
  assert.equal(await pane.locator('.ib-empty').innerText(),'Pick a conversation');assert.equal(await sel(),-1);await shot('split-empty');
  // a tap opens it on the right: the conversation over its box, in the page
  const wa=rows.findIndex(r=>r.channel==='whatsapp'),mail=rows.findIndex(r=>r.channel==='email');
  await list.nth(wa).locator('.ib-row').click();await shown(wa);assert.equal(await sel(),wa);
  assert.ok(await pane.locator('.ib-empty').isHidden());await shot('split-chat');
  // each keeps its own words
  await win.locator('#send-body').fill('See you at 8');
  await list.nth(mail).locator('[data-ib-reply]').click();await shown(mail);assert.equal(await sel(),mail);
  // an email as Gmail's: its subject the title, the thread to read first, the compose under it once Reply is pressed
  await win.locator('#send-thread .reply-last').waitFor();assert.ok(await win.locator('#send-editor').isHidden(),'the thread first');
  assert.equal(await win.locator('#send-thread .mg-subject').textContent(),data.reply[rows[mail].id].subject.replace(/^(?:re|fwd?):\s*/i,''));await shot('split-email');
  await win.locator('#send-thread [data-reply]').last().click();await win.locator('.mail-more').waitFor();await shot('split-email-compose');
  await list.nth(wa).locator('.ib-row').click();await shown(wa);await page.waitForFunction(()=>document.querySelector('#send-body').value==='See you at 8');
  await win.locator('#send-body').fill('');
  // Back: the one before
  await page.goBack();await shown(mail);assert.equal(await sel(),mail);
  await win.locator('#send-thread .mg-subject').waitFor();  // the one before itself (its email thread), not only its row marked
  await page.goForward();await shown(wa);
  // keys: Down and j open the next, k the one before, a step replaced, not added; Enter the box, Escape the list
  const steps=await page.evaluate(()=>history.length);
  const k0=0;  await list.nth(k0).locator('.ib-row').focus();
  const keyed=async i=>{await shown(i);await page.waitForFunction(()=>document.activeElement.closest('.ib-item')?.classList.contains('ib-sel'))};  // the keys stay with the list
  await page.keyboard.press('ArrowDown');await keyed(k0+1);await page.keyboard.press('j');await keyed(k0+2);await page.keyboard.press('k');await keyed(k0+1);
  assert.equal(await page.evaluate(()=>history.length),steps,'a key moves the step, it adds none');
  assert.ok(await page.evaluate(()=>document.activeElement.closest('.ib-item')?.classList.contains('ib-sel')),'the open row has the focus');
  await page.keyboard.press('Enter');assert.ok(await page.evaluate(()=>!!document.activeElement.closest('#ib-pane')&&/^(send-body|send-rich-body)$/.test(document.activeElement.id)),'Enter: the box');
  await page.keyboard.type('jk');assert.equal(await sel(),k0+1,'typing moves nothing');assert.equal(await hash(),at(k0+1));
  await shot('split-keys');
  await page.keyboard.press('Escape');assert.ok(await page.evaluate(()=>document.activeElement.matches('.ib-sel .ib-row')),'Escape: the list');
  assert.ok(await win.evaluate(d=>d.open),'Escape leaves it open');
  // Search works next to an open conversation (no window over the page): a click and what is typed go there, / too
  await page.locator('#side-find').click();await page.waitForSelector('#palette[open]');await page.keyboard.type('dana');
  assert.equal(await page.locator('#pal-q').inputValue(),'dana');await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#palette').open);
  assert.ok(await win.evaluate(d=>d.open),'the conversation stays open');await page.evaluate(()=>document.activeElement.blur());
  await page.keyboard.press('/');await page.waitForSelector('#palette[open]');await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#palette').open);
  await list.nth(k0+1).locator('.ib-row').focus();
  await page.keyboard.press('ArrowUp');await shown(k0);
  // a reload opens it again
  await page.reload();await ready();await shown(k0);assert.equal(await sel(),k0);
  // opened from anywhere else, a message is a window over the page; the right keeps its own
  await page.evaluate(id=>openOriginal(String(id),'Elsewhere',true),rows[mail].id);  // as it is (one that can be answered opens in the reply window)
  await page.waitForFunction(()=>document.querySelector('#email-dialog').matches(':modal')&&!document.querySelector('#email-dialog').closest('#ib-pane'));
  await page.evaluate(()=>document.querySelector('#email-dialog').close());await shown(k0);
  // new messages: in at the top, the open one still marked, the rows in view where they were
  await page.setViewportSize({width,height:420});
  await page.waitForFunction(()=>{const l=document.querySelector('#ib-list');return l.scrollHeight>l.clientHeight+80});
  await page.evaluate(()=>{const l=document.querySelector('#ib-list');l.scrollTop=80});
  const before=await page.evaluate(()=>document.querySelector('.ib-sel').getBoundingClientRect().top);
  const fresh={...rows[0],id:99001,thread:'0123456789ab',who:'Noor Vale',what:'Is the room booked?',mine:false,at:'2026-12-08T14:59:00+00:00'};
  inbox={...data.inbox,items:[fresh,...data.inbox.items]};await page.clock.fastForward(31000);
  await page.waitForFunction(()=>document.querySelector('#ib-list .ib-item [data-ib-event="99001"]'));
  assert.equal(await sel(),k0+1,'the open one stays marked');
  assert.ok(Math.abs(await page.evaluate(()=>document.querySelector('.ib-sel').getBoundingClientRect().top)-before)<=1,'the list stays where it was');
  assert.equal(await hash(),at(k0));
  // a Slack channel whose newest message is a member's: its head the channel's (its row's name, "#", Slack channel),
  // never who wrote last, as it opens, as a new message comes in, opened again on it, after Back; a tap on the head
  // opens Conversation info, the channel's
  await page.setViewportSize({width,height});
  const ch=rows.find(r=>r.channel==='slack'&&data.reply[r.id]?.group),was=data.channel_earlier,CH=['#launch','Slack channel','#',0];
  const head=()=>win.evaluate(d=>['.reply-name','.reply-sub'].map(s=>d.querySelector('#send-title '+s)?.textContent).concat(d.querySelector('#send-title .reply-av .person-pic')?.dataset.i,d.querySelectorAll('#send-title .reply-av img').length));
  const open=id=>page.waitForFunction(id=>{const d=document.querySelector('#ib-pane>#send-dialog');return d?.open&&document.querySelector('#send-ctx')&&document.querySelector('#send-title .reply-head')&&location.hash==='#conversations/'+id},id);
  const chItem=()=>page.locator(`#ib-list .ib-item[data-ib-thread="${ch.thread}"]`);
  inbox={...data.inbox,items:data.inbox.items.map(r=>r===ch?{...r,id:was,what:'Rae: Thanks, reading them now.'}:r)};  // before its newest came in
  await page.clock.fastForward(31000);await page.waitForFunction(id=>document.querySelector(`#ib-list [data-ib-event="${id}"]`),was);
  await chItem().locator('.ib-row').click();await open(was);assert.deepEqual(await head(),CH,'a channel opened');await shot('split-channel');
  inbox=data.inbox;await page.clock.fastForward(31000);await page.waitForFunction(id=>document.querySelector(`#ib-list [data-ib-event="${id}"]`),ch.id);
  assert.ok(await chItem().evaluate(x=>x.classList.contains('ib-sel')),'the channel stays marked');assert.deepEqual(await head(),CH,'a new message came in');
  await chItem().locator('.ib-row').click();await open(ch.id);assert.deepEqual(await head(),CH,'opened again on its newest');
  await page.goBack();await open(was);assert.deepEqual(await head(),CH,'Back');
  await win.locator('#send-title .reply-head').click();await page.locator('#conv-info[open] .ci-top').waitFor();
  assert.deepEqual(await page.locator('#conv-info .ci-top').evaluate(a=>[a.querySelector('b').textContent,a.querySelector('small').textContent.split(' · ')[0],a.hasAttribute('href')]),['#launch','Slack channel',false],'the channel\'s info, no one\'s page');
  await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open);
  const alias=rows.findIndex(r=>r.what==='Support ticket update'),aliasRow=list.nth(alias).locator('.ib-row');
  assert.ok(alias>=0);
  await aliasRow.click();await shown(alias);await win.locator('#send-thread .reply-last .mg-line b').waitFor();
  await shot('split-alias');
  assert.equal(await aliasRow.locator('.ib-who').innerText(),'Support Desk');
  assert.equal(await aliasRow.locator('.ib-what').innerText(),'Support ticket update');
  assert.deepEqual(await win.locator('#send-title').evaluate(h=>[h.querySelector('.reply-name').textContent,h.querySelector('.reply-sub').textContent]),['Support Desk','Email · support@acme.example'],'named by the alias, its address under it');
  assert.equal(await win.locator('#send-thread .reply-last .mg-line b').innerText(),'Support Desk');
  // one nothing here can answer (the owner's own post in a Slack channel): on the right as well, never a window over the
  // page; read, with no box, and a line saying why where the box would be. The next tap opens the next one there.
  const ro=rows.findIndex(r=>r.channel==='slack'&&!r.reply),view=page.locator('#email-dialog'),why='Replies from here go to one person, not to a group or channel';
  assert.ok(ro>=0);assert.equal(rows[ro].why,why);
  const readOnly=()=>page.waitForFunction(id=>{const d=document.querySelector('#ib-pane>#email-dialog');return d?.open&&!d.matches(':modal')&&d.querySelector('.ib-why')&&
   d.querySelector('#email-content .convo-turn')&&location.hash==='#conversations/'+id},rows[ro].id);
  await list.nth(ro).locator('.ib-row').click();await readOnly();assert.equal(await sel(),ro);
  assert.ok(await win.evaluate(d=>!d.open),'no reply window');assert.equal(await view.locator('.ib-why').innerText(),why);
  assert.ok(await page.evaluate(()=>{const r=document.querySelector('#email-dialog .ib-why').getBoundingClientRect();return r.bottom<=innerHeight&&r.bottom>innerHeight-80}),'the line at the bottom, as the box');
  await shot('split-read-only');
  await page.setViewportSize({width:1920,height});
  const dock=page.locator('#ib-pane>.ci-dock .ci-body[aria-busy=false]');
  await dock.locator('.ci-row').first().waitFor();
  assert.ok(await view.locator('.ib-why').isVisible(),'the read-only message remains open beside its info');
  await shot('split-read-only-info');
  await page.setViewportSize({width,height});await dock.waitFor({state:'hidden'});
  await list.nth(wa).locator('.ib-row').click();await shown(wa);assert.ok(await view.evaluate(d=>!d.open&&!d.querySelector('.ib-why')),'the line goes with it');
  await page.goBack();await readOnly();
  // narrower: the list alone, a tap opens the window as before
  await page.setViewportSize({width:860,height:800});await page.waitForFunction(()=>!document.querySelector('#conversations.ib-split'));
  assert.ok(await win.evaluate(d=>!d.open&&!d.closest('#ib-pane')),'the window back in its place');
  await list.nth(wa).locator('[data-ib-reply]').click();await page.waitForFunction(()=>document.querySelector('#send-dialog').matches(':modal'));
  // a phone: the one nothing here can answer as its own screen, the line saying why at its foot
  await page.evaluate(()=>document.querySelector('#send-dialog').close());await page.setViewportSize({width:390,height:844});
  await list.nth(ro).locator('.ib-row').click();
  await page.waitForFunction(()=>{const d=document.querySelector('#email-dialog');return d.matches(':modal')&&d.querySelector('.ib-why')&&d.querySelector('#email-content .convo-turn')&&
   Math.abs(d.getBoundingClientRect().left)<1&&d.getAnimations({subtree:true}).every(a=>a.playState!=='running')});  // slid in
  assert.equal(await view.locator('.ib-why').innerText(),why);await shot('phone-read-only');
  await context.close();
 }
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a conversation changes nothing');
 console.log('inbox split dashboard ok');
}finally{await browser?.close();server.close()}
