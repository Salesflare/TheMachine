// The kit the dashboard shares with the apps connected AIs draw (machine/ai/apps.py): t() over I18N (shell-i18n.js, or the
// app's own: the strings its tool result carries).
const i18nPlural=(n,lang)=>{try{return new Intl.PluralRules(lang).select(Math.abs(+n))}catch{return +n===1?'one':'other'}};
function i18nFill(s,args){let i=0;return String(s).replace(/\{(\d*)\}/g,(m,d)=>{const k=d?+d:i++;return k<args.length?String(args[k]):m})}
// a count shown with separators (2,894) still picks its plural
function i18nPick(v,args,lang){if(v&&typeof v==='object'){const n=args.map(a=>typeof a==='string'&&/^\d{1,3}([.,'\s\u00a0\u202f]\d{3})+$/.test(a)?a.replace(/\D/g,''):a).find(a=>a!==''&&!isNaN(+a));return v[i18nPlural(n??0,lang)]||v.other||''}return v}
// t('Save'), t('{} of {} ready',2,5): in the owner's language, English (the key, or en.json's plural) when there is none.
// One with something filled in and no translation yet is English as a whole: the page's walk (i18nLookup) leaves it, never reads its first
// words into another frame ("Back to {}").
// A count with its English forms, t(['{} guest','{} guests'],n), reads right in English before any catalog is loaded.
function t(key,...args){const c=I18N.cat;if(Array.isArray(key))key=c?.[key[1]]!=null||I18N.en[key[1]]?key[1]:args.find(a=>!isNaN(+a))==1?key[0]:key[1];const tr=c&&c[key],no=tr==null,out=i18nFill(i18nPick(no?I18N.en[key]??key?.replace?.(/ \(an? [a-z ]+\)$/,'')??key:tr,args,no?'en':I18N.lang),args);if(no&&c&&args.length&&!c[out])I18N.miss?.(out);return out}
