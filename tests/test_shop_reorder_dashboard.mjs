import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';

const dashboard=await dashboardPage();
const catalogs=JSON.parse(execFileSync('python3',['-c',
 'import json, onboarding; print(json.dumps([onboarding.catalog({}), onboarding.catalog({"shop_signin": True})]))'],{encoding:'utf8'}));
let signed=Boolean(process.env.SHOP_PREVIEW_IP),storeOnly=false;
const stamp=new Date().toISOString();
const shop={id:'fixture-shop',service:'shop',group:'other',card_title:'shopper@example.test',card_subtitle:'Personal',
 signals:false,actions:false,connect_name:'shop'};
const card={id:'fixture-reorder',title:'Running low on House Blend?',body:'House Blend from Bean Collective.',status:'pending',
 scope:'personal',area:'personal',close_only:true,created_at:stamp,event_ids:[],reorder:{title:'House Blend',variant:'Whole bean / 1 kg',
 store:'beans.example',store_name:'Bean Collective',price_text:'$24.50',last_text:'Nov 11, 2026',qty:1,usual:28,
 way:{kind:'open',url:'https://beans.example/products/house-blend-1kg'}}};
const handoff='/fixture-checkout?key=fixture';
const ink={id:'fixture-ink',title:'Replace the desk printer cartridge',body:'Products from Shop to choose from.',
 status:'prepared',scope:'personal',area:'personal',created_at:stamp,event_ids:[],
 outcome:JSON.stringify({state:'needs_you',needs:'Pick one; you review the price at checkout'}),next_actions:[{kind:'shop',revision:'fixture',items:[
  {title:'Black Ink',store:'Supply Store',amount:2599,currency:'CAD',quantity:1,details:'Color: Black',image:'https://cdn.shopify.com/fixture/ink.svg'},
  {title:'Black Ink XL',store:'Paper Store',amount:3099,currency:'CAD',quantity:1,details:'Color: Black',image:'https://cdn.shopify.com/fixture/ink-xl.svg'},
 ]}]};
const noMatch={...ink,id:'fixture-no-match',title:'Get ink for the label printer',body:'I couldn’t find enough good matches on Shop.',
 outcome:JSON.stringify({state:'answered'}),next_actions:[]};
const entry={id:'reorder-checkout',art:'shop',title:'Shop right from your to-do',
 text:'Do it finds products to choose from. A Reorders to-do opens checkout with your usual quantity. You pay at the store.'};
