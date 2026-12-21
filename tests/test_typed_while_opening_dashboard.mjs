// What is typed right after the key or click that opens Search, New to-do or another dialog whose part is still loading
// (lazyOpen in dashboard/shell-core.js) ends up in that dialog's field. None of it reaches the page: letters there are
// shortcuts, so "sam" snoozed the picked to-do. When the part can't load, the letters are dropped and the shortcuts
// work again. Served as the Machine does, each part in a file of its own, here held back. Made-up data.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
const {chromium}=await import('./browser.mjs');

const [first,parts]=JSON.parse(execFileSync('python3',['-c','import sys,json;sys.path.insert(0,sys.argv[1]);import dashboard_parts as d;'+
 'print(json.dumps(d.assemble_split()))',fileURLToPath(new URL('..',import.meta.url))],{encoding:'utf8',maxBuffer:1<<26}));
const names=Object.fromEntries(Object.keys(parts).map(g=>[g,`lazy-${g}.js`])),cut=first.lastIndexOf('<script>\n');
const page=(first.slice(0,cut)+`<script>self.LAZY_FILES=${JSON.stringify(names)}</script>\n`+first.slice(cut))
 .replaceAll('__BASE__','/').replaceAll('__CSRF__','').replaceAll('__UI_VERSION__','v1').replaceAll('__CACHE_SCOPE__','');
const now=new Date().toISOString(),ID='1234567890abcdef';
const state={suggestions:[{id:ID,title:'Send Sam the climbing dates',body:'Sam asked.',status:'pending',scope:'work',created_at:now,event_ids:[1]}],
 connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],fleet:{on:false}};
const posts=[],errors=[];let held='',refuse=false,release=()=>{},gate=Promise.resolve();
const hold=group=>{held=group;gate=new Promise(r=>release=r)};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname;
 res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(page);return}
 const lazy=path.match(/^\/lazy-(\w+)\.js$/)?.[1];
 if(lazy){if(lazy===held){await gate;if(refuse){res.statusCode=404;res.end();return}}res.setHeader('Content-Type','text/javascript');res.end(parts[lazy]);return}
 if(path==='/api/status'){res.end(JSON.stringify(state));return}
 if(path==='/api/events'){res.end('[]');return}
 if(path==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='decide'||r.action==='card_chat')posts.push(r)}
 res.statusCode=path.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';let browser;
const open=async group=>{hold(group);const context=await browser.newContext({viewport:{width:1440,height:900},serviceWorkers:'block'}),p=await context.newPage();
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 p.on('pageerror',e=>errors.push(group+': '+e.message));
 await p.goto(base);await p.locator('#task-'+ID).waitFor();return p};
const pick=p=>p.evaluate(i=>kbPick(document.getElementById('task-'+i)),ID);
const dialogs=p=>p.evaluate(()=>[...document.querySelectorAll('dialog[open]')].map(d=>d.id));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // [the part, how it's opened, the dialog, its field]; with a to-do picked, so S, D and E would act on it
 const ways=[['palette',p=>p.keyboard.press('Control+k'),'palette','#pal-q'],['palacts',p=>p.keyboard.press('Control+k'),'palette','#pal-q'],
  ['palette',p=>p.locator('#side-find').press('q'),'palette','#pal-q','q'],
  ['newtodo',p=>p.keyboard.press('n'),'new-card','#nc-text'],['newtodo',p=>p.locator('#side-new').click(),'new-card','#nc-text'],
  ['help',p=>p.evaluate(()=>document.querySelector('#open-help').click()),'help-panel','#help-q']];
 for(const [group,go,dialog,field,before=''] of ways){const p=await open(group);
  await pick(p);assert.equal(await p.evaluate(()=>kbCtx().id),ID,'the to-do is picked');
  await go(p);await p.keyboard.type('sam dex',{delay:15});await p.keyboard.press('Backspace');await p.keyboard.press('Enter');await p.keyboard.press('Escape');
  assert.deepEqual(await dialogs(p),[],group+': nothing opened yet');
  release();await p.locator(`#${dialog}[open]`).waitFor();
  await p.waitForFunction(([f,v])=>document.querySelector(f).value===v,[field,before+'sam de']);
  // and typing goes on there
  await p.keyboard.type('r');assert.equal(await p.locator(field).inputValue(),before+'sam der');
  assert.deepEqual(await dialogs(p),[dialog]);assert.deepEqual(posts,[]);await p.context().close()}
 // Snooze has no field: what was typed is dropped, the to-do stays as it was
 {const p=await open('snooze');await pick(p);await p.keyboard.press('s');await p.keyboard.type('dn');
  release();await p.locator('#snooze-dialog[open]').waitFor();assert.deepEqual(await dialogs(p),['snooze-dialog']);assert.deepEqual(posts,[]);await p.context().close()}
 // The part can't load: it says so, the letters do nothing, and after that the shortcuts work
 {refuse=true;const p=await open('palette');await pick(p);await p.keyboard.press('Control+k');await p.keyboard.type('sd');
  release();await p.locator('#toast.show.error',{hasText:'Offline.'}).waitFor();assert.deepEqual(await dialogs(p),[]);assert.deepEqual(posts,[]);
  await p.keyboard.press('n');await p.locator('#new-card[open]').waitFor();refuse=false;await p.context().close()}
 assert.deepEqual(errors,[]);
 console.log('ok typed while opening');
}finally{await browser?.close();server.close()}
