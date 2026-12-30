"""Which languages the owner's own messages are in, so a search can be asked in each: words only find words of their own
language. Told by the small words a language can't do without, never by what a message says; by its script where that is
enough. A sample of the newest messages of an area, kept a day: no model, nothing stored.

Off unless `other_languages` is true."""
import collections
import json
import re
import threading

from machine.sources import browser_history
from machine.store import events as event_store, review
from timeutil import now

CONFIG = 'other_languages'
# In a run's start, after what a search for it found already
SEARCH = ('\n\nThe messages here are in {names}, and words only find their own language. What you still miss, search for in each of them in the same turn, '
          'in the words someone writing it in that language would use.')
SAMPLE, CHARS = 400, 600     # the newest messages looked at, and how much of each
LEAST, SHARE, MOST = 5, .04, 3  # a language counts from this many of them and this part of those that could be told; so many are named
HITS, AHEAD = 3, 2           # a message is told by this many different small words, this many more than any other language has
SMALL = {name: frozenset(words.split()) for name, words in {
    'English': 'the and is are was have has not with this that you we they will would for from what when your our it can be been at of to in i do does',
    'Dutch': 'de het een en van ik je jij niet dat dit met voor zijn is was heb heeft hebben wij we ook naar maar op bij nog wel kan er aan om wordt',
    'German': 'der die das und ist nicht ich du sie wir ein eine mit für auf den dem zu haben hat war auch aber noch bei von im am wird sind kann',
    'French': 'le la les et est une des pas je tu nous vous pour avec dans sur que qui du au ce cette sont ont mais aux il elle avez votre',
    'Spanish': 'el la los las y es una no que de con para por se lo está están pero como más mi tu nos muy hay del al ya son tiene',
    'Portuguese': 'o os as e é uma não que de com para por se do da dos das em no na mas como mais meu você está são tem já ao foi',
    'Italian': 'il lo la gli e è una non che di con per si del della dei sono ma come più mi ti ci nel alla ho hai abbiamo questo anche al',
    'Catalan': 'el la els les i és una no que de amb per es del dels però com més meu està són té ja al hem aquest també',
    'Romanian': 'și este nu că de cu pentru la în o un sunt din pe dar mai am ai avem să se ce acum sau fost lui',
    'Swedish': 'och är inte det att en ett jag du vi med för på av har som den till om men kan från var ska när också',
    'Danish': 'og er ikke det at en et jeg du vi med for på af har som den til om men kan fra var skal når også af hvad mig nogle blev meget bliver efter kun',
    'Norwegian': 'og er ikke det at en et jeg du vi med for på av har som den til om men kan fra var skal når også hva meg noen ble mye blir etter bare',
    'Finnish': 'ja on ei että se hän me te ovat oli kun mutta myös tai jos niin minä sinä tämä vielä nyt joka mitä kanssa olen',
    'Polish': 'i jest nie że się na z do to w jak ale czy od za po dla są był mnie jestem już tylko będzie co o ten',
    'Czech': 'a je ne že se na s do to v jak ale jsem jsme pro od za po už jen bude co ten ještě nebo jsou byl si ve',
    'Slovak': 'a je nie že sa na s do to v ako ale som sme pre od za po už len bude čo ten ešte alebo sú bol si vo',
    'Hungarian': 'a az és nem hogy van egy is de ez meg már csak még mert vagy ha itt volt lesz nekem fel el ki azt',
    'Turkish': 've bir bu değil için ile çok var yok ama daha ne mi da de gibi ben sen biz olarak kadar sonra şimdi her',
    'Croatian': 'i je ne da se na s u to kako ali sam smo za od po već samo će što ovaj još ili su bio iz',
    'Lithuanian': 'ir yra ne kad su į iš tai kaip bet aš mes jau tik bus ar dar per nuo buvo ką šis',
    'Latvian': 'un ir nav ka ar uz no tas kā bet es mēs jau tikai būs vai vēl par bija ko šis',
    'Estonian': 'ja on ei et see ma me te aga ka kui või veel nüüd oli mis kes olen juba ainult',
    'Vietnamese': 'và là không của có cho với này đã được một tôi bạn chúng để trong khi nhưng',
    'Indonesian': 'dan yang di ini itu tidak dengan untuk dari saya kami anda ada akan sudah juga ke pada',
    'Russian': 'и не на что в с это как но я мы вы он для от за по уже только будет или есть был',
    'Ukrainian': 'і не на що в з це як але я ми ви він для від за по вже тільки буде або є був',
    'Bulgarian': 'и не на че в с това как но аз ние вие той за от по вече само ще или е беше да се',
}.items()}
# close enough that one is now and then taken for the other: the rarer of them needs a third of the other's
CLOSE = ({'Danish', 'Norwegian', 'Swedish'}, {'Czech', 'Slovak'}, {'Spanish', 'Portuguese', 'Catalan'}, {'Russian', 'Ukrainian', 'Bulgarian'}, {'Croatian', 'Slovak', 'Czech'})
SCRIPTS = (('Greek', '\u0370', '\u03ff'), ('Hebrew', '\u0590', '\u05ff'), ('Arabic', '\u0600', '\u06ff'), ('Hindi', '\u0900', '\u097f'), ('Thai', '\u0e00', '\u0e7f'),
           ('Japanese', '\u3040', '\u30ff'), ('Korean', '\uac00', '\ud7af'), ('Chinese', '\u4e00', '\u9fff'))  # Japanese before Chinese: it has both
