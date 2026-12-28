import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {chromium} from './browser.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

const py=spawnSync(process.env.PYTHON||'python3',['-c',
 `import sys,json
from machine.web.serving import dashboard_files
sys.path.insert(0,'tests')
from test_slack_channel_reply import browser_data
print(json.dumps([browser_data(), *dashboard_files('fixture', 'owner', '/')]))`],
 {cwd:fileURLToPath(new URL('../',import.meta.url)),encoding:'utf8',maxBuffer:1<<24});
assert.equal(py.status,0,py.stderr);
const [data,dash,scripts]=JSON.parse(py.stdout),shots=process.env.SLACK_REPLY_SHOTS;
const catalog=await readCatalog('en'),label=(key,...args)=>catalogText(catalog,key,...args);
const project=data.inbox.items.find(r=>r.who==='#project-room'),former=data.inbox.items.find(r=>r.who==='#former-room');
const now=Date.parse(project.at)+60_000;
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,review_health:{},
 review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
let drafts=[],confirms=[],synced=false,threadJob='queued',finishApproval;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid'),json=(obj,status=200)=>{res.statusCode=status;res.setHeader('Content-Type','application/json');res.end(JSON.stringify(obj))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dash);return}
 const script=url.pathname.slice(1);
 if(Object.hasOwn(scripts,script)){res.setHeader('Content-Type','text/javascript');res.end(scripts[script]);return}
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/i18n/en.json')return json(catalog);
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/inbox')return json(url.searchParams.has('event')?{row:data.inbox.items.find(r=>r.id===+url.searchParams.get('event'))||null}:data.inbox);
 if(url.pathname==='/api/originals'){const found=data.originals[url.searchParams.get('event')];return found&&!url.searchParams.has('before')?json(found):json({around:{before:[],earlier:false}})}
 if(req.method==='POST'&&url.pathname==='/api/action'){
  let raw='';for await(const chunk of req)raw+=chunk;
  const {action,args}=JSON.parse(raw);
  if(action==='message_reply'&&args.inbox&&!args.echo)return json(data.reply[args.event]||{});
  if(action==='message_reply'&&args.echo)return json({echo:Object.fromEntries(args.echo.filter(id=>confirms.some(c=>c.suggestion_id===id)).map(id=>{
   const i=confirms.findIndex(c=>c.suggestion_id===id),draft=drafts[i],stamp=new Date(now+i*1000).toISOString();
   if(draft.thread_event)return [id,{status:threadJob,...(threadJob==='queued'?{cancel_send:{job_id:id,approval_id:confirms[i].approval_id}}:{})}];
   return [id,{status:'sent',...(synced?{synced:true,message:{kind:'slack',event_id:9001+i,from:'You',body:draft.body,chat:'#project-room',occurred_at:stamp}}:{})}]
  }))});
  if(action==='message_reply_send'){drafts.push(args);return json({suggestion_id:String(drafts.length).padStart(16,'a'),revision:'r'+drafts.length})}
  if(action==='confirm_action'){confirms.push(args);if(confirms.length===3)await new Promise(ok=>finishApproval=ok);return json({})}
  if(action==='message_reply_status'&&args.suggestion_id==='aaaaaaaaaaaaaaa3')return json({state:'sent',synced:true,message:{
   kind:'slack',event_id:9010,from:'You',body:drafts[2].body,chat:project.who,occurred_at:new Date(now).toISOString()}});
  if(action==='cancel_send'){assert.equal(args.approval_id,confirms[1].approval_id);threadJob='cancelled';return json({status:'cancelled'})}
  return json({error:'Not in this fixture'},400)
 }
 const logo=/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/.exec(url.pathname);
 const asset={'/brand/avatar.png':['app-icon-192.png','image/png'],'/brand/sans.woff2':['fonts/inter-latin.woff2','font/woff2'],
  '/brand/serif.woff2':['fonts/source-serif-4-latin.woff2','font/woff2']}[url.pathname];
 if(logo||asset){try{res.setHeader('Content-Type',asset?asset[1]:'image/svg+xml');
  res.end(readFileSync(new URL(asset?'../brand/'+asset[0]:'../dashboard/logos/mono/'+logo[1]+'.svg',import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 return json(url.pathname==='/api/events'?[]:{})
});
await new Promise(r=>server.listen(0,process.env.SLACK_REPLY_BIND||'127.0.0.1',r));
if(process.env.SLACK_REPLY_PREVIEW){
 console.log('Fixture preview listening on port '+server.address().port);
} else {
 let browser;
 try{
  browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
  const sizes=shots?[[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[390,844,'light'],[390,844,'dark']]:
   [[1440,900,'light'],[390,844,'dark']];
  for(const [width,height,scheme] of sizes){
   drafts=[];confirms=[];synced=false;
   const phone=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:scheme,hasTouch:phone,locale:'en-US',timezoneId:'UTC'});
   await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
   const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
   await page.clock.install({time:now});
   const win=page.locator('#send-dialog'),text=win.locator('#send-body'),go=win.getByRole('button',{name:label('Send'),exact:true});
   const shot=async name=>{if(shots){await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].filter(i=>i.getBoundingClientRect().width).map(i=>i.decode()))});await page.screenshot({path:shots+'/'+name+'-'+width+'x'+height+'-'+scheme+'.png',animations:'disabled'})}};
   await page.goto('http://127.0.0.1:'+server.address().port+'/#conversations');
   await page.locator('#ib-list .ib-row').first().waitFor();
   await page.locator('[data-ib-event="'+project.id+'"]').click();
   await win.locator('.reply-name').waitFor();
   assert.equal(await win.evaluate(d=>d.closest('#ib-pane')!==null),!phone);
   // the channel's last message is a thread reply: its answer goes in that thread, × to the channel
   const toChannel=async()=>{assert.equal(await text.getAttribute('placeholder'),label('Reply in thread'));await win.getByRole('button',{name:label('Back to {}',project.who)}).click();
    assert.equal(await text.getAttribute('placeholder'),label('Message {}',project.who))};
   await toChannel();
   assert.equal(await go.isDisabled(),true);
   // beside the message, never over its words; a phone taps the message itself
   assert.equal(await win.locator('.sl-reply').first().evaluate((b,phone)=>{
    const say=b.parentNode.getBoundingClientRect(),r=b.getBoundingClientRect();
    return phone?getComputedStyle(b).display==='none':r.left>=say.right&&r.right<=b.closest('#send-ctx').getBoundingClientRect().right;
   },phone),true,'Thread action sits beside the message');
   await shot('channel');
   await text.fill('Typed markup <!channel> and @Casey');
   assert.equal(await win.locator('.sl-warning').isHidden(),true);
   await text.fill('The outline is ready, @channel');
   await win.getByText(label('This notifies everyone in {}',project.who),{exact:true}).waitFor();
   await text.press('Enter');
   assert.match(await text.inputValue(),/\n$/);
   assert.equal(drafts.length,0);
   await text.fill('The outline is ready, @channel');
   await shot('warning');
   await go.click();
   await win.getByText('The outline is ready, @channel',{exact:true}).waitFor();
   assert.equal(drafts.length,1);
   assert.deepEqual([drafts[0].event,drafts[0].inbox,drafts[0].thread_event],[project.id,true,0]);
   assert.deepEqual([confirms[0].suggestion_id,confirms[0].revision],['aaaaaaaaaaaaaaa1','r1']);
   assert.ok(confirms[0].approval_id);
   assert.match(await win.locator('.convo-say').last().innerText(),/^The outline is ready, @channel/);
   synced=true;
   await page.clock.fastForward(3500);
   await win.locator('[data-sl-thread="9001"]').waitFor({state:'attached'});
   assert.equal(await win.getByText('The outline is ready, @channel',{exact:true}).count(),1);
   const thread=win.locator('.sl-reply[data-sl-thread="'+data.thread_event+'"]');
   await text.fill('Keep this channel draft.');
   if(phone){await thread.locator('..').tap();await shot('menu');await win.getByRole('menuitem',{name:label('Reply in thread')}).tap()}
   else{await thread.locator('..').hover();await thread.click()}
   await win.getByText(label('Replying in thread to {}','Casey'),{exact:true}).waitFor();
   assert.equal(await text.inputValue(),'Keep this channel draft.','what is typed comes along');
   assert.equal(await win.locator('.sl-on').count(),1,'the message answered in its thread is marked');
   await shot('thread');
   await win.getByRole('button',{name:label('Back to {}',project.who)}).click();
   assert.equal(await text.inputValue(),'Keep this channel draft.');
   assert.equal(await win.locator('.sl-on').count(),0);
   if(phone){await thread.locator('..').tap();await win.getByRole('menuitem',{name:label('Reply in thread')}).tap()}
   else{await thread.locator('..').hover();await thread.click()}
   await text.fill('Thread reply.');
   await go.click();
   await win.getByText('Thread reply.',{exact:true}).waitFor();
   assert.equal(drafts[1].thread_event,data.thread_event);
   assert.equal(confirms[1].revision,'r2');
   assert.match(await win.locator('.convo-thread .convo-say').last().innerText(),/^Thread reply\./);
   const cancel=win.locator('#send-ctx').getByRole('button',{name:label('Cancel'),exact:true});
   await cancel.waitFor();
   assert.ok((await cancel.locator('..').textContent()).includes(label('Waiting to send')));
   assert.equal(await cancel.locator('..').getByRole('button').count(),1);
   await cancel.click();
   await win.getByText('Thread reply.',{exact:true}).waitFor({state:'detached'});
   assert.equal(await text.inputValue(),'Thread reply.');
   threadJob='queued';
   if(phone){await page.keyboard.press('Escape');await win.waitFor({state:'hidden'})}
   await page.locator('[data-ib-event="'+former.id+'"]').click();
   await win.getByText(label('You’re not a member of this Slack conversation.'),{exact:true}).waitFor();
   assert.equal(await text.isHidden(),true);
   assert.equal(await go.isHidden(),true);
   assert.equal(drafts.length,2);
   await shot('read-only');
   if(phone)await win.evaluate(d=>d.close());
   const openProject=()=>page.locator('[data-ib-event="'+project.id+'"]').click();
   await openProject();await win.locator('.reply-name').waitFor();
   await toChannel();await text.fill('A reply that outlives the window.');await go.click();
   try{
    const requested=Date.now();while(!finishApproval&&Date.now()-requested<4000)await new Promise(ok=>setTimeout(ok,25));
    assert.ok(finishApproval,'approval is in flight');
    await win.evaluate(d=>d.close());await openProject();
    const bubble=win.locator('.convo-say').filter({hasText:drafts[2].body});await bubble.waitFor();
    assert.equal(await win.locator('.reply-send-state').last().textContent(),label('Sending…'));
    finishApproval();await win.locator('.sl-reply[data-sl-thread="9010"]').waitFor({state:'attached'});
    assert.equal(await bubble.count(),1);
    assert.deepEqual([drafts.length,confirms.length],[3,3]);
   }finally{finishApproval?.();finishApproval=null}
   if(!phone&&!shots){
    await page.route(u=>u.pathname==='/api/inbox'&&u.searchParams.has('cursor'),r=>r.fulfill({json:{...data.inbox,items:[former]}}));
    await page.goto(`http://127.0.0.1:${server.address().port}/?off-page=1#conversations/${project.id}`);
    await page.locator(`#ib-list [data-ib-event="${former.id}"]`).waitFor();
    await win.locator('.reply-name').waitFor();
    assert.equal(await text.getAttribute('placeholder'),label('Reply in thread'));
    assert.equal(await win.evaluate(d=>d.closest('#ib-pane')!==null),true);
    assert.equal(await page.locator(`#ib-list [data-ib-event="${project.id}"]`).count(),0);
   }
   if(shots){
    await page.evaluate(async()=>{
     document.querySelector('dialog[open]')?.close();
     await lazyPart('whatsnew');
     whatsNewOpen({entries:[{title:'Post to Slack channels from the Inbox',text:'Choose Reply in thread on a message to keep the conversation together.',art:'slackreply'}]});
    });
    await page.locator('#whats-new .wn-art svg').waitFor();
    await shot('whats-new');
   }
   assert.deepEqual(errors,[]);
   await context.close();
  }
  console.log('Slack channel posts, thread replies, mention warning, echo and read-only state passed');
 } finally{await browser?.close();server.close()}
}
