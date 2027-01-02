// Something they asked to see on this device (hand_over, machine/app/show_there.py): it opens by itself on a page in use, comes as one line with Show
// when that would get in the way, and never shows on a page nobody touches. Made-up data, a local fixture server, nothing sent. SHOTS=<folder> saves screenshots.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
const {chromium}=await import('./browser.mjs');

const at=html=>html.replaceAll('__BASE__','/').replaceAll('__CSRF__','').replaceAll('__UI_VERSION__','v1').replaceAll('__CACHE_SCOPE__','');
// As served: the first load, and each group's part in a file (dashboard_parts.assemble_split)
const [first,parts]=JSON.parse(execFileSync('python3',['-c','import sys,json;sys.path.insert(0,sys.argv[1]);import dashboard_parts as d;'+
 'print(json.dumps(d.assemble_split()))',fileURLToPath(new URL('..',import.meta.url))],{encoding:'utf8',maxBuffer:1<<26}));
const cut=first.lastIndexOf('<script>\n'),served=at(first.slice(0,cut)+'<script>self.LAZY_FILES='+JSON.stringify(Object.fromEntries(Object.keys(parts).map(g=>[g,'lazy-'+g+'.js'])))+'</script>'+first.slice(cut));
const ID='d0d0d0d0d0d0d0d0',now=()=>new Date().toISOString();
const MONTHS=['Aug','Sep','Oct','Nov','Dec','Jan'],COST=[310,328,322,345,330,570];
const chart={id:22,kind:'chart',name:'Hosting costs',years:true,last:6,span:1,spans:[[4,'Last 3 months'],[1,'Last 6 months']],rows:MONTHS.map((name,i)=>({n:i+1,name:name+(i>4?' 2027':' 2026'),short:name,...(i>3?{said:true}:{}),cells:['$'+COST[i]],value:COST[i],event:60+i})),say:''};
const action={kind:'email',label:'Send email',to:['sam@northside.example'],to_name:'Sam Vale',cc:[],from:'pat@acme.example',account_id:'work',subject:'Friday',body:'Hi Sam,\n\nFriday at ten works for me. I’ll bring the two frames and the price list. Shall we meet at the side door?\n\nPat',revision:'abcdef012345'};
const todo={scope:'work',created_at:now(),event_ids:[1],id:ID,title:'Reply to Sam about Friday',body:'Sam asks whether Friday at ten works.',status:'prepared',preparation_status:'ok',next_action:action,next_actions:[action]};
const page1={id:'note:12',title:'Weekend in Ghent',days:30,blocks:[{key:'b1',type:'list',title:'Saturday',name:'',items:[{text:'The hotel, from 3 PM'},{text:'Lunch at one'},{text:'Parking until 8 PM'}]}],services:[],boards:[],lost:'',gone:[],messages:[],read_at:null,timed:false,undo:true,wants:null,work:null};
let lines,flag,waits,others,calls,several=2,drops=0;
const reset=()=>{several=2;drops=0;calls=[];flag=true;waits=null;others=['phone','computer'];lines=[];for(let i=0;i<20;i++)lines.push({id:i+1,ident:'line-'+i,at:now(),via:'app',who:i%2?'machine':'owner',text:i%2?'It is on Thursday at ten.':'When is the next call?'});
 lines.push({id:21,ident:'l21',at:now(),via:'app',who:'owner',text:'What do we pay for hosting?'},{id:22,ident:'l22',at:now(),via:'app',who:'machine',text:'$570 in January, against $330 in December.',part:chart},
  {id:23,ident:'l23',at:now(),via:'app',who:'owner',text:'Show that on my computer'},{id:24,ident:'l24',at:now(),via:'app',who:'event',text:'Ready on your computer',undo:true})};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname,send=x=>res.end(JSON.stringify(x));res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(served);return}
 const lazy=path.match(/^\/lazy-(\w+)\.js$/);if(lazy){res.setHeader('Content-Type','text/javascript');res.end(parts[lazy[1]]||'');return}
 if(path==='/api/status')return send({main_chat:true,living_pages:true,...flag?{show_there:several}:{},suggestions:[todo],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},fleet:{on:false,fleets:[]}});
 if(path==='/api/session')return send({csrf:'c'.repeat(64),cache_scope:'',compact:1});
 if(path==='/api/action'){const {action:name,args:a={}}=JSON.parse(body||'{}');
  if(name==='show_there'){calls.push(a);if(a.do==='look'){const until=Date.now()+Math.min(a.hold,3)*1e3,began=Date.now(),held=several>1&&a.hold;let gone=false;res.on('close',()=>gone=true);
    while(held&&!gone&&(waits?.key||'')===a.key&&Date.now()<until+(drops?9e3:0)){if(drops&&Date.now()-began>drops)return req.socket.destroy();await sleep(30)}
    return send({others,again:several<2?3600:held?0:15,...waits?{key:waits.key}:{}})}
   if(a.do==='take'){const w=waits;waits=null;return send(w&&w.key===a.key?{what:w.what,ref:w.ref}:{})}
   if(a.do==='page')return send({key:'page1',said:'Ready on your '+a.on});return send({undone:true})}
  if(name==='main_chat_view')return send(a.mark==='m'?{same:true,mark:'m'}:{lines,older:false,todos:{},mark:'m'});
  if(name==='living_page')return send(a.op==='read'?{page:page1,starts:[]}:{items:[{id:'note:12',name:'Weekend in Ghent',changed:now()}]});
  if(name==='card_chat')return send({session:true,status:'ok',active:false,cursor:'k',items:[]});
  return send({})}
 const art=/^\/brand\/[\w.\/-]+$/.test(path)&&!path.includes('..')&&await readFile(new URL(path==='/brand/avatar.png'?'../brand/app-icon-192.png':'..'+path,import.meta.url)).catch(()=>null);
 if(art){res.setHeader('Content-Type',path.endsWith('.svg')?'image/svg+xml':'image/png');res.end(art);return}
 res.statusCode=path.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const did=what=>calls.filter(c=>c.do===what),sleep=ms=>new Promise(r=>setTimeout(r,ms));
