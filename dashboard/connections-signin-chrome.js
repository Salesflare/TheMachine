// Whether the site refused this browser's sign-in (the Machine checks, only while the owner prefers its own browser and
// their Chrome is there): one offer, and only the owner's click tries the task in their Chrome (browser_login_borrow).
let signinOffer=null;
const signinChromeP=document.createElement('p');signinChromeP.className='signin-home';signinChromeP.hidden=true;$('#signin-home').before(signinChromeP);
setHTML(signinChromeP,html`${t('Google refused this sign-in.')} <button type="button" class="primary">${t('Try it in my Chrome')}</button>`);
signinChromeP.lastChild.onclick=async()=>{const offer=signinOffer;signinOffer=null;
try{await signinPost('browser_login_borrow',{suggestion_id:signinTask,offer});$('#signin-dialog').close();toast(t('Trying it in your Chrome.'));refresh()}catch(err){errCaught(err);toast(err.message,true)}};
function signinChromeOff(){signinChromeP.hidden=true;signinOffer=null}
async function signinChrome(run){try{const offer=(await signinPost('browser_login_refused',{suggestion_id:signinTask})).offer;if(run===signinRun){signinOffer=offer;signinChromeP.hidden=!offer}}catch{}}
