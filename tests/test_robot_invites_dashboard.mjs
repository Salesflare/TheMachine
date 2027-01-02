// He raised his hand (robot_invites, machine/delivery/hand.py) and Show me was pressed: Chat opens at what that to-do came back with, its
// card with the next step under it. From a page that is open, on a cold start, by the to-do's own link (a robot from before hands) and in the
// desktop robot's small window. Made-up data, a local fixture server, nothing sent. SHOTS=<folder> saves screenshots.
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
const ID='d0d0d0d0d0d0d0d0',OTHER='e1e1e1e1e1e1e1e1',now=()=>new Date().toISOString();
const action={kind:'email',label:'Send email',to:['hello@northside.example'],to_name:'Northside Movers',cc:[],from:'pat@acme.example',account_id:'work',subject:'Moving on the 14th',body:'Hi,\n\nCould you hold the 14th for us?\n\nPat',revision:'abcdef012345'};
const FOUND='Northside is free on the 14th and saves $340.\n\n- **Northside**: $1,160, free that day\n- **Haul & Co**: $1,500, free that day\n- **Quickvan**: $1,090, full that day';
let lines,flag,hand,calls,n;
const reset=()=>{n=0;calls=[];flag=true;hand=null;lines=[];for(let i=0;i<14;i++)add({who:i%2?'machine':'owner',text:i%2?'It is on Thursday at 10.':'When is the next call?'})};
const add=x=>{lines.push({id:++n,ident:'line-'+n,at:now(),via:'app',text:'',...x});return n};
const base0={scope:'work',created_at:now(),event_ids:[1]};
const todos=()=>[{...base0,id:ID,title:'Compare the three movers',body:FOUND,status:'prepared',preparation_status:'ok',next_action:action,next_actions:[action]},{...base0,id:OTHER,title:'Tell Robin about Saturday',body:'Robin asked.',status:'pending'}];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname,send=x=>res.end(JSON.stringify(x));res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(served);return}
 const lazy=path.match(/^\/lazy-(\w+)\.js$/);if(lazy){res.setHeader('Content-Type','text/javascript');res.end(parts[lazy[1]]||'');return}
 if(path==='/api/status')return send({...flag?{main_chat:true}:{},...hand?{hand}:{},suggestions:todos(),promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},fleet:{on:false,fleets:[]}});
 if(path==='/api/session')return send({csrf:'c'.repeat(64),cache_scope:'',compact:1});
 if(path==='/api/action'){const {action:name,args:a={}}=JSON.parse(body||'{}');calls.push([name,a]);
  if(name==='main_chat_view'){const mark='m'+n;return send(a.mark===mark?{same:true,mark}:{lines,older:false,todos:{[ID]:{title:'Compare the three movers',status:'prepared'}},mark})}
  if(name==='main_chat_show'){const last=lines.at(-1);return send({line:last.suggestion_id===a.id?last.id:add({who:'machine',text:FOUND,suggestion_id:a.id,cards:[a.id],data:{cards:[a.id]}})})}
  return send({})}
 const art=/^\/brand\/[\w.\/-]+$/.test(path)&&!path.includes('..')&&await readFile(new URL(path==='/brand/avatar.png'?'../brand/app-icon-192.png':'..'+path,import.meta.url)).catch(()=>null);
 if(art){res.setHeader('Content-Type',path.endsWith('.svg')?'image/svg+xml':'image/png');res.end(art);return}
 res.statusCode=path.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const shown=()=>calls.filter(c=>c[0]==='main_chat_show').map(c=>c[1].id);
