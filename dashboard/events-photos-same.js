// A lazy part (dashboard_parts.LAZY 'samephoto'): two WhatsApp messages that are one HD photo, from before wacli said so
// (machine/sources/whatsapp_hd.py). chatThreadHTML hands it the messages it draws when some may be compared; a pair is two
// neighbors of one sender, seconds apart, the second file at least twice the first, and nothing else in those seconds
// (an album). Within one second the order here says nothing: the smaller file is the first. Once both pictures are on screen
// they are compared here, and the Machine keeps the answer. Nothing moves now: they become one when the conversation
// is next opened. When in doubt they stay two: a second shot of the same scene is a photo of its own.
const SAME_GRID=128,SAME_MEAN=2,SAME_MOST=10,SAME_PLAIN=8,sameWait=new Map,sameDone=new Set;
function samePhotos(msgs){
 const at=o=>Date.parse(o.occurred_at),size=o=>o.photo?.compare?.size;
 msgs.forEach((b,i)=>{let a=msgs[i-1];if(!a||!size(a)||!size(b))return;
  if(at(a)===at(b)&&size(a)>size(b))[a,b]=[b,a];
  const key=a.event_id+'|'+b.event_id;
  if(b.photo.compare.told||a.from!==b.from||sameDone.has(key)||size(b)<2*size(a)||at(b)-at(a)>3e3||msgs.some(o=>o!==a&&o!==b&&at(o)>=at(a)&&at(o)<=at(b)))return;
  sameWait.set(key,[a,b])});
 requestAnimationFrame(sameCheck)}
document.addEventListener('load',e=>{if(sameWait.size&&e.target.closest?.('.wa-photo'))sameCheck()},true);
function sameCheck(){
 const imgs=[...document.querySelectorAll('.convo .wa-photo img')].filter(i=>i.complete&&i.naturalWidth),of=o=>imgs.find(i=>i.getAttribute('src')===photoSrc(o.photo));
 for(const [key,[a,b]] of sameWait){const x=of(a),y=of(b);if(!x||!y)continue;
  sameWait.delete(key);sameDone.add(key);
  request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'whatsapp_same_photo',args:{first:a.event_id,second:b.event_id,same:samePicture(x,y)}})}).catch(errCaught)}}
// Both at the first one's size, then down to a small gray picture the same way. One picture saved twice differs by a
// shade there; another shot has its edges elsewhere, or a spot that changed, and that one spot decides. A picture
// without detail (a dark or an empty one) can't tell, so it stays its own.
function samePicture(a,b){
 const w=a.naturalWidth,h=a.naturalHeight,W=b.naturalWidth,H=b.naturalHeight;
 if(W<w||H<h||Math.abs(W*h/H-w)>2||Math.abs(H*w/W-h)>2)return false;
 const x=grayOf(a,w,h),y=grayOf(b,w,h),n=x.length;let sum=0,most=0,light=0,spread=0;
 for(let i=0;i<n;i++){const d=Math.abs(x[i]-y[i]);sum+=d;most=Math.max(most,d);light+=x[i]/n}
 for(let i=0;i<n;i++)spread+=(x[i]-light)**2/n;
 return Math.sqrt(spread)>=SAME_PLAIN&&sum/n<=SAME_MEAN&&most<=SAME_MOST}
function grayOf(img,w,h){
 let from=img,W=img.naturalWidth,H=img.naturalHeight;
 const to=(nw,nh)=>{const c=make('canvas');c.width=nw;c.height=nh;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(from,0,0,nw,nh);from=c;W=nw;H=nh;return g};
 while(W>2*w)to(Math.round(W/2),Math.round(H/2));
 to(w,h);
 while(W>2*SAME_GRID||H>2*SAME_GRID)to(Math.max(SAME_GRID,Math.round(W/2)),Math.max(SAME_GRID,Math.round(H/2)));
 const d=to(SAME_GRID,SAME_GRID).getImageData(0,0,SAME_GRID,SAME_GRID).data,out=new Float32Array(SAME_GRID**2);
 for(let i=0;i<out.length;i++)out[i]=.299*d[4*i]+.587*d[4*i+1]+.114*d[4*i+2];
 return out}
