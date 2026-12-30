import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Every Graph header (person, organization, project, board), in view and edit mode, on a phone and a desktop: a record's
// name can wrap on a phone, as can a person's name in desktop view. A long single-line name ends in an ellipsis with the
// full name on hover. Actions stay clear of the name; while editing only Cancel and Save show. HEADERS_SHOT=<dir> takes screenshots.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const LONG={person:'Maximiliane Konstantinopoulou-Vandenberghe',org:'Internationale Vereniging voor Duurzame Materiaalwetenschappen',project:'Battery materials rollout for the second production line',board:'Enterprise partnerships and strategic accounts'};
const node=(kind,id,name,extra={})=>({id,kind,name,strength:2,last_at:day(1),signals:3,ids:[],links:[],recent:[],around:[],open:{},...extra});
const nodes=(long,mobile)=>({
 'org:umicore.example':node('org','org:umicore.example',long?LONG.org:'Umicore',{about:'Materials technology, 10001+ people',profile:{website:'https://umicore.example',industry:'Materials',location:'Brussels'}}),
 'person:a':node('person','person:a',long?LONG.person+(mobile?'':' Elmsworth-Ravensmere Ashgrove-Fenwick'):'Ada Lovelace',{org:'org:umicore.example',org_name:'Umicore',profile:{title:'Head of procurement'}}),
 'project:1':node('project','project:1',long?LONG.project:'Umicore',{project:{node_id:'project:1',name:long?LONG.project:'Umicore',board_id:1,stage:'Demo',org:'umicore.example',value:12000,notes:'',people:[],archived:false,outcome:null},board:{board:'Sales',stage:'Demo',moves:[]}})});
