// The spacing audit (tests/test_spacing_dashboard.mjs): what the eye sees of a menu, a picker or a list, measured.
// spacingAudit(box) runs in the page (page.evaluate) and returns {found, rows}: how many rows and buttons it measured
// in the box, and a line for each fault:
// - middle: a row's words and icons sit in its middle, within 1.5px
// - icon: an icon beside one line of words sits on their middle
// - steps: the one-line rows of a menu are equally far apart (a line drawn between two starts a new count)
// - ends: a menu has the same room above its first row as below its last
// - edge: a word stays 3px inside a button or select that has a ground or a line of its own
// - screen: a menu keeps 4px from the screen's sides, or fills its width (a sheet)
// - tap: a button takes a finger over 40px of height, what its ::before or ::after adds counted (asked of the page itself)
export const spacingAudit=box=>{
 const rows=[],put=(rule,e,off)=>rows.push(`${rule}: "${(e.textContent.trim()||e.getAttribute('aria-label')||e.className).replace(/\s+/g,' ').slice(0,40)}" ${Math.round(off*10)/10}px`),
  css=getComputedStyle,rect=e=>e.getBoundingClientRect(),shown=e=>{const r=rect(e);return e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})&&r.width>1&&r.height>1},
  words=e=>{const out=[],w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){if(!n.textContent.trim()||n.parentElement.closest('svg,option')||!shown(n.parentElement))continue;
   const range=document.createRange();range.selectNodeContents(n);out.push(...[...range.getClientRects()].filter(r=>r.width>1&&r.height>1))}return out},
  icons=e=>[...e.querySelectorAll('svg,img')].filter(x=>shown(x)&&!x.parentElement.closest('svg')).map(rect),
  top=l=>Math.min(...l.map(r=>r.top)),bottom=l=>Math.max(...l.map(r=>r.bottom)),mid=l=>(top(l)+bottom(l))/2,off=1.5;
 const root=document.querySelector(box),all=[root,...root.querySelectorAll('*')].filter(shown);let found=0;
 for(const e of all.filter(e=>e.matches('button,summary,select,a[href],[role=button],[role=menuitem]'))){const s=css(e),r=rect(e);if(s.display==='inline')continue;found++;
  const t=words(e),i=icons(e),ground=s.backgroundColor!=='rgba(0, 0, 0, 0)'||parseFloat(s.borderLeftWidth)>0;
  if(e.tagName==='SELECT'){if(ground&&parseFloat(s.paddingLeft)<3)put('edge',e,parseFloat(s.paddingLeft))}
  else if(t.length||i.length){const d=mid([...t,...i])-(r.top+r.bottom)/2;if(Math.abs(d)>off)put('middle',e,d);
   if(t.length&&bottom(t)-top(t)<30)for(const k of i)if(Math.abs(mid([k])-mid(t))>off)put('icon',e,mid([k])-mid(t));
   if(ground&&t.length&&![e,...e.querySelectorAll('*')].some(x=>css(x).textOverflow==='ellipsis')){const d=Math.min(Math.min(...t.map(x=>x.left))-r.left,r.right-Math.max(...t.map(x=>x.right)));if(d<3)put('edge',e,d)}}
  // room for a finger: up and down from its middle, as far as a tap still lands on it
  const x=(r.left+r.right)/2,y=(r.top+r.bottom)/2,hit=d=>{const h=document.elementFromPoint(x,y+d);return !!h&&e.contains(h)};
  if(y>30&&y<innerHeight-30&&!e.disabled&&hit(0)){let up=0,down=0;while(up<22&&hit(-up-1))up++;while(down<22&&hit(down+1))down++;if(up+down+1<39)put('tap',e,up+down+1)}}
 for(const m of all.filter(e=>e.matches('[role=menu],.more-menu,.chat-menu-list,.graph-sort-list'))){const r=rect(m),kids=[...m.children].filter(k=>(shown(k)||k.tagName==='HR')&&css(k).position!=='absolute');if(!kids.length)continue;
  if(!m.matches('.more-menu')){const above=top([rect(kids[0])])-r.top,below=r.bottom-rect(kids.at(-1)).bottom;if(m.scrollHeight<=m.clientHeight+1&&Math.abs(above-below)>off)put('ends',m,above-below)}
  if(r.right-r.left<innerWidth-1&&Math.min(r.left,innerWidth-r.right)<4)put('screen',m,Math.min(r.left,innerWidth-r.right));
  let last=null,step=null;for(const k of kids){const t=words(k);if(k.tagName==='HR'||!t.length||bottom(t)-top(t)>30){last=step=null;continue}
   const y=mid(t);if(last!==null){if(step!==null&&Math.abs(y-last-step)>off)put('steps',k,y-last-step);step??=y-last}last=y}}
 return {found,rows}};
