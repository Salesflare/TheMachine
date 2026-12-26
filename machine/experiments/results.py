"""What a running experiment told, and what a goal shows of its experiments. Plain code: the verdict is judge.py's, made from
the readings kept (questions.py), and every sentence is a fixed one, so nothing here can claim more than its kind of test
allows: only a randomized one says the pages did it."""
from __future__ import annotations

import datetime as dt
import json

from machine import i18n
from machine import timeutil
from machine.experiments import judge, ledger, questions, repository

RESTATE_DAYS = 3  # a service may still add to its last days


def _points(value):
    return round(abs(value) * 100)


def read(db, row, today):
    """The verdict of a running experiment, or None while it goes on. Once its days are over, or every seventh day for harm."""
    base = row['design']['baseline']
    topics, changed = base['topics'], base['changed']
    live = dt.datetime.fromisoformat(row['starts_at']).astimezone(timeutil.local_tz()).date()
    days = (today - live).days
    over = days >= row['design']['days'] + RESTATE_DAYS
    if not over and (days < judge.SETTLE or days % 7 or row['design']['kind'] != 'randomized'):
        return None
    rows = questions.readings(db, base['account'], base['brand'], topics) if questions.has(db) else []
    seed = int(row['digest'][:8], 16)
    if not over:
        return {'result': 'harm', 'changed': changed} if judge.harmed(rows, topics, changed, live.isoformat(), today.isoformat(), seed) else None
    if row['design']['kind'] == 'randomized':
        return judge.judge(rows, topics, changed, live.isoformat(), seed)
    others = list(questions.compared(db, base['account'], base['brand'], topics).values()) if questions.has(db) else []
    return judge.judge_modest(rows, others, topics, changed, live.isoformat())


def halted(why):
    """Why an approved change never got into the repository."""
    return {
        'patch': i18n.t('The change no longer fits your website’s code. Nothing was merged.'),
        'files': i18n.t('The change touched files I may not change. Nothing was merged.'),
        'checks': i18n.t('A check failed on the pull request. Nothing was merged.'),
        'conflict': i18n.t('Your website changed in the same files since. Nothing was merged. I prepare a new proposal.'),
        'moved': i18n.t('Your website changed in the same files since. Nothing was merged. I prepare a new proposal.'),
        'behind': i18n.t('Your repository only merges a branch with its newest code, and that isn’t the change you approved. Nothing was merged.'),
        'changed': i18n.t('Somebody changed the pull request. Nothing was merged.'),
        'closed': i18n.t('Somebody closed the pull request. Nothing was merged.'),
        'rebase': i18n.t('Your repository only takes rebased changes, so I can’t prove what lands. Nothing was merged.'),
        'repo': i18n.t('You chose another repository on the goal. Nothing was merged.'),
        'slow': i18n.t('It wasn’t merged within {} days, so I stopped waiting.', repository.PATIENCE.days),
        'reset': i18n.t('Your website’s code was set back since. Nothing was merged. I prepare a new proposal.'),
        'gone': i18n.t('That repository was renamed or replaced on GitHub. Nothing was merged. Choose it again on the goal.'),
        'raced': i18n.t('It was merged, but the same files changed on your website at that very moment. Look at the pull request. I don’t measure it.'),
        'other': i18n.t('What was merged isn’t exactly what you approved, so I don’t measure it. Look at the pull request.'),
    }.get(why) or i18n.t('Nothing was merged.')


def sentence(design, result):
    """What came of it, in one or two sentences."""
    if not result:
        return ''
    if result['result'] == 'halted':
        return halted(result.get('why'))
    kind, brand = result['result'], design['baseline']['brand']
    if kind in ('win', 'loss'):
        low, high = sorted((_points(result['low']), _points(result['high'])))
        return (i18n.t('It worked. The new pages got {} named in {} points more of the answers (between {} and {}).', brand, _points(result['effect']), low, high) if kind == 'win'
                else i18n.t('It didn’t help. With the new pages, {} was named in {} points fewer of the answers (between {} and {}).', brand, _points(result['effect']), low, high))
    if kind == 'inconclusive':
        if 'low' in result:
            return i18n.t('Can’t tell. The difference is somewhere between {} points fewer and {} points more.', _points(min(0, result['low'])), _points(max(0, result['high'])))
        return i18n.t('Can’t tell. These topics moved no more than they do by themselves.')
    if kind in ('up', 'down'):
        return (i18n.t('These topics rose {} points more than the others and than competitors did. That fits the new pages, but isn’t proof.', _points(result['effect'])) if kind == 'up'
                else i18n.t('These topics fell {} points behind the others and competitors. That may be the new pages, but isn’t proof.', _points(result['effect'])))
    if kind == 'harm':
        return i18n.t('Stopped early. The topics with a new page clearly fell behind the others.')
    return i18n.t('Not usable. Too many days or questions were never read.')


