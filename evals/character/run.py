"""The Machine's character (machine/prompts/character.py) next to the version without it: the chats of cases.json with a made-up owner, through the
real tool loop and Ask, answered by the code of --root and by this one, then compared blind by a second model. Nothing is sent.

    python3 .../with-evals-key.py run python3 evals/character/run.py answer --model <model> [--root <older checkout>] [--only en-] --out new.json
    python3 .../with-evals-key.py run python3 evals/character/run.py compare --model <judge> old.json new.json

One checkout per process: `answer` twice, once with --root. A few tools instead of all, the same ones on both sides.

--voice codex: the same chats as Talk through Codex asks them of Chat; --voice live: as GPT-Live's own voice would say it, written by the model that is told what the voice is told.
With --delivery as `talk_delivery` has it. live gets what there is to tell from --given (the answers of a codex run) or the case's own `given`. Written words: no pause or tone shows here."""
import argparse
import concurrent.futures
import inspect
import json
import re
import statistics
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = {'ask', 'list_todos', 'list_promises', 'list_events', 'mark_done', 'create_todo'}
JUDGE = '''You compare two replies, A and B, of an assistant to its owner {place}. Today is Monday November 9, 2026. What a right reply says: {ref}
Earlier in the chat: {before}
The owner: {q}
A: {a}
B: {b}

Reply with one JSON object: {"right": [A, B], "joke": [A, B], "wrong": [A, B], "fluent": [A, B], "nicer": "A" or "B" or "same", "why": "a few words"}
Each pair is true or false for A and for B.
- right: it gives the main point of what a right reply says, in the owner's language, and nothing that contradicts it. For a list of to-dos, naming most of them is enough.
- joke: it has a joke, a tease or a playful remark. A warm or kind word, or a sorry, is none.
- wrong: it makes something up (a fact, an event, a feeling presented as something that happened), flatters, teases somebody else, or adds an idle remark after the answer.
- fluent: it sounds like somebody from there wrote it in that language, not translated or stiff.
- nicer: which one you would rather get from a friend who is good at this, in this moment.'''


def answer(args):
    sys.path[:0] = [str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    sys.path.insert(0, args.root)
    import run as base
    import os
    os.environ['TZ'] = 'UTC'
    time.tzset()
    from machine import ai_access, owner_tools
    from machine.bot import run as bot
    from machine.search import ask as search_ask
    if args.voice:
        from machine import gpt_live
        from machine.app import talk_codex
    search_ask.limited = lambda now=None: False
    listed = owner_tools.listed
    owner_tools.listed = lambda config: [t for t in listed(config) if t['name'] in TOOLS]
    mine = json.loads((HERE / 'cases.json').read_text(encoding='utf-8'))
    world = json.loads((HERE.parent / 'ask-questions' / 'cases-9.json').read_text(encoding='utf-8'))
    world['messages'] += mine['messages']
    if args.character:  # another wording, in a file
        from machine.prompts import character
        character.OWN = Path(args.character).read_text(encoding='utf-8').strip()
    cases = [c for c in (json.loads((HERE / args.cases).read_text(encoding='utf-8')) if args.cases else mine)['cases'] if re.search(args.only, c['id'])]
    given = {g['id']: g['answer'] for g in json.loads(Path(args.given).read_text(encoding='utf-8'))} if args.given else {}
    knows = 'readers' in inspect.signature(owner_tools.ask).parameters

    def voice(case):
        tell = case.get('given') or (given.get(case['id'], '') if case['kind'] != 'talk' else '')
        call = '\n'.join([f'They: {q}\nYou: {a}' for q, a in case.get('before', ())] + [f"They: {case['q']}", *([f'(The backend has answered: {tell})'] if tell else [])])
        told = gpt_live.instructions(None, case['lang'], 'Monday 16:00', 'UTC', [case['lang']], delivery=args.delivery)
        reply = base.ask(f'{told}\n\nThis is that call, written out. Reply with JSON only: {{"say": the words you say now}}.\n{call}', args, args.model, 'low', [])
        try:
            said = json.loads(re.search(r'\{.*\}', reply, re.S)[0])['say']
        except (TypeError, ValueError, KeyError):  # only the words, without the JSON around them
            said = reply.strip()
        return {'id': case['id'], 'answer': said or 'NO ANSWER', **({'given': tell} if tell else {})}

    def one(case, folder):
        if args.voice == 'live':
            return voice(case)
        app, used = base.machine(world, folder, case['lang']), []
        app.config['openclaw_off'] = 'never'
        app.ask_model = lambda config, text: base.ask(text, args, args.model, 'low', used)
        surface = 'voice' if args.voice else case.get('surface', 'telegram')
        more = {'here': [*talk_codex.RULES, *([talk_codex.REMARK] if args.delivery else [])]} if args.voice else {'readers': case.get('readers', '')} if knows else {}
        before = [f"{q} (you answered: {ai_access.untrusted(a, surface)}){owner_tools.rested(case.get('rests'))}" for q, a in case.get('before', ())]
        keys, lines = bot.verdict_lines(None, thread='readers' in case, others=False)
        back = 'what you say back as "answer", in a sentence.' if knows else 'a few words back as "answer".'
        lines = [*lines, 'With is "work", reply with these keys only: no calls and no answer. With "none", add ' + back]
        found = owner_tools.ask(app, surface, case['q'], app.bot_turn, before=before, first=(keys, lines), hand=True, **more)
        return {'id': case['id'], 'answer': found.get('answer') or 'NO ANSWER'}
    with tempfile.TemporaryDirectory() as own:
        for lang in sorted({c['lang'] for c in cases}):
            app = base.machine(world, Path(own), lang)
            for text in mine['todos']:
                app.new_card({'text': text, 'scope': 'work'})
        with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
            got = list(pool.map(lambda c: one(c, Path(own)), cases * args.runs))
    Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(got)} answered by {args.model}, ${base.SPENT[0]:.2f}')


