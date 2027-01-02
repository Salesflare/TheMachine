// Theme:
(()=>{const root=document.documentElement,sys=matchMedia('(prefers-color-scheme: light)');
const saved=()=>{const c=document.cookie.match(/(?:^|;\s*)theme=(light|dark)(?:;|$)/);if(c)return c[1];const l=localStorage.getItem('theme');return l==='light'||l==='dark'?l:'auto'};
const omarchy=()=>{try{const p=['1','auto'].includes(localStorage.getItem('omarchy-theme'))&&JSON.parse(localStorage.getItem('omarchy-palette'));return p&&p.colors?p:null}catch{return null}};
let painted=[];window.paintOmarchy=o=>{const s=root.style;for(const n of painted)s.removeProperty(n);painted=[];delete root.dataset.omarchy;if(!o)return;
 const c=o.colors,fg=c.foreground,bg=c.background,mix=(a,p,b='transparent')=>`color-mix(in srgb,${a} ${p}%,${b})`,
  day=o.mode==='light',surface=day?mix('#fff',60,bg):mix(fg,5,bg),raised=day?mix('#fff',80,bg):mix(fg,9,bg),sunken=c.dark_background||mix(fg,3,bg),
  orange=c.orange||c.red||c.accent,amber=c.yellow||orange,link=c.blue||c.accent,second=c.magenta||link;
 const v={'--c-bg':bg,'--c-surface':surface,'--c-raised':raised,'--c-sunken':sunken,'--c-line':mix(fg,10),'--c-line-strong':mix(fg,18),
  '--c-text':fg,'--c-text-2':mix(fg,78,bg),'--c-text-3':mix(fg,60,bg),'--c-accent':c.accent,'--c-accent-hover':mix(c.accent,85,fg),'--c-accent-ink':bg,
  '--c-accent-tint':mix(c.accent,17,surface),'--c-amber':amber,'--c-orange':orange,'--c-lavender':second,'--c-hover':mix(fg,6),
  '--mint':c.accent,'--cream':fg,'--amber':amber,'--orange':orange,'--lavender':link,'--lavender-light':mix(link,70,fg),'--night-lavender':c.muted||mix(fg,40,bg),
  '--charcoal':bg,'--screen':sunken,'--bg':bg,'--surface':surface,'--surface-2':raised,'--sunken':sunken,'--border':mix(fg,14),'--border-strong':mix(fg,26),
  '--text':fg,'--muted':mix(fg,85,bg),'--faint':mix(fg,65,bg)};
 for(const k in v)s.setProperty(k,v[k]);painted=Object.keys(v);root.dataset.omarchy=o.name||'omarchy'};
const pick=()=>{const m=saved(),o=omarchy(),t=o?o.mode:m==='auto'?(sys.matches?'light':'dark'):m;root.dataset.theme=t;root.dataset.themeMode=o?'omarchy':m;window.paintOmarchy(o);document.querySelector('meta[name=theme-color]')?.setAttribute('content',o?o.colors.background:t==='light'?'#f8f7f3':'#1b1c1f');
let n='apple-mobile-web-app-status-bar-style',sb=document.querySelector(`meta[name=${n}]`);if(!sb){document.head.append(sb=document.createElement('meta'));sb.name=n}sb.content=t==='light'?'default':'black-translucent'};
window.chooseTheme=t=>{try{localStorage.setItem('theme',t)}catch{}const h=location.hostname,l=h.split('.'),p=l.slice(1).join('.'),ip=/^[\d.]+$/.test(h)||h.includes(':'),
sec=location.protocol==='https:'?'; Secure':'',b=`theme=${t}; Path=/; Max-Age=31536000; SameSite=Lax${sec}`,gone='theme=; Path=/; Max-Age=0; SameSite=Lax'+sec;
document.cookie=gone;if(!ip)for(let i=0;i<l.length-1;i++)document.cookie=gone+'; Domain='+l.slice(i).join('.');
if(p.includes('.')&&!ip)document.cookie=b+'; Domain='+p;if(!document.cookie.includes('theme='+t))document.cookie=b;pick()};
try{if(localStorage.getItem('side')==='collapsed')root.dataset.side='collapsed'}catch{}window.applyTheme=pick;pick();sys.addEventListener('change',pick);document.addEventListener('visibilitychange',()=>{if(!document.hidden){pick();window.showTheme?.()}})})();</script>
