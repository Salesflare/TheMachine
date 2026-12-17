// A lazy part (dashboard_parts.LAZY 'mailhtml'): what an email's body is before it is drawn or sent.

const MAIL_BARE=/https:\/\/[^\s<>]*[^\s<>.,;:!?)\]]/g;
const mailMarkText=s=>{let out='',at=0;for(const m of s.matchAll(MAIL_BARE)){out+=s.slice(at,m.index).replace(/[\\*_\[\]]/g,'\\$&')+m[0];at=m.index+m[0].length}return out+s.slice(at).replace(/[\\*_\[\]]/g,'\\$&')};
const mailWrap=(s,mark)=>{const m=/^(\s*)([\s\S]*?)(\s*)$/.exec(s);return m[2]?m[1]+mark+m[2]+mark+m[3]:s};
// Back into the email's marks: links around bold around italic, so the marks always close in order
function mailBody(blocks){const italic=rs=>rs.map(r=>r.i?mailWrap(mailMarkText(r.t),'_'):mailMarkText(r.t)).join('');
 const bold=rs=>{let out='',k=0;while(k<rs.length){const b=rs[k].b,g=[];while(k<rs.length&&rs[k].b===b)g.push(rs[k++]);out+=b?mailWrap(italic(g),'**'):italic(g)}return out};
 const runs=rs=>{let out='',k=0;while(k<rs.length){const h=rs[k].h,g=[];while(k<rs.length&&rs[k].h===h)g.push(rs[k++]);out+=h?`[${bold(g).replace(/\n/g,' ')}](${h})`:bold(g)}return out};
 let n=1;return blocks.map((bl,k)=>{const text=runs(bl.runs);
  if(bl.type==='ul')return '- '+text;if(bl.type==='ol'){n=bl.start!=null?bl.start:n+1;return n+'. '+text}
  return text.replace(/^- /,'\\- ').replace(/^([0-9]{1,3})\. /,'$1\\. ')}).join('\n')}
// A text body that is HTML (a sender that put its HTML in the text part, as is or escaped as "&lt;p&gt;") reads in
// the email frame as the HTML it is, never as literal tags: two known tags at least ("a < b" and "<ann@example.com>" are
// none). machine/text.py markup_html has the same test.
const MARKUP=/<\/?(?:p|br|div|h[1-6]|a|b|strong|em|i|u|ul|ol|li|table|tr|td|th|tbody|span|img|blockquote|html|body|font|center|hr)(?:\s[^<>]*)?\/?>/gi;
const mailMarkup=s=>[s,/&lt;/.test(s)&&new DOMParser().parseFromString(s,'text/html').documentElement.textContent].find(x=>x&&x.match(MARKUP)?.length>1)||'';
// The viewer's body for a message's stored text (fillMessage in events-message.js): in the frame when it is HTML, else
// as text (its text()).
async function mailShown(box,said,o,id,text){const m=mailMarkup(said);if(!m)return text();await lazyPart('emailframe');emailFrame(box,{html:m},o,id)}
const draftFilesBlock=(id,files)=>html`<div class="draft-files"><h3>Attached to your draft</h3><div class="attachments">${draftFileLinks(id,files)}</div></div>`;
