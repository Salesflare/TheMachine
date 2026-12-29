import './noon.mjs';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// The morning digest as a story (machine/app/morning_story.py), opened in To-dos: Work's and Personal's story over the digest's list, what
// they name as links, each copied by itself, the filter's area alone when one is on; Listen with a voice of the device only, none for a
// voice elsewhere; its switch in Settings, Notifications, only where the Machine sends it.
const dashboard=await dashboardPage(),en=await readFile(new URL('../i18n/en.json',import.meta.url),'utf8');
const now=new Date().toISOString();
const card=(id,scope,title)=>({id:id.repeat(16),status:'pending',title,body:'A useful suggestion.',created_at:now,scope,result_files:[],original_urls:[]});
const WORK=[['Yesterday you ',['sent the order form','card='+'b'.repeat(16)],', “at last”.'],['Later there is ',['the demo at 14:00 <b>','meeting/7'],'.']],HOME=[['You still have to ',['answer the school','promise/3'],'.']];
const SENT={kind:'morning',title:'Morning Alex',text:'• Reply to the supplier\n• Answer the school',at:now,blocks:[['li','Reply to the supplier'],['li','Answer the school']],
 sections:[{area:'work',story:WORK,blocks:[['li','Reply to the supplier']],copy:'WORK COPY'},{area:'personal',story:HOME,blocks:[['li','Answer the school']],copy:'PERSONAL COPY'}]};
let scope=null,sent=SENT,story=true;
const prefs=()=>({prefs:Object.fromEntries(['todo','result','reminder','digest','evening'].map(k=>[k,{phone:true,desktop:true,telegram:false,email:false}])),story,telegram:false,email:false,push_devices:0,app_devices:[],gone_devices:[],device_kinds:{phone:0,desktop:0},push_ready:true,digest_at:'08:30'});
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/i18n/en.json'){res.end(en);return}
 if(url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c);req.on('end',()=>{const {action,args}=JSON.parse(body);
  if(action==='digest_sent')return res.end(JSON.stringify(sent));
  if(action==='notify_set'){story=args.on;return res.end(JSON.stringify(prefs()))}
  res.end('{}')});return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card('a','work','Reply to the supplier')],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  digest_row:null,notify:prefs(),hours:{days:[1,2,3,4,5],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC',saveable:true},
  locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},todo_scope:scope,saveable:true}}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
const voice=local=>{const v={name:'Made-up',lang:'en-US',localService:local,default:true};window.said=[];
 Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[v],speak(u){window.said.push(u.text);window.last=u},cancel(){window.said.push('cancel')},addEventListener(){}}});
 window.SpeechSynthesisUtterance=function(text){this.text=text}};
const open=async(local=true,phone=null)=>{const context=await browser.newContext({viewport:{width:390,height:844},timezoneId:'UTC',locale:'en-US'}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.grantPermissions(['clipboard-read','clipboard-write'],{origin:base});page.on('pageerror',e=>errors.push(e.message));
 await page.addInitScript(voice,local);
 if(phone)await page.addInitScript(()=>{window.asked=[];window.machinePhone={canSay:async l=>l==='en',say:(t,l)=>{window.asked.push([t,l]);return new Promise(r=>{window.end=r})},sayStop:()=>window.asked.push('stop')}});
 await page.goto(base+'/#digest=morning');const d=page.locator('#area-digest');await d.locator('.ad-read, .ad-story, .ad-text').first().waitFor();return [context,page,d]};
const copied=async(page,d,name)=>{await d.getByRole('button',{name,exact:true}).click();await page.locator('#toast',{hasText:'Copied.'}).waitFor();return page.evaluate(()=>navigator.clipboard.readText())};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // Both areas
 let [context,page,d]=await open();
 assert.deepEqual(await d.locator('.ad-story h3').allTextContents(),['Work','Personal']);
 assert.deepEqual(await d.locator('.ad-story p').allTextContents(),['Yesterday you sent the order form, “at last”.','Later there is the demo at 14:00 <b>.','You still have to answer the school.']);
 assert.deepEqual(await d.locator('.ad-story a').evaluateAll(l=>l.map(a=>a.getAttribute('href'))),['#card='+'b'.repeat(16),'#promise/3']);
 assert.match(await d.locator('.ad-under').innerText(),/Reply to the supplier\s+Answer the school/);
 assert.equal(await copied(page,d,'Copy Work'),'WORK COPY');assert.equal(await copied(page,d,'Copy Personal'),'PERSONAL COPY');
 // Listen: what is shown, by the device's voice; Stop, its end and closing the page all end it
 const say=d.locator('[data-ad-say]');assert.equal(await say.innerText(),'Listen');await say.click();assert.equal(await say.innerText(),'Stop');
 assert.deepEqual(await page.evaluate(()=>said),['cancel','Work.','Yesterday you sent the order form, at last.','Later there is the demo at 14:00 <b>.','Personal.','You still have to answer the school.']);
 await say.click();assert.equal(await say.innerText(),'Listen');assert.equal(await page.evaluate(()=>said.at(-1)),'cancel');
 await say.click();await page.evaluate(()=>last.onend());assert.equal(await say.innerText(),'Listen');
 await say.click();await d.locator('[data-ad-close]').click();await page.waitForFunction(()=>said.at(-1)==='cancel');
 await context.close();
 // The Work filter: nothing Personal shown, said or copied
 scope='work';[context,page,d]=await open();
 assert.equal(await d.locator('.ad-story h3').count(),0);assert.doesNotMatch(await d.innerText(),/school/);
 assert.deepEqual(await d.locator('[data-ad-copy]').allInnerTexts(),['Copy']);assert.equal(await copied(page,d,'Copy'),'WORK COPY');
 await d.locator('[data-ad-say]').click();assert.doesNotMatch(await page.evaluate(()=>said.join()),/school|Personal/);
 await context.close();
 // A voice that isn't on the device: no Listen; in the Android app the phone's own
 scope=null;[context,page,d]=await open(false);await page.evaluate(()=>adVoice.look());assert.equal(await d.locator('[data-ad-say]').isVisible(),false);await context.close();
 [context,page,d]=await open(false,true);await d.locator('[data-ad-say]').click();
 assert.match(await page.evaluate(()=>asked[0][0]),/^Work\.\n\nYesterday you sent/);await page.evaluate(()=>end({state:'ok'}));await d.getByRole('button',{name:'Listen'}).waitFor();
 await context.close();
 // Without a story: the digest as it always was
 sent={...SENT,sections:[]};[context,page,d]=await open();assert.equal(await d.locator('.ad-story,[data-ad-say]').count(),0);
 assert.match(await copied(page,d,'Copy'),/^Morning Alex\n\n• Reply to the supplier/);
 // Its switch, and none without the flag
 await page.goto(base+'/#settings/notify');const s=page.locator('[data-notify-channel=story]');await s.waitFor();
 assert.equal(await s.getAttribute('aria-checked'),'true');assert.deepEqual((await callAfter(page,'notify_set',()=>s.click())).args,{kind:'digest',channel:'story',on:false});
 await context.close();
 story=null;[context,page,d]=await open();await page.goto(base+'/#settings/notify');await page.getByText('Morning digest').first().waitFor();assert.equal(await page.locator('[data-notify-channel=story]').count(),0);
 await context.close();assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
