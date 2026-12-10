// A lazy part (dashboard_parts.LAZY 'crop', loaded as a picture is picked: picCrop, graph-crm.js): the crop step of the
// Picture dialog, as the photo croppers in Gmail, WhatsApp and Slack have it. What it does:
// - The picture fills a square stage under a round frame (every picture shows round, base-design.css); outside the
//   frame it is dimmed. It opens centered: a person's photo filling the frame (the largest square), an organization's
//   logo whole inside it, centered with a small margin (a wide wordmark fits, on white, as logos show).
// - Drag (mouse, touch or pen) moves it. Zoom with the slider, the mouse wheel or trackpad (at the pointer) or a pinch
//   (between the fingers). Zoom goes from the whole picture inside the frame up to 4x filling it; zoomed in, the
//   picture always covers the frame, zoomed out it stays inside it, the rest of the frame filled: white for a logo, a
//   neutral gray for a photo (what the saved picture has there too). Past the picture the stage is the dialog's own
//   surface, no band of its own, so only the circle stands out (its ring white, edged for a white logo on white).
// - Keyboard: the stage takes focus; arrow keys move the picture (Shift: further), + and - zoom, 0 goes back to the
//   start, Enter saves; the slider is a native range.
// - Save sends a square JPEG of what the frame holds, 512px (sharp on a retina screen at the page's 72px), its quality
//   stepped down until it is under 100 kB as a data link (the Machine takes up to 200 kB). Cancel goes back to the
//   dialog with the old picture kept; Escape or x closes it, also keeping it.
// - Big photos load fast and the right way up: a file is decoded with its EXIF rotation applied (createImageBitmap
//   'from-image'; an image element as fallback, and for a found picture's data link), then held at most 2048px on its
//   long side, so a drag redraws a small bitmap, never a phone's 12 MP original.
// Its look, a style sheet of its own as it loads.
document.head.append(Object.assign(document.createElement('style'),{id:'crop-view',textContent:`
.crop-stage{display:block;width:min(320px,100%);aspect-ratio:1;margin:12px auto 0;border-radius:12px;overflow:hidden;touch-action:none;cursor:grab;user-select:none}
.crop-stage:active{cursor:grabbing}.crop-stage:focus-visible{outline:2px solid var(--mint);outline-offset:2px}.crop-stage canvas{display:block;width:100%;height:100%}
.crop-zoom{display:flex;align-items:center;gap:10px;width:min(320px,100%);margin:12px auto 0;color:var(--muted)}.crop-zoom input{flex:1;min-width:0;margin:0;accent-color:var(--mint)}
.crop-zoom svg{flex:none;fill:none;stroke:currentColor;stroke-width:1.8}.crop-help{margin:8px 0 0;color:var(--muted);font-size:var(--fs-sm);text-align:center}`}));
const cropSvg=n=>html`<svg width="${n}" height="${n}" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 16 5-5 5 5 3-3 5 5"/></svg>`;
// The picture as a bitmap, upright, at most 2048px on its long side
async function cropDecode(src){let b;
 if(src instanceof Blob)try{b=await createImageBitmap(src,{imageOrientation:'from-image'})}catch{}
 if(!b){const u=src instanceof Blob?URL.createObjectURL(src):src,im=new Image();im.src=u;
  try{await im.decode();b=await createImageBitmap(im)}catch{throw new Error(t('That isn’t a picture this browser can read.'))}finally{if(u!==src)URL.revokeObjectURL(u)}}
 const k=Math.min(1,2048/Math.max(b.width,b.height));if(k===1)return b;
 const s=await createImageBitmap(b,{resizeWidth:Math.round(b.width*k),resizeHeight:Math.round(b.height*k),resizeQuality:'high'});b.close();return s}
