"""Who a to-do may invite to an event (machine/sending/calendar_writes.py): only someone the owner gave the address of, a person
of the to-do's own messages, or someone the owner named: by name, by what they are to them ("my daughter"), or with a yes to a question
that named one person. A run gives a name and the app finds the address. Who isn't certain is asked of the owner, all in one question, never
guessed; the owner still sees every name and address before they approve."""
import datetime as dt
import difflib
import json
import re

import timeutil
from machine import mail_senders, relation_words, talk_live, work_or_personal
from machine.people_names import FREEMAIL
from machine.readback import _plain
from machine.sending.calendar_writes import EMAIL

HEADERS = ('from', 'to', 'cc')
SPOKEN_MS = 10 * 60 * 1000   # what was said in Talk this long before a request made there
USUAL, TIMES = 2, 2   # people offered with one press, and how often the owner invited someone to be one of them
BACK, PAST, COMPANY = dt.timedelta(days=365), 3000, 8   # the past events that count; one with more guests says nothing of who they take along
READ = 400   # of somebody's newest messages and meetings, for which address they use
CLOSE = ('faint', 'occasional', 'regular', 'close')   # graph.closeness, from far to near
TURNS = ('but', 'maar', 'aber', 'sondern', 'mais', 'pero', 'sino', 'mas', 'но')   # what comes after one of these has a yes or no of its own
OR = {'or', 'of', 'oder', 'ou', 'o', 'oppure', 'или'}
ONLY_WORDS = {'only', 'alleen', 'enkel', 'nur', 'seulement', 'uniquement', 'solo', 'solamente', 'soltanto', 'apenas', 'somente', 'только', 'just'}
ONLY = re.compile(r'\b(?:only|alleen|enkel|nur|seulement|uniquement|solo|solamente|soltanto|apenas|somente|только)\b|だけ|만(?:\s|$)|只')
NOT = {'not', 'never', 'without', 'except', 'dont', 'remove', 'skip', 'drop', 'exclude', 'uninvite', 'niet', 'geen', 'zonder', 'behalve', 'verwijder', 'nicht', 'kein', 'keine', 'ohne', 'ausser',
       'pas', 'sans', 'sauf', 'enleve', 'retire', 'sin', 'excepto', 'quita', 'non', 'senza', 'tranne', 'togli', 'nao', 'sem', 'exceto', 'tira', 'не', 'без', 'кроме', 'убери'}
NOT_JOINED = re.compile('いらない|除いて|抜きで|呼ばない|빼고|말고|빼줘|不要|别|除了')
LEAVE = re.compile(r'\b(?:leave|take|laat|haal|lass|nimm)\b.*\b(?:out|off|weg|af|eraf|raus|runter)\b')
FORGET = {'forget', 'vergeet', 'vergeten', 'vergiss', 'vergessen', 'oublie', 'oublier', 'olvides', 'olvidar', 'dimenticare', 'esqueca', 'esquecas', 'забудь'}
# A question about who to invite or who somebody is, in the languages the dashboard speaks
ABOUT_GUESTS = re.compile(r'invit|uitnod|nodig|einlad|lade\b|convid|приглас|招待|초대|邀请|guest|gast|gaste|ospit|hospede|гост|mean\b|bedoel|mein(?:st|en|t)\b|gemeint|veux[- ]dire|voulez[- ]dire|'
                          r'parl(?:es|ez)|refier|quier[oe]s? decir|intend|quis(?:er)? dizer|имее|ですか|말씀|指的是|是指|\buse\b|gebruik|nehmen|utilis|\busar?\b|\buso\b|contact|kontakt|contat|contatt|address|adres|indiri|endere|direccion|'
                          r'\badd\b|toevoeg|hinzuf|ajout|anad|aggiung|adicion|which|\bwho\b|\bwie\b|\bwer\b|\bqui\b|\bquien|\bchi\b|\bquem\b|кто')
BUT = {'but', 'maar', 'aber', 'mais', 'pero', 'ma', 'mas', 'но', 'not', 'except', 'behalve', 'ausser', 'sauf', 'salvo', 'instead', 'geen', 'nicht', 'pas'}
CHAT_BEFORE = "SELECT at,text FROM main_chat WHERE who='machine' AND (suggestion_id IS NULL OR suggestion_id=?) AND at<? AND state IS NOT 'gone' ORDER BY id DESC LIMIT 1"
RUN_BEFORE = "SELECT at,text FROM run_turns WHERE role IN ('reply','asked') AND suggestion_id=? AND at<? AND text IS NOT NULL ORDER BY at DESC,id DESC LIMIT 1"


def changes(value, key):
    """The calendar changes in a next action (or a list of them) that name people under this key (guests or remove_guests)."""
    items = value if isinstance(value, list) else [value]
    return [i for i in items if isinstance(i, dict) and i.get('kind') == 'calendar' and isinstance(i.get(key), list) and i[key]]


def _addresses(change, key):
    return [str(g).strip().lower() for g in change.get(key) or ()]


