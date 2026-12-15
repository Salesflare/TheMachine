// A lazy part (dashboard_parts.LAZY 'keys', with its styles), loaded with Go through's dialog
// (openClearRun loads it with 'clearlive'): what makes the run work from the keyboard alone, and Not needed. Not needed
// (N) is the card's own: a reject decision through saveDecision, its toast with Undo (Z) over the dialog, without the
// optional why, as the sidebar row's menu does. On a phone Snooze and Not needed sit behind ⋯, the app's menu (a
// fact-menu, as the Inbox's and a person's), so the row stays one line. Back (←) goes to the one before that can still
// be gone through (skipped, or back after an Undo). After each step focus lands on the next one's main button
// (crFocus), or on the button that opened a picker once it closes (k: Snooze; ⋯ when that one is folded away), never on
// the page behind.
// Its styles and the send dialog's and Snooze's (todos-send-keys.js, todos-snooze-keys.js), for the whole part
document.head.append(Object.assign(document.createElement('style'),{textContent:`
.cr-opts{display:contents}
.cr-opts>button{display:inline-flex;align-items:center;justify-content:center;min-height:43px}
@media (hover:none){.cr-opts>button:hover{background:var(--surface-2)}}
.cr-acts>.cr-more{display:none}
.cr-top .cr-back{display:inline-flex;align-items:center;gap:6px;min-height:0;margin:0 8px 0 -8px;padding:4px 8px;border:0;background:none;font:var(--fw-medium) var(--fs-sm)/1.4 var(--sans);color:var(--faint)}
.cr-back+.cr-pos{margin-right:auto}
.cr-l{transform:scaleX(-1)}
.cr-k #toast [data-undo]::after{content:"Z";display:none;margin-left:8px;padding:0 5px;border:1px solid currentColor;border-radius:5px;font:500 12px/17px var(--sans);opacity:.6}
@media (hover:hover) and (pointer:fine){.cr-k #toast [data-undo]::after{display:inline-block}}
@media (max-width:560px){
  .cr-opts{display:none}
  .cr-acts>.cr-more{display:flex;flex:0 0 48px}
  .cr-more>summary{flex:1;width:auto;height:auto;min-height:43px;box-sizing:border-box;border:1px solid var(--border-strong);border-radius:var(--r-sm);background:var(--surface-2);color:var(--text)}
  .cr-more>summary svg{width:19px;height:19px}
  .cr-more>.fact-menu-list{top:auto;bottom:calc(100% + 6px);min-width:180px}
}
#send-confirm[data-send-key]::after{content:attr(data-send-key);display:none;height:19px;box-sizing:border-box;margin-left:8px;padding:0 5px;border:1px solid currentColor;border-radius:5px;font:500 12px/17px var(--sans);opacity:.6;white-space:nowrap}
@media (hover:hover) and (pointer:fine){#send-confirm[data-send-key]::after{display:inline-block}}
#snooze-quick [data-snooze-key]{display:flex;align-items:center}
#snooze-quick [data-snooze-key]:focus-visible{outline:2px solid var(--mint);outline-offset:-2px}
#snooze-quick [data-snooze-key]::after{content:attr(data-snooze-key);display:none;margin-left:auto;padding:0 5px;border:1px solid currentColor;border-radius:5px;font:500 12px/17px var(--sans);opacity:.6;min-width:19px;box-sizing:border-box;text-align:center}
@media (hover:hover) and (pointer:fine){#snooze-quick [data-snooze-key]::after{display:block}}
`}));
const crArrow=l=>html`<svg viewBox="0 0 8 8"${l?html` class="cr-l"`:''}><path d="M0 4h7M4 1l3 3-3 3"/></svg>`;
const crOpts=(s,b,redo)=>{const no=t(s.status==='pending'&&s.labels?.reject||'Not needed'),i=(c,l)=>html`<button type="button" role="menuitem" data-cr="${c}">${l}</button>`;
 return html`<span class="cr-opts">${b('snooze',t('Snooze'),'S')}${b('no',no,'N')}</span>${redo?'':b('skip',t('Skip'),crArrow())}<details class="fact-menu cr-more"><summary aria-label="${t('More')}" aria-haspopup="menu">${DOTS}</summary><div class="fact-menu-list" role="menu">${i('snooze',t('Snooze'))}${i('no',no)}</div></details>`};
