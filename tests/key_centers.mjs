// For dashboard tests: how a button row lines up, measured on what is drawn (a screenshot of the row), not on element
// boxes or font metrics. For each button: label, its first letter's ink center (a capital), and badge, its key
// badge's border ink center, each against the middle of the button's own border ink; glyph, the key's ink center
// against its badge's. In CSS px; a pixel counts as ink past half way from the background to the strongest ink there
// (as `magick -threshold 50% -trim` reads it). Shoot at 3x so a device pixel is a third of a CSS px.
export async function rowInk(page,row){
 const box=await row.boundingBox(),png=(await row.screenshot()).toString('base64');
 return row.evaluate(async(row,{png,box})=>{
  const img=new Image();img.src='data:image/png;base64,'+png;await img.decode();
  const s=img.width/box.width,c=document.createElement('canvas');c.width=img.width;c.height=img.height;
  const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(img,0,0);
  // rows with ink in a region (CSS px rect, clamped to the shot): [first, last] in device px
  // (outer: the background is what is above the region, for a button's edge: its border or its fill)
  const ink=(l,r,t,b,outer)=>{const x0=Math.max(0,Math.round((l-box.x)*s)),x1=Math.min(c.width,Math.round((r-box.x)*s)),y0=Math.max(0,Math.round((t-box.y)*s)),y1=Math.min(c.height,Math.round((b-box.y)*s));
   const d=g.getImageData(x0,y0,x1-x0,y1-y0).data,w=x1-x0,lum=i=>.299*d[i]+.587*d[i+1]+.114*d[i+2],seen=new Map();
   for(let i=0;i<d.length;i+=4){const v=Math.round(lum(i));seen.set(v,(seen.get(v)||0)+1)}const bg=outer?lum(0):[...seen].sort((a,b)=>b[1]-a[1])[0][0];
   const rows=[];for(let y=0;y<y1-y0;y++){let m=0;for(let x=0;x<w;x++)m=Math.max(m,Math.abs(lum((y*w+x)*4)-bg));rows.push(m)}
   const peak=Math.max(...rows),on=rows.map((m,y)=>m>peak/2?y:-1).filter(y=>y>=0);return [y0+on[0],y0+on.at(-1)]};
  const mid=([a,b])=>(a+b)/2,css=v=>+(v/s).toFixed(2),rect=n=>{const r=document.createRange();r.selectNodeContents(n);return r.getBoundingClientRect()};
  const out=[];
  for(const b of row.querySelectorAll(':scope>button,:scope>span>button,:scope>details>summary')){if(!b.offsetParent)continue;const br=b.getBoundingClientRect();
   // the button's top and bottom border, in a column past its corner and before its label
   const edge=ink(br.left+9,br.left+12,br.top-2,br.bottom+2,true),inside=[edge[0]/s+box.y+2,edge[1]/s+box.y-1];
   const lab=b.querySelector('span')||b,first=document.createRange();first.setStart(lab.firstChild,0);first.setEnd(lab.firstChild,1);const fr=first.getBoundingClientRect();
   const one={c:b.dataset.cr,label:css(mid(ink(fr.left,fr.right,inside[0],inside[1]))-mid(edge))};
   const k=b.querySelector('kbd');
   if(k&&k.offsetParent){const kr=k.getBoundingClientRect(),bw=parseFloat(getComputedStyle(k).borderTopWidth)||1,badge=ink(kr.left,kr.right,kr.top-1,kr.bottom+1),gr=rect(k);
    one.badge=css(mid(badge)-mid(edge));one.glyph=css(mid(ink(gr.left,gr.right,badge[0]/s+box.y+bw+.67,badge[1]/s+box.y-bw+.33))-mid(badge))}
   out.push(one)}
  return out},{png,box})}
