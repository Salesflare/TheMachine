// The Graph's search also takes a description ("lawyers in London I haven't spoken to since summer"). A name that is
// found stays a search, no model asked. Else a row over what was found offers to filter by it: a press or Enter has a
// small model turn it into the list's own filters (graph_describe), shown as the usual chips. What no filter covers is
// said in one line under them. Without a model, on the Team lists or when the call fails, the field is the search it was.
let describeWant='',describeBusy='',describeMiss=null,describeNote=null;
const DESCRIBE_BY={people:'Filter people by “{}”',orgs:'Filter organizations by “{}”',projects:'Filter projects by “{}”'};
const describeFold=s=>String(s||'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase();
// Something found by its name or address: every word typed is in it
const describeNamed=(q,items)=>{const words=describeFold(q).split(/\s+/);return items.some(n=>{const has=describeFold([n.name,n.domain,...(n.ids||[])].join(' '));return words.every(w=>has.includes(w))})};
const describeLine=text=>text?html`<p class="graph-note describe-note" role="status">${text}</p>`:'';
const describeButton=q=>{const busy=describeBusy===q;return html`<button type="button" class="describe-row" data-describe="${q}" aria-busy="${busy}"><svg class="crm-funnel" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16l-6 7.5V19l-4-2v-4.5z"/></svg><span>${busy?t('Filtering…'):t(DESCRIBE_BY[graphNow()]||DESCRIBE_BY.people,q)}</span></button>`};
const describeRow=(q,items)=>!graphDescribes||graphTeam||q.length<3||describeNamed(q,items)?'':html`${describeButton(q)}${describeMiss?.q===q?describeLine(describeMiss.text):''}`;
const describeSaid=pane=>describeNote?.pane===pane&&!crmTeam()?describeLine(describeNote.text):'';
// What was left out: a value nothing here has, and conditions no filter covers, in the person's own words
function describeLeft(r){const list=l=>l.map(x=>'“'+x+'”').join(', '),none=(r.none||[]).map(({key,value})=>key==='country'?countryName(value):key==='tab'?t(Object.values(GRAPH_TABS).flatMap(g=>g.tabs).find(([id])=>id===value)?.[1]||value):String(value).split(',')[0]);
 return [none.length?t('Nothing here matches {}.',list(none)):'',r.cant?.length?t('I can’t filter on {}.',list(r.cant)):''].filter(Boolean).join(' ')}
async function describeRun(q){if(describeBusy===q)return;const pane=graphNow(),kind={orgs:'org',projects:'project'}[pane]||'person',box=$('#people-query'),here=()=>!graphNode&&graphNow()===pane&&box.value.trim()===q;
 const row=()=>{const b=$('#people-view .describe-row');if(b){const on=document.activeElement===b;b.replaceWith(htmlNodes(describeButton(q)));if(on)$('#people-view .describe-row').focus()}};
 describeBusy=q;describeMiss=null;$('#people-view .describe-note')?.remove();row();let r;
 try{r=await sharePost('graph_describe',{kind,text:q})}catch(e){errCaught(e);r={failed:true}}finally{if(describeBusy===q)describeBusy=''}
 if(!here())return;const left=r.failed?'':describeLeft(r);
 if(r.failed||!Object.keys(r.filters||{}).length&&!r.sort&&!r.tab){describeMiss={q,text:r.failed?t('Couldn’t filter by that just now. Try again.'):left||t('That says nothing I can filter on.')};return people('')}
 crmSet(pane,r.filters||{});graphKeep(pane,'tab',r.tab||GRAPH_TABS[pane].tabs[0][0]);if(r.sort)graphKeep(pane,'sort',r.sort);
 if(pane==='projects'&&(r.sort||r.tab))sideStore.set('projects-view','list');  /* the board has no order and no done ones */
 describeNote=left?{pane,text:left}:null;box.value='';if(matchMedia('(pointer:coarse)').matches)box.blur();
 graphKept=null;await people('');scrollTo(0,0)}  /* the list from before the search has other filters: drawn anew */
$('#people-view').addEventListener('click',e=>{const b=e.target.closest('[data-describe]');if(b)describeRun(b.dataset.describe)});
