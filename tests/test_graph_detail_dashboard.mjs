import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A person's page in the Graph keeps the dashboard's header and tabs, with a breadcrumb back; it has its own link and
// the browser's back button works. Facts about them live under Known about them, apart from what is open: each with
// Edit, Not about them and Remove, and Add for one more.
// Events come by day, each row with its source, who wrote it and the start of the text.
const dashboard=await dashboardPage();
// The page's clock is today at noon whatever the hour the test runs at, so a run of messages minutes apart a day ago
// never straddles midnight (a run just after midnight split it in two days)
const now=new Date();now.setHours(12,0,0,0);const hour=n=>new Date(now-n*6e4).toISOString(),daysAgo=d=>new Date(now-d*864e5).toISOString();
const long='Can you pick up the kids at five today? I am stuck in a meeting that runs late and the school closes at half past, so it would really help. '.repeat(3);
let known=[{id:5,text:'Ann prefers calls before 10.'},{id:6,text:'Ann is allergic to nuts.'}];
const person=()=>({id:'wa:3247000001',kind:'person',name:'Ann Example',strength:2,closeness:'close',last_at:hour(1),signals:9,ids:['+3247000001'],links:[],
 open:{cards:[{id:'0123456789abcdef',title:'Answer Ann',status:'pending',due:null}],...(known.length?{known}:{})},
 log:[{kind:'relation',at:hour(30),a_name:'Ann Example',relation:'sister of',b_name:'Bo Example',act:{unrelate:['wa:3247000001','email:bo@family.example']},
       source:{type:'event',id:39,via:'email',at:daysAgo(3),from:'Ann'}},
      {kind:'fact',at:hour(40),text:'Ann prefers calls before 10.',was:'Ann prefers calls before 9.',fact:7,source:{type:'note'}},
      {kind:'role',at:daysAgo(4),role:'neighbor',act:{edit:true},source:{type:'quote',text:'my neighbor Ann'}},
      {kind:'org',at:daysAgo(9),org:'Example School',act:{edit:true},source:{type:'event',id:60,via:'email',at:daysAgo(20),mine:true}}],
 recent:[{id:41,account_id:'chat',kind:'whatsapp.message',occurred_at:hour(1),title:'Ann Example',from:'Ann Example',from_me:false,preview:long},
         {id:40,account_id:'chat',kind:'whatsapp.message',occurred_at:hour(2),title:'Ann Example',from:'You',from_me:true,preview:'ok'},
         {id:39,account_id:'work',kind:'gmail.message',occurred_at:daysAgo(3),title:'School trip',from:'Ann Example',from_me:false,preview:'Here is the form.'},
         {id:38,account_id:'work',kind:'calendar.event',occurred_at:daysAgo(3),title:'Parents evening',preview:'School hall'},
         {id:37,account_id:'help',kind:'intercom.conversation',occurred_at:daysAgo(4),title:'Question about billing',from:'Ann Example',preview:'Hi there'},
         {id:36,account_id:'slack',kind:'slack.message',occurred_at:daysAgo(5),title:'#DM U0ANN: thanks',from:null,from_me:false,dm:true,preview:'thanks'},
         {id:35,account_id:'slack',kind:'slack.message',occurred_at:daysAgo(5),title:'#standup: done',from:'You',from_me:true,dm:false,place:'#standup',preview:'done'},
         {id:34,account_id:'work',kind:'calendar.event',occurred_at:daysAgo(-9),title:'Later dinner',preview:''},
         {id:33,account_id:'work',kind:'calendar.event',occurred_at:daysAgo(-2),title:'Lunch',preview:''},
         {id:32,account_id:'work',kind:'calendar.event',occurred_at:daysAgo(-3),title:'Call',preview:''},
         {id:31,account_id:'work',kind:'calendar.event',occurred_at:daysAgo(-4),title:'Weekend away',preview:'With Bo',all_day:true},
         {id:30,account_id:'work',kind:'calendar.event',occurred_at:daysAgo(0.5),title:'Offsite',preview:'',all_day:true},
         // A group conversation: three messages minutes apart are one row; one two hours earlier is its own.
         ...[[50,1,true,'See you at the beach'],[51,1.01,false,'Bring the umbrella'],[52,1.02,false,'And snacks']].map(([id,d,me,t])=>({id,account_id:'chat',kind:'whatsapp.message',occurred_at:daysAgo(d),title:'Family 🌴',from:me?'You':'Ann Example',from_me:me,preview:t,thread:'chat:whatsapp.message:g1'})),
         // One to one with Ann: a run of three a minute apart, and one long message on its own.
         ...[[54,2+2/1440,false,'Are you coming?'],[55,2+1/1440,false,'Dinner is at 7'],[56,2,true,'yes on my way']].map(([id,d,me,t])=>({id,account_id:'chat',kind:'whatsapp.message',occurred_at:daysAgo(d),title:'Ann Example',from:me?'You':'Ann Example',from_me:me,preview:t,thread:'chat:whatsapp.message:ann'})),
         {id:57,account_id:'chat',kind:'whatsapp.message',occurred_at:daysAgo(2.2),title:'Ann Example',from:'Ann Example',from_me:false,preview:long,thread:'chat:whatsapp.message:ann'},
         {id:53,account_id:'chat',kind:'whatsapp.message',occurred_at:daysAgo(1.1),title:'Family 🌴',from:'Ann Example',from_me:false,preview:'Morning',thread:'chat:whatsapp.message:g1'},
         ...Array.from({length:10},(_,i)=>({id:60+i,account_id:'work',kind:'gmail.message',occurred_at:daysAgo(20+i),title:'Invoice '+i,from:'Ann Example',from_me:false,preview:'Attached.'}))].sort((a,b)=>b.occurred_at.localeCompare(a.occurred_at))});
