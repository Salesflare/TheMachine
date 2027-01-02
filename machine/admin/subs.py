"""Subscriptions and contracts on the Admin page: one list of what the owner pays for again and again, each once, however
many ways it was found.

Two ways bring them in. The papers read from mail (papers.py, rows.py) become contracts, in any language, from any mailbox. The
Subscriptions and trials routine (machine/routines/subscriptions.py) finds charges and notices in the mail by plain code, and
what its model call confirmed is kept here too, as a row of its own (id 'r:...', feed): the list has them from the first
day, also while the older mail is still being read. A routine's row steps aside as soon as a contract is about the same
merchant (single). The routine itself takes what the contracts say (joined), so it needs no model for those and asks once.

Keep and Cancel are one decision, wherever it was made: on the page, or on the routine's to-do (choose, chosen).

No table of its own: rows of admin_contracts, tied to their mail by admin_uses, so they go with it."""
import datetime as dt
import hashlib
import json
from decimal import Decimal

import i18n
import timeutil
from machine.admin import alike, by_hand, late_files, papers, payers, payments, rates, rows
from machine.admin.checks import SHARED, bare, plain
from machine.routines import subscriptions
from machine.store import first_pass, outcomes

READ = 600       # contracts read for the list at most
SEEN_DAYS = 400  # one without a period or a next day is shown this long after its last message
OFTEN = 6        # months of those with a message: one that writes that often runs
LATE_DAYS = 10   # a routine's row whose next charge never came is shown this long after it
LOOK_DAYS = 30   # what ends, renews or has to be canceled within these days needs a look
ROSE = Decimal('1.05')  # a price that went up this much is news
ROSE_DAYS = 45   # a price that went up counts as news this long
CHARGES = 6      # payments an opened line shows
EARLY = 3        # a renewal can be charged so many days before its day
SPARE = 31       # after a cancel, one payment within so many days is the last bill, where none was expected on a known day
SEEDED = 36      # to-dos of the routine read once, for what it found before


def _on(day, days):
    return (dt.date.fromisoformat(day[:10]) + dt.timedelta(days=days)).isoformat()


def _text(row):
    return json.dumps(row, ensure_ascii=False)


# ------------------------------------------------------------------------------------------------- one merchant, one row

def _named(name):
    key = papers.supplier_key(name or '')
    return {'n:' + key} if key else set()


