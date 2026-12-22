// The kit the dashboard shares with the apps connected AIs draw (machine/ai/apps.py): esc and the html`` builder.
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// Markup that escapes by construction: in html`...` every ${} is escaped (as esc() does) unless it is itself an html``
// result, or raw() of a vetted constant (raw() is for constants in this file only, never for data); an array's items
// are joined the same way. setHTML is the one innerHTML write for it and takes nothing else, so a forgotten esc() can no
// longer put someone's text into the page as markup. Escaping doesn't make a link safe: every href and src that comes
// from data goes through safeHref. htmlT is t() for a sentence whose {} holds markup (a <time>, a button).
class SafeHTML{constructor(s){this.s=s}toString(){return this.s}}
const raw=s=>new SafeHTML(String(s));
const htmlPart=v=>v instanceof SafeHTML?v.s:Array.isArray(v)?v.map(htmlPart).join(''):esc(v);
const html=(parts,...vals)=>new SafeHTML(parts.reduce((o,p,i)=>o+htmlPart(vals[i-1])+p));
const setHTML=(el,h)=>{if(h==='')return el.replaceChildren();if(!(h instanceof SafeHTML))throw new TypeError('setHTML takes html`` results only');el.innerHTML=h.s};  // '' empties it
