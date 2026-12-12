// A lazy part (dashboard_parts.LAZY 'replymarks'): what the owner did with an email conversation, as lines in its reply
// window. An email's reply window (gmThread, events-reply-gmail.js) draws its cards again as it opens, unfolds and comes
// back: after each drawing the lines (markLine, events-message.js) go in before the first card after them, never into a
// fold (its [data-unfold] button), the later ones after the last. events-message.js loads it once such a window has lines.
function markThread(d){const e=[...d.querySelectorAll('[data-ev]')],l=e[0]?.parentElement?.parentElement,f=l?.firstElementChild;if(!f||l.marked===f)return;l.marked=f;
 const c=typeof sendDraft<'u'&&around.get('event='+sendDraft?.event),mails=d.ctx?.mails;if(!c?.marks?.length||!mails)return;
 const at=o=>Date.parse(o.occurred_at),cards=e.map(b=>[b.parentElement,mails.find(o=>String(o.event_id)===b.dataset.ev)]).filter(x=>x[1]&&x[0].parentElement===l);
 let tail=cards.at(-1)?.[0];if(tail)for(const o of marksAmong(c,{},at(cards[0][1]))){const n=cards.find(x=>at(x[1])>at(o))?.[0],p=htmlNodes(markLine(o,1)).firstElementChild;
  if(!n){tail.after(p);tail=p}else if(!n.previousElementSibling?.matches('[data-unfold]'))n.before(p)}}
