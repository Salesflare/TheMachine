"""The weekly recap's content, plain code over what the Machine keeps (no model): one line on how the week went, at most
LISTED things that need the owner, at most LISTED for next week. Everything else is on the dashboard's own page
(#recap, dashboard/todos-recap.js). recap.py sends it; compose() gives one view and the four renderers write it for Telegram,
a push, an email and the page.

The first line only says what is known: promises kept are those a message or the owner showed kept (promise_log), and
"You were away" needs a week without a visit, a choice or a chat. Nobody is ever said to have gone quiet.

Every line has a kind (KINDS). Its link carries it (#recap:<kind>:<where>), so the dashboard counts which kinds are
opened (tap): counts per week, on this Machine only, for TAP_WEEKS. They decide the order later."""
import datetime as dt
import json
import secrets
from urllib.parse import quote

import i18n
from machine import locale_prefs, names as display_names, notify, todo_states
from machine.app import source_stopped
from machine.app.notifications import done_today
from machine.app.recap import recap_clip, recap_escape, recap_meetings, recap_named, recap_noise
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.graph import core as graph
from machine.learning import team_learnings
from machine.people import bounces
from machine.routines import goals
from machine.runs import activity
from machine.sources.connectors import UNNAMED
from machine.store.first_look import note_recap_taps
from machine.store.profile import recap_day
from timeutil import local_tz, next_work_day, now

LISTED = 3
PAGE_MORE = 9  # what else needs them, on the page
USUAL_WEEKS = 4
KINDS = ('source', 'late', 'due', 'waiting', 'ready', 'goal', 'meeting', 'soon', 'promised', 'theirs', 'page', 'project', 'person', 'share')
TAPS, TAP_WEEKS = 'recap_taps', 4  # the milestone that holds them
BUSY, BUSY_MORE = 1.25, 3  # this much over the usual week, and at least this many to-dos more


def _said(*sentences):
    return ('' if locale_prefs.language() in ('zh-CN', 'ja') else ' ').join(s for s in sentences if s)


def _when(value, tz, today):
    """'Mon 09:30' or 'Mon' for the week ahead, as the owner reads them."""
    if len(str(value)) <= 10:
        return locale_prefs.weekday_name(dt.date.fromisoformat(str(value)))
    at = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00')).astimezone(tz)
    return locale_prefs.weekday_name(at) + ' ' + locale_prefs.clock_text(at)


def _weekday(day):
    t = i18n.t
    return (t('Monday'), t('Tuesday'), t('Wednesday'), t('Thursday'), t('Friday'), t('Saturday'), t('Sunday'))[day.weekday()]


def away(db, since):
    """A week without the owner: no dashboard visit, no choice anywhere and no chat, by someone who was there before."""
    if notify.there_since(db, dt.datetime.fromisoformat(since).timestamp()):
        return False
    used = db.execute('SELECT at FROM milestones WHERE name=?', (activity.USED,)).fetchone()
    return not (used and used[0] >= since[:13]) and notify.there_since(db, 1)


def kept_promises(db, since):
    """Their own promises shown kept this week, by a message or by the owner: never one that only went with its to-do."""
    return db.execute("SELECT count(DISTINCT l.promise_id) FROM promise_log l JOIN promises p ON p.id=l.promise_id "
                      "WHERE l.kind='kept' AND l.at>=? AND p.status='kept' AND p.direction='mine'", (since,)).fetchone()[0]