WORD = re.compile(r'[^\W\d_]+')
QUOTED = re.compile(r'“[^”]{0,500}”|„[^“”]{0,500}[“”]|«[^»]{0,500}»|"[^"]{0,500}"|‘[^’]{0,500}’|「[^」]{0,500}」|`[^`]{0,500}`|\*\*[^*]{0,500}\*\*|https?://\S+')  # with an end: a text full of opening quotes stays fast
SHORT_ENGLISH = frozenset('the and are have with this that you your they would for from what when our can to does please which who how should could want if these there more with one but than has'.split())  # hardly one is a word of another dashboard language
KEPT, LOCK = {}, threading.Lock()


def told(text):
    """The language of a text, or None when it is too short or could be two."""
    text = str(text or '')[:CHARS].lower()
    for name, first, last in SCRIPTS:
        if sum(first <= c <= last for c in text) >= 4:
            return name
    words = set(WORD.findall(text))
    best = sorted(((len(words & small), name) for name, small in SMALL.items()), reverse=True)
    if best[0][0] < HITS:
        return None
    near = next((c for c in CLOSE if best[0][1] in c and best[1][1] in c), None)
    return best[0][1] if best[0][0] - best[1][0] >= AHEAD or near and best[0][0] > best[1][0] else None


def slipped(text, home):
    """Whether a line of a few words, too short for `told`, is in English while it should be in home ('Dutch'): two small English words, or a plain
    "the", and none of home's own. What is quoted, or a name with a capital ("The Machine"), doesn't count."""
    text = QUOTED.sub(' ', str(text or ''))
    words = set(WORD.findall(text))
    low = {w.lower() for w in words}
    script = next(((first, last) for name, first, last in SCRIPTS if name == home), None)
    if home == 'English' or low & SMALL.get(home, frozenset()) or script and any(script[0] <= c <= script[1] for c in text):
        return False
    return 'the' in words or len(low & SHORT_ENGLISH) >= 2


def strayed(text, right):
    """Whether a short message is in none of these languages ({'English'}): not one of their small words, and two or more of another's."""
    text = QUOTED.sub(' ', str(text or '')[:CHARS])
    words = {w for w in WORD.findall(text.lower()) if len(w) > 1}
    if not right <= SMALL.keys() - {name for name, *_ in SCRIPTS} or any(words & SMALL[name] for name in right):
        return False
    return max(len(words & small) for small in SMALL.values()) >= 2


def written(text):
    """The language someone writes in, what they quote aside; None when it can't be told or their lines are in two."""
    text = QUOTED.sub(' ', str(text or '')[:CHARS])
    lines = set(map(told, text.splitlines())) - {None}
    return told(text) if not lines else lines.pop() if len(lines) == 1 else None


def told_newest(texts):
    """The language of the first of these that can be told; None when none can."""
    return next(filter(None, map(told, texts)), None)


def spoken(texts):
    """The languages these texts are in, most used first, at most MOST; a stray one isn't counted."""
    seen = collections.Counter(filter(None, map(told, texts)))
    total = sum(seen.values())
    for close in CLOSE:
        top = max((seen[n] for n in close), default=0)
        for name in close:
            if seen[name] * 3 < top:
                seen.pop(name, None)
    return [name for name, n in seen.most_common(MOST) if n >= LEAST and n >= SHARE * total]


def of_area(app, side):
    """The languages of the newest messages in an area's accounts (side: App.lookup_side), kept until tomorrow, once
    there are enough of them (a new mailbox still comes in); [] when the setting is off or there is one only."""
    if app.config.get(CONFIG) is not True or not side:
        return []
    accounts = [i for i in side[1] if i in set(browser_history.readable(app.config.get('accounts') or []))]
    key = (str(app.config.get('database')), side[0], json.dumps(sorted(accounts)))
    with LOCK:
        if KEPT.get(key, ('',))[0] == now()[:10]:
            return KEPT[key][1]
    with app.store.connect() as db:
        kept = event_store.message_check(db, app.config, side[2])  # a private or sensitive one tells nobody its language
        rows = db.execute('SELECT * FROM events WHERE history=0 AND deleted=0 AND account_id IN (SELECT value FROM json_each(?)) '
                          'ORDER BY occurred_at DESC LIMIT ?', (json.dumps(accounts), SAMPLE)).fetchall()
        enough = len(rows) >= SAMPLE
        rows = [r for r in rows if not kept(r)]
    found = spoken(r['body'] for r in rows if not review.bulk_kind(r['kind'], json.loads(r['metadata'] or '{}'), r['title']))
    found = found if len(found) > 1 else []
    if enough:
        with LOCK:
            KEPT[key] = (now()[:10], found)
    return found


def named(languages):
    return ' and '.join(filter(None, [', '.join(languages[:-1]), *languages[-1:]]))
