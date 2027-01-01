// A lazy part (dashboard_parts.LAZY 'bdayedit', loaded on the first press of Edit or Add birthday: graph-record.js): the
// birthday's row as an editor, a day and a month, the year when known.
const bdayDayFirst=()=>{try{const p=new Intl.DateTimeFormat(DL,{day:'numeric',month:'long'}).formatToParts(new Date(2000,11,9));return p.findIndex(x=>x.type==='day')<p.findIndex(x=>x.type==='month')}catch{return true}};
function bdayEditor(node,value){const m=/^(\d{4}|-)-(\d\d)-(\d\d)$/.exec(value||''),month=m?+m[2]:0,day=m?+m[3]:'',year=m&&m[1]!=='-'?m[1]:'';
 const d=html`<input name="day" inputmode="numeric" maxlength="2" value="${day}" placeholder="${t('Day')}" aria-label="${t('Day')}" autocomplete="off">`,
  mo=html`<select name="month" aria-label="${t('Month')}"><option value=""${month?'':html` selected`}>${t('Month')}</option>${Array.from({length:12},(_,i)=>html`<option value="${i+1}"${month===i+1?html` selected`:''}>${localeDate(new Date(2000,i,1,12),DL,{month:'long'})}</option>`)}</select>`;
 return html`<span class="bday-edit" data-bday-node="${node}"><span class="bday-fields">${bdayDayFirst()?html`${d}${mo}`:html`${mo}${d}`}<input name="year" inputmode="numeric" maxlength="4" value="${year}" placeholder="${t('Year (optional)')}" aria-label="${t('Year (optional)')}" autocomplete="off"></span><small class="field-error" role="alert"></small><span class="bday-btns"><button type="button" class="primary" data-bday-save>${t('Save')}</button><button type="button" class="ghost" data-bday-cancel>${t('Cancel')}</button>${m?html`<button type="button" class="ghost" data-bday-remove>${t('Remove')}</button>`:''}</span></span>`}
function bdayOpen(node,value){const view=$('#people-view .person-view');if(!view)return;let row=view.querySelector('.bday-row');
 if(!row){let sec=view.querySelector('.person-contact');if(!sec){sec=htmlNodes(html`<section class="detail-section person-contact"><h4>${t('Contact')}</h4></section>`).firstElementChild;const at=view.querySelector('.person-about');at?at.before(sec):view.append(sec)}
  row=htmlNodes(kv(t('Birthday'),'','','bday-row')).firstElementChild;const also=[...sec.querySelectorAll('.kv')].find(k=>k.querySelector('.k')?.textContent===t('Also on'));also?also.before(row):sec.append(row)}
 for(const b of view.querySelectorAll('[data-bday-add]'))b.hidden=true;row.was??=row.cloneNode(true);row.querySelector('.acts')?.remove();setHTML(row.querySelector('.v'),bdayEditor(node,value));row.classList.add('editing');(row.querySelector('select[name=month]').value?row.querySelector('input[name=day]'):row.querySelector('select,input')).focus()}
function bdayCheck(w){const v=k=>String(w.querySelector(`[name=${k}]`).value||'').trim(),month=+v('month'),day=+v('day'),year=v('year');
 if(!month||!/^\d{1,2}$/.test(v('day')))return[t('Pick a month and a day'),month?'day':'month'];
 if(year&&!/^\d{4}$/.test(year))return[t('Year: four digits, like 1990'),'year'];
 if(new Date(+year||2000,month-1,day).getDate()!==day)return[t('That day isn’t in that month'),'day'];
 if(year&&(+year<1900||+year>new Date().getFullYear()))return[t('Year: not in the future, from 1900'),'year'];
 return[null,{month,day,year}]}
// Cancel or Esc: the row as it was at once, also offline; one opened by Add birthday goes with the page's next drawing
function bdayBack(w){const row=w.closest('.bday-row'),was=row.was;was.querySelector('.acts')?row.replaceWith(was):row.remove();for(const b of document.querySelectorAll('#people-view [data-bday-add]'))b.hidden=false;(was.querySelector('[data-bday-edit]')||$('#people-view [data-bday-add]'))?.focus();people(graphNode,true)}
async function bdaySave(w,remove){if(w.dataset.busy)return;const say=m=>{w.querySelector('.field-error').textContent=m||''};let args={remove:true};
 if(!remove){const [err,got]=bdayCheck(w);if(err){say(err);const i=w.querySelector(`[name=${got}]`);i.setAttribute('aria-invalid','true');i.focus();return}args=got}
 w.dataset.busy='1';w.querySelectorAll('button,input,select').forEach(x=>x.disabled=true);
 try{await graphPost('graph_birthday',{node_id:w.dataset.bdayNode,...args});toast(remove?t('Removed.'):t('Saved.'));await people(graphNode,true)}
 catch(x){errCaught(x);delete w.dataset.busy;w.querySelectorAll('button,input,select').forEach(x=>x.disabled=false);say(x.message)}}
document.addEventListener('click',e=>{const w=e.target.closest('.bday-edit');if(!w)return;
 if(e.target.closest('[data-bday-save]'))return bdaySave(w,false);
 if(e.target.closest('[data-bday-remove]'))return bdaySave(w,true);
 if(e.target.closest('[data-bday-cancel]'))bdayBack(w)});
document.addEventListener('input',e=>{const w=e.target.closest?.('.bday-edit');if(w){w.querySelector('.field-error').textContent='';w.querySelectorAll('[aria-invalid]').forEach(i=>i.removeAttribute('aria-invalid'))}});
document.addEventListener('keydown',e=>{const w=e.target.closest?.('.bday-edit');if(!w||e.isComposing)return;
 if(e.key==='Enter'&&e.target.matches('input,select')){e.preventDefault();bdaySave(w,false)}else if(e.key==='Escape'){e.preventDefault();e.stopPropagation();bdayBack(w)}},true);
