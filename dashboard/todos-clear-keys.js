// A lazy part (dashboard_parts.LAZY 'clearkeys', with todos-clear-keys.css), loaded with Go through's dialog (the
// peer of 'clearlive', shell-core.js lazyPeer): what makes the run work from the keyboard alone, and Not needed.
// Not needed (N) is the card's own: a reject decision through saveDecision, its toast with Undo (Z) over the dialog,
// without the optional why, as the sidebar row's menu does. On a phone Snooze and Not needed sit behind ⋯ (crMore), so
// the row stays one line. Back (←) goes to the one before that can still be gone through (skipped, or back after an
// Undo). After each step focus lands on the next one's main button (crFocus), or on the button that opened a picker
// once it closes (k: Snooze; ⋯ when that one is folded away), never on the page behind.
const crArrow=l=>html`<svg viewBox="0 0 8 8"${l?html` class="cr-l"`:''}><path d="M0 4h7M4 1l3 3-3 3"/></svg>`;
const crOpts=(s,b,redo)=>html`<span class="cr-opts">${b('snooze',t('Snooze'),'S')}${b('no',t(s.status==='pending'&&s.labels?.reject||'Not needed'),'N')}</span>${redo?'':b('skip',t('Skip'),crArrow())}<button type="button" class="cr-more" data-cr="more" aria-label="${t('More')}" aria-expanded="false">⋯</button>`;
const crPrev=()=>{let i=Math.min(cr.at,cr.ids.length);while(--i>=0&&!crKind(crOf(cr.ids[i]))&&!crRedo(cr.ids[i]));return i};
const crBack=b=>crPrev()<0?'':b('back',t('Back'),crArrow(1),0,html` class="cr-back"`);
function crFocus(k){const d=$('#clear-run'),q=s=>[...d.querySelectorAll(s)].find(b=>b.offsetParent);d.classList.add('cr-k');
 (k&&(q(`[data-cr="${k}"]`)||q('.cr-more'))||q('.cr-acts .primary')||d).focus()}
// Closed (Esc, ×, the end's button): focus on Go through, or the first to-do as j and k pick it (it stays through
// redraws), not the page behind. Tried again for a moment while the list redraws.
const crShut=(n=9)=>setTimeout(()=>{const f=document.activeElement;if($('#clear-run').open||f?.getClientRects().length&&f!==document.body)return;
 const x=[...document.querySelectorAll('[data-clear-run],#suggestions article[id]')].find(x=>x.getClientRects().length);x?.matches('article')?kbPick(x):x?.focus();if(n&&document.activeElement!==x)crShut(n-1)},99);
function crMore(w){const d=$('#clear-run');if(w==='back'){const i=crPrev();if(i>=0){cr.left=cr.left.filter(x=>x!==cr.ids[i]);cr.at=i;crDraw()}return}
 const m=d.querySelector('.cr-more'),on=m.ariaExpanded!=='true';m.ariaExpanded=on;m.parentNode.classList.toggle('open',on);if(on)d.querySelector('.cr-opts button').focus()}
