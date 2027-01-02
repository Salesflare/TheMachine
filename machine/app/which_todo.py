"""Whether it is clear which to-do the owner means, by plain code, before Chat's tools change one (machine/app/owner_turn.py). Only for a small model
(App.chat_model_small): asked to "mark the Kim one as done" with two about Kim, GPT-6 Luna marked both. The larger ones ask by themselves.

A word counts when it is in a to-do's title. One that no other open to-do has names it; one that several have names none of them. Without such a word it is
the to-do the chat was last about, or one that the last answer named."""
import re

from machine import ai_access, folding, todo_states

CHANGES = ('mark_done', 'snooze_todo', 'dismiss_todo', 'rename_todo', 'move_todo', 'ask_for_changes', 'answer_todo_question', 'add_todo_context', 'handoff_todo', 'do_todo')
# Words that name nothing, of four letters and more, in the languages of the app that write spaces. Shorter ones only count as a name (Kim) or a number
SMALL = frozenset('''about after also back before could done from have into just last make mark more need next once open only over please remind send snooze some that their them
then there these they this those till todo todos until want what when which will with would your alle deze door gedaan heel klaar maak maar maken markeer mijn naar nog over stuur
voor want weer wordt zijn aber auch dann dass diese dieser eine einen erledigt fertig nach nicht noch oder sich sind über wird aussi avec cette comme dans elle fait faire mais marque
notre pour sans sont sous tout vers votre algo antes como cuando desde esta este esto hacer hasta hecho marca para pero sobre tiene todo alla anche come della delle dopo fatto
nella perché quando questa questo segna sono sulla tutto agora depois essa esse feito fazer isso mais marcar minha quando você было если меня можно надо него отметь после потом
сделай сделано того тоже чтобы этот этого'''.split())
CHANGED = re.compile(r'changed: [^|]{0,700}?\[to-do ([a-f0-9, ]+)\]')  # main_chat.told's: at most ANSWER_CHARS of what changed, and its marks
WORD = re.compile(r'[^\W_]+')
HAN = re.compile(r'[㐀-鿿]+|[ァ-ヶー]+')  # Chinese and Japanese write no spaces: each pair of these characters, never of the hiragana between them
HANGUL = re.compile(r'[가-힣]+')          # Korean glues its particles on: a word's first two


def words(text, title=False):
    out = set()
    for n, w in enumerate(WORD.findall(str(text or ''))):
        if HAN.search(w):
            out |= {run[i:i + 2] for run in HAN.findall(w) for i in range(max(1, len(run) - 1))}
        elif HANGUL.search(w):
            out |= {run[:2] for run in HANGUL.findall(w) if len(run) > 1}
        else:
            word = folding.fold(w)
            if word in SMALL or len(word) < 2:
                continue
            if len(word) > 3 or any(c.isdigit() for c in w) or not title or n and w[:1].isupper():
                out.add(word)
    return out


def named(said, title):
    """The words of a title that were said, also with another ending (boat, boats)."""
    return {t for t in title for s in said if t == s or len(t) > 3 and len(s) > 3 and (t.startswith(s) or s.startswith(t))}


class Sure:
    """owner_tools.ask's `sure`: None, or what the model is told instead of the change."""

    def __init__(self, app, text, card=None, before=()):
        self.app, self.said, self.card = app, words(text), (card or {}).get('id')
        self.last, self.called = str(before[-1]) if before else '', set()  # called: the to-dos this turn is about to change, or did

    def open(self):
        with self.app.store.connect() as db:
            return {r['id']: r['title'] for r in db.execute('SELECT id,title,status FROM suggestions') if r['status'] in todo_states.OPEN}

    def __call__(self, name, args, calls=()):
        if name not in CHANGES:
            return None
        self.called |= {str(c['args'].get('id')) for c in calls if c.get('tool') in CHANGES and isinstance(c.get('args'), dict)}
        return self.why(str(args.get('id')), self.called)

    def goes_on(self):
        """Whether "more" can be about the to-do the chat was last about: not when the last answer had changed several and they name none. "Undo that
        snooze" was given to the draft that had changed along with it."""
        changed = {i for ids in CHANGED.findall(self.last) for i in ids.split(', ')}
        return len(changed) < 2 or bool(self.card) and bool(named(self.said, words(self.open().get(self.card), title=True)))

    def why(self, sid, called=()):
        titles = self.open()
        if sid not in titles or len(titles) < 2:
            return None  # closed, unknown or the only one: the tool's own checks
        found = {i: named(self.said, words(t, title=True)) for i, t in titles.items()}
        alone = {i: {w for w in ws if not any(w in other for j, other in found.items() if j != i)} for i, ws in found.items()}
        if alone[sid]:
            return None
        clear = [i for i, ws in alone.items() if ws and i not in called]  # another one is named, and nothing is done with it
        if not found[sid] and not clear and (sid == self.card or self.shown(sid, titles)):
            return None
        fits = [i for i, ws in found.items() if ws & found[sid]] if found[sid] else clear or [sid]
        return 'Nothing changed: it is not clear which to-do they mean. Change nothing in this turn, and ask them ' + (
            'which one: ' if len(fits) > 1 else 'whether they mean ') + ', '.join(ai_access.untrusted(titles[i][:120], 'messages') for i in fits[:4])

    def shown(self, sid, titles):
        """Whether the last answer named it: its card or link, or a word only its title has."""
        said = words(self.last)
        mine = named(said, words(titles[sid], title=True))
        return sid in self.last or any(not any(w in words(t, title=True) for i, t in titles.items() if i != sid) for w in mine)
