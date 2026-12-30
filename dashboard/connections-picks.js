// A lazy part (dashboard_parts.LAZY 'picks'): a setup's question with any number of answers (onboarding.WebUI.choose_many: the
// sites of Search Console), and the row under a card's Details that opens it again (SETUP 'picks').
// The rows may still fill in while they show: a poll brings their numbers, and the Machine's ticks for each row nobody
// touched. They move into their order only while nobody is busy with them.
let pk={};
const PK_FIND=12,pkOn=o=>pk.set.get(o.id)??o.on,pkRows=q=>{const f=pk.find.toLowerCase();return q.options.filter(o=>!f||(o.name+' '+(o.at||'')).toLowerCase().includes(f))};
const pkN=(o,q)=>o.n==null?q.reading?'…':'':o.n===false?'–':o.n.toLocaleString(DL),pkCount=q=>q.options.filter(pkOn).length;
const pkRow=(o,q)=>html`<label class="pk-row${o.part_of?' pk-part':''}"><input type="checkbox" data-pk="${o.id}"${pkOn(o)?html` checked`:''}><span class="pk-text"><b translate="no">${o.name}</b><small>${o.about?html`<span>${o.about}</span>`:''}${o.at?html`: <span translate="no">${o.at}</span>`:''}${o.part_of?html`<span class="pk-of">${t('Part of {}',o.part_of)}</span>`:''}</small></span><span class="pk-n">${pkN(o,q)}</span></label>`;
const pkList=q=>{const rows=pkRows(q);return rows.length?html`${rows.map(o=>pkRow(o,q))}`:html`<p class="muted pk-none">${t('Nothing found.')}</p>`};
const pkGo=q=>q.button?.length?t(q.button,pkCount(q)):t('Continue');
function picksList(q){const key=connectRun.session+'/'+q.id;if(pk.key!==key)pk={key,set:new Map,find:'',ids:''};pk.ids=q.options.map(o=>o.id).join();
 return html`<p class="connect-q" id="pk-q">${q.prompt}</p>${q.note?html`<p class="muted pk-note">${q.note}</p>`:''}<form class="connect-form pk-form" data-pk-form="${key}">${q.options.length>PK_FIND?html`<input type="search" class="pk-find" placeholder="${t('Search')}" aria-label="${t('Search')}" autocomplete="off" spellcheck="false" value="${pk.find}">`:''}
<div class="pk-bar"><span><button type="button" class="link" data-pk-all="1">${t('Select all')}</button><button type="button" class="link" data-pk-all="">${t('Select none')}</button></span>${q.count?html`<span class="muted">${q.count}</span>`:''}</div>
<div class="pk-list" role="group" aria-labelledby="pk-q">${pkList(q)}</div><div class="actions"><button class="primary" data-pk-go${pkCount(q)?'':html` disabled`}>${pkGo(q)}</button></div></form>`}
// What changed on the list that is on screen; false when it isn't there yet
function picksFill(q){const f=$('[data-pk-form]'),list=f?.querySelector('.pk-list');if(!list||pk.key!==connectRun.session+'/'+q.id||f.dataset.pkForm!==pk.key)return false;
 const ids=q.options.map(o=>o.id).join(),busy=pk.set.size||pk.find||list.scrollTop||list.contains(document.activeElement);
 if(ids!==pk.ids&&!busy){pk.ids=ids;setHTML(list,pkList(q))}
 else for(const o of q.options){const i=list.querySelector(`[data-pk="${o.id}"]`);if(!i)continue;i.checked=pkOn(o);const n=i.closest('.pk-row').querySelector('.pk-n'),v=pkN(o,q);if(n.textContent!==v)n.textContent=v}
 pkButton(q);return true}
function pkButton(q){const b=$('[data-pk-go]'),v=pkGo(q);if(!b||pk.sent)return;b.disabled=!pkCount(q);if(b.textContent!==v)b.textContent=v}
$('#connect-add').addEventListener('change',e=>{const i=e.target.closest('[data-pk]'),q=connectRun?.question;if(i&&q){pk.set.set(+i.dataset.pk,i.checked);pkButton(q)}});
$('#connect-add').addEventListener('input',e=>{const q=connectRun?.question;if(!q||!e.target.matches('.pk-find'))return;pk.find=e.target.value.trim();const list=$('.pk-list');list.scrollTop=0;setHTML(list,pkList(q))});
$('#connect-add').addEventListener('click',e=>{const b=e.target.closest('[data-pk-all]'),q=connectRun?.question;if(!b||!q)return;
 for(const o of pkRows(q))pk.set.set(o.id,!!b.dataset.pkAll);for(const i of document.querySelectorAll('.pk-list [data-pk]'))i.checked=!!b.dataset.pkAll;pkButton(q)});
$('#connect-add').addEventListener('submit',e=>{const q=connectRun?.question;if(!e.target.closest('[data-pk-form]')||!q)return;e.preventDefault();if(pk.sent||!pkCount(q))return;
 pk.sent=true;$('[data-pk-go]').disabled=true;connectAnswer(q.options.filter(pkOn).map(o=>o.id)).finally(()=>{pk.sent=false;if(connectRun?.question?.id===q.id)pkButton(q)})});
// Its card: how many are followed, and Change, on the sign-in it has
const picksRow=c=>state.manage_url||c.connect_name?html`<p class="conn-scope conn-picks"><span>${t(c.picks.label)}</span><b>${t('{} followed',c.picks.n.toLocaleString(DL))}</b><button type="button" class="head-link" data-pk-change="${c.id}" data-name="${c.connect_name||c.service}">${t('Change')}</button></p>`:'';
// Signed in, and none followed yet (search_console_site_required)
const picksNote=c=>html`<p class="alert">${chatStop(c)} <button type="button" class="browser-link" data-pk-change="${c.id}" data-name="${c.connect_name||c.service}">${t('Choose sites')}</button></p>`;
// Read well, but Google had no day of numbers for any of its sites (`through`, connectors/search_console.py): a new site
const picksEmpty=c=>{let s={};try{s=JSON.parse(c.state||'{}')||{}}catch{}
 return c.picks?.n&&c.last_success&&!c.error&&s.through&&!Object.keys(s.through).length?html`<p class="note">${t('Google has no numbers yet. For a new site they can take a few days.')}</p>`:''};
// Right after the sign-in the list opens by itself, once. Where it's open already (another tab, their phone), that one shows
let pkFirst='';
async function picksFirst(c){if(document.hidden||pkFirst===c.id||connectRun?.state==='running')return;pkFirst=c.id;
 const r=await connectPost('connect_running').catch(()=>null);connectSignin=connectForm=null;$('#connect-add').dataset.sig='';
 if(r?.source===c.service&&r.session){connectRun=r;renderConnectRun();connectPoll()}else if(!await connectStart(c.connect_name||c.service,c.id,{change:true}))return;
 showHealthPane('add');viewTop($('#connect-add'))}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-pk-change]');if(!b)return;
 if(connectRun?.state!=='running'){b.disabled=true;connectRun=null;const ok=await connectStart(b.dataset.name,b.dataset.pkChange,{change:true});b.disabled=false;if(!ok)return}
 showHealthPane('add');viewTop($('#connect-add'))});
