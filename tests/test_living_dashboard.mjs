import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Pages (living_pages): its own sidebar item, a page changed by saying it and by hand, what it says when it can't, and
// nothing under the field at the bottom, on a phone and a computer, light and dark, from mocked answers. Off: nothing.
const dashboard=(await dashboardPage()).replace('__BASE__','/');  // its links are #pages/<number>
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const brand={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png','/brand/favicon-32.png':'app-icon-192.png','/brand/thinking.webp':'thinking.webp'};
const at=new Date(Date.now()-42*60000).toISOString(),days=Array.from({length:30},(_,i)=>new Date(Date.UTC(2026,9,17+i)).toISOString().slice(0,10));
const line=(from,step)=>days.map((_,i)=>+(from+step*i+Math.sin(i/2)).toFixed(1)),brands=['Harbor Desk','Finch CRM','Tidewell','Marlow'];
const series=(b)=>['Lumen Labs',...b.with].map((name,k)=>({name,values:name==='Tidewell'?line(9,.1).map((v,i)=>i<10?null:v):line(20+9*k,.2)}));
const chart=b=>({key:'b2',type:'chart',title:'',name:'AI visibility',metric:'m',days:null,as:'line',unit:'%',good:'up',own:'Lumen Labs',others:brands,days_shown:days,change:[20,26.1,30],starts:null,...b,series:series(b)});
const whole=()=>({id:'note:1',title:'AI visibility',days:30,timed:true,undo:false,wants:null,read_at:at,gone:[],
 services:[{id:'rankshift',service:'rankshift',name:'Rankshift',state:'ok',updated:at,since:null,first:days[0],last:days[29]}],messages:[{id:7,title:'Quote for the garden',kind:'gmail.message',occurred_at:at}],
 blocks:[{key:'b1',type:'numbers',title:'',name:'Latest numbers',tiles:[{name:'AI visibility',unit:'%',value:26.1,good:'up',change:[20,26.1,30],rank:[3,5]},{name:'Average rank',unit:'',value:2.4,good:'down',change:null,rank:null}]},chart({with:[]}),
  {key:'b3',type:'table',find:true,title:'',name:'Quotes',columns:['Firm','Fee'],rows:[['Oak Studio','$3,200'],['Fern Works','Due 2026-11-14'],['2026-12-31 10:00','$1']],keys:['Oak Studio','Fern Works','2026-12-31 10:00'],at},
  {key:'b4',type:'list',title:'Before choosing',name:'',items:[{text:'Confirm the budget'},{text:'Ask for references',done:true}]},{key:'b5',type:'text',text:'Decide before January.'}]});
let enabled=false,page1=whole(),made=null,past=[],posts=[],next=null,down=0,opens=null,hold=null,broken=false;
const blank=()=>({...whole(),id:'note:2',title:'',timed:false,services:[],messages:[],blocks:[]});
// What the Machine does with an operation, as far as this test presses it (page_shape.apply is tested in Python)
const DO={period:(p,o)=>{p.days=o.days;return ['period',o.days]},rename:(p,o)=>{p.title=o.title;return ['renamed','']},
 move:(p,o)=>{const i=p.blocks.findIndex(b=>b.key===o.key);p.blocks.splice(o.to,0,...p.blocks.splice(i,1));return ['moved',o.key]},
 remove:(p,o)=>{const b=p.blocks.find(b=>b.key===o.key);p.blocks=p.blocks.filter(x=>x!==b);return ['removed',b.title||b.name]},
 add:(p,o)=>{const b=o.type==='list'?{key:'n'+p.blocks.length,type:'list',title:'',name:'',items:o.items.map(text=>({text}))}:{key:'n'+p.blocks.length,type:'text',text:o.text};p.blocks.push(b);return ['added',b.key]},
 set:(p,o)=>{const i=p.blocks.findIndex(b=>b.key===o.key),{op,key,cell,value,...rest}=o;let b={...p.blocks[i],...rest};if(cell)b.rows=b.rows.map(r=>r[0]===cell[0]?r.map((c,j)=>b.columns[j]===cell[1]?value:c):r);if(b.type==='chart')b=chart(b);p.blocks[i]=b;return ['changed',key]}};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');const send=x=>res.end(JSON.stringify(x));
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return send({living_pages:enabled,suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
 if(url.pathname==='/api/action'){let raw='';for await(const chunk of req)raw+=chunk;const p=JSON.parse(raw),a=p.args||{};if(p.action!=='living_page')return send({});posts.push(a);
  const now=a.id==='note:2'?made:page1,copy=()=>past.push(structuredClone(now));
  if(a.op==='list')return send({items:(page1?[page1]:[]).concat(made?[made]:[]).map(x=>({id:x.id,name:x.title,changed:at,...x.work?{making:true}:{}}))});
  if(a.op==='new'){made=blank();return send({id:made.id})}
  if(a.op==='read'&&a.first&&opens)return send({page:opens});
  if(a.op==='read'&&!a.first){await hold;if(broken){res.statusCode=502;return send({error:'no'})}}
  if(a.op==='read'&&down){down=0;res.statusCode=502;return send({error:'no'})}
  if(a.op==='read')return send({page:now,done:[],cannot:null,starts:now.blocks.length?[]:['AI visibility against Harbor Desk, last 30 days']});
  if(a.op==='who'){const all=Array.from({length:a.group==null?40:75},(_,i)=>[{to:'email:p'+i+'@example.com',text:'Person '+i},i?'Founder':'','2026-11-14']);return send({rows:all,total:all.length})}
  if(a.op==='stop'||a.op==='go'){now.work={...now.work,state:a.op==='stop'?'part':'running',why:a.op==='stop'?'stopped':null,doing:null};return send({page:now,done:[],cannot:null})}
  if(a.op==='undo'){const was=past.pop();a.id==='note:2'?made=was:page1=was;return send({page:was,done:[],cannot:null})}
  if(a.op==='shape'){if(a.say!=null){const [wait,answer]=next;await new Promise(r=>setTimeout(r,wait));if(answer==='fail'){res.statusCode=500;return send({error:'no'})}if(answer.slow)return send({slow:true});if(answer.work){Object.assign(now,answer);return send({page:now,done:[['renamed','Garden'],['added','b1']],cannot:null})}if(answer.wants){now.wants=answer.wants;now.title='Failed payments';return send({page:now,done:[],cannot:null})}
    if(!answer.ops)return send({page:now,done:[],cannot:answer.cannot});copy();a.ops=answer.ops}else copy();
   const done=a.ops.map(o=>DO[o.op](now,o));now.undo=true;return send({page:now,done,cannot:null})}
  return send({})}
 if(brand[url.pathname]){res.setHeader('Content-Type',url.pathname.endsWith('.webp')?'image/webp':'image/png');res.end(await readFile(new URL('../brand/'+brand[url.pathname],import.meta.url)));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
const still=page=>page.waitForFunction(()=>[...document.images].every(i=>i.complete)&&document.getAnimations().every(a=>a.playState!=='running'||a.effect.getTiming().iterations===Infinity));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[390,844],[1440,900]]){const phone=width<600,tag=`${width}-${scheme}`;
  const context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,locale:'en-GB',colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(tag+': '+e.message));page.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))console.error('Error in the console:',m.text().slice(0,300))});page.setDefaultTimeout(10000);
  const shot=async n=>{await page.evaluate(()=>document.fonts.ready);await still(page);if(shots)await page.screenshot({path:`${shots}/${n}-${tag}.png`})};
  const card=k=>page.locator(`[data-key="${k}"]`),note=page.locator('.pg-note'),field=page.locator('#pg-ask'),send=page.locator('.pg-say .chat-send');
  const menu=async(k,name)=>{await card(k).locator('.pg-grip>summary').click();await card(k).locator('.pg-grip').getByRole('menuitem',{name,exact:true}).click()};
  const say=async(text,wait,answer)=>{next=[wait,answer];await field.fill(text);await send.click()};
  const last=()=>posts.findLast(a=>a.op==='shape');
  // off: no Pages in the sidebar, nothing asked
  enabled=false;page1=whole();made=null;past=[];posts=[];await page.goto(base+'#pages');await page.locator('#suggestions').waitFor();await page.waitForFunction(()=>typeof state==='object'&&state!==null);
  assert.equal(await page.locator('#tab-pages').isHidden(),true);assert.equal(await page.locator('#pages').isHidden(),true);assert.equal(posts.length,0);
  // on: the list, then the page
  enabled=true;await page.reload();await page.locator('.pg-list a').waitFor();assert.equal(await page.locator('#tab-pages').getAttribute('aria-current'),'page');await shot('list');
  // opened from far down the list, a page starts at its top; back, the list is where it was
  await page.evaluate(()=>{document.querySelector('#pages').style.paddingTop='1500px'});await page.locator('.pg-list a').click();
  await page.locator('.pg-plot svg').waitFor({state:'attached'});await page.waitForFunction(()=>scrollY===0);
  await page.evaluate(()=>{location.hash='pages'});await page.locator('.pg-list a').waitFor();await page.waitForFunction(()=>scrollY>500);
  await page.locator('.pg-list a').click();await page.locator('.pg-plot svg').waitFor();await page.evaluate(()=>{document.querySelector('#pages').style.paddingTop=''});
  assert.equal(await page.locator('[data-pg-title]').inputValue(),'AI visibility');assert.match(await page.locator('.pg-src>summary').innerText(),/^Rankshift, Your messages · /);
  assert.equal(await page.locator('.pg-lead').innerText(),'↑Up from 20.0% to 26.1% in 30 days');assert.equal(await page.locator('.pg-plot path.line').count(),1);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth)<=width);await shot('page');
  // the day under the finger, in the names below
  const box=await page.locator('.pg-plot svg').boundingBox();await page.locator('.pg-plot svg').dispatchEvent('pointerdown',{clientX:box.x+box.width/2,clientY:box.y+50,pointerType:'touch'});
  assert.match(await page.locator('.pg-plot .day').textContent(),/Oct|Nov/);
  // a brand compared: a second line, a gap where it has no numbers, and off again
  await card('b2').locator('.pg-with>summary').click();await card('b2').locator('.pg-with [data-brand="Tidewell"]').click();await page.waitForFunction(()=>document.querySelectorAll('.pg-plot path.line').length===2);
  assert.deepEqual(last().ops,[{key:'b2',op:'set',with:['Tidewell']}]);assert.ok((await page.locator('.pg-plot path.line.s1').getAttribute('d')).startsWith('M'));
  await card('b2').locator('.pg-line [data-brand="Tidewell"]').click();await page.waitForFunction(()=>document.querySelectorAll('.pg-plot path.line').length===1);
  // by hand: period, order, name, removed and back
  await page.locator('.pg-sub select').selectOption('90');await note.filter({hasText:'Last 90 days'}).waitFor();
  await menu('b4','Move up');await page.waitForFunction(()=>document.querySelectorAll('.pg-b')[2].dataset.key==='b4');
  await menu('b2','Rename');await card('b2').locator('h3 textarea').fill('How visible');await card('b2').locator('h3 textarea').press('Enter');await card('b2').locator('h3').filter({hasText:'How visible'}).waitFor();
  await menu('b1','Remove');await card('b1').waitFor({state:'detached'});await shot('undo');await note.getByRole('button',{name:'Undo'}).click();await card('b1').waitFor();
  // a cell of a table read from messages, the owner's words, an item
  const cells=(await card('b3').locator('td').allTextContents()).join('|');assert.ok(!/\d{4}-\d\d/.test(cells)&&/Due 14\u00a0Nov|Due Nov\u00a014/.test(cells),cells);
  await card('b3').locator('.pg-cell').first().click();await card('b3').locator('td textarea').fill('$2,950');await card('b3').locator('td textarea').press('Enter');await card('b3').getByText('$2,950').waitFor();
  assert.deepEqual(last().ops,[{op:'set',key:'b3',cell:['Oak Studio','Fee'],value:'$2,950'}]);
  await page.locator('[data-pg-write]').fill('- Script\n- Pick a date');await page.locator('[data-pg-write]').blur();await page.waitForFunction(()=>document.querySelectorAll('.pg-items').length===2);assert.deepEqual(last().ops[0].items,['Script','Pick a date']);
  await card('b4').locator('[data-pg-done="0"]').check();await page.waitForFunction(()=>pagesShown.blocks.find(b=>b.key==='b4').items[0].done);
  // the end of the page and the line with Undo stay clear of each other
  await page.evaluate(()=>scrollTo(0,document.documentElement.scrollHeight));
  const [end,strip]=await page.evaluate(()=>[document.querySelector('.pg-write').getBoundingClientRect().bottom,document.querySelector('.pg-say').getBoundingClientRect().top]);assert.ok(end<=strip+1,`${end} under ${strip}`);assert.ok(await note.isVisible());
  // said: the page stays usable meanwhile
  await say('compare with Harbor Desk',1200,{ops:[{op:'set',key:'b2',with:['Harbor Desk']}]});await note.filter({hasText:'Changing the page'}).waitFor();
  await page.locator('.pg-sub select').selectOption('7');await page.waitForFunction(()=>pagesShown.days===7);assert.ok(await page.locator('.pg-work').isVisible());
  await note.filter({hasText:'Changed: How visible'}).waitFor();assert.equal(await field.inputValue(),'');assert.equal(await page.evaluate(()=>pagesShown.days),7);await shot('said');
  // too slow, and not reached: nothing changed, the words are still there, Try again sends them
  for(const [answer,text] of [[{slow:true},'That took too long, so nothing changed.'],['fail','That didn’t work, so nothing changed.']]){
   await say('last month',20,answer);await note.filter({hasText:text}).waitFor();assert.equal(await field.inputValue(),'last month');if(answer.slow)await shot('slow');
   next=[20,{ops:[{op:'period',days:30}]}];await note.getByRole('button',{name:'Try again'}).click();await note.filter({hasText:'Last 30 days'}).waitFor()}
  // it can't: one line and one way on
  await say('add Acme',20,{cannot:{why:'brand',name:'Rankshift',what:'Acme',has:'Harbor Desk, Finch CRM'}});await note.filter({hasText:'Rankshift doesn’t follow Acme. It follows Harbor Desk, Finch CRM.'}).waitFor();
  for(const [cannot,text] of [[{why:'same',what:'By AI model'},'“By AI model” already shows that.'],[{why:'same',what:''},'The page already shows that.'],[{why:'unsaid'},'It wasn’t clear what to change. Name the part of the page and what it should show.'],
   [{why:'page',what:'pie chart'},'A page can’t do this: pie chart. It can show numbers, charts over time, tables, lists and your own words.'],[{why:'compare',name:'Trakkr',what:'By AI model'},'Trakkr gives only the latest numbers for “By AI model”, so there is no period before to compare with.'],
   [{why:'compare',has:['Brands in AI answers','By AI model']},'Charts and numbers compare the first day with the last. These tables compare with the period before: Brands in AI answers, By AI model.'],
   [{why:'data',what:'visitors per country'},'Nothing was found about “visitors per country”.']]){
   await say('x',20,{cannot});await note.filter({hasText:text}).waitFor();assert.equal(await note.locator('a').count(),0);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('cannot-'+cannot.why+(cannot.name?'-latest':''))}
  await say('failed payments',20,{cannot:{why:'connect',service:'stripe',name:'Stripe'}});await note.filter({hasText:'That needs Stripe.'}).waitFor();assert.equal(await note.locator('a').getAttribute('href'),'#connect=stripe');
  // the source can't be read
  page1.services[0]={...page1.services[0],state:'off',since:at};await page.reload();await page.locator('.pg-off').filter({hasText:'Rankshift can’t be read since'}).waitFor();
  // a new page: blank at once; it waits for a service with one button
  await page.goto(base+'#pages');await page.locator('.pg-list a').first().waitFor();
  if(phone){await page.locator('#new-card-top').click();const first=page.locator('#new-menu [data-new-what]').first();assert.equal(await first.getAttribute('data-new-what'),'page');await first.click()}else await page.locator('.head-modes [data-pg=new]').click();
  await page.locator('.pg-say .chat-say').waitFor();assert.equal(await page.locator('.pg-b').count(),0);await shot('new');
  await say('our failed payments',20,{wants:{say:'our failed payments',why:'connect',service:'stripe',name:'Stripe'}});await page.locator('.pg-wants').filter({hasText:'Connect Stripe to see this.'}).waitFor();assert.equal(await page.locator('.pg-wants button').count(),1);await shot('waits');
  // work: its plan at once, filled part by part, stopped and gone on with, and what is missing
  const soon=(key,name)=>({key,type:'table',find:true,title:name,name,columns:[],rows:[],keys:[],at:'',wait:true,missing:''}),table={...page1.blocks.find(b=>b.key==='b3'),key:'b1',title:'Garden quotes',name:'Garden quotes'};
  const work=(state,more)=>({state,why:null,until:null,doing:null,say:'x',quiet:null,...more});made=blank();await page.goto(base+'#pages/2');await page.locator('#pg-ask').waitFor();
  await say('compare the garden quotes and who complained',20,{title:'Garden',wants:null,blocks:[soon('b1','Garden quotes'),soon('b2','Complaints')],work:work('running')});
  await note.filter({hasText:'Looking in your messages…'}).waitFor();assert.equal(await page.locator('.pg-soon').count(),2);assert.equal(await page.locator('[data-pg-title]').inputValue(),'Garden');assert.equal(await field.isEditable(),true);await shot('making');
  down=1;await page.waitForResponse(r=>r.status()===502);  // The Machine restarts: the page looks again by itself
  made.work.doing={do:'search',what:'garden quote'};await note.filter({hasText:'Searching for “garden quote”…'}).waitFor();
  await field.fill('and the');made.blocks[0]=table;await page.evaluate('pgAgain()');assert.equal(await field.inputValue(),'and the');await field.fill('');await field.blur();
  await card('b1').getByText('Oak Studio').waitFor();assert.equal(await page.locator('.pg-soon').count(),1);await shot('making-part');
  await note.getByRole('button',{name:'Stop'}).click();await note.filter({hasText:'Stopped. Part of the page isn’t filled.'}).waitFor();await card('b2').getByText('Not filled yet').waitFor();await shot('stopped');
  await note.getByRole('button',{name:'Go on'}).click();await page.locator('.pg-soon').waitFor();
  for(const [w,text,name] of [[work('part',{why:'more'}),'Part of the page isn’t filled yet.','part'],[work('part',{why:'failed'}),'It stopped halfway.','failed'],[work('part',{why:'limit',fast:true}),'Your AI is at its limit. Try again later. Try again','fast-limit'],[work('waiting',{behind:true}),'Waits for another page to be ready…','queued'],
   [work('waiting',{why:'limit',until:Date.now()/1000+3600}),'Your AI is at its limit. Goes on after','limit']]){made.work=w;await page.reload();await note.filter({hasText:text}).waitFor();assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('work-'+name)}
  await page.goto(base+'#pages');await page.locator('.pg-list').getByText('Being made').waitFor();await shot('list-making');
  made.work=work('running');await page.goto(base+'#pages/2');await page.locator('.pg-soon').waitFor();made.work=null;made.blocks[0]={...table,missing:'the first plan'};made.blocks[1]={...soon('b2','Complaints'),wait:null,missing:'customers who complained'};
  await note.filter({hasText:'The page is ready'}).waitFor({timeout:8000});await card('b1').getByText('Not found: the first plan').waitFor();await card('b2').getByText('Nothing was found about “customers who complained”.').waitFor();await shot('missing');const year=new Date().getFullYear(),read={n:14,first:year+'-03',last:year+'-12',other:false};made.blocks[0]={...table,unsure:true,read};made.blocks[1]={...made.blocks[1],read:{n:1,first:year-1+'-11',last:year-1+'-11',other:false}};
  await page.reload();await card('b1').getByText('There may be more than this.').waitFor();await card('b1').getByText('From 14 messages, March to December.').waitFor();await card('b2').getByText(`Looked in 1 message, November ${year-1}.`).waitFor();await shot('unsure');
  await card('b2').getByRole('button',{name:'Look again'}).click();await page.waitForFunction(()=>pagesShown.work);assert.equal(posts.at(-1).op==='go'||posts.some(a=>a.op==='go'),true);
  // what the Machine keeps: a count opens its names, a list says how many of all it shows, and a meeting opens itself
  const person=i=>[{to:'email:p'+i+'@example.com',text:'Person '+i},'Founder','2026-11-14'],kept={type:'table',title:''},group=(key,n)=>({key,name:key==='founder'?'Founders and CEOs':key,n});
  made=null;page1={...whole(),blocks:[{...kept,key:'b1',name:'People by position',what:'309 people · LinkedIn',counts:[group('founder',75),...Array.from({length:17},(_,i)=>group('group '+i,20-i))],note:'Some have more than one.'},
   {...kept,key:'b2',name:'People',what:'40 people',columns:['Person','Position or organization','Last contact'],rows:Array.from({length:30},(_,i)=>person(i)),total:40,more:10},
   {...kept,key:'b3',name:'Meetings',columns:['Meeting','Who','When'],rows:[[{event:7,kind:'calendar.event',text:'Harbor check-in'},'Ada','2026-11-14 11:00']],total:1,more:0},
   {key:'b4',type:'numbers',title:'',name:'Five',tiles:['One','Two','Three','Four','Five'].map((name,i)=>({name,unit:'',value:i,good:'',before:1}))},{...chart({with:[]}),key:'b5',ends:days[24]}]};
  await page.goto(base+'#pages/1');await page.reload();const founders=card('b1').locator('.pg-bar').first();await founders.waitFor();assert.equal(await card('b1').locator('.pg-bars').first().locator(':scope>.pg-bar').count(),15);
  await card('b1').getByText('309 people · LinkedIn').waitFor();await card('b1').getByText('And 3 more').waitFor();await card('b5').getByText(/^Its last numbers are from /).waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('kept');
  await founders.locator('summary').click();await founders.getByRole('link',{name:'Person 74'}).waitFor();assert.equal(await founders.getByRole('link').count(),75);assert.equal(posts.findLast(a=>a.op==='who').group,'founder');await shot('kept-open');
  await card('b2').getByText('30 of 40 shown').waitFor();await card('b2').getByRole('button',{name:'Show all'}).click();await card('b2').getByRole('link',{name:'Person 39'}).waitFor();assert.equal(await card('b2').getByText('shown').count(),0);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await card('b3').getByRole('button',{name:'Harbor check-in'}).waitFor();
  // one answer large on top of the rows it rests on, or that it can't be worked out
  const bills={...kept,columns:['Month','Amount'],rows:[['January','€182.00'],['July','€78.00'],['October','€78.00']],total:3,more:0};
  page1={...whole(),blocks:[{...bills,key:'b1',name:'Energy bills',answers:[{name:'Total',value:'€338.00',rests:'3 added up'},{name:'Lowest',value:'€78.00',rests:'',shared:['July','October'],more:0}]},
   {...bills,key:'b2',name:'Bathroom',columns:['Project','Stage'],rows:[[{to:'project:8',text:'Bathroom'},'Being done']],answers:[{name:'Stage',value:'Being done',rests:{to:'project:8',text:'Bathroom'}}]},
   {...bills,key:'b3',name:'Two currencies',unanswered:true}]};
  await page.reload();const answer=card('b1').locator('.pg-answer');await answer.getByText('€338.00').waitFor();await answer.getByText('July, October').waitFor();
  assert.ok(await page.evaluate(()=>document.querySelector('.pg-answer').getBoundingClientRect().bottom<document.querySelector('.pg-card table').getBoundingClientRect().top));
  await card('b2').locator('.pg-answer').getByRole('link',{name:'Bathroom'}).waitFor();await card('b3').getByText('What you asked can’t be worked out from this.').waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('answers');
  // opened: its numbers as they were last drawn, at once; then they change in place, not under an open menu; late or not at all, the page stays and one line says so
  let go;hold=new Promise(r=>go=r);page1=whole();const hour=new Date(Date.now()-3600000).toISOString(),was=whole();was.blocks[0].tiles[0].value=24.5;was.blocks[2]={key:'b3',type:'table',title:'Quotes',soon:true};
  opens={...was,first:hour,messages:[],rested:true};await page.goto(base+'#pages');await page.locator('.pg-list a').first().click();await card('b1').getByText('24.5%').waitFor();await card('b3').locator('.pg-soon').waitFor();
  await page.locator('.pg-src>summary').filter({hasText:'Your messages'}).waitFor();assert.equal(await page.locator('.pg-old').count(),0);await shot('opened');
  await card('b1').locator('.pg-grip>summary').click();const place=await card('b2').boundingBox();go();await page.waitForTimeout(1200);await card('b1').getByText('24.5%').waitFor();assert.equal(await card('b1').locator('.pg-grip[open]').count(),1);
  await card('b1').locator('.pg-grip>summary').click();await card('b1').getByText('26.1%').first().waitFor();assert.deepEqual(await card('b2').boundingBox(),place);await card('b3').getByText('Oak Studio').waitFor();
  if(phone&&scheme==='light'){hold=new Promise(r=>go=r);await page.reload();await page.locator('.pg-old').filter({hasText:'Still reading. These numbers are from'}).waitFor();await shot('opened-slow');go();await page.locator('.pg-old').waitFor({state:'detached'})}
  broken=true;await page.reload();await page.locator('.pg-old').filter({hasText:'Couldn’t read the latest numbers. These are from'}).waitFor();await card('b1').getByText('24.5%').waitFor();assert.equal(await page.locator('.graph-load-failed').count(),0);await shot('opened-failed');
  broken=false;await card('b1').getByText('26.1%').first().waitFor();await page.locator('.pg-old').waitFor({state:'detached'});opens=hold=null;
  await context.close()}
 assert.deepEqual(errors,[]);
}catch(e){for(const c of browser?.contexts()||[])for(const p of c.pages())console.error('Error on the page:',errors,(await p.locator('main').innerText()).slice(0,600).replace(/\n+/g,' | '));throw e}
finally{await browser?.close();server.close()}