def _choices(db, config, since, opened, link):
    """What may be asked: busy sources that led to nothing, and to-dos snoozed again and again. At most LISTED, on the page."""
    t = i18n.t
    accounts = config.get('accounts', [])
    names = {x['id']: display_names.account_name(x, accounts, UNNAMED.get(x.get('service'))) for x in accounts}
    # A source or card the owner said Keep to in an earlier recap isn't offered again (a card only until it is snoozed again)
    kept = [dict(r) for r in db.execute("SELECT kind,ref,data,decided_at FROM recap_items WHERE status='kept'")]
    kept_rules = [json.loads(k['data']).get('rule') for k in kept if k['kind'] == 'noise']
    kept_cards = {k['ref']: k['decided_at'] for k in kept if k['kind'] == 'snoozed'}
    snoozed = [dict(r) for r in db.execute(
        "SELECT d.suggestion_id id,count(*) n,max(d.created_at) last FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.choice='snooze' "
        f"AND d.source IN ('telegram','dashboard') AND d.created_at>=? AND s.status IN {todo_states.sql(todo_states.NOT_STARTED)} "
        'GROUP BY d.suggestion_id HAVING n>=2 ORDER BY n DESC,last DESC', (since,))]
    items, mailboxes = [], {a['id'] for a in accounts if a.get('service', 'gmail') in ('gmail', 'outlook', 'imap')}
    busy = [(k, v) for k, v in sorted(recap_noise(db, since).items(), key=lambda kv: -kv[1]['n']) if k[0] and v['n'] >= 20 and v['rule'] not in kept_rules]
    for (account, where), v in busy[:LISTED]:
        note = t('Delivery failures are still noticed.') if account in mailboxes and bounces.system_rule_senders(v['rule']) else ''
        name = names.get(account, account)
        items.append({'kind': 'noise', 'ref': account, 'line': f'{recap_escape(where)} ({recap_escape(name)}): ' + t('{} messages, no to-dos', i18n.Number(v['n'])),
                      'data': {'account': account, 'rule': v['rule'], 'label': f'{where} ({name})', 'title': where, 'where': name,
                               'said': t('{} messages, no to-dos', i18n.Number(v['n'])), 'note': note}})
    for s in snoozed:
        if s['id'] in opened and not (s['id'] in kept_cards and s['last'] <= kept_cards[s['id']]):
            title = opened[s['id']]['title']
            items.append({'kind': 'snoozed', 'ref': s['id'], 'line': link(recap_clip(title), s['id']) + ', ' + t('snoozed {} times', s['n']),
                          'data': {'title': title, 'said': t('snoozed {} times', s['n'])}})
    items = items[:LISTED]
    for n, item in enumerate(items, 1):
        item.update(id='r_' + secrets.token_hex(6), n=n, status='open')
    return items