// The crop step in #crm-form: save(data) is its Save, back() its Cancel
async function cropOpen(src,org,save,back){const bmp=await cropDecode(src),w=bmp.width,h=bmp.height,fill=org?'#fff':'#e4e4e7';
 setHTML($('#crm-form'),html`${crmHead('Picture')}<div class="crop-stage" tabindex="0" role="group" aria-label="Picture position: arrow keys move it, + and - zoom"><canvas></canvas></div>
<label class="crop-zoom">${cropSvg(14)}<input type="range" min="0" max="1000" aria-label="Zoom">${cropSvg(22)}</label><p class="crop-help">Drag to move, zoom to fit.</p>
<p class="ed-note warn" data-crm-error role="alert" hidden></p><div class="ed-actions"><span class="grow"></span><button type="button" class="ghost" data-crop-cancel>Cancel</button><button type="button" class="primary" data-crop-save>Save</button></div>`);
 const f=$('#crm-form'),stage=f.querySelector('.crop-stage'),cv=stage.querySelector('canvas'),g=cv.getContext('2d'),zoom=f.querySelector('.crop-zoom input');
 // s: stage px per picture px; (x,y): the picture's point at the frame's center. The frame is 84% of the stage.
 // Zoomed all the way out the whole picture, corners too, sits inside the circle with a small margin.
 let S=0,F=0,lo=1,hi=1,s=1,x=w/2,y=h/2,frame=0;const fit=()=>{S=stage.clientWidth||320;F=S*.84;lo=.92*F/Math.hypot(w,h);hi=4*F/Math.min(w,h)};
 const clamp=()=>{s=Math.min(hi,Math.max(lo,s));const r=F/2/s,c=(v,n)=>Math.min(Math.max(v,Math.min(r,n-r)),Math.max(r,n-r));x=c(x,w);y=c(y,h)};
 const draw=()=>{frame=0;const d=devicePixelRatio||1;if(cv.width!==Math.round(S*d))cv.width=cv.height=Math.round(S*d);
  g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,S,S);g.beginPath();g.arc(S/2,S/2,F/2,0,7);g.fillStyle=fill;g.fill();g.imageSmoothingQuality='high';const X=S/2-x*s,Y=S/2-y*s;g.drawImage(bmp,X,Y,w*s,h*s);
  g.save();g.beginPath();g.rect(X,Y,w*s,h*s);g.clip();g.beginPath();g.rect(0,0,S,S);g.arc(S/2,S/2,F/2,0,7);g.fillStyle='rgba(0,0,0,.5)';g.fill('evenodd');g.restore();
  g.beginPath();g.arc(S/2,S/2,F/2,0,7);g.strokeStyle='rgba(0,0,0,.2)';g.lineWidth=4;g.stroke();g.strokeStyle='#fff';g.lineWidth=2;g.stroke();zoom.value=Math.round(1000*Math.log(s/lo)/Math.log(hi/lo))};
 const paint=()=>{clamp();frame||=requestAnimationFrame(draw)};
 // zoom to z, the picture's point at (px,py) (stage px from its center) staying there
 const zoomAt=(z,px=0,py=0)=>{x+=px/s;y+=py/s;s=Math.min(hi,Math.max(lo,z));x-=px/s;y-=py/s;paint()};
 const start=()=>{fit();s=org?lo:F/Math.min(w,h);x=w/2;y=h/2;paint()};start();
 new ResizeObserver(()=>{if(!stage.isConnected)return;const k=F/s;fit();s=F/k;paint()}).observe(stage);
 const at=e=>{const r=stage.getBoundingClientRect();return [e.clientX-r.left-r.width/2,e.clientY-r.top-r.height/2]},move=(dx,dy)=>{x-=dx/s;y-=dy/s;paint()},touch=new Map;let pinch=0;
 stage.addEventListener('pointerdown',e=>{stage.setPointerCapture(e.pointerId);touch.set(e.pointerId,at(e));pinch=0});
 stage.addEventListener('pointermove',e=>{const was=touch.get(e.pointerId);if(!was)return;const now=at(e);touch.set(e.pointerId,now);
  if(touch.size===1)return move(now[0]-was[0],now[1]-was[1]);
  const [a,b]=[...touch.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pinch)zoomAt(s*d/pinch,(a[0]+b[0])/2,(a[1]+b[1])/2);pinch=d});
 for(const k of ['pointerup','pointercancel'])stage.addEventListener(k,e=>{touch.delete(e.pointerId);pinch=0});
 stage.addEventListener('wheel',e=>{e.preventDefault();zoomAt(s*Math.exp(-e.deltaY*(e.deltaMode?.05:.0015)),...at(e))},{passive:false});
 zoom.addEventListener('input',()=>zoomAt(lo*(hi/lo)**(zoom.value/1000)));
 const send=()=>{const c=document.createElement('canvas'),N=512,k=N*s/F,o=c.getContext('2d');c.width=c.height=N;o.fillStyle=fill;o.fillRect(0,0,N,N);
  o.imageSmoothingQuality='high';o.drawImage(bmp,N/2-x*k,N/2-y*k,w*k,h*k);let q=.9,u=c.toDataURL('image/jpeg',q);while(u.length>1e5&&q>.5)u=c.toDataURL('image/jpeg',q-=.1);save(u)};
 stage.addEventListener('keydown',e=>{const m=e.shiftKey?24:4,k=e.key,d={ArrowLeft:[-m,0],ArrowRight:[m,0],ArrowUp:[0,-m],ArrowDown:[0,m]}[k];
  if(d)move(...d);else if(k==='+'||k==='=')zoomAt(s*1.1);else if(k==='-')zoomAt(s/1.1);else if(k==='0')start();else if(k==='Enter')send();else return;e.preventDefault()});
 f.querySelector('[data-crop-save]').onclick=send;f.querySelector('[data-crop-cancel]').onclick=back}