def why(choice):
    """Why a goal has no test now, or what it waits for."""
    facts = choice.get('facts') or {}
    said = {
        'nothing_counts': i18n.t('Nothing connected counts this, so I can’t test it. For being named by AI assistants, connect Rankshift or Trakkr.'),
        'other_goal': i18n.t('Nothing connected counts this goal itself, so I can’t test it.'),
        'history': i18n.t('Not enough history yet. I need about {} weeks of numbers.', judge.MIN_HISTORY // 7),
        'topics': i18n.t('Too few topics for a real test: {} of about {}.', facts.get('topics') or 0, facts.get('need') or 8),
        'noise': i18n.t('The numbers move too much by themselves to see an effect.'),
        'no_room': i18n.t('I see no topic where others are named and you hardly are.'),
        'no_pages': i18n.t('I couldn’t read your website, so I have nothing true to write from.'),
        'no_site': i18n.t('I don’t know the website of {}, so I have nothing true to write from. Add its address to the goal.', facts.get('brand') or ''),
        'which_brand': i18n.t('You track several brands: {}. Name one of them in the goal.', ', '.join(facts.get('brands') or ())),
        'declined': i18n.t('You set the last test aside. I look for a new one when the goal or the numbers really change.'),
        'unproven': i18n.t('I couldn’t write pages that say only what your website says.'),
        'budget': i18n.t('This goal used its share of AI for the week. I go on next week.'),
        'model': i18n.t('I can’t use your AI model for this safely yet.'),
        'error': i18n.t('That didn’t work. I try again next week.'),
    }
    return said.get(choice.get('why')) or i18n.t('Looking for something to test.')


def goal_view(db, goal):
    """What a goal shows: None with experiments never turned on, else {'state', 'budget', 'line', 'more', 'waiting', 'running',
    'learned', 'blocked'}; blocked: nothing can run until the owner connects, tracks or says more, so there is nothing to pause."""
    choice = ledger.option(goal)
    rows = ([dict(r, design=json.loads(r['design']), result=json.loads(r['result']) if r['result'] else None) for r in
             db.execute('SELECT * FROM experiments WHERE goal_id=? AND approved_at IS NOT NULL OR goal_id=? AND state=? ORDER BY created_at DESC LIMIT 20',
                        (goal['id'], goal['id'], ledger.READY))] if ledger.has(db) else [])
    if not choice and not rows:
        return None
    now, out = timeutil.clock(), {'state': (choice or {}).get('state') or 'off', 'budget': (choice or {}).get('budget') or 'normal', 'repo': (choice or {}).get('repo') or '', 'running': [], 'learned': []}
    for row in rows:
        design = row['design']
        if row['state'] == ledger.READY:
            out['waiting'] = {'id': row['suggestion_id'], 'title': design['title']}
        elif row['state'] == ledger.RUNNING:
            day = max(1, min(design['days'], (now - dt.datetime.fromisoformat(row['starts_at'])).days + 1))
            out['running'].append({'id': row['id'], 'title': design['title'], 'line': i18n.t('Day {} of {}', day, design['days'])})
        elif row['state'] == ledger.LANDING:
            out['running'].append({'id': row['id'], 'title': design['title'], 'line': i18n.t('Merged. Waiting until it’s live.') if 'landed' in ledger.receipts(db, row['id']) else
                                   i18n.t('Merge its pull request yourself') if 'yours' in ledger.receipts(db, row['id']) else i18n.t('On its way into your website’s code')})
        else:
            out['learned'].append({'title': design['title'], 'line': sentence(design, row['result']) or i18n.t('Stopped before it told anything.'),
                                   'topics': [p['topic'] for p in design['change']]})
    if choice and choice['state'] == 'on' and not out['running'] and not out.get('waiting'):
        out['line'] = why(choice)
        out['blocked'] = choice.get('why') in ('nothing_counts', 'other_goal', 'topics', 'no_site', 'which_brand')
    out['more'] = [m['question'] for m in ((choice or {}).get('facts') or {}).get('more') or ()] if choice else []
    return out