try{
 const open=async(hash,{width,height=844,compact=false,dark=false})=>{const phone=width<=390&&!compact,context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,colorScheme:dark?'dark':'light',locale:'en-US',serviceWorkers:'block'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base+(compact?'?compact=1':'')+hash);return page};
 // The answer is there from its first line, with the next step, and it is Chat that is on the screen
 const there=async(page,why)=>{await page.waitForFunction(()=>{const log=document.querySelector('#mc-log'),row=log&&[...log.querySelectorAll('[data-line]')].at(-1),button=row&&[...log.querySelectorAll('button')].find(b=>b.textContent.trim()==='Review and send email'&&b.offsetHeight);
    if(!row||!button)return false;const r=row.getBoundingClientRect(),l=log.getBoundingClientRect();return r.top>=l.top-1&&r.top<l.bottom-100},null,{timeout:15000}).catch(async()=>{if(shots)await page.screenshot({path:shots+'/failed.png'});throw Error(why+': not at the answer, at '+page.url()+' '+JSON.stringify(await page.evaluate(()=>{const l=document.querySelector('#mc-log'),r=l&&[...l.querySelectorAll('[data-line]')].at(-1);return l?{log:[l.scrollTop,l.clientHeight,l.scrollHeight,l.getBoundingClientRect().top],row:r?.getBoundingClientRect().top,text:r?.innerText.slice(0,40),id:r?.dataset.line}:null}))+' '+JSON.stringify(calls.map(c=>c[0])))});
  assert.match(await page.innerText('#mc-log'),/Northside is free on the 14th/,why);assert.equal(await page.evaluate(()=>location.hash),'#chat',why);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,why+': fits')};
 for(const [width,height] of [[1440,900],[1440,700],[390,844]]){
  reset();let page=await open('#card='+ID+'&hand',{width,height});await there(page,'cold start at '+width);assert.deepEqual(shown(),[ID]);
  if(shots)await page.screenshot({path:`${shots}/chat-${width}x${height}.png`});
  // Pressed again with the dashboard open on something else, and with Chat already on the screen
  await page.evaluate(()=>{location.hash='calendar'});await page.waitForFunction(()=>document.querySelector('#main-chat').hidden&&location.hash.startsWith('#calendar?'));  // it writes its own address once it is there
  await page.evaluate(id=>{location.hash='card='+id+'&hand'},ID);await there(page,'from another page at '+width);
  await page.evaluate(id=>{location.hash='card='+id+'&hand'},ID);await page.waitForFunction(()=>location.hash==='#chat');await there(page,'from Chat itself at '+width);
  assert.equal(lines.filter(l=>l.suggestion_id===ID).length,1,'said once');await page.context().close()}
 // By the to-do's own link, while his hand is up for it on a robot from before hands; any other to-do's link is as ever
 reset();hand=ID;let page=await open('#card='+ID,{width:1440});await there(page,'its own link');await page.context().close();
 reset();hand=ID;page=await open('#card='+OTHER,{width:1440});await page.locator('#task-'+OTHER+'.flash').waitFor();assert.deepEqual(shown(),[]);await page.context().close();
 // Chat is off: the to-do itself
 reset();flag=false;page=await open('#card='+ID+'&hand',{width:1440});await page.locator('#task-'+ID).waitFor();assert.deepEqual(shown(),[]);await page.context().close();
 // The robot's small window: only Chat in it, the title still says how the to-do stands, and the next to-do shown there is that to-do
 for(const [width,dark] of [[340,false],[400,true]]){reset();page=await open('#card='+ID+'&hand',{width,height:620,compact:true,dark});await there(page,'the small window at '+width);
  await page.waitForFunction(()=>document.title==='open: Compare the three movers');
  assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.topbar,.app-side,main>*')].filter(x=>!['toast','main-chat'].includes(x.id)&&x.checkVisibility()&&x.offsetHeight).map(x=>x.id)),[],'nothing but Chat');
  assert.equal(await page.locator('#mc-input').isVisible(),true,'and the next question can be typed');
  if(shots)await page.screenshot({path:`${shots}/small-${width}-${dark?'dark':'light'}.png`});
  await page.evaluate(id=>{location.hash='card='+id},OTHER);await page.locator('#task-'+OTHER).waitFor();assert.equal(await page.locator('#main-chat').isVisible(),false);await page.context().close()}
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.close()}
console.log('a raised hand opens Chat ok');
