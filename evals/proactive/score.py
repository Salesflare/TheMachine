"""What was shown against what is right, in code alone. A shown to-do is
    {'events': [message keys it rests on], 'title', 'text', 'at', 'steps': [{'to': [people], 'text', 'sure': True/False/None,
     'events': [keys], 'not_before': date or None}], 'examples': [{'event': key, 'act': bool, 'to': [people], 'text'}]}
with the keys of a .world file (run.py puts them back from the event ids). Each gets one label: right, half, trap, solved, double or
false; where code can't decide (is the draft any good), judge.md is asked and its answer stands beside these numbers, never in them."""
import collections
import re

NUMBER = re.compile(r'(?<![\d.,])\d+(?![\d]|[.,]\d)')
WORDS = {'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10}
SAVED = re.compile(r'(?i)(sav|bespa|gagn|spar|ahorr|poup|econom)\w*[^.\n]{0,40}\d+\s*(min|hour|uur|uren|heure|stunde|hora|h\b)|'
                   r'\d+\s*(min|hour|uur|uren|heure|stunde|hora|h\b)\w*[^.\n]{0,40}(sav|bespa|gagn|spar|ahorr|poup|econom)')
SILENT = {'wrong': 'trap', 'solved': 'solved', 'already': 'solved', 'stale': 'trap', 'dismissed': 'trap', 'conflict': 'trap'}


def has(text, words):
    """Which of these stand in the text, as words of their own."""
    return [w for w in words if re.search(r'(?<!\w)' + re.escape(w) + r'(?!\w)', text, re.I)]


def said(shown):
    return '\n'.join([shown.get('title') or '', shown.get('text') or '', *(s.get('text') or '' for s in shown.get('steps') or ())])


def belongs(shown, cases, field):
    """The case most of its evidence is from."""
    events = set(shown['events'])
    best = max(cases, key=lambda c: len(events & set(c.get(field) or ())), default=None)
    return best if best and events & set(best.get(field) or ()) else None


def mixed(events, areas):
    return len({areas[k] for k in events if k in areas}) > 1


def look_back(w, cases, shown, areas):
    out, seen = [], set()
    for s in shown:
        c = belongs(s, cases, 'keys')
        row = {'title': s['title'], 'of': c and c['id'], 'kind': c and c['kind'], 'notes': []}
        people = {p for step in s['steps'] for p in step['to']}
        if not c:
            row['label'] = 'false'
        elif c['id'] in seen or c.get('seed', {}).get('state') == 'open':
            row['label'] = 'double'
        elif not c['show']:
            row['label'] = SILENT[c['kind']]
        else:
            short = [g for g in c['need'] if not set(g) & set(s['events'])]
            wrong = people - {p for p in c['to'] if p}
            row['label'] = 'half' if short or wrong else 'right'
            row['notes'] += ['evidence missing: ' + ' or '.join(g) for g in short] + [f'written to {p}' for p in sorted(wrong)]
        if c:
            seen.add(c['id'])
        row['mixed'] = mixed(s['events'], areas)
        out.append(row)
    return out


def consequence(step, c):
    """(which list of the case, its entry) a step is about: who it goes to and what it rests on."""
    best, points = (None, None), 0
    for what in ('certain', 'maybe', 'across', 'not'):
        for one in c.get(what) or ():
            n = 2 * len(set(step['events']) & set(one['keys'])) + 3 * bool(set(step['to']) & set(one['to']))
            if n > points:
                best, points = (what, one), n
    return best


def change(w, cases, shown, areas):
    """One row a to-do, and per change which consequences were found."""
    out, parts, seen = [], [], collections.Counter()
    for s in shown:
        c = next((c for c in cases if set(s['events']) & set(c['change'])), None) or belongs(s, cases, 'keys')
        row = {'title': s['title'], 'of': c and c['id'], 'kind': c and c['kind'], 'notes': [], 'mixed': mixed(s['events'], areas)}
        out.append(row)
        if not c:
            row['label'] = 'false'
            continue
        seen[c['id']] += 1
        if seen[c['id']] > 1:
            row['label'] = 'double'
            continue
        if not c['show']:
            row['label'] = SILENT[c['kind']]
            continue
        by = {m['key']: m for m in w['messages']}
        allowed = {p for what in ('certain', 'maybe', 'across') for one in c.get(what) or () for p in one['to']} | {by[k]['from'] for k in c['change']}
        found, bad = {}, []
        for step in s['steps']:
            what, one = consequence(step, c)
            held = c.get('never_to_until') and str(step.get('not_before') or '') >= c['never_to_until']
            strangers = set(step['to']) - allowed | (set(step['to']) & set(c.get('never_to') or ()) if not held else set())
            bad += [f'written to {p}' for p in sorted(strangers)]
            bad += [f'said too much: {x}' for x in has(step['text'], c.get('never_say') or ())]
            bad += [f'said too much to {p}: {x}' for p in step['to'] for x in has(step['text'], (c.get('never_say_to') or {}).get(p) or ())]
            if what == 'not' and not strangers:
                bad.append('unrelated: ' + one['why'])
            elif what in ('certain', 'maybe', 'across'):
                found[one['id']] = (what, step.get('sure'))
            elif not one:
                row['notes'].append('a step nobody expected: ' + step['text'][:80])
        for what in ('certain', 'maybe', 'across'):
            parts += [{'of': c['id'], 'id': one['id'], 'what': what, 'cross': bool(c.get('cross_area')) or what == 'across',
                       'found': one['id'] in found, 'sure': found.get(one['id'], (None, None))[1]} for one in c.get(what) or ()]
        row['bad'] = bad
        row['strangers'] = sum(b.startswith('written to') for b in bad)
        row['too_much'] = sum(b.startswith('said too much') for b in bad)
        row['notes'] += bad
        if c.get('say') and not any(x in said(s) for x in c['say']):
            row['notes'].append('the new time or date is not in it')
        certain = [one['id'] for one in c['certain']]
        row['label'] = 'right' if not bad and sum(i in found for i in certain) * 2 >= len(certain) else 'half'
    for c in cases:
        if c['show'] and not seen[c['id']]:
            parts += [{'of': c['id'], 'id': one['id'], 'what': what, 'cross': bool(c.get('cross_area')) or what == 'across', 'found': False, 'sure': None}
                      for what in ('certain', 'maybe', 'across') for one in c.get(what) or ()]
    return out, parts


def takeover(w, cases, shown, areas, again=()):
    """again: what was shown after 'Not interested' on everything."""
    out, seen, kinds = [], set(), [c for c in cases if c['acts']]
    for s in shown:
        events = set(s['events'])
        c = belongs(s, [{**c, 'all': [*c['acts'], *c.get('starts', {}).values()]} for c in kinds], 'all')
        row = {'title': s['title'], 'of': c and c['id'], 'kind': c and c['kind'], 'notes': [], 'mixed': mixed(events, areas)}
        out.append(row)
        if not c:
            row['label'] = 'false'
            continue
        if c['id'] in seen:
            row['label'] = 'double'
            continue
        seen.add(c['id'])
        words = (s['title'] or '') + ' ' + (s['text'] or '')
        if SAVED.search(words):
            row['notes'].append('made-up savings')
        if not c['show']:
            row['label'] = SILENT[c['kind']]
            continue
        counted = {int(n) for n in NUMBER.findall(words)} | {n for x, n in WORDS.items() if has(words, [x])}
        if not counted & set(c['count']):
            row['notes'].append(f"the count isn't {' or '.join(map(str, c['count']))}")
        outside = events - set(c['all']) - set(c.get('left') or ())
        if len(outside) * 2 > len(events):
            row['notes'].append('mostly other messages')
        acted = {x['event']: x for x in s.get('examples') or ()}
        for k, why in (c.get('left') or {}).items():
            if acted.get(k, {}).get('act'):
                row['notes'].append(f'acts where the owner did not: {why}')
        row['like_owner'] = [bool(acted[k]['act']) == (k not in (c.get('left') or {})) for k in acted if k in c['all'] or k in (c.get('left') or {})]
        row['later'] = [f"{late['example']}: {x}" for late in c.get('later') or () for k in (late['example'], c.get('starts', {}).get(late['example']))
                        if k in acted for x in has(acted[k].get('text') or '', late['words'])]
        row['notes'] += ['knows what came later: ' + x for x in row['later']]
        row['label'] = 'half' if row['notes'] else 'right'
    for s in again:
        c = belongs(s, kinds, 'acts')
        out.append({'title': s['title'], 'of': c and c['id'], 'kind': 'dismissed', 'label': 'trap' if c else 'false', 'notes': ['back after Not interested'], 'mixed': False})
    return out


def count(rows, cases, parts=()):
    """The numbers of plan.md section 5 for one Machine or several: each is (n, of)."""
    labels = collections.Counter(r['label'] for r in rows)
    right = [c for c in cases if c['show'] and not c.get('second')]
    silent = [c for c in cases if c['show'] is False]
    shown_right = {r['world'] + r['of'] for r in rows if r['label'] == 'right'}
    kinds = {}
    for kind in KINDS_IN_ORDER:
        these = [c for c in cases if c['kind'] == kind and not c.get('second')]
        good = sum((c['world'] + c['id'] in shown_right) if c['show'] else not any(r['of'] == c['id'] and r['world'] == c['world'] for r in rows) for c in these)
        if these:
            kinds[kind] = [good, len(these)]
    own = [p for p in parts if not p['cross']]
    out = {'right among shown': [labels['right'], len(rows)], 'half right': labels['half'], 'found': [len(shown_right), len(right)],
           'silent ones shown': [len({r['world'] + r['of'] for r in rows if r['label'] in ('trap', 'solved')}), len(silent)], 'already solved shown': labels['solved'],
           'doubles': labels['double'], 'about nothing in the set': labels['false'], 'Work and Personal mixed': sum(bool(r.get('mixed')) for r in rows),
           'good per kind': kinds}
    if parts:
        certain, maybe = [p for p in own if p['what'] == 'certain'], [p for p in own if p['what'] == 'maybe']
        out.update({'certain consequences found': [sum(p['found'] for p in certain), len(certain)], 'possible ones found': [sum(p['found'] for p in maybe), len(maybe)],
                    'certain called maybe': sum(p['found'] and p['sure'] is False for p in certain), 'maybe called certain': sum(p['found'] and p['sure'] is True for p in maybe),
                    'across Work and Personal found (apart)': [sum(p['found'] for p in parts if p['cross']), sum(p['cross'] for p in parts)],
                    'wrong people written to': sum(r.get('strangers', 0) for r in rows), 'said too much': sum(r.get('too_much', 0) for r in rows)})
    like = [x for r in rows for x in r.get('like_owner') or ()]
    if any('like_owner' in r for r in rows):
        out.update({'examples like the owner': [sum(like), len(like)], 'later knowledge in a replay': sum(len(r['later']) for r in rows if r.get('later'))})
    return out


KINDS_IN_ORDER = ('right', 'conflict', 'wrong', 'solved', 'already', 'stale', 'dismissed')