def _keys(db, held):
    """[{id, kind, row, keys, key, account}]: each contract with the merchants it is known by. key: the one the routine
    knows it by (subscriptions.merchant); with two contracts at one merchant, each has its own."""
    events = {p['event'] for r in held for p in r['row']['papers'][-6:] if r['id'][:2] != 'r:'}
    sent = {}
    for r in db.execute('SELECT event_id,account_id,said FROM admin_papers WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(events)),)):
        sent.setdefault(r['event_id'], ((said := json.loads(r['said'])).get('site') or '', r['account_id'], said.get('billed')))
    for r in held:
        row = r['row']
        if r['id'][:2] == 'r:':
            r.update(key=row['key'], keys={row['key']} | _named(row['supplier']) | _named(row['key'].partition(':')[2]), account=row.get('account'))
            continue
        from_ = [sent[p['event']] for p in reversed(row['papers'][-6:]) if p['event'] in sent]
        sites = [s for s, _, _ in from_ if s and s not in papers.FREE_MAIL]
        keys = [f"{s}:{row['supplier'].lower()}" if s in subscriptions.PROCESSORS else s for s in sites]
        r.update(keys=set(keys) | _named(row['supplier']), key=next((k for k, s in zip(keys, sites) if s not in subscriptions.PROCESSORS), keys[0] if keys else ''),
                 account=from_[0][1] if from_ else None, billed=next((b for _, _, b in from_ if b), None))
    by_key = {}
    for r in held:
        if r['id'][:2] != 'r:' and r['key']:
            by_key.setdefault(r['key'], []).append(r)
    for same in by_key.values():
        if len(same) > 1:
            for r in same:
                r['key'] += '#' + r['id']
    return held


def single(held):
    """Without the routine's rows that a contract is about too."""
    known = set().union(*(r['keys'] for r in held if r['id'][:2] != 'r:' and not r['row'].get('added')))
    theirs = set().union(*(r['keys'] for r in held if r['id'][:2] == 'r:'))
    # one known by its terms alone (second.py) steps aside for the routine's, which has the price
    return [r for r in held if not r['keys'] & (known if r['id'][:2] == 'r:' else theirs if r['row'].get('added') else set())]


def _no_line(db, events):
    """Those of these messages whose papers say that it is no subscription (names.py): bought once, a bill, or no cost of theirs."""
    said = {}
    for r in db.execute('SELECT event_id,said FROM admin_papers WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(events)),)):
        said.setdefault(r['event_id'], []).append(json.loads(r['said']))
    return {e for e, of in said.items() if all(p.get('bill') or p.get('off') or p.get('once') for p in of)}


def _held(db):
    held = _keys(db, [{'id': r['id'], 'kind': r['kind'], 'row': json.loads(r['said'])} for r in
                      db.execute("SELECT id,kind,said FROM admin_contracts WHERE kind<>'document' ORDER BY rowid DESC LIMIT ?", (READ,))])
    theirs = {r['id']: r['row']['papers'][-1]['event'] for r in held if r['id'][:2] == 'r:'}
    none = _no_line(db, theirs.values())
    held = [r for r in held if theirs.get(r['id']) not in none]
    _around(held)
    for r in held:
        r['row'].update(payers.side(db, r['row'].get('supplier')))
    return held


def _off_name(db, key):
    return 'subs-off:' + papers.hashed(db, 'k', key)


def _hidden(db, held):
    names = {_off_name(db, r['key']): r['id'] for r in held if r['key']}
    off = {names[r[0]] for r in db.execute('SELECT name FROM admin_state WHERE name IN (SELECT value FROM json_each(?))', (json.dumps(list(names)),))}
    off |= {r['id'] for r in held if 'subs' in r['row'].get('hide', ())}
    if off:  # one half of a line takes the other along, also when it came later
        again, of = payers.doubles(lines := single(held)), {id(r['row']): r['id'] for r in held}
        gone = {of[id(again[r['id']])] if r['id'] in again else r['id'] for r in lines if r['id'] in off}
        off |= gone | {i for i, row in again.items() if of[id(row)] in gone}
    return off


def live(row, today):
    """Whether it still runs, as far as the messages say."""
    ends = row.get('ends')
    if row.get('quiet') or ends and ends < today and not (row.get('trial') and any(c['on'] >= ends for c in row.get('charges', ()))):
        return False
    if row.get('canceled'):
        return bool(ends)
    if row.get('by') == 'routine':
        return row['next']['day'] >= _on(today, -LATE_DAYS)
    if ends or (row.get('next') or {}).get('day', '') >= today:
        return True
    last = row['charges'][-1]['on'] if row.get('charges') else row['papers'][-1]['at']
    return not rows.stopped(last, row['period'], today) if row.get('period') else last >= _on(today, -SEEN_DAYS)


def idle(r, today, late=()):
    """Whether a line has nothing to pay any more, as far as the messages say: no payment in SEEN_DAYS and no day ahead (a trial's end, a renewal, the
    last day to cancel). A contract stays while it runs, and so does one that writes at a regular pace without its amount ("your invoice is ready"),
    one whose file is still to be read (late), and one the owner said something of. It is under All, and back with its next payment."""
    row = r['row']
    if r['kind'] == 'utility' or row.get('by') == 'routine' or row.get('set') or row.get('choice') or row.get('renews') or row.get('notice') or (row.get('numbers') or {}).get('contract') \
            or row.get('price') and row.get('period'):
        return False
    days = [row.get('ends'), row.get('notice_by'), (row.get('next') or {}).get('day'), (row.get('change') or {}).get('from')]
    if any(d and d >= today for d in days) or any(payments.paid_on(c) >= _on(today, -SEEN_DAYS) for c in row.get('charges', ())):
        return False
    wrote = sorted({p['at'][:10] for p in row['papers'] if p['at'][:10] >= _on(today, -SEEN_DAYS)})
    pace = len(wrote) >= rows.STEADY and rows._pace([{'on': d} for d in wrote])
    return not (len({d[:7] for d in wrote}) >= OFTEN or pace and not rows.stopped(wrote[-1], pace, today) or any(p['event'] in late for p in row['papers']))


def _quiet(db, r, today, late):
    return idle(r, today, late) and not chosen(db, r)


def idles(db, today, accounts=(), owner=''):
    """Those lines, for the list of all purchases: as section() has them, by the day of their last message."""
    subscriptions.ensure(db)
    who, late = payers.Payers(db, accounts, owner), late_files.waiting(db)
    lines = [_after_cancel(db, r) for r in _one_each(db, [r for r in known(db) if not who.own(r)])]
    return [{**_view(r, chosen(db, r)), 'charges': [], 'payer': who.group(r), 'bought_on': r['row'].get('canceled_on') or r['row']['papers'][-1]['at'][:10]}
            for r in lines if not _listed(db, r, today, late) and (r['row'].get('canceled_on') or live(r['row'], today))]


# ------------------------------------------------------------------------------------------------- canceled by the owner

def ended(row, day):
    """What Already canceled on this day comes to: {'ends', 'from', 'clear', 'spare'}. ends: the day a contract or trial says, else the day the last
    payment runs until, '' when neither is known. from: the first day a payment is one too many: the renewal's own day (a little before it, EARLY),
    or past the last bill of a contract that ends on a day of its own (rows.FINAL_DAYS). spare: one payment within SPARE days of that is the bill for
    the time that ran: no payment day was known, or each bill has another amount, which comes afterwards. clear: until when none is one too many."""
    ends, due = (d if d and d >= day else '' for d in (row.get('ends'), (row.get('next') or {}).get('day')))
    if ends and row.get('trial'):
        first = ends
    elif due and (not ends or due in (ends, _on(ends, 1))):
        first = _on(due, -EARLY)
    else:
        first = _on(ends, rows.FINAL_DAYS + 1) if ends else ''
    first = max(first, _on(day, 1))
    spare = not (ends or due) or payers.varies(row)
    return {'ends': ends or due, 'from': first, 'clear': _on(first, SPARE if spare else -1), 'spare': spare}


def _charged_after(row, said):
    """The last payment after it was canceled that is one too many, or None."""
    paid = sorted(({**c, 'on': payments.paid_on(c)} for c in row.get('charges', ()) if Decimal(c['total']) > 0), key=lambda c: c['on'])
    if row.get('charged'):  # a routine's row
        paid.append({'on': row['charged'], 'total': row['price'], 'currency': row['currency'], 'event': row['papers'][-1]['event']})
    paid = [c for c in paid if c['on'] >= said['from']]
    if said['spare'] and paid and paid[0]['on'] <= said['clear']:
        paid = paid[1:]
    return {k: paid[-1][k] for k in ('on', 'total', 'currency', 'event')} if paid else None


def _after_cancel(db, r):
    """A line the owner said is canceled already: nothing to pay any more, or `after`: charged all the same."""
    said, row = chosen(db, r), r['row']
    if said and said['choice'] == 'canceled':
        row['canceled_on'] = said['at'][:10]
        if after := _charged_after(row, said):
            row.update(after=after, charges=row.get('charges') or [after])
        else:
            ends = row['ends'] if row.get('canceled') and row.get('ends') else said['ends']
            for k in ('next', 'notice_by', 'change', 'renews', 'trial', 'yearly', 'before', 'quiet', 'ends', 'worked'):
                row.pop(k, None)
            row.update(canceled=True, **({'ends': ends} if ends else {}))
    return r


def _listed(db, r, today, late):
    """Whether a line is under Subscriptions: a canceled one until its last day, and again when it is charged after that."""
    row = r['row']
    if row.get('canceled_on'):
        return bool(row.get('after') or row.get('ends', '') >= today)
    return live(row, today) and not _quiet(db, r, today, late)


# ------------------------------------------------------------------------------------------------- the list

def _title(row):
    """What people call it (names.py); until that is known the supplier with its plan, or the plan alone when that names the supplier or a product
    that is known. Never the store in front of what it sells, and a host's bill for several domain names by the host's own name."""
    if row.get('plan') and 'plan' in row.get('set', ()):
        return row['plan']  # the owner's own word
    supplier, plan, product = papers.shown_name(row.get('supplier')), row.get('plan') or '', row.get('product') or ''
    if row.get('several') or row.get('period') == 'month' and payers.varies(row):
        product, plan = ('' if alike.domains({'plan': x}) else x for x in (product, plan))
    if product or not plan:
        return _without(product, row.get('through')) or supplier
    first = (plain(supplier).casefold().split() or [''])[0]
    return _without(plan, row.get('through')) if row.get('known') or len(first) > 2 and first in plain(plan).casefold().split() else f'{supplier} {plan}'.strip()


def _without(name, store):
    """A name without the store that sells it in front of it."""
    words, front = name.split(), papers.shown_name(store or '').casefold().split()
    return ' '.join(words[len(front):]).lstrip(' :-') or name if front and name.casefold().split()[:len(front)] == front else name


def _around(held):
    """Which lines are known by their plan alone (`known`): what a company sells that only collects the money on another line, a store, and a
    plan that names a product of the list."""
    lines = [r['row'] for r in held]
    stores = {papers.supplier_key(x['through']) for x in lines if x.get('through')}
    products = {f" {plain(x['product']).casefold()} " for x in lines if len(x.get('product') or '') > 2}
    for x in lines:
        text = f" {plain(x.get('plan')).casefold()} "
        x['known'] = bool(x.get('plan')) and (papers.supplier_key(x.get('supplier') or '') in stores or any(p in text for p in products))


def _before(row):
    """{'price', 'until', 'rose'}: what it cost before the last price, the day of the first payment at the new one."""
    charges = payers.costs(row)
    last = charges[-1] if charges else None
    for n in range(len(charges) - 2, -1, -1):
        if charges[n]['currency'] != last['currency']:
            return None
        if charges[n]['total'] != last['total']:
            return {'price': charges[n]['total'], 'on': charges[n + 1]['on'], 'rose': Decimal(charges[n]['total']) < Decimal(last['total'])}
    return row.get('before')


def _when(r, today):
    """The next day that matters: a trial or contract that ends, the last day to cancel, the next charge."""
    days = [r.get('ends'), r.get('notice_by'), (r.get('next') or {}).get('day')]
    return min((d for d in days if d and d >= today), default='9999')


def _view(r, choice):
    row = r['row']
    keep = ('plan', 'through', 'utility', 'price', 'currency', 'period', 'next', 'ends', 'trial', 'notice_by', 'canceled', 'change', 'yearly', 'numbers', 'address', 'usage',
            'papers', 'side', 'side_by', 'worked', 'renews', 'power', 'canceled_on', 'after')
    numbers = row.get('numbers') or {}
    if len({bare(n) for n in numbers.values()}) == 1:
        row = {**row, 'numbers': dict([*numbers.items()][:1])}
    return {'id': r['id'], 'kind': r['kind'], 'name': _title(row), 'supplier': papers.shown_name(row.get('supplier')), **{k: row[k] for k in keep if row.get(k)}, 'charges': [{**c, 'on': c['paid_on']} if c.get('moved') else c for c in row.get('charges', [])[-CHARGES:]],
            **({'before': before} if (before := _before(row)) else {}), **({'choice': choice['choice']} if choice else {})}


def chosen(db, r):
    """What the owner decided about it: {'choice', 'amount', 'currency', 'at'} or None; canceled already, also what ended() says."""
    if said := r['row'].get('choice'):
        return said
    kept = r['key'] and db.execute('SELECT choice,amount,currency,at FROM subs_kept WHERE key=?', (r['key'],)).fetchone()
    if kept and kept['choice'] == 'canceled':
        day, ends, first, clear, spare = papers.state(db, _end_name(db, r['key'])).split(' ')
        return {**dict(kept), 'at': day, 'ends': ends.strip('-'), 'from': first, 'clear': clear, 'spare': spare == '1'}
    return dict(kept) if kept else None


def _end_name(db, key):
    return 'subs-end:' + papers.hashed(db, 'k', key)


def _one_each(db, lines):
    """These lines without the ones that are another line again (payers.doubles); what the owner chose on either half counts."""
    again, of = payers.doubles(lines), {id(r['row']): r for r in lines}
    for r in lines:
        if r['id'] in again:
            into = of[id(again[r['id']])]
            for one in (r, into):
                one['row']['choice'] = chosen(db, one)
            payers.join(into['row'], r['row'])
            if not payers.pin(db, into['row'].get('supplier')) and (pin := payers.pin(db, r['row'].get('supplier'))):
                into['pin'] = pin
                into['row'].update(payers.side(db, r['row']['supplier']))
    return [r for r in lines if r['id'] not in again]


def halves(db, row_id):
    """A line as the page shows it, and those that are the same one again: what the owner says of it counts for each. [] when it isn't there."""
    lines = known(db)
    again, own = payers.doubles(lines), next((x for x in lines if x['id'] == row_id), None)
    if not own:
        return [r] if (r := _one(db, row_id)) else []
    whole = again.get(row_id, own['row'])
    found = [own, *(x for x in lines if x is not own and (x['row'] is whole or again.get(x['id']) is whole))]
    _one_each(db, found)
    return found


def take_off(db, row_id, stamp):
    """Remove on a line that is several, in a write transaction. ([what undo needs, each], the refs to work out again)."""
    kept, refs = [], []
    for one in halves(db, row_id):
        if one['id'][:2] == 'r:':
            kept += [one['id']] if off(db, one['id']) else []
        elif n := rows.correct(db, one['id'], 'set', {'hide_subs': True}, stamp):
            kept.append(n)
            refs += rows.refs(db, n)
    return kept, refs


def correct(db, row_id, args, today, stamp):
    """Edit on a line, the same way."""
    found = halves(db, row_id)
    said = by_hand.facts(db, row_id, args, today, found[0]['row'] if len(found) > 1 else None)
    kept, refs = [], []
    for one in found if said else ():
        if one['id'][:2] != 'r:':
            by_hand.found_by(db, one['id'], said)
            n = rows.correct(db, one['id'], 'set', {**said, **({'one': row_id} if len(found) > 1 else {})}, stamp)
            kept.append(n)
            refs += rows.refs(db, n)
    return kept, refs


def take_back(db, kept):
    """Undo of either, in a write transaction: the refs to work out again."""
    for one in kept:
        if one[:2] == 'r:':
            off(db, one, False)
    return [ref for one in kept if one[:2] != 'r:' for ref in rows.take_back(db, int(one)) or ()]


def running(db, today):
    """The contracts and the routine's own rows the page shows, each once."""
    return [r for r in known(db) if live(r['row'], today)]


def known(db):
    """Those, and the ones that stopped: what was paid for them still counts in its month."""
    held = _held(db)
    hidden = _hidden(db, held)
    return [r for r in single(held) if r['id'] not in hidden]


def currencies(db, today):
    """The currencies a total has to bring together."""
    own = payers.home(db)
    return {code for r in running(db, today) for c in r['row'].get('charges', ())[-1:] if (code := rates.counts_as(c['currency'], own)) and code not in SHARED} | ({own} - {''})


def who_pays(db, who):
    """{the id of each line, and of each half of one: who pays}, as section() has it."""
    every = known(db)
    of, again = {id(r['row']): r['id'] for r in every}, payers.doubles(every)
    into = {i: of[id(row)] for i, row in again.items()}
    out = {r['id']: who.group(r) for r in _one_each(db, every)}
    return {**out, **{i: out[whole] for i, whole in into.items() if whole in out}}


def _rose(view, today):
    """{'rose': 1} when the price went up lately, 2 when by enough to be news, else {}."""
    before = view.get('before') or {}
    if not before.get('rose') or (before.get('on') or '') < _on(today, -ROSE_DAYS):
        return {}
    return {'rose': 2 if Decimal(view['price']) >= ROSE * Decimal(before['price']) else 1}


def _look(r, today):
    """Whether a line needs a look now: a trial or contract that ends or renews soon, the last day to cancel, a higher price."""
    if r.get('after'):
        return True
    if r.get('canceled') or (r.get('choice') == 'cancel'):
        return False
    days = [r.get('ends'), r.get('notice_by'), (r.get('next') or {}).get('day') if r.get('period') in ('halfyear', 'year') else None]
    change = r.get('change')
    return any(d and today <= d <= _on(today, LOOK_DAYS) for d in days) or r.get('rose') == 2 \
        or bool(change and Decimal(change['price']) > Decimal(r.get('price') or 0))


def section(db, today, limit, accounts=(), owner='', seen=None, of=None, costs=None):
    """{rows, n, more, groups}: the list, what matters soonest on top. groups: [{id, name, n, yearly, currency, months}] by who pays
    (payers.py), each with what it comes to a year and what was paid in each month (payers.months), in the owner's own currency;
    there is no total over them. A row has its group in `payer`, `look` when it needs one, `varies` when no two bills are the same.
    seen: only the rows it says yes to are listed and counted (a connected AI's access, machine/app/ai_purchases.py). of: {id: who pays} from all of them (bills.who_pays). costs: a dict that gets {id: what it costs a year} (payers.cost)."""
    subscriptions.ensure(db)
    who = payers.Payers(db, accounts, owner)
    every = [r for r in known(db) if not who.own(r) and (seen is None or seen(r))]
    held, paid, own, have = {}, {}, payers.home(db), rates.held(db)
    late = late_files.waiting(db)
    for r in _one_each(db, every):
        group = (of or {}).get(r['id']) or who.group(r)
        paid.setdefault(group, []).append(_after_cancel(db, r))
        if _listed(db, r, today, late):
            held.setdefault(group, []).append(r)
    if costs is not None:
        costs.update((r['id'], payers.cost(r['row'], rows.A_YEAR, own, have)) for lines in held.values() for r in lines)
    out = []
    for group, lines in held.items():
        for r in lines:
            view = _view(r, chosen(db, r))
            view.update({} if view.get('canceled') else _rose(view, today))
            out.append({**view, 'payer': group, 'every': r['row'].get('charges', ()), **({'varies': True} if payers.varies(r['row']) else {}), **({'look': True} if _look(view, today) else {})})
    names, domain = {}, {r['id']: r['row'].get('domain') for lines in held.values() for r in lines}
    for r in out:
        if not r.get('price') and any(p['event'] in late for p in r['papers']):
            r['waits'] = True  # its file is still to be read
        names.setdefault((r['payer'], r['name'].casefold()), []).append(r)
    for same in names.values():
        for r in same if len(same) > 1 else ():  # two plans of one product: their names tell them apart
            r['name'] = r['name'] if not domain[r['id']] and alike.domains(r) else domain[r['id']] or (r['plan'] if plain(r['name']).casefold() in plain(r.get('plan') or '').casefold() else f"{r['name']} {r.get('plan') or ''}".strip())
    out.sort(key=lambda r: (not r.get('after'), not r.get('look'), _when(r, today), r['name'].casefold()))
    for r in out:  # one day, said once
        if r.get('ends') and r['ends'] == (r.get('next') or {}).get('day'):
            for k in ('next',) if r.get('trial') or not r.get('renews') else ('ends', 'renews'):
                r.pop(k, None)
    groups = []
    for area, name in [*who.all, *((g, '') for g in held if g not in who.ids)]:
        lines, firm = held.get(area, ()), next((f for f in who.firms if f['id'] == area), None)
        groups.append({'id': area, 'name': payers.called(name, firm, paid.get(area, ())), 'n': len(lines), 'yearly': payers.total(lines, rows.A_YEAR, own, have), 'currency': own,
                       'months': payers.months(paid.get(area, ()), today, own, have) if own else []})
    return {'rows': out[:limit], 'n': len(out), 'more': len(out) > limit, 'groups': groups}


def _supplier(db, row_id):
    """Who sent a line under Subscriptions or Other bills, as its choice is kept (payers.pin); '' when it isn't there."""
    r = db.execute('SELECT said FROM admin_buys WHERE id=?', (row_id,)).fetchone() if row_id[:2] == 'b:' else _one(db, row_id)
    return papers.supplier_key(((json.loads(r['said']) if row_id[:2] == 'b:' else r['row']).get('supplier') if r else '') or '')


def move(db, row_id, area, accounts, stamp, of=()):
    """One line to another group, in a write transaction: its supplier stays there from now on, and so do its bills. of: a bill of each other name its company
    has (bills.section). Returns (what undo needs, the refs to work out again)."""
    if area not in [i for i, _ in payers.of(accounts)] or not _supplier(db, row_id):
        raise ValueError(area)
    suppliers = {_supplier(db, i): i for i in ([*of, row_id] if row_id[:2] == 'b:' else [x['id'] for x in reversed(halves(db, row_id))])}
    suppliers.pop('', None)
    was, refs, kept = {i: payers.pin(db, supplier) for supplier, i in suppliers.items()}, _refs(db, suppliers), []
    for supplier in suppliers:
        payers.pin(db, supplier, area)
    for same in _held(db):
        if same['id'][:2] != 'r:' and papers.supplier_key(same['row'].get('supplier') or '') in suppliers:
            if n := rows.correct(db, same['id'], 'set', {'side': area if area == payers.PERSONAL else payers.WORK}, stamp):
                kept.append(n)
                refs += rows.refs(db, n)
    back = {i: next((a for a, _ in payers.of(accounts) if payers.mark(db, a) == pin), '') for i, pin in was.items()}
    return f"payer:{json.dumps([back, kept], ensure_ascii=False)}", refs


def _refs(db, suppliers):
    """What works the bills of these out again (rows._buy says whose they are)."""
    refs = [papers.hashed(db, 's', x) for x in suppliers if x]
    papers.mark(db, 'again', refs)
    return refs


def move_back(db, said):
    """Undo of a move, in a write transaction. Returns the refs to work out again."""
    back, kept = json.loads(said)
    suppliers = {_supplier(db, str(row_id)): str(area) for row_id, area in back.items()}
    for supplier, area in suppliers.items():
        payers.pin(db, supplier, area)
    return [*_refs(db, suppliers), *(ref for n in kept for ref in rows.take_back(db, int(n)) or ())]


# ------------------------------------------------------------------------------------------------- what the routine brings

def _year(row):
    return {'total': format(Decimal(row['price']) * rows.A_YEAR[row['period']], 'f'), 'currency': row['currency'], 'how': 'worked out'}


def feed(db, found):
    """Keep what the routine confirmed (subscriptions.confirmed) as rows of the list, one per merchant. In a write
    transaction. Mail that went meanwhile is left out."""
    for c in found:
        event = db.execute('SELECT occurred_at FROM events WHERE id=? AND deleted=0', (c.get('event'),)).fetchone()
        if not event or not c.get('key') or c.get('contract'):
            continue
        change, trial = c.get('change') or {}, (c.get('change') or {}).get('kind') == 'trial'
        later = change.get('kind') == 'up' and change.get('on')  # a price that is still to come
        row = {'by': 'routine', 'key': c['key'], 'account': c['account'], 'supplier': c['name'], 'price': change['from'] if later else c['amount'], 'currency': c['currency'],
               'period': c['period'], 'next': {'day': c['next'], 'how': 'worked out'}, 'side': c['area'], 'side_by': 'mailbox',
               'papers': [{'event': c['event'], 'role': 'notice' if change else 'receipt', 'at': event['occurred_at'][:10]}], 'link': c.get('link') or '', 'reply': c.get('reply') or ''}
        if trial:
            row.update(trial=True, ends=c['next'])
        if later:
            row['change'] = {'price': change['to'], 'currency': c['currency'], 'from': later, 'event': c['event']}
        elif change.get('kind') == 'up':
            row['before'] = {'price': change['from'], 'rose': True}
        _put(db, row)


def _put(db, row):
    row['yearly'] = _year(row)
    row = {k: v for k, v in row.items() if v not in (None, '', [], False)}
    row_id = 'r:' + hashlib.sha256(papers.hashed(db, 'r', row['key']).encode()).hexdigest()[:20]
    held = db.execute('SELECT said FROM admin_contracts WHERE id=?', (row_id,)).fetchone()
    if held and held['said'] == _text(row):
        return
    papers.put_contract(db, row_id, 'subscription', row['next']['day'], row.get('ends'), _text(row), sorted({p['event'] for p in row['papers']}))


def update(db, scanned):
    """What the routine's own look at the mail (subscriptions.scan) says now of the rows it brought: the last charge and the
    next one, also of one the owner keeps, which no to-do asks about again. In a write transaction."""
    by_key = {c['key']: c for c in scanned if c.get('charged') and c['amount'] is not None}
    for r in db.execute("SELECT said FROM admin_contracts WHERE id GLOB 'r:*' LIMIT ?", (READ,)).fetchall():
        row = json.loads(r['said'])
        c = by_key.get(row['key'])
        if not c or c['currency'] != row['currency'] or c['period'] not in rows.A_YEAR or (c['change'] or {}).get('on'):
            continue
        if Decimal(str(c['amount'])) != Decimal(row['price']):
            row['before'] = {'price': row['price'], 'on': c['charged'], 'rose': Decimal(row['price']) < c['amount']}
            row.pop('change', None)
        if row.get('ends') and c['charged'] >= row['ends']:  # the trial became a plan
            row.pop('trial', None), row.pop('ends', None)
        event = db.execute('SELECT occurred_at FROM events WHERE id=? AND deleted=0', (c['event'],)).fetchone()
        if event and all(p['event'] != c['event'] for p in row['papers']):
            row['papers'] = [*row['papers'], {'event': c['event'], 'role': 'receipt', 'at': event['occurred_at'][:10]}][-6:]
        row.update(price=str(c['amount']), period=c['period'], next={'day': c['next'], 'how': 'worked out'}, charged=c['charged'])
        _put(db, row)


def before(db):
    """What the routine's to-dos listed before Admin was there, or None once seed() has it. Outside a write: no index finds these."""
    if papers.state(db, 'subs'):
        return None
    return [first_pass.meta(r) for r in db.execute('SELECT metadata FROM events WHERE kind=? AND deleted=0 ORDER BY id DESC LIMIT ?', (subscriptions.KIND, SEEDED))]


def seed(db, held):
    """Once: what before() found, the oldest first. In a write transaction."""
    if held is None or papers.state(db, 'subs'):
        return
    papers.state(db, 'subs', 'done')
    want = ('key', 'name', 'amount', 'currency', 'period', 'next', 'event', 'account', 'area')
    feed(db, [r for m in reversed(held) for r in m.get('rows') or () if isinstance(r, dict) and all(r.get(k) for k in want)])


# ------------------------------------------------------------------------------------------------- what the routine takes

def _exits(db, row):
    """(the merchant's cancel page, an address of theirs that reads replies), from the newest messages that have one."""
    if row.get('by') == 'routine':
        return row.get('link') or '', row.get('reply') or ''
    link = reply = ''
    ids = [p['event'] for p in row['papers'][-6:]]
    for r in db.execute('SELECT body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC', (json.dumps(ids),)):
        link, reply = link or subscriptions.cancel_link(r['body']), reply or subscriptions.reply_address(first_pass.meta(r))
    return link, reply


def _candidate(db, r, today):
    """A contract as the routine asks about one, or None: no price, no day ahead, or no Keep or Cancel to pick (a utility)."""
    row, change = r['row'], None
    if r['kind'] != 'subscription' or row.get('canceled') or not r['key'] or not r['account'] or row.get('period') not in subscriptions.PERIODS or not row.get('price') \
            or row.get('currency') in SHARED or not row.get('currency'):
        return None
    amount, next_on, event = row['price'], (row.get('next') or {}).get('day') or '', row['papers'][-1]['event']
    before = _before(row)
    if row.get('trial') and (row.get('ends') or '') >= today:
        change, next_on = {'kind': 'trial'}, row['ends']
    elif (new := row.get('change')) and new['currency'] == row['currency'] and Decimal(new['price']) > Decimal(amount):
        change, event = {'kind': 'up', 'from': amount, 'to': new['price'], **({'on': new['from']} if new.get('from') else {})}, new['event']
        amount = new['price']
    elif before and before['rose'] and before.get('on', '') >= _on(today, -ROSE_DAYS):
        change = {'kind': 'up', 'from': before['price'], 'to': amount}
    if next_on < today:
        return None
    link, reply = _exits(db, row)
    charges = row.get('charges', ())
    return {'key': r['key'], 'keys': r['keys'], 'name': _title(row)[:subscriptions.NAME], 'amount': amount, 'currency': row['currency'], 'period': row['period'], 'next': next_on, 'change': change,
            'area': row['side'], 'account': r['account'], 'event': event, 'link': link, 'reply': reply, 'contract': r['id'], 'charged': charges[-1]['on'] if charges else None,
            'kept': chosen(db, r), 'checked': True}


def joined(db, scanned, today):
    """The routine's candidates: a contract's own words where there is one, what only the routine's look found, and none the
    owner took off the page."""
    held = _held(db)
    hidden = _hidden(db, held)
    contracts = [r for r in held if r['id'][:2] != 'r:']
    known = set().union(*(r['keys'] for r in contracts))
    off = {r['key'] for r in held if r['id'] in hidden}
    out = [c for r in _one_each(db, [r for r in contracts if r['id'] not in hidden and live(r['row'], today)]) if (c := _candidate(db, r, today))]
    none = _no_line(db, {c['event'] for c in scanned})
    out += [c for c in scanned if c['key'] not in off and c['event'] not in none and not (({c['key']} | _named(c['name'])) & known)]
    out.sort(key=lambda c: c['next'])
    return [{**c, 'id': n} for n, c in enumerate(out, 1)]


# ------------------------------------------------------------------------------------------------- the owner's word

def _one(db, row_id):
    return next((r for r in _held(db) if r['id'] == row_id), None)


def choose(db, row_id, choice, stamp):
    """Keep, Cancel, Already canceled or None (undo) for a row, in a write transaction: remembered as the routine remembers it, on
    its open to-do too, and on the contract. Canceled already closes a to-do with nothing else to decide. Returns (the refs to work out again, the way out: name, link and reply)."""
    if choice not in (*subscriptions.CHOICES, 'canceled', None):
        raise ValueError(choice)
    subscriptions.ensure(db)
    r = _one(db, row_id)
    if not r or r['kind'] != 'subscription':
        raise ValueError(row_id)
    row, refs = r['row'], []
    amount = (row.get('change') or {}).get('price') or row.get('price')
    lines, day = halves(db, row_id), timeutil.local_day_text(stamp)
    end = ended(max((x['row'] for x in lines), key=lambda x: len(x.get('charges', ()))), day) if choice == 'canceled' else {}
    for one in lines:
        if one['key']:
            subscriptions.remember(db, one['key'], choice, amount, row.get('currency'), end.get('clear') or stamp)
            if end:
                papers.state(db, _end_name(db, one['key']), f"{day} {end['ends'] or '-'} {end['from']} {end['clear']} {int(end['spare'])}")
            decided = subscriptions.mark_open(db, one['key'], choice, stamp)
            for todo in decided if end else ():
                outcomes.close_handled(db, todo, f"canceled:{todo['id']}:{stamp}", i18n.t('Already canceled'), stamp)
        if one['id'][:2] != 'r:':
            refs += note(db, one['id'], choice, amount, row.get('currency'), day if end else stamp, end)
    link, reply = _exits(db, row) if choice == 'cancel' else ('', '')
    return refs, {'name': _title(row)[:subscriptions.NAME], 'link': link, 'reply': reply}


def note(db, row_id, choice, amount, currency, stamp, end=()):
    """The decision on the contract itself, so it stays however many contracts the merchant gets. Returns its refs."""
    said = choice and {'choice': choice, 'amount': amount, 'currency': currency or '', 'at': stamp, **dict(end)}
    kept = rows.correct(db, row_id, 'set', {'choice': said}, stamp)
    return rows.refs(db, kept) if kept else []


def off(db, row_id, on=True):
    """A routine's row taken off the list, or back on it (on=False). A contract's is a correction like any (page.change)."""
    r = _one(db, row_id)
    if not r:
        return False
    if on:
        papers.state(db, _off_name(db, r['key']), '1')
    else:
        papers.forget(db, _off_name(db, r['key']))
    return True


def once(db, found):
    """Ask's rows, each contract once and none the owner took off (find.py: {id, kind, row})."""
    if all(r['kind'] == 'purchase' for r in found):
        return found
    held = _held(db)
    keep = {r['id'] for r in single(held)} - _hidden(db, held)
    gone = {r['id'] for r in held} - keep
    return [r for r in found if r['id'] not in gone]
