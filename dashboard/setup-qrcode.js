// The setup card's phone row, opened on a computer (setupQR, setup-card.js): a lazy part, drawn only after Get it
// On a computer: a QR code that opens the right store on the phone (one, or one per store before the redirect is live).
// On a phone whose store isn't known (onPhone, not DEV.mobile): the two store links, no code to scan.
function setupQRHTML(){const p=state?.phone_app_store||{},rows=v=>Array.isArray(v)?v.filter(r=>/^[01]+$/.test(r)):[];
 const badge=(u,mark,name)=>/^https:\/\//.test(u||'')?html`<a class="store-badge" href="${safeHref(u)}" target="_blank" rel="noopener">${raw(mark)}<span>${name}</span></a>`:'';
 const ios=badge(p.ios,STORE_APPLE,'App Store'),android=badge(p.android,STORE_PLAY,'Google Play');
 const each=[[p.qr_ios,ios],[p.qr_android,android]].filter(([q,b])=>rows(q).length&&b);
 const codes=onPhone()?'':rows(p.qr).length?html`<div class="setup-codes">${qrSvg(rows(p.qr))}<div class="setup-badges">${ios}${android}</div></div>`:
  each.length?html`<div class="setup-codes">${each.map(([q,b])=>html`<div class="setup-code">${qrSvg(rows(q))}${b}</div>`)}</div>`:'';
 // no code at all (a Machine from before): the two store links alone
 return html`<div class="setup-qr">${codes||html`<div class="setup-codes">${ios}${android}</div>`}${codes?html`<small>Scan with your phone’s camera.</small>`:''}</div>`}
