// The forms of Pages (pages.js) and their saves, loaded on New page, Edit and a tick: a new page's request, and a block's title, columns and
// every cell in a field
function lpEditor(b){
 const field=(s,k)=>html`<textarea rows="1" name="${k}" aria-label="${s}" required>${s}</textarea>`;
 return html`<form data-lp-save>${field(b.title,'title')}${(b.columns||[]).map(v=>field(v,'columns'))}
 ${b.rows.map(r=>html`<div>${r.map(v=>field(v,'cell'))}</div>`)}
 <button>${t('Save and pin')}</button> <button type="button" class="ghost" data-lp-cancel>${t('Cancel')}</button></form>`}
function lpForm(project){return html`<form class="lp-new" data-lp-create><label for="lp-request">${t('What should this page track?')}</label>
 <textarea id="lp-request" name="request" required maxlength="500" rows="3" placeholder="${t('For example: compare the quotes from the landscape architects')}">${project&&t('Track decisions and next steps for {}',project)}</textarea>
 <div class="actions"><button class="primary">${t('Create page')}</button><button type="button" class="ghost" data-lp-close>${t('Cancel')}</button></div></form>`}
async function lpSave(b,changes){
 await sharePost('living_page',{op:'edit',id:pagesShown.id,key:b.key,updated:b.updated,title:b.title,columns:b.columns||[],rows:b.rows,checked:b.checked||[],...changes});
 await pagesDraw()}
// A tick, which pins its list, and Add to-do
async function lpAct(b,card,el){
 try{
  if(el.dataset.lpCheck!=null){el.disabled=true;await lpSave(b,{checked:[...card.querySelectorAll('input:checked')].map(x=>Number(x.dataset.lpCheck))})}
  if(el.dataset.lpTodo!=null){el.disabled=true;
   const made=await sharePost('card_new',{text:b.rows[el.dataset.lpTodo][0],repeat:false,attach:b.sources});
   location.hash='card='+made.id}
 }catch(err){errCaught(err);el.disabled=false;if(el.type==='checkbox')el.checked=!el.checked;toast(err.message,true)}}
lpView.addEventListener('submit',async e=>{
 const f=e.target.closest('[data-lp-save],[data-lp-create]');if(!f)return;e.preventDefault();const make='lpCreate' in f.dataset;
 const btn=f.querySelector('button');btn.disabled=true;
 try{if(make){btn.textContent=t('Building your page…');
   const r=await sharePost('living_page',{op:'create',request:f.elements.request.value});location.hash='pages/'+r.id.slice(5);return}
  const b=pagesShown.blocks[f.closest('[data-lp-block]').dataset.lpBlock],data=new FormData(f),cells=data.getAll('cell');
  await lpSave(b,{title:data.get('title'),columns:data.getAll('columns'),rows:b.rows.map(r=>cells.splice(0,r.length))})
 }catch(err){errCaught(err);btn.disabled=false;if(make)btn.textContent=t('Create page');toast(err.message,true)}});
