// "Please don't send it", "nee niet versturen": said while an approved send still waits, it is canceled at once from the owner's own words, on every
// voice and without a model. In doubt it cancels and says so: asking again is easy, a sent message isn't taken back. Which words, in Talk's languages:
const TALK_STOP={
 // these stop it wherever they stand
 sure:new Set(talkWords(`stop wait undo cancel abort unsend wacht stoppen annuleer annuleren warte warten stopp abbrechen storniere attends attendez arrete arretez annule annulez annuler
  espera espere cancela cancele cancelar detente anula aspetta aspetti fermo ferma fermati annulla annullare стоп подожди подождите постой отмена отмени отмените отменить останови`)),
 phrase:/^ halt | halt $| (?:hold (?:on|it|off)|never ?mind|call it back|laat maar|maak ongedaan|laisse tomber|lascia perdere|dejalo|deixa pra la) /,
 own:/待って|まって|ストップ|やめ|キャンセル|取り消|取消|중지|멈춰|취소|잠깐|잠시만|기다려|等一下|等等|停|撤回|撤销/,
 // a no: anywhere too, unless it answers another question or is one itself, and says nothing of sending
 no:new Set(talkWords(`no not dont never nope nah cant shouldnt wont wouldnt didnt nee neen niet geen nooit nein nicht kein keine keinen nie non pas jamais nunca nao não не нет нельзя никогда`)),
 ownNo:/送らない|送信しない|しない|だめ|ダメ|いいえ|^\s*いや|지\s*마|안\s*보내|아니|아뇨|말고|不|别|別/,
 send:/ (?:send|sent|mail|stuur|sturen|verstu|verzend|verzond|schick|abschick|verschick|sende|gesend|envo|lenvo|envi|mand|invi|linvi|отправ|отсыла|посыла)|送|보내|전송|发|發/,
 // words with a no in them that aren't one
 fine:new RegExp(` (?:${`no problem|no worries|no rush|no thanks|no thank you|no thats (?:all|it|everything|fine|good|ok|okay)|no im (?:good|fine|done)|not bad|why not|dont worry|dont forget|not to forget|cant wait|didnt know|(?:no )?nothing else
  geen (?:probleem|zorgen|haast|dank)|nee (?:hoor )?(?:dank je|dank u|dankjewel|bedankt|dat (?:is|was) (?:alles|het|goed|prima)|verder niets|verder niks|niets meer|niks meer)|waarom niet|niet slecht|vergeet niet|niet (?:te )?vergeten|kan niet wachten
  kein problem|keine (?:sorge|eile)|nein danke|nein das (?:wars|ist alles|passt)|warum nicht|nicht schlecht|vergiss nicht|nicht (?:zu )?vergessen
  pas de (?:probleme|souci)|pas (?:mal|grave)|pourquoi pas|noublie pas|noubliez pas|ten fais pas|non merci|non cest (?:tout|bon)
  no pasa nada|no hay problema|no te preocupes|por que no|no (?:te )?olvides|no gracias|no eso es todo|non ce problema|non ti preoccupare|perche no|non dimenticare|non male|no grazie|no e tutto
  nao tem problema|nao se preocupe|por que nao|nao (?:se )?esqueca|nao obrigad[oa]|nao e so isso|нет проблем|не проблема|не забудь|не забудьте|не волнуися|почему нет|нет спасибо|нет это все`.replace(/\n\s*/g,'|')})(?= )`,'g'),
 ownFine:/いいえ[、。\s]*(?:大丈夫|結構|ありがとう)|(?:問題|間違い|仕方)ない|かもしれない|문제\s*없|아니에요[,.\s]*괜찮|没问题|没事|不错|不客气|不用谢|不用了[，。\s]*谢谢|不好意思|特别|分别|区别|别的|别人/g};
const talkFlat=s=>' '+talkWords(s).join(' ')+' ';
// whole: the line is done; before that a half word at its end doesn't count, and a no waits for what follows it. other: they answer another question
function talkStops(text,whole=true,other=false){const said=String(text||'').normalize('NFKC');let raw=said;if(!whole)raw=raw.replace(/[\p{Script=Latin}\p{Script=Cyrillic}'’]+$/u,'');
 const asks=/[?？]\s*$/.test(raw),flat=talkFlat(raw).replace(TALK_STOP.fine,''),own=raw.replace(TALK_STOP.ownFine,''),words=flat.trim().split(' ');
 if(words.some(w=>TALK_STOP.sure.has(w))||TALK_STOP.phrase.test(flat)||TALK_STOP.own.test(own))return true;
 return (words.some(w=>TALK_STOP.no.has(w))||TALK_STOP.ownNo.test(own))&&(TALK_STOP.send.test(talkFlat(said)+said)||whole&&!asks&&!other)}
const talkLastSaid=v=>(v.recent||[]).findLast(x=>x.startsWith('Talk: '))||'';
// The owner's words, as they come: whether they stopped a send. One that is being approved right now is stopped once the Machine has it (talkAnswer)
function talkStop(v,text,whole=true){const x=v.sent,waits=!!x&&!x.undone&&!x.undoing&&Date.now()<=x.until;if(!waits&&!v.sending)return false;
 const last=talkLastSaid(v),other=waits&&(!!v.asked||last!==x.after&&/[?？]\s*$/.test(last));
 if(!talkStops(text,whole,other))return false;
 v.halted=true;if(waits)talkHalt(v);else v.stopNext=true;return true}
function talkHalt(v){const x=v.sent;v.stopNext=false;x.halt=talkUndoSend(v).then(r=>{if(talk===v)talkTell(v,r.note||r.error,'undone');return r})}
// Undo tapped in the to-do's own chat: that one no longer waits here either
function talkUndone(v,approval){const x=v.sent,left=x.items.filter(i=>i.approval_id!==approval);if(left.length===x.items.length)return;if(left.length)x.items=left;else{x.undone=true;x.undoneAt=Date.now()}talkPaint()}
// The voice asks for the same meanwhile (undo_send): it is done, and told
const talkHalted=async v=>{const r=await v.sent.halt;return r.error?r:{...r,note:'It was canceled at their words already, and they are told. Don’t say it again.'}};