try{
 const open=async(hash,{width=1440,height=width===390?844:900,dark=false}={})=>{const phone=width===390,context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,colorScheme:dark?'dark':'light',locale:'en-US',serviceWorkers:'block',reducedMotion:'reduce'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base+hash);if(flag)await page.waitForFunction(()=>self.thMenu);return page};
 const offer=(what,ref)=>{waits={key:'k'+Math.random().toString(16).slice(2),what,ref}};
 const look=async page=>{const n=did('look').length;await page.evaluate(()=>thSoon(0));while(did('look').length===n)await sleep(20);await sleep(150)};
 const old=page=>page.evaluate(()=>{thAt=thLink=Date.now()-6e4;lastTouch=Date.now()-3e4});  // in use for a while, and nothing under their hands now
 const line=page=>page.locator('#toast.show',{hasText:'Ready to show here'});
 const fits=async(page,why)=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,why+': fits');
 const shot=async(page,name)=>{if(shots){await sleep(500);await page.screenshot({path:`${shots}/${name}.png`})}};
 for(const [width,dark] of [[1440,false],[1440,true],[390,false],[390,true]]){const at=width+'-'+(dark?'dark':'light');
  // Just opened, with nothing else they came for: it is there, without a press
  reset();offer('answer',22);let page=await open('',{width,dark});await page.waitForFunction(()=>{const r=document.querySelector('#mc-log [data-line="22"]')?.getBoundingClientRect(),l=document.querySelector('#mc-log')?.getBoundingClientRect();return r&&r.top>=l.top-1&&r.top<l.bottom-100},null,{timeout:9000});
  assert.equal(did('take').length,1);assert.equal(await line(page).count(),0,'nothing says that it arrived');await fits(page,at);await shot(page,'answer-'+at);
  // In use for a while: a page, then a to-do with its draft
  await page.evaluate(()=>{location.hash='';document.querySelector('nav [data-tab="inbox"]').click()});await old(page);offer('page','12');await look(page);await page.waitForFunction(()=>location.hash==='#pages/12');await page.getByText('Lunch at one').waitFor();
  await old(page);offer('todo',ID);await look(page);await page.waitForFunction(id=>chatId===id,ID);await shot(page,'todo-'+at);await page.context().close();
  // Something typed and not sent: one line, and the words stay
  reset();page=await open('#chat',{width,dark});await page.locator('#mc-input').fill('Ask Robin about');await old(page);offer('page','12');await look(page);await line(page).waitFor();
  assert.equal(did('take').length,0);assert.equal(await page.locator('#mc-input').inputValue(),'Ask Robin about');
  const box=await page.locator('#toast').boundingBox(),field=await page.locator('.mc-page .chat-box').boundingBox();assert.ok(box.y+box.height<=field.y||box.y>=field.y+field.height,'never over the message box');
  await fits(page,at);await shot(page,'line-'+at);await page.locator('#toast button',{hasText:'Show'}).click();await page.waitForFunction(()=>location.hash==='#pages/12');assert.equal(did('take').length,1);
  // The page's menu: for the other kind of device only, with Undo
  await page.getByText('Lunch at one').waitFor();await page.waitForFunction(()=>thOthers.length);await page.locator('.pg-top .fact-menu summary').click();const other=width===390?'computer':'phone';
  assert.deepEqual(await page.locator('.pg-top [data-there]').allInnerTexts(),['Show on my '+other]);await shot(page,'menu-'+at);await page.locator('.pg-top [data-there]').click();
  await page.locator('#toast.show',{hasText:'Ready on your '+other}).waitFor();assert.deepEqual(did('page').map(c=>[c.on,c.id]),[[other,'note:12']]);await shot(page,'sent-'+at);
  await page.locator('#toast button',{hasText:'Undo'}).click();await page.locator('#toast.show',{hasText:'Undone'}).waitFor();assert.deepEqual(did('undo').map(c=>c.key),['page1']);await page.context().close()}
 // Opened by a link or a notification: that stays, with the line beside it
 reset();offer('page','12');let page=await open('#chat='+ID);await line(page).waitFor({timeout:9000});assert.equal(await page.evaluate(()=>chatId),ID);assert.equal(did('take').length,0);
 // A notification tapped as the app comes back: its place comes just after
 reset();await page.context().close();page=await open('',{width:390});await sleep(1700);await page.evaluate(()=>{thAt=thLink=0;document.dispatchEvent(new Event('visibilitychange'))});offer('page','12');await sleep(300);await page.evaluate(id=>{location.hash='chat='+id},ID);await line(page).waitFor({timeout:9000});assert.equal(await page.evaluate(()=>chatId),ID);
 // A window open there, and a talk
 await page.context().close();reset();page=await open('');await page.evaluate(()=>{const d=document.createElement('dialog');d.id='other';document.body.append(d);d.showModal()});await old(page);offer('page','12');await look(page);await line(page).waitFor();assert.equal(await page.locator('#other').evaluate(d=>d.open),true);
 await page.context().close();reset();page=await open('');await old(page);await page.evaluate(()=>{talk={state:'live',main:true}});offer('page','12');await look(page);await line(page).waitFor();assert.equal(did('take').length,0);
 // Nobody touched it for two minutes, or it isn't in front: it asks nothing and shows nothing. Touched again: the line, never a page that moves under a press
 await page.context().close();reset();page=await open('');await page.evaluate(()=>{thAt=lastTouch=Date.now()-130e3;thSoon(0)});await sleep(100);offer('page','12');const n=did('look').length;await sleep(2500);assert.equal(did('look').length,n);assert.equal(await line(page).count(),0);
 await page.evaluate(()=>{thLink=0});await page.mouse.click(700,850);await line(page).waitFor({timeout:5000});assert.equal(did('take').length,0);
 // Taken in the other tab, or taken back, while the line was up
 waits=null;await look(page);await page.waitForFunction(()=>!document.querySelector('#toast').classList.contains('show'));
 // Two tabs are one device
 const two=await page.context().newPage();await two.goto(base);await two.waitForFunction(()=>self.thMenu);assert.equal(await two.evaluate(()=>thDevice),await page.evaluate(()=>thDevice));assert.match(await two.evaluate(()=>thDevice),/^[a-f0-9]{24}$/);
 // In use: what is asked for comes at once, with no look for it, and one look at a time meanwhile
 await page.context().close();reset();page=await open('');await old(page);while(!did('look').length)await sleep(20);await sleep(400);const held=did('look').length;const began=Date.now();offer('page','12');await page.waitForFunction(()=>location.hash==='#pages/12');assert.ok(Date.now()-began<1000);assert.ok(held<=2,'one look, held: '+held);
 // No other device: it asks once, and goes on when the status says there is one
 await page.context().close();reset();several=1;page=await open('');while(!did('look').length)await sleep(20);await sleep(4500);assert.equal(did('look').length,1);several=2;await page.evaluate(()=>refresh());await sleep(600);assert.ok(did('look').length>1);
 // Opened by the robot's Show, in the app's window: also in one that is open already
 await page.context().close();reset();offer('page','12');page=await open('#there='+waits.key);await page.waitForFunction(()=>location.hash==='#pages/12');offer('todo',ID);waits.key='abc1';await page.evaluate(()=>{thSoon(6e4);thN++;location.hash='there=abc1'});await page.waitForFunction(id=>chatId===id,ID);
 // A proxy that cuts off a held one: shorter, then none held, and it still comes
 await page.context().close();reset();drops=4200;page=await open('');const touch=setInterval(()=>page.evaluate(()=>{lastTouch=Date.now()}).catch(()=>{}),1000);while(did('look').at(-1)?.hold!==0)await sleep(100);clearInterval(touch);
 assert.deepEqual([...new Set(did('look').map(c=>c.hold))],[25,5,0]);  // the browser itself tries a cut one again
 assert.equal(await page.evaluate(()=>netDown||netCut),false);assert.equal(await page.locator('#toast.show').count(),0,'and nothing of it is shown');
await old(page);offer('page','12');await look(page);await page.waitForFunction(()=>location.hash==='#pages/12');
 // Off: it asks nothing
 await page.context().close();reset();flag=false;page=await open('');await sleep(2200);assert.deepEqual(calls,[]);await page.context().close();
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.close()}
console.log('something asked for from another device opens ok');
