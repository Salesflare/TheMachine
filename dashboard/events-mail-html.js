// A lazy part (dashboard_parts.LAZY 'mailhtml'): what an email's body is before it is drawn.
// A text body that is HTML (a sender that put its HTML in the text part, as is or escaped as "&lt;p&gt;") reads in
// the email frame as the HTML it is, never as literal tags: two known tags at least ("a < b" and "<ann@example.com>" are
// none). machine/text.py markup_html has the same test.
const MARKUP=/<\/?(?:p|br|div|h[1-6]|a|b|strong|em|i|u|ul|ol|li|table|tr|td|th|tbody|span|img|blockquote|html|body|font|center|hr)(?:\s[^<>]*)?\/?>/gi;
const mailMarkup=s=>[s,/&lt;/.test(s)&&new DOMParser().parseFromString(s,'text/html').documentElement.textContent].find(x=>x&&x.match(MARKUP)?.length>1)||'';
// The viewer's body for a message's stored text (fillMessage in events-message.js): in the frame when it is HTML, else
// as text (its text()).
async function mailShown(box,said,o,id,text){const m=mailMarkup(said);if(!m)return text();await lazyPart('emailframe');emailFrame(box,{html:m},o,id)}