def compose(store, config, current=None):
    """The week as one view: {span, lead, needs, next, later, rows, quiet, empty, items, nudge}. needs, next and later hold
    {kind, when, text, to, tail}: `to` is where it opens in the dashboard, without the #."""
    t, tz = i18n.t, local_tz()
    current = current or dt.datetime.fromisoformat(now())
    local = current.astimezone(tz)
    today, since = local.date(), (current - dt.timedelta(days=7)).isoformat()
    start = today + dt.timedelta(days=1)  # tomorrow through the same weekday next week
    end = start + dt.timedelta(days=7)
    in_week = lambda d: start.isoformat() <= str(d)[:10] < end.isoformat()  # noqa: E731
    utc = lambda d: dt.datetime.combine(d, dt.time(), tz).astimezone(dt.timezone.utc).isoformat()  # noqa: E731
    root = dashboard_link(config)
    with store.connect() as db:
        done = len(done_today(db, since, current.isoformat()))
        first = db.execute('SELECT min(created_at) FROM suggestions').fetchone()[0]
        found = db.execute('SELECT count(*) FROM suggestions').fetchone()[0]
        weeks = [(current - dt.timedelta(days=7 * k)).isoformat() for k in range(1, USUAL_WEEKS + 2)]
        usual = [len(done_today(db, a, b)) for b, a in zip(weeks, weeks[1:]) if first and first <= a]
        kept, gone = kept_promises(db, since), away(db, since)
        opened = {r['id']: dict(r) for r in db.execute(
            f'SELECT id,title,status,due,event_ids,created_at FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)}')}
        here = {i: c for i, c in opened.items() if c['status'] != 'snoozed'}
        on_event = {}
        for card in opened.values():
            for event in json.loads(card['event_ids']):
                on_event.setdefault(event, card)
        meetings = recap_meetings(db, utc(start), utc(end), on_event, config=config)
        items = _choices(db, config, since, opened,
                         lambda text, card: f'[{recap_escape(text)}]({notify.todo_link(root, card)})' if root else recap_escape(text))
        share = team_learnings.waiting(db)
    promised = [p for p in store.promises(7) if p['state'] in ('open', 'card')]
    needs, listed = [], set()

    def line(kind, text, to, tail='', when=''):
        return {'kind': kind, 'when': when, 'text': recap_clip(text), 'to': to, 'tail': tail}

    def need(kind, text, to, tail='', card=None):
        if card not in listed or not card:
            listed.add(card)
            needs.append(line(kind, text, to, tail))

    def promise(p, words):
        """Its to-do when it has one (what to do), else the promise in words, on its own page."""
        card = opened.get(p.get('suggestion_id'))
        return (card['title'], 'card=' + card['id'], card['id']) if card else (words(p['who'], p['what']), f"promise/{p['id']}", None)

    owed = lambda who, what: t('Promised {}: {}', who, what)  # noqa: E731

    # 1. A source that stopped, their own late promises, what is due, what others owe them, what is ready for their OK
    stopped = []
    try:
        for key, stop in source_stopped.standing(store, config)[0].items():
            stopped.append(min(v['last_success'] for _, _, v in stop))
            need('source', source_stopped.words(stop, config)[0], 'reconnect=' + key)  # since when is in the first line
            if len(stopped) == 1:
                label = source_stopped.called(stop, config)[1]
    except Exception as error:  # noqa: BLE001 - a connection's state never costs the week
        LOG.warning('recap sources error=%s', type(error).__name__)
    mine = sorted((p for p in promised if p['direction'] == 'mine' and p['due']), key=lambda p: p['due'])
    for p in mine:
        if p['due'] < today.isoformat():
            text, to, card = promise(p, owed)
            need('late', text, to, t('promised for {}', recap_day(p['due'])), card)
    for card in sorted((c for c in here.values() if c['due'] and c['due'] <= today.isoformat()), key=lambda c: c['due']):
        need('due', card['title'], 'card=' + card['id'], t('due today') if card['due'] == today.isoformat() else t('was due {}', recap_day(card['due'])), card['id'])
    late_to = lambda p: p['due'] < today.isoformat() if p['due'] else p['check_at'] <= current.isoformat()  # noqa: E731
    for p in sorted((p for p in promised if p['direction'] == 'theirs' and late_to(p)), key=lambda p: p['due'] or '9'):
        text, to, card = promise(p, lambda who, what: t('Still waiting on {}: {}', who, what))
        need('waiting', text, to, t('was due {}', recap_day(p['due'])) if p['due'] else t('since {}', recap_day(p['made_at'])), card)
    prepared = {m['card']['id'] for m in meetings if m['card']}
    for card in sorted((c for c in here.values() if c['status'] == 'prepared' and c['id'] not in prepared), key=lambda c: (c['due'] or '9', c['created_at'])):
        need('ready', card['title'], 'card=' + card['id'],
             t('ready for your OK, due {}', recap_day(card['due'][:10])) if card['due'] else t('ready for your OK'), card['id'])
    nudge = None
    if goals.on(config):  # at most one important goal without to-dos, rarely (goals.neglected)
        try:
            with store.connect() as db:
                goal = goals.neglected(db, config.get('accounts', []), current)
            if goal:
                nudge = goal['id']
                need('goal', t('No to-dos in 3 weeks on your goal: {}', goal['text']), 'learning')
        except Exception as error:  # noqa: BLE001
            LOG.warning('goals recap read error=%s', type(error).__name__)

    # 2. Next week: what has work on it first, then shown in the week's order
    ahead = []
    for m in meetings:
        card = m['card']
        ahead.append((0 if card else 2, dt.datetime.fromisoformat(m['at'].replace('Z', '+00:00')).astimezone(tz).strftime('%Y-%m-%dT%H:%M'),
                      line('meeting', m['title'], 'card=' + card['id'] if card else 'calendar',
                           t('prep ready') if card and card['status'] == 'prepared' else '', _when(m['at'], tz, today))))
    for card in opened.values():
        if card['due'] and in_week(card['due']) and card['id'] not in listed | prepared:
            listed.add(card['id'])
            ahead.append((1, card['due'][:10], line('soon', card['title'], 'card=' + card['id'], '', _when(card['due'][:10], tz, today))))
    same = lambda p, q: q['who'] == p['who'] and q['what'].lower() == p['what'].lower()  # noqa: E731
    for p in promised:
        if p['due'] and in_week(p['due']) and p.get('suggestion_id') not in opened:
            own = p['direction'] == 'mine'
            if own or not any(same(p, q) for q in mine):  # a plan both agreed to shows once
                text, to, _ = promise(p, owed if own else lambda who, what: t('{} said they’d {}', who, what))
                ahead.append((1 if own else 3, p['due'], line('promised' if own else 'theirs', text, to, '', _when(p['due'], tz, today))))
    ahead.sort(key=lambda a: a[:2])
    order = lambda found: [a[2] for a in sorted(found, key=lambda a: a[1])]  # noqa: E731
    following, later = order(ahead[:LISTED]), order(ahead[LISTED:LISTED + PAGE_MORE])

    # 3. How the week went, in one line
    average = round(sum(usual) / len(usual)) if len(usual) > 1 else None
    dones = t('{} to-dos done.', done) if done else ''
    keeps = t('{} promises kept.', kept) if kept else ''
    quiet = not needs and len(ahead) <= 1
    if stopped:
        lead = _said(t('Nothing new came in from {} since {}, so I may have missed things.', label, recap_day(min(stopped))), dones)
    elif first and first >= since:
        lead = _said(t('Your first week: I found {} to-dos for you.', found), dones)
    elif gone:
        back = next_work_day(dt.datetime.combine(start, dt.time(12), tz)).date()
        cannot = sum(1 for c in here.values() if c['due'] and c['due'][:10] < back.isoformat()) \
            + sum(1 for p in mine if p['due'] < back.isoformat() and p.get('suggestion_id') not in here)
        can = sum(1 for c in here.values() if not c['due'] or c['due'][:10] >= back.isoformat())
        lead = (t('You were away: {} to-dos can wait until {}, 1 can’t.', can, _weekday(back)) if can and cannot == 1 else
                t('You were away: {} to-dos can wait until {}, {} can’t.', can, _weekday(back), cannot) if can and cannot else
                t('You were away: {} to-dos can wait until {}.', can, _weekday(back)) if can else
                t('You were away: {} to-dos can’t wait until {}.', cannot, _weekday(back)) if cannot else
                t('You were away, and nothing is waiting for you.'))
    elif average is not None and done >= average * BUSY and done - average >= BUSY_MORE:
        lead = _said(t('A busy week: {} to-dos done, {} more than usual.', done, done - average), keeps)
    elif quiet:
        lead = _said(t('A quiet week: {} to-dos done, and nothing is due or late.', done) if done else t('A quiet week, and nothing is due or late.'), keeps)
    else:
        lead = _said(dones, keeps) or t('No to-dos done this week.')

    # 4. The rest, on the page only
    rows = []
    try:
        with store.connect() as db:
            view = graph.overview(db, LISTED)
    except Exception:  # noqa: BLE001 - no graph yet
        view = {'projects': [], 'new': []}
    entry = lambda kind, title, text, to: {'title': title, 'items': [line(kind, text, to)]}  # noqa: E731
    busier = [p for p in view['projects'] if p['state'] == 'heating up'][:LISTED]
    if busier:
        rows.append({'title': t('Busier projects'), 'items': [line('project', p['name'], 'graph/' + quote(p['id'], safe='')) for p in busier]})
    new = [p for p in view['new'] if recap_named(p)][:LISTED]
    if new and not (first and first >= since):  # in the first week everyone is new
        rows.append({'title': t('New people'), 'items': [line('person', p['name'], 'graph/' + quote(p['id'], safe='')) for p in new]})
    for fleet_id, threads, held, name in shared_week(store):
        rows.append(entry('share', name, t('{} threads shared with your team, {} held back', threads, held), 'shared=' + fleet_id))
    if share:
        rows.append(entry('share', t('For The Machine team'), t('{} learnings to share, if you like', share), 'learning=shared'))
    return {'span': locale_prefs.span_text(dt.datetime.fromisoformat(since).astimezone(tz), local), 'lead': lead, 'needs': needs, 'next': following,
            'later': later, 'rows': rows, 'quiet': quiet, 'empty': quiet and not done and not ahead, 'items': items, 'nudge': nudge}


