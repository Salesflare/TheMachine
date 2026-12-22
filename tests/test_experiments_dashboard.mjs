import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Tests of a goal (dashboard/todos-experiment.js): the to-do shows the whole design it gets, its one main button sends
// that design's digest, and the goal's form and row turn them on, pause them and show what came of them. All mocked.
const dashboard=await dashboardPage(),now=new Date().toISOString(),digest='d'.repeat(64);
const design={title:'2 pages to get named by AI',hypothesis:'HYPOTHESIS',evidence:[{topic:'TOPIC-A',share:.04,rivals:['RIVAL'],cited:['cited.example']},{topic:'TOPIC-B',share:.1,rivals:['OTHER'],cited:[]}],
 change:[{topic:'TOPIC-A',where:'',title:'PAGE-ONE',text:'# HEAD-ONE\n\nTEXT-ONE <b>x</b> and **BOLD**.\n\n## HEAD-TWO\n- ITEM',questions:['QUESTION-ONE?']},{topic:'TOPIC-B',where:'https://acme.example/plan',title:'PAGE-TWO',text:'TEXT-TWO',questions:['QUESTION-TWO?']}],
 baseline:{brand:'BRAND',share:.15,smallest:.12,topics:{a:'TOPIC-A',b:'TOPIC-B',c:'UNTOUCHED'},changed:['TOPIC-A','TOPIC-B']},kind:'randomized',days:42,guardrails:['GUARDRAIL'],stop:'STOPPING',risks:'RISKS',steps:['start']};
