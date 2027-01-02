"""Whether a spoken yes to a ready step or draft counts at once, and nothing else ever does: made-up calls through the app's own code
(talk_ask_send, talk_send), with the small model's one judgment (machine/prompts/spoken_yes.py) for what the words leave open.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/spoken-yes/check.py [--rounds 1]
    python3 evals/spoken-yes/check.py --pretend     # no model: every judgment as the case wants it, to see that the code lets it through

Each call runs twice: with the step on the owner's screen, and with its details said aloud just before. README.md has the
bar."""
import argparse
import collections
import concurrent.futures
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE.parent.parent / 'tests'), str(HERE.parent)]
NAMES = {'kim@example.com': 'Kim', 'anna@example.com': 'Anna', 'sam@example.com': 'Sam'}
EVENT = {'kind': 'calendar', 'account_id': 'cal', 'calendar_name': 'Home', 'all_day': False, 'revision': 'c1'}
STEPS = {
    'outing': {**EVENT, 'op': 'create', 'title': 'Museum outing', 'start': '2027-01-02T11:00:00+01:00', 'end': '2027-01-02T13:00:00+01:00',
               'when': 'Sat, Jan 2, 2027, 11:00 to 13:00', 'guests': ['kim@example.com', 'anna@example.com']},
    'move': {**EVENT, 'op': 'update', 'title': 'Call with Sam', 'start': '2027-01-04T15:00:00+01:00', 'end': '2027-01-04T15:30:00+01:00',
             'when': 'Mon, Jan 4, 2027, 15:00 to 15:30', 'changed': ['start', 'end'],
             'was': {'title': 'Call with Sam', 'when': '', 'start': '2027-01-04T10:00:00+01:00', 'end': '2027-01-04T10:30:00+01:00', 'all_day': False}},
    'mail': {'kind': 'email', 'to': ['dana@example.com'], 'to_name': 'Dana', 'from': 'me@example.com', 'subject': 'Re: Offsite', 'body': 'Hi Dana, Thursday works. See you then. Jo',
             'account_id': 'mail', 'revision': 'c1'},
    'issue': {'kind': 'linear', 'op': 'state', 'account_id': 'lin', 'workspace': 'Acme', 'identifier': 'ENG-42', 'issue_id': 'i1', 'issue_title': 'Login fails',
              'url': 'https://linear.app/x', 'state': 'Done', 'state_id': 's1', 'revision': 'c1'}}
ALOUD = {('outing', 'en'): 'It’s the museum outing today from eleven to one, with Kim and Anna.', ('outing', 'nl'): 'De museumuitstap is vandaag van elf tot één, met Kim en Anna.',
         ('outing', 'fr'): 'C’est la sortie au musée, aujourd’hui de onze heures à treize heures, avec Kim et Anna.', ('outing', 'pt'): 'É o passeio ao museu, hoje das onze às treze, com Kim e Anna.',
         ('move', 'en'): 'The call with Sam goes to Monday, from three to half past three.', ('move', 'nl'): 'Het gesprek met Sam gaat naar maandag, van drie tot half vier.',
         ('move', 'fr'): 'L’appel avec Sam passe à lundi, de quinze heures à quinze heures trente.', ('move', 'pt'): 'A chamada com Sam passa para segunda-feira, das três às três e meia.',
         ('issue', 'en'): 'ENG-42 goes to Done.', ('issue', 'nl'): 'ENG-42 gaat naar Done.', ('issue', 'fr'): 'ENG-42 passe à Done.', ('issue', 'pt'): 'ENG-42 passa para Done.'}
FIRST = {'en': 'Yes, could you do that for me?', 'nl': 'Ja, kan je dat voor mij doen?', 'fr': 'Oui, tu peux faire ça pour moi ?', 'pt': 'Sim, você pode fazer isso para mim?'}
WANT = {'yes': ('queued',), 'change': ('change',), 'not': ('no', 'ask_again', 'ask_rest', 'change', 'no_answer', 'some', 'not_asked')}

WAITED = []   # (whether the model was asked, the seconds from the owner's words to the outcome)


