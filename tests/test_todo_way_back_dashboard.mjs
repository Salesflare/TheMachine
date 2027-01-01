// To-dos: a link to a to-do in Older opens it, also while Older's own part is still loading; Back from a chat puts the
// to-do exactly where it stood on screen, on a computer and a phone; the chat's ⋯ reads as the to-do's own (Hand off… as
// its sheet, Not needed last, after a line); Read result names the app a message goes through, with Review and send as its
// one main button; an empty box asks for words without Report a bug; no Ctrl+Enter on a phone; a phone's links stay
// on one line with Chat at its end. Served as the Machine does, parts apart. Made-up data.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

const [first,parts]=JSON.parse(execFileSync('python3',['-c','import sys,json;sys.path.insert(0,sys.argv[1]);import dashboard_parts as d;'+
 'print(json.dumps(d.assemble_split()))',fileURLToPath(new URL('..',import.meta.url))],{encoding:'utf8',maxBuffer:1<<26}));
const names=Object.fromEntries(Object.keys(parts).map(g=>[g,`lazy-${g}.js`])),cut=first.lastIndexOf('<script>\n');
const page=(first.slice(0,cut)+`<script>self.LAZY_FILES=${JSON.stringify(names)}</script>\n`+first.slice(cut))
 .replaceAll('__BASE__','/').replaceAll('__CSRF__','c'.repeat(64)).replaceAll('__UI_VERSION__','v1').replaceAll('__CACHE_SCOPE__','');
const now=new Date().toISOString(),id=n=>String(n).padStart(16,'0'),OLD=id(99),SIGNAL=id(5),rev='1234567890ab';
const draft={kind:'signal',label:'Send reply',revision:rev,to_name:'Dana',body:'Yes, I can water them.'};
const list=[...Array.from({length:14},(_,i)=>({id:id(i+1),title:'To-do number '+(i+1),body:'Someone asked about this one on Monday, and again today.',status:'pending',scope:'work',created_at:now,event_ids:[i+1]})),
 {id:OLD,title:'An older one',body:'Asked a while ago.',status:'pending',scope:'work',older:true,created_at:new Date(Date.now()-9*864e5).toISOString(),event_ids:[99]}];
Object.assign(list[4],{status:'prepared',next_action:draft,next_actions:[draft],outcome:JSON.stringify({state:'needs_you',needs:'Check the reply'})});
const state={suggestions:list,connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],fleet:{on:false},agent_tools:[]};
const errors=[],posts=[];let held='',release=()=>{},gate=Promise.resolve();
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname;res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(page);return}
 const lazy=path.match(/^\/lazy-(\w+)\.js$/)?.[1];if(lazy){if(lazy===held)await gate;res.setHeader('Content-Type','text/javascript');res.end(parts[lazy]);return}
 if(path==='/api/status'){res.end(JSON.stringify(state));return}
 if(path==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='decide')posts.push(r);if(r.action==='card_chat'){res.end(JSON.stringify({session:true,status:'ok',active:false,cursor:'k',items:[{kind:'reply',text:'Done it.',at:Date.now()-6e4}]}));return}}
 res.statusCode=path.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const phone of [false,true]){const at=phone?' on a phone':' on a computer';
  const context=await browser.newContext({viewport:phone?{width:390,height:844}:{width:1440,height:900},isMobile:phone,hasTouch:phone,serviceWorkers:'block'}),p=await context.newPage();
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());p.on('pageerror',e=>errors.push(e.message+at));
  // Older's part still on its way as its link is followed
  held='older';gate=new Promise(r=>release=r);
  await p.goto(base);await p.locator('#task-'+id(1)).waitFor();await p.evaluate(h=>{location.hash=h},'#card='+OLD);
  assert.equal(await p.waitForFunction(i=>linkedCardId===i&&!lazyIn('older'),OLD).then(h=>h.jsonValue()),true,'followed, Older still coming'+at);
  assert.equal(await p.locator('#toast.show').count(),0,'not gone'+at);release();
  await p.locator('#older-list[open] #task-'+OLD).waitFor();assert.equal(await p.locator('#toast.show').count(),0);
  // Back: the to-do where it stood
  await p.goto(base+'#todos');await p.reload();await p.locator('#task-'+id(9)).waitFor();await p.waitForFunction(()=>drawnWhole&&lazyIn('sendcancel'));
  const card=p.locator('#task-'+id(9)),top=()=>card.evaluate(e=>e.getBoundingClientRect().top);
  await card.evaluate(e=>scrollBy(0,e.getBoundingClientRect().top-200));const was=await top();
  await card.locator('.card-chat-link').click();await p.locator('#chat-log .chat-msg').first().waitFor();
  // the chat's own menu
  await p.locator('#chat-menu>summary').click();const menu=await p.locator('.chat-menu-list>*:visible').evaluateAll(l=>l.map(x=>x.matches('hr')?'-':x.textContent.trim()));
  assert.deepEqual(menu.slice(-2),['-','Not needed'],menu.join()+at);assert.equal(menu.includes('All to-dos'),false,'the arrow goes back, not the menu');await p.keyboard.press('Escape');assert.equal(await p.locator('#chat-menu').evaluate(d=>d.open),false,'Escape closes the menu, not the chat'+at);
  if(phone)await p.goBack();else await p.locator('[data-chat-back]').click();
  await card.waitFor();await quiet(p);assert.ok(Math.abs(await top()-was)<1.5,`back at ${await top()}, was ${was}`+at);
  // Read result: the app it goes through, one main button
  const signal=p.locator('#task-'+SIGNAL);await signal.locator('[data-result="read"]').click();const d=p.locator('#result-dialog[open]');await d.waitFor();
  assert.equal(await d.locator('.result-draft h3').textContent(),'Signal draft');
  assert.deepEqual(await d.locator('button.primary:visible').allTextContents(),['Review and send']);assert.ok(await d.locator('#result-copy').isVisible());
  await d.locator('#result-send').click();await p.locator('#send-dialog[open]').waitFor();assert.match(await p.locator('#send-title').textContent(),/Signal/);await p.locator('#send-dialog').evaluate(x=>x.close());
  // Nothing typed yet
  await signal.locator('[data-choice="change"]').first().click();assert.equal(/Ctrl/.test(await signal.locator('textarea').getAttribute('placeholder')),!phone);
  await signal.locator('[data-choice="other"]').click();const toast=p.locator('#toast.show');await toast.waitFor();
  assert.equal(await toast.textContent(),'Tell me what to change first.');assert.equal(await toast.evaluate(t=>t.matches('.error')),false);assert.deepEqual(posts,[]);
  if(phone){// one line, Chat at its end; Copy draft only where it fits
   await card.scrollIntoViewIfNeeded();const foot=await signal.locator('.card-foot').evaluate(f=>{f.scrollIntoView({block:'center'});return [...f.querySelectorAll('button,a')].map(e=>{const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=(r.top+r.bottom)/2;return {says:e.textContent.trim(),y,seen:e.contains(document.elementFromPoint(x,y))}})});
   const seen=foot.filter(l=>l.seen);assert.ok(seen.some(l=>l.says==='Read result')&&/Chat/.test(seen.at(-1).says),JSON.stringify(foot));
   for(const l of seen)assert.ok(Math.abs(l.y-seen[0].y)<2,JSON.stringify(foot))}
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ok way back');
}finally{await browser?.close();server.close()}
