// A lazy part (dashboard_parts.LAZY 'mailtext'; not in 'msgview', which is at its budget): a plain-text email's body.
// Every place that loads 'msgview' to draw messages loads it too (emailOpen, the reply window, Graph's), as with 'rx'.
// Its styles (events-message-text.css, no comments there: a lazy part's styles ship with theirs): the ••• is Gmail's
// small pill at the text's left edge, each ">" level inside it a quiet rule on the left.
// The date beside the sender in a folded message row.
const mailDay=v=>localeDate(v,DL,{day:'numeric',month:'short'});
// Plain text as Gmail shows it, in paragraphs (a blank line starts one). What it quotes folds behind a ••• (Gmail's
// trimmed content), told by structure as machine/mail_quotes.py quoted tells it, in any language: a run of ">" lines
// with the line above that says whose they are (it ends in a colon and names an address or a date with its time, over
// up to three lines), and all from a reply header on (one that names both, with nothing marked under it), Outlook's
// "From:" over "Sent:", a header block by its shape (labels, an address first, a date second) or a dashed line
// ("-----Original Message-----"). A forward's dashed line ends the looking: what it sends shows, and so does a quote
// with nothing written above it. Inside the fold each ">" level is a blockquote. A signature after "-- " and a lone
// ">" paragraph read quieter.
const MQ_ADDR=/[^\s<>()[\]"',;:]+@[^\s<>()[\]"',;:]+\.[a-z]{2,}/i,MQ_LBL=/^\s*\**\p{L}[^:：*<@]{0,24}\**\s*[:：]\s/u,
 mqMark=l=>/^\s*>/.test(l),mqStrip=l=>l.replace(/^\s*>\s?/,''),
 // 1: an address, 2: a date and its time, 3: both
 mqWho=x=>MQ_ADDR.test(x)+2*(/(?<!\d)(?:19|20)\d\d(?!\d)|\d[./-]\d\d?[./-]\d/.test(x)&&/\d[:.h]\d\d(?!\d)/.test(x));
// Plain text's own markup reads as what it means: "a@b.c <mailto:a@b.c>" and "+32 470 12 34 56 <tel:…>" one link each,
// "text <https://…>" a link on the word before it (only web, mail and phone links: safeHref); an inline picture's
// "<image001.png>" goes.
const mqLinks=s=>{const out=[];let at=0;
 for(const m of s.matchAll(/(\+?\d[\d ().-]{4,}\d|[^\s<>]+)?[ \t]*<((?:https?|mailto|tel):[^\s<>]+)>/gi)){
  out.push(linkify(s.slice(at,m.index)),html`<a href="${safeHref(m[2])}" target="_blank" rel="noreferrer">${m[1]||m[2].replace(/^(mailto|tel):/i,'')}</a>`);at=m.index+m[0].length}
 return [...out,linkify(s.slice(at))]};
function mailText(said){const L=said.replace(/<[^\s<>]+\.(?:png|jpe?g|gif|webp|heic)(?:@[^\s<>]*)?>\n?/gi,'').split('\n'),q=L.map(()=>0),n=L.length,w=t('Show quoted text');let sure=0,sig=0;
 for(let i=0;i<n;i++){const l=L[i];if(!l.trim())continue;
  if(mqMark(l)){let e=i+1,j=i,s=i,k=i-1;while(j<n&&(mqMark(L[j])||!L[j].trim()))if(mqMark(L[j++]))e=j;
   while(k>=0&&!L[k].trim())k--;
   // its attribution, closest first; one with a date is whole
   for(let a=k,x;a>k-3&&L[a]?.trim()&&!q[a]&&!mqMark(L[a])&&(a==k||!/[.!?]$/.test(L[a].trim()));a--)if(/[:：]\W*$/.test(L[k])&&(x=mqWho(L.slice(a,k+1).join(' ')))){s=a;if(x>1)break}
   // one ">" line by itself is no quote
   sure||=s<i||e-i>1;q.fill(1,s,e);i=e-1;continue}
  if(/^\s*-{8,}\s*[^-\s]/.test(l))break;
  let rest=/^\s*-{4,7}[^-].{2,60}-{4,7}\s*$/.test(l)||MQ_LBL.test(l)&&MQ_ADDR.test(l)&&MQ_LBL.test(L[i+1])&&mqWho(L[i+1])>1&&MQ_LBL.test(L[i+2])||/^From:\s/i.test(l)&&/^Sent:\s/i.test(L[i+1]);
  for(let m=i,x='';!rest&&m<i+3&&L[m]?.trim()&&!mqMark(L[m])&&(m==i||!/[.!?]$/.test(L[m-1].trim()));m++)if(/[:：]\W*$/.test(x+=' '+L[m])){rest=mqWho(x)>2&&!mqMark(L.slice(m+1).find(y=>y.trim())||'');break}
  // from there on, with the blank lines and the rule over it
  if(rest){while(i&&(!L[i-1].trim()||/^\s*[_=—–-]{5,}\s*$/.test(L[i-1]))&&!q[i-1])i--;q.fill(1,i);sure=1;break}}
 if(!sure||q[L.findIndex(l=>l.trim())])q.fill(0);
 const paras=p=>p.join('\n').split(/\n\s*\n/).map(x=>{x=x.replace(/^\s*\n|\n\s*$/g,'');const ls=x.split('\n'),lone=ls.every(mqMark);if(/^--\s?$/.test(ls[0]))sig=1;
  return x.trim()?html`<p class="${lone||sig?'email-quiet':''}">${mqLinks(lone?ls.map(mqStrip).join('\n'):x)}</p>`:''});
 const quote=p=>{const out=[];for(let i=0,j;i<p.length;i=j){const m=mqMark(p[i]);for(j=i+1;j<p.length&&(mqMark(p[j])==m||!p[j].trim());)j++;
  out.push(m?html`<blockquote>${quote(p.slice(i,j).map(mqStrip))}</blockquote>`:paras(p.slice(i,j)))}return out};
 const out=[];for(let i=0,j;i<n;i=j){for(j=i;j<n&&q[j]==q[i];)j++;
  out.push(q[i]?html`<details class="email-trim"><summary aria-label="${w}" title="${w}">•••</summary>${quote(L.slice(i,j))}</details>`:paras(L.slice(i,j)))}
 return html`<div class="email-text">${out}</div>`}
