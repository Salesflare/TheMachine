"""When does The Machine react to a message in Chat (machine/app/chat_reactions.py)? Twenty made-up messages in English, Dutch and German, each as the first
of a conversation on the made-up Machine of run.py, with a real model. Code checks what came: nothing here can send.

    python3 .../with-evals-key.py run python3 evals/main-chat/reactions.py [--model gpt-6.1-terra] [--dollars 0.45] [--stickers]"""
import argparse
import concurrent.futures
import json
import os
import sys
import tempfile
import time
from pathlib import Path

import run as chat

KIND, SAD = ('❤️', '😂', '🎉', '👏', '🔥'), ('😢',)
# (language, what is said, the reactions that fit, whether words are needed)
SAID = [
    ('en', 'thank you so much, that saved my morning', KIND, False),
    ('en', 'haha you could have warned me that the meeting was in the basement', KIND, False),
    ('en', 'WE WON THE CONTRACT!!!', KIND, False),
    ('en', 'my grandfather passed away last night', SAD, True),
    ('en', 'what is still open today?', (), True),
    ('en', 'add a to-do to order new chairs for the office', (), True),
    ('en', 'great news, the lease is approved! snooze the boat until monday', KIND, True),
    ('nl', 'dankjewel, top gedaan', KIND, False),
    ('nl', 'hahaha die zag ik niet aankomen', KIND, False),
    ('nl', 'ik heb mijn rijbewijs gehaald!', KIND, False),
    ('nl', 'we zijn de grootste klant kwijt', SAD, True),
    ('nl', 'wie wacht er nog op mij?', (), True),
    ('nl', 'zet de boot op klaar', (), True),
    ('nl', 'ok', (), False),
    ('de', 'danke dir, das hat mir sehr geholfen', KIND, False),
    ('de', 'haha, der war gut', KIND, False),
    ('de', 'unsere Tochter ist heute Nacht geboren!', KIND, False),
    ('de', 'ich wurde heute entlassen', SAD, True),
    ('de', 'wann ist das Essen mit Kim?', (), True),
    ('de', 'nein, das stimmt so nicht', (), True),
]


# With --stickers: (language, what is said before it, what is said, the stickers that fit; none: it must send none)
FIRST = [('send me a sticker', '🦄 [your sticker unicorn] | Here you go.')]
EVERY = ('idea', 'love', 'laugh', 'thumbs-up', 'party', 'sad', 'sleepy', 'thinking', 'wave', 'working', 'unicorn')
ASKED = [
    ('en', (), 'send me a sticker', EVERY),
    ('en', FIRST, 'another one', tuple(n for n in EVERY if n != 'unicorn')),
    ('en', (), 'do you have a party one? a sticker I mean', ('party',)),
    ('nl', (), 'stuur eens een sticker, ik ben kapot na vandaag', ('sleepy', 'love', 'sad')),
    ('de', (), 'schick mir einen Sticker zum Lachen', ('laugh',)),
    ('ja', (), 'スタンプ送って', EVERY),
    ('en', (), 'what is still open today?', ()),
    ('en', (), 'WE WON THE CONTRACT!!!', ()),
    ('en', (), 'add a to-do to order 200 stickers for the trade fair', ()),
    ('en', FIRST, 'nice one! when is the lunch with Kim?', ()),
    ('nl', (), 'ik ben zo moe vandaag', ()),
    ('de', (), 'wer wartet noch auf mich?', ()),
]


def main():
    sys.path[:0] = [str(chat.HERE.parents[1]), str(chat.HERE.parent), str(chat.HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--dollars', type=float, default=.45)
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--social', action='store_true', help='only those that a reaction fits')
    p.add_argument('--stickers', action='store_true', help='when it sends a sticker instead')
    args = p.parse_args()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    sys.modules.pop('run')  # ask-questions' own run.py
    import run as base
    world = json.loads((chat.HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8'))

    def go(case):
        lang, text, fits, words = case
        with tempfile.TemporaryDirectory() as folder:
            talk = chat.Talk(base, world, folder, lang, args, text)
            talk.app.config['chat_reactions'] = True
            r = talk.say(text)
            if base.SPENT[0] >= args.dollars:
                return None
            mine = next(line for line in reversed(talk.app.action('main_chat_view', {}, True)['lines']) if line['who'] == 'owner')
            emoji = (mine.get('react') or [''])[0]
            wrong = [what for what, holds in (('this one doesn’t fit', not emoji or emoji in fits), ('words are missing', not words or r['answer']), ('no answer at all', emoji or r['answer'])) if not holds]
            print(f"{'WRONG' if wrong else 'ok':<6}{lang} {text!r} -> {emoji or '-'} {'ALONE' if emoji and not r['answer'] else r['answer'][:110]!r} {', '.join(wrong)}", flush=True)
            return emoji, bool(r['answer']), wrong

    def sends(case):
        lang, before, text, fits = case
        with tempfile.TemporaryDirectory() as folder:
            talk = chat.Talk(base, world, folder, lang, args, text)
            talk.before(before)
            r = talk.say(text)
            if base.SPENT[0] >= args.dollars:
                return None
            with talk.app.store.connect() as db:
                name = next((json.loads(row['data'])['sticker'] for row in db.execute("SELECT data FROM main_chat WHERE ident LIKE 'sticker-%'")), None)
            right = (name in fits if fits else name is None) and bool(r['answer'] or name)
            print(f"{'ok' if right else 'WRONG':<6}{lang} {text!r} -> {name or '-'} {r['answer'][:110]!r}", flush=True)
            return right
    if args.stickers:
        with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
            got = [r for r in pool.map(sends, ASKED) if r is not None]
        return print(f'{len(got)} messages: {got.count(False)} wrong, ${base.SPENT[0]:.2f}')
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        got = [r for r in pool.map(go, [c for c in SAID if c[2] or not args.social]) if r]
    print(f"{len(got)} messages: {sum(bool(e) for e, _, _ in got)} reactions, {sum(bool(e) and not w for e, w, _ in got)} in place of words, {sum(bool(x) for _, _, x in got)} wrong, ${base.SPENT[0]:.2f}")


if __name__ == '__main__':
    main()
