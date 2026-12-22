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
