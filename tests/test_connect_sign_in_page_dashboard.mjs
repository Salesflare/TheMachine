import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// + Add, a source that signs in on its own page first and takes a key as the other way (Trakkr): one main button, the
// key behind a text link, and then that page, which comes back by itself (the dashboard's own address, or 127.0.0.1) or
// whose address is pasted. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const PAGE='https://signin.example/authorize?'+new URLSearchParams({redirect_uri:'http://127.0.0.1:23456/auth/callback',state:'abcdefghijklmnopqrstuvwxyz0123456789_-'});
const run=(more={})=>({session:'s1',state:'running',label:'Trakkr',source:'trakkr',lines:[],question:{id:1,kind:'ask',prompt:'The address Trakkr sent you to',default:'',
 google:{url:PAGE,email:'',again:false,here:false,why:'',name:'Trakkr',home:false,...more}}});
let calls=[],now=run(),connected=0;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);calls.push({action,args});
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:null,paired:true,sources:[
   {name:'trakkr',service:'trakkr',label:'Trakkr',group:'other',what:'How often AI answers mention your brand, next to your competitors.',connected,broker:false,
    form:{ask:[],secret:'Trakkr API key',sign_in:true,scope:true,company:'Acme',note:'In Trakkr: Exports, API keys (Scale plan). Only reads.',token_url:'https://trakkr.ai/exports/api-keys',token_label:'Get your API key'}}]}));return}
  if(action==='connect_start'){res.end(JSON.stringify(now));return}
  if(action==='connect_poll'){res.end(JSON.stringify(now));return}
  if(action==='connect_answer'){now={session:'s1',state:'done',label:'Trakkr',source:'trakkr',lines:[],account:'trakkr',restarting:false};res.end(JSON.stringify(now));return}
  if(action==='connect_cancel'){now=run();res.end(JSON.stringify({...now,state:'cancelled',question:null}));return}
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const started=()=>calls.filter(c=>c.action==='connect_start').at(-1)?.args;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[1440,900],[390,844]]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:shots?3:1}),page=await context.newPage();
  await context.route('**/*',route=>{const host=new URL(route.request().url()).hostname;
   return host==='127.0.0.1'?route.continue():host==='signin.example'?route.fulfill({contentType:'text/html',body:'<title>Trakkr</title>'}):route.abort()});
  page.on('pageerror',e=>errors.push(e.message));
  const pane=page.locator('#connect-add'),main=pane.locator('button.primary:visible,a.primary:visible');
  const shot=async name=>{assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   if(shots){await page.mouse.move(3,height-3);await quiet(page);await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`});await pane.screenshot({path:`${shots}/${name}-pane-${width}-${scheme}.png`})}};
  const open=async()=>{await page.goto('about:blank');await page.goto(base+'/#connections=other');await pane.locator('[data-connect="trakkr"]').click();await pane.locator('form[data-connect-setup="trakkr"]').waitFor()};
  calls=[];now=run();connected=0;
  await open();
  assert.deepEqual(await main.allInnerTexts(),['Sign in with Trakkr']);  // one main button
  assert.equal(await pane.locator('input[name="secret"]').isVisible(),false);
  assert.doesNotMatch(await pane.innerText(),/API keys|Scale|Get your API key/);
  await shot('sign-in');
  // the other way and back; a key typed there never goes along with the sign-in
  await pane.getByRole('button',{name:'Use an API key instead'}).click();
  assert.deepEqual(await main.allInnerTexts(),['Connect']);
  assert.match(await pane.innerText(),/Scale plan[\s\S]*Get your API key/);
  await shot('key');
  await main.click();
  assert.equal(await pane.locator('form .error').innerText(),'Fill in Trakkr API key.');
  await pane.locator('input[name="secret"]').fill('sk_typed');
  await pane.getByRole('button',{name:'Sign in with Trakkr instead'}).click();
  assert.deepEqual(await main.allInnerTexts(),['Sign in with Trakkr']);
  await main.click();
  await pane.locator('.connect-google').waitFor();
  assert.deepEqual(started(),{name:'trakkr',form:true,answers:{},secret:'',scope:'work',company:'Acme'});
  // from another device: the page's address is pasted
  assert.match((await pane.innerText()).replace(/\s+/g,' '),/Allow read-only access on Trakkr’s page\..*Open Trakkr ↗.*paste it/);
  assert.doesNotMatch(await pane.innerText(),/Google/);
  await shot('paste');
  await pane.locator('#connect-answer').fill('http://127.0.0.1:23456/auth/callback?code=c&state=s');
  await pane.locator('#connect-answer').press('Enter');
  await pane.getByText('Connected.').waitFor();
  // it comes back by itself: no paste step
  now=run({home:true});await open();await main.click();
  await pane.getByRole('link',{name:'Open Trakkr'}).waitFor();
  assert.equal(await pane.locator('#connect-answer').count(),0);
  await shot('page');
  const [tab]=await Promise.all([context.waitForEvent('page'),pane.getByRole('link',{name:'Open Trakkr'}).click()]);
  assert.match(tab.url(),/^https:\/\/signin\.example\//);await tab.close();
  await pane.getByText('Waiting for Trakkr…').waitFor();
  await shot('waiting');
  // with the key
  now=run();await open();await pane.getByRole('button',{name:'Use an API key instead'}).click();
  await pane.locator('input[name="secret"]').fill('sk_typed');await main.click();
  await page.waitForFunction(()=>!!document.querySelector('.connect-google'));
  assert.equal(started().secret,'sk_typed');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok sign-in page first, key second, paste and return at 1440 and 390 in light and dark');
}finally{await browser?.close();server.close()}
