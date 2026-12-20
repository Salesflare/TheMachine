// A lazy part (dashboard_parts.LAZY 'trynext'), asked for by setupRender on a day with a suggestion.
// Try next (state.try_next, machine/app/try_next.py): one feature to try, one quiet row under the setup to-do at the top
// of To-dos, at most one every few days: its icon, one line with its reason, Try it, Not for me (a text link, never
// again) and × (Later). Try it does the step itself: a palette command (run) or a page of the help or a store (https). Drawn by setupRender (setup-card.js). Settings, General, Suggestions to try turns it
// off (try_setting). Not in a frame or the site's demo. Once drawn it reports seen: status only reads, so the count of
// shown suggestions comes from the page that showed one.
const TRY_ICON={...SETUP_ICON,
 ai:'<path d="M10 2.5l1.6 4.4 4.4 1.6-4.4 1.6L10 14.5l-1.6-4.4L4 8.5l4.4-1.6z"/><path d="M16 14.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
 watch:'<rect x="3" y="6" width="12" height="12" rx="3"/><path d="M6 6l.8-3.5h4.4L12 6M6 18l.8 3.5h4.4L12 18M9 9.5V12l1.8 1.2"/>',
 chat:'<path d="M2 4.5h16v10H8l-4 3.5v-3.5H2z"/>'};
let tryWired=false,trySeen='';
function tryRender(){const el=$('#try-next');if(!el)return;const s=state?.try_next;
 if(!tryWired){tryWired=true;el.addEventListener('click',tryClick)}
 // while the setup to-do is open it waits, until setup_until (a week after the first look; try_next.py SETUP_DAYS)
 const wait=!!s&&!$('#setup-card')?.hidden&&Date.now()<Date.parse(s.setup_until||0);
 // one offer line at the top of To-dos at a time: Repeat?, a routine offer (a cleanup, What changed?) or a usage reset go first
 const other=state.recurring_offer||state.routine_offer||state.reset_nudge;
 // one only offered on a computer (the desktop app, the Chrome extension) waits for a computer
 const show=!!s&&!wait&&!other&&!DEV.framed&&!state.setup_card?.demo&&!settingUp()&&!(s.computer&&(onPhone()||DEV.phoneApp));
 const h=show?String(html`<ul class="setup-rows"><li class="setup-row try-row" data-try="${s.id}"><svg class="setup-ic" viewBox="0 0 24 24" aria-hidden="true">${raw(TRY_ICON[s.icon]||TRY_ICON.hint)}</svg><span class="setup-label"><span>${s.title}${s.text?html`<small class="try-text">${s.text}</small>`:''}</span></span><button type="button" class="setup-go" data-try-go>${t('Try it')}</button><button type="button" class="try-no" data-try-no>${t('Not for me')}</button><button type="button" class="setup-x" data-try-later aria-label="${t('Later')}" title="${t('Later')}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button></li></ul>`):'';
 if(el.dataset.html!==h){setHTML(el,raw(h));el.dataset.html=h}el.hidden=!show;
 if(show&&trySeen!==s.id){trySeen=s.id;connectPost('try_answer',{id:s.id,answer:'seen'}).catch(()=>{trySeen=''})}
 self.trySettings?.()}
async function tryAnswer(answer){const s=state.try_next;if(!s)return;state.try_next=null;tryRender();
 try{const r=await connectPost('try_answer',{id:s.id,answer});state.try_next=r.try_next;state.try_next_on=r.try_next_on;tryRender()}catch(e){errCaught(e)}return s}
async function tryClick(e){const b=e.target.closest('button');if(!b)return;
 if(b.matches('[data-try-no]')){await tryAnswer('never');toast(t('Got it. Not again.'));return}
 if(b.matches('[data-try-later]')){await tryAnswer('later');return}
 if(!b.matches('[data-try-go]'))return;const s=state.try_next;if(!s)return;
 if(s.run){const ctx=kbCtx(),act=actsFor(ctx).find(x=>x.id===s.run);if(act)actRun(act,ctx);if(s.focus)tryLand(s.focus)}
 else if(/^https:\/\//.test(s.href||''))window.open(s.href,'_blank','noopener');
 tryAnswer('tried')}
// Try it's page draws its rows when it loads (Settings, Apps asks for them): the row that offers the feature, once it
// shows, scrolled to and lit for a moment
function tryLand(sel,n=0){const el=[...document.querySelectorAll(sel)].find(x=>x.getClientRects().length);
 if(!el){if(n<40)setTimeout(()=>tryLand(sel,n+1),150);return}
 el.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
 el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),2400)}
