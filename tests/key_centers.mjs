// For dashboard tests: how far each key badge (a <kbd> in a button) is off center, in CSS px, measured on what is
// drawn. glyph: the center of the key's ink (from a screenshot of the row, inside the badge's border) against the
// badge's center. badge: the badge's center against the center of its button label's cap height (the label's baseline
// from its text rect and the font's metrics, the cap height of its "H"). Element boxes alone don't tell: mono fonts sit
// high in their line.
export async function keyCenters(page,row){
 const box=await row.boundingBox(),png=(await row.screenshot()).toString('base64');
 return row.evaluate(async(row,{png,box})=>{
  const img=new Image();img.src='data:image/png;base64,'+png;await img.decode();
  const s=img.width/box.width,c=document.createElement('canvas');c.width=img.width;c.height=img.height;
  const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(img,0,0);
  const ctx=document.createElement('canvas').getContext('2d'),fontOf=el=>{const cs=getComputedStyle(el);return `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`};
  const out=[];
  for(const b of row.querySelectorAll('button')){const k=b.querySelector('kbd');if(!k||!k.offsetParent)continue;
   const kr=k.getBoundingClientRect(),bw=parseFloat(getComputedStyle(k).borderTopWidth)||0;
   // the badge's inside, in screenshot pixels, a pixel clear of the border; across, only the key's own text
   const kt=document.createRange();kt.selectNodeContents(k);const gr=kt.getBoundingClientRect();
   const x0=Math.floor((gr.left-box.x)*s),x1=Math.ceil((gr.right-box.x)*s),y0=Math.ceil((kr.top-box.y+bw)*s)+1,y1=Math.floor((kr.bottom-box.y-bw)*s)-1;
   const d=g.getImageData(x0,y0,x1-x0,y1-y0).data,w=x1-x0,lum=i=>.299*d[i]+.587*d[i+1]+.114*d[i+2];
   // the background: the commonest shade inside
   const seen=new Map();for(let i=0;i<d.length;i+=4){const v=Math.round(lum(i));seen.set(v,(seen.get(v)||0)+1)}const bg=[...seen].sort((a,b)=>b[1]-a[1])[0][0];
   const rows=[];for(let y=0;y<y1-y0;y++){let m=0;for(let x=0;x<w;x++)m=Math.max(m,Math.abs(lum((y*w+x)*4)-bg));rows.push(m)}
   const peak=Math.max(...rows),ink=rows.map((m,y)=>m>peak*.35?y:-1).filter(y=>y>=0);
   const inkMid=(y0+(ink[0]+ink.at(-1)+1)/2)/s+box.y,mid=kr.top+kr.height/2;
   // the label's cap height
   const r=document.createRange();r.selectNodeContents(b.firstChild);const tr=r.getClientRects()[0];
   ctx.font=fontOf(b);const fm=ctx.measureText('H'),base=tr.top+(tr.height-fm.fontBoundingBoxAscent-fm.fontBoundingBoxDescent)/2+fm.fontBoundingBoxAscent;
   out.push({key:k.textContent,glyph:+(inkMid-mid).toFixed(2),badge:+(mid-(base-fm.actualBoundingBoxAscent/2)).toFixed(2)})}
  return out},{png,box})}