def shared_week(store):
    """[(Fleet, threads shared this week, held back, its name)] of the Shared Graph (machine/shared_graph/core.py)."""
    with store.connect() as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='fleet_meta'").fetchone():
            return []
        rows = db.execute("SELECT key,value FROM fleet_meta WHERE key LIKE 'graph_week:%'").fetchall()
        directory = db.execute("SELECT value FROM fleet_meta WHERE key='directory'").fetchone() if rows else None
    names = {f.get('id'): f.get('name') for f in (json.loads(directory['value']) or {}).get('fleets', [])} if directory else {}
    out = []
    for row in rows:
        week, fleet_id = json.loads(row['value']) or {}, row['key'].split(':', 1)[1]
        if fleet_id in names and (week.get('threads') or week.get('held')):
            out.append((fleet_id, week.get('threads') or 0, week.get('held') or 0, names[fleet_id] or i18n.t('your team')))
    return out


# -- the same view, written for each place
def _more(view):
    left = max(0, len(view['needs']) - LISTED)
    return i18n.t('{} more need you', left) if left else ''


def _plain(x):
    return (x['when'] + ': ' if x['when'] else '') + x['text'] + (', ' + x['tail'] if x['tail'] else '')


def _next_line(view, linked=_plain):
    """A quiet week's second line."""
    first = view['next'][0] if view['next'] else None
    return i18n.t('Next week: {}', linked({**first, 'when': '', 'tail': first['when']})) if first else i18n.t('Nothing planned for next week so far.')


