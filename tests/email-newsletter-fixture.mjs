import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';

export const IMAGE_COUNT=20;
export function newsletterImage(n){
 const color=['#59735b','#8f704b','#586f83'][n%3];
 return `<svg xmlns="http://www.w3.org/2000/svg" width="640" height="240" viewBox="0 0 640 240">
 <rect width="640" height="240" fill="${color}"/><circle cx="470" cy="72" r="35" fill="#ebd69e"/>
 <path d="M0 190Q150 85 330 180T640 150V240H0Z" fill="#d1ddbd"/><path d="M0 214Q170 178 310 207T640 175V240H0Z" fill="#485c45"/></svg>`;
}

// A made-up message and to-do. No mailbox or remote service is needed.
export async function startNewsletterFixture({host='127.0.0.1',port=0,imageOrigin='',delayImage,dashboard,scripts={}}={}){
 dashboard??=await dashboardPage();
 const now='2026-12-04T12:00:00Z';
 const card={id:'news',title:'Read the garden digest',body:'This week’s garden digest.',status:'pending',scope:'work',created_at:now,
  event_ids:[7],source_line:'Email from The Garden Desk'};
 const state={suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}};
 const original={kind:'email',view:'email',source:'gmail.message',event_id:7,from:'The Garden Desk <digest@garden.example>',to:'reader@example.com',
  occurred_at:now,title:'The Garden Desk: The winter garden',body:'A few things to try in the garden this week.',
  url:'https://mail.google.com/mail/u/#all/18c0ffee00000007'};
 const stories=['Make room for winter greens','Give the beds a warm blanket','Leave a corner for the birds'];
 const image=i=>`<img id="photo-${i}" src="${imageOrigin}/fixture-images/${i}.svg" alt="" ${i===IMAGE_COUNT-1?'':'width="640" height="240"'} style="display:block;background:#e3e9db">`;
 const mail=`<style>html,body{height:100%!important}article{max-width:640px;margin:auto;background:#faf8ef;color:#263e2e;padding:24px}
  h1{font: bold 34px/1.12 Georgia,serif;margin:12px 0}h2{font: bold 24px Georgia,serif}a{color:#335c43}section{margin-top:24px}</style>
  <article><div style="color:#506448;font-size:12px;letter-spacing:2px">THE GARDEN DESK · FIELD NOTES</div>
  <h1>The winter garden</h1><p>A short list of jobs for the quietest weeks of the year, from the potting bench to the bird feeder.</p>
  <a id="story" href="https://garden.example/winter">Read the growing guide</a>
  ${Array.from({length:IMAGE_COUNT},(_,i)=>`<section>${image(i)}<h2>${stories[i%stories.length]}</h2><p>Start with what you have on hand. There’s plenty of time to try something small before spring.</p></section>`).join('')}
  <p id="last">Until next week, The Garden Desk</p><blockquote type="cite">An earlier note from the garden.</blockquote></article>`;
 const server=createServer(async(req,res)=>{
  const url=new URL(req.url,'http://fixture.invalid');
  const img=url.pathname.match(/^\/fixture-images\/(\d+)\.svg$/);
  if(img){await delayImage?.(+img[1]);res.writeHead(200,{'Content-Type':'image/svg+xml','Cache-Control':'no-store'});return res.end(newsletterImage(+img[1]))}
  if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
  const script=scripts[url.pathname.slice(1)];
  if(typeof script==='string'){res.setHeader('Content-Type','text/javascript');return res.end(script)}
  res.setHeader('Content-Type','application/json');
  if(url.pathname==='/api/status')return res.end(JSON.stringify(state));
  if(url.pathname==='/api/originals')return res.end(JSON.stringify({originals:[original]}));
  if(url.pathname==='/api/email')return res.end(JSON.stringify({html:mail,images:{}}));
  res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}');
 });
 await new Promise((resolve,reject)=>server.listen(port,host,resolve).once('error',reject));
 return {server,url:`http://${host}:${server.address().port}/`};
}
