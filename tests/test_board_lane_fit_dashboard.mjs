import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {execFileSync} from 'node:child_process';
import {mkdir,readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
import {chromium} from './browser.mjs';

const baseline=!!process.env.BOARD_LAYOUT_BASELINE;
const shotDir=process.env.BOARDS_SHOT;
const viewports=[[390,844],[900,900],[1100,900],[1280,650],[1440,900],...(shotDir?[[1440,700]]:[])];
let dashboard=await dashboardPage();
if(baseline)for(const file of ['dashboard/graph-pages.css','dashboard/graph-boards.js']){
 dashboard=dashboard.replace(await readFile(new URL('../'+file,import.meta.url),'utf8'),()=>execFileSync('git',['show','HEAD:'+file],{encoding:'utf8'}));
}
const stages=['Contacted','Planning','Proposal','Review','Agreement','Kickoff','Live'].map(name=>({name}));
const at=new Date(Date.now()-14*864e5).toISOString();
const projects=Array.from({length:916},(_,i)=>({
 id:'project:'+(i+1),name:i===0?'Warehouse trial':'Pilot '+(i+1),stage:stages[i<242?0:1+(i%6)].name,
 at,last_at:at,by:'review',reason:'They requested a sample before signing the agreement',event_id:301+i,
 next:i===1?'Call on Mon, Dec 21':undefined, no_reply_days:i===0?14:0, todos:i===0?1:0,
 org:i===0?{name:'International Industrial Distribution and Logistics Organization',node_id:'org:freight.example'}:null,
 card:i===0?{id:'0123456789abcdef',title:'Send the full warehouse inventory and distribution proposal with a separate timeline'}:null,
 same:i===0?{id:'project:2',name:'Freight evaluation'}:null
}));
let calls=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 const asset={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png',
  '/brand/serif.woff2':'fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'fonts/inter-latin.woff2'}[url.pathname];
 if(asset){
  res.setHeader('Content-Type',asset.endsWith('.woff2')?'font/woff2':'image/png');
  return res.end(await readFile(new URL('../brand/'+asset,import.meta.url)));
 }
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/status')return res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},
  decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));
 if(url.pathname==='/api/graph')return res.end(JSON.stringify({people:[],orgs:[],projects:[],boards:[
  {id:1,name:'Pilot pipeline',stages,projects,stuck:1}]}));
 if(url.pathname==='/api/action'){
  let raw='';for await(const chunk of req)raw+=chunk;
  const {action,args}=JSON.parse(raw);calls.push([action,args]);
  if(action==='graph_same'||action==='graph_same_all')projects[0].same=args.undo?{id:'project:2',name:'Freight evaluation'}:null;
  return res.end(JSON.stringify(args.same?{undo:args.a}:{}));
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const theme of (shotDir?['light','dark']:['light'])){
  if(shotDir)await mkdir(shotDir,{recursive:true});
  for(const [width,height] of viewports){
   const context=await browser.newContext({viewport:{width,height},colorScheme:theme});
   try{
    await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
    const page=await context.newPage();
    page.on('pageerror',e=>console.error(e.message));
    await page.goto('http://127.0.0.1:'+server.address().port+'/');
    await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());
    await page.locator('[data-graph-sub="projects"]').first().evaluate(b=>b.click());
    const lane=page.locator('.lane[data-lane="Contacted"]');
    await lane.locator('.tile').first().waitFor();
    assert.equal(await lane.locator('.lane-more').textContent(),width===390?'Show 236 more':'Show 234 more');
    const measured=await page.locator('.lane').evaluateAll(lanes=>lanes.filter(l=>l.offsetWidth).map(l=>{
     const r=l.getBoundingClientRect();
     return {name:l.dataset.lane,lane:r.width,over:Math.max(0,...[...l.querySelectorAll('.tile')].map(t=>t.getBoundingClientRect().right-r.right)),
      inside:Math.max(-1,...[...l.querySelectorAll('.tile')].flatMap(t=>{const g=document.createRange();return [...t.querySelectorAll('.chip,.tile-fu,[data-same]')].map(c=>{g.selectNodeContents(c);return g.getBoundingClientRect().right-t.getBoundingClientRect().right})}))};
    }));
    console.log(theme,width,measured.map(m=>[m.name,+m.lane.toFixed(2),+m.over.toFixed(2)]));
    if(shotDir){
     await page.evaluate(()=>document.fonts.ready);
     assert.deepEqual(await page.locator('img:visible').evaluateAll(imgs=>imgs.filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)),[]);
     await page.screenshot({path:shotDir+'/'+theme+'-'+width+(height===700?'-700':'')+(baseline?'-before':'')+'.png'});
    }
    if(!baseline)assert.ok(measured.every(m=>m.over<1&&m.inside<0),JSON.stringify(measured));
    if(!baseline&&width===1440&&height===900&&theme==='light'){
     const pair=lane.locator('.tile-fu:has([data-same])');
     await pair.getByRole('button',{name:'Merge',exact:true}).click();
     await Promise.all([page.waitForResponse(r=>r.request().method()==='POST'&&(r.request().postData()||'').includes('graph_same')),page.locator('[data-unmerge]').click()]);
     assert.deepEqual(calls.filter(c=>c[0].startsWith('graph_same')).map(c=>c[1]),[
      {a:'project:1',b:'project:2',same:true},{undo:'project:1'}
     ]);
    }
   }finally{await context.close()}
  }
 }
}finally{await browser.close();server.close()}
