"""What the look back reads besides the conversations it picks itself (machine/routines/look_further.py): matters another part of The Machine
already keeps, with the messages they stand on. Plain code, no model, and nothing new is read or stored:

- refund: money back that Admin read of (machine/admin/rows.py), or an order that was canceled or sent back after it was paid;
- charged: a subscription the owner canceled that took money afterwards (machine/admin/subs.py);
- twice: the running subscriptions side by side, once, so that two for the same thing are seen;
- project: an open project that went quiet longer ago than the weekly check looks (machine/projects/stall.py);
- notice: mail a program sent that names an amount or a day: a refund on its way, something that ends.

Each goes to the small model like any other conversation, which has to quote words that show a reason, and then through the gate. So a quiet project
or an old refund is never a to-do by itself. That a subscription is unused is not told here: no message shows it."""
from __future__ import annotations

import datetime as dt
import heapq
import json
import re

import timeutil
from machine.mail_senders import addresses, automated, bulk, owner_sent
from machine.routines import opportunities

WAIT_DAYS = 14                        # money back gets so long to come in
MOST = {'notice': 400, 'refund': 8, 'charged': 4, 'project': 8}  # of a stretch
LINES = 12                            # running subscriptions side by side
SHOWN = 6
POINTS = {'notice': 3, 'refund': 8, 'charged': 9, 'twice': 9, 'project': 5}  # beside the 0 to 9 of a conversation (look_further._judge)
MONTH = 35
PAGE = 500                            # messages looked at in one read
MAILS = ("SELECT id,kind,title,body,metadata,occurred_at FROM events WHERE account_id=:account AND +kind='gmail.message' AND deleted=0 AND (side IS NULL OR side=:side) "
         'AND occurred_at>=:from_at AND occurred_at<=:at AND (occurred_at,id)>=(:from_at,:from_id) AND (occurred_at,id)<(:at,:last) ORDER BY occurred_at DESC,id DESC')
# A month or a year that is paid for, or a word for what runs on
_MONTHS = '|'.join(sorted((re.escape(m) for m in opportunities.MONTHS if len(m) > 2), key=len, reverse=True))
RUNS_ON = re.compile(rf'(?i)\b(?:{_MONTHS})\.?\s+(?:de\s+)?20\d\d\b|\b(?:subscri\w+|membership|plans?|premium|renew\w*|monthly|yearly|abonn\w+|lidmaatschap|maandelijks\w*|jaarlijks\w*|mitglied\w+|monatlich\w*|jährlich\w*|mensuel\w*|annuel\w*|'
                     r'suscripci\w+|mensual\w*|assinatura|mensalidade|abbonament\w+|mensile|(?:per|a|/|par|pro|al|por) ?(?:month|year|maand|jaar|monat|jahr|mois|an|mes|año|mês|ano|mese|anno))\b')
WHOLE = 150                           # days: only the last stretch is that long
TOLD = {  # what the small model hears of each, beside the messages
    'unknown': 'the owner never wrote to this sender: only something personal that was really meant for the owner. Never an offer, a pitch, an invitation or a request that many got, nor money or a prize out of nowhere',
    'notice': 'an automatic message: "promised" when money or a thing still has to come to the owner, "asked" when the owner has to do something before a day or loses it. Never a receipt, a bill that is paid by itself, or news. One exception, "changed": it charges, or soon will, for a plan, a seat or a membership '
              'that is paid for nothing, as a message beside it shows: it was canceled or was to be stopped, nobody uses it any more, somebody with a seat in it has left, or it does the same as another one that is paid too. Name that message in "with"',
    'refund': 'money back: "promised" when a message says it is still to come',
    'charged': 'a subscription the owner canceled earlier: "changed" when a message charges it all the same',
    'twice': 'running subscriptions, each by its last message. Always answer this one, and begin with "uses", one text that says what each is for, the same words only when one could take the place of the other, such as "E3 file storage, E8 file storage, E9 news": two lessons or two magazines are not the same. '
             'When two have the same use, go on with "reason": "changed", "message" and "quote" of the newest of the two, "value": 2, and "with" naming the other',
    'project': 'a project that went quiet: also "asked" when a decision was left open that somebody waits for'}


def look(db, side, begin, end, accounts, owner, today):
    """[[connection, points, who or what, message ids, which of TOLD]]. accounts: the ids it may read; begin, end, owner, today: as look_further.look."""
    there = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    out = []
    if {'admin_buys', 'admin_contracts', 'admin_papers', 'subs_kept'} <= there:
        out += refunds(db, begin, min(end, _before(today, WAIT_DAYS))) + paid_for(db, begin, end, today)
    if {'projects', 'project_stall_items', 'project_success'} <= there:
        out += projects(db, begin, end)
    out += notices(db, side, begin, end, accounts)
    if (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(begin)).days <= MONTH and end[:10] >= _before(today, 10)[:10]:
        out += receipts(db, side, accounts, _before(today, MONTH + 10), _before(today, -1))
    mine = {r['id']: r['account_id'] for r in db.execute(
        'SELECT id,account_id FROM events WHERE deleted=0 AND (side IS NULL OR side=?) AND account_id IN (SELECT value FROM json_each(?)) AND id IN (SELECT value FROM json_each(?))',
        (side, json.dumps(list(accounts)), json.dumps(sorted({i for _, _, ids in out for i in ids}))))}
    given = []
    for which, who, ids in out:
        ids = [i for i in ids if i in mine]  # Work and Personal never in one turn
        if len(ids) >= (2 if which == 'twice' else 1):
            given.append([mine[ids[-1]], POINTS[which], f'{which}:{who}', ids, which])
    return given


