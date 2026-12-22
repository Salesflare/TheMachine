import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {existsSync, readFileSync} from 'node:fs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Same person? and Same organization?, tapped through fast: Merge on one row, then the next, while the Machine is still
// saving the first. Every redraw in between (the first answer's, a poll's) came from a Machine that hadn't stored the
// later answers yet, so tapped pairs came back with their buttons. A slow Machine here: each answer is stored only when
// its reply goes out. On a phone and a desktop.
// An answered pair says Merged. for a moment and then leaves the list; the list goes with its last pair. Answered pairs
// used to stay for as long as the dashboard was open, with a count of 0 over rows that only said Merged.: People opened
// from the menu is a quiet refresh, which kept every answered row. A late list that still has a merged pair (a slow
// rebuild) never brings it back, not even after leaving People and coming back.
// The pairs wait behind one line at the top of the list, "4 possible doubles" with Review, which opens them in place.
// SAME_SHOT=<dir> writes screenshots of the line, the opened list, right after a Merge, after the merged pairs left, and after the last one, light and dark.
const dashboard=await dashboardPage(),shotDir=process.env.SAME_SHOT;
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const node=(kind,id,name,extra={})=>({id,kind,name,strength:2,last_at:day(1),signals:3,ids:[],links:[],recent:[],around:[],open:{},...extra});
const person=(i,domain)=>node('person','person:p'+i+domain,['Ann Lee','Bo Ray','Cleo Park','Dev Shah'][i],{ids:['email:p'+i+'@'+domain+'.example']});
const org=(i,domain)=>node('org','org:'+domain+i+'.example',['Brightline','Copperleaf','Driftwood','Evergreen'][i],{domain:domain+i+'.example'});
// The lists under the pairs, for the shots: people and organizations the Graph has
const rows={people:['Femi Okafor','Gus Lind','Hana Mori','Ida Berg','Jon Vik'].map((name,i)=>node('person','person:r'+i,name,{ids:['email:r'+i+'@client.example']})),
 orgs:['Fieldstone','Greywater','Harborview','Ironbark','Juniper'].map((name,i)=>node('org','org:r'+i+'.example',name,{domain:'r'+i+'.example'}))};
let state,calls;
const reset=()=>{calls=[];state={people:[0,1,2,3].map(i=>({a:person(i,'one'),b:person(i,'two'),why:'Same name'})),
 orgs:[0,1,2,3].map(i=>({a:org(i,'one'),b:org(i,'two'),why:'Same name'}))}};
const pause=ms=>new Promise(r=>setTimeout(r,ms));
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){const b=JSON.parse(body);if(b.action!=='todo_ready')calls.push(b);await pause(700);  // stored when the reply goes
  if(b.action==='graph_same')state.people=state.people.filter(s=>!(s.a.id===b.args.a&&s.b.id===b.args.b));
  if(b.action==='graph_org_merge')state.orgs=state.orgs.filter(s=>s.b.id!==b.args.node_id);
  res.end(JSON.stringify(b.action==='graph_org_merge'?{node_id:b.args.into}:{ok:true}));return}
 if(url.pathname==='/api/graph/list'){const items=shotDir&&rows[url.searchParams.get('list')]||[];res.end(JSON.stringify({items,next:null,total:items.length}));return}
 if(url.pathname==='/api/graph'){const n=shotDir?5:0;res.end(JSON.stringify({list_counts:{people:n,quiet:0,new:0,work:0,personal:0,orgs:n,warmup:0,projects:0,projects_done:0},counts:{},
  people:[],orgs:[],projects:[],boards:[],owners:[],same_person:state.people,org_doubles:state.orgs,person_names:[],project_names:[]}));return}
 const pic=/^\/brand\/([\w-]+\.(?:png|webp))$/.exec(url.pathname)?.[1];  // the page's own pictures, for the shots
 if(pic){const file=new URL('../brand/'+(pic==='avatar.png'?'app-icon-192.png':pic),import.meta.url);if(existsSync(file)){res.setHeader('Content-Type',pic.endsWith('.png')?'image/png':'image/webp');res.end(readFileSync(file));return}}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
const until=async(test,what)=>{for(const end=Date.now()+20000;!test()&&Date.now()<end;)await pause(50);assert.ok(test(),what)};
// Watches the list from inside the page: a tapped pair with its buttons again, or the last row (never tapped) moving
const watch=(page,buttons)=>page.evaluate(sel=>{window.seen={back:[],moved:[]};const last=()=>document.querySelector(sel.last)?.closest('.same-pair')?.getBoundingClientRect().top;
 const top=last(),gone=new Set();window.seenStop=setInterval(()=>{for(const b of sel.tapped){const on=document.querySelector(b)?.checkVisibility();if(!on)gone.add(b);else if(gone.has(b))seen.back.push(b)}
  const now=last();if(now===undefined||Math.abs(now-top)>1)seen.moved.push(now)},15)},buttons);