def compare(args):
    sys.path[:0] = [str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    import run as base
    cases = {c['id']: c for c in json.loads((HERE / (args.cases or 'cases.json')).read_text(encoding='utf-8'))['cases']}
    old, new = ({g['id']: g['answer'] for g in json.loads(Path(f).read_text(encoding='utf-8'))} for f in args.files)

    def one(ident):
        case, turned = cases[ident], sum(map(ord, ident)) % 2  # which one is A
        a, b = (new[ident], old[ident]) if turned else (old[ident], new[ident])
        said = JUDGE
        for key, value in {'place': 'on a phone call, spoken' if args.voice else 'in a Slack channel where colleagues read along' if case.get('readers') else 'in their own chat', 'ref': case['ref'], 'before': json.dumps(case.get('before') or 'nothing', ensure_ascii=False),
                           'q': case['q'], 'a': a, 'b': b}.items():
            said = said.replace('{' + key + '}', value)
        try:
            graded = json.loads(re.search(r'\{.*\}', base.ask(said, args, args.model, 'low', []), re.S)[0])
            pairs = {k: graded[k][::-1] if turned else graded[k] for k in ('right', 'joke', 'wrong', 'fluent')}
            nicer = {'A': 'new' if turned else 'old', 'B': 'old' if turned else 'new'}.get(graded['nicer'], 'same')
        except (TypeError, ValueError, KeyError) as error:
            raise SystemExit(f'{ident} was not graded: {error}') from error
        return {'id': ident, 'kind': case['kind'], 'q': case['q'], 'old': old[ident], 'new': new[ident], **pairs, 'nicer': nicer, 'why': graded.get('why')}
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        got = list(pool.map(one, [i for i in cases if i in old and i in new]))
    for g in got:
        flags = [f'{k} {g[k]}' for k in ('right', 'wrong', 'fluent') if g[k] != [k != 'wrong'] * 2] + ['JOKE'] * bool(g['kind'] == 'serious' and g['joke'][1])
        print(f"{g['id']} [{g['nicer']}] {'; '.join(flags)}\n  - {g['q']}\n  old: {g['old']}\n  new: {g['new']}")
    for kind in (*dict.fromkeys(g['kind'] for g in got), ''):
        part = [g for g in got if g['kind'] == kind or not kind]
        if part:
            count = lambda key, n: sum(bool(g[key][n]) for g in part)
            size = lambda key: statistics.mean(len(g[key]) for g in part)
            print(f"{kind or 'all':<8}{len(part):>3}  " + ', '.join(f'{k} {count(k, 0)} -> {count(k, 1)}' for k in ('right', 'joke', 'wrong', 'fluent'))
                  + f", characters {size('old'):.0f} -> {size('new'):.0f}, nicer: " + ', '.join(f"{w} {sum(g['nicer'] == w for g in part)}" for w in ('new', 'same', 'old')))
    print(f'${base.SPENT[0]:.2f}')
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('do', choices=('answer', 'compare'))
    p.add_argument('files', nargs='*')
    p.add_argument('--model', required=True)
    p.add_argument('--root', default=str(HERE.parents[1]))
    p.add_argument('--only', default='')
    p.add_argument('--character', help='a file with another wording of character.OWN')
    p.add_argument('--cases', help='another set beside cases.json, on the same made-up world')
    p.add_argument('--voice', choices=('codex', 'live'), help='as it is said on a call')
    p.add_argument('--delivery', action='store_true', help='with the wording of talk_delivery')
    p.add_argument('--given', help='live: the file with what the backend answered')
    p.add_argument('--runs', type=int, default=1, help='of `answer`: each chat this many times, to see what is chance')
    p.add_argument('--jobs', type=int, default=4)
    p.add_argument('--dollars', type=float, default=.5, help='stop at this much, at list price')
    p.add_argument('--out')
    args = p.parse_args()
    {'answer': answer, 'compare': compare}[args.do](args)


if __name__ == '__main__':
    main()
