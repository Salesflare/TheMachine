// "@" in a WhatsApp group's box (events-mention-picker.js), as WhatsApp has it: the Inbox's reply box lists the group's
// members (message_reply's mention), filtered as more is typed; arrows and Enter or Tab pick, a click picks, Escape
// closes, and none of them sends. A picked member reads "@Name", marked; Backspace takes all of it. A one-to-one chat
// has no list. A to-do's draft to the group opens with its "@Name" marked and lists the members (message_mentions). At 1440x900 and 390x844, light and dark. Made-up people, a local fixture server, nothing sent.
// SHOTS=<folder> saves the open list at each size.
import assert from 'node:assert/strict';
import {mkdirSync,readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(),shots=process.env.SHOTS;
if(shots)mkdirSync(shots,{recursive:true});
const NAMES=['Mira Stone','Owen','Owen Hart'],at=i=>new Date(Date.UTC(2026,11,10,10,i)).toISOString();
const chat=(i,who,body)=>({event_id:i,kind:'WhatsApp',chat:who,body,from:'Mira Stone',occurred_at:at(i),reply:'reply'});
const group=chat(2,'Booth crew','Who brings the banner?'),single=chat(4,'Robin Vale','Dinner Friday?');
const row=o=>({id:o.event_id,thread:String(o.event_id),who:o.chat,what:o.body,at:o.occurred_at,channel:'whatsapp',reply:true,kind:'whatsapp.message'});
const sid='1234567890abcdef',draft={kind:'whatsapp',label:'Send',revision:'bbbbbbbbbbbb',account_id:'wa',chat_id:'120363000000000001@g.us',to_name:'Booth crew',
 body:'Thanks @Owen Hart, see you at nine. @Sam too.',max_length:4000,group:true,group_size:4,to_line:'WhatsApp group · Booth crew · 4 people'};
const locale={locale:'en-US',region:'US',language:'en',language_set:true,languages:{en:'English'}};
let todos=[];
const status=()=>({inbox:true,suggestions:todos,promises:[],connectors:[],decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],check:{},fleet:{on:false},locale,suggestion_counts:{}});
const calls=[];
const server=createServer(async(req,res)=>{
 const u=new URL(req.url,'http://fixture.invalid'),event=+u.searchParams.get('event');
 const json=v=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(v))};
 if(u.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(u.pathname==='/api/status')return json(status());
 if(u.pathname==='/api/inbox')return json({items:[row(group),row(single)],next:null});
 if(u.pathname==='/api/originals'){const o=event===4?single:group;return json({originals:[o],around:{event_id:o.event_id,before:[],after:[],earlier:false}})}
 if(u.pathname==='/api/action'&&req.method==='POST'){let raw='';for await(const c of req)raw+=c;const {action,args}=JSON.parse(raw);calls.push(action);
  if(action==='message_reply')return json(args.event===4?{kind:'whatsapp',to:'Robin Vale'}:{kind:'whatsapp',to:'Booth crew',group:true,mention:NAMES});
  if(action==='message_mentions')return json({names:args.chat_id===draft.chat_id?NAMES:[]});
  res.statusCode=400;return json({error:'Not available in the fixture'})}
 const font={'/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[u.pathname];
 if(font){res.setHeader('Content-Type','font/woff2');return res.end(readFileSync(new URL('../brand/'+font,import.meta.url)))}
 if(u.pathname.startsWith('/brand/logos/mono/')){try{res.setHeader('Content-Type','image/svg+xml');
  return res.end(readFileSync(new URL('../dashboard/logos/mono/'+u.pathname.split('/').at(-1),import.meta.url)))}catch{}}
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url=`http://127.0.0.1:${server.address().port}/`;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const colorScheme of ['light','dark']){
  const tag=`${width}-${colorScheme}`,errors=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme,locale:'en-US',hasTouch:width<900,deviceScaleFactor:shots?3:1});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  todos=[];await page.goto(url);await page.waitForFunction(()=>state?.inbox);
  const box=page.locator('#send-body'),menu=page.locator('.wa-at-menu'),options=menu.getByRole('option');
  const open=async o=>{await page.locator('#tab-inbox').evaluate(b=>b.click());await page.locator(`#ib-list [data-ib-event="${o.event_id}"]`).click();
   await page.locator('#send-dialog[open] #send-body').waitFor()};
  const say=()=>box.inputValue(),marks=()=>page.locator('.wa-at-ink mark').allTextContents();
  await open(group);await box.click();
  await box.pressSequentially('Thanks @ow');await menu.waitFor();
  assert.deepEqual(await options.allTextContents(),['Owen','Owen Hart'],tag+': the members starting so, by name');
  assert.equal(await box.getAttribute('aria-expanded'),'true');
  assert.equal(await options.first().getAttribute('aria-selected'),'true',tag+': the first is picked first');
  if(shots){await page.screenshot({path:`${shots}/picker-${tag}.png`,scale:'css'});
   for(const i of [0,1])await options.nth(i).screenshot({path:`${shots}/row-${tag}-${i}.png`})}  // 3x, for the alignment pass
  // where the list sits: over the box, inside the screen, every row its own height
  const fit=await page.evaluate(()=>{const m=document.querySelector('.wa-at-menu').getBoundingClientRect(),b=document.querySelector('#send-body').getBoundingClientRect();
   return {over:m.bottom<=b.top+.5,inside:m.left>=0&&m.right<=innerWidth&&m.top>=0,rows:[...document.querySelectorAll('.wa-at-option')].map(o=>o.getBoundingClientRect().height)}});
  assert.ok(fit.over&&fit.inside&&fit.rows.every(h=>h>=40),tag+': '+JSON.stringify(fit));
  await page.keyboard.press('ArrowDown');assert.equal(await options.nth(1).getAttribute('aria-selected'),'true');
  await page.keyboard.press('Enter');
  assert.equal(await say(),'Thanks @Owen Hart ',tag+': Enter picks, never sends');assert.equal(await menu.count(),0);
  assert.deepEqual(await marks(),['@Owen Hart'],tag+': the picked one is marked');
  // a name is found by any of its words; Tab picks
  await box.pressSequentially('and @st');await menu.waitFor();assert.deepEqual(await options.allTextContents(),['Mira Stone']);
  await page.keyboard.press('Tab');assert.equal(await say(),'Thanks @Owen Hart and @Mira Stone ');
  // Backspace: the space, then the whole name
  await page.keyboard.press('Backspace');await page.keyboard.press('Backspace');assert.equal(await say(),'Thanks @Owen Hart and ');
  // Escape closes the list and keeps the window; a click picks
  await box.pressSequentially('@');await menu.waitFor();assert.equal(await options.count(),3);
  await page.keyboard.press('Escape');assert.equal(await menu.count(),0);assert.ok(await page.locator('#send-dialog[open]').count());
  await box.pressSequentially('M');await menu.waitFor();await options.first().click();
  assert.equal(await say(),'Thanks @Owen Hart and @Mira Stone ');assert.deepEqual(await marks(),['@Owen Hart','@Mira Stone']);
  if(shots)await page.screenshot({path:`${shots}/picked-${tag}.png`});
  // the marks lie on the text: each one's box on the line the box draws it on (the copy wraps as the box does)
  const ink=await page.evaluate(()=>{const b=document.querySelector('#send-body'),i=document.querySelector('.wa-at-ink'),r=b.getBoundingClientRect(),k=i.getBoundingClientRect();
   return [r.left-k.left,r.top-k.top,r.width-k.width,r.height-k.height].map(Math.abs).every(d=>d<.5)});
  assert.ok(ink,tag+': the marks are laid over the box exactly');
  assert.ok(!calls.includes('message_reply_send')&&!calls.includes('confirm_action'),tag+': nothing was sent');
  // a one-to-one chat: no list
  await page.keyboard.press('Escape');await page.locator('#send-dialog[open]').waitFor({state:'detached'}).catch(()=>{});
  await open(single);await box.click();await box.pressSequentially('@O');
  await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));  // the typing's input handlers have run
  assert.equal(await box.inputValue(),'@O');
  assert.equal(await menu.count(),0,tag+': no list in a one-to-one chat');assert.equal(await page.locator('.wa-at-ink').count(),0);
  if(shots){await page.goto(url+'?look=glass');await page.waitForFunction(()=>state?.inbox);await open(group);await box.click();
   await box.pressSequentially('@');await menu.waitFor();await page.screenshot({path:`${shots}/glass-${tag}.png`})}
  await context.close();
  // A to-do's draft to the group: its mention marked as it will read, and the list when it's edited
  const c2=await browser.newContext({viewport:{width,height},colorScheme,locale:'en-US'});
  await c2.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const p2=await c2.newPage();p2.on('pageerror',e=>errors.push(e.message));
  todos=[{id:sid,title:'Answer the crew',body:'Ready to send.',status:'prepared',event_ids:[2],next_action:draft,next_actions:[draft],outcome:{kind:'needs_you',needs:'check it and send'},scope:'personal',created_at:new Date().toISOString()}];
  await p2.goto(url);await p2.waitForFunction(()=>typeof openSend==='function'||typeof lazyRun==='function');
  await p2.evaluate(()=>lazyPart('compose'));await p2.evaluate(([id,r])=>openSend(id,r),[sid,draft.revision]);
  await p2.locator('.wa-at-ink mark').waitFor();
  assert.deepEqual(await p2.locator('.wa-at-ink mark').allTextContents(),['@Owen Hart'],tag+': only a member is marked');
  await p2.locator('#send-body').press('End');await p2.locator('#send-body').pressSequentially(' @mi');await p2.locator('.wa-at-menu').waitFor();
  assert.deepEqual(await p2.locator('.wa-at-option').allTextContents(),['Mira Stone']);
  if(shots&&colorScheme==='light')await p2.screenshot({path:`${shots}/todo-picker-${tag}.png`});
  await p2.keyboard.press('Enter');assert.ok((await p2.locator('#send-body').inputValue()).endsWith('@Sam too. @Mira Stone '));
  assert.ok(!calls.includes('confirm_action'),tag+': nothing was sent');
  assert.deepEqual(errors,[],tag);
  await c2.close();
 }
 console.log('WhatsApp mention picker: lists, filters, picks by key and click, marks and removes whole names, never sends; no list in a one-to-one chat; a draft\'s mentions marked; 1440 and 390, light and dark.');
}finally{await browser?.close();server.close()}
