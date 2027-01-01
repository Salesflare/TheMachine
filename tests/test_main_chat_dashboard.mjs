import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Chat (main_chat, dashboard/main-chat.js): the menu's row, the empty chat, a message and its answer, a to-do's card with its own button, Undo, Delete, Stop, and
// one robot whose row keeps its height. The server here stands in for the Machine. Made-up data.
const raw=await dashboardPage(process.env.PAGE),ID='d0d0d0d0d0d0d0d0',SCOPE='a1'.repeat(16);
const action={kind:'email',label:'Send email',to:['dana@example.com'],to_name:'Dana Reed',cc:['lee@example.com'],from:'pat@acme.example',account_id:'work',subject:'Offsite',body:'Hi Dana,\n\nThursday <b>works</b>.',revision:'abcdef012345'};
let held=null,reads=0,on,lines,thinking,working,refuse,calls,n;
const reset=()=>{on=true;lines=[];thinking=false;working=null;refuse=false;calls=[];n=0};reset();
const add=x=>lines.push({id:++n,ident:'line-'+n,at:new Date().toISOString(),via:'app',text:'',...x});
const card=()=>({id:ID,title:'Reply to Dana about the offsite',body:'She asks for a day.',status:'prepared',preparation_status:'ok',scope:'work',created_at:new Date(Date.now()-6e4).toISOString(),event_ids:[1],next_action:action,next_actions:[action]});
const view=args=>{const out={lines,older:false,todos:{[ID]:{title:card().title,status:'prepared'}},thinking,working},mark=JSON.stringify(out).length+'-'+n+JSON.stringify(thinking)+!!working+lines.filter(l=>l.undone).length;return args.mark===mark?{same:true,mark}:{...out,mark}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){reads++;if(held)await held;res.end(JSON.stringify({...(on?{main_chat:true}:{}),robot_at_work:true,first_name:'Pat',suggestions:[card()],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}'),a=r.args||{};if(r.action.startsWith('main_chat'))calls.push([r.action,a]);
  if(r.action==='main_chat_view'){res.end(JSON.stringify(view(a)));return}
  if(r.action==='main_chat_say'){if(refuse){res.statusCode=400;res.end(JSON.stringify({error:'Not now.'}));return}add({ident:a.id,who:'owner',text:a.text});thinking=true;res.end('{"ok":true}');return}
  if(r.action==='main_chat_undo'){lines.find(l=>l.id===a.id).undone=true;delete lines.find(l=>l.id===a.id).undo}
  if(r.action==='main_chat_remove')lines=lines.filter(l=>l.id!==a.id);
  if(r.action==='main_chat_clear')lines=[];
  if(r.action==='main_chat_stop')working=null;
  res.end('{"ok":true}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],did=name=>calls.filter(c=>c[0]===name).map(c=>c[1]);
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const width of [1440,390]){reset();const phone=width<600;
 const context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block'});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const press=q=>phone?page.tap(q):page.click(q),open=async(hash='')=>{await page.goto('about:blank');await page.goto(base+hash);await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole)};
 on=false;await open();assert.equal(await page.evaluate(()=>document.querySelector('#side-mchat')?.hidden!==false),true,'off: no row in the menu');
 on=true;await open();await page.waitForSelector('#side-mchat:not([hidden])',{state:'attached'});if(phone)await press('#drawer-open');await press('#side-mchat');
 await page.waitForSelector('.mc-hello');
 assert.match(await page.textContent('.mc-hello'),/Hi Pat, what are we tackling\?/);assert.equal(await page.locator('#mc-picks button').count(),3);
 if(phone)await page.waitForFunction(()=>document.querySelector('#topbar').contains(document.elementFromPoint(innerWidth/2,26)));  // the menu has slid away
 if(phone)assert.deepEqual(await page.evaluate(()=>{const b=document.querySelector('#topbar'),r=b.getBoundingClientRect(),l=document.querySelector('#mc-log').getBoundingClientRect();return [r.top,r.width===innerWidth,l.top>=r.bottom-1,b.contains(document.elementFromPoint(innerWidth/2,26))]}),[0,true,true,true],'the usual top bar, and the thread starts under it');
 assert.equal(await page.getAttribute('#side-mchat','aria-current'),'page');assert.equal(await page.evaluate(()=>location.hash),'#chat');
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth)<=0,true,'nothing is wider than the screen');
 assert.equal(await page.locator('[data-mc-clear]').count(),0,'nothing to delete yet');
 // A message shows at once; its answer replaces the working row, which keeps its height
 await page.fill('#mc-input','what is <i>next</i>?');await press('[data-mc-send]');
 assert.equal((await page.textContent('#mc-log .chat-msg.you .say')).trim(),'what is <i>next</i>?');assert.equal(await page.inputValue('#mc-input'),'');
 await page.waitForSelector('.mc-robot .prep-main');const high=()=>page.evaluate(()=>document.querySelector('.mc-robot').getBoundingClientRect().height),busy=await high();
 add({who:'machine',text:'Dana. She waits for a day.',cards:[ID]});thinking=false;
 await page.waitForSelector('#mc-log .chat-result.current .chat-draft');assert.equal(did('main_chat_say').length,1);assert.equal(await page.locator('#mc-log .chat-msg.you').count(),1,'the message is there once');
 assert.equal(await high(),busy,'the robot’s row has one height');assert.equal(await page.locator('.mc-robot').count(),1);
 // What it does while it answers: its step with his pose, as text, and the seconds once it takes longer. One robot all along, also when a line comes above him
 await page.evaluate(()=>{window.robot=document.querySelector('.mc-robot');robot.dataset.same=1});const step=()=>page.evaluate(()=>{const p=document.querySelector('.mc-robot .prep-main');return p&&[p.querySelector('li').textContent,p.querySelector('li').dataset.look,p.querySelector('.note').textContent]});
 const told=(title,look,ago)=>{thinking={title,look,at:new Date(Date.now()-ago).toISOString()};return page.evaluate(()=>mcPoll())};
 await told('Checking your to-dos','read',1e3);assert.deepEqual(await step(),['Checking your to-dos','read','']);const listed=await page.evaluate(()=>shownAt);
 await told('Looking up <b>Mila</b>','read',65e3);assert.match((await step()).join('|'),/^Looking up <b>Mila<\/b>\|read\|1:0\d$/);assert.equal(await page.evaluate(()=>shownAt),listed,'a step doesn’t read the whole list again');
 assert.equal(await high(),busy,'as high with its seconds');add({who:'machine',text:'One more.'});await told('Going through the results','think',2e3);assert.deepEqual(await step(),['Going through the results','think','']);
 assert.equal(await page.evaluate(()=>document.querySelector('.mc-robot')===robot&&robot===document.querySelector('#mc-log').lastElementChild),true);
 // The first words of the answer stand above him, as text, and the whole one takes their place
 const last=()=>page.evaluate(()=>[...document.querySelectorAll('#mc-log .chat-msg.machine')].at(-1).textContent),shown=await page.locator('#mc-log .chat-msg.machine').count();
 thinking={title:'Checking',look:'read',at:new Date().toISOString(),words:'Kim <b>said</b> March.'};await page.evaluate(()=>mcPoll());assert.equal((await last()).trim(),'Kim <b>said</b> March.');assert.equal(await page.locator('#mc-log .chat-msg.machine').count(),shown+1);
 thinking={title:'Checking',look:'read',at:thinking.at};await page.evaluate(()=>mcPoll());assert.equal(await page.locator('#mc-log .chat-msg.machine').count(),shown);
 lines.pop();n--;thinking=false;await page.evaluate(()=>mcPoll());assert.equal(await step(),null);assert.equal(await page.isVisible('.mc-robot img'),true);
 // Everything that goes out is on the card, as text; it is the draft Talk's rule counts as seen
 const draft=await page.textContent('#mc-log .chat-draft');for(const part of ['Dana Reed','lee@example.com','Offsite','<b>works</b>'])assert.ok(draft.includes(part),part);
 assert.equal(await page.evaluate(()=>draftSeenBoxes().some(b=>b[0].closest('#main-chat')&&b[1]===document.querySelector('#main-chat [data-about]').dataset.about&&b[2]==='abcdef012345')),true,'a draft here can count as seen');
 // A whole status read that takes long never holds the answer back; the list follows
 {let go;held=new Promise(r=>go=r);thinking=true;await page.evaluate(()=>mcPoll());add({who:'machine',text:'While the list is still read.'});thinking=false;const asked=reads;
  await page.evaluate(()=>mcPoll());assert.ok((await page.textContent('#mc-log')).includes('While the list is still read.'));
  for(let n=0;n<100&&reads===asked;n++)await new Promise(r=>setTimeout(r,20));assert.ok(reads>asked,'the list is read after it');go();held=null;lines.pop();n--;await page.evaluate(()=>mcPoll())}
 // It comes up again: the full card is only at the last one
 add({who:'owner',text:'snooze the call'});add({who:'event',text:'“Reply to Dana about the offsite” snoozed until Fri',todo:ID,undo:true});add({who:'machine',text:'Done.',cards:[ID]});thinking=true;await page.evaluate(()=>mcPoll());thinking=false;
 await page.waitForFunction(()=>document.querySelectorAll('#mc-log .chat-result').length===2);assert.equal(await page.locator('#mc-log .chat-result.current').count(),1);
 assert.equal(await page.textContent('.chat-event a'),'Reply to Dana about the offsite','only the name is a link');
 await press('[data-mc-undo]');await page.waitForFunction(()=>document.querySelector('.chat-event').textContent.includes('Undone'));assert.deepEqual(did('main_chat_undo'),[{id:3+1}]);
 // Said in Telegram: a small mark on what the owner wrote there, and on nothing else
 add({who:'owner',via:'telegram',text:'and Lee?'});add({who:'machine',via:'telegram',text:'Not yet.'});await page.evaluate(()=>mcPoll());await page.waitForSelector('.mc-via');
 assert.deepEqual(await page.$$eval('.mc-via',x=>x.map(e=>[e.textContent,e.closest('.chat-msg').querySelector('.say').textContent.trim()])),[['Telegram','and Lee?']]);lines.splice(-2);await page.evaluate(()=>mcPoll());await page.waitForFunction(()=>!document.querySelector('.mc-via'));
 if(process.env.SHOT)await page.screenshot({path:process.env.SHOT+width+'.png'});
 // Its button opens the to-do's own send window, and nothing went out by itself
 await press('#mc-log .chat-card-send .primary');await page.waitForSelector('#send-dialog[open]');await page.keyboard.press('Escape');
 // One line, then everything
 const first=await page.locator('#mc-log .chat-msg.you').first();await(phone?first.tap():first.click());await page.waitForSelector('.rx-menu');await page.evaluate(()=>mcPoll());assert.equal(await page.locator('.rx-menu').count(),1,'still there when the chat is read again');
 await press('.rx-menu [data-rx-delete]');await page.waitForFunction(()=>document.querySelectorAll('#mc-log .chat-msg.you').length===1);
 // A link to this dashboard opens here, not in the browser beside the phone app; any other opens in a tab of its own
 const at=page.url().replace(/[#?].*/,'');add({who:'machine',text:`[Offsite](${at}#card=${ID}) and [all](${at}), [out](https://example.com/x)`});await page.evaluate(()=>mcPoll());await page.waitForSelector('#mc-log a[href="#todos"]');
 assert.equal(await page.locator('#mc-log a[href="#card='+ID+'"]:not([target])').count(),1);assert.equal(await page.locator('#mc-log a[href="https://example.com/x"][target=_blank]').count(),1);
 await press('#mc-log a[href="#todos"]');await page.waitForSelector('#main-chat',{state:'hidden'});await open('#chat');await page.waitForSelector('#mc-log .chat-msg');lines.pop();await page.evaluate(()=>mcPoll());
 // At work on a to-do: its step, and Stop in place of Send until something is typed
 working={todo:ID,title:'Reading Dana’s email',look:'read'};await page.evaluate(()=>mcPoll());await page.waitForFunction(()=>document.querySelector('.mc-robot').textContent.includes('Reading'));
 assert.equal(await page.isVisible('[data-mc-stop]'),true);await page.fill('#mc-input','x');assert.equal(await page.isVisible('[data-mc-send]'),true);await page.fill('#mc-input','');
 await press('[data-mc-stop]');await page.waitForFunction(()=>!document.querySelector('.mc-robot .prep-main'));
 // Refused: the words are back in the box
 refuse=true;await page.fill('#mc-input','one more');await press('[data-mc-send]');await page.waitForFunction(()=>document.querySelector('#mc-input').value==='one more');refuse=false;
 assert.equal(await page.locator('#mc-log .chat-msg.you').count(),1);await page.fill('#mc-input','');
 // Another view and back again; then the whole chat goes
 if(phone)await press('#drawer-open');await press('nav [data-tab="calendar"]');assert.equal(await page.isVisible('#main-chat'),false);assert.equal(await page.evaluate(()=>document.body.classList.contains('m-chat')),false);
 // A voice conversation goes on meanwhile: its bar is at the foot of this page, not in Chat's own box, which is out of sight
 await page.evaluate(async()=>{await lazyPart('talk');talk=talkFresh({main:true,state:'live'});talkPaint()});assert.equal(await page.isVisible('#talk-dock [data-talk-end]'),true);await page.evaluate(()=>talkEnd());
 await open('#chat');await page.waitForSelector('#mc-log .chat-msg');page.once('dialog',d=>d.accept());await press('[data-mc-clear]');await page.waitForSelector('.mc-hello');
 await context.close()}
 assert.deepEqual(errors,[]);console.log('ok main chat')}finally{await browser.close();server.close()}
