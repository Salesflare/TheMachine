// The pages run.py kept, drawn by the app's own dashboard on a phone and a computer: node evals/pages/shots.mjs <run folder> [only: 1,6]
// Also says what is measured there: a page wider than the screen, a table that scrolls sideways, and the tallest cell.
import {mkdir,readdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage,screenshot} from '../../tests/dashboard-page.mjs';
const {chromium}=await import('../../tests/browser.mjs');

const [folder,only]=process.argv.slice(2),wanted=only?new Set(only.split(',').map(Number)):null;
const cases=(await Promise.all((await readdir(folder)).filter(f=>/^\d\d\.json$/.test(f)).sort().map(async f=>JSON.parse(await readFile(`${folder}/${f}`,'utf8'))))).filter(c=>c.page&&(!wanted||wanted.has(c.n)));
await mkdir(`${folder}/shots`,{recursive:true});
const dashboard=(await dashboardPage()).replace('__BASE__','/');let now=null;
const TYPE={woff2:'font/woff2',png:'image/png',webp:'image/webp',svg:'image/svg+xml'};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');const send=x=>res.end(JSON.stringify(x));
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return send({living_pages:true,suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
 if(url.pathname==='/api/action'){let raw='';for await(const chunk of req)raw+=chunk;const p=JSON.parse(raw);return send(p.action==='living_page'?{page:now.page,done:[],cannot:null,starts:[]}:{})}
 if(url.pathname.startsWith('/brand/'))try{const file=await readFile(brandFile(url.pathname));res.setHeader('Content-Type',TYPE[url.pathname.split('.').pop()]||'image/png');res.end(file);return}catch{res.statusCode=404}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const [width,height] of [[390,844],[1440,900]]){const phone=width<600;
 const context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,locale:'en-GB',timezoneId:'Europe/Brussels',colorScheme:'light'}),page=await context.newPage();
 await page.clock.setFixedTime(new Date('2026-12-14T09:00:00+01:00'));
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>console.log('PAGE ERROR',now?.n,e.message));
 for(now of cases){const id=now.page.id.slice(5);await page.goto(base+'?'+now.n+'#pages/'+id);await page.locator('.pg-body').waitFor();await page.evaluate(()=>document.fonts.ready);
  const seen=await page.evaluate(()=>({wide:document.documentElement.scrollWidth-innerWidth,high:document.documentElement.scrollHeight,
   sideways:[...document.querySelectorAll('.pg-scroll')].filter(x=>x.scrollWidth>x.clientWidth+1).length,cell:Math.max(0,...[...document.querySelectorAll('.pg-body td')].map(x=>x.offsetHeight))}));
  if(phone)console.log(String(now.n).padStart(2),`high ${seen.high}, tallest cell ${seen.cell}${seen.wide>0?', WIDER THAN THE SCREEN by '+seen.wide:''}${seen.sideways?', SCROLLS SIDEWAYS '+seen.sideways:''}`);
  await page.setViewportSize({width,height:Math.min(3000,Math.max(height,seen.high))});await screenshot(page,`${folder}/shots/${String(now.n).padStart(2,'0')}-${width}.png`);await page.setViewportSize({width,height})}
 await context.close()}}finally{await browser.close();server.close()}
