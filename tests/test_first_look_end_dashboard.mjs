import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// The first look's ending (state.first_look_done): the header never says "All clear" while it still looks; once it is
// done with nothing for the owner, the list says what it read in counts with one or two next steps (not the sleepy
// "Nothing to report"); with to-dos, one line above them says what it read and found. Made-up fixtures, nothing sent.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const card={id:'ab'.repeat(8),title:'Reply to Robin about the garden plan',body:'Robin asked for the dates.',status:'pending',scope:'personal',created_at:now,event_ids:[1]};
let run={run_id:'r1',status:'running',started_at:now,preview:1,auto:1,window_hours:168,planned:8,done_count:0,claimed_count:8,account_ids:['work'],steps:[]};
let done=null,cards=[],model=null,learned={};
const live=()=>({runs:run?[run]:[],queue:null,first_look:null});
const state=()=>({suggestions:cards,promises:[],connectors:[{id:'work',display_name:'Work mail',service:'outlook'},{id:'work-cal',display_name:'Work calendar',service:'outlook_calendar'}],
 suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:run?{}:{last_completed:now},review_runs:[],reviews_on:true,greeting:{name:'Robin'},
 review_live:live(),first_look_done:done,...learned,...(model?{model_status:model}:{})});
const errors=[],asked=[],plain=s=>s.replace(/\u00a0/g,' ');  // a count keeps its word on the same line (a non-breaking space)
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c).on('end',()=>{try{const r=JSON.parse(body);if(r.action==='search_ask')asked.push(r.args)}catch{}res.end(JSON.stringify({sources:[]}))});return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);
 await page.locator('#suggestions .first-look-empty').waitFor();
 // While it looks: the hello, never "All clear" in the header
 assert.equal(await page.locator('#page-head .page-title').innerText(),'Hi Robin');
 assert.ok(!/All clear/.test(await page.locator('#page-head').innerText()),await page.locator('#page-head').innerText());
 // Done, nothing for the owner: what it read, in counts, and the next steps that fit (one mailbox; Talk can't run here)
 run=null;done={at:now,days:7,kinds:{email:8},read:{newsletters:5,notifications:3},todos:0,acted:false,next:['inbox']};
 await page.evaluate(async()=>{await refresh()});
 const end=page.locator('#suggestions .first-look-end');
 await end.waitFor();
 assert.equal(plain(await end.locator('.fl-read').innerText()),'Read 8 emails from the past week: 5 newsletters and 3 notifications.');
 assert.ok((await end.innerText()).includes('New mail gets a look as it comes in.'));
 assert.deepEqual(await end.locator('[data-fl-next]').allInnerTexts(),['Add another inbox','Give me a to-do']);
 // Nothing learned yet (the profile and voice study come after the first look): no link to an empty page
 assert.equal(await end.locator('a.fl-learned').count(),0);
 // Once something is: one link to Learning, What I've learned
 learned={voices:[{channel:'Email',text:'Hi + first name',updated_at:now}]};
 await page.evaluate(async()=>{await refresh()});
 await end.locator('a.fl-learned').waitFor();
 assert.equal(await end.locator('a.fl-learned').getAttribute('href'),'#learning=learned');
 assert.equal(await end.locator('a.fl-learned').innerText(),'See what I’ve learned');
 assert.equal(await page.locator('#suggestions img.sleepy').count(),0);
 assert.ok(!/Nothing to report|Back to my nap|All quiet/.test(await page.locator('#suggestions').innerText()));
 // Add another inbox leads to Connections, + Add
 await end.locator('[data-fl-next="inbox"]').click();
 await page.waitForFunction(()=>!document.querySelector('#health').hidden);
 // No groups from the reviewer: the counts by kind alone; a calendar missing comes first
 done={...done,kinds:{email:8,meeting:2},read:{},next:['calendar','inbox']};
 await page.evaluate(async()=>{document.querySelector('nav button[data-tab="inbox"]').click();await refresh()});
 await page.waitForFunction(()=>/meetings/.test(document.querySelector('#suggestions .fl-read')?.textContent||''));
 assert.equal(plain(await end.locator('.fl-read').innerText()),'Read 8 emails and 2 meetings from the past week.');
 assert.deepEqual(await end.locator('[data-fl-next]').allInnerTexts(),['Connect your calendar','Add another inbox']);
 // Days later without a to-do ever: all that was read since, and that the month before was looked through
 done={...done,since:'2026-12-25T10:00:00Z',month:true,kinds:{email:212},read:{}};
 await page.evaluate(async()=>{await refresh()});
 await page.waitForFunction(()=>/212/.test(document.querySelector('#suggestions .fl-read')?.textContent||''));
 assert.equal(plain(await end.locator('.fl-read').innerText()),'Read 212 emails since December 18. Nothing needs you so far.');
 assert.ok((await end.innerText()).includes('I also looked through the past month for open questions, bills and bookings.'));
 if(process.env.SHOTS)for(const theme of ['light','dark'])for(const width of [390,1440]){await page.setViewportSize({width,height:844});await page.emulateMedia({colorScheme:theme});
  await quiet(page);await page.screenshot({path:`${process.env.SHOTS}/empty-${width}-${theme}.png`})}
 await page.setViewportSize({width:390,height:844});
 done={...done,since:undefined,month:undefined,kinds:{email:8,meeting:2}};
 // A service that mails the owner often and isn't connected (first_look_connect) comes first, as a concrete offer
 done={...done,connect:[{service:'slack',label:'Slack'}],next:['calendar']};
 await page.evaluate(async()=>{await refresh()});
 await page.waitForFunction(()=>/Slack/.test(document.querySelector('#suggestions .fl-next')?.textContent||''));
 assert.deepEqual(await end.locator('.fl-next button').allInnerTexts(),['Connect Slack','Connect your calendar']);
 assert.equal(await end.locator('[data-connect-open="slack"]').count(),1);
 // Nothing to connect, with a model: one question to ask instead of an empty "Give me a to-do"; it fills Search's ask
 done={...done,connect:[],next:[]};model={ok:true};
 await page.evaluate(async()=>{await refresh()});
 await page.waitForFunction(()=>/Ask what changed/.test(document.querySelector('#suggestions .fl-next')?.textContent||''));
 assert.deepEqual(await end.locator('.fl-next button').allInnerTexts(),['Ask what changed this week']);
 await end.locator('[data-fl-next="ask"]').click();
 await page.waitForFunction(()=>document.querySelector('#palette')?.open);
 assert.equal(await page.locator('#pal-q').inputValue(),'what changed this week?');
 await page.keyboard.press('Escape');model=null;
 // Someone the mail just read is from: what they said leads, one offer beside it, the next meeting under them; per view
 const at=new Date();at.setDate(at.getDate()+1);at.setHours(10,0,0,0);
 const lena={id:'email:lena@example.org',name:'Lena',from:'2026-12-21',to:'2026-12-27',week:'last'};
 done={...done,connect:[],next:['inbox'],ask:{all:{person:lena,meeting:{title:'Garden plan',at:at.toISOString()}},work:{},personal:{person:{...lena,name:'Mo',week:'this'}}}};model={ok:true};
 await page.evaluate(async()=>{await refresh()});
 await page.waitForFunction(()=>/Lena/.test(document.querySelector('#suggestions .fl-next')?.textContent||''));
 assert.deepEqual(await end.locator('.fl-next button').allInnerTexts(),['Ask what Lena said last week','Add another inbox']);
 assert.match(await end.locator('.fl-meeting').innerText(),/^Next meeting: Garden plan · Tomorrow 10:00/);
 if(process.env.SHOTS)for(const theme of ['light','dark'])for(const width of [390,1440]){await page.setViewportSize({width,height:844});await page.emulateMedia({colorScheme:theme});
  await quiet(page);await page.screenshot({path:`${process.env.SHOTS}/ask-${width}-${theme}.png`})}
 await page.setViewportSize({width:390,height:844});
 asked.length=0;await end.locator('[data-fl-next="person"]').click();
 await page.waitForFunction(()=>document.querySelector('#palette')?.open);
 assert.equal(await page.locator('#pal-q').inputValue(),'what did Lena say last week?');
 for(let i=0;i<60&&!asked.length;i++)await page.waitForTimeout(50);
 assert.deepEqual(asked[0]?.plan,{person:lena.id,from:lena.from,to:lena.to,said_by:'person'},'asked at once, with its person and days');
 await page.keyboard.press('Escape');
 // The Work view has no one to ask about: today's offers; the Personal view has its own person
 const views=await page.evaluate(()=>['work','personal'].map(v=>{const was=scopeFilter;scopeFilter=v;const r=[flNext(state.first_look_done).map(x=>x.label),String(flMeeting(state.first_look_done))];scopeFilter=was;return r}));
 assert.deepEqual(views,[[['Add another inbox','Ask what changed this week'],''],[['Ask what Mo said this week','Add another inbox'],'']]);
 // The setup to-do keeps to its line until the first to-do
 assert.deepEqual(await page.evaluate(()=>{const s={since:new Date().toISOString()},was=state.first_look_done,r=[setupQuiet(s)];state.first_look_done={...was,todos:1};r.push(setupQuiet(s));state.first_look_done=was;return r}),[true,false]);
 model=null;done={...done,ask:undefined};
 // Done with to-dos: one line above them, gone once the owner acted on one
 cards=[card];done={...done,todos:1,next:[]};
 await page.evaluate(async()=>{await refresh()});
 const note=page.locator('#suggestions .first-look-note');
 await note.waitFor();
 assert.equal(plain(await note.innerText()),'Read 8 emails and 2 meetings from the past week and found 1 to-do. See what I’ve learned');
 assert.equal(await note.locator('a.fl-learned').getAttribute('href'),'#learning=learned');
 assert.equal(await end.count(),0);
 done={...done,todos:3};await page.evaluate(async()=>{await refresh()});
 assert.equal(plain(await note.innerText()),'Read 8 emails and 2 meetings from the past week and found 3 to-dos. See what I’ve learned');
 done={...done,acted:true};await page.evaluate(async()=>{await refresh()});
 assert.equal(await note.count(),0);
 // Past its day: the usual All clear again
 cards=[];done=null;await page.evaluate(async()=>{await refresh()});
 await page.locator('#suggestions img.sleepy').waitFor();
 assert.equal(await page.locator('#page-head .page-sub').count(),0,'the sections carry the counts');
 assert.ok((await page.locator('#suggestions .all-clear .poke-line').innerText()).length>0,'the robot says all clear');
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
