import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Add on a hosted Machine: a source the account has the sign-in for (Intercom) signs in right here, with no link
// to the account page; on a Machine without an account it is set up here too, by token. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
let manage=null;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action}=JSON.parse(body);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:manage,sources:[
   {name:'intercom',service:'intercom',label:'Intercom',what:'Customer conversations in your Intercom workspace.',connected:0,broker:false,...(manage?{hosted_signin:'intercom'}:{})},
   {name:'github',service:'github',label:'GitHub',connected:0,broker:false}]}));return}
  res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1280,900],[320,700]]){
  const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  manage='https://app.example.org/setup';
  await page.goto(base+'/#connections=other');
  const tile=page.locator('#connect-add [data-connect-signin="intercom"]');
  await tile.waitFor();
  assert.equal(await tile.locator('b').innerText(),'Intercom');
  assert.equal(await tile.locator('.cs-go').innerText(),'›','it opens here');
  assert.equal(await page.locator('#connect-add a.connect-source').count(),0,'nothing leads to the account page');
  assert.equal(await page.locator('#connect-add [data-connect="intercom"]').count(),0,'one way in: the token is behind its sign-in');
  assert.equal(await page.locator('#connect-add [data-connect="github"]').count(),1);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  if(shots)await page.locator('#connect-add').screenshot({path:`${shots}/dashboard-add-hosted-${width}.png`});
  await tile.click();await page.locator('#connect-add').getByRole('button',{name:'Sign in with Intercom'}).waitFor();
  // Self-hosted, no account: the token is pasted right here
  manage=null;
  await page.goto('about:blank');await page.goto(base+'/#connections=other');
  await page.locator('#connect-add [data-connect="intercom"]').waitFor();
  assert.equal(await page.locator('#connect-add a.connect-source').count(),0);
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
