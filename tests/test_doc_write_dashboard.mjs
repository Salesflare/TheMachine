// A doc write on a to-do (machine/sending/doc_writes.py): an edit shows each paragraph before and after, a new doc shows in full, and
// Review changes / Review and create open a dialog that confirms that revision only. The Docs card says what it may
// write and offers Allow edits. Synthetic data, a local fixture server, nothing written.
import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests,waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage();
const editId='1234567890abcdef',newId='0011223344556677',doneId='8899aabbccddeeff';
const edit={kind:'doc_write',op:'edit',label:'Save changes',revision:'1234567890ab',account_id:'docs',provider:'microsoft',file_id:'d1!i1',
  doc_title:'Q4 pricing',version:'c1',url:'https://contoso.sharepoint.example/q4',changes:[
   {find:'week 2',replace:'week 3',before:'We launch the new seat price in week 2, after the review.',after:'We launch the new seat price in week 3, after the review.'},
   {after:'Pricing',insert:'## Renewals\nRenewals before December keep the old seat price.',before:'Pricing'},
   {append:'Owner: sales ops'}]};
const create={kind:'doc_write',op:'create',label:'Create doc',revision:'abcdefabcdef',account_id:'docs',provider:'google',account_name:'owner@example.com',
  title:'Launch notes',url:'javascript:alert(1)',body:'# Launch notes\nThe launch moves to week 3.\n## Next steps\nTell the partners on Friday.'};
const saved={...edit,revision:'555555555555',state:{status:'sent',message_id:'docwrite:d1!i1',sent_at:new Date().toISOString()}};
const made={...create,revision:'666666666666',provider:'microsoft',state:{status:'sent',message_id:'docwrite:d1!n1',sent_at:new Date().toISOString()}},madeId='7766554433221100';
// A new Google Doc made while the to-do was prepared, no OK asked (Store.make_new_docs): its link from the write's state
const gdocUrl='https://docs.google.com/document/d/1AbCdEfGhIjKlMnOpQrStUvWxYz0123456789/edit';
const madeNow={...create,revision:'777777777777',url:undefined,last:true,state:{status:'sent',message_id:'docwrite:1AbCdEfGhIjKlMnOpQrStUvWxYz0123456789',url:gdocUrl,sent_at:new Date().toISOString()}},madeNowId='1122334455667788';
// One Google refused: the line says what was refused, and Review and create tries again
const refusedLine='Google Docs is turned off for this Google sign-in, so it can’t write docs. Nothing was changed.';
const refused={...create,revision:'888888888888',url:undefined,state:{status:'failed',error:refusedLine}},refusedId='99aa88bb77cc66dd';
// Done, with a reply too: a doc write saved without a label (a Machine-made edit) says what happened, no "undefined: "
const {label:_l,...unlabeled}={...saved,revision:'999999999999'},doneTwoId='aabbccddeeff0011';
const reply={kind:'email',label:'Send reply',revision:'aaaaaaaaaaaa',to:'pat@example.com',subject:'Q4 pricing',body:'Moved it to week 3.',state:{status:'sent',sent_at:new Date().toISOString()}};
const docs=(extra)=>({id:'docs',display_name:'Work docs',email:'owner@example.com',service:'docs',transport:'broker',boundary:'work',events:3,recent_events:3,
  last_success:new Date().toISOString(),docs_provider:'microsoft',docs_replies:false,docs_writes:[],...extra});
let connectors=[docs({docs_write_signin:'microsoft_docs_write',connect_name:'docs'})];
const card=(id,title,a,extra={})=>({id,title,body:'Drafted the change.',status:'prepared',event_ids:[1],next_action:a,next_actions:[a],
  outcome:JSON.stringify({state:'needs_you',needs:'Check the change and save it'}),scope:'work',created_at:new Date().toISOString(),...extra});
