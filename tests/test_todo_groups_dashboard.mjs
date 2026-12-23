import './noon.mjs';
import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The to-do list's groups (For you, Waiting on others, Coming back later, Promises, Done), drawn with the real page on a
// computer and on a phone, all folded and all open, and measured: an open group has no line between its head and its
// first row (cards follow, as under For you), there is exactly one line between two groups (never two), and every
// group's cards share For you's left and right edges. SHOTS=<folder> also saves a picture of each, light and dark.
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage(),SHOTS=process.env.SHOTS;
const TYPE={json:'application/json',woff2:'font/woff2',webp:'image/webp',png:'image/png',svg:'image/svg+xml'};
const ASSET={'/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2','/brand/avatar.png':'brand/app-icon-192.png'};
const now=new Date().toISOString(),soon=n=>new Date(Date.now()+864e5*n).toISOString();
const card=(id,title,more)=>({id:id.repeat(16).slice(0,16),title,body:'Ready.',status:'prepared',preparation_status:'ok',scope:'work',created_at:now,event_ids:[id.charCodeAt(0)],...more});
const cards=[card('a','Check the invoice is ready'),card('b','Answer the venue'),
 card('c','Hear back on the quote',{outcome:JSON.stringify({state:'waiting'})}),card('d','Hear back on the draft',{outcome:JSON.stringify({state:'waiting'})}),
 card('e','Renew the lease',{status:'snoozed',snoozed_until:soon(3)}),card('f','Book the room',{status:'completed',updated_at:now})];
