"""What someone is to the owner ("To you"), when that is family or a friend: they are Personal then, and a Work Fleet
never gets them (graph.OWN_LIFE). No table."""
import re

from machine.folding import fold

LAYER = 0

# What someone is to the owner ("To you") when that is family or a friend: a closed set of relations, in the languages
# the dashboard speaks, matched on the role's first word ("friend from university", "brother-in-law"). "Partner" is
# left out: it is as often a business partner.
PERSONAL_RELATIONS = frozenset('''
wife husband spouse fiance fiancee girlfriend boyfriend mother father mom mum dad mama papa parent parents son daughter child
children kid kids sister brother sibling grandmother grandfather grandma grandpa granny grandparent grandson granddaughter
grandchild aunt uncle niece nephew cousin godmother godfather godson goddaughter godchild stepmother stepfather stepson
stepdaughter stepsister stepbrother mother-in-law father-in-law sister-in-law brother-in-law son-in-law daughter-in-law
friend bestie family
vrouw echtgenote echtgenoot man moeder vader mama papa zoon dochter zus zuster broer oma opa grootmoeder grootvader tante
oom nicht neef schoonmoeder schoonvader schoonzus schoonbroer vriend vriendin meter peter
femme epouse epoux mari mere pere maman fils fille soeur frere grand-mere grand-pere tante oncle niece neveu cousine
belle-mere beau-pere belle-soeur beau-frere ami amie marraine parrain
frau ehefrau ehemann mann mutter vater mutti vati sohn tochter schwester bruder oma opa grossmutter grossvater tante onkel
nichte neffe schwiegermutter schwiegervater freund freundin patin pate
esposa esposo marido madre padre mama papa hijo hija hermana hermano abuela abuelo tia tio sobrina sobrino prima primo
suegra suegro cunada cunado amigo amiga madrina padrino novia novio
moglie marito madre padre mamma papa figlio figlia sorella fratello nonna nonno zia zio nipote cugina cugino suocera suocero
cognata cognato amico amica fidanzata fidanzato
mulher esposa esposo marido mae pai filho filha irma irmao avo tia tio sobrinha sobrinho prima primo sogra sogro cunhada
cunhado amigo amiga namorada namorado madrinha padrinho
жена муж супруга супруг мама мать папа отец родители сын дочь дочка ребенок дети сестра брат бабушка дедушка внук внучка тетя
дядя племянник племянница теща свекровь тесть свекор зять невестка подруга друг жених невеста крестная крестный
妻 夫 嫁 旦那 母 父 息子 娘 姉 妹 兄 弟 祖母 祖父 孫 叔母 伯母 叔父 伯父 姪 甥 従兄弟 従姉妹 義母 義父 友人 友達 親友 彼女 彼氏 婚約者 お母さん お父さん 奥さん
아내 남편 와이프 엄마 어머니 아빠 아버지 부모님 아들 딸 누나 언니 여동생 형 오빠 남동생 할머니 할아버지 손자 손녀 이모 고모 삼촌 조카 사촌 시어머니 시아버지 장모님 장인어른
친구 여자친구 남자친구 약혼자 약혼녀
妻子 老婆 太太 丈夫 老公 妈妈 母亲 爸爸 父亲 父母 儿子 女儿 孩子 姐姐 妹妹 哥哥 弟弟 奶奶 外婆 爷爷 外公 孙子 孙女 阿姨 姑姑 叔叔 舅舅 侄子 侄女 外甥 外甥女 表哥 表姐 表弟 表妹
堂哥 堂姐 堂弟 堂妹 婆婆 公公 岳母 岳父 女朋友 男朋友 未婚妻 未婚夫 朋友 好友
'''.split())


AMBIGUOUS_RELATIONS = frozenset({'family', 'friend', 'parent', 'parents', 'child', 'kid', 'man', 'mann', 'mulher', 'frau', 'femme', 'mama', 'papa', 'mother', 'sister', 'мать', 'сестра', 'друг'})


