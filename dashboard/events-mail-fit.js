// A lazy part (dashboard_parts.LAZY 'mailfit'): adjust an HTML email after its frame has drawn.
// Quoted history folds behind a ••• as Gmail folds it, told by the marks mail apps put on it: Gmail's .gmail_quote,
// Apple Mail's and Thunderbird's blockquote type=cite, Outlook's #divRplyFwdMsg reply header, Yahoo's .yahoo_quoted, or
// a blockquote that nothing follows under a line that says whose it is ("On … wrote:": it ends in a colon, with an
// address or a time). What follows the mark folds with it, and only under something written. Everything else shows as
// drawn: a box, table or card is the mail's own, also when it repeats a subject seen earlier in the thread.
function foldQuotes(doc){const b=doc.body,r=doc.createRange(),said=(a,z)=>{a?r.setStartAfter(a):r.setStart(b,0);z?r.setEndBefore(z):r.setEnd(b,b.childNodes.length);return r.toString().trim()};
 let s=b.querySelector('.gmail_quote,blockquote[type=cite],#divRplyFwdMsg,.yahoo_quoted'),w=t('Show quoted text');
 if(!s){const p=[...b.querySelectorAll('blockquote')].find(x=>!x.parentElement.closest('blockquote')&&!said(x))?.previousElementSibling;s=p&&/[:：]\W*$/.test(p.textContent.trim())&&/@|\d[:.h]\d\d/.test(p.textContent)&&p}
 if(!s||!said(null,s))return;
 const d=doc.createElement('details'),m=d.appendChild(doc.createElement('summary'));d.className='quote-fold';m.textContent='•••';m.title=w;m.setAttribute('aria-label',w);
 doc.head.append(Object.assign(doc.createElement('style'),{textContent:'.quote-fold>summary{display:inline-block;list-style:none;cursor:pointer;margin:0 0 .85em;padding:0 8px;border:1px solid #dadce0;border-radius:99px;color:#5f6368;font-size:11px;line-height:14px;letter-spacing:1px}.quote-fold>summary::-webkit-details-marker{display:none}'}));
 s.before(d);for(let n=s,x;n;n=x){x=n.nextSibling;d.append(n)}}

// Scroll only the table's box, and fade its end while there are columns out of view. Fit again as the frame resizes.
function mailFit(doc){foldQuotes(doc);const tables=new Set(doc.querySelectorAll('table:not(table table)')),fades=[];
 return ()=>{for(const t of tables)if(t.scrollWidth>t.parentElement.clientWidth){
  const scroll=doc.createElement('div');scroll.style.overflow='auto';
  t.before(scroll);scroll.append(t);tables.delete(t);
  const fade=()=>{scroll.style.maskImage=scroll.scrollWidth-scroll.clientWidth-Math.abs(scroll.scrollLeft)>1
   ?`linear-gradient(to ${getComputedStyle(scroll).direction==='rtl'?'left':'right'},#000 calc(100% - 24px),transparent)`:''};
  scroll.addEventListener('scroll',fade);fades.push(fade)}
  fades.forEach(f=>f())}}
