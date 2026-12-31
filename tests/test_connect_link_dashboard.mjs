import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter,quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// #connect=<source>: any source's form or sign-in under + Add, on a hosted, a paired and an unpaired Machine (the setup
// to-do's links open it). Nothing starts until its button; an unknown name leaves the page as it was. SHOTS=<folder>
// saves screenshots.
const dashboard=await dashboardPage();
const MANAGE='https://app.example.org/setup';
const form=(x={})=>({ask:[],secret:null,scope:true,company:'Acme',...x});
const src=(name,label,group,x={})=>({name,service:name,label,group,what:'What it brings in.',connected:0,broker:false,form:form(),...x});
const shared=[src('imap','Other email','mail',{form:form({ask:[['email','Email address']],secret:'Password'}),last:true}),
 src('fireflies','Fireflies','meetings',{form:form({secret:'Fireflies API key'})}),
 src('telegram','Telegram','chat',{form:form({personal:true})}),
 src('linkedin','LinkedIn','chat',{form:form({browser:'linkedin'})}),
 src('android','Android notifications','other',{phone_app:true}),src('obsidian','Obsidian','docs',{browser_ext:'desktop'})];
const signin=(hosted,off)=>[['slack','Slack','chat','slack'],['gmail','Gmail','mail','google'],['notion','Notion','docs','notion'],['intercom','Intercom','customers','intercom']]
 .map(([n,l,g,p])=>src(n,l,g,{broker:n==='intercom',...(hosted?{hosted_signin:p}:{signin:p,...(off?{signin_off:true}:{})})}));
const MACHINES={hosted:{manage_url:MANAGE,sources:[...shared,...signin(true),src('salesforce','Salesforce','customers',{broker:true,hosted_signin:'salesforce'})]},
 paired:{manage_url:null,paired:true,sources:[...shared,...signin(false)]},unpaired:{manage_url:null,paired:false,sources:[...shared,...signin(false)]}};
let machine,calls=[],going={};
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],...(machine.manage_url?{manage_url:MANAGE}:{})}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);if(action!=='todo_ready')calls.push({action,args});
  res.end(JSON.stringify(action==='connect_sources'?{saveable:true,...machine}:/^connect_(running|poll)$/.test(action)?going:{}));return}
 if(url.pathname.startsWith('/_machine/'))calls.push({action:url.pathname});
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1280,800],[390,844]])for(const kind of Object.keys(MACHINES)){
  machine=MACHINES[kind];
  const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage(),box=page.locator('#connect-add');
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const open=async name=>{await page.goto('about:blank');await page.goto(base+'/#connect='+name)},tag=`${kind}-${width}`;
  // a source with its own questions: its form, with nothing typed or sent
  for(const [name,label] of [['imap','Other email'],['fireflies','Fireflies'],['telegram','Telegram'],['linkedin','LinkedIn']]){
   await open(name);await box.locator(`form[data-connect-setup="${name}"]`).waitFor();
   assert.equal(await box.locator('h3').innerText(),label,`${tag} ${name}`);
   assert.equal(new URL(page.url()).hash,'','the address is cleaned up');
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   if(shots&&name!=='telegram'){await quiet(page);await page.screenshot({path:`${shots}/${name}-${tag}.png`})}}
  // one that signs in: its first step, by its name on any Machine; on an unpaired one, Pair and the other way
  for(const [name,button] of [['slack','Sign in with Slack'],['gmail','Sign in with Google'],['notion','Sign in with Notion'],['intercom','Sign in with Intercom']]){
   await open(name);await box.getByRole('button',{name:kind==='unpaired'?'Pair this Machine':button}).waitFor();
   if(kind==='unpaired'&&name==='notion')await box.getByRole('button',{name:'Paste a token'}).waitFor();
   if(shots&&name==='notion'){await quiet(page);await page.screenshot({path:`${shots}/${name}-${tag}.png`})}}
  // the phone and the desktop app have pages of their own
  for(const name of ['android','obsidian']){await open(name);await page.locator('#connect-add .connect-signin').waitFor()}
  // hosted, one the account has the sign-in for: its first step here too (machine/app/connect.py gives each of those its hosted_signin)
  if(kind==='hosted'){await open('salesforce');await box.getByRole('button',{name:'Sign in with Salesforce'}).waitFor()}
  // a tap on such a link while the page is open works the same
  await page.evaluate(()=>{location.hash='#connect=fireflies'});await box.locator('form[data-connect-setup="fireflies"]').waitFor();
  // not a source: nothing moves, and nothing from the address is shown
  for(const bad of ['nothing_here','constructor','imap/c_0123456789abcdef','imap/https://evil.example','Imap']){
   await page.goto('about:blank');await page.goto(base+'/');await page.locator('#health').waitFor({state:'attached'});
   if(bad==='nothing_here')await callAfter(page,'connect_sources',()=>page.evaluate(b=>{location.hash='#connect='+b},bad));
   else await page.evaluate(b=>{location.hash='#connect='+b},bad);
   await quiet(page);assert.equal(await page.locator('#health').isVisible(),false,`${tag} ${bad}`)}
  await context.close()}
 // the first field has the focus, as from + Add; on a phone the title has it, so the keyboard doesn't open by itself
 machine=MACHINES.hosted;
 for(const [phone,want] of [[false,'INPUT'],[true,'H3']]){
  const context=await browser.newContext({viewport:{width:phone?390:1280,height:844},hasTouch:phone,isMobile:phone}),page=await context.newPage();
  page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'/#connect=fireflies');await page.locator('form[data-connect-setup="fireflies"]').waitFor();await quiet(page);
  assert.equal(await page.evaluate(()=>document.activeElement.tagName),want,phone?'phone':'computer');await context.close()}
 // a setup that a browser handed to the app: the link opens the step it is on, not a new form; another source's link opens its own
 for(const [name,want] of [['gmail','robin@larkspur.example'],['fireflies','']]){
  machine=MACHINES.paired;going={session:'s1',state:'running',label:'Gmail',source:'gmail',lines:[],question:{id:1,kind:'ask',prompt:'Google',default:'',google:{url:'https://accounts.google.com/o/oauth2/v2/auth?state=made-up',email:'robin@larkspur.example',here:true}}};
  const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/#connect='+name);await (want?page.locator('#connect-add').getByText(want):page.locator('form[data-connect-setup="fireflies"]')).waitFor();
  await quiet(page);await page.evaluate(()=>{location.hash='#connect=gmail'});await page.locator('#connect-add').getByText('robin@larkspur.example').waitFor();
  await context.close()}
 going={};
 const started=calls.filter(c=>/^(connect_start|connect_signin|connect_site_signin|codex_signin|connect_answer)$|^\/_machine\/(connect|account-hop)\b/.test(c.action));
 assert.deepEqual(started,[],'opening a form starts nothing');
 assert.deepEqual(errors,[]);
 console.log('ok');
}finally{await browser?.close();server.close()}
