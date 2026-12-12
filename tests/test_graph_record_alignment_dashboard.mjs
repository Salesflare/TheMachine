import assert from 'node:assert/strict';
import {readFileSync, writeFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
import {inkIn} from './ink_audit.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(),shots=process.env.GRAPH_RECORD_SHOTS;
const raw='https://www.linkedin.com/in/ACoAAExample_ID-for-test/?trk=example';
const vanity='https://www.linkedin.com/in/riley-example/?trk=example';
const at='2026-12-07T14:00:00Z';
const record=(id,kind,name,extra={})=>({id,kind,name,ids:[],links:[],last_at:at,strength:2,signals:3,
 open:{known:[{id:1,text:'Prefers a written agenda before a meeting.'}]},keep_private:false,shared_with_team:true,
 recent:[{id:1,kind:'gmail.message',occurred_at:at,title:'Workshop agenda',preview:'Here is the outline.',share:{share:'only_you',why:'Private thread.'}},
  {id:2,kind:'calendar.event',occurred_at:'2026-12-07T13:00:00Z',title:'Planning call',preview:'Discuss next steps.'}],...extra});
const project=record('project:1','project','Workshop',{project:{node_id:'project:1',name:'Workshop'}});
const org=record('org:studio.example','org','Example Studio',{profile:{website:'https://studio.example'},about:'Design studio'});
const person=record('email:riley@studio.example','person','Riley Example',{role:'collaborator',side:'work',
 profile:{title:'Studio lead',company:org.name,location:'Portland, Oregon',linkedin_url:raw,linkedin_since:'2024-05-01'},
 emails:[{value:'riley@studio.example'}],phones:[{value:'+12025550143'}],links:[project],
 invite:{email:'riley@studio.example'},owners:[{id:'other',name:'Morgan Example'}],tags:['Partner']});
const nodes={[person.id]:person,[project.id]:project,[org.id]:org,'person:vanity':record('person:vanity','person','Public Handle',{profile:{linkedin_url:vanity}})};
const state={suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],fleet:{on:true,fleets:[]}};
const brand={'/brand/avatar.png':['app-icon-192.png','image/png'],'/brand/sans.woff2':['fonts/inter-latin.woff2','font/woff2'],
 '/brand/serif.woff2':['fonts/source-serif-4-latin.woff2','font/woff2']};
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');
 const send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)},json=body=>send('application/json',JSON.stringify(body));
 if(url.pathname==='/')return send('text/html',dashboard);
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');return json(n?nodes[n]:{people:[person],projects:[project],orgs:[org],quiet:[],new:[],boards:[]})}
 const logo=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+\.svg)$/);
 if(logo)return send('image/svg+xml',readFileSync(new URL('../dashboard/logos/mono/'+logo[1],import.meta.url)));
 if(brand[url.pathname]){const [file,type]=brand[url.pathname];return send(type,readFileSync(new URL('../brand/'+file,import.meta.url)))}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;return res.end()}
 json({});
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const base=`http://127.0.0.1:${server.address().port}/`,errors=[];
async function menuInk(menu,path){
 await menu.scrollIntoViewIfNeeded();
 const {x,y,width,height}=await menu.boundingBox(),r={x:x-2,y:y+4,w:width+4,h:height-8};
 const clip={x:r.x,y:r.y,width:r.w,height:r.h};
 const [ink]=await inkIn(menu.page(),clip,[r]);
 assert.ok(ink&&ink.w>10&&ink.h>1,'the three dots were drawn');
 if(path)await menu.page().screenshot({path,clip});
 return ink;
}
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[1414,900],[390,844]])for(const scheme of ['light','dark']){
  const mobile=width===390,tag=`${width}x${height}-${scheme}`;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',
   isMobile:mobile,hasTouch:mobile,deviceScaleFactor:3});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',error=>errors.push(error.message));
  await page.clock.setFixedTime(new Date('2026-12-08T13:00:00Z'));
  await page.goto(base+'#graph=people');
  await page.locator('#people-view .person-item button.node').first().click();
  await page.locator('.graph-event[data-event="2"]').waitFor();
  await page.evaluate(()=>document.fonts.ready);
  await quiet(page);
  const m=await page.evaluate(()=>{const $=s=>document.querySelector('#people-view '+s),many=s=>[...document.querySelectorAll('#people-view '+s)];
   const box=el=>{const r=el.getBoundingClientRect();return {left:r.left,right:r.right,top:r.top,bottom:r.bottom,height:r.height,y:r.y+r.height/2}};
   const b=s=>box($(s)),boxes=s=>many(s).filter(e=>e.checkVisibility()).map(box);
   return {card:b('.graph-detail'),line:b('.person-contact'),avatar:b('.name-row .pic-edit'),name:b('.person-head'),actions:boxes('.org-actions>button, #people-view .org-actions summary'),
    sections:boxes('.person-rel, #people-view .detail-section>h4, #people-view .graph-links>button:first-child, #people-view .detail-fleet-ask>button'),
    rows:many('.kv:has(.acts)').map(row=>{const val=row.querySelector('.v'),r=document.createRange();r.selectNodeContents(val);
     return {key:row.querySelector('.k').textContent,value:box(val),line:box(r),action:box(row.querySelector('.acts'))}}),
    owner:b('[data-owner-pick]'),tag:b('.tag-add input'),privacy:b('[data-keep-private]'),known:b('.graph-known-head h2'),add:b('.known-add'),
    factMenu:b('.graph-known summary'),timeline:b('.graph-timeline h2'),share:b('.ge-head .share-chip'),
    times:boxes('.ge-head time'),icon:b('[data-event="2"] .icon'),eventTitle:b('[data-event="2"] h4'),
    wide:document.documentElement.scrollWidth>innerWidth};
  });
  if(shots){await page.screenshot({path:`${shots}/viewport-${tag}.png`});
   await page.screenshot({path:`${shots}/full-${tag}.png`,fullPage:true});writeFileSync(`${shots}/boxes-${tag}.json`,JSON.stringify(m,null,2))}
  const near=(a,b,label)=>assert.ok(Math.abs(a-b)<=1,`${tag} ${label}: ${a} vs ${b}`);
  const dots=async(menu,label,edge)=>{
   const ink=await menuInk(menu,shots&&`${shots}/dots-${label}-${tag}.png`);
   near(ink.right,edge,`${label} dots ink at the right edge`);
   if(shots)console.log(tag,label,'menu ink right:',ink.right,'edge:',edge);
  };
  assert.equal(m.actions.length,2);
  for(const a of m.actions)near(a.y,m.name.y,'header action center');
  near(m.actions.at(-1).right,m.line.right,'header actions right');
  near(m.avatar.y,m.name.y,'avatar and name center');
  for(const s of m.sections)near(s.left,m.avatar.left,'section left');
  const network=m.rows.find(row=>row.key==='Network'),email=m.rows.find(row=>row.key==='Email');
  near(network.line.left,email.value.left,'Network status starts in the value column');
  for(const row of m.rows){near(row.action.right,m.line.right,`${row.key} action right`);
   if(mobile&&row===network)assert.ok(row.action.top>=row.value.bottom,`${tag}: the invite sits below the status`);
   else near(row.action.y,row.value.y,`${row.key} action center`)}
  near(m.owner.height,m.tag.height,'compact Owner and Tags heights');
  for(const s of [m.privacy,m.known,m.timeline,m.icon])near(s.left,m.card.left,'outer left');
  for(const s of [m.add,m.factMenu,...m.times])near(s.right,m.card.right,'outer right');
  near(m.icon.y,m.eventTitle.y,'timeline icon and title center');
  near(m.share.y,m.times[0].y,'Only you pill and time center');
  assert.ok(m.share.right<m.times[0].left,`${tag}: sharing pill leaves the time on the right`);
  assert.ok(!m.wide,`${tag}: no horizontal page overflow`);
  await dots(page.locator('.org-actions summary'),'person',m.rows[0].action.right);
  await dots(page.locator('.graph-known summary'),'fact',m.add.right);
  await page.evaluate(()=>scrollTo(0,0));
  const linkedIn=page.locator('.person-contact a[href*="linkedin.com"]');
  assert.equal(await linkedIn.textContent(),'LinkedIn profile ↗');
  assert.equal(await linkedIn.getAttribute('href'),raw);
  await page.locator('[data-org-edit]').click();
  const input=page.locator('input[name="linkedin_url"]');
  assert.equal(await input.inputValue(),'LinkedIn profile');
  assert.equal(await input.evaluate(el=>personChanged(el.form).linkedin_url),undefined,'editing leaves the destination intact');
  await input.fill('');
  assert.equal(await input.evaluate(el=>personChanged(el.form).linkedin_url),'','the field can still be cleared');
  await page.locator('[data-org-cancel]').click();
  await page.evaluate(id=>people(id),'person:vanity');
  await linkedIn.waitFor();
  assert.equal(await linkedIn.textContent(),'riley-example ↗');
  assert.equal(await linkedIn.getAttribute('href'),vanity);
  for(const [id,kind] of [[org.id,'organization'],[project.id,'project']]){
   await page.evaluate(id=>people(id),id);
   const header=page.locator('.graph-detail .name-row');
   await header.locator('h3',{hasText:nodes[id].name}).waitFor();
   const edit=await header.locator('[data-org-edit],[data-proj-edit]').boundingBox(),menu=await header.locator('summary').boundingBox();
   near(edit.y+edit.height/2,menu.y+menu.height/2,`${kind} Edit and menu center`);
   const card=await page.locator('.graph-detail').boundingBox(),add=await page.locator('.known-add').boundingBox();
   near(add.x+add.width,card.x+card.width,`${kind} outer right`);
   await dots(header.locator('summary'),kind,menu.x+menu.width);
   await dots(page.locator('.graph-known summary'),kind+'-fact',add.x+add.width);
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('Graph record alignment and LinkedIn labels');
}finally{await browser?.close();server.close()}
