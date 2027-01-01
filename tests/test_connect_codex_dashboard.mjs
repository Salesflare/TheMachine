import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Code, Codex: Codex signs in with its own device code, in the sheet every AI sign-in has
// (dashboard/shell-ai-signin.js), never a command to type. A hosted Machine's control plane runs that sign-in on its server
// (/_machine/ai-signin); a self-hosted Machine runs it itself (machine/agents/codex_signin.py). The tile says whether Codex is signed in.
// SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const nl=await readCatalog('nl');
const dutch=key=>catalogText(nl,key);
const MANAGE='https://app.example.org/setup';
const DEVICE='https://auth.openai.com/codex/device';
let hosted=true,lang='en',codex='signed_out',account=[],started=null,posted=[],local=[],actions=[];
const locale=()=>({locale:'en-BE',region:'BE',language:lang,language_set:true,clock:'auto',hour12:false,auto_hour12:false,
 date_locale:lang==='en'?'en-GB':lang+'-BE',languages:{en:'English',nl:'Nederlands'},saveable:true});
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){const f=url.pathname==='/brand/avatar.png'?'app-icon-192.png':url.pathname.slice(7);res.setHeader('Content-Type','image/png');
  try{res.end(await readFile(new URL('../brand/'+f.replace(/[^\w.-]/g,''),import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 const cat=/^\/i18n\/(\w\w(?:-[A-Z]{2})?)\.json$/.exec(url.pathname);if(cat){res.end(JSON.stringify(cat[1]==='nl'?nl:{}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
  review_health:{},review_runs:[],locale:locale(),...(hosted?{manage_url:MANAGE}:{})}));return}
 if(url.pathname==='/_machine/ai-signin'){let body='';for await(const b of req)body+=b;if(body){posted.push(JSON.parse(body));if(started){account=started;started=null}}
  res.end(JSON.stringify(account.length>1?account.shift():account[0]));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action}=JSON.parse(body);actions.push(action);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:hosted?MANAGE:null,paired:!hosted,codex:{status:codex},sources:[
   {name:'github',service:'github',label:'GitHub',what:'Review requests, mentions and failed CI runs.',connected:0,broker:false,...(hosted?{hosted_signin:'github'}:{})},
   {name:'slack',service:'slack',label:'Slack',connected:0,broker:false}]}));return}
  if(action==='codex_signin'||action==='codex_signin_state'){const next=local.length>1?local.shift():local[0]||{state:'none'};if(next.state==='done')codex='connected';res.end(JSON.stringify(next));return}
  res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const shot=async(page,name)=>{if(shots)await page.screenshot({path:`${shots}/${name}.png`})};
