// What stopped by itself, where the dashboard says it: the open LinkedIn card (reads that are off, a sequence whose account is
// gone) and Settings, Notifications (a phone whose notifications stopped, with how to get them back), at 390 and 1440 in both
// themes. Made-up data only.
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(),now=new Date().toISOString(),shots=process.env.SHOTS||'',posts=[];
const off='LinkedIn connections haven’t been read since Friday at 9:10 AM. New messages still come in.';
const li={id:'li',service:'linkedin',group:'chat',card_title:'LinkedIn',card_subtitle:'Work',li_welcome:true,li_paused:1,reads_off:off,total:3120,signals_24h:14,pending:0,last_success:now,last_sync_signals:2,sync_activity:[]};
const again='It tries again Tuesday at 9:10 AM.';
const limits={invites_day:20,invites_hour:5,messages_day:50,messages_hour:10};
const sequences={sequences:[{id:1,name:'Partner outreach',area:'work',state:'paused',why:'Its LinkedIn account is no longer connected',approved:false,counts:{waiting:7,done:0,stopped:4},next_at:null},
 {id:2,name:'Event follow-up',area:'work',state:'paused',why:'LinkedIn couldn’t be reached',goes_on:again,approved:true,counts:{waiting:3,done:2,stopped:0},next_at:null}],
 limits,limit_max:limits,connections:[],presets:[]};
const detail={...sequences.sequences[1],cap:20,hourly:5,allowed:[20,5],hours:null,work_hours:{days:[1,2,3,4,5],start:'08:00',end:'17:30'},sources:[],connections:[],note_max:200,people:[],
 steps:[{key:'a1',type:'message',when:'always',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}'}]};
const on={phone:true,desktop:true,telegram:false,email:false},prefs=Object.fromEntries(['meeting','result','question','todo','digest','evening','fleet','share'].map(k=>[k,on]));
const notify=()=>({prefs,telegram:false,email:false,push_devices:1,app_devices:[{id:'a'.repeat(16),platform:'apns',label:'iPhone'}],
 gone_devices:[{id:'b'.repeat(16),platform:'fcm',label:'Pixel 9',gone_at:'2026-12-21T09:00:00Z'},{id:'c'.repeat(16),platform:'web',label:'',gone_at:'2026-12-23T09:00:00Z'}],
 device_kinds:{phone:1,desktop:0},app_push_ready:true,push_ready:true,digest_at:'08:30'});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname;res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(path==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[li],notify:notify()}));return}
 if(path==='/api/action'&&body){const {action,args}=JSON.parse(body);posts.push([action,args]);
  if(action==='linkedin_welcome_view'){res.end('{"sequences":true}');return}
  if(action==='linkedin_sequences_view'){res.end(JSON.stringify(sequences));return}
  if(action==='linkedin_sequence_get'){res.end(JSON.stringify(detail));return}
  if(action==='linkedin_sequence_state'){res.end(JSON.stringify({...detail,why:null,goes_on:null}));return}
  if(action.startsWith('notify_')){res.end(JSON.stringify(notify()));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [1440,390])for(const colorScheme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height:900},colorScheme});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/#connections');const card=page.locator('article[data-conn="li"]');
  await page.waitForFunction(()=>document.querySelector('article[data-conn="li"]'));
  await page.evaluate(()=>showHealthPane('chat'));await card.locator('.conn-row').click();
  await page.getByText('LinkedIn sequences').first().waitFor();
  assert.ok((await card.textContent()).includes(off));
  const row=page.getByText('Partner outreach');if(!await row.isVisible())await page.getByText('LinkedIn sequences').first().click();
  await page.getByText('Its LinkedIn account is no longer connected').waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  if(shots)await page.screenshot({path:`${shots}/linkedin-card-${width}-${colorScheme}.png`,fullPage:true});
  // one that goes on by itself says when; keeping it off is a link beside that, Resume the button
  await page.getByText('LinkedIn couldn’t be reached. '+again).waitFor();
  await page.locator('[data-lsq="edit"][data-id="2"]').click();const keep=page.getByRole('button',{name:'Keep it paused'});await keep.waitFor();
  assert.match(await page.locator('#lsq-form .note').textContent(),/^Paused\. LinkedIn couldn’t be reached\. It tries again Tuesday at 9:10 AM\. Keep it paused$/);
  assert.equal(await page.locator('[data-lsqf="pause"]').count(),1);
  if(shots)await page.screenshot({path:`${shots}/paused-${width}-${colorScheme}.png`});
  const resume=page.locator('[data-lsqf="resume"]');await resume.scrollIntoViewIfNeeded();if(shots)await page.screenshot({path:`${shots}/paused-end-${width}-${colorScheme}.png`});
  await keep.click();await keep.waitFor({state:'detached'});assert.ok(await resume.count());
  assert.deepEqual(posts.filter(p=>p[0]==='linkedin_sequence_state').pop()[1],{id:2,do:'pause'});
  await page.goto(base+'/#settings=notify');await page.reload();
  const gone=page.locator('#notify-more',{hasText:'Pixel 9'});await gone.waitFor();
  const text=await gone.textContent();
  assert.match(text,/Pixel 9Notifications stopped on Dec 21\. Open The Machine app on that phone and allow them again\./);
  assert.match(text,/A phone’s browserNotifications stopped on Dec 23\. Open the dashboard on that phone, then turn them on here\./);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await gone.scrollIntoViewIfNeeded();
  if(shots)await page.screenshot({path:`${shots}/phones-${width}-${colorScheme}.png`});
  await page.locator(`[data-app-remove="${'b'.repeat(16)}"]`).click();await page.getByText('Pixel 9').waitFor({state:'detached'});
  assert.deepEqual(posts.filter(p=>p[0]==='app_push_unregister').pop()[1],{id:'b'.repeat(16)});
  assert.ok(await page.getByText('iPhone',{exact:true}).count());
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('silent stops ok');
