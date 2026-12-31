// For older browsers
(()=>{const def=(o,k,f)=>{if(o&&!(k in o))Object.defineProperty(o,k,{value:f,writable:true,configurable:true})};
const at=function(i){i=Math.trunc(i)||0;if(i<0)i+=this.length;return i<0||i>=this.length?undefined:this[i]};
for(const c of [Array,String,Object.getPrototypeOf(Int8Array)])def(c.prototype,'at',at);
def(Array.prototype,'findLastIndex',function(f,t){for(let i=this.length-1;i>=0;i--)if(f.call(t,this[i],i,this))return i;return-1});
def(Array.prototype,'findLast',function(f,t){const i=this.findLastIndex(f,t);return i<0?undefined:this[i]});
for(const c of [Element,DocumentFragment])def(c.prototype,'replaceChildren',function(...k){this.textContent='';this.append(...k)});
def(Element.prototype,'checkVisibility',function(){return this.getClientRects().length>0});
if(window.crypto?.getRandomValues)def(crypto,'randomUUID',()=>{const b=crypto.getRandomValues(new Uint8Array(16));b[6]=b[6]&15|64;b[8]=b[8]&63|128;
 const h=[...b].map(x=>x.toString(16).padStart(2,'0')).join('');return`${h.slice(0,8)}-${h.slice(8,12)}-${h.slice(12,16)}-${h.slice(16,20)}-${h.slice(20)}`})})();
