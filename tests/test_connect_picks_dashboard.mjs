import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from './dashboard-page.mjs';
import {quiet,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A setup's question with any number of answers (dashboard/connections-picks.js, onboarding.WebUI.choose_many), as Search
// Console asks it: ticks that Continue counts, Select all and none, a search field on a long list only, clicks that fill in
// while it shows without undoing a tick, the keyboard, and Change on the card. On a hosted Machine the list opens by itself
// after the sign-in; closed, Needs you and the card still ask. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const domain='Domain property, all its addresses',url='URL prefix';
const rows=(n,ready=true)=>Array.from({length:n},(_,i)=>({id:i,name:`site${i}.example`,about:i%3?domain:url,at:i%3?'':`https://site${i}.example/`,part_of:'',n:ready?(n-i)*37:null,on:true}));
const three=[{id:0,name:'acme.example',about:domain,at:'',part_of:'',n:12480,on:true},{id:2,name:'www.acme.example/help',about:url,at:'https://www.acme.example/help/',part_of:'acme.example',n:3120,on:false},{id:1,name:'garden.example',about:url,at:'https://garden.example/',part_of:'',n:0,on:false}];
const mixed=[...three.slice(0,2),{id:3,name:'shop.acme.example',about:domain,at:'',part_of:'acme.example',n:940,on:false},...rows(24).map(o=>({...o,id:o.id+4,on:o.id<20,n:o.id<20?o.n:0})),{...three[2]}];
const question=(options,more={})=>({session:'s1',state:'running',label:'Google Search Console',source:'search_console',lines:[],question:{id:7,kind:'many',prompt:'Which sites do you want to follow?',default:'',options,
 button:['Follow {} site','Follow {} sites'],count:'Clicks, last 28 days',note:'',...more},...(more.note?{reconnect:'acme-search',change:true}:{})});
const at=new Date().toISOString(),card=more=>({id:'acme-search',service:'search_console',transport:'gog-search',group:'analytics',display_name:'Google Search Console',card_title:'acme.example +2',email:'sam@acme.example',boundary:'work:Acme',last_success:at,last_sync_signals:3,sync_activity:[],failures_24h:0,read_window:{},total:84,signals_24h:3,pending:0,what:'How your sites do in Google Search: clicks, searches and pages.',connect_name:'search_console',poll_seconds:43200,scope_current:'work:Acme',scope_options:[['work:Acme','Work · Acme'],['personal:me','Personal']],picks:{label:'Sites',n:3},...more});
const MANAGE='https://app.example.org/setup';
// signed in through the control plane, no sites chosen yet
const fresh=more=>card({transport:'broker',connect_name:undefined,account_page:MANAGE+'#source-search_console',hosted_signin:'search_console',card_title:'',last_success:null,total:0,signals_24h:0,last_sync_signals:0,picks:{label:'Sites',n:0},error:'search_console_site_required',failures:1,...more});
let now,calls,connectors,hosted=false;
const server=createServer(async(req,res)=>{
 const u=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(u.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(u.pathname.startsWith('/brand/')){const {readFile}=await import('node:fs/promises');try{const body=await readFile(u.pathname.startsWith('/brand/logos/')?new URL('../dashboard/logos/'+u.pathname.slice(13),import.meta.url):brandFile(u.pathname));res.setHeader('Content-Type',u.pathname.endsWith('.svg')?'image/svg+xml':u.pathname.endsWith('.woff2')?'font/woff2':'image/png');res.end(body)}catch{res.statusCode=404;res.end()}return}
 if(u.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],...(hosted?{manage_url:MANAGE}:{})}));return}
 if(u.pathname==='/_machine/connect-state'){res.end(JSON.stringify({state:'done',account:'acme-search'}));return}
 if(u.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);calls.push([action,args]);
  if(action==='connect_start')now=question(three,{note:hosted?'':'Untick one and nothing new comes in. What’s here stays.'});
  if(action==='connect_answer')now={...now,question:null,state:'done',account:'acme-search',live:true};
  if(action==='connect_cancel')now={};
  if(/^connect_(running|poll|answer|start)$/.test(action)){res.end(JSON.stringify(now));return}
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:hosted?MANAGE:null,paired:false,sources:[{name:'search_console',service:'search_console',label:'Google Search Console',group:'analytics',connected:connectors.length,...(hosted?{broker:true,hosted_signin:'search_console'}:{form:{ask:[]}})}]}));return}
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const HERE=`http://127.0.0.1:${server.address().port}`,shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[1440,900],[390,844]]){
  const phone=width<500,tag=`${width}-${scheme}`;
  const open=async(first,cards=[],hash='#connections=analytics')=>{
   const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,isMobile:phone,hasTouch:phone,locale:'en-US',deviceScaleFactor:shots?3:1}),page=await context.newPage();
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
   page.on('pageerror',e=>errors.push(e.message));now=first;calls=[];connectors=cards;
   await page.goto(HERE+'/'+hash);
   const pane=page.locator('#connect-add'),go=pane.locator('[data-pk-go]');
   const shot=async name=>{if(!shots)return;await page.mouse.move(3,height-3);await quiet(page);await screenshot(page,`${shots}/${name}-${tag}.png`)};
   return {context,page,pane,go,shot,box:name=>pane.getByRole('checkbox',{name})};
  };
  const fits=page=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);

  { // three sites: what each is, one ticked, no search field; the count follows the ticks and only those go
   const {context,page,pane,go,shot,box}=await open(question(three));
   await go.waitFor();
   assert.deepEqual(await pane.locator('.pk-row').evaluateAll(l=>l.map(e=>[e.querySelector('b').textContent,e.querySelector('small').innerText.replace(/\s+/g,' ').trim(),e.querySelector('.pk-n').textContent,e.querySelector('input').checked])),[
    ['acme.example',domain,'12,480',true],['www.acme.example/help','URL prefix: https://www.acme.example/help/ Part of acme.example','3,120',false],['garden.example','URL prefix: https://garden.example/','0',false]]);
   assert.equal(await go.innerText(),'Follow 1 site');assert.equal(await pane.locator('.pk-find').count(),0);assert.ok(await fits(page),tag);
   assert.ok(await pane.getByText('Which sites do you want to follow?').isVisible());
   await shot('1-three');
   await box('garden.example').check();assert.equal(await go.innerText(),'Follow 2 sites');
   await pane.getByRole('button',{name:'Select none'}).click();assert.ok(await go.isDisabled());
   await pane.getByRole('button',{name:'Select all'}).click();assert.equal(await go.innerText(),'Follow 3 sites');
   await box('www.acme.example').uncheck();await go.click();
   await settled(()=>calls.some(c=>c[0]==='connect_answer'),true,'answered');
   assert.deepEqual(calls.find(c=>c[0]==='connect_answer')[1].value,[0,1]);
   await context.close();
  }
  { // the keyboard alone: Space ticks, Enter goes on
   const {context,page,go,box}=await open(question(three));
   await go.waitFor();await box('acme.example Domain').focus();await page.keyboard.press('Tab');await page.keyboard.press('Space');
   assert.equal(await go.innerText(),'Follow 2 sites');await page.keyboard.press('Enter');
   await settled(()=>calls.some(c=>c[0]==='connect_answer'),true,'answered by the keyboard');
   assert.deepEqual(calls.find(c=>c[0]==='connect_answer')[1].value,[0,2]);
   await context.close();
  }
  { // 28 sites: a search field; a search, then Select none, leaves the others as they were
   const {context,page,pane,go,shot}=await open(question(mixed));
   await go.waitFor();assert.equal(await go.innerText(),'Follow 21 sites');assert.ok(await fits(page),tag);
   const list=await pane.locator('.pk-list').boundingBox(),button=await go.boundingBox();
   assert.ok(button.y+button.height<=height&&button.y>=list.y+list.height,`${tag}: Continue is on the screen below the list`);
   await shot('2-many');
   await pane.getByRole('searchbox').fill('site1');assert.equal(await pane.locator('.pk-row').count(),11);
   await pane.getByRole('button',{name:'Select none'}).click();assert.equal(await go.innerText(),'Follow 10 sites');
   await pane.getByRole('searchbox').fill('nothing');assert.equal(await pane.locator('.pk-none').innerText(),'Nothing found.');
   await context.close();
  }
  { // 200 sites whose clicks still come in: a tick somebody changed stays, the rest follows, in order once they are left alone
   const slow=rows(200,false),{context,page,pane,go,box,shot}=await open(question(slow,{reading:true}));
   await go.waitFor();assert.equal(await pane.locator('.pk-n').first().textContent(),'…');await shot('3-reading');
   await box('site3.example').uncheck();assert.equal(await go.innerText(),'Follow 199 sites');
   now=question(slow.map(o=>({...o,n:o.id<150?0:o.id,on:o.id>=150})).reverse());
   await pane.locator('[data-pk="199"]').locator('xpath=..').getByText('199',{exact:true}).waitFor({timeout:8000});
   assert.equal(await go.innerText(),'Follow 50 sites');assert.equal(await pane.locator('.pk-row b').first().textContent(),'site0.example');
   await context.close();
   const other=await open(question(slow,{reading:true}));await other.go.waitFor();
   now=question(slow.map(o=>({...o,n:o.id,on:o.id>0})).reverse());
   await settled(async()=>await other.pane.locator('.pk-row b').first().textContent(),'site199.example','in order when nobody touched it');
   assert.equal(await other.go.innerText(),'Follow 199 sites');await other.context.close();
  }
  { // the card: Sites, how many, and Change, which opens the list on the sign-in it has
   const {context,page,pane,go,shot}=await open({},[card()]);
   const article=page.locator('article[data-conn="acme-search"]');await article.waitFor({state:'attached'});await page.evaluate(()=>cardShow('acme-search'));
   await article.locator('summary',{hasText:'Details'}).click();
   const row=article.locator('.conn-picks');assert.equal((await row.innerText()).replace(/\s+/g,' '),'Sites 3 followed Change');
   await row.scrollIntoViewIfNeeded();await shot('4-card');assert.ok(await fits(page),tag);
   await row.getByRole('button',{name:'Change'}).click();await go.waitFor();
   assert.deepEqual([calls.find(c=>c[0]==='connect_start')[1].account,calls.find(c=>c[0]==='connect_start')[1].change],['acme-search',true]);
   assert.match(await pane.innerText(),/Untick one and nothing new comes in\. What’s here stays\./);
   await shot('5-change');
   await go.click();await pane.getByText('Saved.').waitFor();assert.equal(await pane.getByText('Signed in again').count(),0);
   await context.close();
  }
  { // read well, but Google has no numbers yet: the card says so where it opens, and not once there is a day, or when it failed
   const empty={last_sync_signals:0,total:0,signals_24h:0,picks:{label:'Sites',n:1},card_title:'acme.example'},said='Google has no numbers yet. For a new site they can take a few days.';
   for(const [more,shown] of [[{state:'{"mode":"incremental","through":{}}'},1],[{state:'{"mode":"incremental","through":{"sc-domain:acme.example":"2026-01-05"}}'},0],[{state:'{"through":{}}',error:'search_console_http:HTTP_400',last_success:null},0],[{state:''},0]]){
    const {context,page,shot}=await open({},[card({...empty,...more})]);
    const article=page.locator('article[data-conn="acme-search"]');await article.waitFor({state:'attached'});await page.evaluate(()=>cardShow('acme-search'));
    await article.locator('.conn-picks').waitFor({state:'attached'});
    const line=article.getByText(said);assert.equal(await line.count(),shown,JSON.stringify(more));
    if(shown){await line.waitFor();assert.ok(await fits(page),tag);await line.scrollIntoViewIfNeeded();await shot('4b-no-numbers')}
    await context.close();
   }
  }
  { // a failed first read: when it tries again, and Try now; one that asked for a pause has no button
   const soon=new Date(Date.now()+29.5*60000).toISOString(),failed=error=>card({error,retry_at:soon,last_success:null,failures:2});
   const {context,page,shot}=await open({},[failed('search_console_http:HTTP_400')]);
   const article=page.locator('article[data-conn="acme-search"]');await article.waitFor({state:'attached'});await page.evaluate(()=>cardShow('acme-search'));
   await article.getByRole('button',{name:'Try now'}).waitFor();await shot('6-try-now');
   await article.getByRole('button',{name:'Try now'}).click();
   await settled(()=>calls.some(c=>c[0]==='connector_sync'),true,'asked to read now');
   assert.equal(calls.find(c=>c[0]==='connector_sync')[1].do,'now');await context.close();
   const paused=await open({},[failed('search_console_http:HTTP_429')]);await paused.page.locator('article[data-conn="acme-search"]').waitFor({state:'attached'});await paused.page.evaluate(()=>cardShow('acme-search'));
   assert.equal(await paused.page.getByRole('button',{name:'Try now'}).count(),0);await paused.context.close();
  }
  hosted=true;
  { // hosted, the way in: what it is, and one button
   const {context,page,pane,shot}=await open({});
   await pane.locator('[data-connect-signin="search_console"]').click();await pane.getByRole('button',{name:'Sign in with Google'}).waitFor();
   assert.match(await pane.innerText(),/Clicks, searches and pages of your sites in Google Search\. Reads only\./);assert.ok(await fits(page),tag);
   await shot('7-hosted-intro');await context.close();
  }
  { // back from Google: the list opens by itself, once, for that account
   const {context,page,pane,go,shot}=await open({},[fresh()],'#connect=search_console/c_0123456789abcdef');
   await go.waitFor({timeout:15000});assert.ok(await fits(page),tag);await shot('8-hosted-back');
   assert.deepEqual(calls.filter(c=>c[0]==='connect_start').map(c=>[c[1].name,c[1].account,c[1].change]),[['search_console','acme-search',true]]);
   connectors=[fresh({error:null,failures:0,picks:{label:'Sites',n:1}})];
   await go.click();await settled(()=>calls.some(c=>c[0]==='connect_answer'),true,'answered');
   await page.waitForTimeout(1500);assert.equal(calls.filter(c=>c[0]==='connect_start').length,1);await context.close();
  }
  { // closed before choosing: Needs you says so, the card has the button, nothing opens by itself
   const {context,page,go,shot}=await open({},[fresh()],'');
   const line=page.locator('#needs-you li',{hasText:'Choose which sites Search Console follows.'});await line.waitFor();assert.equal(await page.locator('#needs-you li').count(),1);
   await shot('9-needs-you');assert.ok(await fits(page),tag);
   await line.getByRole('button',{name:'Show'}).click();
   const article=page.locator('article[data-conn="acme-search"]'),choose=article.getByRole('button',{name:'Choose sites'});await choose.waitFor();
   assert.match(await article.innerText(),/Choose your sites/);assert.equal(await article.locator('.alert').getByRole('button').count(),1);
   await shot('10-card-choose');assert.ok(!calls.some(c=>c[0]==='connect_start'));
   await choose.click();await go.waitFor();assert.equal(calls.find(c=>c[0]==='connect_start')[1].change,true);
   await context.close();
  }
  hosted=false;
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('connect picks dashboard ok');
