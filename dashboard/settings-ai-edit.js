// A lazy part (dashboard_parts.LAZY 'aiedit'): a connected AI's Change panel, which settings-ai.js aiConnection asks for
// when Change opens: access, area and Extend, Activity, Turn off now and Remove (their changes and clicks are
// settings-ai.js's), what Messages does, and the Events switches, one per MCP event (machine/ai_events.py,
// docs/ai-connections.md, Events). Each event is off until the owner turns it on; turning one off ends the AI's watch on
// it at once (ai_access.change). Upload coding chats shows only on the coding chat uploader's own connection, with a coding chat reader on (docs/agents.md).
const AI_EXPIRY=[['1d','1 day'],['7d','7 days'],['30d','30 days'],['1y','1 year']];
const AI_EVENTS=[['todo.created','New to-dos'],['meeting.briefing_ready','Meeting briefings'],['promise.due','Promises due']];
const aiOptions=(list,now)=>list.map(([v,l])=>`<option value="${v}"${v===now?' selected':''}>${esc(t(l))}</option>`).join('');
const aiSwitch=(key,label,on)=>`<label class="ai-ev">${esc(t(label))}<button type="button" class="lookup-switch" role="switch" aria-checked="${!!on}" data-ai-event="${key}"></button></label>`;
const aiEditPanel=(c,both,open)=>`<span class="ai-controls"><select data-ai-level aria-label="Access">${aiOptions(AI_LEVELS,c.level)}</select>${both?`<select data-ai-area aria-label="What it can see">${aiOptions(AI_AREAS,c.area)}</select>`:''}<select data-ai-expiry aria-label="For how long">${aiOptions([['','Extend…'],...AI_EXPIRY])}</select></span>
<span class="ai-controls"><button type="button" class="ghost" data-ai-activity aria-expanded="${open}">Activity</button>${c.level!=='off'?'<button type="button" class="ghost" data-ai-off>Turn off now</button>':''}<button type="button" class="ghost" data-ai-remove>Remove</button></span>
<small class="ai-msg-note"><strong>Messages</strong> Reads email, chats and meeting notes.<br>${esc(aiView.send_notice)}</small>
${aiSwitch('send_when_asked','Send when I say so',c.send_when_asked)}
${c.upload_only&&aiView.coding?aiSwitch('coding_upload','Upload coding chats',c.coding_upload):''}
<span class="ai-evs"><span class="ai-ev-label">Events</span>${AI_EVENTS.map(([k,l])=>aiSwitch(k,l,c.events?.includes(k))).join('')}</span>
<small class="ai-msg-note">Events share a title and a short why.</small>`;
$('#ai-list').addEventListener('click',e=>{const sw=e.target.closest('[data-ai-event]'),row=sw?.closest('[data-ai]');if(!row)return;
 const on=sw.ariaChecked=sw.ariaChecked!=='true',k=sw.dataset.aiEvent;aiDo('ai_change',{id:row.dataset.ai,...k.includes('.')?{events:[...row.querySelectorAll('.ai-evs [aria-checked=true]')].map(x=>x.dataset.aiEvent)}:{[k]:on}},'Saved')});
