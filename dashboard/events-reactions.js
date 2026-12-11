// A lazy part (dashboard_parts.LAZY 'rx'; not in 'msgview', which is at its budget): reactions in the message viewer.
// Every place that loads 'msgview' to draw messages loads it too (emailOpen, the reply window's conversation, Graph's).
// Its styles (events-reactions.css, no comments there: a lazy part's styles ship with theirs): the badge sits under
// an email, and on a bubble's lower corner, left on the owner's and right on others', as messengers have it.
// Reactions (machine/reactions.py) are no messages: each goes on the message it reacts to (its key) as rx, the latest
// per person, one taken back gone. Returns the rest: messages, and a reaction whose message isn't here (rxLine, events-message.js).
// Called on everything a thread shows at once, so one whose message comes in later (Show earlier) goes on it then.
function reactsIn(list){const by=new Map(list.map(o=>[o.key,o]));list.forEach(o=>delete o.rx);
 return list.filter(o=>{const r=o.react,m=r&&by.get(r.to);if(m&&m!==o){(m.rx||=new Map).delete(o.from);r.emoji&&m.rx.set(o.from,r.emoji)}return !r||!m&&r.emoji})}
// A message's reactions as a badge, "👍 2 ❤️ 1" (counts once there are more), which opens to who put which; then what
// the view adds under the bubble (o.extra: the reply window's Slack channel, its Reply in thread, events-reply-slack.js)
function rxBadge(o){const n=new Map,who=[...o.rx||[]];if(!who.length)return o.extra||'';who.forEach(([,e])=>n.set(e,(n.get(e)||0)+1));
 return html`<details class="msg-rx"><summary title="${who.map(([f,e])=>sender(f)+' '+e).join(', ')}">${[...n].map(([e,c])=>who.length>1?e+' '+c:e).join(' ')}</summary><p>${who.map(([f,e])=>html`<span translate="no">${e} ${sender(f)}</span>`)}</p></details>${o.extra||''}`}
