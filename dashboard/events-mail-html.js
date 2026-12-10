// A lazy part (dashboard_parts.LAZY 'mailhtml'; not in 'emailframe', which is at its budget): what an email's body is
// before it is drawn. A text body that is HTML reads in the email frame (events-email-frame.js), and quoted history in
// that frame folds behind a •••.
// A text body that is HTML (a sender that put its HTML in the text part, as is or escaped as "&lt;p&gt;") reads in
// the email frame as the HTML it is, never as literal tags: two known tags at least ("a < b" and "<ann@example.com>" are
// none). machine/text.py markup_html has the same test.
const MARKUP=/<\/?(?:p|br|div|h[1-6]|a|b|strong|em|i|u|ul|ol|li|table|tr|td|th|tbody|span|img|blockquote|html|body|font|center|hr)(?:\s[^<>]*)?\/?>/gi;
const mailMarkup=s=>[s,/&lt;/.test(s)&&new DOMParser().parseFromString(s,'text/html').documentElement.textContent].find(x=>x&&x.match(MARKUP)?.length>1)||'';
// The viewer's body for a message's stored text (fillMessage in events-message.js): in the frame when it is HTML, else
// as text (its text()).
async function mailShown(box,said,o,id,text){const m=mailMarkup(said);if(!m)return text();await lazyPart('emailframe');emailFrame(box,{html:m},o,id)}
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
