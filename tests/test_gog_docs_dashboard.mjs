import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Read my Google Docs in Docs and files (machine/sources/gog_docs.py): each Gmail account whose own sign-in already reads
// Drive has the button on its row; one press connects it and its own card takes the row's place, saying it only reads.
// A Notion connection that sees almost no pages says so. SHOTS=<dir> saves it before and after at 390 and 1440, light and dark.
const dashboard=await dashboardPage(),at=new Date().toISOString();
const card=(id,service,group,title,sub,extra={})=>({id,service,group,display_name:title,card_title:title,card_subtitle:sub,boundary:'work:Acme',
 total:120,signals_24h:4,last_success:at,sync_activity:[],...extra});
const base0=[card('work-gmail','gmail','mail','alex@acme.example','Work · acme.example'),card('home-gmail','gmail','mail','alex@home.example','Personal',{boundary:'personal:Me'}),
 card('notion','notion','docs','Acme','Work',{docs_provider:'notion',connect_name:'notion',share_note:'Notion shares only 2 pages with this connection. In Notion, open a page at the top of your sidebar, press ••• and Connections, and add this one. The pages under it come along.'})];
const mine=card('work-docs','docs','docs','alex@acme.example','Google Docs',{docs_provider:'google',docs_text_only:true,docs_writes:[],connect_name:'docs',reconnect_account:'work-gmail',signals_24h:0,total:0});
let connected=false,asked=[];
const sources=()=>[{name:'gmail',service:'gmail',group:'mail',label:'Gmail',connected:2,what:'Mail.'},{name:'notion',service:'notion',group:'docs',label:'Notion',connected:1,what:'Pages.'},
 {name:'google_docs',service:'google_docs',group:'docs',label:'Google Docs',connected:2,what:connected?'The text of your Google Docs, with your Google sign-in.':'New Google Docs in your Drive, with your Google sign-in.',
  via:connected?['work-docs','home-gmail']:['work-gmail','home-gmail'],offers:connected?['home-gmail']:['work-gmail','home-gmail']}];
const server=createServer(async(req,res)=>{
 const logo=/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png))$/.exec(req.url);
 if(logo||req.url==='/brand/avatar.png'){const f=logo?'dashboard/'+logo[1]:'brand/app-icon-192.png';
  try{res.setHeader('Content-Type',f.endsWith('.svg')?'image/svg+xml':'image/png');res.end(await readFile(new URL('../'+f,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 res.setHeader('Content-Type','application/json');
 if(req.url==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(req.url.startsWith('/api/status')){res.end(JSON.stringify({suggestions:[],promises:[],connectors:connected?[...base0,mine]:base0,disconnected:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(req.url==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args={}}=JSON.parse(body);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:null,paired:true,codex:{status:'none'},gbrain:{on:false},sources:sources(),suggested:[]}));return}
  if(action==='connect_docs_read'){asked.push(args.account);connected=true;res.end(JSON.stringify({account:'work-docs',live:true,restarting:false}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port,shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']]){
  connected=false;asked=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(url+'/#connections=docs');
  const press=id=>page.locator(`#connectors [data-docs-read="${id}"]`);
  await press('work-gmail').waitFor();
  assert.equal(await page.locator('#connectors [data-docs-read]').count(),2,'one button on each account that can already read Drive');
  await page.locator('#connectors [data-conn-open="notion"]').click();
  assert.match(await page.locator('#connectors article[data-conn="notion"]').innerText(),/shares only 2 pages/);
  if(shots)await page.screenshot({path:`${shots}/docs-read-before-${width}-${scheme}.png`,fullPage:true});
  assert.match(await page.locator('#connectors article.conn-extra').first().innerText(),/Not read yet/);
  await press('work-gmail').click();
  const own=page.locator('#connectors article[data-conn="work-docs"]');await own.waitFor();
  await page.waitForFunction(()=>!document.querySelector('#connectors [data-docs-read="work-gmail"]'));
  assert.deepEqual(asked,['work-gmail'],'one press, one ask, no sign-in page');
  assert.equal(await press('home-gmail').count(),1,'the other account keeps its button');
  await page.waitForFunction(()=>document.querySelector('#connectors article[data-conn="work-docs"] .conn-body:not([hidden])'));
  assert.match(await own.innerText(),/They never become to-dos/);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  if(shots)await page.screenshot({path:`${shots}/docs-read-after-${width}-${scheme}.png`,fullPage:true});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