def pages(db, sql, account, begin, end, **given):
    """A connection's messages from `begin` up to `end`, newest first, PAGE looked at in each read: a year of a large mailbox in one go holds the database too long.
    sql: reads what lies between (:from_at,:from_id) and (:at,:last) for :account."""
    at, last = end, 0
    while at:
        first = db.execute('SELECT occurred_at,id FROM events WHERE account_id=? AND occurred_at>=? AND (occurred_at,id)<(?,?) ORDER BY occurred_at DESC,id DESC LIMIT 1 OFFSET ?',
                           (account, begin, at, last, PAGE - 1)).fetchone()
        from_at, from_id = first or (begin, 0)
        yield from db.execute(sql, {**given, 'account': account, 'from_at': from_at, 'from_id': from_id, 'at': at, 'last': last}).fetchall()
        at, last = first or (None, None)


def mails(db, side, accounts, begin, end):
    """The side's mail of these connections, newest first."""
    return heapq.merge(*(pages(db, MAILS, a, begin, end, side=side) for a in accounts), key=lambda r: (r['occurred_at'], r['id']), reverse=True)


def notices(db, side, begin, end, accounts):
    """The latest automatic mail of each sender and subject that names an amount, or a day. What has an unsubscribe link only with an amount and a number of its own."""
    from machine.routines import look_further
    from machine.routines.finding_gate import CODE, all_of
    out, had = [], set()
    for r in mails(db, side, accounts, begin, end):
        meta = json.loads(r['metadata'] or '{}')
        sender = next((a for _, a in addresses(meta.get('from'))), '')
        listed = bool(meta.get('list_unsubscribe') or meta.get('list_id'))
        key = sender, re.sub(r'\W+|\d+', ' ', str(r['title'] or '')).casefold()
        if key in had or not (listed or automated(meta) or bulk(sender)) or owner_sent(meta) or set(meta.get('labels') or ()) & {'SPAM', 'TRASH', 'DRAFT'}:
            continue
        text = all_of(r)
        amount = bool(look_further.AMOUNT.search(text))
        if amount and CODE.search(text) or not listed and (amount or opportunities.dates_in(text)):
            had.add(key)
            out.append(('notice', sender, [r['id']]))
            if len(out) >= MOST['notice']:
                break
    return out


def receipts(db, side, accounts, begin, end):
    """What was charged again this month by what runs on, each by its latest mail, side by side: for where Admin doesn't keep the subscriptions."""
    from machine.routines import look_further
    from machine.routines.finding_gate import all_of
    last = {}
    for r in mails(db, side, accounts, begin, end):
        meta = json.loads(r['metadata'] or '{}')
        sender = next((a for _, a in addresses(meta.get('from'))), '')
        if sender in last or owner_sent(meta) or not (automated(meta) or bulk(sender)) or set(meta.get('labels') or ()) & {'SPAM', 'TRASH', 'DRAFT'}:
            continue
        text = all_of(r)[:3000]
        if look_further.AMOUNT.search(text) and RUNS_ON.search(text):
            last[sender] = r['id']
    return [('twice', f'{side}:mail', sorted(last.values())[-LINES:])] if len(last) > 1 else []


def _before(today, days):
    return (dt.datetime.combine(dt.date.fromisoformat(today), dt.time(), dt.timezone.utc) - dt.timedelta(days=days)).isoformat()


def refunds(db, begin, end):
    out = []
    for r in db.execute('SELECT said FROM admin_buys ORDER BY bought_on DESC LIMIT 2000'):
        row = json.loads(r[0])
        back = [p for p in row.get('papers', ()) if p['role'] in ('refund', 'return', 'canceled')]
        if not back or not begin[:10] <= back[-1]['at'] < end[:10] or not (row.get('refunds') or row.get('paid')):
            continue
        out.append(('refund', row.get('supplier') or '', [p['event'] for p in row['papers']][-SHOWN:]))
    return out[:MOST['refund']]


def paid_for(db, begin, end, today):
    from machine.admin import subs
    held = [subs._after_cancel(db, r) for r in subs.known(db)]
    after = [r['row'] for r in held if r['row'].get('after') and begin[:10] <= r['row']['after']['on'] < end[:10]]
    out = [('charged', r.get('supplier') or '', [*[p['event'] for p in r['papers'] if p['event'] != r['after']['event']][-SHOWN + 1:], r['after']['event']]) for r in after][:MOST['charged']]
    if (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(begin)).days >= WHOLE:
        running = [r for r in held if r['kind'] != 'utility' and r['row'].get('price') and not (r['row'].get('canceled') or r['row'].get('canceled_on')) and subs.live(r['row'], today) and not subs.idle(r, today)]
        for area in ('work', 'personal'):
            last = [r['row']['papers'][-1]['event'] for r in running if r['row'].get('side') == area][:LINES]
            if len(last) > 1:
                out.append(('twice', area, last))
    return out


def projects(db, begin, end):
    from machine.graph import core as graph
    from machine.projects import stall
    until = min(end, (timeutil.clock() - dt.timedelta(days=stall.ACTIVE_DAYS)).isoformat())  # the weekly check has the rest
    quiet = stall.candidates(db, limit=MOST['project'], quiet=(begin, until)) if begin < until else []
    return [('project', r['name'], [e['id'] for e in reversed(graph.project_events(db, r['pid'], SHOWN))]) for r in quiet]
