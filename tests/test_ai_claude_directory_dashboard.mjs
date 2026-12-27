import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Apps: once the official app is ready (reach.shared), Add in ChatGPT and Add in Claude come first, links to
// The Machine's listings in ChatGPT's plugins and Claude's connector directory (one click, nothing to paste) in a new
// tab, on a hosted Machine and a paired self-hosted one alike. Folded under Or add it by address: both addresses with Copy
// and the custom MCP server and connector steps. Not ready yet: both muted without a button, one line, Get your address.
// No pairing section and no Unpair here (that is Settings, Account): the official apps just work.
// SHOTS=<folder> saves screenshots.
const DIRECTORY='https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory',LE_CHAT='https://chat.mistral.ai/connections',SHARED='https://mcp.themachine.computer/mcp';
const CHATGPT='https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4';
const dashboard=await dashboardPage();
let reach={},openclaw=null,keyAsked=null;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname.startsWith('/brand/')){res.setHeader('Content-Type','image/png');res.end(await readFile(new URL('../brand/app-icon-192.png',import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,...asked}=JSON.parse(body);
  if(action==='ai_connections'){res.end(JSON.stringify({connections:[],areas:['work'],reach,openclaw}));return}
  if(action==='ai_key'){keyAsked=asked.args;res.end(JSON.stringify({connections:[],areas:['work'],reach,openclaw,made:{id:'k',key:'tm_ai_made-up'}}));return}
  res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[1280,900],[390,844],[360,740]]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  reach={hosted:true,paired:false,name:'pat',address:'https://pat.mcp.themachine.computer/mcp',shared:SHARED};
  await page.goto(base+'/#settings/ai');
  const add=page.locator('#ai-official a[data-ai-claude]');
  await add.waitFor();
  assert.equal(await add.innerText(),'Add in Claude');
  assert.equal(await add.getAttribute('href'),DIRECTORY);
  assert.equal(await add.getAttribute('target'),'_blank');
  assert.match(await add.getAttribute('rel'),/noopener/);
  // Add in ChatGPT (The Machine's published ChatGPT app), Add in Claude (its plugin: the connector with the skills) and
  // Add in Le Chat (copies the shared address, opens Le Chat's Connectors), each with its mark, nothing else on top
  const chatgpt=page.locator('#ai-official a[data-ai-chatgpt]');
  assert.equal(await chatgpt.innerText(),'Add in ChatGPT');
  assert.equal(await chatgpt.getAttribute('href'),CHATGPT);
  assert.equal(await chatgpt.getAttribute('target'),'_blank');
  assert.match(await chatgpt.getAttribute('rel'),/noopener/);
  const rows=await page.locator('#ai-official>div').allInnerTexts();
  assert.equal(rows.length,3);assert.match(rows[0],/ChatGPT/);assert.match(rows[1],/Claude/);assert.match(rows[2],/Le Chat/);
  assert.deepEqual(await page.locator('#ai-official>div').evaluateAll(ds=>ds.map(d=>d.dataset.aiApp)),['chatgpt','claude','le-chat']);
  // each row wears its brand's own one-color mark from the shared set (dashboard/logos/mono/), not one drawn here
  assert.deepEqual(await page.locator('#ai-official>div>.ai-mark').evaluateAll(ms=>ms.map(m=>[...m.classList].find(c=>c.startsWith('via-')&&c!=='via-ico'))),
   ['via-openai','via-claude','via-mistral'],'a mark on each row');
  assert.match(await page.locator('#ai-official .via-mistral').evaluate(m=>getComputedStyle(m).maskImage||getComputedStyle(m).webkitMaskImage),/logos\/mono\/mistral\.svg/);
  const le=page.locator('#ai-official a[data-ai-lechat]');
  assert.equal(await le.innerText(),'Add in Le Chat');assert.equal(await le.getAttribute('href'),LE_CHAT);assert.equal(await le.getAttribute('target'),'_blank');
  assert.equal(await le.getAttribute('data-ai-lechat'),SHARED,'it copies the shared address');
  assert.equal(await page.locator('#ai-official [data-ai-skill]').count(),0,'no skill row: Claude\'s listing has the skills');
  // Or add it by address, folded: the shared address and the private one with Copy, and the steps by hand
  const fold=page.locator('#ai-fold');
  assert.equal(await fold.locator('summary').innerText(),'Or add it by address');
  assert.equal(await fold.getAttribute('open'),null);
  const folded=await fold.textContent();
  for(const want of [SHARED,'https://pat.mcp.themachine.computer/mcp','Add custom MCP server','Add custom connector','Business and Enterprise','Le Chat','New connector','Download the skill'])assert.ok(folded.includes(want),want);
  assert.equal(await page.locator('#ai-addresses [data-copy-command]').count(),2);
  assert.equal(await page.locator('#ai-fold strong',{hasText:'Your address'}).count(),1);
  // The coding tools, folded, on a computer only: one command each with the shared address, copied whole; VS Code's install link
  const coding=page.locator('#ai-tools-fold'),phone=width<=560;
  assert.equal(await coding.getAttribute('open'),null);assert.equal(await coding.isVisible(),!phone);
  const tools=()=>page.locator('#ai-tools>div').evaluateAll(ds=>ds.map(d=>{const a=d.querySelector('a');return [d.querySelector('strong').textContent,a?JSON.parse(decodeURIComponent(a.getAttribute('href').replace('vscode:mcp/install?',''))):d.querySelector('button').dataset.copyCommand]}));
  const skills='; for s in the-machine personal-crm never-miss-a-follow-up after-the-meeting automatic-to-do-list brief-me-on-anyone make-any-skill-proactive what-did-i-miss; do openclaw skills install @the-machine/$s --global; done';
  const commands=url=>[['Claude Code',`claude mcp add --scope user --transport http the-machine ${url}; claude mcp login the-machine`],['Codex',`codex mcp add the-machine --url ${url}`],
   ['VS Code',{name:'the-machine',type:'http',url}],
   ['OpenClaw',`bash -c 'openclaw mcp add the-machine --transport streamable-http --url ${url} --auth oauth; openclaw mcp login the-machine${skills}'`]];
  assert.deepEqual(await tools(),commands(SHARED));
  assert.equal(await page.locator('#ai-private, #ai-address').count(),0,'no pairing section');
  assert.ok(!/end-to-end|Private address|routes requests/i.test(await page.locator('#settings-ai').textContent()),'no jargon');
  assert.ok(!(await page.locator('#settings-ai').innerText()).includes('—'),'no em dashes');
  // Fits: the buttons inside the screen, no sideways scroll
  for(const [button,name] of [[add,'Add in Claude'],[chatgpt,'Add in ChatGPT'],[le,'Add in Le Chat']]){const box=await button.boundingBox(),card=await page.locator('#ai-official').boundingBox();assert.ok(box.x>=0&&box.x+box.width<=width,`${width}: ${name} inside the screen`);
   assert.ok(box.x+box.width<=card.x+card.width-8,`${width}: ${name} inside its card`)}
  // the three Add buttons are one width and line up, each centered on its row and its text centered in it
  const lines=await page.evaluate(()=>[...document.querySelectorAll('#ai-official>[data-ai-app]')].map(row=>{const b=row.querySelector('.btn-link').getBoundingClientRect(),r=row.getBoundingClientRect(),t=document.createRange();t.selectNodeContents(row.querySelector('.btn-link'));const x=t.getBoundingClientRect();
   const g=row.querySelector('.grow').getBoundingClientRect(),words=[...row.querySelectorAll('.grow strong,.grow small')].map(e=>{const k=document.createRange();k.selectNodeContents(e);return k.getBoundingClientRect().right});
   return {clear:b.left-Math.max(g.right,...words),left:b.left,right:b.right,mid:b.top+b.height/2,row:r.top+(r.height-parseFloat(getComputedStyle(row).paddingTop)-parseFloat(getComputedStyle(row).paddingBottom))/2+parseFloat(getComputedStyle(row).paddingTop),text:x.left+x.width/2-(b.left+b.width/2),textY:x.top+x.height/2-(b.top+b.height/2)}}));
  assert.equal(lines.length,3);
  for(const l of lines){assert.ok(Math.abs(l.left-lines[0].left)<0.5&&Math.abs(l.right-lines[0].right)<0.5,`${width}: the Add buttons share their edges ${JSON.stringify(lines.map(x=>[x.left,x.right]))}`);
   assert.ok(l.clear>=8,`${width}: a button clear of its row's text (${l.clear})`);
   assert.ok(Math.abs(l.mid-l.row)<1,`${width}: a button centered on its row`);assert.ok(Math.abs(l.text)<1&&Math.abs(l.textY)<1,`${width}: its text centered`)}
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${width}: no sideways scroll`);
  // on a phone the card sits in the middle: the same margin left and right of the pane it scrolls in (its scrollbar
  // not counted: a phone's scrollbar takes no room)
  const side=await page.locator('#ai-official').evaluate(card=>{let s=card.parentElement;while(s!==document.body&&!(s.scrollHeight>s.clientHeight&&/auto|scroll/.test(getComputedStyle(s).overflowY)))s=s.parentElement;
   const c=card.getBoundingClientRect(),b=s===document.body?{left:0}:s.getBoundingClientRect(),inner=s===document.body?Math.min(document.documentElement.clientWidth,document.body.clientWidth+document.body.getBoundingClientRect().left):s.clientWidth,left=b.left+(s===document.body?0:s.clientLeft);
   return {left:c.left-left,right:left+inner-c.right,scrollbar:s===document.body?innerWidth-inner:s.offsetWidth-s.clientWidth-2*s.clientLeft,pane:s.id||s.className}});
  if(shots)console.log(width,scheme,'card margins',JSON.stringify(side));
  if(phone)assert.ok(side.left>=12&&Math.abs(side.left-side.right)<1,`${width}: the card's margins match ${JSON.stringify(side)}`);
  if(shots){await page.locator('#settings-ai').screenshot({path:`${shots}/ai-hosted-${width}-${scheme}.png`});
   // the whole screen too, the rows in the middle: the section's side margins as on the phone
   await page.locator('#ai-official').evaluate(e=>e.scrollIntoView({block:'center'}));await page.screenshot({path:`${shots}/ai-screen-${width}-${scheme}.png`})}
  await fold.locator('summary').click();
  if(!phone){await coding.locator('summary').click();
   assert.ok(await page.locator('#ai-tools code').evaluateAll(cs=>cs.every(c=>c.getClientRects().length===1&&c.clientHeight<30)),'each command on one line')}
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${width}: no sideways scroll, open`);
  if(shots){await page.locator('#settings-ai').screenshot({path:`${shots}/ai-hosted-${width}-${scheme}-open.png`})}
  // A paired self-hosted Machine with its address: the same two buttons (the official app reaches it too), nothing below
  // about pairing
  reach={hosted:false,paired:true,name:'pat',address:'https://pat.mcp.themachine.computer/mcp',tls:'ready',shared:SHARED};
  await page.reload();await page.locator('#ai-official [data-ai-chatgpt]').waitFor();
  assert.equal(await page.locator('#ai-official [data-ai-claude]').count(),1);
  assert.equal(await page.locator('#ai-official>div').count(),3);  // ChatGPT, Claude, Le Chat
  assert.equal(await page.locator('#settings-ai [data-ai-unpair], #settings-ai [data-acct-unpair]').count(),0);
  assert.ok(!/Unpair|Paired with|end-to-end/i.test(await page.locator('#settings-ai').textContent()),'no pairing in Apps');
  assert.equal(await page.locator('#ai-addresses [data-copy-command]').count(),2);
  if(shots)await page.locator('#settings-ai').screenshot({path:`${shots}/ai-selfhosted-${width}-${scheme}.png`});
  // A passkey was added for its address (machine/web/passkey.py): one line under it says so and when, and nothing without one
  assert.equal(await page.locator('#ai-addresses small',{hasText:'Passkey added'}).count(),0);
  reach={...reach,passkey:'2026-12-15T10:00:00+00:00'};
  await page.reload();await page.locator('#ai-official [data-ai-chatgpt]').waitFor();
  const added=page.locator('#ai-addresses small',{hasText:'Passkey added'});
  assert.equal(await added.count(),1);assert.match(await added.textContent(),/^Passkey added .*2026$/);
  await page.locator('#ai-fold summary').click();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${width}: no sideways scroll with the passkey line`);
  if(shots){await page.locator('#settings-ai').screenshot({path:`${shots}/ai-selfhosted-passkey-${width}-${scheme}.png`});
   console.log(width,scheme,JSON.stringify(await added.evaluate(s=>{const row=s.closest('div'),l=e=>Math.round(e.getBoundingClientRect().left*100)/100;return {strong:l(row.querySelector('strong')),code:l(row.querySelector('code')),small:l(s)}})))}
  // A certificate for its address it didn't ask for (machine/app/cert_watch.py): said on top, not in the fold
  assert.equal(await page.locator('#ai-official .alert').count(),0);
  const odd='Don’t connect AIs for now: since 2026-12-15 someone else has a certificate for your address and could pose as it. On your Machine’s computer run assistant passkey reset, then tell us.';
  reach={...reach,stranger:odd};  // it came while this tab was open: there when Apps opens again, without a reload
  await page.locator('[data-settings-tab=general]').click();await page.locator('[data-settings-tab=apps]').click();await page.locator('#ai-official .alert').waitFor();
  assert.equal(await page.locator('#ai-official>div').first().innerText(),odd);
  assert.equal(await page.locator('#ai-official>div').count(),4);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${width}: no sideways scroll with the certificate warning`);
  if(shots){await page.locator('#settings-ai').screenshot({path:`${shots}/ai-selfhosted-stranger-${width}-${scheme}.png`});
   console.log(width,scheme,'stranger',JSON.stringify(await page.locator('#ai-official').evaluate(b=>[...b.querySelectorAll('strong,small,code')].map(e=>Math.round(e.getBoundingClientRect().left*100)/100))))}
  // Only its own address so far: the commands have that one
  reach={hosted:false,paired:true,name:'pat',address:'https://pat.mcp.themachine.computer/mcp',tls:'getting',shared:null};
  await page.reload();await page.locator('#ai-tools>div').first().waitFor({state:'attached'});
  assert.deepEqual(await tools(),commands('https://pat.mcp.themachine.computer/mcp'));
  // Not ready yet (self-hosted, not paired): ChatGPT and Claude muted, no buttons, one line; Get your address is the action
  reach={hosted:false,paired:false,address:null,shared:null};
  await page.reload();await page.locator('#ai-official [data-ai-get]').waitFor();
  assert.equal(await page.locator('#ai-official [data-ai-claude], #ai-official [data-ai-chatgpt]').count(),0);
  assert.equal(await page.locator('#ai-official .btn-link, #ai-official button.primary').count(),1);
  assert.equal(await page.locator('#ai-tools-fold').isVisible(),false);
  // An OpenClaw on the same computer needs no address: a key with the usual choices, and a command that asks for it
  openclaw={local:'http://127.0.0.1:8787/mcp',own:''};await page.reload();await page.locator('#ai-official [data-ai-get]').waitFor();
  await page.locator('#ai-tools>div').first().waitFor({state:'attached'});assert.equal(await page.locator('#ai-tools-fold').isVisible(),!phone);
  if(!phone){assert.equal(await page.locator('#ai-tools-fold summary').innerText(),'OpenClaw');await page.locator('#ai-tools-fold summary').click();
   await page.locator('[data-oc-open]').click();await page.locator('#oc-level').selectOption('draft');await page.locator('#oc-messages').check();
   assert.deepEqual(await page.locator('#oc-area option').allTextContents(),['Work only'],'it says what it can see');
   if(shots)await page.locator('#settings-ai').screenshot({path:`${shots}/ai-openclaw-${width}-${scheme}-form.png`});
   await page.locator('#oc-form button').click();await page.locator('#ai-tools [data-copy-command]').first().waitFor();
   assert.deepEqual(keyAsked,{name:'OpenClaw',level:'draft',area:'work',expiry:'1y',messages:true,here_only:true});
   assert.deepEqual(await page.locator('#ai-tools [data-copy-command]').evaluateAll(bs=>bs.map(b=>b.dataset.copyCommand)),
    [`bash -c 'printf "Key: "; read -rs K; echo; openclaw mcp add the-machine --transport streamable-http --url ${openclaw.local} --header "Authorization=Bearer $K"${skills}'`,'tm_ai_made-up']);
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${width}: no sideways scroll with the command`);
   if(shots)await page.locator('#settings-ai').screenshot({path:`${shots}/ai-openclaw-${width}-${scheme}-made.png`});
   await page.locator('[data-oc-open]').click();assert.equal(await page.locator('#ai-tools [data-copy-command]').count(),0,'the key is gone');
   // The same Machine's dashboard opened on another device: no key, the sign-in at the dashboard's address, or where to open it
   const elsewhere=()=>page.evaluate(()=>{ocLocal=false;renderAi()});
   await elsewhere();assert.equal(await page.locator('#ai-tools [data-oc-open], #ai-tools button').count(),0);
   assert.equal(await page.locator('#ai-tools>div').innerText(),'OpenClaw\nOpen this on the computer The Machine runs on.');
   assert.equal(await page.locator('#ai-tools-fold .footnote').isVisible(),false);
   if(shots)await page.locator('#settings-ai').screenshot({path:`${shots}/ai-openclaw-${width}-${scheme}-elsewhere.png`});
   openclaw={...openclaw,own:'https://machine.example.ts.net/mcp'};await page.reload();await page.locator('#ai-tools>div').first().waitFor({state:'attached'});await elsewhere();
   assert.deepEqual(await tools(),[commands('https://machine.example.ts.net/mcp')[3]]);await page.locator('#ai-tools-fold summary').click();
   assert.equal(await page.locator('#ai-tools-fold .footnote').isVisible(),true);
   if(shots)await page.locator('#settings-ai').screenshot({path:`${shots}/ai-openclaw-${width}-${scheme}-signin.png`})}
  openclaw=null;await page.reload();await page.locator('#ai-official [data-ai-get]').waitFor();
  const waiting=await page.locator('#ai-official>div').allInnerTexts();
  // one muted row for both, its one line covering both
  assert.match(waiting[0],/ChatGPT · Claude · Le Chat\nReady once this Machine has its address\./);
  assert.equal((await page.locator('#ai-official').innerText()).split('Ready once this Machine has its address.').length,2,'one line');
  assert.match(waiting[1],/Get your address/);
  // Set up: one line, the size of the other row buttons
  const setup=page.locator('#ai-official [data-ai-get]');assert.equal(await setup.innerText(),'Set up');
  const sb=await setup.boundingBox(),lh=await setup.evaluate(b=>parseFloat(getComputedStyle(b).lineHeight)||20);
  assert.ok(sb.height<lh*2,`${width}: Set up on one line (${sb.height}px)`);assert.ok(sb.x+sb.width<=width,`${width}: Set up inside the screen`);
  assert.equal(await page.locator('#settings-ai [data-ai-unpair]').count(),0);
  if(shots)await page.locator('#settings-ai').screenshot({path:`${shots}/ai-unpaired-${width}-${scheme}.png`});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ai claude directory dashboard ok');