const calls=[],errors=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const node=url.searchParams.get('node');if(node&&node!=='wa:3247000001'){res.statusCode=404;res.end('{"error":"Not in the graph"}');return}
  res.end(JSON.stringify(node?person():{projects:[],people:[person()],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/originals'){const ids=(url.searchParams.get('events')||'').split(',').map(Number);calls.push({originals:ids});
  const at=id=>person().recent.find(r=>r.id===id).occurred_at;
  res.end(JSON.stringify({originals:ids.map((id,i)=>({kind:'whatsapp',chat:id<54?'Family 🌴':'Ann Example',from:[50,56].includes(id)?'You':'Ann Example',occurred_at:at(id),body:'message '+id,event_id:id,url:i===ids.length-1&&id===56?'https://wa.example/chat':null}))}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const call=JSON.parse(body);if(call.action!=='todo_ready')calls.push(call);
  if(call.action==='graph_fact_unlink'||call.action==='forget_fact')known=known.filter(f=>f.id!==(call.args.fact_id??call.args.id));
  if(call.action==='edit_fact')known=known.map(f=>f.id===call.args.id?{...f,text:call.args.text}:f);
  if(call.action==='graph_fact_add')known=[...known,{id:8,text:call.args.text}];res.end('{}');return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 const dialogs=[];page.on('dialog',async d=>{dialogs.push(d.message());await(dialogs.length===1?d.dismiss():d.accept())});
 await page.clock.install({time:now});await page.goto(base);
 await navClick(page.locator('nav [data-tab="people"]'));
 await page.locator('#people-view article[data-node="wa:3247000001"] button.node').click();
 await page.locator('.graph-crumbs [aria-current]').waitFor({state:'attached'});
 // ‹ People replaces the section's head and the breadcrumb. Graph stays current in the drawer.
 assert.ok(!await page.locator('#page-head').isVisible()&&await page.locator('.graph-crumbs [data-crumb="people"]').isVisible()&&await page.locator('nav [data-tab="people"].active').count()===1);
 assert.equal(await page.locator('#page-head .page-title').textContent(),'People');assert.equal(await page.locator('#page-head .head-new').count(),0);
 assert.equal(await page.evaluate(()=>scrollY),0);
 assert.equal(await page.locator('.graph-crumbs').innerText(),'People');
 assert.equal(await page.locator('.graph-detail h3').textContent(),'Ann Example');
 assert.equal(await page.locator('.graph-back').count(),0);
 assert.ok(!await page.locator('.people-search').isVisible());
 assert.equal(new URL(page.url()).hash,'#graph/wa%3A3247000001');
 // Open between you: the card only. The facts are under Known about Ann.
 assert.ok(!(await page.locator('.graph-open').textContent()).includes('Ann prefers'));
 assert.equal(await page.locator('.graph-known-head h2').textContent(),'Known about Ann');
 assert.equal(await page.locator('.graph-known li').count(),2);
 // Recent changes: folded under the record, three lines open, the rest under Show more; each with its date, its source
 // (a message opens it) and the page's own correction in its menu.
 assert.equal(await page.locator('.record-log .rc-fold').evaluate(d=>d.open),false);
 assert.equal((await page.locator('.rc-fold>summary').textContent()).replace(/\s+/g,' ').trim(),'Recent changes 4');
 await page.locator('.rc-fold>summary').click();
 assert.deepEqual(await page.locator('.rc-list li:not([hidden]) .rc-text').allTextContents(),['Ann Example is sister of Bo Example','Ann prefers calls before 10.','Role: Neighbor']);
 assert.equal(await page.locator('.rc-list li').nth(1).locator('.rc-was').textContent(),'Was: Ann prefers calls before 9.');
 assert.equal(await page.locator('.rc-list li').first().locator('.rc-src button').textContent(),'Email from Ann');
 assert.equal(await page.locator('.rc-list li').first().locator('[data-unrelate]').getAttribute('data-related-to'),'email:bo@family.example');
 assert.equal(await page.locator('.rc-list li').nth(1).locator('[data-fact-forget="7"]').count(),1);
 await page.locator('[data-rc-more]').click();
 assert.equal(await page.locator('.rc-list li:not([hidden])').count(),4);
 assert.equal(await page.locator('.rc-list li').nth(3).locator('.rc-src button').textContent(),'Your email');
 assert.equal(await page.locator('[data-rc-more]').count(),0);
 await page.locator('.rc-fold>summary').click();
 // Events: by day, who wrote it, a preview cut with a fade, the source's icon; tapping opens the event.
 const days=await page.locator('.ge-day').allTextContents();
 // Coming up apart, the next three soonest first, the rest behind Show all upcoming; then strictly back in time from now.
 assert.equal(days[0],'Coming up');
 assert.deepEqual(await page.locator('.ge-soon .graph-event:visible h4').allTextContents(),['Lunch','Call','Weekend away']);
 assert.match(await page.locator('.ge-soon .graph-event',{hasText:'Weekend away'}).locator('time').textContent(),/ · All day$/);
 await page.locator('[data-ge-soon]').click();
 assert.deepEqual(await page.locator('.ge-soon .graph-event:visible h4').allTextContents(),['Lunch','Call','Weekend away','Later dinner']);
 assert.equal(await page.locator('[data-ge-soon]').count(),0);
 const past=await page.locator('.graph-events time').evaluateAll(ts=>ts.map(t=>Date.parse(t.getAttribute('datetime'))));
 assert.ok(past.every((t,i)=>!i||t<=past[i-1])&&past[0]<=+now,'the timeline runs newest first, nothing to come');
 assert.equal(days[1],'Today');assert.equal(days[2],'Yesterday');
 const shownDays=days.slice(1).filter(d=>!['Today','Yesterday'].includes(d));
 assert.deepEqual(shownDays,[...new Set(shownDays)],'each day once');
 // An all-day event says so instead of 00:00.
 assert.equal(await page.locator('.graph-events .graph-event',{hasText:'Offsite'}).locator('time').textContent(),'All day');
 // One row for the run of three, the time from the first to the last, the last two lines with who said them.
 const run=page.locator('.graph-event[data-events="52,51,50"]');
 assert.equal(await page.locator('.graph-event[data-events]').count(),2);
 assert.equal(await run.locator('h4').textContent(),'Family 🌴');
 assert.match(await run.locator('.ge-meta').textContent(),/^3 messages · \d\d:\d\d to \d\d:\d\d$/);
 assert.deepEqual(await run.locator('.ge-lines li').allTextContents(),['Ann: Bring the umbrella','You: See you at the beach']);
 const alone=page.locator('.graph-event[data-event="53"]:not([data-events])');  // on its own: the same look, one message
 assert.equal(await alone.locator('h4').textContent(),'Family 🌴');assert.equal(await alone.locator('.ge-preview').textContent(),'Ann: Morning');assert.match(await alone.locator('.ge-meta').textContent(),/^\d\d:\d\d$/);
 // With the page's own person the app is the title: the page already says who. Then how many, when, and the last lines.
 const ann=page.locator('.graph-event[data-events="54,55,56"]');
 assert.equal(await ann.locator('h4').textContent(),'WhatsApp');assert.match(await ann.locator('.ge-meta').textContent(),/^3 messages · \d\d:\d\d to \d\d:\d\d$/);
 assert.deepEqual(await ann.locator('.ge-lines li').allTextContents(),['Ann: Dinner is at 7','You: yes on my way']);
 assert.equal(await ann.getAttribute('aria-label'),'WhatsApp with Ann, 3 messages');
 const annLong=page.locator('.graph-event[data-event="57"]');
 assert.equal(await annLong.locator('h4').textContent(),'WhatsApp');assert.equal(await annLong.locator('.ge-preview.fade').count(),1);
 // The count is rows; past fifteen the rest waits behind Show more.
 assert.equal(await page.locator('.graph-timeline .section-head .count').textContent(),'22');
 assert.equal(await page.locator('.graph-events .graph-event:visible').count(),15);
 await page.locator('[data-ge-more]').click();
 assert.equal(await page.locator('.graph-events .graph-event:visible').count(),22);assert.equal(await page.locator('[data-ge-more]').count(),0);
 // Tapping the run opens the conversation, in order.
 // A group's transcript: the date once, each sender's run their name and time once, yours on the right.
 await run.click();
 await page.locator('#email-dialog .convo-say').nth(2).waitFor();
 assert.deepEqual(calls.pop(),{originals:[52,51,50]});
 assert.equal(await page.locator('#email-title').textContent(),'Family 🌴');
 assert.equal(await page.locator('#email-dialog .convo-day').count(),1);
 // Ann's two messages a quarter hour apart are one run under her name; the later one has its own light time
 assert.equal(await page.locator('#email-dialog .convo-turn').count(),2);
 assert.match(await page.locator('#email-dialog .convo-turn').first().locator('.convo-meta').textContent(),/^Ann Example · \d\d:\d\d$/);
 assert.match(await page.locator('#email-dialog .convo-turn').first().locator('.convo-at').textContent(),/^\d\d:\d\d$/);
 assert.match(await page.locator('#email-dialog .convo-turn.me .convo-meta').textContent(),/^\d\d:\d\d$/);
 assert.equal(await page.locator('#email-dialog .convo-source').count(),0);
 await page.keyboard.press('Escape');
 // One to one: messages a minute apart from the same sender are one turn, no names; the source link at the end.
 await ann.click();
 // its own messages, not the group's still sliding out (a phone's window goes back out to the right, events-pushed.js)
 await page.locator('#email-dialog .convo-say',{hasText:'message 56'}).waitFor();
 assert.deepEqual(calls.pop(),{originals:[54,55,56]});
 assert.equal(await page.locator('#email-title').textContent(),'WhatsApp with Ann');
 assert.equal(await page.locator('#email-dialog .convo-turn').count(),2);
 assert.deepEqual(await page.locator('#email-dialog .convo-turn').first().locator('.convo-say').allTextContents(),['message 54','message 55']);
 assert.match(await page.locator('#email-dialog .convo-turn').first().locator('.convo-meta').textContent(),/^\d\d:\d\d$/);
 assert.equal(await page.locator('#email-dialog .convo-source').getAttribute('href'),'https://wa.example/chat');
 assert.equal(await page.locator('#email-dialog .convo-source').textContent(),'Open in WhatsApp ↗');
 await page.keyboard.press('Escape');
 assert.ok((await page.locator('.graph-event h4').allTextContents()).includes('#standup'));  // a channel by its name, a direct message by who wrote it
 assert.equal(await page.locator('.graph-event[data-event="36"] h4').textContent(),'Ann Example');
 assert.equal(await page.locator('.graph-event[data-event="35"] .ge-preview').textContent(),'You: done');
 const first=page.locator('.graph-event[data-event="41"]');
 assert.equal(await first.locator('h4').textContent(),'Ann Example');
 assert.equal(await page.locator('.graph-event[data-event="40"] h4').textContent(),'You');
 assert.ok(await first.locator('.ge-preview.fade').count()===1&&await page.locator('.graph-event[data-event="40"] .ge-preview.fade').count()===0);
 assert.equal(await page.locator('.graph-event[data-event="39"] h4').textContent(),'School trip');
 assert.ok((await page.locator('.graph-event[data-event="39"] .ge-preview').textContent()).startsWith('Ann Example: '));
 assert.equal(await page.locator('.graph-event[aria-label^="Calendar"]').count(),6);
 assert.equal(await page.locator('.graph-event[aria-label^="Intercom"] .icon .via-ico.via-intercom').count(),1);  // its one-color mark
 const sizes=await page.evaluate(()=>({page:document.documentElement.scrollWidth,viewport:innerWidth}));
 assert.ok(sizes.page<=sizes.viewport,'overflow at 390');
 const posted=async n=>{for(let i=0;i<100&&calls.length<n;i++)await page.waitForTimeout(20)};
 // Edit in place: the menu's Edit opens the fact's text, Save keeps the owner's words.
 await page.locator('.graph-known li').first().locator('summary').click();
 assert.deepEqual(await page.locator('.graph-known li').first().locator('[role=menuitem]').allTextContents(),['Edit','Not about AnnKeeps it as a general fact','RemoveDeletes it everywhere']);
 await page.locator('[data-known-edit="5"]').click();
 const box=page.locator('.graph-known .known-form textarea');await box.waitFor();
 assert.equal(await box.inputValue(),'Ann prefers calls before 10.');
 await box.fill('Ann prefers calls before 11.');await page.locator('.graph-known .known-form .primary').click();
 await page.locator('.graph-known li',{hasText:'before 11'}).waitFor();
 assert.deepEqual(calls.at(-1),{action:'edit_fact',args:{id:5,text:'Ann prefers calls before 11.'}});
 // Add keeps one more in the owner's words, tied to Ann; Escape closes it without saving.
 await page.locator('[data-known-add]').click();
 const add=page.locator('.graph-known-head+.known-form textarea');await add.waitFor();
 assert.equal(await add.getAttribute('placeholder'),'What you know about Ann');
 await add.press('Escape');await add.waitFor({state:'detached'});
 // A slow answer: Add, and Edit's own menu, show at once that the press was heard
 {let go,wait=new Promise(r=>go=r);await page.route(/\/api\/graph\?/,async route=>{await wait;await route.fallback()});
  await page.locator('[data-known-add]').click();await page.locator('[data-known-add][aria-busy="true"]').waitFor({timeout:5000});go();await add.waitFor();
  assert.equal(await page.locator('[data-known-add][aria-busy]').count(),0,'the answer is in');await add.press('Escape');await add.waitFor({state:'detached'});
  wait=new Promise(r=>go=r);const row=page.locator('.graph-known li').first();await row.locator('summary').click();await row.locator('[data-known-edit]').click();
  await row.locator('summary[aria-busy="true"]').waitFor({timeout:5000});go();await box.waitFor();await box.press('Escape');await box.waitFor({state:'detached'})}
 await page.locator('[data-known-add]').click();await add.waitFor();
 // Edit on a fact while Add is open and empty: that form opens instead
 await page.locator('.graph-known li').first().locator('summary').click();await page.locator('.graph-known li [data-known-edit]').first().click();
 await page.locator('.graph-known .known-form textarea').waitFor({timeout:5000});await page.locator('.graph-known .known-form textarea').press('Escape');
 await page.locator('[data-known-add]').click();await add.waitFor();
 await add.fill('Ann runs the school board.');await page.locator('.graph-known-head+.known-form .primary').click();
 await page.locator('.graph-known li',{hasText:'school board'}).waitFor();
 assert.deepEqual(calls.at(-1),{action:'graph_fact_add',args:{node_id:'wa:3247000001',text:'Ann runs the school board.'}});
 assert.equal(await page.locator('.graph-known-head .count').textContent(),'3');
 // Not about Ann takes only this link away.
 const n=calls.length;
 await page.locator('.graph-known li').first().locator('summary').click();
 await page.locator('[data-fact-unlink="5"]').click();
 await posted(n+1);
 assert.deepEqual(calls[n],{action:'graph_fact_unlink',args:{fact_id:5,node_id:'wa:3247000001'}});
 await page.locator('.graph-known li').first().filter({hasText:'allergic'}).waitFor();
 // Remove asks first, plainly, and says it goes for good; cancel keeps it.
 await page.locator('.graph-known li',{hasText:'allergic'}).locator('summary').click();
 await page.locator('[data-fact-forget="6"]').click();
 assert.match(dialogs[0],/Remove this everywhere\?/);assert.match(dialogs[0],/deleted for good/);assert.match(dialogs[0],/Not about Ann/);
 assert.equal(calls.length,n+1);
 await page.locator('[data-fact-forget="6"]').click();
 await posted(n+2);
 assert.deepEqual(calls[n+1],{action:'forget_fact',args:{id:6}});
 await page.waitForFunction(()=>document.querySelectorAll('.graph-known li').length===1);
 // ‹ People goes back to the list it came from, as the back gesture does, past the closed message windows: no step added.
 const steps=await page.evaluate(()=>history.length);
 await page.locator('.graph-crumbs [data-crumb="people"]').click();
 await page.locator('[data-graph-panel="people"]:not([hidden])').waitFor();
 assert.ok(await page.locator('.people-search').isVisible());
 assert.equal(new URL(page.url()).hash,'#graph=people');assert.equal(await page.evaluate(()=>history.length),steps,'no step added');
 assert.equal(await page.evaluate(()=>history.state?.graphFrom),undefined,'the list\'s own entry');
 // Another tab drops the link; a deep link opens the page straight away, with the tabs.
 await navClick(page.locator('nav [data-tab="feedback"]'));
 assert.equal(new URL(page.url()).hash,'');
 const fresh=await context.newPage();fresh.on('pageerror',e=>errors.push(e.message));
 await fresh.goto(base+'#graph/wa%3A3247000001');
 await fresh.locator('.graph-crumbs [aria-current]').waitFor({state:'attached'});
 assert.ok(await fresh.locator('nav [data-tab="people"].active').count()===1&&await fresh.locator('.graph-crumbs [data-crumb="people"]').isVisible(),'a link to a person opens under People, as its breadcrumb says');
 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({days,dialogs:dialogs.length,actions:calls.length,page_errors:errors}));
}finally{if(browser)await browser.close();await new Promise(r=>server.close(r))}
