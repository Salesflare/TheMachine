"""Whether a fact nobody marked reads as someone's private life: their family and children, a birthday or a wedding, their
health, where they live. Facts from before remember_fact's `private` have no mark, so until one is on them the ones that
read so stay out of Work (machine/store/facts.py in_area) and never go to a team. In doubt, out: a client's family
business stays out of a Work draft too, a loss that is small and ends with the mark (facts.side 'work' or 'personal'
decides before this is asked). No table, and never a reason to mark a fact by itself."""
import functools
import re

from machine.folding import fold
from machine.relation_words import PERSONAL_RELATIONS

LAYER = 0

# Relations that are something else as often in a sentence: a name (Peter), a measure, "not" in German, "first" in Italian
OTHER_MEANINGS = frozenset('man mann meter peter nicht pate prima primo mae pai mari mere neef zus oma opa avo fils tia zia zio tio '
                           'novia novio friend bestie vriend ami amie amigo amiga amico amica freund друг подруга 友人 친구 朋友 好友'.split())
RELATIONS = PERSONAL_RELATIONS - OTHER_MEANINGS

# In the languages the dashboard speaks, folded (machine/folding.py): starts of words, and words that must be whole
# because longer ones say something else (hospitality, diagnostics, nacional)
STARTS = '''
birthday pregnan newborn maternity paternity marriage wedding divorc widow funeral bereave illness surgery cancer depress burnout therap allerg miscarriage
verjaardag geboren zwanger bevall getrouwd huwelijk gescheiden scheiding overleden begrafenis ziek kanker therapie
anniversaire naissance enceinte mariage divorce enterrement malad hopita chirurgi
geburtstag schwanger verheiratet hochzeit scheidung geschieden gestorben beerdigung krank krebs
cumpleanos embaraz casado casada divorci fallecio funeral enferm cirugia
compleann incinta bambin sposat matrimonio divorzi funerale ospedal
aniversario nasceu gravid casamento faleceu doente doenca cirurgia
беремен свадьб женат замуж развод похорон болен болеет болезн больниц аллерги переехал
verhuis demenag umgezogen trasloc
'''.split()
WHOLE = '''
born baby babies toddler married died death sick ill disease hospital diagnosed diagnosis tumor medication medicine rehab burn-out jarig trouwt
bebe deces nacio boda hospitales morto morta malato malata hospitais рожден родился родилась умер умерла рак
'''.split()
# Whole phrases for where they live: "home" alone is as often work ("works from home", a home page)
HOME = '''lives in|lives at|lives on|lives with|live in|living in|moved house|new house|home address|private address|at home|(?:his|her|their|your) (?:home|house)(?! page)
|woont|thuis|habite|chez lui|chez elle|wohnt|umzug|zuhause|vive en|vive con|se mudo|abita|vive a|mora em|mora com|mudou-se|живет'''.replace('\n', '')
# Written without spaces: found inside the text, relations never by one sign alone (夫 is also in 工夫), nor 이모 (also in 이모티콘, an emoji)
SIGNS = [w for w in RELATIONS if len(w) > 1 and w[0] > '\u2fff' and w != '이모'] + '''
誕生日 妊娠 出産 赤ちゃん 結婚 離婚 葬儀 亡くな 病気 病院 入院 手術 癌 住んで 自宅 引っ越し
생일 임신 출산 아기 결혼 이혼 장례 돌아가 아프 병원 입원 수술 살고 이사했
生日 怀孕 宝宝 结婚 离婚 葬礼 去世 生病 医院 住院 手术 癌症 住在 搬家 家庭
'''.split()

_WHOLE = sorted({*(w for w in RELATIONS if w[0] <= '\u2fff'), *WHOLE}, key=len, reverse=True)
PRIVATE = re.compile(r'(?<![\w-])(?:(?:' + '|'.join(map(re.escape, _WHOLE)) + r')s?(?![\w-])|(?:' + '|'.join(map(re.escape, dict.fromkeys(STARTS)))
                     + r')|(?:' + HOME + r")(?!\w))|'s (?:home|house)(?! page|\w)|" + '|'.join(map(re.escape, SIGNS)))


@functools.lru_cache(maxsize=4096)
def reads_private(text):
    """Whether a fact's words are about someone's private life."""
    return bool(PRIVATE.search(fold(text).replace('’', "'")))
