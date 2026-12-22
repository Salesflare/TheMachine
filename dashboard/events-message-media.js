// Chat media chips and link cards (dashboard_parts.LAZY).
// A photo, video or file a chat message sent without a caption (message_view.media_shown: its text only said "Sent
// image"): a chip with what it is, never those words as a message. A photo the Machine kept shows itself instead.
// each kind's icon class written out whole, so the lazy CSS check (tests/test_dashboard_parts.py) finds it here
const MEDIA_LABEL={photo:['convo-m-photo',()=>t('Photo')],video:['convo-m-video',()=>t('Video')],audio:['convo-m-audio',()=>t('Audio')],
 voice:['convo-m-voice',()=>t('Voice message')],sticker:['convo-m-sticker',()=>t('Sticker')],file:['convo-m-file',()=>t('File')]};
// secs: a voice note the Machine wrote down, with how long it is (views.py)
const mediaChip=(m,secs)=>{const [ico,label]=MEDIA_LABEL[m]||MEDIA_LABEL.file;return html`<span class="convo-media"><i class="convo-media-ico ${ico}" aria-hidden="true"></i>${label()}${secs?` · ${Math.floor(secs/60)}:${String(secs%60).padStart(2,'0')} · ${t('Transcript')}`:''}</span>`};
const attachmentName=a=>a.kind==='post'?t('Shared post: {}',a.name):a.kind==='profile'?t('Shared profile: {}',a.name):a.kind==='forwarded'?t('Forwarded message: {}',a.name):a.name??MEDIA_LABEL[a.kind]?.[1]();
const attachmentChips=(files,href)=>files?.length?html`<div class="attachments">${fileLinks(files,href)}</div>`:'';
self.threadAttachments=o=>o.attachments&&safeURL(o.url)?attachmentChips(o.attachments.map(a=>({...a,name:attachmentName(a)})),()=>o.url):'';
// A link on a line of its own, or ending one, reads as a card under the text: the page's name from its address when the
// address carries one (".../p/oak-desk-lamp-with-dimmer/930..." is "Oak desk lamp with dimmer") over the site, else
// the site and path, shortened. Three links to one shop read as three things, never three bare "shop.example"s.
const LINK_END=/^(.*?)\s*\b(https?:\/\/[^\s<>"'`]+?)[.,;:!?)]*\s*$/;
function chatLinks(text){const keep=[],links=[];
 for(const line of String(text).split('\n')){const m=LINK_END.exec(line);
  if(m&&safeURL(m[2])&&!/\]\($/.test(m[1])){if(m[1].trim())keep.push(m[1]);links.push(m[2])}else keep.push(line)}
 return {text:keep.join('\n').trim(),links}}
const linkName=u=>{let x;try{x=new URL(u)}catch{return ''}
 const seg=x.pathname.split('/').map(s=>{try{return decodeURIComponent(s)}catch{return s}}).reverse()
  .find(s=>/^[\p{L}\p{N}]+(?:[-_+][\p{L}\p{N}]+){2,}(?:\.html?)?$/u.test(s)&&!/^[\da-f-]+$/i.test(s)&&(s.match(/\p{L}{2,}/gu)||[]).length>=3);
 if(!seg)return '';const w=seg.replace(/\.html?$/,'').split(/[-_+]+/).filter(w=>!/^\d{4,}$/.test(w)).join(' ');return w.charAt(0).toUpperCase()+w.slice(1)};
const linkSite=u=>{try{return new URL(u).hostname.replace(/^www\./,'')}catch{return ''}};
const linkWhere=u=>{try{const x=new URL(u),s=linkSite(u)+x.pathname.replace(/\/+$/,'');return s.length>44?s.slice(0,43)+'…':s}catch{return u}};
const linkCard=u=>{const name=linkName(u);return html`<a class="convo-link" href="${u}" target="_blank" rel="noreferrer" title="${u}">${name?html`<span class="convo-link-name">${name}</span>`:''}<span class="convo-link-site"><i class="via-ico via-link" aria-hidden="true"></i><span>${name?linkSite(u):linkWhere(u)}</span></span></a>`};