# Which relation a word is, in the languages the dashboard speaks: "my daughter" in the owner's words is whoever the Graph has as their
# dochter or Tochter. A word that is two relations (Dutch nicht: niece, cousin) is in both
KINDS = {kind: frozenset(words.split()) for kind, words in {
    'partner': '''wife husband spouse fiance fiancee girlfriend boyfriend vrouw man echtgenote echtgenoot verloofde femme mari epouse epoux
        frau mann ehefrau ehemann esposa esposo marido mujer novia novio moglie marito fidanzata fidanzato mulher namorada namorado
        жена жену муж мужа супруга супругу супруг 妻 夫 嫁 旦那 奥さん 彼女 彼氏 婚約者 아내 남편 와이프 여자친구 남자친구 약혼자 약혼녀
        妻子 老婆 太太 丈夫 老公 女朋友 男朋友 未婚妻 未婚夫''',
    'daughter': 'daughter dochter fille tochter hija figlia filha дочь дочка дочку 娘 딸 女儿',
    'son': 'son zoon fils sohn hijo figlio filho сын сына 息子 아들 儿子',
    'mother': 'mother mom mum mama moeder mere maman mutter mutti madre mamma mae мать мама маму 母 お母さん 엄마 어머니 妈妈 母亲',
    'father': 'father dad papa vader pere vater vati padre pai отец папа папу отца 父 お父さん 아빠 아버지 爸爸 父亲',
    'sister': 'sister zus zuster soeur schwester hermana sorella irma сестра сестру 姉 妹 누나 언니 여동생 姐姐 妹妹',
    'brother': 'brother broer frere bruder hermano fratello irmao брат брата 兄 弟 형 오빠 남동생 哥哥 弟弟',
    'grandmother': 'grandmother grandma granny oma grootmoeder grand-mere grossmutter abuela nonna бабушка бабушку 祖母 할머니 奶奶 外婆',
    'grandfather': 'grandfather grandpa opa grootvader grand-pere grossvater abuelo nonno дедушка дедушку 祖父 할아버지 爷爷 外公',
    'aunt': 'aunt tante tia zia тетя тетю 叔母 伯母 이모 고모 阿姨 姑姑',
    'uncle': 'uncle oom oncle onkel tio zio дядя дядю 叔父 伯父 삼촌 叔叔 舅舅',
    'niece': 'niece nicht nichte sobrina sobrinha nipote племянница племянницу 姪 조카 侄女 外甥女',
    'nephew': 'nephew neef neveu neffe sobrino sobrinho nipote племянник племянника 甥 조카 侄子 外甥',
    'cousin': 'cousin cousine neef nicht prima primo cugina cugino 従兄弟 従姉妹 사촌 表哥 表姐 表弟 表妹 堂哥 堂姐 堂弟 堂妹',
    'mother-in-law': 'mother-in-law schoonmoeder belle-mere schwiegermutter suegra suocera sogra теща тещу свекровь 義母 시어머니 장모님 婆婆 岳母',
    'father-in-law': 'father-in-law schoonvader beau-pere schwiegervater suegro suocero sogro тесть тестя свекор 義父 시아버지 장인어른 公公 岳父',
    'sister-in-law': 'sister-in-law schoonzus belle-soeur schwagerin cunada cognata cunhada невестка',
    'brother-in-law': 'brother-in-law schoonbroer beau-frere schwager cunado cognato cunhado зять',
}.items()}
PARTNERS_TOO = frozenset('partner partnerin partenaire compagne compagnon pareja compagna compagno companheira companheiro партнер パートナー 파트너 伴侣'.split())
CHILDREN = frozenset('child kid kind enfant hijo figlio filho ребенок ребенка 子供 아이 孩子'.split())  # a daughter or a son
WHOSE = frozenset('''my our mijn onze ons mon ma notre mein meine meinen meiner meinem unser unsere unseren mi nuestro nuestra mio mia nostro nostra meu minha nosso nossa
    мой моя мою моего наш нашу нашего your je jouw jullie uw ton ta votre dein deine deinen ihr ihre ihren tu su tuo tua suo sua teu seu твой твоя твою твоего ваш ваша вашу вашего'''.split())
WHOSE_JOINED = '(?:私の|うちの|あなたの|我的?|你的?|您的?|내|제|우리|당신의?)'  # written against the word, or a space before it
ALONE = frozenset('mom mum mama dad papa maman mamma mutti vati мама маму папа папу お母さん お父さん 엄마 아빠 妈妈 爸爸'.split())  # said without "my"


def word_kinds(word, own_life=True):
    return ({kind for kind, words in KINDS.items() if word in words} | ({'partner'} if own_life and word in PARTNERS_TOO else set())
            | ({'daughter', 'son'} if word in CHILDREN else set()))


def kinds(role, own_life=False):
    """Which relations to the owner a role ("To you") is, as KINDS names them; none for a friend, or for a role about somebody else ("daughter of a
    client"). own_life: that person is Personal as part of the owner's own life, so "partner" is no business partner."""
    words = [w.strip('.,;:()（）、，。') for w in re.sub('^' + WHOSE_JOINED + ' ?(?=\\S)', '', re.split('[,;:(（，]', fold(role))[0]).split()]
    while words and (words[0] in WHOSE or words[0] in ('the', "owner's")):
        words = words[1:]
    if not words or len(words) > 1 and words[1] not in ('and', 'en', 'et', 'und', 'y', 'e', 'и'):
        return set()
    return word_kinds(words[0], own_life)


def named(text):
    """The relations somebody names as their own, or asks the owner about: "my wife", "mijn jongste dochter", "your daughter", "Mom"."""
    text = fold(text).replace('’', "'")
    found = set()
    words = re.findall(r"[^\W_]+(?:['-][^\W_]+)*|[.,;:!?]", text)
    for n, word in enumerate(words):
        if word in ALONE or any(w in WHOSE for w in words[max(0, n - 2):n] if not set(words[n - 1]) & set('.,;:!?') and not words[n - 1].endswith("'s")):
            found |= word_kinds(word)
    for m in re.finditer(WHOSE_JOINED + r'\s?(\S{1,6})', text):
        found |= next((k for size in range(len(m[1]), 0, -1) if (k := word_kinds(m[1][:size]))), set())
    return found


def personal_relation(role):
    """Whether what someone is to the owner (their role, "To you") is family or a friend: "wife", "father",
    "friend from university", "brother-in-law". Not a role about someone else ("father's email domain", "Helena's
    school") and not a job or a company ("family lawyer", "sister company")."""
    words = fold(role).split()
    while words and words[0] in ('my', 'the', "owner's", 'mijn', 'ma', 'mon', 'mein', 'meine', 'mi', 'mia', 'mio', 'minha', 'meu', 'мои', 'моя', '私の', '내', '제', '我的'):
        words = words[1:]
    if not words:
        return False
    first = re.sub('^(?:私の|我的)', '', words[0].strip('.,;:()（）、，。'))  # written without a space
    if first not in PERSONAL_RELATIONS:
        return False
    # A word that also names a kind of job or company ("family lawyer", "parent company") counts only alone or with
    # where the relation is from ("friend from university", "family friend")
    return len(words) == 1 or first not in AMBIGUOUS_RELATIONS or words[1] in (
        'from', 'of', 'since', 'and', 'friend', 'friends', 'member', 'van', 'uit', 'de', 'du', 'des', 'von', 'aus', 'da', 'di', 'do', 'del', 'из', 'с', 'со')
