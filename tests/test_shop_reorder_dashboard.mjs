import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';

const dashboard=await dashboardPage();
const catalogs=JSON.parse(execFileSync('python3',['-c',
 'import json, onboarding; print(json.dumps([onboarding.catalog({}), onboarding.catalog({"shop_signin": True})]))'],{encoding:'utf8'}));
let signed=Boolean(process.env.SHOP_PREVIEW_IP);
const stamp=new Date().toISOString();
const shop={id:'fixture-shop',service:'shop',group:'other',card_title:'shopper@example.test',card_subtitle:'Personal',
 signals:false,actions:false,connect_name:'shop'};
const card={id:'fixture-reorder',title:'Running low on House Blend?',body:'House Blend from Bean Collective.',status:'pending',
 scope:'personal',area:'personal',close_only:true,created_at:stamp,event_ids:[],reorder:{title:'House Blend',variant:'Whole bean / 1 kg',
 store:'beans.example',store_name:'Bean Collective',price_text:'$24.50',last_text:'Nov 11, 2026',qty:1,usual:28,
 way:{kind:'open',url:'https://beans.example/products/house-blend-1kg'}}};
const handoff='/fixture-checkout?key=fixture';
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 const json=data=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(data))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard.replaceAll('__CSRF__','fixture'));return}
 if(url.pathname==='/api/status')return json({suggestions:[card],connectors:signed?[shop]:[],promises:[],suggestion_counts:{},review_health:{},
  locale:{locale:'en-US',language:'en',date_locale:'en-US',language_set:true}});
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/fixture-checkout'){res.end('Preview checkout. No real order or payment.');return}
 if(url.pathname==='/api/action'){let body='';for await(const chunk of req)body+=chunk;
  const {action,args}=JSON.parse(body);if(action==='connect_sources')return json({sources:catalogs[Number(signed)],saveable:true});
  if(action==='reorder_checkout'){assert.deepEqual(args,{suggestion_id:card.id});return json({kind:'checkout',url:'http://'+req.headers.host+handoff})}}
 const asset=/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png)|avatar\.png)$/.exec(url.pathname);
 if(asset){try{const path=asset[1]==='avatar.png'?'brand/app-icon-192.png':'dashboard/'+asset[1];const bytes=await readFile(new URL('../'+path,import.meta.url));
  res.setHeader('Content-Type',path.endsWith('.svg')?'image/svg+xml':'image/png');res.end(bytes);return}catch{}}
 json({});
});
const host=process.env.SHOP_PREVIEW_IP||'127.0.0.1';
await new Promise(r=>server.listen(Number(process.env.SHOP_PREVIEW_PORT)||0,host,r));
const base='http://'+host+':'+server.address().port;
if(process.env.SHOP_PREVIEW_IP)console.log('Synthetic Reorders preview: '+base);
else {
 const {chromium}=await import('./browser.mjs');
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
 try{
  for(const [width,height] of [[1440,900],[1440,700],[390,844]]){
   signed=false;
   const context=await browser.newContext({viewport:{width,height},colorScheme:width===390?'dark':'light'});
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
   const page=await context.newPage(),errors=[];page.on('pageerror',err=>errors.push(err.message));
   await page.goto(base);
   const todo=page.locator('#task-'+card.id),button=todo.getByRole('button',{name:'Do it',exact:true});
   await button.waitFor();
   assert.equal(await todo.getByText('Open at the store').getAttribute('href'),card.reorder.way.url);
   if(shots)await todo.screenshot({path:`${shots}/reorder-${width}x${height}.png`});
   const [tab]=await Promise.all([context.waitForEvent('page'),button.click()]);
   await tab.waitForURL(base+handoff);
   assert.equal(await tab.evaluate(()=>window.opener),null);
   await tab.close();
   await page.goto(base+'/#connections=other');
   await page.locator('#connect-add .connect-source').first().waitFor();
   assert.equal(await page.locator('#connect-add [data-connect="shop"]').count(),0);
   assert.equal(await page.getByText('Sign in with Shop',{exact:true}).count(),0);
   signed=true;
   await page.goto('about:blank');
   await page.goto(base+'/#connections=other');
   const tile=page.locator('#connect-add [data-connect="shop"]');
   await tile.waitFor();
   const row=page.locator('#connectors article[data-conn="fixture-shop"]');
   assert.match(await row.innerText(),/shopper@example\.test/);
   assert.equal(await row.locator('.via-shop').count(),1);
   await tile.click();
   await page.getByRole('button',{name:'Sign in with Shop',exact:true}).waitFor();
   if(shots)await page.locator('#connect-add').screenshot({path:`${shots}/shop-${width}x${height}.png`});
   assert.deepEqual(errors,[]);
   await context.close();
  }
 }finally{await browser.close();server.close()}
}