const seen=async page=>page.evaluate(()=>{clearInterval(seenStop);return {back:[...new Set(seen.back)],moved:seen.moved.length}});
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440])for(const scheme of shotDir?['light','dark']:['light']){const mobile=width<600,tag=String(width);
  const context=await browser.newContext({viewport:{width,height:844},isMobile:mobile,hasTouch:mobile,locale:'en-GB',colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(tag+': '+e.message));page.on('dialog',d=>d.accept());
  const press=l=>mobile?l.tap():l.click();
  for(const list of ['people','orgs']){reset();
   await page.goto(base);await page.waitForFunction(()=>typeof people==='function');
   await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());
   if(list==='orgs')await page.evaluate(()=>document.querySelector('[data-graph-sub="orgs"]').click());
   const panel=`#people-view [data-graph-panel="${list}"]`,pairs=state[list];
   const merge=i=>list==='people'?`${panel} [data-same="1"][data-a="${pairs[i].a.id}"]`:`${panel} [data-org-merge="${pairs[i].b.id}"]`;
   // The pairs wait behind one line at the top: 4 possible doubles, Review opens them in place
   const line=`${panel} .pairs-line`;await page.locator(line).waitFor();
   assert.equal((await page.locator(line).innerText()).replace(/\s+/g,' ').trim(),'4 possible doubles Review',`${list} ${tag}: one line`);
   assert.equal(await page.locator(`${panel} .same-pair`).first().isVisible(),false,`${list} ${tag}: the pairs wait behind the line`);
   if(shotDir)await page.screenshot({path:`${shotDir}/${list}-${tag}-${scheme}-start.png`});
   await press(page.locator(`${line} [data-pairs-open]`));
   await page.locator(merge(3)).waitFor();
   assert.equal(await page.locator(line).count(),0,`${list} ${tag}: Review opens the list in place of the line`);
   if(list==='people')assert.ok(await page.locator(`${panel} [data-same-all]`).isVisible(),`${tag}: Merge all is there once open`);
   if(shotDir)await page.screenshot({path:`${shotDir}/${list}-${tag}-${scheme}-open.png`});
   await watch(page,{tapped:[0,1,2].map(merge),last:merge(3)});
   for(const i of [0,1,2]){await press(page.locator(merge(i)));await pause(150)}  // the next tap while the last is saving
   assert.ok((await page.locator(`${panel} .pair-said`).count())>=1,`${list} ${tag}: the answer shows on the pair at once`);
   if(shotDir)await page.screenshot({path:`${shotDir}/${list}-${tag}-${scheme}-answered.png`});
   const action=list==='people'?'graph_same':'graph_org_merge';
   await until(()=>calls.filter(c=>c.action===action).length===3,list+': three merges sent');
   // A moment later the merged pairs leave by themselves; the pair still open keeps its buttons
   for(const end=Date.now()+8000;await page.locator(`${panel} .same-pair`).count()>1&&Date.now()<end;)await pause(50);
   assert.equal(await page.locator(`${panel} .same-pair`).count(),1,`${list} ${tag}: merged pairs leave the list`);
   await pause(1200);  // every reply in, and the redraws after them
   assert.equal(await page.locator(`${panel} .same-pair`).count(),1,`${list} ${tag}: a redraw brought a merged pair back`);
   assert.deepEqual((await seen(page)).back,[],`${list} ${tag}: a merged pair came back with its buttons`);
   assert.equal(await page.locator(merge(3)).count(),1);
   assert.equal(await page.locator(`${panel} .section-head .count`).first().textContent(),'1',`${list} ${tag}: the count is the open pairs`);
   if(shotDir)await page.screenshot({path:`${shotDir}/${list}-${tag}-${scheme}.png`});
   // The last one, on a Machine whose list still has it (a slow rebuild): it leaves, the heading and its count go with
   // it, and it stays gone after To-dos and back to People from the menu (a quiet refresh)
   await press(page.locator(merge(3)));await until(()=>calls.filter(c=>c.action===action).length===4,list+': the fourth merge sent');
   state[list].unshift(pairs[3]);
   for(const end=Date.now()+8000;await page.locator(`${panel} .same-pair`).count()&&Date.now()<end;)await pause(50);
   await pause(1200);  // the redraw after the reply, from the late list
   assert.equal(await page.locator(`${panel} .same-pair`).count(),0,`${list} ${tag}: the last merged pair stays`);
   assert.equal(await page.locator(`${panel} .section-head h2`).filter({hasText:/^Same/}).count(),0,`${list} ${tag}: nothing left to ask, the heading stays`);
   assert.equal(await page.locator(line).count(),0,`${list} ${tag}: nothing left to ask, the line stays`);
   if(shotDir)await page.screenshot({path:`${shotDir}/${list}-${tag}-${scheme}-last.png`});
   await page.evaluate(()=>document.querySelector('nav [data-tab="inbox"]').click());
   await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());
   if(list==='orgs')await page.evaluate(()=>document.querySelector('[data-graph-sub="orgs"]').click());
   await pause(1200);  // the quiet refresh in
   assert.equal(await page.locator(`${panel} .same-pair`).count(),0,`${list} ${tag}: a late list brought a merged pair back`);
   if(shotDir)await page.screenshot({path:`${shotDir}/${list}-${tag}-${scheme}-after.png`});
   // Once the Machine no longer lists it, the answer is forgotten: a pair that is asked again later shows its buttons
   state[list]=state[list].filter(s=>s!==pairs[3]);await page.evaluate(()=>people(null));
   state[list]=[pairs[3]];await page.evaluate(()=>people(null));
   assert.equal(await page.locator(merge(3)).count(),1,`${list} ${tag}: asked again later`);
   assert.equal((await page.locator(line).innerText()).replace(/\s+/g,' ').trim(),'1 possible double Review',`${list} ${tag}: behind the line again`)}
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('same pair taps dashboard ok');
}finally{await browser?.close();server.close()}