const crPrev=()=>{let i=Math.min(cr.at,cr.ids.length);while(--i>=0&&!crKind(crOf(cr.ids[i]))&&!crRedo(cr.ids[i]));return i};
const crBack=b=>crPrev()<0?'':b('back',t('Back'),crArrow(1),0,html` class="cr-back"`);
function crFocus(k){const d=$('#clear-run'),q=s=>[...d.querySelectorAll(s)].find(b=>b.checkVisibility());d.classList.add('cr-k');
 (k&&(q(`[data-cr="${k}"]`)||q('.cr-more>summary'))||q('.cr-acts .primary')||d).focus()}
// Closed (Esc, ×, the end's button): focus on Go through, or the first to-do as j and k pick it, not the page behind;
// again for a moment when a redraw takes it away (the list comes in, the one just done goes)
const crShut=(n=15)=>setTimeout(()=>{const f=document.activeElement;if(!$('#clear-run').open&&(!f?.getClientRects().length||f===document.body)){
 const x=[...document.querySelectorAll('[data-clear-run],#suggestions article[id]')].find(x=>x.getClientRects().length);x?.matches('article')?kbPick(x):x?.focus()}if(n)crShut(n-1)},99);
function crGoBack(){const i=crPrev();if(i>=0){cr.left=cr.left.filter(x=>x!==cr.ids[i]);cr.at=i;crDraw()}}
// A click anywhere in the run closes ⋯'s menu (a pick from it too), but on ⋯ itself
function crClick(e){const b=e.target.closest('[data-cr]'),o=$('#clear-run .cr-more[open]');if(o&&(b||!o.contains(e.target)))o.open=false;if(!b)return;
 if(b.dataset.cr==='close'){$('#clear-run').close();crShut();return}crAct(b.dataset.cr)}
// ⋯'s menu as the Inbox's: open, focus on its first item; ↑ ↓ (also on ⋯, which opens it), Home and End move, Esc
// closes it back to ⋯
document.addEventListener('toggle',e=>{const m=e.target;if(m.matches?.('.cr-more')&&m.open)m.querySelector('[role=menuitem]').focus()},true);
// While asking: Ctrl+Enter (⌘Enter) sends the changes and Esc goes back to the to-do, never out of the run
function crKey(e){if(!cr||e.altKey||e.isComposing||$('dialog[open]:not(#clear-run)'))return;
 const k=e.key,m=e.target.closest?.('.cr-more');
 if(m){const l=[...m.querySelectorAll('[role=menuitem]')],j=l.indexOf(e.target),to={ArrowDown:j+1,ArrowUp:j<0?-1:j-1,Home:0,End:-1}[k];
  if(k==='Escape'&&m.open){e.preventDefault();m.open=false;m.firstChild.focus();return}
  if(to!=null){e.preventDefault();if(m.open)l.at(to%l.length).focus();else m.open=true;return}if(m.open||k==='Enter')return}
 if(cr.asking){if(k==='Escape'){e.preventDefault();crAct('ask-back')}else if(e.target==crBox()&&k==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();crAct('ask-save')}return}
 if(e.ctrlKey||e.metaKey)return;
 if(e.target.closest?.('button,a')&&k==='Enter'||e.target.closest?.('textarea,input,select,[contenteditable]'))return;
 const what={Enter:'go',s:'snooze',d:'done',c:'ask',n:'no',z:'undo',ArrowRight:'skip',ArrowLeft:'back'}[k.length>1?k:k.toLowerCase()];
 if(what==='undo'){const u=$('#toast.show [data-undo],#toast.show [data-unsnooze]');if(u){e.preventDefault();u.click()}return}
 if(!crNow()){if(what==='go'){e.preventDefault();$('#clear-run').close()}else if(what==='back'){e.preventDefault();crGoBack()}return}
 if(what){e.preventDefault();crAct(what)}}