const promises=[{id:'p1',direction:'mine',who:'Sam',what:'Send the slides',state:'open',made_at:now,check_at:soon(2)}];
const state=()=>({suggestions:cards,promises,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{for await(const _ of req);const path=new URL(req.url,'http://fixture.invalid').pathname;
 const send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard);
 if(path==='/api/status')return send(TYPE.json,JSON.stringify(state()));
 const file=ASSET[path]||(/^\/brand\/[\w.-]+$/.test(path)?path.slice(1):'');
 if(file)try{return send(TYPE[file.split('.').pop()]||'application/octet-stream',await readFile(new URL(file,ROOT)))}catch{res.statusCode=404}
 send(TYPE.json,'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));

// In the page: each group head, the lines drawn across the list (borders outside the cards), and the cards' edges
function measure(){
 const list=document.querySelector('#suggestions'),box=list.getBoundingClientRect(),lines=[];
 for(const e of list.querySelectorAll('*')){if(e.closest('article.card'))continue;const r=e.getBoundingClientRect(),s=getComputedStyle(e);
  if(!r.height||r.width<box.width/2)continue;
  for(const [side,y] of [['Top',r.top],['Bottom',r.bottom]])if(parseFloat(s['border'+side+'Width'])>0&&s['border'+side+'Style']!=='none'&&!/, 0\)$|transparent/.test(s['border'+side+'Color']))lines.push(Math.round(y))}
 const heads=[...list.querySelectorAll(':scope>.section-head[data-fold],:scope>details>summary.sec')].map(h=>{const g=h.closest('details')||h,r=h.getBoundingClientRect();
  const rows=[...(g===h?[]:g.children)].filter(c=>c!==h&&c.getClientRects().length);
  if(g===h)for(let n=h.nextElementSibling;n&&n.matches('article.card');n=n.nextElementSibling)rows.push(n);
  const first=rows[0]?.getBoundingClientRect();
  return {name:h.id,open:g===h?h.getAttribute('aria-expanded')==='true':g.open,top:Math.round(r.top),bottom:Math.round(r.bottom),left:Math.round(r.left),right:Math.round(r.right),first:first&&Math.round(first.top),
   end:Math.round((g===h?rows.at(-1)?.getBoundingClientRect().bottom:g.getBoundingClientRect().bottom)||r.bottom),
   cards:(g===h?rows:[...g.querySelectorAll('article.card')]).filter(c=>c.matches('article.card')&&c.getClientRects().length).map(c=>{const q=c.getBoundingClientRect();return [Math.round(q.left),Math.round(q.right)]})}});
 return {lines:[...new Set(lines)].sort((a,b)=>a-b),heads}}

// The page has stopped scrolling: the same place for a dozen frames in a row
const still=page=>page.evaluate(()=>new Promise(r=>{let y=scrollY,n=0;const step=()=>{n=scrollY===y?n+1:0;y=scrollY;n<12?requestAnimationFrame(step):r()};requestAnimationFrame(step)}));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,kind] of [[1280,900,'computer'],[390,844,'phone']]){
  const context=await browser.newContext({viewport:{width,height},hasTouch:kind==='phone',timezoneId:'UTC',locale:'en-US',reducedMotion:'reduce',deviceScaleFactor:SHOTS?2:1});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+(kind==='phone'?'/?phone':'/'));await page.locator('#task-aaaaaaaaaaaaaaaa').waitFor();await page.locator('#finished-head').waitFor();
  // Each group's arrow turns as it folds and opens, For you's too: its head stays the same node and its arrow animates
  await page.emulateMedia({reducedMotion:'no-preference'});
  const turned=await page.evaluate(async()=>{const out=[],frame=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
   for(const id of ['foryou',...[...document.querySelectorAll('#suggestions>details')].map(d=>d.id)])for(let i=0;i<2;i++){
    const find=()=>id==='foryou'?document.querySelector('#section-foryou'):document.getElementById(id).querySelector(':scope>summary'),head=find();head.click();await frame();
    out.push({id,same:find()===head,turns:document.getAnimations().some(a=>a.transitionProperty==='transform'&&a.effect.target===head&&a.effect.pseudoElement==='::before')});
    await new Promise(r=>setTimeout(r,250))}
   return out});
  assert.ok(turned.length>=8,JSON.stringify(turned));assert.deepEqual(turned.filter(x=>!x.same||!x.turns),[],kind);
  await page.emulateMedia({reducedMotion:'reduce'});
  for(const open of [false,true]){
   await page.evaluate(want=>{for(const d of document.querySelectorAll('#suggestions>details'))if(d.open!==want)d.querySelector(':scope>summary').click();
    const f=document.querySelector('#section-foryou');if((f.getAttribute('aria-expanded')==='true')!==want)f.click()},open);
   await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   const where=`${kind} ${open?'open':'folded'}`;
   if(SHOTS){await mkdir(SHOTS,{recursive:true});for(const c of['light','dark']){await page.emulateMedia({colorScheme:c,reducedMotion:'reduce'});await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
    await page.locator('#suggestions').screenshot({path:`${SHOTS}/${width}-${open?'open':'folded'}-${c}.png`})}await page.emulateMedia({colorScheme:'light',reducedMotion:'reduce'})}
   const m=await page.evaluate(measure);
   if(SHOTS)console.log(where,JSON.stringify(m));
   assert.ok(m.heads.length>=5,where+': every group has its head: '+JSON.stringify(m.heads.map(h=>h.name)));
   assert.ok(m.heads.every(h=>h.open===open),where+': all '+(open?'open':'folded'));
   const between=(a,b)=>m.lines.filter(y=>y>=a&&y<=b);
   for(const [i,h] of m.heads.entries()){
    if(open&&h.first!=null)assert.deepEqual(between(h.bottom-1,h.first),[],`${where}: no line under the open ${h.name} before its first row: `+JSON.stringify({h,lines:m.lines}));
    const next=m.heads[i+1];if(!next)continue;
    assert.equal(between(h.end-1,next.top+1).length,1,`${where}: one line between ${h.name} and ${next.name}: `+JSON.stringify({h,next,lines:m.lines}))}
   if(open){const edges=m.heads.flatMap(h=>h.cards),fy=m.heads.find(h=>h.name==='section-foryou').cards[0];
    assert.ok(edges.length>=6,where+': cards drawn in the open groups');
    for(const e of edges)assert.deepEqual(e,fy,`${where}: every group's cards on For you's edges: `+JSON.stringify(m.heads.map(h=>[h.name,h.left,h.cards])))}}
  // Opening a group by its heading leaves the page where it is: the heading stays under the pointer, its rows come below
  await page.setViewportSize({width,height:500});
  const head=page.locator('#section-foryou'),top=()=>head.evaluate(n=>n.getBoundingClientRect().top);
  await page.evaluate(()=>scrollTo(0,document.querySelector('#section-foryou').getBoundingClientRect().top+scrollY-200));
  for(const want of ['false','true']){const before=await top();await head.locator('h2').click();
   assert.equal(await head.getAttribute('aria-expanded'),want);await still(page);
   const moved=Math.abs(await top()-before);assert.ok(moved<1,`${kind}: the heading moved ${moved}px when For you ${want==='true'?'opened':'folded'}`)}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
