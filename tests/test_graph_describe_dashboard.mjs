import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Graph's search takes a description: a name that is found asks no model; a sentence shows a row that filters by it
// (a press, or Enter), the filters come as chips that can be changed and taken off one by one, what was left out is one
// line, and Back from a person keeps them. A call that fails, no model and the Team lists leave the plain search.
const dashboard=await dashboardPage();
const node=(id,name,extra={})=>({id,kind:'person',name,strength:2,last_at:'2026-12-01T10:00:00Z',signals:3,ids:[],links:[],recent:[],around:[],open:{},...extra});
const all=[node('person:a','Ada Lovelace',{ids:['ada@globex.example']}),node('person:b','Bo Marsh',{profile:{title:'Lawyer'}})];
let asked=[],lists=[],reply={},describe=true;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid'),out=x=>res.end(JSON.stringify(x));res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return out({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
 if(url.pathname==='/api/action'){const b=JSON.parse(body);if(b.action==='graph_describe'){asked.push(b.args);if(reply===500){res.statusCode=500;return out({error:'down'})}return out(reply)}return out({ok:true})}
 if(url.pathname==='/api/graph/list'){const p=Object.fromEntries(url.searchParams);lists.push(p);const items=p.title?[all[1]]:all;return out({items,next:null,sort:p.sort,total:items.length})}
 if(url.pathname==='/api/graph'){const q=(url.searchParams.get('q')||'').toLowerCase(),n=url.searchParams.get('node');
  if(q)return out({found:all.filter(x=>q.split(' ').every(w=>JSON.stringify(x).toLowerCase().includes(w)))});
  if(n)return out(all.find(x=>x.id===n));
  return out({describe,list_counts:{people:2,quiet:1,new:0,work:1,personal:0,orgs:0,warmup:0,projects:0,projects_done:0},counts:{},people:all,orgs:[],projects:[],boards:[],owners:[],org_countries:['gb'],person_names:[],project_names:[]})}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
try{browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440]){const mobile=width<600;asked=[];lists=[];describe=true;
  const context=await browser.newContext({viewport:{width,height:844},isMobile:mobile,hasTouch:mobile,locale:'en-GB'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(width+': '+e.message));await page.goto(base+'#graph=people');
  const box=page.locator('#people-query'),row=page.locator('#people-view .describe-row'),chips=page.locator('#people-view [data-crm-edit]'),press=l=>mobile?l.tap():l.click();
  await page.locator('#people-view .graph-list article').nth(1).waitFor();assert.equal(await box.getAttribute('placeholder'),'Find or describe people');
  // A name, or an address: found at once, no row, and Enter asks no model
  for(const name of ['ada','lovelace ada','ada@globex']){await box.fill(name);await box.press('Enter');await page.locator('#people-view .graph-found article').waitFor()}
  assert.equal(await row.count(),0);assert.deepEqual(asked,[]);
  // A sentence: typing alone asks nothing, the row says what a press does, Enter does it
  const say='lawyers in London with a big salary';await box.fill(say);await row.waitFor();assert.equal(await row.textContent(),`Filter people by “${say}”`);assert.deepEqual(asked,[]);
  reply={filters:{title:'lawyer',country:'gb',last_to:'2026-09-22'},none:[{key:'city',value:'London, Londen'}],cant:['big salary'],sort:'last_old'};
  await box.press('Enter');await chips.first().waitFor();assert.deepEqual(asked,[{kind:'person',text:say}]);
  assert.deepEqual(await chips.allTextContents(),['Job title: lawyer','Country: United Kingdom','No contact since Sep 22'+(new Date().getFullYear()===2026?'':', 2026')]);
  assert.equal(await page.locator('#people-view .describe-note').textContent(),'Nothing here matches “London”. I can’t filter on “big salary”.');
  assert.equal(await box.inputValue(),'');assert.match(await page.locator('#people-view .graph-sort summary').textContent(),/^Oldest contact/);
  await page.waitForFunction(()=>document.querySelectorAll('#people-view .graph-list article').length===1);
  const got=lists.at(-1);assert.deepEqual([got.title,got.country,got.last_to,got.sort],['lawyer','gb','2026-09-22','last_old']);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  // Someone opened from the filtered list: Back returns to it as it was
  await press(page.locator('#people-view .graph-list [data-node="person:b"]').first());await page.locator('#people-view .person-page').waitFor();await page.goBack();
  await chips.first().waitFor();assert.equal(await chips.count(),3);
  // A chip opens the sheet on its field; its × takes only it off, and the line about the description goes
  await press(chips.nth(1));await page.locator('#crm-dialog[open]').waitFor();assert.equal(await page.evaluate(()=>document.activeElement.name),'country');
  assert.equal(await page.locator('#crm-form [name=last_to]').inputValue(),'2026-09-22');await press(page.locator('#crm-form [data-crm-close]').first());
  await press(page.getByRole('button',{name:'Remove Country: United Kingdom'}));await page.waitForFunction(()=>document.querySelectorAll('#people-view [data-crm-edit]').length===2);
  assert.equal(await page.locator('#people-view .describe-note').count(),0);assert.equal(await page.evaluate(()=>document.activeElement.dataset.crmFilter),'people');
  // Nothing understood, then a call that fails: the sentence stays in the field, the filters as they were
  reply={filters:{},none:[],cant:[]};await box.fill('blorf znik');await press(row);await page.getByText('That says nothing I can filter on.').waitFor();
  reply=500;await press(row);await page.getByText('Couldn’t filter by that just now. Try again.').waitFor();
  assert.equal(await box.inputValue(),'blorf znik');await box.fill('');await chips.first().waitFor();assert.equal(await chips.count(),2);
  await press(page.locator('#people-view [data-crm-clear]'));await page.waitForFunction(()=>!document.querySelector('#people-view [data-crm-edit]'));
  // Without a model: the search as it was
  describe=false;await page.reload();await page.locator('#people-view .graph-list article').first().waitFor();const n=asked.length;
  await box.fill('blorf znik');await box.press('Enter');await page.getByText('Nothing found.').waitFor();assert.equal(await row.count(),0);assert.equal(asked.length,n);
  assert.equal(await box.getAttribute('placeholder'),'Find a person');await context.close()}
 assert.deepEqual(errors,[]);console.log('ok graph describe')}
finally{await browser?.close();server.close()}
