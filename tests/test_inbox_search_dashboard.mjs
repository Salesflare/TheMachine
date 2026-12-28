import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {mkdirSync,readFileSync,writeFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {chromium} from './browser.mjs';

const root=new URL('../',import.meta.url),dashboard=await dashboardPage(),shots=process.env.INBOX_SEARCH_SHOTS;
const run=spawnSync(process.env.PYTHON||'python3',['-c',`import sys,tempfile
sys.path.insert(0,'tests')
from test_inbox_search import browser_fixture
with tempfile.TemporaryDirectory() as d: print(browser_fixture(d))`],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),[quiet,old,last,garden]=data.ids,empty={names:[],messages:[],elsewhere:false};
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',date_locale:'en-US',languages:{en:'English'}}};
let pending,answerLate,requests=0,loads=0;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/inbox'){
  if(q.has('event'))return json({row:data.page.items.find(r=>r.id===+q.get('event'))});
  if(!q.has('q')){loads++;return json(q.get('cursor')!=='0'?{items:[],next:null}:data.page)}
  requests++;
  const term=q.get('q');if(term==='late'){pending?.();await new Promise(ok=>{answerLate=ok});return json(data.search.evo)}
  if(q.get('channel')==='whatsapp'&&term==='cobalt')return json({...empty,elsewhere:true});
  if(term==='scroll')return json({...empty,names:[...Array.from({length:18},(_,i)=>({...data.page.items[0],id:10000+i,thread:'fixture-'+i,who:'Workshop '+(i+1)})),data.page.items.find(r=>r.id===last)]});
  return json(data.search[term.toLowerCase()]||empty)
 }
 if(url.pathname==='/api/originals')return json(data.originals[q.get('event')]||{originals:[]});
 if(url.pathname==='/api/action'){
  const chunks=[];for await(const c of req)chunks.push(c);
  const {action,args}=JSON.parse(Buffer.concat(chunks));
  if(action==='inbox_change')return json({status:args.choice==='reopen'?'open':'done'});
  return json({})
 }
 if(url.pathname==='/api/email')return json({html:''});
 if(url.pathname.startsWith('/brand/')){
  const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/),
   path={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
  try{const f=mark?new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url):new URL('../brand/'+(path||url.pathname.slice(7)),import.meta.url);
   const buf=readFileSync(f);res.setHeader('Content-Type',mark?'image/svg+xml':path?.endsWith('woff2')?'font/woff2':'image/png');return res.end(buf)
  }catch{res.statusCode=404;return res.end()}
 }
 return json({})
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const url=`http://127.0.0.1:${server.address().port}/`;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 if(shots)mkdirSync(shots,{recursive:true});
 for(const [width,height,theme] of shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[1440,700,'dark']]:[[390,844,'light'],[1440,900,'dark']]){
  const phone=width<900,c=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,colorScheme:theme,locale:'en-US',timezoneId:'UTC',reducedMotion:'reduce'});
  await c.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await c.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(url+'#conversations');await page.locator('#ib-list .ib-row').first().waitFor();
  const toggle=page.locator('.ib-search-toggle'),field=page.locator('#ib-search input'),list=page.locator('#ib-list'),
   rows=list.locator('.ib-row'),row=id=>list.locator(`[data-ib-event="${id}"]`);
  const snap=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/${width}x${height}-${theme}-${name}.png`})}};
  const before=(await rows.first().boundingBox()).y;
  await snap('before');
  await toggle.click();await field.waitFor();
  assert.ok(await field.evaluate(e=>document.activeElement===e));
  assert.equal((await rows.first().boundingBox()).y,before,'opening search keeps the list edge');
  await snap('empty-field');
  await field.pressSequentially('jk/');assert.equal(await field.inputValue(),'jk/');assert.equal(await page.locator('#palette[open]').count(),0);
  await field.fill('jujube');await list.getByText('Conversations',{exact:true}).waitFor();
  await list.getByText('Messages',{exact:true}).waitFor();
  assert.equal(await rows.count(),4);
  assert.equal(await row(last).locator('strong').innerText(),'jujube');
  assert.match(await row(last).locator('.ib-what').innerText(),/^We put the jujube/);
  assert.equal(await row(last).getAttribute('data-ib-hit'),String(old));
  await row(last).locator('..').getByText('Marked done').waitFor();await snap('grouped-done');
  if(shots)writeFileSync(`${shots}/${width}x${height}-${theme}-boxes.json`,JSON.stringify(await page.evaluate(()=>{
   const bounds=s=>{const {x,y,width,height}=document.querySelector(s).getBoundingClientRect();return {x,y,width,height}};
   return {toggle:bounds('.ib-search-toggle'),icon:bounds('.ib-search-toggle svg'),channel:bounds('.ib-channel'),
    field:bounds('#ib-search input'),close:bounds('#ib-search button'),row:bounds('.ib-row'),
    done:bounds('.ib-event'),photo:bounds('.ib-src')}
  })));
  const y=await list.evaluate(e=>e.getBoundingClientRect().y);
  await field.press('ArrowDown');assert.ok(await row(quiet).evaluate(e=>document.activeElement===e));
  // This fixture's mail has no reply transport. The reader opens the older message itself.
  await row(last).evaluate(e=>e.removeAttribute('data-ib-reply'));
  await row(last).click();
  const dialog=page.locator('#email-dialog[open]');await dialog.waitFor();
  assert.match(await dialog.innerText(),/jujube samples/);
  if(phone)await page.goBack();else await dialog.evaluate(d=>d.close());
  await dialog.waitFor({state:'hidden'});
  assert.equal(await field.inputValue(),'jujube');assert.equal(await rows.count(),4);
  assert.equal(await list.evaluate(e=>e.getBoundingClientRect().y),y);
  const was=loads;await page.evaluate(()=>self.ibFresh?.());assert.equal(loads,was);
  const started=new Promise(ok=>{pending=ok});
  await field.fill('late');await started;
  await list.getByText('Looking…',{exact:true}).waitFor();
  await field.fill('nope');await list.getByText('Nothing matches.',{exact:true}).waitFor();
  answerLate();await snap('nothing-found');
  assert.equal(await rows.count(),0);
  // A search that fails: Try again is a button, and works
  await page.route('**/api/inbox?*',route=>route.fulfill({status:500,contentType:'application/json',body:'{"error":"Busy"}'}));
  await field.fill('jujube');const again=list.getByRole('button',{name:'Couldn’t load. Try again'});await again.waitFor();
  await page.unroute('**/api/inbox?*');await again.click();await row(last).locator('..').getByRole('button',{name:'Reopen'}).evaluate(el=>el.click());
  await row(last).locator('..').getByRole('button',{name:'Mark done'}).waitFor({state:'attached'});
  assert.equal(await rows.count(),4);
  if(phone){
   await field.fill('scroll');await page.waitForFunction(()=>document.querySelectorAll('#ib-list .ib-row').length===19);
   await row(last).evaluate(el=>{el.removeAttribute('data-ib-reply');el.scrollIntoView({block:'center'})});
   const offset=await page.evaluate(()=>scrollY);assert.ok(offset>0);
   await row(last).click();await dialog.waitFor();await page.goBack();await dialog.waitFor({state:'hidden'});
   assert.equal(await page.evaluate(()=>scrollY),offset,'Back restores the scrolled search results');
  }
  await page.locator('.ib-channel').selectOption('whatsapp');await field.fill('cobalt');
  await list.getByRole('link',{name:'Search everywhere'}).click();await row(last).waitFor();
  assert.equal(await page.locator('.ib-channel').inputValue(),'');
  await c.setOffline(true);const sent=requests;await field.fill('evo');await row(quiet).waitFor();
  await page.getByText('Offline.',{exact:true}).first().waitFor();assert.equal(requests,sent);
  await c.setOffline(false);
  await field.press('Escape');assert.equal(await field.inputValue(),'');
  await field.press('Escape');await field.waitFor({state:'detached'});
  assert.ok(await toggle.evaluate(e=>document.activeElement===e));
  await toggle.click();await page.getByRole('button',{name:'Close search'}).click();await field.waitFor({state:'detached'});
  assert.deepEqual(errors,[]);
  await c.close()
 }
 assert.ok(requests>0);
 console.log('inbox search dashboard ok')
}finally{answerLate?.();await browser?.close();server.close()}