def _ms(stamp):
    return int(dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00')).timestamp() * 1000)


def told(db, suggestion_id, by_talk):
    """What the owner said about this to-do, oldest first, as [(when in ms, text, aloud, 'note' or 'chat')]: a request that came through Talk is in the
    voice model's words (its id starts with one of by_talk), so there only the lines of what the owner said count, for names and never for an address.
    'chat': in Chat, about it or right before they asked."""
    row = db.execute('SELECT owner_words,origin,created_at FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    asked = db.execute("SELECT id,feedback,created_at FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram')", (suggestion_id,)).fetchall()
    notes = [(_ms(d['created_at']), d['feedback'], str(d['id']).startswith(by_talk)) for d in asked]
    if row and row['origin'] == 'owner' and row['owner_words']:
        made = _ms(row['created_at'])
        notes.append((made, row['owner_words'], _has(db, 'talk_lines') and bool(db.execute(
            "SELECT 1 FROM talk_lines WHERE role='user' AND at BETWEEN ? AND ? LIMIT 1", (made - SPOKEN_MS, made)).fetchone())))
    found = [(at, text, False, 'note') for at, text, talked in notes if text and not talked]
    near = lambda at, times: any(t - SPOKEN_MS <= at <= t for t in times)  # noqa: E731
    if _has(db, 'talk_lines'):
        talks = [at for at, _, talked in notes if talked]
        found += [(r['at'], r['text'], True, 'note') for r in db.execute("SELECT text,at,suggestion_id FROM talk_lines WHERE role='user' AND (suggestion_id=? OR at>=?)", (
            suggestion_id, min(talks, default=1 << 62) - SPOKEN_MS)) if r['suggestion_id'] == suggestion_id or near(r['at'], talks)]
    if _has(db, 'main_chat'):
        times = [at for at, _, talked in notes if not talked]
        found += [(at, r['text'], False, 'chat') for r in db.execute("SELECT text,at,suggestion_id FROM main_chat WHERE who='owner' AND via IS NOT 'voice' AND state IS NOT 'gone' "
                  'AND (suggestion_id IS NULL OR suggestion_id=?) ORDER BY id DESC LIMIT 60', (suggestion_id,)) for at in (_ms(r['at']),) if r['suggestion_id'] or near(at, times)]
    return sorted(found, key=lambda x: x[0])


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def _on(db, event_ids):
    """({address: names} on the to-do's messages and meetings, the Graph's people on them)."""
    found = {}
    for (kept,) in db.execute('SELECT e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id', (event_ids,)):
        m = json.loads(kept or '{}')
        people = [p for k in HEADERS for p in mail_senders.addresses(m.get(k))]
        people += [(str(a.get('displayName') or ''), str(a.get('email') or '').lower()) for a in [*(m.get('attendees') or ()), m.get('organizer')] if isinstance(a, dict) and not a.get('resource')]
        people.append(('', str(m.get('contact_email') or '').lower()))
        for name, address in people:
            if EMAIL.fullmatch(address) and not mail_senders.bulk(address) and not mail_senders.relay(address):
                found.setdefault(address, []).extend([name] if name else [])
    return found, set() if not _has(db, 'graph_nodes') else {r[0] for r in db.execute("SELECT g.node_id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE n.kind='person' AND g.direct=1 AND g.probable=0 "
                                             'AND g.event_id IN (SELECT value FROM json_each(?))', (event_ids,))}


def _words(name):
    return re.findall(r"[^\W_]+(?:['-][^\W_]+)*", _plain(name)) if '@' not in str(name) else []


def _person(db, address):
    return [] if not _has(db, 'graph_nodes') else db.execute("SELECT n.id,n.name FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id WHERE i.identifier=? AND n.kind='person'", ('email:' + address,)).fetchall()


def _namesakes(db, address, name, people):
    """The other addresses among these people ({address: names}) that go by a name this one goes by."""
    known = lambda a: {' '.join(_words(n)) for n in (*people.get(a, ()), *(r['name'] for r in _person(db, a)))} - {''}  # noqa: E731
    mine = known(address) | ({' '.join(_words(name))} - {''})
    return {a for a in people if a != address and mine & known(a)}


def _ask_which(name, addresses):
    return ValueError(f'{name} has more than one address: {", ".join(sorted(addresses)[:5])}. Ask the owner which one to take off; never pick one. '
                      'Until then, take nobody of that name off and say so.')


def _yes(text):
    """Whether these words of the owner's are a yes, also one that goes on ("Yes, my daughter"), but not one that turns around ("Yes, but not her")."""
    plain = lambda words: any(talk_live.clear_answer(words, (lang,)) == 'yes' for lang in talk_live.YES)  # noqa: E731
    first, _, rest = str(text or '').strip().partition(',')
    return plain(text) or '?' not in str(text) and plain(first) and not {*talk_live.answer_words(rest)} & (talk_live.NO_START | BUT)


def _no(text):
    return any(talk_live.clear_answer(text, (lang,)) == 'no' for lang in talk_live.YES) and len(_words(text)) < 4


def _asked(text):
    """The question these words of The Machine's end with, or ''."""
    last = (re.split(r'(?<=[.!?])\s+|(?<=[。？！])', str(text or '').strip()) or [''])
    last = [s for s in last if s.strip()][-1:]
    return last[0].strip() if last and re.search('[?？]', last[0]) else ''


def _not_only(words):
    return any(a in NOT and b in ONLY_WORDS for a, b in zip(words, words[1:]))


def _without(words, part, names):
    """Whether these words leave out who they name: "not Ben", "without Ben", "leave Ben out"; not "don't forget Ben" or "not only Ben"."""
    if FORGET & set(words) or _not_only(words):
        return False
    no = any(w == 'no' and (n in names or n.startswith('invit')) for w, n in zip(words, words[1:]))   # Portuguese "no sábado" is no "not"
    return no or bool(NOT & set(words) or LEAVE.search(part) or NOT_JOINED.search(part))


def answered(db, suggestion_id, by_talk):
    """The questions about who to invite to this to-do that the owner's very next words said yes or no to, as [(when in ms, question, yes)], from the
    lines of the talk and the chats, never from what a model says."""
    row = db.execute('SELECT origin,owner_words,created_at FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    notes = [dict(d) for d in db.execute("SELECT id,feedback,created_at FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram')", (suggestion_id,))]
    made = [{'id': '', 'feedback': row['owner_words'], 'created_at': row['created_at']}] if row and row['origin'] == 'owner' and row['owner_words'] else []
    found, times = [], [_ms(n['created_at']) for n in notes + made]
    if _has(db, 'talk_lines'):
        spoken = []
        for r in db.execute('SELECT role,text,at,suggestion_id FROM talk_lines WHERE suggestion_id=? OR at>=? ORDER BY at,id', (suggestion_id, min(times, default=1 << 62) - SPOKEN_MS)):
            if r['suggestion_id'] == suggestion_id or any(t - SPOKEN_MS <= r['at'] <= t for t in times):
                if not spoken or r['role'] != spoken[-1][0]:
                    spoken.append((r['role'], r['at'], []))
                spoken[-1][2].append(r['text'])
        found += [(at, _asked(' '.join(q)), ' '.join(words)) for (who, _, q), (then, at, words) in zip(spoken, spoken[1:]) if who == 'assistant' and then == 'user']
    for note in notes + made:
        if str(note['id']).startswith(by_talk):
            continue
        asks = db.execute('SELECT questions FROM decision_asks WHERE decision_id=?', (note['id'],)).fetchone()
        before = [tuple(r) for table, sql in (('main_chat', CHAT_BEFORE), ('run_turns', RUN_BEFORE)) if _has(db, table) for r in db.execute(sql, (suggestion_id, note['created_at']))]
        question = json.loads(asks['questions'])[-1] if asks and json.loads(asks['questions']) else _asked(max(before)[1]) if before else ''
        found.append((_ms(note['created_at']), question, note['feedback']))
    return [(at, q, yes) for at, q, words in found if ABOUT_GUESTS.search(relation_words.fold(q)) or 0 < len(_words(q)) < 4 for yes in (_yes(words),) if yes or _no(words)]


class _People:
    """Everyone in the Graph, and who the owner meant. close: the Graph's own word for how close somebody is (graph.closeness)."""

    def __init__(self, db, lines, close=None, personal=False, mine=(), around=(), there=()):
        """lines: what the owner said, oldest first, as (text, heard, answer): answer True or False for a question of The Machine's they said yes or no to."""
        self.db, self.close, self.personal, self.mine, self.around, self.there = db, close or (lambda strength: ''), personal, {str(m).lower() for m in mine}, around, set(there)
        self.all = [{**dict(r), 'words': _words(r['name'])} for r in db.execute(
            "SELECT id,name,strength,last_at,json_extract(info,'$.role') role,json_extract(info,'$.org') org FROM graph_nodes WHERE kind='person'")] if _has(db, 'graph_nodes') else []
        self.all = [p for p in self.all if p['words']]
        for p in self.all:
            p['kinds'] = relation_words.kinds(p['role'], self._own_life(p)) if p['role'] else set()
        firsts = {p['words'][0] for p in self.all} | {w[0] for names in around.values() for n in names if (w := _words(n))} if around else {p['words'][0] for p in self.all}
        self.parts, self.only, self.given = [], None, set()
        for text, heard, answer in lines:
            if answer is not None:
                if self._one(text):   # a yes to a question about one person names that person, a no leaves them out
                    found = {m[0].lower().rstrip('.') for m in EMAIL.finditer(text)}
                    self._part(text + ''.join(f" {r['name']}" for a in found for r in _person(db, a)), False, answer, {a for a in found if _person(db, a)})
                continue
            for part in re.split(r'\n+|[.!?;,]+(?=\s|$)|[。！？；，、]|\b(?:%s)\b' % '|'.join(TURNS), relation_words.fold(text)):
                words = _words(re.sub(EMAIL, ' ', part).replace('@', ' '))
                found = {m[0].lower().rstrip('.') for m in EMAIL.finditer(part)}
                if words or found:
                    named = bool(found or firsts & set(words) or relation_words.named(part))
                    self._part(part, heard, not (named and _without(words, part, firsts)), set() if heard else found)
                    if named and self.parts[-1]['yes'] and ONLY.search(part) and not _not_only(words):
                        self.only = len(self.parts) - 1
        kept = [p for p in self.parts if p['yes']]
        self.typed, self.aloud = ('\n'.join(p['text'] for p in kept if p['heard'] is heard) for heard in (False, True))
        self.words, self.said_kinds = ' %s ' % ' '.join(w for p in kept for w in p['words']), {k for p in kept for k in p['kinds']}

    def _part(self, text, heard, yes, addresses):
        words = _words(re.sub(EMAIL, ' ', text).replace('@', ' '))
        self.parts.append({'text': text, 'heard': heard, 'yes': yes, 'words': words, 'kinds': relation_words.named(text), 'addresses': addresses})
        self.given = self.given | addresses if yes else self.given - addresses

    def refused(self, address, p=None, name=''):
        """Whether the owner's latest words about them leave them out: "not Ben", or "only Anna" since."""
        words, latest = p['words'] if p else _words(name), None
        mine = {address, *(self.addresses(p) if p else ())}
        for n, part in enumerate(self.parts):
            said = ' %s ' % ' '.join(part['words'])
            others = [x for x in self.all if words and x['words'][0] == words[0] and x['words'] != words and len(x['words']) > 1]
            by_name = bool(words) and f' {words[0]} ' in said and (f" {' '.join(words)} " in said or not any(f" {' '.join(x['words'])} " in said for x in others))
            by_kind = bool(p and p['kinds'] & part['kinds']) and not any(x['kinds'] & part['kinds'] and f" {x['words'][0]} " in said for x in self.all if x is not p)
            alike = not part['yes'] and bool(words) and any(_sounds(words[0], w) for w in part['words']) and not any(f" {x['words'][0]} " in said for x in self.all)
            if part['addresses'] & ({address} if address in part['addresses'] or not part['yes'] else mine) or not part['addresses'] and (by_name or by_kind or alike):
                latest = n
        return latest is not None and not self.parts[latest]['yes'] or self.only is not None and (latest is None or latest < self.only)

    def _own_life(self, p):
        return relation_words.fold(p['role']).split()[-1:][0] in relation_words.PARTNERS_TOO and work_or_personal.own_life(
            json.loads(self.db.execute('SELECT info FROM graph_nodes WHERE id=?', (p['id'],)).fetchone()['info'] or '{}')) if str(p['role']).strip() else False

    def _one(self, question):
        """Whether a question names exactly one person and no other choice: by a name, what they are to the owner, or an address the Graph has."""
        text, found = re.sub(EMAIL, ' ', question), set()
        raw = re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", text)
        plain = [(_words(re.sub("['’]s$", '', w)) or [''])[0] for w in raw]
        if set(plain) & OR:
            return False
        for strict in (True, False):   # a word that begins the question, or is written small, is a name only when nothing else in it is
            skip = 0
            for n, word in enumerate(plain):
                people = [p for p in self.all if p['words'][0] == word] if n >= skip else []
                if people and (not strict or n and raw[n][:1].isupper()):
                    whole = max((p['words'] for p in people if plain[n:n + len(p['words'])] == p['words']), key=len, default=[word])
                    skip = n + len(whole)
                    found.add(tuple(whole))
            if found:
                break
        found |= {tuple(_words(r['name'])) for m in EMAIL.finditer(question) for r in _person(self.db, m[0].lower())}
        found = {f for f in found if not any(f != g and f == g[:1] for g in found)}   # "Helena, so Helena Vale"
        for kind in relation_words.named(question):
            held = {p['words'][0] for p in self.all if kind in p['kinds']}
            found |= set() if held & {f[0] for f in found} else {(min(held),)} if held else {(kind,)}
        return len(found) == 1

    def addresses(self, p):
        if 'addresses' not in p:
            p['addresses'] = [a for (i,) in self.db.execute("SELECT identifier FROM graph_identifiers WHERE node_id=? AND identifier LIKE 'email:%' ORDER BY identifier", (p['id'],))
                              if EMAIL.fullmatch(a := i[6:].lower()) and a not in self.mine and not mail_senders.bulk(a) and not mail_senders.relay(a)]
        return p['addresses']

    def _org(self, p):
        if not p['org']:
            return ''
        row = self.db.execute('SELECT name FROM graph_nodes WHERE id=?', (p['org'],)).fetchone()
        return (row['name'] if row else str(p['org']).partition(':')[2])[:60]

    def tell(self, p):
        """A person as a question names them: with what they are to the owner, or where they work, or when they were last in touch."""
        what = str(p['role'] or '').strip()[:60] or self._org(p) or (f"last in touch {p['last_at'][:7]}" if p['last_at'] else '')
        return _name(p['name']) + (f' ({what})' if what else '')

    def said(self, p):
        """How surely the owner's words name this person: 3 in full, or by first name with a surname or company; 2 by what they are to them; 1 by first name; 0 not."""
        name, words = p['words'], self.words
        first = f' {name[0]} ' in words
        if len(name) > 1 and f" {' '.join(name)} " in words:
            return 3
        if first and any(len(w) > 2 and f' {w} ' in words for w in (*name[1:], *(w for w in _words(self._org(p).partition('.')[0]) if w != name[0]))):
            return 3
        return 2 if p['kinds'] & self.said_kinds else int(first)

    def _pool(self, people):
        """Everyone the same words of the owner's may mean: these, and who shares the name or the relation they were named by."""
        best = max(map(self.said, people))
        people = [p for p in people if self.said(p) == best]
        kinds = {k for p in people for k in p['kinds'] & self.said_kinds}
        if best == 2:
            held = [p for p in self.all if p['kinds'] & kinds]
            return [p for p in held if f" {p['words'][0]} " in self.words] or held
        firsts = {p['words'][0] for p in people}
        same = [p for p in self.all if p['words'][0] in firsts]
        best = max(map(self.said, same))
        return [p for p in same if self.said(p) == best]

    def _fit(self, pool):
        """Who of them it can be: with an address, or without one but family, or closer to the owner than everyone who has one."""
        able = [p for p in pool if self.addresses(p)]
        far = max((CLOSE.index(c) for p in able if (c := self.close(p['strength'])) in CLOSE), default=-1)
        return [p for p in pool if self.addresses(p) or p['kinds'] or not able or self.close(p['strength']) in CLOSE[far + 1:]]

    def _pick(self, pool):
        """The one of them that it is beyond doubt, or None: family, else who is far closer than the others."""
        fit = self._fit(pool)
        family = [p for p in fit if p['kinds']]
        if len(fit) == 1:
            return fit[0]
        if len(on := [p for p in fit if p['id'] in self.there]) == 1:
            return on[0]
        if family and not self.personal and len(family) < len(fit):   # at work the colleague of that name is as likely
            return None
        if family and len(family) < len(fit) and not self.addresses(family[0]):
            return None
        if len(family) == 1:
            return family[0]
        fit = sorted(family or fit, key=lambda p: -p['strength'])
        return fit[0] if self.addresses(fit[0]) and self.close(fit[0]['strength']) == 'close' and self.close(fit[1]['strength']) in ('occasional', 'faint') else None

    def _alike(self, words):
        return [p for p in self.all if any(_sounds(p['words'][0], w) for w in words) and self.addresses(p)] if words else []

    def _which(self, people):
        people = sorted(people, key=lambda p: (not p['kinds'], -p['strength']))[:4]
        return f'do they mean {self.tell(people[0])}?' if len(people) == 1 else 'which one do they mean: ' + ' or '.join(map(self.tell, people)) + '?'

    def meant(self, people, called='', given=''):
        """(the person these are, None) or (None, what to ask). people: the Graph's for what the model gave, called: the first name in that."""
        if not people or not max(map(self.said, people)):
            heard = {w for p in people for w in _words(self.aloud) if _sounds(w, p['words'][0])} or ({called} if called else set())
            near = self._alike(heard)
            if named := [p for p in near if self.said(p)]:   # "my daughter Elena", or a yes to "Helena?"
                return self.meant(named)
            if near:
                one = self._pick(near)
                return None, self._which([one] if one else near)
            if people:
                return None, f'should {self.tell(people[0])} be invited too?' if len(people) == 1 else self._which(people)
            return None, f'who is {given[:60]}, and what is their email address?'
        pool = self._pool(people)
        who = self._pick(pool)
        if not who or len(people) == 1 and who['id'] != people[0]['id']:
            return None, self._which(self._fit(pool))
        first = who['words'][0]
        if self.said(who) == 1 and not who['kinds'] and self.close(who['strength']) != 'close' and f' {first} ' not in ' %s ' % ' '.join(_words(self.typed)):
            if family := [p for p in self._alike({first}) if p['kinds'] and p['words'][0] != first]:   # heard, and it sounds like somebody far closer
                return None, self._which([*family, who])
        return (who, None) if self.addresses(who) else (None, f"what is {self.tell(who)}'s email address? It isn't known here.")

    def find(self, name):
        """The Graph's people a name, an id or a relation from the model stands for."""
        if found := [p for p in self.all if p['id'] == name]:
            return found, ''
        words = _words(name)
        plain = [w for w in words if not relation_words.word_kinds(w) and w not in relation_words.WHOSE]
        for w in (words, plain):
            if found := w and [p for p in self.all if p['words'] == w or len(w) == 1 and p['words'][0] == w[0]]:
                return found, w[0]
        kinds = {k for w in words for k in relation_words.word_kinds(w)} or relation_words.named(name)
        return [p for p in self.all if p['kinds'] & kinds] if kinds else [], plain[0] if plain else ''

    def address(self, p):
        """Which of somebody's addresses: the one the owner gave, the one on this to-do, the one they were invited at before, the one most used between
        them in the last year, then one that fits a Personal or a Work event."""
        known = self.addresses(p)
        for some in (self.given, self.around):
            if len(hit := [a for a in known if a in some]) == 1:
                return hit[0]
        if len(known) < 2:
            return known[0]
        invited, used, year = {}, dict.fromkeys(known, 0), (timeutil.clock() - dt.timedelta(days=365)).isoformat()
        for r in self.db.execute('SELECT e.kind,e.occurred_at,e.metadata FROM graph_events g JOIN events e ON e.id=g.event_id WHERE g.node_id=? AND e.deleted=0 ORDER BY g.at DESC LIMIT ?', (p['id'], READ)):
            m = json.loads(r['metadata'] or '{}')
            on = {str(a.get('email') or '').lower(): a for a in m.get('attendees') or () if isinstance(a, dict)}
            seen = {a for k in HEADERS for _, a in mail_senders.addresses(m.get(k))} | set(on)
            for a in known:
                if a in on and ((m.get('organizer') or {}).get('self') or on[a].get('responseStatus') == 'accepted'):
                    invited.setdefault(a, r['occurred_at'])
                used[a] += a in seen and str(r['occurred_at']) >= year
        fits = lambda a: (a.rpartition('@')[2] in FREEMAIL) == self.personal  # noqa: E731
        return max(known, key=lambda a: (str(invited.get(a) or ''), used[a], fits(a)))


def _sounds(a, b):
    """Whether two first names sound about the same: Elena and Helena, Cathy and Kathi."""
    def key(word):
        for x, y in (('ph', 'f'), ('ck', 'k'), ('gi', 'j'), ('c', 'k'), ('q', 'k'), ('z', 's'), ('y', 'i'), ('j', 'i'), ('w', 'v'), ('h', '')):
            word = word.replace(x, y)
        return re.sub(r'(.)\1+', r'\1', word)
    a, b = key(a), key(b)
    return len(min(a, b, key=len)) > 1 and (a == b or min(len(a), len(b)) > 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.85)


def _name(name):
    name = ' '.join(str(name or '').replace('<', ' ').replace('>', ' ').split())[:80]
    return '' if '@' in name else name


def resolve(db, event_ids, asked, typed='', aloud='', guests=(), questions=(), close=None, personal=False, mine=(), lines=None):
    """({what the model gave: an address}, {address: name, '' when nobody knows one}, [what to ask the owner], [who they said no to]) for guests given as an address, a name,
    a person's id in the Graph or what they are to the owner. guests: who is on the event already, as [{email, name}]. lines: as _People takes them; else typed, aloud and questions (answered yes)."""
    out, names, asks, gone, (there, people) = {}, {}, [], [], _on(db, event_ids)
    around = {a: list(n) for a, n in there.items()}
    for g in guests:
        around.setdefault(g['email'], []).append(g['name'])
    everyone = _People(db, [(typed, False, None), (aloud, True, None), *((q, False, True) for q in questions)] if lines is None else lines, close, personal, mine, around, people)
    for given in dict.fromkeys(str(a).strip() for a in asked):
        address = next((m[0].lower() for m in EMAIL.finditer(given)), '')
        if not address:
            fits, called = everyone.find(given)
            on = [p for p in fits if p['id'] in people and everyone.addresses(p)]
            written = [a for a, n in there.items() if _words(given) and any(_words(x) == _words(given) or _words(x)[:1] == _words(given) for x in n)]
            sure = max(map(everyone.said, fits), default=0) > 1   # what the owner said in full, or as a relation, goes before who is on the to-do
            if not sure and (len(on) == 1 or not on and len(written) == 1):   # one of this to-do's own people
                address = everyone.address(on[0]) if on else written[0]
            else:
                left = [p for p in fits if not everyone.refused('', p)]
                if fits and not left:
                    gone.append(given)
                    continue
                who, ask = everyone.meant(left, called, given)
                if ask:
                    asks.append(ask)
                    continue
                address = everyone.address(who)
        nodes = _person(db, address)
        name = _name(nodes[0]['name']) if len(nodes) == 1 else ''
        name = name or _name(next(iter(there.get(address) or ()), ''))
        known = [p for p in everyone.all if len(nodes) == 1 and p['id'] == nodes[0]['id']]
        if everyone.refused(address, known[0] if known else None, name):
            gone.append(name or address)
            continue
        first = (known[0]['words'] if known else _words(name))[:1]
        same = [p for p in everyone.all if p['words'][:1] == first and p not in known]
        other = max(map(everyone.said, same), default=0) > max(1, everyone.said(known[0]) if known else 0)   # they said which one of that name, and it's not this one
        if address not in everyone.given and other and not known:
            asks.append(everyone._which([p for p in same if everyone.said(p) > 1]))
            continue
        if address not in everyone.given and (other or address not in there and not (known and known[0]['id'] in people)):
            if not known:
                raise ValueError(f'{address[:80]} is no address the owner gave, and nobody\'s that is known here: never guess one. Give the person\'s name instead, and the app finds the address.')
            who, ask = everyone.meant(known)
            if ask:
                asks.append(ask)
                continue
        if address not in everyone.given and (others := _namesakes(db, address, name, around) - {a for p in known for a in everyone.addresses(p)}):
            asks.append(f'which address of {name or address} is right: {" or ".join(sorted({address, *others})[:4])}?')
            continue
        out[given], names[address] = address, name
    return out, names, list(dict.fromkeys(asks)), gone


def unclear(ready, asks, gone=()):
    """What a run is told when somebody isn't clear yet, or the owner said no to them: the event is ready with the others, and at most one question is left."""
    clear = f'guests {json.dumps(ready)}' if ready else 'no guests'
    no = f'The owner said no to {", ".join(gone)[:200]}. ' if gone else ''
    if not asks:
        return ValueError(f'{no}Save this again with {clear} and the rest as it is.')
    return ValueError(f'{no}Save this again now with {clear} and the rest as it is, and put one question to the owner in needs, naming these people: {" Also: ".join(asks)} '
                      'Say only what you need to know: nothing was refused, and never ask for an address that is known here.')


def certain(db, event_ids, asked, typed='', aloud='', guests=(), **more):
    """{address: name} of who these guests are; ValueError with what to ask the owner when one isn't certain."""
    found, names, asks, gone = resolve(db, event_ids, asked, typed, aloud, guests, **more)
    if asks or gone:
        raise unclear(list(found.values()), asks, gone)
    return names


def _there(db, change):
    """Refuses a new event that is on that calendar already with some of its guests, in words that give the event to add the others to."""
    from machine.sources import calendar  # noqa: PLC0415 - it imports this package
    try:
        start, end = (_ms(change[k]) for k in ('start', 'end'))
    except (KeyError, ValueError):   # all day, or not a time: validate says so; the calendar itself is looked at before it is written
        return
    title, asked = ' '.join(str(change.get('title') or '').split()), set(_addresses(change, 'guests'))
    for row in db.execute("SELECT id,title,metadata FROM events WHERE account_id=? AND kind='calendar.event' AND deleted=0", (str(change.get('calendar')),)):
        if row['title'] != title:
            continue
        m = json.loads(row['metadata'])
        first, last, all_day = calendar.calendar_edit_times(m)
        on = asked & {p['email'] for p in calendar.event_guests(m)}
        if all_day or not on or not first or not last or (_ms(first), _ms(last)) != (start, end):
            continue
        if not (m.get('organizer') or {}).get('self'):
            raise ValueError(f'That event is there already (events id {row["id"]}), with {", ".join(sorted(on))}; someone else organizes it. Offer no second one: tell the owner to ask its organizer.')
        raise ValueError(f'That event is there already (events id {row["id"]}), with {", ".join(sorted(on))}. Offer no second one; '
                         + (f"offer to add the others to it: op 'update', event {row['id']}, guests {json.dumps(sorted(asked - on))}, and say it exists." if asked - on else 'tell the owner everyone is invited already.'))


def _leaving(given, people):
    """Who on an event a name from the model is, as their address; an address as it is."""
    if '@' in given:
        return given.lower()
    words = _words(given)
    found = [a for a, names in people.items() if words and any(_words(n) == words or len(words) == 1 and _words(n)[:1] == words for n in names)]
    if len(found) != 1:
        raise ValueError(f'Ask the owner who {given[:60]} is on that event: ' + (' or '.join(f'{people[a][0]} <{a}>' for a in found) if found else 'nobody there goes by that name') + '. Until then, take nobody off for it.')
    return found[0]


def owner_lines(spoke, answers, own=''):
    """What the owner said and the questions they answered, in the order they came, as _People takes them. own: their newest message in Chat."""
    found = [(at, 1, (text, heard, None)) for at, text, heard, _ in spoke] + [(at, 0, (q, False, yes)) for at, q, yes in answers]
    return [x[2] for x in sorted(found, key=lambda x: x[:2])] + ([(own, False, None)] if own and all(own != text for _, text, _, _ in spoke) else [])


def check(db, suggestion_id, event_ids, value, events, mine, by_talk, own='', close=None, personal=False):
    """The guests a to-do's calendar changes may invite, {address: name}, for calendar_writes.validate; {} when they name nobody. A guest given by
    name becomes the address in value itself. ValueError when the owner has to be asked first: somebody who isn't certain, or an event that is there
    already. own: what the owner typed in their own chat. close, personal: graph.closeness, and whether the to-do is in the owner's own life."""
    invites, removals = changes(value, 'guests'), changes(value, 'remove_guests')
    if not invites and not removals:
        return {}
    own, spoke, names, asks, gone = own or '', told(db, suggestion_id, by_talk), dict.fromkeys(mine, ''), [], []
    lines = owner_lines(spoke, answered(db, suggestion_id, by_talk), own)
    given = {m[0].lower().rstrip('.') for _, text, heard, where in spoke if not heard and where == 'note' for m in EMAIL.finditer(text)} | {m[0].lower().rstrip('.') for m in EMAIL.finditer(own)}
    on = lambda change: (events.get(change['event']) or {}).get('people') or () if isinstance(change.get('event'), int) else ()  # noqa: E731
    for change in invites:
        sure = {str(a).lower() for a in mine} | {p['email'] for p in on(change)}
        asked = [str(g).strip() for g in change['guests']]
        found, called, ask, no = resolve(db, event_ids, [g for g in asked if g.lower() not in sure], guests=on(change), close=close, personal=personal, mine=mine, lines=lines)
        gone += no
        change['guests'] = list(dict.fromkeys(g.lower() if g.lower() in sure else found[g] for g in asked if g.lower() in sure or g in found))
        names |= called
        asks += ask
    if asks or gone:
        raise unclear(list(dict.fromkeys(g for c in invites for g in c['guests'])), list(dict.fromkeys(asks)), list(dict.fromkeys(gone)))
    for change in invites:
        if change.get('op', 'create') == 'create':
            _there(db, change)
    for change in removals:
        people = {p['email']: [p['name']] for p in on(change)}
        change['remove_guests'] = [_leaving(str(g).strip(), people) for g in change['remove_guests']]
        for address in change['remove_guests']:
            if address in people and address not in given and (others := _namesakes(db, address, '', people)):
                raise _ask_which(people[address][0] or address, [address, *others])
    return names


def picked(db, action, edit):
    """For calendar_writes.revise: the names of who the owner picked or typed in the event's form on the to-do, their own dashboard, as
    the Calendar page takes them, and whether they organize the event it changes. None when the form invites nobody new."""
    from machine.sources import calendar  # noqa: PLC0415 - it imports this package
    asked = edit.get('guests') if isinstance(edit, dict) else None
    new = [a for a in _addresses({'guests': asked}, 'guests') if EMAIL.fullmatch(a) and a not in (action.get('guests') or ())] if isinstance(asked, list) else []
    if not new:
        return None
    nodes = {a: _person(db, a) for a in new}
    there = calendar.calendar_write_events(db, [action['event']]).get(action['event'], {}) if action['op'] == 'update' and not action.get('google_calendar') else {}
    return {'names': {a: _name(n[0]['name']) if len(n) == 1 else '' for a, n in nodes.items()}, 'organized': bool(there.get('organized'))}


def field(db, config, able, suggestion_id, revision, calendar_id, owner=(), side=''):
    """The Invite field of a to-do's event: {can: whether that event, on that calendar, can have guests added here, people: usual}.
    able: the calendars that may be written to (connectors.writable_calendars). side: the to-do's (row_sides.todo_side)."""
    import next_actions  # noqa: PLC0415 - it imports this package
    from machine.sources import calendar  # noqa: PLC0415 - the same
    nothing = {'can': False, 'people': []}
    row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    action = next((a for a in next_actions.actions(row['next_action']) if a.get('revision') == revision and a['kind'] == 'calendar'), None) if row else None
    if not action or action['op'] == 'delete':
        return nothing
    at = (calendar_id or action.get('google_calendar') or action['account_id']) if action['op'] == 'create' else action.get('google_calendar') or action['account_id']
    if not any(c['id'] == at and c['invite'] for c in able):
        return nothing
    if action['op'] == 'update':
        event = calendar.calendar_write_events(db, [action['event']]).get(action['event'])
        if not event or not event['organized'] or event['people']:
            return nothing
    personal = {a['id'] for a in config.get('accounts', []) if work_or_personal.account_side(a) == 'personal'}
    mine = at in personal and side == 'personal'
    return {'can': True, 'people': usual(db, sorted(personal), owner) if mine else []}


def usual(db, accounts, owner=(), stamp=None):
    """Who the owner usually takes along to something of their own, at most USUAL, as [{email, name}]: their partner when they said themselves
    who that is, then who they invited most, at least TIMES in the last year, to events they organized on these calendars; never somebody from
    work. Which address is _People's choice, as for a guest named in words. Read from what is there; nothing is kept."""
    from machine.sources import calendar  # noqa: PLC0415 - it imports this package
    stamp, mine = stamp or timeutil.clock(), {str(a).lower() for a in owner}
    everyone = _People(db, (), personal=True, mine=mine)
    holders = {a: p for a, p in _holders(db, everyone).items() if p}
    used, last, events = {}, {}, set()
    for r in db.execute("SELECT id,occurred_at,metadata FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND occurred_at>=? AND occurred_at<? "
                        "AND kind='calendar.event' AND deleted=0 ORDER BY occurred_at DESC LIMIT ?",
                        (json.dumps(list(accounts)), (stamp - BACK).isoformat(), (stamp + BACK).isoformat(), PAST)):
        m = json.loads(r['metadata'] or '{}')
        same = m.get('recurring_event_id') or r['id']  # every Tuesday is one time
        people = {p['email']: p['name'] for p in calendar.event_guests(m)}
        if same in events or not (m.get('organizer') or {}).get('self') or m.get('status') == 'cancelled' or not 0 < len(people) <= COMPANY:
            continue
        events.add(same)
        for who in {holders[a]['id'] if a in holders else a for a in people if EMAIL.fullmatch(a) and a not in mine and not mail_senders.bulk(a) and not mail_senders.relay(a)}:
            used[who] = used.get(who, 0) + 1
        last.update({a: n for a, n in people.items() if a not in last})
    known = {p['id']: p for p in everyone.all}
    found = sorted((who for who, times in used.items() if times >= TIMES and not _works(db, who)), key=lambda who: (-used[who], who))
    if partner := _partner(db, everyone):
        found = [partner, *(who for who in found if who != partner)]
    return [{'email': everyone.address(known[who]), 'name': _name(known[who]['name'])} if who in known else {'email': who, 'name': _name(last.get(who))}
            for who in found if who not in known or everyone.addresses(known[who])][:USUAL]


def _holders(db, everyone):
    """{address: the one person in the Graph who has it, None for more than one}."""
    found, known = {}, {p['id']: p for p in everyone.all}
    for identifier, node in db.execute("SELECT identifier,node_id FROM graph_identifiers WHERE identifier LIKE 'email:%'") if known else ():
        if node in known:
            found[identifier[6:].lower()] = None if identifier[6:].lower() in found else known[node]
    return found


def _works(db, node):
    row = db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone() if _has(db, 'graph_nodes') else None
    return bool(row) and json.loads(row['info'] or '{}').get('side') == 'work'


def _partner(db, everyone):
    """The Graph's person who is the owner's partner by the owner's own words, or None: nobody, or more than one."""
    found = [p['id'] for p in everyone.all if 'partner' in p['kinds'] and json.loads(
        db.execute('SELECT info FROM graph_nodes WHERE id=?', (p['id'],)).fetchone()['info'] or '{}').get('role_by') == 'owner']
    return found[0] if len(found) == 1 else None