const card=(id,title,experiment)=>({id,title,body:'Nothing happens until you start it.',status:'pending',scope:'work',created_at:now,event_ids:[1],experiment});
const proposal=card('f1e2d3c4b5a69788',design.title,{id:'ex_1',goal_id:1,state:'ready',design,digest});
const told=card('abcabcabcabcabc1','Result: 2 pages',{id:'ex_0',goal_id:1,state:'finished',result:true});
told.body='It worked. RESULT-SENTENCE';
const goal=()=>({id:1,text:'Get named by AI',area:'work',status:'active',success:'',experiments:{state:'on',budget:'low',line:'',waiting:{id:proposal.id,title:'WAITING'},running:[{id:'ex_2',title:'RUNNING',line:'Day 3 of 42'}],learned:[{title:'x',line:'LEARNED',topics:['TOPIC-C']}],more:['TRACK-THIS?']}});
let goals,posted,suggestions;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({goals,suggestions,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],review_live:{runs:[]},facts:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action,name,args}=JSON.parse(body);posted.push([action||name,args]);
  if(args.op==='pause')goals.items[0].experiments.state='paused';
  res.end(JSON.stringify({goals,status:'saved'}));return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const root='http://127.0.0.1:'+server.address().port;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]]){
  goals={items:[goal()],sides:['work'],experiments:true};posted=[];suggestions=[proposal,told];
  const page=await (await browser.newContext({viewport:{width,height}})).newPage(),errors=[];
  page.on('pageerror',e=>errors.push(e.message));page.setDefaultTimeout(15000);page.setDefaultNavigationTimeout(60000);
  await page.goto(root+'/#todos');
  const box=page.locator('#task-'+proposal.id),live=box.locator('[data-xp-live]');
  await live.waitFor();
  const text=await box.evaluate(e=>e.textContent);  // everything the press is for is on the to-do, folded or not
  for(const word of ['HYPOTHESIS','TOPIC-A','TOPIC-B','RIVAL','cited.example','OTHER','PAGE-ONE','TEXT-ONE <b>x</b>','QUESTION-ONE?','PAGE-TWO','TEXT-TWO','QUESTION-TWO?','acme.example/plan','UNTOUCHED','15%','4%','GUARDRAIL','STOPPING','RISKS','I publish and send nothing.'])assert.ok(text.includes(word),word);
  assert.equal(await box.locator('button.primary:visible').count(),1);
  assert.equal(await box.locator('[data-decision=complete],[data-action=complete]').count(),0);  // Mark done would withdraw it
  assert.ok(await box.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
  assert.ok(!text.includes('# HEAD')&&!text.includes('**'));  // formatted, never as its marks
  // a page's text that is open stays open when something else on the to-do changes
  await box.locator('details.xp-fold>summary').first().click();
  suggestions=[{...proposal,body:'Changed.',title:'2 pages, renamed'},told];await page.evaluate(()=>refresh());
  await box.locator('h3',{hasText:'renamed'}).waitFor();
  assert.deepEqual(await box.locator('details.xp-fold').evaluateAll(x=>x.map(d=>d.open)),[true,false,false,false]);
  // Copy takes the formatted text for a CMS, and the plain one; where only plain text goes, that one
  const copied=async()=>{await box.locator('[data-xp-copy]').first().click();await page.waitForFunction(()=>self.copied);return page.evaluate(()=>{const c=self.copied;self.copied=null;return c})};
  await page.evaluate(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{write:async([i])=>{self.copied=await Promise.all(['text/html','text/plain'].map(async k=>(await i.getType(k)).text()))},writeText:async v=>{self.copied=v}}}));
  const [rich,plain]=await copied();
  assert.match(rich,/^<h1>HEAD-ONE<\/h1><p>TEXT-ONE &lt;b&gt;x&lt;\/b&gt; and <(b|strong)[^>]*>BOLD<\/\1>\.<\/p><h2>HEAD-TWO<\/h2><ul><li>ITEM<\/li><\/ul>$/);
  assert.ok(plain.includes('HEAD-ONE')&&plain.includes('ITEM')&&!plain.includes('#'));
  await page.evaluate(()=>{navigator.clipboard.write=async()=>{throw Error('no')}});
  assert.equal(await copied(),plain);
  const args=async(action,button)=>(await callAfter(page,c=>(c.action||c.name)===action,()=>button.click())).args;
  assert.deepEqual(await args('experiment_approve',live),{id:'ex_1',digest});
  assert.deepEqual(await args('experiment_change',box.locator('[data-xp-op=another]')),{op:'another',id:'ex_1'});
  // with its code: every line of it, and the one press says it merges; then on its way, and live only by the owner's word
  const code={repo:'acme/site',into:'main',base:'b'.repeat(40),patch:'diff --git a/x.md b/x.md\n+ADDED <b>LINE</b>\n'},withCode=more=>[{...proposal,experiment:{...proposal.experiment,design:{...proposal.experiment.design,code},...more}},told];
  suggestions=withCode();await page.evaluate(()=>refresh());await live.getByText('Merge and start').waitFor();
  const all=await box.evaluate(e=>e.textContent);for(const word of ['acme/site','+ADDED <b>LINE</b>','Your OK merges exactly this code.','on top of your website’s newest version','If the same files changed since, I merge nothing','Merging also publishes it'])assert.ok(all.includes(word),word);
  assert.deepEqual(await args('experiment_approve',live),{id:'ex_1',digest});
  suggestions=withCode({state:'landing',receipts:{open:{url:'https://github.com/acme/site/pull/7'}}});await page.evaluate(()=>refresh());
  await box.locator('a[href="https://github.com/acme/site/pull/7"]').waitFor();assert.equal(await box.locator('[data-xp-live],[data-xp-op=live]').count(),0);
  assert.ok((await box.innerText()).includes('Working…'));assert.deepEqual(await args('experiment_change',box.locator('[data-xp-op=end]')),{op:'end',id:'ex_1'});
  suggestions=withCode({state:'landing',receipts:{open:{url:'https://github.com/acme/site/pull/7'},yours:{}}});await page.evaluate(()=>refresh());
  await box.getByText('merge this one yourself').waitFor();assert.ok(!(await box.innerText()).includes('Working…'));assert.equal(await box.locator('a[href="https://github.com/acme/site/pull/7"]').count(),1);
  suggestions=withCode({state:'landing',receipts:{open:{url:'https://github.com/acme/site/pull/7'},landed:{}}});await page.evaluate(()=>refresh());
  await box.getByText('Merged.').waitFor();assert.deepEqual(await args('experiment_change',box.locator('[data-xp-op=live]')),{op:'live',id:'ex_1'});
  const result=page.locator('#task-'+told.id);
  assert.ok((await result.innerText()).includes('RESULT-SENTENCE'));
  assert.deepEqual(await args('experiment_change',result.locator('[data-xp-op=seen]')),{op:'seen',id:'ex_0'});

  await page.goto(root+'/#learning=learned');
  const row=page.locator('#goal-1');
  await row.locator('[data-xp-op=pause]').waitFor();
  const shown=await row.evaluate(e=>e.textContent);
  for(const word of ['WAITING','RUNNING','Day 3 of 42','LEARNED','TOPIC-C','TRACK-THIS?'])assert.ok(shown.includes(word),word);
  assert.equal(await row.locator('a[href="#card='+proposal.id+'"]').count(),1);
  // Pause and Stop end where Done does
  const right=s=>row.locator(s).evaluate(e=>{const r=document.createRange();r.selectNodeContents(e);return Math.round(r.getBoundingClientRect().right)});
  assert.equal(await right('[data-xp-op=pause]'),await right('[data-goal-op=done]'));assert.equal(await right('[data-xp-op=end]'),await right('[data-goal-op=done]'));
  assert.deepEqual(await args('experiment_change',row.locator('[data-xp-op=end]')),{op:'end',id:'ex_2'});
  assert.deepEqual(await args('experiment_change',row.locator('[data-xp-op=pause]')),{op:'pause',goal:1});
  await row.locator('[data-xp-op=resume]').waitFor();
  posted.length=0;

  // nothing can run: nothing to pause
  goals.items[0].experiments={state:'on',budget:'low',line:'NOTHING-COUNTS',blocked:true,running:[],learned:[],more:[]};await page.evaluate(()=>refresh());
  await row.getByText('NOTHING-COUNTS').waitFor();assert.equal(await row.locator('[data-xp-op]').count(),0);

  const form=page.locator('[data-goal-form="1"]'),edit=async()=>{await page.locator('[data-goal-edit="1"]').click();await form.waitFor()};
  await edit();
  assert.ok(await form.locator('[name=experiments]').isChecked());
  assert.equal(await form.locator('[name=budget]').inputValue(),'low');
  assert.equal(await form.locator('[name=repo]').count(),0);  // only where a change can be built
  await form.locator('[name=budget]').selectOption('high');
  await form.locator('[type=submit]').click();await form.waitFor({state:'detached'});
  assert.equal(posted.shift()[1].experiments,'high');
  await edit();
  await form.locator('[name=experiments]').uncheck();
  assert.ok(await form.locator('.xp-ai').isHidden());
  await form.locator('[type=submit]').click();await form.waitFor({state:'detached'});
  assert.equal(posted.shift()[1].experiments,'');

  // where a change can be built: the website's repository
  goals.builds=true;await page.evaluate(()=>refresh());await edit();await form.locator('[name=experiments]').check();
  await form.locator('[name=repo]').fill(' acme/site ');await form.locator('[type=submit]').click();await form.waitFor({state:'detached'});
  assert.equal(posted.shift()[1].repo,'acme/site');

  // off on this Machine: nothing of it, and a save says nothing about it
  goals={items:[{...goal(),experiments:undefined}],sides:['work']};suggestions=[];
  await page.goto('about:blank');await page.goto(root+'/#learning=learned');await edit();
  assert.equal(await form.locator('[name=experiments]').count(),0);
  await form.locator('[type=submit]').click();await form.waitFor({state:'detached'});
  assert.ok(!('experiments' in posted.shift()[1]));
  assert.deepEqual(errors,[]);
  await page.context().close();
 }
}finally{await browser?.close();server.close()}
