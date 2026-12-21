import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
const cat=await readCatalog('en'),english=(key,...args)=>catalogText(cat,key,...args);

// Work or Personal per conversation (machine/store/inbox_areas.py): with the sidebar on Work, a work chat on a
// personal WhatsApp shows with the work email, and its ⋮ menu moves it to Personal (the owner's word, kept), after
// which it leaves the Work list. On a phone and side by side. INBOX_AREA_SHOTS=dir saves both themes.
const now='2026-12-21T10:00:00Z',shots=process.env.INBOX_AREA_SHOTS;
const [dashboard,scripts]=JSON.parse(execFileSync('python3',['-c','import json; from machine.web.serving import dashboard_files; print(json.dumps(dashboard_files("fixture", "owner", "/")))'],
 {cwd:new URL('../',import.meta.url),encoding:'utf8',maxBuffer:1<<24}));
const state={suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24',todo_scope:'work',saveable:true}};
const messages=[
 ['Rae Fenn','Can you send the Delta quote today?','whatsapp','work'],['Marin Lake','Workshop floor plan','email','work'],
 ['Mum','Dinner on Sunday?','whatsapp','personal'],['Oak Studio','The workshop agenda is ready','email','work']
].map(([who,what,channel,area],i)=>({id:i+1,thread:'thread'+(i+1),kind:channel==='email'?'gmail.message':'whatsapp.message',
 account:channel==='email'?'mail':'chat',channel,area,who,what,at:new Date(Date.parse(now)-3600e3*i).toISOString(),
 state:'unchecked',conversation_state:'open',waits:[],reply:null}));
let rows,posted;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(Object.hasOwn(scripts,url.pathname.slice(1))){res.setHeader('Content-Type','text/javascript');res.end(scripts[url.pathname.slice(1)]);return}
 if(url.pathname==='/api/status')return json(state);
 const cat=/^\/i18n\/([\w-]+)\.json$/.exec(url.pathname);if(cat){res.setHeader('Content-Type','application/json');res.end(readFileSync(new URL(`../i18n/${cat[1]}.json`,import.meta.url)));return}
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){if(q.has('event'))return json({row:rows.find(r=>r.id===+q.get('event'))});
  const area=q.get('area')||'';return json({channels:[['email','Email'],['whatsapp','WhatsApp']],next:null,items:rows.filter(r=>!area||r.area===area),counts:{me:0,them:0,snoozed:0}})}
 if(url.pathname==='/api/action'&&req.method==='POST'){let body='';for await(const part of req)body+=part;const {action,args}=JSON.parse(body);
  if(action!=='inbox_change')return json({});
  posted.push(args);const row=rows.find(r=>r.id===args.event);
  if(args.choice==='area'){row.area=args.area;return json({area:args.area,line:english(args.area==='work'?'Moved to Work':'Moved to Personal')})}
  return json({status:'open'})}
 const asset={'/brand/avatar.png':'../brand/app-icon-192.png','/brand/sans.woff2':'../brand/fonts/inter-latin.woff2','/brand/serif.woff2':'../brand/fonts/source-serif-4-latin.woff2'}[url.pathname];
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark||asset){try{res.setHeader('Content-Type',mark?'image/svg+xml':asset.endsWith('.png')?'image/png':'font/woff2');res.end(readFileSync(new URL(asset||`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)));return}catch{}}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname==='/api/originals'){if(q.has('after'))return json({after:[]});const row=rows.find(r=>r.id===+q.get('event')),mail=row.channel==='email';
  return json({originals:[{event_id:row.id,view:mail?'email':'chat',kind:mail?'email':row.kind,source:row.kind,occurred_at:row.at,from:row.who,to:'owner@example.com',
   title:row.what,body:row.what,format:'text',attachments:[],reply:row.reply}]})}
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const {chromium}=await import('./browser.mjs');
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const [width,height,theme] of shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark'],[1440,700,'light']]:[[390,844,'light'],[1440,900,'dark']]){
  rows=structuredClone(messages);posted=[];
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,
   locale:'en-US',timezoneId:'UTC',reducedMotion:'reduce',deviceScaleFactor:shots?3:1});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[],size=`${width}x${height}-${theme}`;page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(!shots)return;await quiet(page);await page.evaluate(()=>document.fonts.ready);
   await page.screenshot({path:`${shots}/${name}-${size}.png`,animations:'disabled'})};
  await page.goto(`http://127.0.0.1:${server.address().port}/#conversations`);
  await page.waitForFunction(()=>document.querySelectorAll('#ib-list .ib-item').length===3,null,{timeout:10000});
  // the WhatsApp work chat sits with the work email, the family chat does not
  const listed=await page.locator('#ib-list .ib-item .ib-who').allInnerTexts();
  assert.deepEqual(listed,['Rae Fenn','Marin Lake','Oak Studio'],size);
  await shot('inbox-work');
  // open it: its ⋮ menu moves it to Personal
  await page.locator('[data-ib-event="1"]').click();
  const kebab=page.locator('dialog[open] .reply-kebab');await kebab.waitFor();await kebab.click();
  const item=page.locator('dialog[open] ~ .reply-menu [role=menuitem], dialog[open] .reply-menu [role=menuitem]').filter({hasText:english('Move to Personal')});
  await item.waitFor();
  await shot('inbox-move-menu');
  await item.click();
  await page.locator('#toast.show').filter({hasText:english('Moved to Personal')}).waitFor();
  assert.deepEqual(posted,[{event:1,choice:'area',area:'personal'}],size);
  // it leaves the Work list
  await page.waitForFunction(()=>document.querySelectorAll('#ib-list .ib-item').length===2,null,{timeout:10000});
  assert.deepEqual(errors,[],size);
  await context.close();
 }
}finally{await browser?.close();server.close()}