const stages=[{name:'Discovery'},{name:'Demo'},{name:'Won'},{name:'Stalled or declined',side:true}];
const boards=long=>[{id:1,name:long?LONG.board:'Sales',stages,default:true,stuck:0,maybes:[],projects:[{id:'project:1',name:'Umicore',stage:'Demo',by:'owner',at:day(1),days:1,no_reply_days:0,org:{name:'Umicore',logo:null}}]}];
let long=false,mobile=false;
const brand={'/brand/avatar.png':['app-icon-192.png','image/png'],'/brand/sans.woff2':['fonts/inter-latin.woff2','font/woff2'],
 '/brand/serif.woff2':['fonts/source-serif-4-latin.woff2','font/woff2']};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');res.end(JSON.stringify(n?nodes(long,mobile)[n]:{projects:[],people:[],quiet:[],new:[],orgs:[],whos:[],boards:boards(long),person_names:[],project_names:[]}));return}
 if(brand[url.pathname]){const [file,type]=brand[url.pathname];res.setHeader('Content-Type',type);res.end(await readFile(new URL('../brand/'+file,import.meta.url)));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',shotDir=process.env.HEADERS_SHOT,errors=[];let browser;
const shot=async(page,name)=>{if(shotDir)await page.screenshot({path:`${shotDir}/${name}.png`})};
// The name's box: one line tall, and whether it shows whole. The actions' visible buttons, and that none covers the name.
// Again when the page drew itself anew just then: what was found is no longer on it.
const measure=async(page,sel)=>{for(let n=0;;n++){const m=await measured(page,sel);if(m||n>50)return m;await page.waitForTimeout(50)}};
const measured=(page,sel)=>page.locator(sel).evaluate(h=>{if(!h.isConnected)return null;const cs=getComputedStyle(h),line=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.3,r=h.getBoundingClientRect();
 const row=h.closest('.name-row,.board-head'),acts=[...(row?.querySelectorAll('.org-actions>button,.org-actions>details>summary,.board-menu>summary')||[])].filter(b=>b.checkVisibility());
 const hit=acts.find(b=>{const q=b.getBoundingClientRect();return q.left<r.right-1&&q.right>r.left+1&&q.top<r.bottom-1&&q.bottom>r.top+1});
 return {lines:Math.round(r.height/line),whole:h.scrollWidth<=h.clientWidth+1,ellipsis:cs.textOverflow==='ellipsis',title:h.title,text:h.textContent,acts:acts.map(b=>b.textContent.trim()||b.getAttribute('aria-label')),covered:hit?.textContent.trim()||'',wide:document.documentElement.scrollWidth>innerWidth}});
// When the name wraps, it should remain whole. Otherwise only a long name may be truncated.
const check=(m,where,{whole,two})=>{if(two)assert.ok(m.lines<=3&&m.whole,`${where}: the name wraps, whole ${JSON.stringify(m)}`);else assert.equal(m.lines,1,`${where}: the name is on one line ${JSON.stringify(m)}`);assert.ok(!m.covered,`${where}: ${m.covered} covers the name`);assert.ok(!m.wide,`${where}: wider than the screen`);
 if(whole)assert.ok(m.whole,`${where}: "${m.text}" shows whole ${JSON.stringify(m)}`);else assert.ok(m.whole||m.ellipsis&&m.title===m.text,`${where}: a cut name ends in an ellipsis with the full name on hover ${JSON.stringify(m)}`)};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900],[1440,700]])for(const isLong of [false,true]){long=isLong;mobile=width<600;
  const tag=`${height===700?'1440x700':width}${isLong?'-long':''}`;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(tag+': '+e.message));await page.goto(base);await page.waitForFunction(()=>typeof people==='function');
  await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());await page.locator('#people-view').waitFor({state:'attached'});
  const whole=!isLong;
  // Board header
  await page.evaluate(()=>document.querySelector('[data-graph-sub="projects"]').click());await page.locator('#people-view .proj-board:not([hidden]) .board-title').waitFor();
  await page.evaluate(()=>document.fonts.ready);
  let m=await measure(page,'#people-view .board-title');check(m,`board ${tag}`,{whole});await shot(page,`board-${tag}`);
  // Organization: view, then edit (New project goes; only Cancel and Save)
  await page.evaluate(()=>people('org:umicore.example'));await page.locator('#people-view .org-page').waitFor();
  const org='#people-view .org-page>.name-row h3';
  assert.equal(await page.locator('.graph-crumbs [data-crumb]:not([data-crumb=""])').textContent(),'Organizations',`an organization opened from Projects is under Organizations ${tag}`);
  m=await measure(page,org);check(m,`org view ${tag}`,{whole,two:mobile||isLong});assert.deepEqual(m.acts,['New project','Edit','More for this organization'],`org view actions ${tag}`);await shot(page,`org-view-${tag}`);
  await page.locator('#people-view [data-org-edit]').click();await page.locator('#people-view .org-editing').waitFor();
  m=await measure(page,org);check(m,`org edit ${tag}`,{whole,two:mobile});assert.deepEqual(m.acts,['Cancel','Save'],`org edit: only Cancel and Save ${tag}`);await shot(page,`org-edit-${tag}`);
  // Person: view, then edit
  await page.evaluate(()=>people('person:a'));await page.locator('#people-view .person-page:not(.org-page)').waitFor();
  const per='#people-view .person-page>.name-row h3';
  assert.equal(await page.locator('.graph-crumbs [data-crumb]:not([data-crumb=""])').textContent(),'People',`person title ${tag}`);
  m=await measure(page,per);check(m,`person view ${tag}`,{whole,two:mobile||isLong});assert.deepEqual(m.acts,['Edit','More for this person'],`person view actions ${tag}`);await shot(page,`person-view-${tag}`);
  await page.locator('#people-view [data-org-edit]').click();await page.locator('#people-view .org-editing').waitFor();
  await shot(page,`person-edit-${tag}`);m=await measure(page,per);check(m,`person edit ${tag}`,{whole,two:mobile});
  if(!mobile&&isLong)assert.ok(!m.whole,`person edit ${tag}: the name needs the ellipsis`);
  assert.deepEqual(m.acts,['Cancel','Save'],`person edit: only Cancel and Save ${tag}`);
  // Project page (edits in a dialog, whose title is not the name)
  await page.evaluate(()=>people('project:1'));await page.locator('#people-view .graph-detail [data-proj-edit]').first().waitFor();
  assert.equal(await page.locator('.graph-crumbs [data-crumb]:not([data-crumb=""])').textContent(),'Projects',`project title ${tag}`);
  m=await measure(page,'#people-view .graph-detail>.name-row h3');check(m,`project view ${tag}`,{whole,two:mobile||isLong});assert.deepEqual(m.acts,['Edit','More for this project'],`project actions ${tag}`);await shot(page,`project-view-${tag}`);
  await page.locator('#people-view .graph-detail>.name-row [data-proj-edit]').click();await page.locator('#project-dialog[open]').waitFor();await shot(page,`project-edit-${tag}`);
  await page.keyboard.press('Escape');await page.locator('#project-dialog[open]').waitFor({state:'detached'});
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('graph headers: names fit without covering the actions, only Cancel and Save while editing');
}finally{await browser?.close();server.close()}
