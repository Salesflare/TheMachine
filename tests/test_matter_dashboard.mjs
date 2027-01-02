import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do with a line for each thing a change touches (dashboard/todos-matter.js): one main button, each press opens only its own step in the
// send dialog and approves only that one, Not needed puts one line aside, a question has no step. Synthetic data, nothing is sent.
process.env.TZ='Europe/Brussels';
const NOW=new Date('2027-01-10T09:30:00Z'),dashboard=await dashboardPage(),sid='abcdef0123456789';
const ids=['a1a1a1a1a1a1a1a1','b2b2b2b2b2b2b2b2','c3c3c3c3c3c3c3c3','d4d4d4d4d4d4d4d4'],rev=n=>'a1b2c3d4e5'+String(n).padStart(2,'0');
const mail=(n,name)=>({kind:'email',account_id:'work',from:'alex@example.com',to:[name.toLowerCase()+'@example.com'],cc:[],bcc:[],subject:'New time',body:'Hello, my flight lands at 23:40 now.',label:'Send to '+name,to_name:name,part:ids[n],revision:rev(n)});
const cal={kind:'calendar',op:'update',account_id:'cal',calendar_name:'alex@example.com',title:'Flight to Lisbon',when:'Mon 11 Jan 2027, 20:50 to 23:40',start:'',end:'',part:ids[2],revision:rev(2)};
let parts,actions,status='prepared',calls=[];
const reset=()=>{parts=['The hotel desk closes at 22:00.','Dinner at 20:30 won’t work.','Your calendar has the old time.','Is the 9:00 meeting still fine?'].map((text,n)=>({id:ids[n],text,ask:n===3,state:'open',at:null}));actions=[mail(0,'Hotel'),mail(1,'Ines'),cal];calls=[]};
const card=()=>({id:sid,title:'Your flight to Lisbon now lands at 23:40',body:'That is 4 hours later. This goes with it:',status,scope:'work',created_at:NOW.toISOString(),event_ids:[],next_action:{kind:'menu',actions},next_actions:actions,matter:{parts}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card()],promises:[],connectors:[],suggestion_counts:{[status]:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');if(['confirm_action','matter_line'].includes(r.action))calls.push([r.action,r.args]);
  if(r.action==='matter_line')parts=parts.map(p=>p.id===r.args.part?{...p,state:r.args.to}:p);
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,items:[]}:{status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]]){const mobile=width<600;reset();
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-GB',timezoneId:'Europe/Brussels'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());await context.clock.setFixedTime(NOW);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  await page.goto(base);const task=page.locator('#task-'+sid),lines=task.locator('.mt-line'),dialog=page.locator('#send-dialog');await lines.first().waitFor();
  // A line for each, one main button among them, the question without a step, and no button for all of them
  assert.equal(await lines.count(),4);assert.equal(await task.locator('button.primary').count(),1);
  assert.deepEqual(await task.locator('[data-smart]').evaluateAll(l=>l.map(x=>x.textContent+'|'+x.dataset.smart)),['See message|'+rev(0),'See message|'+rev(1),'See change|'+rev(2)]);
  assert.equal(await lines.nth(3).locator('[data-smart]').count(),0);assert.equal(await lines.nth(3).locator('[data-mt-to="done"]').count(),1);
  assert.equal(await task.locator('[data-result]').count(),0);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  // No line has a Send: See message opens Ines's whole message with who gets it, and Send stands under it. The yes says what was shown
  assert.equal(await task.getByRole('button',{name:/^Send/}).count(),0);
  await lines.nth(1).locator('[data-smart]').click();await dialog.waitFor({state:'visible'});
  assert.match(await dialog.textContent(),/ines@example\.com/);assert.match(await dialog.textContent(),/Hello, my flight lands at 23:40 now\./);assert.doesNotMatch(await dialog.textContent(),/hotel@example\.com/);assert.equal(calls.length,0);
  assert.ok(await page.locator('#send-later').isHidden());
  await page.locator('#send-confirm').click();await dialog.waitFor({state:'hidden'});
  assert.deepEqual(calls.map(([name,a])=>[name,a.revision,a.revisions]),[['confirm_action',rev(1),undefined]]);
  assert.deepEqual(calls[0][1].shown,{to:['ines@example.com'],subject:'New time',body:'Hello, my flight lands at 23:40 now.'});
  // Not needed puts that line aside and nothing else, with Undo; a question is answered in place
  await lines.nth(0).locator('[data-mt-to="skipped"]').click();await task.locator('[data-mt-to="open"]').waitFor();
  assert.deepEqual([calls[1][0],calls[1][1].part,calls[1][1].to],['matter_line',ids[0],'skipped']);assert.equal(await task.locator('.mt-over').count(),1);
  await task.locator('[data-mt-to="open"]').click();await page.waitForFunction(()=>!document.querySelector('.mt-over'));
  await task.locator('[data-mt-to="done"]').click();await task.locator('.mt-over').waitFor();
  assert.deepEqual([calls[3][1].part,calls[3][1].to],[ids[3],'done']);
  // A question with choices of its own: each is one press, and says which one it was
  parts=[{id:ids[3],text:'Do you still want to go to Porto?',ask:true,state:'open',at:null,picks:[{label:'Rebook',to:'waiting'},{label:'Ask for a refund',to:'waiting'},{label:'It’s arranged',to:'done'}]}];actions=[];calls=[];
  await page.reload();await lines.first().waitFor();
  assert.deepEqual(await lines.first().locator('button').allTextContents(),['Rebook','Ask for a refund','It’s arranged']);assert.equal(await task.locator('button.primary').count(),0);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await lines.first().locator('button').nth(1).click();await page.waitForFunction(()=>!document.querySelector('[data-mt-pick]'));
  assert.deepEqual([calls[0][1].to,calls[0][1].pick],['waiting',1]);
  // In its chat, with one sent and others open: still one main button, the next Send, never Mark done beside it
  reset();parts[0]={...parts[0],state:'sent',at:NOW.toISOString()};actions[0]={...actions[0],state:{status:'sent',sent_at:NOW.toISOString()}};
  await page.reload();await lines.first().waitFor();await task.locator('a.card-chat-link').click();
  const chat=page.locator('#chat-log');await chat.locator('.mt-line').first().waitFor();
  assert.deepEqual(await chat.locator('button.primary').allTextContents(),['See message']);assert.equal(await chat.locator('.chat-options button').count()>0,true);
  await context.close();
 }
 assert.deepEqual(errors,[]);console.log('matter dashboard ok');
}finally{await browser?.close();server.close()}