const state=()=>({suggestions:[card(editId,'Move the launch in Q4 pricing',edit),card(newId,'Write up the launch notes',create),
  card(doneId,'Fix the owner line',saved,{status:'completed',outcome:null}),card(madeId,'Partner copy',made),
  card(madeNowId,'Listing entry for a partner',madeNow,{body:'Made the listing entry in Google Docs.',outcome:JSON.stringify({state:'needs_you',needs:'Open the doc and check it'})}),
  card(refusedId,'Partner one-pager',refused,{body:'Wrote the one-pager for Google Docs.'}),
  {...card(doneTwoId,'Fix the launch week',unlabeled,{status:'completed',outcome:null}),next_actions:[unlabeled,reply]}],
  connectors,suggestion_counts:{prepared:2},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
const calls=[],errors=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){let b='';for await(const c of req)b+=c;if(!b.includes('"todo_ready"'))calls.push(JSON.parse(b));res.end(JSON.stringify({status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOT_DIR;if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'dark'],[1440,900,'light'],[1440,700,'light']]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();trackRequests(page);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  await page.evaluate(()=>refresh());
  const name=`${width}x${height}-${scheme}`;
  // The edit on its to-do: where, and each paragraph before and after, what goes struck through, what comes marked
  const task=page.locator(`#task-${editId}`);
  await task.waitFor();
  const box=task.locator('.draft.doc-write');
  assert.match(await box.locator('.dm').textContent(),/^Edit “Q4 pricing” in Word/);
  assert.equal(await box.locator('del').first().textContent(),'week 2');
  assert.equal(await box.locator('ins').first().textContent(),'week 3');
  assert.equal(await box.locator('.dw-h2').textContent(),'Renewals');
  assert.ok((await box.textContent()).includes('Add at the end'));
  assert.equal(await task.locator(`[data-smart="${edit.revision}"]`).textContent(),'Review changes');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll at '+name);
  assert.equal(await box.locator('a').getAttribute('href'),edit.url);
  assert.equal(await page.locator(`#task-${newId} .draft.doc-write a`).count(),0,'a javascript: link is not a link');
  if(shots)await task.screenshot({path:`${shots}/edit-todo-${name}.png`});
  // New text for Google Docs shows as the doc gets it: "- " lines as bullets, **bold**, *italic*, a link with its address;
  // Word keeps the characters as they are (doc_writes.google_lines)
  const preview=await page.evaluate(()=>[['google'],['microsoft']].map(([provider])=>{const d=document.createElement('div');
   setHTML(d,docWriteHtml({op:'edit',provider,changes:[{after:'A',before:'A',insert:'- Send the **draft**\nSee [the site](https://example.com) *now*'}]}));
   return [d.querySelector('b')?.textContent,d.querySelector('i')?.textContent,d.querySelector('u')?.textContent,[...d.querySelectorAll('.dw-p')].map(p=>p.textContent).join('|')]}));
  assert.deepEqual(preview[0],['draft','now','the site','• Send the draft|See the site (https://example.com) now']);
  assert.deepEqual(preview[1],[undefined,undefined,undefined,'- Send the **draft**|See [the site](https://example.com) *now*']);
  // Review changes: the dialog shows the whole change again; nothing is written before Save
  await task.locator(`[data-smart="${edit.revision}"]`).click();
  await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.equal(await page.locator('#send-title').textContent(),'Save these changes?');
  assert.equal(await page.locator('#send-confirm').textContent(),'Save');
  assert.ok((await page.locator('#send-head').textContent()).includes('Q4 pricing'));
  assert.equal(await page.locator('#send-preview del').count(),1);
  assert.ok(await page.locator('#send-editor').isHidden()&&await page.locator('#send-edit').isHidden(),'no editing a doc write here');
  assert.ok((await page.locator('#send-fine').textContent()).includes('only if the doc hasn’t changed'));
  assert.equal(calls.filter(c=>c.action==='confirm_action').length,0);
  if(shots)await page.screenshot({path:`${shots}/edit-dialog-${name}.png`});
  await page.locator('#send-confirm').click();
  await waitForAction(calls,'confirm_action');
  const confirm=calls.find(c=>c.action==='confirm_action');
  assert.equal(confirm.args.suggestion_id,editId);assert.equal(confirm.args.revision,edit.revision);
  calls.length=0;
  await quiet(page);  // the confirm's refresh draws the to-dos again
  // A new doc: all of it, headings as headings; Review and create, then Create
  const fresh=page.locator(`#task-${newId}`);
  assert.match(await fresh.locator('.draft.doc-write .dm').textContent(),/^New doc in Google Docs/);
  assert.equal(await fresh.locator('.dw-h1').first().textContent(),'Launch notes');
  assert.equal(await fresh.locator('.dw-h1').count(),1,'the title once, though the body starts with it too');
  assert.ok((await fresh.locator('.draft.doc-write').textContent()).includes('Tell the partners on Friday.'));
  if(shots)await fresh.screenshot({path:`${shots}/create-todo-${name}.png`});
  await fresh.locator(`[data-smart="${create.revision}"]`).click();
  await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.equal(await page.locator('#send-title').textContent(),'Create this doc?');
  assert.equal(await page.locator('#send-confirm').textContent(),'Create');
  if(shots)await page.screenshot({path:`${shots}/create-dialog-${name}.png`});
  await page.locator('#send-dialog .snooze-heading button').click();
  assert.equal(calls.filter(c=>c.action==='confirm_action').length,0);
  // Saved: what happened, without "You"
  await page.evaluate(()=>{const d=$('#finished-list');if(d&&!d.open){d.open=true;listShow(d)}});  // Done draws its rows as it opens
  const text=await page.locator(`#task-${doneId}`).evaluate(n=>n.textContent);
  assert.match(text,/Changes saved in the doc( at \d\d:\d\d)?\./);
  assert.ok(!/\bYou (saved|changed|edited)/.test(text));
  const two=page.locator(`#task-${doneTwoId}`),twoText=await two.evaluate(n=>n.textContent);
  assert.match(twoText,/Changes saved in the doc( at \d\d:\d\d)?\./);
  assert.ok(!twoText.includes('undefined'),'no "undefined: " before an unlabeled write: '+twoText);
  if(shots){await page.evaluate(()=>{document.querySelector('#finished-list').open=true});await two.screenshot({path:`${shots}/done-two-todo-${name}.png`});await page.evaluate(()=>{document.querySelector('#finished-list').open=false})}
  // A created doc on a to-do that goes on (the reply with its link): in Word, its title once
  const madeBox=page.locator(`#task-${madeId} .draft.doc-write`);
  assert.match(await madeBox.locator('.dm').textContent(),/^Created in Word/);
  assert.equal(await madeBox.locator('.dw-h1').count(),1);
  if(shots)await page.locator(`#task-${madeId}`).screenshot({path:`${shots}/created-todo-${name}.png`});
  if(shots){await page.evaluate(()=>document.querySelector('#toast')?.classList.remove('show'));await page.waitForTimeout(500)}  // the earlier confirm's toast, out of the shots
  // Made while prepared: Open the doc leads (a new tab), then Mark done and Ask for changes, Snooze in the …; no Review and create
  const now=page.locator(`#task-${madeNowId}`);
  assert.match(await now.locator('.draft.doc-write .dm').textContent(),/^Created in Google Docs$/);
  const row=now.locator('.actions').last(),lead=row.locator(':scope > :first-child');
  assert.equal(await lead.textContent(),'Open the doc');
  assert.equal(await lead.getAttribute('href'),gdocUrl);
  assert.equal(await lead.getAttribute('target'),'_blank');
  assert.match(await lead.getAttribute('class'),/\bprimary\b/);
  assert.deepEqual(await row.locator(':scope > button:not([hidden])').allTextContents(),['Mark done','Ask for changes']);
  assert.ok((await row.locator('.more-menu').textContent()).includes('Snooze'));
  assert.equal(await now.locator(`[data-smart="${madeNow.revision}"]`).count(),0);
  // In Word, with no link to open: Mark done leads
  assert.equal(await page.locator(`#task-${madeId} .actions .primary`).first().textContent(),'Mark done');
  assert.match(await now.textContent(),/Doc created( at \d\d:\d\d)?\./);
  if(shots)await now.screenshot({path:`${shots}/made-now-todo-${name}.png`});
  // Refused: the plain line, and Review and create to try it again
  const no=page.locator(`#task-${refusedId}`);
  assert.ok((await no.textContent()).includes(refusedLine));
  assert.ok(!/error 403/.test(await no.textContent()));
  assert.equal(await no.locator(`[data-smart="${refused.revision}"]`).textContent(),'Review and create');
  assert.equal(await no.locator('.draft.doc-write .dm a').count(),0);
  if(shots)await no.screenshot({path:`${shots}/refused-todo-${name}.png`});
  // The Docs card: what it may write, and Allow edits until it may
  await page.evaluate(()=>document.querySelector('nav [data-tab="health"]').click());
  await page.evaluate(()=>showHealthPane('other'));  // no group in the fixture: Other
  const conn=page.locator('[data-conn="docs"]');
  await conn.waitFor();if(await conn.locator('[data-conn-open]').getAttribute('aria-expanded')==='false')await conn.locator('[data-conn-open]').click();
  assert.ok((await conn.textContent()).includes('Can’t create or edit docs yet.'));
  const allow=conn.locator('button',{hasText:'Allow edits'});
  assert.equal(await allow.getAttribute('data-signin-source'),'microsoft_docs_write');
  assert.equal(await allow.getAttribute('data-signin'),null);  // not the Machine browser's sign-in dialog
  if(shots)await conn.screenshot({path:`${shots}/docs-card-${name}.png`});
  connectors=[docs({docs_writes:['create','edit']})];
  await page.evaluate(()=>refresh());await quiet(page);
  assert.ok((await conn.textContent()).includes('Creates private docs. Edits docs only after you OK each change.'));
  assert.equal(await conn.locator('button',{hasText:'Allow edits'}).count(),0);
  // A hosted Machine's own Google Docs sign-in (documents and drive.file): it says what it can open, nothing more
  connectors=[docs({docs_provider:'google',docs_linked_only:true,own_grant:true,docs_writes:['create','edit']})];
  await page.evaluate(()=>refresh());await quiet(page);
  const narrow=await conn.textContent();
  assert.ok(narrow.includes('Opens only docs linked in your mail and the docs it makes.'),narrow);
  assert.ok(!narrow.includes('Google Docs. Opens'),'the card names Google Docs already: '+narrow);
  assert.ok(!narrow.includes('Reads comments'),narrow);
  if(shots)await conn.screenshot({path:`${shots}/docs-card-google-hosted-${name}.png`});
  connectors=[docs({docs_provider:'google',docs_writes:['create','edit']})];
  await page.evaluate(()=>refresh());await quiet(page);
  assert.ok((await conn.textContent()).includes('Google Docs. Reads comments, mentions, suggestions and shares.'));
  connectors=[docs({docs_write_signin:'microsoft_docs_write',connect_name:'docs'})];
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
