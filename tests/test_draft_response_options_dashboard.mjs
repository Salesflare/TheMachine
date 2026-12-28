import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter} from './page-calls.mjs';
import {chromium} from './browser.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

const dashboard=await dashboardPage();
const english=await readCatalog('en'),label=(key,...args)=>catalogText(english,key,...args);
const pill='Ask about the <Saturday> waitlist';
const alternative={label:'Hold out for Saturday',subject:'Saturday reading room',body:'Can we wait for Saturday instead?',revision:'second'};
const draft={kind:'email',revision:'first',to:['room@example.com'],from:'owner@example.com',subject:'Reading room',body:'Please hold Thursday.',
 response_options:{alternative,change_pills:[{text:pill}]}};
const make=(id,title,a)=>({id,title,body:'The reply is ready.',status:'prepared',created_at:new Date().toISOString(),next_actions:[a]});
const cards=[make('test','Reply about the reading room',draft),make('plain','Confirm the seats',{...draft,response_options:undefined})];
const posts=[];
const status=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[]});
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://example.test').pathname;
 if(path==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 res.setHeader('Content-Type','application/json');
 if(path==='/api/status')return res.end(JSON.stringify(status()));
 if(req.method==='POST'){
  let text='';for await(const chunk of req)text+=chunk;
  const call=JSON.parse(text);posts.push(call);
  if(call.action==='revise_draft'){
   cards[0].next_actions=[{...draft,...alternative,response_options:undefined}];
   return res.end(JSON.stringify({status:'revised',revision:alternative.revision}));
  }
  if(call.action==='decide')return res.end(JSON.stringify({status:'prepared'}));
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const page=await browser.newPage({viewport:{width:390,height:844}});
 await page.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 await page.goto('http://127.0.0.1:'+server.address().port);
 const card=page.locator('#task-test'),plain=page.locator('#task-plain'),fold=card.locator('.other-draft');
 await fold.locator('summary').waitFor();
 assert.equal(await fold.locator('summary').textContent(),label('Other approach: {}',alternative.label));
 assert.equal(await fold.locator('.db').isVisible(),false);
 assert.equal(await plain.locator('.other-draft').count(),0);
 await page.reload();
 await card.locator('[data-choice="change"]:visible').click();
 const cardPill=card.getByRole('button',{name:pill,exact:true});
 assert.equal(await cardPill.locator('saturday').count(),0);  // content is text, not markup
 const change=await callAfter(page,'decide',()=>cardPill.click());
 assert.equal(change.args.choice,'other');
 assert.equal(change.args.feedback,pill);
 await card.locator('.change-editor').waitFor({state:'hidden'});
 await plain.locator('[data-choice="change"]:visible').click();
 assert.equal(await plain.locator('[data-change-pill]').count(),0);
 await plain.locator('[data-choice="cancel-change"]').click();
 await card.locator('[data-smart="first"]:visible').click();
 await page.locator('#send-ask-open').click();
 await page.locator('#send-ask-text').fill('Not on Fridays');  // typed words go with the pill, never lost to it
 const fromDialog=await callAfter(page,'decide',()=>page.locator('#send-ask [data-change-pill]').click());
 assert.equal(fromDialog.args.feedback,'Not on Fridays\n'+pill);
 await page.locator('#send-dialog').waitFor({state:'hidden'});
 await fold.locator('summary').click();
 assert.equal(await fold.locator('.db').innerText(),alternative.body);
 const use=await callAfter(page,'revise_draft',()=>fold.getByRole('button',{name:label('Use this draft')}).click());
 assert.deepEqual(use.args,{suggestion_id:'test',revision:'first',alternative:'second'});
 await card.locator('[data-smart="second"]:visible').click();
 assert.equal(await page.locator('#send-rich-body').innerText(),alternative.body);
 assert.equal(posts.filter(p=>p.action==='confirm_action').length,0);
}finally{await browser?.close();server.close()}
