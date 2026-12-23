// From work you left (machine/learning/kept_lessons.py, keep_own_lessons): the owner's own lessons that wait after leaving a Work Fleet,
// on top of What I've learned. Nothing is kept unless they press Keep these; each has Remove; unkept ones go on the
// day shown. No lessons waiting (state.kept_lessons is not there): nothing is drawn. A kept one says so on its row.
// A part of its own (the Learning part is at its size budget): keptDraw() puts both into Learning's list after each
// of its draws (the observer), so it only runs once Learning drew something.
function keptSection(){const k=state?.kept_lessons,items=k?.items||[];if(!items.length)return '';
 return html`<section class="learn-group" data-group="kept" aria-labelledby="learn-kept"><div class="learn-head"><h3 id="learn-kept">From work you left <span class="count">${items.length}</span></h3><p>${t('About how you work. Their source is removed. Gone on {} unless you keep them.',learnDay(new Date(k.until)))}</p></div><div class="list">${
  items.map(i=>html`<div class="fact-row"><span class="grow">${i.text}</span><span class="learn-acts"><button type="button" class="quiet" data-kept-remove="${i.id}">Remove</button></span></div>`)
  }<div><span class="learn-acts"><button type="button" class="quiet" data-kept-remove>Remove all</button><button type="button" class="primary" data-kept-keep>Keep these</button></span></div></div></section>`}
function keptDraw(){const box=$('#facts');if(!box.firstElementChild)return;
 const had=box.querySelector('[data-group="kept"]'),h=keptSection(),key=JSON.stringify(state.kept_lessons||0);
 if(!h)had?.remove();else if(had?.dataset.key!==key){const d=document.createElement('div');setHTML(d,h);const s=d.firstElementChild;s.dataset.key=key;
  if(had)had.replaceWith(s);else box.firstElementChild.after(s);  // under Import from another AI, Learning's first row
  box.querySelector(':scope>.muted:not(.learn-note)')?.remove()}  // "Nothing yet." beside lessons that wait
 for(const f of state.facts||[]){const m=/^left:(\d.*)/.exec(f.source||''),row=m&&box.querySelector(`#learned-${f.id} .grow`);
  if(row&&!row.querySelector('[data-left]')){const d=document.createElement('div');setHTML(d,html`<small class="fact-meta" data-left>${t('Kept at leaving, {}. Source removed.',factUntil(m[1]))}</small>`);row.append(d.firstElementChild)}}}
new MutationObserver(keptDraw).observe($('#facts'),{childList:true});keptDraw();
$('#facts').addEventListener('click',async e=>{const b=e.target.closest('[data-kept-remove],[data-kept-keep]');if(!b)return;const ids=(state.kept_lessons?.items||[]).map(i=>i.id),keeping=b.matches('[data-kept-keep]');
 for(const x of document.querySelectorAll('#facts [data-kept-remove],#facts [data-kept-keep]'))x.disabled=true;
 try{const r=await sharePost('kept_lessons_decide',keeping?{keep:ids}:{remove:b.dataset.keptRemove?[Number(b.dataset.keptRemove)]:ids});
  state.kept_lessons=r.kept_lessons;toast(keeping?'Kept.':'Removed.');keptDraw();refresh()}
 catch(err){errCaught(err);toast(err.message,true);for(const x of document.querySelectorAll('#facts [data-kept-remove],#facts [data-kept-keep]'))x.disabled=false}});
