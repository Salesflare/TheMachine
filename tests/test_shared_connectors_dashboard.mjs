import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Shared connections on the Fleet tab (machine/fleet/shared_connectors.py): an admin shares Intercom with the members they tick, says OK
// to a later joiner, confirms an admin, replaces the token after someone left; a member's Connections card says who
// shares it, with no Reconnect or Disconnect. Never scrolls sideways (390px and 1440px).
const dashboard=await dashboardPage();
const FL='fl_'+'a'.repeat(16);
const readRevoke='In Intercom, go to Settings, Apps, Installed apps and uninstall The Machine (Read Only). Your own replies still work.';
const switchWarning='Teammates have a copy of your Intercom sign-in that can reply. Switch them to read-only.';
const base=()=>({on:true,kinds:{},kind_rules:{},no_details:[],scoped:[],scopes:{},
 fleets:[{id:FL,kind:'work',label:'Work Fleet',name:'Acme',asks:[],people:[{member_id:'m',name:'Sam Doe',role:'owner',me:true,email:'sam@acme.example'},
  {member_id:'a',name:'Ada Park',role:'admin',email:'ada@acme.example'},{member_id:'k',name:'Kim Lee',role:'member',email:'kim@acme.example'}],
  members:[{member_id:'a',name:'Ada Park',rules:{}},{member_id:'k',name:'Kim Lee',rules:{}}],rules:{},exceptions:{}}],waiting:[],asked:[],log:[],notices:[],
 shared:{prompts:[],shares:[],accounts:[{id:'intercom',service:'intercom',label:'Intercom',workspace:'Acme Support'}],
  can_share:[{fleet:FL,name:'Acme',members:[{member_id:'a',name:'Ada Park',email:'ada@acme.example',role:'admin',keys:true,confirmed:true},
   {member_id:'k',name:'Kim Lee',email:'kim@acme.example',role:'member',keys:true,confirmed:false}]}]}});
let view=base(),readFlow='';
const calls=[];
const connectors=[{id:'intercom-acme',service:'intercom',group:'customers',display_name:'Acme Support',boundary:'work:Acme',total:12,signals_24h:2,pending:0,shared_by:'Acme',last_success:new Date().toISOString(),sync_activity:[]}];
const brand={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2',
 '/brand/logos/intercom.svg':'dashboard/logos/intercom.svg','/brand/logos/mono/intercom.svg':'dashboard/logos/mono/intercom.svg'};