const image='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 52 52"><rect x="10" y="13" width="32" height="28" rx="3" fill="#4b5563"/><path d="M17 13v-3h18v3M14 31h24" stroke="#737f8d" stroke-width="4"/><circle cx="26" cy="22" r="4" fill="#d1d5db"/></svg>';
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 const json=data=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(data))};
if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard.replaceAll('__CSRF__','fixture'));return}
 if(url.pathname.startsWith('/fixture/')&&url.pathname.endsWith('.svg')){res.setHeader('Content-Type','image/svg+xml');res.end(image);return}
 const previewInk=process.env.SHOP_PREVIEW_IP?{...ink,next_actions:ink.next_actions.map(a=>({...a,items:a.items.map(p=>({...p,image:new URL(p.image).pathname}))}))}:ink;
 if(url.pathname==='/api/status')return json({suggestions:[previewInk,noMatch,card],connectors:signed?[shop]:[],promises:[],suggestion_counts:{},review_health:{},
  locale:{locale:'en-US',language:'en',date_locale:'en-US',language_set:true}});
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/fixture-checkout'){res.end('Preview checkout. No real order or payment.');return}
 if(url.pathname==='/api/action'){let body='';for await(const chunk of req)body+=chunk;
  const {action,args}=JSON.parse(body);if(action==='connect_sources')return json({sources:catalogs[Number(signed)],saveable:true});
  if(action==='shop_pick'){
   if(!process.env.SHOP_PREVIEW_IP)assert.deepEqual(args,{suggestion_id:ink.id,revision:'fixture',number:2});
   return json({kind:'checkout',url:'http://'+req.headers.host+handoff})}
  if(action==='reorder_checkout'){assert.deepEqual(args,{suggestion_id:card.id});
   return json(storeOnly?card.reorder.way:{kind:'checkout',url:'http://'+req.headers.host+handoff})}}
 const asset=/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png)|avatar\.png)$/.exec(url.pathname);
 if(asset){try{const path=asset[1]==='avatar.png'?'brand/app-icon-192.png':'dashboard/'+asset[1];const bytes=await readFile(new URL('../'+path,import.meta.url));
  res.setHeader('Content-Type',path.endsWith('.svg')?'image/svg+xml':'image/png');res.end(bytes);return}catch{}}
 json({});
});
const host=process.env.SHOP_PREVIEW_IP||'127.0.0.1';
await new Promise(r=>server.listen(Number(process.env.SHOP_PREVIEW_PORT)||0,host,r));
const base='http://'+host+':'+server.address().port;
if(process.env.SHOP_PREVIEW_IP)console.log('Synthetic Shop to-dos preview: '+base);
else {
 const {chromium}=await import('./browser.mjs');
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
 try{
  for(const [width,height,theme] of [[1440,900,'light'],[1440,700,'light'],[390,844,'dark'],[1440,900,'dark'],[390,844,'light']]){
   signed=false;storeOnly=false;
   const context=await browser.newContext({viewport:{width,height},colorScheme:theme});
   await context.route('**/*',route=>{
    const host=new URL(route.request().url()).hostname;
    if(host==='cdn.shopify.com')return route.fulfill({contentType:'image/svg+xml',body:image});
    return host==='127.0.0.1'?route.continue():route.abort();
   });
   const page=await context.newPage(),errors=[];page.on('pageerror',err=>errors.push(err.message));
   // a shot (SHOTS): the element clear of the sticky bar, nothing hovered
   const shot=async(el,name)=>{if(!shots)return;await el.evaluate(e=>e.scrollIntoView({block:'center'}));await page.mouse.move(0,0);
    await el.screenshot({path:`${shots}/${name}-${width}x${height}-${theme}.png`})};
   await page.goto(base);
   const todo=page.locator('#task-'+card.id),button=todo.getByRole('button',{name:'Check out at the store ↗',exact:true});
   await button.waitFor();
   // one row of buttons, one lead: the checkout
   assert.equal(await todo.locator('.actions').count(),1);
   assert.deepEqual(await todo.locator('.actions .primary').evaluateAll(b=>b.map(x=>x.textContent)),['Check out at the store ↗']);
   // Mark done before Snooze, as on every other to-do
   assert.deepEqual(await todo.locator('.actions>button:visible').evaluateAll(b=>b.map(x=>x.textContent.trim())),
    ['Check out at the store ↗','Mark done','Snooze']);
   await shot(todo,'reorder');
   const [tab]=await Promise.all([context.waitForEvent('page'),button.click()]);
   await tab.waitForURL(base+handoff);
   assert.equal(await tab.evaluate(()=>window.opener),null);
   await tab.close();
   // without a checkout from Shop, Check out never opens the store's page: the lead becomes a link that says so
   storeOnly=true;await button.click();
   const store=todo.getByRole('link',{name:'Open at the store ↗',exact:true});
   await store.waitFor();
   assert.equal(await store.getAttribute('href'),card.reorder.way.url);
   assert.equal(await store.getAttribute('rel'),'noreferrer');
   assert.equal(await todo.getByRole('button',{name:'Check out at the store ↗'}).count(),0);
   const products=page.locator('#task-'+ink.id),choose=products.getByRole('button',{name:'Choose Black Ink XL',exact:true});
   await choose.waitFor();
   await page.waitForFunction(()=>[...document.querySelectorAll('.shop-picks img')].length===2&&
    [...document.querySelectorAll('.shop-picks img')].every(img=>img.naturalWidth>0));
   assert.match(await products.innerText(),/Paper Store/);
   assert.match(await products.innerText(),/CA\$30\.99/);
   assert.equal(await products.getByText('Review and send',{exact:true}).count(),0);
   assert.equal(await products.locator('button[data-shop-pick]').count(),2);
   assert.equal(await products.locator('.primary').count(),0);
   // one line says what to do; the body and Read result would only repeat it
   assert.match(await products.innerText(),/Pick one; you review the price at checkout\./);
   assert.doesNotMatch(await products.innerText(),/Products from Shop|Read result/);
   const empty=page.locator('#task-'+noMatch.id);
   await empty.getByText(noMatch.body,{exact:true}).waitFor();
   assert.equal(await empty.locator('.shop-picks').count(),0);
   await shot(products,'products');
   await shot(empty,'no-match');
   const [checkout]=await Promise.all([context.waitForEvent('page'),choose.click()]);
   await checkout.waitForURL(base+handoff);
   assert.equal(await checkout.evaluate(()=>window.opener),null);
   await checkout.close();
   // the pick's row keeps its checkout; the others can still be chosen
   const again=products.getByRole('link',{name:'Checkout ↗',exact:true});
   await again.waitFor();
   assert.equal(await again.getAttribute('href'),base+handoff);
   assert.equal(await products.locator('button[data-shop-pick]').count(),1);
   await shot(products,'picked');
   await page.evaluate(entry=>lazyRun('whatsnew',()=>whatsNewOpen({entries:[entry]})),entry);
   await page.getByRole('heading',{name:entry.title}).waitFor();
   if(shots)await page.locator('#whats-new').screenshot({path:`${shots}/whats-new-${width}x${height}-${theme}.png`});
   await page.locator('#whats-new').getByRole('button',{name:'Done'}).click();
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
   await shot(tile,'shop-tile');
   if(shots){await row.locator('[data-conn-open]').click();await shot(row,'shop-card')}
   await tile.click();
   await page.getByRole('button',{name:'Sign in with Shop',exact:true}).waitFor();
   if(shots)await page.locator('#connect-add').screenshot({path:`${shots}/shop-${width}x${height}-${theme}.png`});
   assert.deepEqual(errors,[]);
   await context.close();
  }
 }finally{await browser.close();server.close()}
}
