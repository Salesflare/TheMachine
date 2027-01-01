// A lazy part (dashboard_parts.LAZY 'invite'), loaded with 'calendar' and 'caledit' (lazyPeer): the Invite field, one for the Calendar page's
// own form and for a to-do's event (todos-cal-edit.js). Nobody hears anything from here: what the form's button sends, it says itself.
const calEmail=v=>/^[^@\s<>(),;:"[\]]{1,64}@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+$/.test(v);
// Suggestions under a field, as you type (a moment after the last key): arrows and Enter pick one, Escape closes them
function calSuggest(input,list,ask,render,pick,foot=()=>''){let timer=0,seq=0,items=[],at=-1;
 const show=()=>{setHTML(list,html`${items.map((it,i)=>html`<li><button type="button" role="option" tabindex="-1" id="${list.id}-${i}" aria-selected="${i===at}" data-i="${i}">${render(it)}</button></li>`)}${foot(items)}`);
  list.hidden=!items.length;input.setAttribute('aria-expanded',String(!!items.length));if(at>=0)input.setAttribute('aria-activedescendant',list.id+'-'+at);else input.removeAttribute('aria-activedescendant')};
 const close=()=>{clearTimeout(timer);seq++;items=[];at=-1;show()};
 input.addEventListener('input',()=>{clearTimeout(timer);const q=input.value.trim(),n=++seq;if(q.length<2){items=[];at=-1;show();return}
  timer=setTimeout(async()=>{let found=[];try{found=await ask(q)}catch{}if(n===seq){items=found;at=-1;show()}},300)});
 input.addEventListener('keydown',e=>{if(e.key==='Escape'&&items.length){e.preventDefault();close();return}if(!items.length)return;
  if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();at=e.key==='ArrowDown'?Math.min(at+1,items.length-1):Math.max(at-1,-1);show()}
  else if(e.key==='Enter'&&at>=0){e.preventDefault();e.stopImmediatePropagation();pick(items[at]);close()}});
 input.addEventListener('blur',()=>setTimeout(()=>{if(document.activeElement!==input)close()},200));
 list.addEventListener('pointerdown',e=>e.preventDefault());
 list.addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(!b)return;pick(items[Number(b.dataset.i)]);close();input.focus()});
 return {close}}
// guests: [{email,name}], changed in place, and after each change shown() runs, which calls draw(). bad(text): why something isn't added.
// label: a guest as its chip says it
function inviteField(box,id,guests,shown,bad,label=g=>g.name||g.email){
 setHTML(box,html`<label>${t('Invite')}<input id="${id}" inputmode="email" autocapitalize="off" spellcheck="false" maxlength="254" autocomplete="off" placeholder="${t('Name or email')}" role="combobox" aria-autocomplete="list" aria-controls="${id}-sug" aria-expanded="false" enterkeyhint="done"></label><ul class="cal-sug" id="${id}-sug" role="listbox" aria-label="${t('People')}" hidden></ul><div class="cal-chips" role="list" aria-label="${t('Invited')}"></div>`);
 const input=document.getElementById(id),chips=box.lastElementChild,draw=()=>setHTML(chips,html`${guests.map(g=>html`<span class="cal-guest" role="listitem" title="${g.email}"><span>${label(g)}</span><button type="button" data-guest="${g.email}" aria-label="${t('Don’t invite {}',g.name||g.email)}">×</button></span>`)}`);
 const add=g=>{const email=String(g.email||'').trim().toLowerCase();if(!calEmail(email))return false;
  if(!guests.some(x=>x.email===email))guests.push({email,name:g.name||''});input.value='';shown();return true};
 const list=calSuggest(input,document.getElementById(id+'-sug'),
  async q=>{const typed=q.toLowerCase(),r=((await request('api/invitees?q='+encodeURIComponent(q))).people||[]).filter(p=>!guests.some(g=>g.email===p.email));
   return calEmail(typed)&&!r.some(p=>p.email===typed)&&!guests.some(g=>g.email===typed)?[{email:typed,name:''},...r]:r},
  p=>p.name?html`<span>${p.name}</span><small>${p.email}</small>`:html`<span>${p.email}</span>`,add);
 input.addEventListener('input',()=>bad(''));
 input.addEventListener('keydown',e=>{const v=input.value.trim();
  if((e.key==='Enter'||e.key===','||e.key===';')&&v){e.preventDefault();if(add({email:v}))list.close();else bad(t('That isn’t an email address.'))}
  else if(e.key==='Backspace'&&!input.value&&guests.length){guests.pop();shown()}});
 input.addEventListener('paste',e=>{const words=(e.clipboardData?.getData('text')||'').split(/[\s,;<>]+/).filter(calEmail);if(words.length>1){e.preventDefault();for(const w of words)add({email:w})}});
 chips.addEventListener('click',e=>{const b=e.target.closest('[data-guest]');if(!b)return;const i=guests.findIndex(g=>g.email===b.dataset.guest);if(i>=0)guests.splice(i,1);shown();(chips.querySelector('[data-guest]')||input).focus()});
 return {input,add,draw,clear:()=>{input.value='';list.close()}}}
