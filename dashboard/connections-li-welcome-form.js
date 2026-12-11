// Keep the draft when opening Apps.
let liwDraft;
const LIW_FIELDS=[['invite','Connection request note','Add a note'],['dm1','First message, 2 hours after they accept','Say hello'],['dm2','Second message, 3 days later','Write a follow-up']];
const LIW_LONG='Maximiliana';  // a long first name, for the note's length
const liwFill=(s,name)=>s.includes('{first_name}')?s.split('{first_name}').join(name).split(/\s+/).join(' ').trim():s.trim();
function liwDialog(){let d=$('#liw-dialog');if(d)return d;d=document.createElement('dialog');d.id='liw-dialog';d.setAttribute('aria-labelledby','liw-title');document.body.append(d);
 d.addEventListener('input',liwSize);
 d.addEventListener('click',e=>{if(!e.target.closest('[data-liw-key]'))return;e.preventDefault();liwDraft=liwForm();d.close();
  lazyRun('settings',async()=>{if(!aiView)await aiLoad();settingsAt('ai-key-form')})});
 addEventListener('resize',()=>{if(d.open)liwSize()});return d}
function liwDraw(){const v=liw,d=liwDialog(),{texts,cap,adds=v.source}=liwDraft||v;
 const field=(label,control,help='')=>html`<div class="liw-field"><label><span>${t(label)}</span>${control}</label>${help}</div>`;
 const box=([k,label,placeholder])=>field(label,html`<textarea name="${k}" rows="3" maxlength="2000" placeholder="${t(placeholder)}"${k==='invite'?html` aria-describedby="liw-hint liw-count"`:''}>${texts[k]||''}</textarea>`,k==='invite'?html`<small id="liw-count" class="muted"></small>`:'');
 const addKey=html`<a href="#settings/apps" data-liw-key>${t('Add a key')}</a>`;
 setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="liw-title">${t('LinkedIn welcome')}</h2><button aria-label="${t('Close')}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 4 8 8m0-8-8 8"/></svg></button></div></form>
<form id="liw-form"><p class="muted">${t('These go to each person this connection adds and stop when they write.')}<br>
<small id="liw-hint">${t('Use {} for their first name.','{first_name}')}</small></p>${LIW_FIELDS.map(box)}
${field('Invites a day, at most',html`<input type="number" name="cap" min="1" max="50" value="${cap}">`)}
${field('Adds people',html`<select name="source"><option value="">${t('Pick a key')}</option>${v.connections.map(c=>html`<option value="${c.id}"${c.id===adds?html` selected`:''}>${c.name}</option>`)}</select>`,v.has_key?'':html`<small class="muted">${htmlT('{} with Read & edit.',addKey)}</small>`)}
${v.state==='on'?html`<p class="fine">${t('Saving a change pauses it until you approve again.')}</p>`:''}
<div class="actions"><button type="button" class="primary" data-liw="approve">${t('Approve and turn on')}</button><button type="button" data-liw="save">${t('Save')}</button></div></form>`)}
function liwSize(){const f=$('#liw-form');$('#liw-count').textContent=t('{} / {}',liwFill(f.invite.value,LIW_LONG).length,liw.note_max);
 for(const x of f.querySelectorAll('textarea')){x.style.height='auto';x.style.height=x.scrollHeight+2+'px'}}
const liwForm=()=>{const f=$('#liw-form');return {texts:Object.fromEntries(LIW_FIELDS.map(([k])=>[k,f[k].value])),cap:f.cap.value,adds:f.source.value}};
async function liwOpen(){if(liwDraft&&!await liwPost('linkedin_welcome_view'))return;liwDraw();liwDraft=null;liwDialog().showModal();liwSize()}
