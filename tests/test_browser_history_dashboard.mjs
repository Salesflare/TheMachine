import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {callAfter,quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Other: Browser history (machine/sources/browser_history.py). Its tile opens a page with this Machine's
// address and a one-time code for the extension (browser_history_pair), typed there. Its card lists the paired browsers, each with Remove (browser_history_remove), and
// says how to pair one when there is none. Made-up names only. SHOTS=<folder> saves each state.
const baseline=process.env.BROWSER_CARD_BASELINE;
const dashboard=baseline?await readFile(baseline,'utf8'):await dashboardPage();
const en=await readCatalog('en'), switchName=catalogText(en,'Use it to prepare to-dos');
const switchNote=catalogText(en,'After you agree in the extension, matching history goes to the AI preparing your to-dos.');
const at=new Date().toISOString(),ago=m=>new Date(Date.now()-m*60000).toISOString();
const browsers=[{id:'br_00000000000000aa',label:'Chrome on Linux',paired_at:ago(90),last_seen:ago(3),synced:true,browse:'Prefer this computer',other:'machine'},
 {id:'br_00000000000000ab',label:'Firefox on Windows',paired_at:ago(60),last_seen:null,synced:false}];
const card={id:'browser',service:'browser',transport:'extension',email:'',boundary:'personal:browser',group:'other',read_window:{},failures_24h:0,pending:0,
 poll_seconds:15,card_subtitle:'Personal',display_name:'Browser history',card_title:'Browser history',last_success:at,last_sync_signals:12,
 sync_activity:[{at:ago(3),status:'success',signals:12}],total:340,signals_24h:58,state:'{}',browsers,
 ability_switches:['browser_prepare'],ability_labels:{browser_prepare:switchName},ability_note:switchNote};
let connectors=[card];
const tiles=()=>[{name:'browser',service:'browser',group:'other',label:'Browser history',
 what:'Pages you visit and your Google searches, from the browser extension.',connected:connectors.length,broker:false,browser_ext:true}];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);
  if(action==='connect_abilities'){connectors=[{...connectors[0],browser_prepare:args.browser_prepare}];
   res.end(JSON.stringify({browser_prepare:args.browser_prepare,live:true,restarting:false}));return}
  res.end(JSON.stringify(action==='connect_sources'?{saveable:true,sources:tiles()}:action==='browser_history_pair'?
   {code:'K7QM-4XPA',address:'https://desk.example.app.themachine.computer/',expires_in:600,account:'browser'}:action==='browser_history_remove'?{removed:true}:{}));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const logo=url.pathname==='/brand/avatar.png'?'brand/app-icon-192.png':url.pathname.match(/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png))$/)?.[1];
 if(logo){try{const file=await readFile(new URL('../'+(logo.startsWith('logos/')?'dashboard/':'')+logo,import.meta.url));
  res.setHeader('Content-Type',logo.endsWith('.svg')?'image/svg+xml':'image/png');res.end(file)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],needs_you:[]}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,mobile] of shots?[[390,844,true],[1440,900,false],[1440,700,false]]:[[390,844,true]])
 for(const colorScheme of shots?['light','dark']:['light']){
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',colorScheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  // the card: each browser by name, with Remove; one never heard from says so
  connectors=[card];await page.goto(url+'/#connections=other');
  const art=page.locator('#connectors article[data-conn="browser"]');await art.locator('.conn-name').filter({hasText:'Browser history'}).waitFor();
  await art.locator('[data-conn-open]').click();await art.locator('.crm-sync-list li').first().waitFor();
  assert.deepEqual(await art.locator('.crm-sync-list li b').allInnerTexts(),['Chrome on Linux','Firefox on Windows']);
  await art.getByText('Not heard from yet').waitFor();await art.getByText('This browser only').waitFor();
  assert.equal(await art.locator('.conn-row .icon .via-browser').count(),1,'its own mark');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  const size=`${width}x${height}-${colorScheme}`;
  if(baseline){await art.scrollIntoViewIfNeeded();await quiet(page);await page.screenshot({path:`${shots}/before-${size}.png`});await context.close();continue}
  const setting=art.getByRole('switch',{name:switchName});
  await setting.waitFor();
  assert.equal(await setting.getAttribute('aria-checked'),'true','older status without a saved setting shows on');
  assert.equal(await art.getByRole('switch',{name:`${switchName} ${switchNote}`,exact:true}).count(),1,'a screen reader gets its name and what it does');
  await art.getByText(switchNote,{exact:true}).waitFor();
  if(shots){await art.scrollIntoViewIfNeeded();await quiet(page);await page.screenshot({path:`${shots}/on-${size}.png`})}
  assert.deepEqual(await callAfter(page,'connect_abilities',()=>setting.click()),
   {action:'connect_abilities',args:{account:'browser',signals:true,actions:true,browser_prepare:false}});
  await page.goto('about:blank');await page.goto(url+'/#connections=other');
  const header=art.locator('[data-conn-open]');
  if(await header.getAttribute('aria-expanded')!=='true')await header.click();
  await setting.waitFor();
  assert.equal(await setting.getAttribute('aria-checked'),'false','off persists across reload');
  if(shots){await art.scrollIntoViewIfNeeded();await quiet(page);await page.screenshot({path:`${shots}/off-${size}.png`})}
  assert.deepEqual(await callAfter(page,'connect_abilities',()=>setting.click()),
   {action:'connect_abilities',args:{account:'browser',signals:true,actions:true,browser_prepare:true}});
  // Browse with, on the browser whose Chrome is connected: Change sends the other choice to the extension
  await art.getByText('Prefer this computer').waitFor();
  assert.deepEqual(await callAfter(page,'browser_control_prefer',()=>art.locator('[data-browser-prefer="machine"]').click()),
   {action:'browser_control_prefer',args:{prefer:'machine',device:'br_00000000000000aa'}});
  assert.deepEqual(await callAfter(page,'browser_history_remove',()=>art.locator('[data-browser-remove="br_00000000000000ab"]').click()),
   {action:'browser_history_remove',args:{id:'br_00000000000000ab'}});
  // + Add: the tile opens the pairing page, with the address and the code
  const box=page.locator('#connect-add');await box.locator('[data-connect-signin="browser"]').click();
  await box.getByText('K7QM-4XPA').waitFor({timeout:10000});
  await box.getByText('https://desk.example.app.themachine.computer/').waitFor();
  assert.equal(await box.getByRole('button',{name:'Copy code'}).count(),1);
  // getting the extension: its Chrome Web Store listing (Chrome, Edge, Brave and Arc install from there)
  assert.equal(await box.getByRole('link',{name:'Install The Machine’s browser extension.'}).getAttribute('href'),'https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  // none paired yet: the card says how
  connectors=[{...card,browsers:[]}];await page.goto('about:blank');await page.goto(url+'/#connections=other');
  await art.locator('[data-conn-open]').click();
  await art.getByText('Install The Machine’s browser extension, then pair it from + Add, Browser history.').waitFor();
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('browser history dashboard ok');