def telegram_text(view, root):
    """Telegram's markdown. A quiet week is two lines."""
    escape = recap_escape

    def linked(x):
        text = f"[{escape(x['text'])}]({root}#recap:{x['kind']}:{x['to']})" if root and x['to'] else escape(x['text'])
        return (escape(x['when']) + ': ' if x['when'] else '') + text + (', ' + escape(x['tail']) if x['tail'] else '')
    see = f"[{i18n.t('See the whole week')}]({root}#recap)" if root else ''
    if view['quiet']:
        return '\n'.join([escape(view['lead']), (_next_line(view, linked) + ' ' + see).strip()])
    parts = [escape(view['lead'])]
    for title, found in ((i18n.t('Needs you'), view['needs'][:LISTED]), (i18n.t('Next week'), view['next'])):
        if found:
            parts.append('\n'.join(['**' + title + '**', *('• ' + linked(x) for x in found)]))
    if see:
        parts.append(' · '.join(filter(None, (see, _more(view)))))
    return '\n\n'.join(parts)


def push_text(view):
    """The notification under "Your week"."""
    return '\n'.join([view['lead'], *(['• ' + _plain(x) for x in view['needs'][:LISTED]] or [_next_line(view)])])


def mail(view, root):
    """(subject, text) as the control plane's mailer lays it out (its notify_mail.py): the first line is the headline,
    a title with its list, one button. Links stay [words](address)."""
    words = lambda text: text.replace('[', '(').replace(']', ')')  # noqa: E731

    def linked(x):
        text = f"[{words(x['text'])}]({root}#recap:{x['kind']}:{x['to']})" if root and x['to'] else x['text']
        return (x['when'] + ': ' if x['when'] else '') + text + (', ' + x['tail'] if x['tail'] else '')
    parts = [_next_line(view, linked)] if view['quiet'] else [
        '\n'.join([title, *('• ' + linked(x) for x in found)])
        for title, found in ((i18n.t('Needs you'), view['needs'][:LISTED]), (i18n.t('Next week'), view['next'])) if found]
    if not view['quiet'] and _more(view):
        parts.append(_more(view) + '.')
    if root:
        parts.append(i18n.t('See the whole week: {}', root + '#recap'))
    return notify.clip(view['lead'], 150), '\n\n'.join([view['lead'], *parts])


def page(view):
    """What the dashboard's page keeps of it (recaps.page)."""
    more = view['needs'][LISTED:]
    return {'span': view['span'], 'lead': view['lead'], 'needs': view['needs'][:LISTED], 'also': more[:PAGE_MORE], 'left': len(more[PAGE_MORE:]),
            'next': view['next'], 'later': view['later'], 'rows': view['rows']}


# -- which kinds of line are opened
def tap(db, kind, current=None):
    """One opened line, as a count: {week: {kind: n}}, the last TAP_WEEKS weeks. Never which line or when."""
    if kind not in KINDS:
        raise ValueError('Unknown kind of line')
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (TAPS,)).fetchone()
    try:
        counts = dict(json.loads(row[0])) if row else {}
    except (TypeError, ValueError):
        counts = {}
    at = current or dt.datetime.fromisoformat(now())
    week = counts.setdefault(at.astimezone(local_tz()).strftime('%G-W%V'), {})
    week[kind] = int(week.get(kind) or 0) + 1
    counts = {w: counts[w] for w in sorted(counts)[-TAP_WEEKS:]}
    note_recap_taps(db, TAPS, at.isoformat(), counts)
    LOG.info('recap line opened kind=%s this_week=%d', kind, counts[max(counts)][kind])  # counts only, to choose the order by
    return counts
