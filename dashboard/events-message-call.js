// A lazy part (dashboard_parts.LAZY 'msgcall'; not in 'msgview', which is at its budget): a WhatsApp call in its chat's
// thread (machine/store/views.py call_view), loaded with 'msgview' where a chat's conversation shows (emailOpen, the
// reply window's). A bubble as WhatsApp has it: a phone in a circle, orange when missed, then "Voice call · 19 sec",
// "Missed voice call" or "Voice call · No answer", and its time. No call button: the Machine doesn't place calls.
function callChip({media:m,outcome:o,secs:s}){const v=m==='video',x=o==='missed';return html`<span class="convo-call"><i class="convo-call-ico via-phone${x?' convo-call-missed':''}" aria-hidden="true"></i>${x?t(v?'Missed video call':'Missed voice call'):[t(v?'Video call':'Voice call'),o==='no_answer'?t('No answer'):s?s<60?t('{} sec',s):t('{} min',Math.round(s/60)):''].filter(Boolean).join(' · ')}</span>`}
