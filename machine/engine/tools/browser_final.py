"""What a browser step may not do blind: press something that sends, buys, pays or deletes as a later step of a batch, on a page the
run hasn't read since; or press something that is called otherwise than when the run read it. The step isn't done, the run gets the
page as it is, and decides on that. Whether it may do it at all is the gate's and the rules', as before.

The words are a brake, never a permission: one that isn't in the list is pressed as it was before."""
import re

LAYER = 3
FINAL = re.compile('|'.join((
    r'\b(pay|pay now|purchase|buy|buy now|place (your |my )?order|order now|complete (your |my )?(order|purchase|payment|booking)|check ?out|donate|subscribe|unsubscribe|send|send now|post|publish|tweet|reply|'
    r'delete|remove|discard|cancel|transfer|withdraw|submit|agree|confirm|sign|book|book now|reserve|apply|authori[sz]e|grant|merge|deploy|archive|leave|block|report)\b',
    r'betal|betaal|kopen|\bkoop|bestel|verstuur|verzend|publiceer|plaats|verwijder|annuleer|bevestig|akkoord|onderteken|indienen|opzeggen|reserveer|boeken',
    r'payer|acheter|commander|envoyer|publier|supprimer|annuler|confirmer|signer|réserver|résilier|valider',
    r'bezahl|kaufen|bestell|senden|veröffentlich|lösch|stornier|bestätig|unterschreib|buchen|kündig|absenden',
    r'\bpagar|comprar|enviar|publicar|eliminar|borrar|cancelar|confirmar|firmar|reservar|excluir|apagar|finalizar',
    r'\bpaga|acquista|\bordina|\binvia|pubblica|elimina|annulla|conferma|\bfirma|prenota',
    r'支払|購入|注文|送信|投稿|公開|削除|確定|予約|申し込|결제|구매|주문|보내기|전송|게시|삭제|확인|예약|제출|оплат|купить|заказ|отправ|опублик|удал|отмен|подтверд|支付|付款|购买|下单|发送|发布|删除|确认|提交|预订',
)), re.I)
LANGUAGES = ('en', 'nl', 'fr', 'de', 'es', 'pt', 'it', 'ja', 'ko', 'ru', 'zh')  # those of FINAL (docs/sources.md names them)
GOES_ON = re.compile(r'\b(next|continue|proceed|back|log ?in|sign ?in|save|add|update|show|go|ok|volgende|verder|doorgaan|inloggen|aanmelden|opslaan|suivant|continuer|connexion|enregistrer'
                     r'|weiter|anmelden|speichern|siguiente|continuar|entrar|guardar|próximo|salvar|avanti|continua|accedi|salva)\b|次へ|ログイン|保存|다음|로그인|저장|далее|войти|сохранить|下一步|继续|登录', re.I)
SEARCH = re.compile(r'search|find|filter|zoek|cherch|recherch|such|busca|buscar|pesquis|cerca|検索|검색|поиск|搜索', re.I)
PRESSES = re.compile(r'\.\s*(click|submit|requestSubmit)\s*\(|dispatchEvent|\bfetch\s*\(|sendBeacon|XMLHttpRequest')
UNREAD = 'it is a step that sends, pays or deletes, so it is never done on a page you haven’t read since. Below is the page as it is now: if it is right, do it as the first step of your next act.'
OTHER = 'e{ref} was {before} when you read the page and is {now} now. Nothing was pressed. Go on from the page as it is now.'

MOVED = 'e{ref} stands with something else on the page than when you read it. Nothing was pressed. Go on from the page as it is now.'


def words(name):
    """A control's name without what only counts: "Likes (3)" is "Likes (4)" a moment later."""
    return re.sub(r'[\W\d_]+', ' ', str(name or '')).strip().casefold()


def renamed(before, now):
    """Whether a control says something else than when it was read. Without words, nothing is known."""
    return bool(words(before)) and words(before) != words(now)


def row(lines, ref):
    """The words that stand on one line with a control, as in a list or a table; '' when it stands alone."""
    line = next((line for line in lines if re.search(rf'\[e{ref} ', line)), '')
    return words(re.sub(r'\[e\d+ [^\]]*\]', ' ', line))


def enters(step, control):
    """Whether this step presses Enter in a field that is no search: that can send what is there."""
    if not (step.get('kind') == 'type' and step.get('submit') or step.get('kind') == 'press' and str(step.get('key')).lower() in ('enter', 'return', 'control+enter', 'meta+enter')):
        return False
    return not control or control.get('kind') != 'searchbox' and not SEARCH.search(str(control.get('name') or ''))


def unsaid(name, lang):
    """Whether a form's only button says nothing to us: no words on it, or in a language FINAL doesn't have. lang: the page's; None:
    the button isn't a form's only one; '': the page doesn't say, and then a word we know to only go on is enough."""
    if lang is None or SEARCH.search(str(name or '')):
        return False
    return not words(name) or (lang not in LANGUAGES if lang else not GOES_ON.search(str(name)))


def final(step, control, reads=False):
    """Whether a step can send, pay or delete, by what it presses. reads: it is a link that only leads to another page."""
    kind = step.get('kind')
    if kind == 'click':
        return not reads and bool(FINAL.search(str((control or {}).get('name') or step.get('name') or '')))
    return kind == 'clickCoords' or enters(step, control) or kind == 'evaluate' and bool(PRESSES.search(str(step.get('fn') or '')))
