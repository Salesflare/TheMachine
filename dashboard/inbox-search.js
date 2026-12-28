let ibSearch,ibSeq=0,ibDebounce,ibLooking,ibAbort;
self.ibSearching=()=>!!ibSearch;
self.ibSearchRow=id=>ibSearch?.rows.get(id);
self.ibChatHit=id=>{const r=self.ibSearchRow(id);return !$('#conversations').hidden&&r?.channel!=='email'&&r?.match?.event};
const ibSearchField=()=>$('#ib-search input');
const ibSearchList=()=>$(IB_IN.list);
const ibSearchScroll=()=>[ibSearchList().scrollTop,scrollY];
const ibSearchRestore=([top,y])=>{ibSearchList().scrollTop=top;scrollTo(0,y)};
const ibSearchWords=s=>String(s||'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().match(/[\p{L}\p{N}]+/gu)||[];

function ibSearchToggle(){const list=ibSearchList(),v=$('#conversations');
 if(ibSearch){
  const {place,key}=ibSearch;ibSearch=null;ibCancelSearch();$('#ib-search').remove();v.classList.remove('ib-searching');
  list.dataset.key='';inboxView();if(key===ibKey())ibSearchRestore(place);$('.ib-search-toggle').focus({preventScroll:true});return
 }
 ibSearch={place:ibSearchScroll(),key:ibKey(),filter:ibKey(),rows:new Map()};
 v.classList.add('ib-searching');$('.ib-search-toggle').setAttribute('aria-expanded','true');
 const form=make('div',{id:'ib-search'});
 setHTML(form,html`<input type="text" enterkeyhint="search" autocomplete="off" aria-label="${t('Search conversations')}" placeholder="${t('Search conversations')}"><button type="button" aria-label="${t('Close search')}">×</button>`);
 list.before(form);ibSearchField().addEventListener('input',ibQueueSearch);form.lastChild.onclick=ibSearchToggle;
 ibSearchField().addEventListener('keydown',e=>{if(e.isComposing)return;
  if(e.key==='Escape'){e.preventDefault();e.stopPropagation();
   if(!e.target.value)ibSearchToggle();else{e.target.value='';ibQueueSearch()}}
  if(e.key==='ArrowDown'){const row=list.querySelector(IB_IN.row);if(row){e.preventDefault();e.stopPropagation();row.focus()}}});
 ibSearchDraw(pagers.get(ibKey())?.items||[],[]);ibSearchRestore(ibSearch.place);ibSearchField().focus({preventScroll:true});
}

function ibCancelSearch(){clearTimeout(ibDebounce);clearTimeout(ibLooking);ibAbort?.abort();return ++ibSeq}
self.ibSearchFilter=()=>{if(ibSearch.filter!==ibKey()){ibSearch.filter=ibKey();ibSearchDraw([],[]);ibQueueSearch()}};

function ibSearchDraw(names,messages,notice=html``,off=false){
 const list=ibSearchList(),a=document.activeElement,focused=+a.dataset.ibEvent,grouped=names.length&&messages.length;
 ibSearch.rows=new Map([...names,...messages].map(r=>[r.id,r]));
 const group=(title,rows)=>rows.length?html`${grouped?html`<h3 class="ib-search-heading">${t(title)}</h3>`:''}${rows.map(ibRow)}`:'';
 setHTML(list,html`${group('Conversations',names)}${group('Messages',messages)}${notice}${off&&!netShown()?html`<p class="ib-search-note">${t('Offline.')}</p>`:''}`);
 for(const r of messages){
  const row=list.querySelector(`[data-ib-event="${r.id}"]`),m=r.match;
  if(!m)continue;row.dataset.ibHit=m.event;
  const parts=m.parts.map((p,i)=>i%2?html`<strong>${p}</strong>`:p),line=html`${parts}`;
  const [before,after]=m.mine?t('You: {}','\0').split('\0'):m.by&&m.by!==r.who?t('{}: {}',sender(m.by),'\0').split('\0'):['',''];
  setHTML(row.querySelector('.ib-what'),html`${before}${line}${after}`);
  row.querySelector('time').textContent=ibAt(m.at);
 }
 if(focused)list.querySelector(`[data-ib-event="${focused}"]`)?.focus({preventScroll:true});
}

function ibQueueSearch(){
 const seq=ibCancelSearch(),query=ibSearchField().value.trim(),list=ibSearchList();
 list.querySelector('[data-ib-looking]')?.remove();
 if(!query){ibSearchDraw(pagers.get(ibKey())?.items||[],[]);return}
 ibDebounce=setTimeout(()=>ibRunSearch(seq,query),200);
 ibLooking=setTimeout(()=>{if(seq===ibSeq){list.querySelector('[data-ib-looking]')?.remove();
  list.prepend(make('p',{class:'ib-search-note','data-ib-looking':'',role:'status'},t('Looking…')))}},400);
}

async function ibRunSearch(seq,query){
 const options={q:query,channel:ib.channel,area:ibArea(),turn:PAL_PAGE+'i.'+seq},words=ibSearchWords(query);
 let answer,off=false,failed=false;ibAbort=new AbortController();
 try{if(navigator.onLine===false)throw offline();
  answer=await request('api/inbox?'+new URLSearchParams(options),{signal:ibAbort.signal,restartWait:false});
 }catch(e){if(seq!==ibSeq)return;if(!e.offline)failed=true;
  else{off=true;const seen=new Map();
   for(const [key,p] of pagers){if(!key.startsWith('inbox:')||!key.endsWith(':'+options.area))continue;
    for(const r of p.items){const parts=ibSearchWords(r.who+(r.channel==='email'?' '+r.what:''));
     if((!options.channel||r.channel===options.channel)&&words.length&&words.every(w=>parts.some(p=>p.startsWith(w))))seen.set(r.thread||r.id,r)}}
   answer={names:[...seen.values()],messages:[]};
  }
 }
 if(seq!==ibSeq)return;clearTimeout(ibLooking);
 const {names=[],messages=[],elsewhere}=answer||{};
 ibSearchDraw(names,messages,names.length||messages.length?html``
  :failed?html`<p class="ib-search-note"><button class="quiet" data-ib-again>${t('Couldn’t load. Try again')}</button></p>`:html`<p class="ib-search-note" role="status">${t(elsewhere?'Matches outside these filters.':'Nothing matches.')}
  ${elsewhere?html`<a href="#" data-ib-everywhere>${t('Search everywhere')}</a>`:''}</p>`,off);
 ibSearchList().querySelector('[data-ib-again]')?.addEventListener('click',ibQueueSearch);
 ibSearchList().querySelector('[data-ib-everywhere]')?.addEventListener('click',e=>{
  e.preventDefault();scopeSet('all');ib.channel='';ibBar();self.ibSearchFilter();ibSearchField().focus()
 });
}

self.ibSearchChanged=(id,result)=>{const row=ibSearch?.rows.get(id);if(!row)return;
 delete row.snoozed_at;delete row.unread;row.conversation_state=result.status;row.snoozed_until=result.until||row.snoozed_until;
 const item=ibSearchList().querySelector(`[data-ib-event="${id}"]`).closest(IB_IN.item);
 item.classList.remove('ib-new');item.querySelectorAll('.ib-event,.ib-actions').forEach(el=>el.remove());item.append(htmlNodes(ibRowActions(row)));
};
