// A lazy part (dashboard_parts.LAZY 'snoozekeys', with todos-snooze-keys.css), loaded with the Snooze and Send later
// picker (the peer of 'snooze', shell-core.js lazyPeer): the picker from the keyboard, wherever it opens (a to-do,
// Go through, the Inbox, Send later).
// Focus on the first time when it opens (snoozeKeyed), ↑ and ↓ (or Tab) move, Enter picks, 1 to 9 pick at once (their
// keys show on a computer), Esc closes it, back to the button that opened it. In the month: the arrows move a day or a
// week, Enter on a day or the time saves.
const snoozeKeys=()=>[...$('#snooze-quick').querySelectorAll('button')];
$('#snooze-dialog').addEventListener('keydown',e=>{const k=e.key,x=e.target,q=snoozeKeys(),i=q.indexOf(x);if(e.ctrlKey||e.metaKey||e.altKey||e.isComposing)return;
 if(!$('#snooze-quick').hidden){const n=/^[1-9]$/.test(k)&&q[k-1],m={ArrowDown:1,ArrowUp:-1}[k];if(n||m){e.preventDefault();n?n.click():q[((i<0?(m>0?-1:0):i)+m+q.length)%q.length].focus()}return}
 if(k==='Enter'&&(x.dataset.day||x.id==='snooze-time')){e.preventDefault();if(x.dataset.day)snoozeDay=x.dataset.day;saveSnooze();return}
 const d=[...$('#snooze-days').querySelectorAll('button')],j=d.indexOf(x)+{ArrowLeft:-1,ArrowRight:1,ArrowUp:-7,ArrowDown:7}[k];
 if(x.dataset.day&&d[j]&&!d[j].disabled){e.preventDefault();snoozeDay=d[j].dataset.day;renderMonth();$(`#snooze-days [data-day="${snoozeDay}"]`).focus()}});
function snoozeKeyed(custom){const q=snoozeKeys();q.forEach((b,i)=>b.dataset.snoozeKey=i<9?i+1:'');$('#snooze-dialog').showModal();(custom?$('#snooze-days [aria-pressed="true"]'):q[0])?.focus()}