const server=createServer(async(req,res)=>{res.setHeader('Content-Type','application/json');
 if(brand[req.url]){res.setHeader('Content-Type',req.url.endsWith('.png')?'image/png':req.url.endsWith('.svg')?'image/svg+xml':'font/woff2');res.end(await readFile(new URL('../'+brand[req.url],import.meta.url)));return}
 if(req.url==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(req.url.startsWith('/api/status'))return res.end(JSON.stringify({suggestions:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],fleet:{on:true,waiting:0}}));
 if(req.url==='/api/action'){let body='';for await(const b of req)body+=b;const call=JSON.parse(body);if(call.action==='fleet_share_replace')await new Promise(r=>setTimeout(r,350));calls.push(call);
  if(call.action==='fleet_share'&&readFlow==='off'){res.statusCode=400;return res.end(JSON.stringify({error:'Sharing Intercom needs a read-only sign-in. Coming soon.'}))}
  if(call.action==='fleet_share'&&readFlow)return res.end(JSON.stringify({url:'/read-consent'}));
  if(call.action==='fleet_share_state'){delete connectors[0].share_warning;return res.end(JSON.stringify({state:'done'}))}
  if(call.action==='fleet_share'){view.shared.shares=[{fleet:FL,fleet_name:'Acme',service:'intercom',label:'Intercom',workspace:'Acme Support',by:'Sam Doe',held_by:[],mine:true,have:true,admin:true}];view.shared.accounts=[];return res.end(JSON.stringify({ok:true,shared_with:2}))}
  return res.end(JSON.stringify({ok:true,done:true}))}
 if(req.url.startsWith('/api/fleet'))return res.end(JSON.stringify(view));
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const shots=process.env.SHARED_SHOTS;
try{
 for(const width of [390,1440]){
  view=base();calls.length=0;
  const page=await (await browser.newContext({viewport:{width,height:900}})).newPage();
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  page.on('dialog',d=>d.accept());
  await page.goto('http://127.0.0.1:'+server.address().port);
  await navClick(page.locator('nav [data-tab="fleet"]'));await page.locator('.fleet-box h3',{hasText:'Shared connections'}).waitFor();
  assert.deepEqual(errors,[]);
  // Sharing: confirmed admins get it (ticked, fixed); members are ticked by the admin
  await page.locator('.share-new summary').click();
  assert.match(await page.locator('.share-form .muted').first().innerText(),/read permissions only/);
  assert.equal(await page.locator('.share-pick input:disabled:checked').count(),1);
  await page.locator('.share-pick input[value="k"]').check();
  if(shots)await page.screenshot({path:`${shots}/oss-share-form-${width}.png`,fullPage:true});
  await page.locator('.share-form button.primary').click();
  await page.locator('.fleet-box article',{hasText:'Shared by Sam Doe'}).waitFor();
  // The toast never takes a click meant for a button under it; it isn't over one at all (it moves above them or to
  // the top), on a phone or a desktop. It takes the pointer only on its own box (to be swiped
  // away): a click just beside it still reaches the page.
  assert.deepEqual(await page.locator('#toast').evaluate(t=>{const r=t.getBoundingClientRect(),y=r.top+r.height/2,at=(x,y)=>t.contains(document.elementFromPoint(x,y));
   return [t.classList.contains('show'),at(r.left+r.width/2,y),at(r.left-2,y),at(r.right+2,y),at(r.left+r.width/2,r.top-2)]}),[true,true,false,false,false]);
  await page.waitForTimeout(900);
  assert.deepEqual(await page.locator('#toast').evaluate(t=>{const r=t.getBoundingClientRect();return [...document.querySelectorAll('button,a[href],input')].filter(b=>!t.contains(b)&&b.offsetParent&&!b.closest('#topbar')).map(b=>b.getBoundingClientRect())
   .filter(b=>b.width&&b.right>r.left&&b.left<r.right&&b.bottom>r.top&&b.top<r.bottom).length}),0);
  assert.doesNotMatch(await page.locator('.fleet-box').filter({hasText:'People'}).first().innerText(),/Nobody else yet/);
  assert.equal(await page.locator('.topbar img, .app-side img.avatar').first().evaluate(i=>i.complete&&i.naturalWidth>0),true);
  assert.deepEqual(calls.at(-1),{action:'fleet_share',args:{fleet:FL,account:'intercom',members:['k']}});
  // Prompts: a later joiner, an unconfirmed admin, a replace after someone left
  view.shared.prompts=[{id:'p1',kind:'recipient',fleet:FL,fleet_name:'Acme',service:'intercom',name:'Robin Vale',email:'robin@acme.example',fp:'ab12 cd34 ef56 ab12 cd34 ef56'},
   {id:'p2',kind:'admin',fleet:FL,fleet_name:'Acme',service:'',name:'Ada Park',email:'ada@acme.example',fp:'1234 5678 9abc 1234 5678 9abc'},
   {id:'p3',kind:'replace',fleet:FL,fleet_name:'Acme',service:'intercom',name:'Mo Ray'}];
  view.shared.shares.push({fleet:FL,fleet_name:'Acme',unconfirmed:['Ada Park']});
  await page.evaluate(()=>fleetView());
  await page.locator('#share-p1').waitFor();
  assert.match(await page.locator('#share-p1').innerText(),/Share Intercom with Robin Vale's Machine\?/);
  assert.match(await page.locator('#share-p2').innerText(),/Confirm Ada Park as an admin of Acme\?/);
  assert.match(await page.locator('#share-p3').innerText(),/Mo Ray left Acme\. Replace the Intercom access so it stops working on their Machine\./);
  assert.match(await page.locator('.fleet-box').filter({hasText:'Shared connections'}).innerText(),/Not confirmed yet: Ada Park/);
  await page.locator('#toast.show').waitFor({state:'detached'}).catch(()=>{});await page.waitForFunction(()=>!document.querySelector('#toast.show'));
  if(shots)await page.screenshot({path:`${shots}/oss-share-prompts-${width}.png`,fullPage:true});
  await Promise.all([page.waitForResponse(r=>r.url().endsWith('/api/action')&&r.request().postDataJSON()?.action==='fleet_share_ok'),
    page.locator('#share-p1 [data-choice="yes"]').click()]);
  await page.locator('#share-p3 input[name=token]').fill('replacement-token-for-tests');
  // Wait for the actual accepted request, not a 200 ms guess under concurrent CI load.
  await Promise.all([page.waitForResponse(r=>r.url().endsWith('/api/action')&&r.request().postDataJSON()?.action==='fleet_share_replace'),
    page.locator('#share-p3 .share-replace button:not([type=button])').click()]);
  assert.ok(calls.some(c=>c.action==='fleet_share_ok'&&c.args.id==='p1'&&c.args.choice==='yes'));
  assert.ok(calls.some(c=>c.action==='fleet_share_replace'&&c.args.token==='replacement-token-for-tests'));
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  // A member's Connections: who shares it, nothing to change
  const card=await page.evaluate(c=>String(connActions(c)),connectors[0]);
  assert.match(card,/Shared by Acme/);assert.doesNotMatch(card,/Disconnect|Reconnect/);
  // Alone in the Fleet: the People box says so
  view.fleets[0].people=view.fleets[0].people.filter(p=>p.me);view.fleets[0].members=[];await page.evaluate(()=>fleetView());
  await page.locator('.fleet-box',{hasText:'Nobody else yet'}).waitFor();
  assert.deepEqual(errors,[]);
  await page.context().close()}
 for(const [width,height] of [[1440,900],[1440,700],[390,844]])for(const colorScheme of ['light','dark']){
  view=base();view.shared.accounts[0].read_signin=true;
  const context=await browser.newContext({viewport:{width,height},colorScheme,deviceScaleFactor:shots?3:1}),page=await context.newPage();
  const errors=[];page.on('pageerror',err=>errors.push(err.message));
  const shot=async(name,node)=>{await node.scrollIntoViewIfNeeded();await quiet(page);
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
   if(shots){const base=`${shots}/intercom-${name}-${width}x${height}-${colorScheme}`;
    await page.screenshot({path:`${base}.png`,scale:'css'});
    await node.locator(name==='share'?'.share-pick,.share-form .actions':name==='depart'?':scope':'.conn-row,.notice-card').all().then(async rows=>{
     for(const [i,row] of rows.entries())await row.screenshot({path:`${base}-ink-${i}.png`})})}};
  await page.goto('http://127.0.0.1:'+server.address().port);
  await navClick(page.locator('nav [data-tab="fleet"]'));
  const share=page.locator('.share-new');await share.locator('summary').click();
  await share.getByText('Sign in once more so teammates get read-only access.').waitFor();
  await share.locator('input[value="k"]').check();
  await shot('share',share);
  readFlow='off';
  await share.getByRole('button',{name:'Sign in to share'}).click();
  await page.locator('#toast').getByText('Sharing Intercom needs a read-only sign-in. Coming soon.').waitFor();
  assert.equal(context.pages().length,1);
  readFlow='on';
  const [popup]=await Promise.all([page.waitForEvent('popup'),share.getByRole('button',{name:'Sign in to share'}).click()]);
  await popup.waitForURL('**/read-consent');
  await popup.close();
  await page.locator('#toast').getByText('Intercom shared with read-only access.').waitFor();
  assert.ok(calls.some(c=>c.action==='fleet_share'&&c.args.members?.includes('k')));

  view.shared.prompts=[{id:'left',kind:'replace',fleet:FL,fleet_name:'Acme',service:'intercom',name:'Former teammate',departure:'Former teammate left Acme. '+readRevoke,account:'intercom-acme'}];
  view.shared.shares=[{fleet:FL,service:'intercom',label:'Intercom',held_by:[],have:true,admin:true,mine:true,stop_prompt:'Stop sharing Intercom? '+readRevoke}];
  await page.evaluate(()=>fleetView());
  const depart=page.locator('#share-left');
  await depart.getByText(/uninstall The Machine \(Read Only\).*own replies still work/).waitFor();
  await shot('depart',depart);
  assert.equal(await depart.locator('input[type=password]').count(),0);
  const dialog=page.waitForEvent('dialog');
  const stop=page.getByRole('button',{name:'Stop sharing'}).click();
  const confirmation=await dialog;
  assert.match(confirmation.message(),/uninstall The Machine \(Read Only\).*own replies still work/);
  await confirmation.dismiss();await stop;
  view.shared.prompts[0].departure='Former teammate left Acme. To revoke the old sign-in, uninstall The Machine in Intercom and reconnect to restore replies.';await page.evaluate(()=>fleetView());
  await depart.getByText(/uninstall The Machine in Intercom.*restore replies/).waitFor();

  delete connectors[0].shared_by;
  Object.assign(connectors[0],{shared_with:'Acme',connect_name:'intercom',share_warning:[switchWarning,'Switch to read-only',{'share-ro':'intercom-acme',fleet:FL}]});
  await page.evaluate(()=>refresh());
  await navClick(page.locator('nav [data-tab="health"]'));
  if(width<600)await page.locator('[data-health-pane="customers"]').click();
  const card=page.locator('[data-conn="intercom-acme"]'),switchBtn=card.getByRole('button',{name:'Switch to read-only'});
  await switchBtn.waitFor();
  if(shots)await page.locator('#toast.show').waitFor({state:'hidden'});
  await shot('switch',card);
  const [switchTab]=await Promise.all([page.waitForEvent('popup'),switchBtn.click()]);
  await switchTab.waitForURL('**/read-consent');
  await switchTab.close();
  await switchBtn.waitFor({state:'detached'});
  assert.ok(calls.some(c=>c.action==='fleet_share'&&c.args.account==='intercom-acme'&&!c.args.members));
  assert.deepEqual(errors,[]);
  await context.close();
  connectors[0].shared_by='Acme';delete connectors[0].shared_with;delete connectors[0].connect_name;readFlow='';
 }
 console.log('shared connectors dashboard: ok');
}finally{await browser.close();server.close()}
