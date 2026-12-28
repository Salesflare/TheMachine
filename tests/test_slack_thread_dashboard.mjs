import assert from 'node:assert/strict';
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
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.clock.install({time:Date.parse('2026-12-10T10:00:00Z')});
  const win=page.locator('#send-dialog'),text=win.locator('#send-body'),go=win.locator('.reply-go'),line=win.locator('.sl-thread'),thread=win.locator('.convo-thread');
  const posts=async()=>(await fetch(at+'/posts')).json(),stamp=async id=>(await (await fetch(`${at}/api/originals?event=${id}`)).json()).originals[0].slack_ts;
  const shot=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`,animations:'disabled'})}};
  const close=async()=>{if(await win.evaluate(d=>d.open))await win.evaluate(d=>d.close());await win.waitFor({state:'hidden'})};
  const todo=async name=>{await close();await page.evaluate(id=>{openEmail(id)},info.todos[name]);await win.locator('.convo-say').first().waitFor();await win.locator('.reply-name').waitFor()};
  const place=async(inThread,who)=>{assert.equal(await line.isVisible(),inThread);assert.equal(await text.getAttribute('placeholder'),inThread?label('Reply in thread'):label('Message {}',who));
   if(inThread)assert.equal(await line.locator('span').innerText(),label('Replying in thread to {}',who))};
  const back=who=>win.getByRole('button',{name:label('Back to {}',who),exact:true}).click();
  const answer=async id=>{const b=win.locator(`.sl-reply[data-sl-thread="${id}"]`),say=b.locator('..');if(phone){await say.tap();await win.getByRole('menuitem',{name:label('Reply in thread')}).tap()}else{await say.hover();await b.click()}};
  // the bubble with these words, once it is in view (the thread is drawn again as a send goes on)
  const shown=async words=>(await page.waitForFunction(words=>{const l=[...document.querySelectorAll('#send-ctx .convo-say')].filter(e=>e.innerText.startsWith(words)),r=l[0]?.getBoundingClientRect(),c=document.querySelector('#send-ctx').getBoundingClientRect();
   return l.length===1&&r.top>=c.top-1&&r.bottom<=c.bottom+1&&{hangs:!!l[0].closest('.convo-thread')}},words,{timeout:5000,polling:100}).catch(()=>{throw Error(words+' is in view, once')})).jsonValue();
  // Send, and what Slack was asked to post
  const send=async words=>{const n=(await posts()).length;await text.fill(words);await go.click();
   for(let i=0;(await posts()).length===n&&i<80;i++)await page.waitForTimeout(50);
   const all=await posts();assert.equal(all.length,n+1,words);assert.equal(all[n].text,words);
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
  for(let i=0;(await posts()).length===n&&i<80;i++)await page.waitForTimeout(50);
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

  // The same from the Inbox: an answer to a thread reply goes in its thread
  await close();await page.goto(at+'/#conversations');await page.locator('#ib-list .ib-row').first().waitFor();
  await page.locator(`[data-ib-event="${info.ids.lost}"]`).click();await win.locator('.reply-name').waitFor();await place(true,'Casey Bloom');await shot('inbox');
  sent=await send('The new sizes are in');assert.deepEqual([sent.channel,sent.hangs],['C0PRIVATE1',true]);assert.ok(sent.thread_ts);

  // The owner's own message in a channel opens in the viewer, its thread the same
  await close();await page.goto(at+'/');await page.locator('#task-'+info.todos.dm).waitFor();await page.evaluate(id=>{openEvent(id,'')},info.ids.r2);
  const viewer=page.locator('#email-content');await viewer.locator('.convo-thread .convo-main').waitFor();await shot('viewer');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);await context.close();
 }finally{app.stdin.end();app.kill()}
}}finally{await browser.close()}
console.log('slack thread dashboard ok');