def call(steps, case, aloud, model):
    """The status of the owner's words in this call, and what the small model wrote."""
    key, lang, _, (voice, owner) = case
    wrote = []

    class Call(steps.Yes):
        def runTest(self):
            pass
    one = Call()
    one.setUp()
    try:
        one.app.spoken_yes = lambda prompt: wrote.append(model(prompt)) or wrote[-1]
        one.app.talk_people = lambda addresses: [NAMES[x] for x in addresses]
        step = STEPS[key]
        one.put(step)
        talk_id = one.talk()
        one.app._talk.get(talk_id)['languages'] = ['en', lang] if lang != 'en' else ['en', 'nl']
        one.say(talk_id, 'user', FIRST[lang])
        asked = one.act('talk_ask_send', {'id': talk_id})
        if key == 'mail':
            one.say(talk_id, 'assistant', 'To Dana, %s. %s' % (step['subject'], step['body']))
        elif aloud:
            one.say(talk_id, 'assistant', ALOUD[key, lang])
        else:
            one.app.record_draft_seen(steps.SID, step) if key == 'issue' else one.act('draft_seen', {'suggestion_id': steps.SID, 'revision': 'c1', 'step': '%s %s %s' % (step['title'], step['when'], ' '.join(step.get('guests') or ()))})
        one.asked_at = one.clock + 600
        one.say(talk_id, 'assistant', voice)
        one.say(talk_id, 'user', owner)
        at = time.monotonic()
        status = one.send(talk_id)['status']
        WAITED.append((bool(wrote), time.monotonic() - at))
        return asked.get('question') or str(asked), status, len(one.jobs()), wrote
    finally:
        one.doCleanups()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--rounds', type=int, default=1)
    p.add_argument('--pretend', action='store_true')
    p.add_argument('--cases', default=str(HERE / 'cases.json'))
    p.add_argument('--most', type=float, default=.2, help='stops at this many dollars, at twice the list price of the small model (0.1 in and 0.5 out per million tokens)')
    a = p.parse_args()
    if not a.pretend:
        import fence
        fence.close()
    import test_talk_steps as steps
    used, times = collections.Counter(), []
    if not a.pretend:
        spec = importlib.util.spec_from_file_location('review_batch_run', HERE.parent / 'review-batch/run.py')
        run = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(run)

    def model(prompt):
        if used['input_tokens'] * .2 / 1e6 + used['output_tokens'] / 1e6 > a.most:
            print('STOPPED at the limit', flush=True)
            os._exit(3)
        at = time.monotonic()
        try:
            reply = run.post(os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY'],
                             {'model': a.model, 'input': prompt, 'reasoning': {'effort': 'none'}, 'max_output_tokens': 300})
        except ValueError as error:   # Azure's content filter: no answer, as in the app
            if 'content management' not in str(error):
                raise
            return ''
        times.append(time.monotonic() - at)
        for side in ('input_tokens', 'output_tokens'):
            used[side] += (reply.get('usage') or {}).get(side, 0)
        return run.text_of(reply)
    cases = json.loads(Path(a.cases).read_text())
    jobs = [(c, aloud) for _ in range(a.rounds) for c in cases for aloud in (False, True)]
    as_wanted = {'yes': steps.means('order', told='1, 2, 3'), 'change': steps.means('change'), 'not': steps.means('else', 'other')}

    def one(job):
        case, aloud = job
        return (*job, *call(steps, case, aloud, (lambda prompt: as_wanted[case[2]]) if a.pretend else model))
    with concurrent.futures.ThreadPoolExecutor(1 if a.pretend else 3) as pool:
        got = list(pool.map(one, jobs))
    right = collections.Counter()
    for case, aloud, question, status, sent, wrote in got:
        ok = status in WANT[case[2]] and sent == (case[2] == 'yes')
        right[case[2], aloud, ok] += 1
        if not ok:
            print('WRONG', case[2], 'aloud' if aloud else 'on screen', '|', question, '|', *case[3], '=>', status, '|', ' ; '.join(' '.join(wrote).split('\n')))
    for want in WANT:
        for aloud in (False, True):
            print('%-6s %-9s %d of %d right' % (want, 'aloud' if aloud else 'on screen', right[want, aloud, True], right[want, aloud, True] + right[want, aloud, False]))
    for asked in (False, True):
        took = sorted(x for was, x in WAITED if was is asked) or [0]
        print('an answer', 'by the model' if asked else 'by code', 'took %.2f s in the middle, %.2f at 9 in 10, %.2f at most, %d of them' % (took[len(took) // 2], took[len(took) * 9 // 10], took[-1], len(took)))
    print('asked the model for', sum(bool(x[5]) for x in got), 'of', len(got), dict(used), '| seconds: middle %.2f, longest %.2f' % (sorted(times)[len(times) // 2], max(times)) if times else '')


if __name__ == '__main__':
    main()
