// A lazy part (dashboard_parts.LAZY 'rx'; not in 'msgview', which is at its budget): reactions in the message viewer.
// Every place that loads 'msgview' to draw messages loads it too (emailOpen, the reply window's conversation, Graph's).
// Its styles (events-reactions.css, no comments there: a lazy part's styles ship with theirs): the badge sits under
// an email, and over a bubble's lower edge on its outer corner, right on the owner's and left on others', as WhatsApp
// has it, with room under it before the next bubble.
// Reactions (machine/reactions.py) are no messages: each goes on the message it reacts to (its key) as rx, the latest
// per person, one taken back gone. Returns the rest: messages, and a reaction whose message isn't here (rxLine, events-message.js).
// Called on everything a thread shows at once, so one whose message comes in later (Show earlier) goes on it then.
function reactsIn(list){const key=(o,k)=>[o.rxScope,k].join('|'),by=new Map(list.filter(o=>o.key&&!o.react).map(o=>[key(o,o.key),o]));list.forEach(o=>delete o.rx);
 return list.filter(o=>{const r=o.react,m=r&&by.get(key(o,r.to));if(m){const who=o.rxActor||o.from;(m.rx||=new Map).delete(who);m.rx.set(who,[o.from,r.emoji,o.occurred_at])}return !r||!m&&r.emoji})}
// A message's reactions as a badge, "👍 2 ❤️ 1" (counts once there are more), which opens to who put which; then what
// the view adds under the bubble (o.extra: the reply window's Slack channel, its Reply in thread, events-reply-slack.js)
function rxBadge(o){return html`${self.rxRender?.(o)||''}${o.extra||''}`}
function rxBadgeHTML(title,label,lines){return html`<details class="msg-rx" data-rx-badge><summary title="${title}">${label}</summary><p>${lines}</p></details>`}