const box=page=>page.locator('#connect-add');
const fits=page=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const runs=shots?[['light',1440,900],['light',1440,700],['light',390,844],['dark',1440,900],['dark',390,844]]:[['light',1440,900],['dark',390,844]];
 for(const [scheme,width,height] of runs){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const tag=`${width}x${height}-${scheme}`;
  // Hosted: the tile says Signed out; a press opens the sheet with OpenAI's code, from the account
  hosted=true;lang='en';codex='signed_out';posted=[];account=[{state:'none'}];
  await page.goto(base+'/#connections=code');
  const tile=box(page).locator('[data-codex-signin]'),sheet=page.locator('#ai-sheet'),press=n=>sheet.getByRole('button',{name:n,exact:true});await tile.waitFor({timeout:10000});
  // a phone's tiles leave what a source brings in to its sheet
  assert.match(await tile.innerText(),width>560?/Codex[\s\S]*Coding to-dos on your ChatGPT plan[\s\S]*Signed out/:/Codex[\s\S]*Signed out/);
  if(width===1440&&height===900)await shot(page,`codex-add-list-${tag}`);
  // done: the window goes by itself, and the toast says what it is for
  const said=async()=>{await page.locator('#toast.show').getByText('Codex is signed in. Hand a coding to-do to Codex to use it.').waitFor({timeout:20000});await sheet.waitFor({state:'hidden'});await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'))};
  started=[{state:'code',code:'ABCD-12345',url:DEVICE}];await tile.click();
  await sheet.getByText('ABCD-12345').waitFor({timeout:10000});assert.deepEqual(posted,[{provider:'codex',do:'start'}]);
  assert.ok(!(await sheet.innerText()).includes('codex login'),'no command to type');
  assert.equal(await sheet.getByRole('link',{name:'Copy code and open OpenAI'}).getAttribute('href'),DEVICE);
  assert.equal(await sheet.locator('a[href="https://chatgpt.com/settings/security"]').count(),1);
  assert.ok(await fits(page),'no sideways scroll');await shot(page,`codex-code-hosted-${tag}`);
  codex='connected';account=[{state:'connecting'},{state:'done',at:new Date().toISOString()}];
  await said();
  await page.waitForFunction(()=>/Connected/.test(document.querySelector('[data-codex-signin]')?.innerText||''));
  // Signed in already: no new code
  posted=[];await page.locator('[data-codex-signin]').first().click();await said();assert.deepEqual(posted,[]);
  // Back from an earlier version's way (/open?to=connect&s=codex): the same sheet
  codex='signed_out';account=[{state:'code',code:'ABCD-12345',url:DEVICE}];
  await page.goto('about:blank');await page.goto(base+'/#connect=codex/c_00000000000000dd');await sheet.getByText('ABCD-12345').waitFor({timeout:10000});assert.deepEqual(posted,[]);await press('Not now').click();
  // Self-hosted: this Machine runs the sign-in itself, and the tile says Connected after
  hosted=false;codex='signed_out';actions=[];
  local=[{state:'none'},{state:'starting'},{state:'code',code:'WXYZ-98765',url:DEVICE},{state:'code',code:'WXYZ-98765',url:DEVICE},{state:'done'}];
  await page.goto('about:blank');await page.goto(base+'/#connections=code');
  await box(page).locator('[data-codex-signin]').click();
  await sheet.getByText('WXYZ-98765').waitFor({timeout:10000});assert.ok(actions.includes('codex_signin'));
  await said();
  await page.waitForFunction(()=>/Connected/.test(document.querySelector('[data-codex-signin]')?.innerText||''));
  // Nobody finished in time: a new code with one press. No Codex here yet: how to install it, then Try again
  codex='signed_out';local=[{state:'none'},{state:'expired'}];
  await page.goto('about:blank');await page.goto(base+'/#connections=code');await box(page).locator('[data-codex-signin]').click();
  await press('Get a new code').waitFor({timeout:8000});await press('Not now').click();
  codex=null;local=[{state:'missing'}];
  await page.goto('about:blank');await page.goto(base+'/#connections=code');await box(page).locator('[data-codex-signin]').click();
  await sheet.getByText('npm install -g @openai/codex').first().waitFor({timeout:8000});await press('Try again').waitFor();await press('Close').click();
  // Dutch: the tile and the sheet read Dutch
  hosted=true;lang='nl';codex='signed_out';account=[{state:'code',code:'ABCD-12345',url:DEVICE}];
  await page.goto('about:blank');await page.goto(base+'/#connections=code');
  await page.waitForFunction(()=>document.documentElement.lang==='nl');
  const nlTile=box(page).locator('[data-codex-signin]');await nlTile.waitFor({timeout:10000});
  await nlTile.getByText(dutch('Signed out'),{exact:true}).waitFor();
  if(width>560)assert.ok((await nlTile.innerText()).includes(dutch('Coding to-dos on your ChatGPT plan')));
  await nlTile.click();await sheet.getByRole('link',{name:dutch('Copy code and open OpenAI')}).waitFor();
  await sheet.getByText(dutch('Enter this code at OpenAI. The button copies it.')).waitFor();await sheet.getByText(dutch('OpenAI turns the code down?')).waitFor();
  await shot(page,`codex-code-nl-${tag}`);
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
