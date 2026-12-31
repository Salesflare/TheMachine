// A lazy part (dashboard_parts.LAZY 'adminadd'): what Admin (admin.js) needs only once it is pressed: the form of Add a purchase, which its
// receipt fills in, a file that goes with a purchase, and Find the manual. Nothing is saved before the owner's Save.
const puAdd=()=>html`<div class="pu-box"><form class="pu-form" data-pu-new><label>${t('Receipt, a PDF or photo')}<input type="file" name="receipt" accept="application/pdf,image/*"></label>${puNew.says?html`<p role="status">${puNew.says}</p>`:''}
  ${puFacts({day:puData.today,...puNew.form},{kind:'all',label:t('Bought')})}${puSaves(html`<button type="button" class="quiet" data-pu-add>${t('Cancel')}</button>`)}</form></div>`;
const puKeepForm=()=>{const f=puView.querySelector('[data-pu-new]');if(f&&puNew){const {receipt,...v}=Object.fromEntries(new FormData(f));puNew.form={...puNew.form,...v}}};
const puRandom=()=>[...crypto.getRandomValues(new Uint8Array(8))].map(x=>x.toString(16).padStart(2,'0')).join('');
async function puUpload(f){const draft=puRandom(),up=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf,'X-Upload':'chat-file'},body:JSON.stringify({action:'chat_upload',args:{draft,name:f.name,data:(await chatDataUrl(f)).split(',')[1]}})});return {draft,file:up.id}}
// The receipt fills the form in; what was typed already stays
async function puReceipt(f){const mine=puNew;puKeepForm();mine.says=t('Reading…');puDraw();
 try{Object.assign(mine,await puUpload(f));const ask=wait=>puPost({op:'receipt',draft:mine.draft,file:mine.file,...(wait?{wait}:{})});let got=await ask();
  for(let i=0;got.looking&&i<80&&puNew===mine;i++){await new Promise(done=>setTimeout(done,2000));got=await ask(true)}
  if(puNew!==mine)return;puKeepForm();const {date,more,...read}=got.form||{},held=mine.form||{};
  if(got.form){mine.form={...read,...Object.fromEntries(Object.entries(held).filter(([k,v])=>v&&!(k==='currency'&&read.total&&!held.total)&&!(k==='day'&&date&&v===puData.today))),...(date&&(!held.day||held.day===puData.today)?{day:date}:{})};mine.says=t('Check what it says, then save.')}
  else mine.says=got.missing==='today'?t('Enough read for today. Fill it in yourself; the file stays with it.'):t('Couldn’t read it. Fill it in yourself; the file stays with it.')}
 catch(e){mine.says='';puOops(e)}if(puNew===mine)puDraw()}
async function puDetails(form,{id}){const b=form.querySelector('.primary'),v=n=>form.elements[n]?.value||'',f=form.elements.file.files[0],args={op:'details',id,warranty:v('warranty'),serial:v('serial').trim(),n:+v('n')||0};b.disabled=true;
 try{if(f)Object.assign(args,await puUpload(f));
  const got=await puPost(args);puForm='';await puLoad(true);got.undo?puUndo(t('Saved'),got):puDraw()}catch(e){b.disabled=false;puOops(e)}}
// The manual, looked up now (machine/admin/manuals.py)
async function puFindManual({id,r},n){const key=id+n,item=r.items[n],ask=wait=>puPost({op:'manual',id,n,...(wait?{wait}:{})});puLooks.set(key,1);puDraw();
 try{let got=await ask();for(let i=0;got.looking&&i<60;i++){await new Promise(done=>setTimeout(done,2500));got=await ask(true)}
  if(got.done){item.manual=got.manual;puLooks.delete(key);const can=puFiles[id+':manuals'];if(got.manual&&can)puFiles[id+':manuals']=can.filter(x=>x!==n)}else puLooks.set(key,got.missing||'late')}
 catch(e){puLooks.delete(key);puOops(e)}puDraw()}
