import assert from 'node:assert/strict';
import {IMAGE_COUNT,newsletterImage,startNewsletterFixture} from './email-newsletter-fixture.mjs';
import {chromium} from './browser.mjs';

// Hold all 20 HTTPS responses until the newsletter can be read and interacted with. One image has no
// dimensions: the frame needs to grow when it arrives. EMAIL_FAST_SHOTS=dir saves before/after images arrive.
const {server,url}=await startNewsletterFixture({imageOrigin:'https://images.example'});
const shots=process.env.EMAIL_FAST_SHOTS,errors=[];
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,colorScheme] of [[1440,900,'dark'],[1440,900,'light'],[390,844,'dark']]){
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',colorScheme,reducedMotion:'reduce',
   ...(width<600?{isMobile:true,hasTouch:true}:{})});
  let release;const held=new Promise(r=>release=r),requests=[];
  try{
   await context.route('**/*',async route=>{
    const req=route.request(),u=new URL(req.url());
    if(u.origin===new URL(url).origin)return route.continue();
    if(u.hostname==='garden.example')return route.fulfill({body:'The growing guide'});
    if(u.hostname!=='images.example')return route.abort();
    requests.push(req);
    await held;
    return route.fulfill({contentType:'image/svg+xml',body:newsletterImage(+u.pathname.split('/').at(-1).split('.')[0])});
   });
   const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
   await page.goto(url);
   await page.locator('#task-news .read-original').first().click();
   const selector='#email-content iframe.email-frame',frame=page.frameLocator(selector);
   await frame.locator('#last').waitFor({state:'attached'});
   const read=()=>page.locator(selector).evaluate(f=>{
    const d=f.contentDocument;
    return {height:f.clientHeight,last:d.querySelector('#last').getBoundingClientRect().bottom,
     hero:d.querySelector('#photo-0').clientHeight,images:[...d.images].filter(i=>i.complete).length};
   });
   await page.waitForFunction(s=>{
    const f=document.querySelector(s);
    return f.style.visibility===''&&f.clientHeight>=f.contentDocument.querySelector('#last').getBoundingClientRect().bottom;
   },selector,{timeout:5000});
   const early=await read();
   assert.equal(early.images,0,'no response has been released');
   assert.ok(early.hero>=100,'the hero reserves room from its width and height attributes');
   await frame.locator('details.quote-fold:not([open])').waitFor({state:'attached'});
   if(shots)await page.screenshot({path:`${shots}/delayed-${width}x${height}-${colorScheme}.png`});
   await page.evaluate(()=>{
    const click=HTMLAnchorElement.prototype.click;
    HTMLAnchorElement.prototype.click=function(){
     if(this.href==='https://garden.example/winter')window.openedStory=true;
     return click.call(this);
    };
   });
   const [tab]=await Promise.all([context.waitForEvent('page'),frame.locator('#story').click()]);
   await tab.waitForLoadState();
   assert.equal(tab.url(),'https://garden.example/winter');
   assert.equal(await page.evaluate(()=>window.openedStory),true,'link handling is wired before image responses');
   assert.equal(await tab.evaluate(()=>window.opener),null);
   await tab.close();

   release();
   await page.waitForFunction(([s,h,n])=>{
    const f=document.querySelector(s);
    return f.clientHeight>h&&[...f.contentDocument.images].filter(i=>i.naturalWidth).length===n;
   },[selector,early.height,IMAGE_COUNT]);
   assert.equal(requests.length,IMAGE_COUNT);
   assert.ok(requests.every(r=>r.resourceType()==='image'&&!r.headers().referer),'the frame requests HTTPS images directly without referrers');
   const loaded=await read();
   assert.ok(loaded.height>=loaded.last,'the last line still fits after the undimensioned image arrives');
   assert.equal(loaded.hero,early.hero,'the dimensioned hero does not shift the layout');
   if(shots)await page.screenshot({path:`${shots}/loaded-${width}x${height}-${colorScheme}.png`});

   const overflow=()=>frame.locator('html').evaluate(e=>getComputedStyle(e).overflow);
   assert.equal(await overflow(),'hidden','no iframe viewport scrollbars on either axis');
   // An email past the cap: the wheel reaches its end inside the frame, and then moves the dialog around it.
   await frame.locator('article').evaluate(e=>e.insertAdjacentHTML('beforeend','<div style="width:2000px;height:21000px"></div>'));
   await page.waitForFunction(s=>document.querySelector(s).clientHeight===20000,selector);
   await frame.locator('h1').hover();
   const turn=async(done,arg)=>{for(let n=0;n<60&&!await page.evaluate(done,arg);n++){await page.mouse.wheel(0,500);
     await page.evaluate(()=>new Promise(r=>{let n=20;const next=()=>--n?requestAnimationFrame(next):r();next()}))}
    assert.ok(await page.evaluate(done,arg))};
   await turn(s=>{const r=document.querySelector(s).contentDocument.documentElement;return r.scrollTop>0&&r.scrollTop+r.clientHeight>=r.scrollHeight-1},selector);
   await turn(()=>document.querySelector('#email-dialog').scrollTop>0);
   assert.equal(await overflow(),'hidden auto','only up and down, never sideways');
   await frame.locator('body').evaluate(e=>e.replaceChildren());
   await page.waitForFunction(s=>document.querySelector(s).clientHeight===80,selector);
   assert.equal(await overflow(),'hidden','a short one has none again');
  }finally{release();await context.close()}
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('email frame readable before its 20 images load; later growth and outer scrolling ok');
