import assert from 'node:assert/strict';
import {quiet,settled,trackRequests} from './page-calls.mjs';
import {spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {chromium} from './browser.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

// A Slack thread in the dashboard, on the real App with a stand-in Slack (tests/slack_thread_page.py, made-up messages):
// its replies hang under the message they answer, and the box says where an answer goes, which is where Slack is asked
// to post it. SLACK_THREAD_SHOTS=dir saves screenshots at 390 and 1440, light and dark.
const catalog=await readCatalog('en'),label=(key,...args)=>catalogText(catalog,key,...args),shots=process.env.SLACK_THREAD_SHOTS;
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const sizes=shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'dark'],[1440,900,'light']];
try{for(const [width,height,scheme] of sizes){
 const app=spawn(process.env.PYTHON||'python3',['tests/slack_thread_page.py'],{cwd:fileURLToPath(new URL('../',import.meta.url)),stdio:['pipe','pipe','inherit']});
 try{
  const info=JSON.parse(await new Promise((ok,no)=>{let s='';app.stdout.on('data',d=>{s+=d;if(s.includes('\n'))ok(s)});app.on('exit',()=>no(Error('the page did not start')))}));
  const at='http://127.0.0.1:'+info.port,phone=width<900,errors=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,hasTouch:phone,isMobile:phone,deviceScaleFactor:shots?3:1,locale:'en-US',timezoneId:'UTC'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage();trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  await page.clock.install({time:Date.parse('2026-12-10T10:00:00Z')});
  const win=page.locator('#send-dialog'),text=win.locator('#send-body'),go=win.locator('.reply-go'),line=win.locator('.sl-thread'),thread=win.locator('.convo-thread');
  const posts=async()=>(await fetch(at+'/posts')).json(),stamp=async id=>(await (await fetch(`${at}/api/originals?event=${id}`)).json()).originals[0].slack_ts;
  const shot=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`,animations:'disabled'})}};
  const close=async()=>{if(await win.evaluate(d=>d.open))await win.evaluate(d=>d.close());await win.waitFor({state:'hidden'})};
  const todo=async name=>{await close();await page.evaluate(id=>{openEmail(id)},info.todos[name]);await win.locator('.convo-say').first().waitFor();await win.locator('.reply-name').waitFor()};
  const place=async(inThread,who)=>{assert.equal(await line.isVisible(),inThread);assert.equal(await text.getAttribute('placeholder'),inThread?label('Reply in thread'):label('Message {}',who));
   if(inThread)assert.equal(await line.locator('span').innerText(),label('Replying in thread to {}',who))};
  const back=who=>win.getByRole('button',{name:label('Back to {}',who),exact:true}).click();
  const answer=async id=>{await quiet(page);const b=win.locator(`.sl-reply[data-sl-thread="${id}"]`),say=b.locator('..');if(phone){await say.tap();await win.getByRole('menuitem',{name:label('Reply in thread')}).tap()}else{await say.hover();await b.click()}};
  // the bubble with these words, once it is in view (the thread is drawn again as a send goes on)
  const shown=async words=>(await page.waitForFunction(words=>{const l=[...document.querySelectorAll('#send-ctx .convo-say')].filter(e=>e.innerText.startsWith(words)),r=l[0]?.getBoundingClientRect(),c=document.querySelector('#send-ctx').getBoundingClientRect();
   return l.length===1&&r.top>=c.top-1&&r.bottom<=c.bottom+1&&{hangs:!!l[0].closest('.convo-thread')}},words,{timeout:5000,polling:100}).catch(()=>{throw Error(words+' is in view, once')})).jsonValue();
  // Send, and what Slack was asked to post
  const send=async words=>{const n=(await posts()).length;await text.fill(words);await go.click();
   await settled(async()=>(await posts()).length,n+1,words);const all=await posts();assert.equal(all[n].text,words);
   return {...all[n],...await shown(words)}};

  await page.goto(at);await page.locator('#task-'+info.todos.dm).waitFor();
  const parent=await stamp(info.ids.parent),root=await stamp(info.ids.root);

  // A direct message: the reply hangs under the owner's own message of the day before
  await todo('dm');await shot('dm');
  assert.equal(await thread.count(),1);assert.equal(await thread.locator('.convo-say').count(),1);
  assert.equal(await thread.locator('.convo-at').first().innerText(),'1 reply in thread · Today');
  assert.equal(await thread.evaluate(e=>e.previousElementSibling.matches('.convo-turn.me')&&e.previousElementSibling.lastElementChild.textContent.startsWith('Could you check')),true,'under its first message');
  assert.equal(await thread.locator('.convo-main').count(),1,'This to-do stays marked');
  assert.equal(await win.locator('.convo-day').count(),1,'no line of its own that looks like a day');
  assert.ok(await win.evaluate(w=>{const [a,b]=['.convo>.convo-turn:not(.me) .convo-say','.convo-thread .convo-say'].map(q=>w.querySelector(q).getBoundingClientRect().left);return b-a>=20&&b-a<=36}),'slightly indented');
  await place(true,'Casey Bloom');
  // older messages come above it, and it stays one thread
  const before=await win.locator('.convo-say').count();await win.locator('#send-ctx').evaluate(e=>{e.scrollTop=0});
  await page.waitForFunction(n=>document.querySelectorAll('#send-ctx .convo-say').length>n,before);assert.equal(await thread.count(),1);
  // × and Reply in thread take along what is typed
  await text.fill('The layout follows today');await back('Casey Bloom');await place(false,'Casey Bloom');
  assert.equal(await text.inputValue(),'The layout follows today');await shot('dm-back');
  await answer(info.ids.answer);await place(true,'Casey Bloom');assert.equal(await text.inputValue(),'The layout follows today');
  let sent=await send('The layout follows today');assert.deepEqual([sent.thread_ts,sent.hangs],[parent,true]);await shot('dm-sent');
  assert.match(await thread.locator('.convo-at').first().innerText(),/^2 replies in thread/);
  await back('Casey Bloom');
  sent=await send('One more thing');assert.deepEqual([sent.thread_ts,sent.hangs],[undefined,false]);

  // Several in a row stay in the conversation, also after a new message came in
  await todo('plain');await place(false,'Casey Bloom');
  for(const words of ['Noon is fine','At the usual place'])assert.equal((await send(words)).thread_ts,undefined);
  await fetch(at+'/say',{method:'POST',body:JSON.stringify({channel:'D0CASEY001',ts:'1796990000.000001',text:'See you there'})});
  assert.equal((await send('I will book a table')).thread_ts,undefined);
  // A send under way keeps the place it had
  await answer(info.ids.plain);await place(true,'Casey Bloom');
  let free;const held=new Promise(r=>free=r),n=(await posts()).length;
  await page.route('**/api/action',async r=>{if(r.request().postDataJSON().action==='confirm_action')await held;await r.continue()});
  await text.fill('Bring the plan too');await go.click();await win.locator('.convo-thread [data-pending-at]').waitFor();
  await back('Casey Bloom');await place(false,'Casey Bloom');assert.ok(await win.locator('.convo-thread [data-pending-at]').count(),'it waits in its thread');free();
  await settled(async()=>(await posts()).length,n+1,'it is sent once it may go');
  assert.equal((await posts())[n].thread_ts,await stamp(info.ids.plain));await page.unroute('**/api/action');

  // A channel: a thread's replies together, with what the channel said later after them
  await todo('root');await shot('channel');
  assert.deepEqual(await win.locator('.convo').evaluate(c=>[...c.children].map(e=>e.className)),['convo-day','convo-turn','convo-turn','convo-thread','convo-turn','convo-turn','convo-source read-original via-slack']);
  assert.equal(await thread.locator('.convo-at').first().innerText(),'3 replies in thread');await place(true,'Casey Bloom');
  await todo('channel');await shot('channel-reply');await place(true,'Casey Bloom');
  sent=await send('Sam has the slides');assert.deepEqual([sent.channel,sent.thread_ts,sent.hangs],['C0PROJECT1',root,true]);
  // a place with a draft of its own keeps it, and so does the one left
  await text.fill('For the thread');await back('#project-room');await text.fill('For the room');
  await answer(info.ids.r1);assert.equal(await text.inputValue(),'For the room','nothing was typed there: it comes along');
  await back('#project-room');await place(false,'#project-room');
  sent=await send('The slides are shared');assert.deepEqual([sent.channel,sent.thread_ts,sent.hangs],['C0PROJECT1',undefined,false]);

  // A group DM, and a thread whose first message isn't here
  await todo('group');await shot('group');await place(true,'Casey Bloom');sent=await send('Booked');assert.deepEqual([sent.channel,sent.hangs],['G0PROJECT1',true]);assert.ok(sent.thread_ts);
  await todo('lost');await shot('lost');assert.equal(await thread.locator('.convo-at').first().innerText(),'In thread');await place(true,'Casey Bloom');

  // A channel's other threads: how many replies each has, opened in their place, what is typed kept
  const group=ts=>win.locator(`[data-slack-thread="${ts}"]`),open=ts=>win.locator(`[data-slack-open="${ts}"]`),press=b=>phone?b.tap():b.click();
  const said=async g=>(await g.locator('.convo-say').allInnerTexts()).map(x=>x.split('\n')[0]);
  const [print,van,samples]=await Promise.all(['print','van','samples'].map(n=>stamp(info.ids[n])));
  await todo('desk');await shot('desk');
  assert.match(await open(print).innerText(),/^3 replies · Last reply 09:31$/);assert.match(await open(van).innerText(),/^2 replies · Last reply 09:29$/);
  assert.equal(await win.locator('.convo-say',{hasText:'All three banners are ready'}).count(),1,'also sent to the channel: once');
  assert.match(await win.locator('.convo-both').innerText(),/^Replied to a thread: Casey Bloom Are the banners printed\?$/);
  assert.match(await win.locator('.convo-old').innerText(),/Did the samples arrive at the warehouse\? The list is in the samples sheet\..*Dec 2/s);
  await text.fill('Half a sentence');await press(open(print));await group(print).locator('.convo-say').nth(1).waitFor();
  assert.deepEqual(await said(group(print)),['Two are, one is still at the printer.','I can pick it up on the way.']);
  assert.equal(await win.locator('.convo-say',{hasText:'All three banners are ready'}).count(),1,'still once');
  assert.equal(await page.evaluate(ts=>document.activeElement?.closest('[data-slack-thread]')?.dataset.slackThread===ts,print),true,'the keyboard goes on from the thread it opened');
  await press(open(van));await group(van).locator('.convo-say').nth(1).waitFor();assert.deepEqual(await said(group(van)),['I can, from ten.','Then I load at half past nine.']);
  await press(open(samples).last());  // a wide screen also has the message itself in view by now
  await group(samples).locator('.convo-say').nth(3).waitFor();
  assert.match(await group(samples).innerText(),/6 replies in thread/);assert.match(await group(samples).innerText(),/Show more|Open in Slack/,'two of the six are not here');
  assert.equal(await text.inputValue(),'Half a sentence');await shot('desk-open');
  // an answer in an opened thread goes there, and hangs there
  await answer(info.ids.van2);await place(true,'Sam Rowe');sent=await send('I bring the straps');assert.deepEqual([sent.channel,sent.thread_ts,sent.hangs],['C0DESK0001',van,true]);
  assert.match(await group(van).innerText(),/3 replies in thread/);
  // a reply that comes in meanwhile in another thread shows there
  await fetch(at+'/say',{method:'POST',body:JSON.stringify({channel:'C0DESK0001',ts:'1796997000.000001',text:'The printer called',thread:print})});
  await page.clock.runFor(60000);await win.locator(`[data-slack-thread="${print}"]`,{hasText:'4 replies'}).waitFor();
  // and it can be read here, though the thread was opened before it came
  await press(group(print).locator('[data-slack-open]'));await group(print).locator('.convo-say',{hasText:'The printer called'}).waitFor();

  // Opened on a thread's reply: what the channel said since is a press away
  await todo('samples');await shot('thread');await place(true,'Casey Bloom');const later=win.locator('[data-slack-later]');
  await win.locator('.convo-say',{hasText:'I bring the straps'}).waitFor({state:'detached'});  // sent in another thread, not shown here without it
  assert.match(await later.innerText(),/^\d+ newer messages in the conversation/);await press(later);await win.locator('.convo-say',{hasText:'Parking is behind hall 2.'}).waitFor();await shot('thread-later');
  await todo('both');await shot('both');assert.equal(await win.locator('.convo-say',{hasText:'All three banners are ready'}).count(),1);

  // Slack's own ways, and a thread longer than a page
  await todo('odd');await shot('odd');
  assert.match(await win.locator('.convo').innerText(),/This message was deleted[\s\S]*2 replies[\s\S]*Robin Vale[\s\S]*stand-front\.png[\s\S]*Stand forms[\s\S]*A huddle started/);
  assert.doesNotMatch(await win.locator('.convo').innerText(),/\[file\]|USLACKBOT|B0FORMS01/);
  // none of a thread's replies came in: no button that opens nothing, the way to Slack instead
  const unread=group(await stamp(info.ids.unread));assert.match(await unread.innerText(),/^4 replies · Last reply 09:42 · Open in Slack ↗$/);
  assert.equal(await unread.locator('button').count(),0);assert.match(await unread.locator('a').getAttribute('href'),/^https:/);
  await todo('long');await shot('long');assert.match(await thread.first().innerText(),/130 replies in thread/);
  await press(thread.first().locator('[data-slack-open]'));await page.waitForFunction(()=>document.querySelectorAll('#send-ctx .convo-thread .convo-say').length>=100);

  // The same from the Inbox: an answer to a thread reply goes in its thread
  await close();await page.goto(at+'/#conversations');await page.locator('#ib-list .ib-row').first().waitFor();
  await page.locator(`[data-ib-event="${info.ids.lost}"]`).click();await win.locator('.reply-name').waitFor();await place(true,'Casey Bloom');await shot('inbox');
  sent=await send('The new sizes are in');assert.deepEqual([sent.channel,sent.hangs],['C0PRIVATE1',true]);assert.ok(sent.thread_ts);

  // A window that keeps to its end: a thread opened further up stays where it was pressed
  await close();await page.goto(at+'/');await page.goto(at+'/#conversations');await page.locator('#ib-list .ib-row',{hasText:'#stand-build'}).click();await win.locator('.reply-name').waitFor();
  const floor=await stamp(info.ids.own),top=()=>group(floor).evaluate(e=>e.getBoundingClientRect().top);await open(floor).waitFor();await quiet(page);
  const was=await top();await press(open(floor));await group(floor).locator('.convo-say').nth(1).waitFor();await quiet(page);
  assert.ok(Math.abs(await top()-was)<=2,`the thread moved from ${was} to ${await top()}`);

  // An old thread answered again: its Inbox row says so, and opens on the thread
  await close();await page.goto(at+'/');await page.goto(at+'/#conversations');
  await fetch(at+'/say',{method:'POST',body:JSON.stringify({channel:'C0DESK0001',ts:Math.floor(Date.now()/1000)+60+'.000001',text:'Thank you for signing',thread:samples})});
  await page.reload();const row=page.locator('#ib-list .ib-row',{hasText:'Thank you for signing'});await row.waitFor();assert.match(await row.innerText(),/Casey: In thread · Thank you/);await shot('inbox-row');
  await press(row);await win.locator('.convo-say',{hasText:'Thank you for signing'}).waitFor();assert.match(await group(samples).innerText(),/7 replies in thread/);
  assert.equal(await win.locator('.convo-say',{hasText:'Did the samples arrive'}).count(),1);await place(true,'Casey Bloom');await shot('inbox-thread');

  // The owner's own message in a channel opens in the viewer, its thread the same
  await close();await page.goto(at+'/');await page.locator('#task-'+info.todos.dm).waitFor();await page.evaluate(id=>{openEvent(id,'')},info.ids.r2);
  const viewer=page.locator('#email-content');await viewer.locator('.convo-thread .convo-main').waitFor();await shot('viewer');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);await context.close();

  // The parts load late, in any order (tests/test_lazy_names.mjs): the Inbox opened first, a to-do first, and a send
  // that finishes after its window closed and before the parts it uses are in
  for(const first of ['inbox','todo','send']){
   const slow=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'UTC'}),p=await slow.newPage(),bad=[];p.on('pageerror',e=>bad.push(e.message));p.on('console',m=>m.type()==='error'&&/is not defined|before initialization/.test(m.text())&&bad.push(m.text()));
   await slow.route('**/*',async r=>{const u=new URL(r.request().url());if(u.hostname!=='127.0.0.1')return r.abort();if(r.request().resourceType()==='script')await new Promise(r=>setTimeout(r,Math.random()*400));await r.continue()});
   const box=p.locator('#send-dialog'),n=(await posts()).length;
   if(first==='todo'){await p.goto(at);await p.locator('#task-'+info.todos.dm).waitFor();await p.evaluate(id=>{openEmail(id)},info.todos.dm)}
   else{await p.goto(at+'/#conversations');await p.locator('#ib-list .ib-row',{hasText:'#stand-build'}).click()}
   await box.locator('.reply-name').waitFor();await box.locator('#send-body').fill('Sent early: '+first);await box.locator('.reply-go').click();
   if(first==='send')await box.evaluate(d=>d.close());
   await settled(async()=>(await posts()).length,n+1,first);assert.equal((await posts()).at(-1).text,'Sent early: '+first);
   if(first!=='send')await box.locator('.convo-say',{hasText:'Sent early'}).waitFor();
   assert.deepEqual(bad,[],first);await slow.close()}
 }finally{app.stdin.end();app.kill()}
}}finally{await browser.close()}
console.log('slack thread dashboard ok');
