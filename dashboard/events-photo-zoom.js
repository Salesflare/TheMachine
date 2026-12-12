// The full-size photo dialog, loaded on a thumbnail tap (dashboard_parts.LAZY).
// It lies on black in both themes, so its button keeps fixed colors that read on light and dark alike.
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#wa-photo-view{border:0;padding:0;background:transparent;width:fit-content;max-width:min(94vw,1100px);max-height:92vh;overflow:visible}
#wa-photo-view::backdrop{background:rgba(0,0,0,.82)}
#wa-photo-view img{display:block;max-width:min(94vw,1100px);max-height:88vh;object-fit:contain;border-radius:8px;background:#fff;color:#1d1d1b}
#wa-photo-view .wa-photo-close{position:absolute;top:-14px;right:-14px;display:grid;place-items:center;width:36px;height:36px;min-height:0;padding:0;border:2px solid #fff;border-radius:50%;background:#1d1d1b;color:#fff}
#wa-photo-view .wa-photo-close::after{content:'';position:absolute;inset:-7px}
#wa-photo-view .wa-photo-close svg{width:16px;stroke:currentColor;stroke-width:2.5;stroke-linecap:round}
#wa-photo-view .wa-photo-close:hover{background:#45443f}#wa-photo-view .wa-photo-close:active{background:#5a5954}
#wa-photo-view .wa-photo-close:focus-visible{outline:2px solid #fff;outline-offset:2px;box-shadow:0 0 0 2px #1d1d1b}
@media(max-width:560px){#wa-photo-view:not(#palette):not(#new-card){inset:0;width:100%;max-width:100%;height:100dvh;max-height:100dvh;margin:0;padding:0;border-radius:0;background:rgba(0,0,0,.92)}
 #wa-photo-view[open]:not(#palette):not(#new-card){display:flex;align-items:center;justify-content:center}#wa-photo-view img{max-width:100vw;max-height:84dvh;border-radius:0}#wa-photo-view .wa-photo-close{top:calc(env(safe-area-inset-top,0px) + 10px);right:12px;width:44px;height:44px}}
`}));
function openPhoto(u,alt){let d=$('#wa-photo-view');
 if(!d){d=Object.assign(document.createElement('dialog'),{id:'wa-photo-view'});d.setAttribute('aria-label',t('Photo'));document.body.append(d);
  d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-photo-close]'))d.close()})}
 if(!PHOTO_DATA.test(u)&&!/^api\/(?:whatsapp-photo\?id=wp|chat-file\?id=cf)_[0-9a-f]{20}$/.test(u))return;
 setHTML(d,html`<button type="button" class="wa-photo-close" data-photo-close aria-label="${t('Close the photo')}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13"/></svg></button><img src="${u}" alt="${alt||t('Photo')}">`);d.showModal();d.querySelector('[data-photo-close]').focus()}
