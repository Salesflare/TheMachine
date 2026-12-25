import assert from 'node:assert/strict';
import {readdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,i18nFolder,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// The owner withdrew The Machine's access in their Google or Microsoft account: Needs you asks once per sign-in to connect
// it again (Gmail and Calendar share one), in every language, with a button that starts it; the card says what happened.
// A hosted Machine, made-up accounts.
const dashboard=await dashboardPage(),EMAIL='sam@acme.example',manage='https://cloud.example/setup';
const row=(service,group,signin,error)=>({id:'acme-'+service,service,group,email:EMAIL,display_name:service==='gmail'||service==='calendar'?EMAIL:service,boundary:'work:Acme',
 error,failures:3,last_success:new Date(Date.now()-864e5).toISOString(),retry_at:new Date(Date.now()+9e6).toISOString(),account_page:manage+'#'+signin,hosted_signin:signin});
const connectors=[row('gmail','mail','google','gmail:google_signin_expired'),row('calendar','calendar','google','calendar:google_signin_expired'),
 row('google_meet','meetings','google_meet','google_meet_signin_expired:HTTP_401'),row('google_tasks','work','google_tasks','google_tasks_signin_expired:HTTP_401'),
 row('ms_todo','work','microsoft_todo','ms_todo_signin_expired:HTTP_401')];
const langs=(await readdir(i18nFolder)).filter(f=>/^[a-z]{2}(-[A-Z]{2})?\.json$/.test(f)).map(f=>f.slice(0,-5));assert.equal(langs.length,11);
let language='en';
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const cat=/^\/i18n\/([\w-]+)\.json$/.exec(url.pathname);if(cat){res.end(await readFile(new URL(cat[1]+'.json',i18nFolder)));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors,review_runs:[],
  manage_url:manage,reviews_on:true,locale:{locale:'en-US',region:'US',language,language_set:true,clock:'auto',hour12:false,auto_hour12:false,date_locale:'en-US',
   languages:Object.fromEntries(langs.map(l=>[l,l])),saveable:true}}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(language of langs){
  const cat=await readCatalog(language),context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'/');
  if(language!=='en')await page.waitForFunction(l=>document.documentElement.lang===l,language);
  const lines=page.locator('#needs-you li');await lines.first().waitFor();
  assert.equal(await lines.count(),4,language+': Gmail and Calendar are one line');
  const said=await lines.allInnerTexts();
  assert.ok(said[0].includes(catalogText(cat,'Sign in to {} again. {}','Google',EMAIL)),language+': '+said[0]);
  assert.equal(await lines.getByRole('button',{name:cat.Reconnect,exact:true}).count(),4,language+': each with Reconnect: '+said);
  if(language!=='en')for(const s of said)assert.doesNotMatch(s,/needs you to sign in|Sign in to/,language);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),language);
  if(language==='en'){
   await page.evaluate(()=>showTab('health'));await page.locator('#health-tabs [data-health-pane="mail"]').click();
   const card=page.locator('#connectors');await card.getByText('Google sign-in for Gmail expired').first().waitFor();
   assert.deepEqual([...new Set(await card.locator('.connection-status').allTextContents())],['Needs your help']);
   assert.equal(await card.locator('.signin-command').count(),0,'hosted: no terminal command')}
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('access withdrawn dashboard ok');
}finally{await browser?.close();server.close()}
