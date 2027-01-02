import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A question answered with No, or a hint closed, above the to-dos or on one (goneNow, dashboard/shell-tabs.js): gone at the press, while
// the Machine is slow to save it and while a status from before comes in; back with the reason only when saving fails. Made-up data.
const dashboard=await dashboardPage(process.env.PAGE),now=new Date().toISOString(),day=n=>new Date(Date.now()+n*864e5).toISOString().slice(0,10),A='a1'.repeat(8),B='b2'.repeat(8);
const SETUP={closed:false,dismissed:[],phones:0,whatsapp:false,calendar:false,mail_accounts:1,add:'google',more:false,memory:true,since:now};
// [what it is, in the status, on the to-do, what it says on the page, what is pressed, the save]
const ASKS=[
 ['a recurring to-do',{recurring_offer:{key:'fact:7',title:'Pay the cleaner',rule:{unit:'month',n:1},anchor:'2026-11-05'}},{},'.repeat-offer','[data-rp-offer=no]','recurring_offer'],
 ['a routine',{routine_offer:{key:'newsletters',n:38,name:'Newsletter cleanup',what:'One to-do a day.'}},{},'.routine-offer','[data-ro-offer=no]','routine_offer'],
 ['a trip',{trips:[{id:'trip-1',name:'Lisbon',area:'personal',starts:day(2),ends:day(4),rides:[],nights:0}]},{},'.trip-line','[data-trip-x]','trip_line_hide'],
 ['try next',{try_next:{id:'watch',icon:'watch',title:'To-dos on your watch',text:'You carry one.',href:'https://example.test/'},try_next_on:true},{},'.try-row','[data-try-no]','try_answer'],
 ['take care of this',{care_hints:true,care_hint:{id:A,why:'steps'},goals:{items:[],sides:['work','personal']}},{},'.care-hint','[data-care-no]','try_answer'],
 ['a milestone',{done_milestone:{count:500}},{},'#milestone','[data-ms-close]','done_milestone_seen'],
 ['the digest',{digest_row:{kind:'morning',at:now,counts:{work:{done:2,open:1},personal:{done:0,open:1}}}},{},'.ad-entry','[data-digest-hide]','digest_row_hide'],
 ['a setup step',{setup_card:SETUP,reviews_on:true},{},'#setup-card [data-step=calendar]','[data-step=calendar] [data-setup-dismiss]','setup_dismiss'],
 ['inviting family',{},{family_invite:{name:'Sasha Lane',first:'Sasha',email:'sasha@mail.example',question:'Invite Sasha?',line:'Sort it out together.',url:'https://example.test/'}},'.family-invite','[data-family-invite=later]','family_invite'],
 ['the same to-do twice',{},{origin:'owner',merge_offer:JSON.stringify({card_id:B})},'.merge-offer','[data-merge=no]','card_merge'],
 ['still needed',{},{still_needed:{id:'sn_1',since:new Date(Date.now()-9*864e5).toISOString(),folded:false}},'.still-needed','[data-still=keep]','recap_decide'],
 ['someone did it',{},{done_elsewhere:JSON.stringify({name:'Robin',at:now})},'.done-elsewhere','[data-done-keep]','family_still_needed']];
let ask,on,fails,held,saving;const posts=[];
const status=()=>({suggestions:[A,B].map((id,i)=>({id,title:i?'Water the plants':'Reply to the venue',body:'They asked.',status:'pending',scope:'personal',created_at:now,event_ids:[i+1],...!i&&on?ask[2]:{}})),promises:[],suggestion_counts:{},
 decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[{id:'m',service:'gmail',email:'pat@example.org',display_name:'Gmail',status:'ok'}],digest_row:null,first_tips:[],fleet:{on:true,waiting:0,fleets:[]},
 locale:{locale:'en-US',language:'en',language_set:true,languages:{en:'English'}},...on?ask[1]:{}});
const gate=()=>{let open;const shut=new Promise(r=>open=r);return Object.assign(shut,{open})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname,json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(path==='/api/status'){const was=status(),wait=held;held=null;if(wait){wait.came();await wait}return json(was)}
 if(path.startsWith('/brand/')){res.statusCode=404;res.end();return}
 const call=body&&JSON.parse(body);
 if(call?.action===ask[5]&&call.args.answer!=='seen'){posts.push(call);await saving;if(fails){res.statusCode=400;return json({error:'The disk is full.'})}on=false;return json({})}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']}),errors=[],wrong=[];
try{for(const one of ASKS)for(const older of [false,true]){ask=one;on=true;fails=false;held=null;posts.length=0;saving=gate();
 const [name,,,line,button]=ask,context=await browser.newContext({viewport:{width:older?390:1440,height:900},locale:'en-US'});
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(name+': '+e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);await page.locator(line).first().waitFor();await page.waitForFunction(()=>!shownCached);
 const press=()=>page.evaluate(q=>{document.querySelector(q).click()},(line.startsWith('#setup')?'#setup-card ':line+' ')+button),there=()=>page.evaluate(q=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(!!document.querySelector(q)?.getClientRects().length)))),line);
 const gone=async when=>{if(await there())wrong.push(`${name}: still there ${when}`)};
 // a status from before the press that comes in after it, and, with a slow save, ones asked for meanwhile
 if(older){const wait=held=gate(),came=new Promise(r=>wait.came=r);await page.evaluate(()=>{window.read=refresh()});await came;await press();await gone('at the press');wait.open();await page.evaluate(()=>window.read);await gone('after an older status')}
 else{await press();await gone('at the press')}
 await page.evaluate(()=>refresh());await gone('while it is saved');
 const answered=page.waitForResponse(r=>r.url().endsWith('/api/action')&&JSON.parse(r.request().postData()).action===ask[5]);
 if(!older){saving.open();await answered;await page.evaluate(()=>refresh());await gone('once it is saved');assert.equal(posts.length,1,name)}
 else{fails=true;saving.open();await answered;await page.locator(line).first().waitFor({timeout:5000}).catch(()=>wrong.push(name+': not back after it failed'));
  await page.waitForFunction(()=>document.querySelector('#toast').textContent.includes('The disk is full.'),null,{timeout:5000}).catch(()=>wrong.push(name+': no reason why'))}
 await context.close()}
 assert.deepEqual(wrong,[]);assert.deepEqual(errors,[]);console.log('gone at the press ok');
}finally{await browser.close();server.close()}
