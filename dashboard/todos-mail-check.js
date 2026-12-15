// The last check's details, under the head's "Checked 10:03" once pressed (todos-check.js checkSlot): what it read from
// every source (email, chats, phone notifications, the rest) and what came of it, "5 messages · no new to-dos", with
// Check now, then one row per thread or chat: its source's one-color mark (todos-logos.js), who, the subject or first
// words, and its new to-do (held until when, if it waits) or the check's reason it needed nothing; a row opens its new
// messages in the message viewer, with what was said around them (openEvent).
// When a held to-do comes: [tomorrow?, the time, or a weekday and the time]
const heldAt=v=>{const d=new Date(v),tm=new Date();tm.setDate(tm.getDate()+1);
 return localDay(d)===localDay(tm)?[true,fmtHM(d)]:[false,localDay(d)===localDay(new Date())?fmtHM(d):localeDate(d,DL,{weekday:'short'})+' '+fmtHM(d)]};
// What it read, one total in a neutral word; the list's icons say which source each row came from. Its time only when a
// later check, the one the head names, found nothing to read
const mailCheckRead=m=>checkClock(m.at)===checkedAt()?t(['{} message','{} messages'],m.read):t(['Checked {} message at {}','Checked {} messages at {}'],m.read,checkClock(m.at));
function mailCheckLine(m){const [tmw,when]=m.held&&m.held_until?heldAt(m.held_until):[],
 held=when?t(tmw?['{} to-do held until tomorrow {}','{} to-dos held until tomorrow {}']:['{} to-do held until {}','{} to-dos held until {}'],m.held,when):'';
 return [mailCheckRead(m),m.todos?(held&&m.held===m.todos?'':t(['{} new to-do','{} new to-dos'],m.todos)):t('no new to-dos'),held].filter(Boolean).join(' · ')}
function mailCheckWhy(r){if(r.todo){const [tmw,when]=r.held_until?heldAt(r.held_until):[];
  return html`<span class="mc-why mc-todo"><b>${when?t(tmw?'Held until tomorrow {}':'Held until {}',when):t('New to-do')}</b> <span translate="no">${r.todo}</span></span>`}
 return r.later?html`<span class="mc-why">${t('Read again in the next check')}</span>`:r.why?html`<span class="mc-why" translate="no">${r.why}</span>`:''}
// Read like an inbox: the source's icon, who (a person, or an app by name; a Slack DM with no name yet as "Slack DM"),
// how many new messages when more than one (the rows add up to the line's total), the subject or first words in a quieter
// color, and the time. An email always names its sender and subject (Unknown sender when a chat or update has nothing).
function mailCheckRow(r){const mail=!r.source||r.source==='email',who=(r.from&&sender(r.from))||(r.dm?t('Slack DM'):mail||!r.subject?t('Unknown sender'):''),what=r.subject||(mail?t('(no subject)'):''),at=checkClock(r.at);
 const body=html`<span class="mc-top"><span class="mc-who">${r.kind?html`<span class="mc-src"><span class="icon">${markIco(sourceMark(r.kind,r.account,r.app))}</span></span>`:''}${who?html`<b translate="no">${who}</b>`:''}${r.n>1?html`<span class="mc-n" title="${t(['{} message','{} messages'],r.n)}"> (${r.n})</span>`:''}${who||r.n>1?' ':''}<span class="mc-what" translate="no">${what}</span></span>${at?html`<time class="mc-at">${at}</time>`:''}</span>${mailCheckWhy(r)}`;
 return html`<li>${r.event!=null?html`<button type="button" class="mc-row" data-mc-event="${r.ids||r.event}">${body}</button>`:body}</li>`}
// The first MC_SHOWN rows, the rest behind "Show N more": every thread the check read can be seen
const MC_SHOWN=10;let mailCheckAll=false;
function mailCheckLess(){mailCheckAll=false}
function mailCheckPanel(){const m=state?.mail_check,rows=m?.read&&m.threads||[],hidden=mailCheckAll||rows.length<=MC_SHOWN+1?0:rows.length-MC_SHOWN;
 return html`<div class="mail-check"><p class="mc-line"><span>${m?.read?mailCheckLine(m):t('no new to-dos')}</span>${checkBusy()?'':checkButton()}</p>${rows.length?html`<ul class="mc-list">${(hidden?rows.slice(0,MC_SHOWN):rows).map(mailCheckRow)}${hidden?html`<li class="mc-more"><button type="button" class="mc-all" data-mc-all>${t('Show {} more',hidden)}</button></li>`:m.more?html`<li class="mc-more">${t(['And {} more thread','And {} more threads'],m.more)}</li>`:''}</ul>`:''}</div>`}
document.addEventListener('click',e=>{const row=e.target.closest('#head-panel [data-mc-event]');if(!row)return;
 // the subject while it loads; the viewer then titles it by the message itself (an email's subject, a chat's name)
 openEvent(row.dataset.mcEvent,row.querySelector('.mc-what')?.textContent.trim()||'')});
document.addEventListener('click',e=>{const b=e.target.closest('#head-panel [data-mc-all]');if(!b)return;mailCheckAll=true;checkSlot();
 // focus moves to the first row it showed
 document.querySelectorAll('#head-panel .mc-list > li')[MC_SHOWN]?.querySelector('button')?.focus()});
