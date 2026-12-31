"""What the owner bought and pays for, for connected AIs: list_purchases and get_purchase (docs/ai-connections.md, Purchases and bills). The same
lines and sums as the Admin page (machine/admin): plain code, no model call, nothing changed or sent.

It comes from the owner's messages, so a connection needs Messages on, and an item is given only when
- one of the messages it rests on is an email this connection's read_thread gives, and none of the others is kept from it (area, exclusions,
  kept private, sensitive, Only you), so one that rests on nothing but the owner's own typing isn't here;
- it is paid by that side, for a connection with Work or Personal only (Seen.payer: one answer for the list, one item and Ask). In Work what reads as someone's
  health stays out too, also when the employer is billed.
Sums are over those items alone. Never a pickup code, a meter or customer number, or what looks like a bank or card number."""
import datetime as dt
import json
import re
from decimal import Decimal

import i18n
from machine import ai_access, owner_name
from machine.admin import bills, documents, find, lines, papers, page, payers, payments, rates, rows, subs
from machine.app import ai_message_search
from machine.app.ai_message_search import READABLE
from machine.graph import core as graph
from machine.sources.reading import MAIL_SERVICES
import timeutil

LIMIT, MOST, ALL, READ = 10, 30, 10_000, 2000
ITEMS, CHARGES, EMAILS = 4, 13, 12
KINDS = {'purchase': 'purchase', 'subscription': 'subscription', 'utility': 'subscription', 'document': 'voucher'}
# Only a second lock, for a private bill in a work mailbox that nobody sorted yet: starts of words, in the languages most mail here is in
HEALTH = re.compile(r'(?i)(?<!\w)(?:pharma|farma|apothe|apote[ek]|clinic|klini|hospit|hôpit|zieken|kranken|doctor|dokter|médec|medic|medisch|mediz|dentist|dental|tandarts|zahn|dentaire|'
                    r'physio|kinesi|kiné|fysio|psych|therap|optic|optik|opticien|mutual|mutuel|santé|gezond|gesundheit|health|salud|salute|saúde|zdrow|farmac|laborator)')
IBAN = re.compile(r'(?<![A-Z0-9])[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?(?![A-Z0-9])')
CARD = re.compile(r'(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)')
LONG = re.compile(r'\d(?:[\s.\-\u2010-\u2015/]*\d){7,}')  # an account number of any country, also one written in parts
NOTE = ("Worked out by The Machine from the owner's emails. Use the totals as they are, never add amounts up yourself. A `how` says which days and amounts were worked out. "
        'It sees no bank account: say "no proof of payment", never "unpaid". To change or cancel one, the owner opens Admin in The Machine.')
BY_HAND = 'What the owner typed in themselves, without an email, is only in The Machine.'


def _clean(text):
    """A name or number out of a mail, without anything that looks like a bank or card number."""
    return CARD.sub('…', IBAN.sub('…', ' '.join(str(text or '').split())))[:160]


def _mark(text):
    return ai_access.untrusted(LONG.sub('…', _clean(text)), 'messages')


def _money(total, currency):
    return find._amount(currency, format(Decimal(total), '.2f')) if total not in (None, '') else None


def _day(known):
    return {'day': known['day'], **({'how': find.HOW[known['how']]} if known.get('how') in find.HOW else {})} if known and known.get('day') else None


def _some(item):
    return {k: v for k, v in item.items() if v not in (None, '', [], {}, False)}


class Seen:
    """Which items one connection may have, decided per item from every message it rests on (each looked at once)."""

    def __init__(self, app, db, connection, area=None):
        self.app, self.db = app, db
        self.ids, self.want = app.ai_accounts(connection, area)
        self.own = bool(connection.get('owner_surface'))  # The Machine's own places (machine/owner_tools.py), the owner's whole grant
        self.accounts = app.config.get('accounts') or []
        self.owner = graph.person_name(owner_name.full_name(app.config))
        self.hidden, self.readable = ai_message_search.gate(app, db, self.want, app.owner_emails(), sorted(self.ids))
        self.said, self.uses, self.raw, self.by_hand, self.of, self.moved = {}, {}, {}, 0, None, {}
        self.papers, self.sides = {}, {}
        self.who = payers.Payers(db, self.accounts, self.owner)

    def _look(self, ids):
        """'read', 'known' (a parcel's status from Shop, a notice: no message of its own) or '' for each message."""
        new = [i for i in ids if i > 0 and i not in self.said]
        self.said.update(dict.fromkeys(new, ''))
        for r in self.db.execute('SELECT id,account_id,kind,title,body,metadata,deleted FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(new),)):
            r = {**dict(r), 'metadata': json.loads(r['metadata'] or '{}')}
            if r['deleted'] or r['account_id'] not in self.ids:
                continue
            if r['kind'] in READABLE:
                self.said[r['id']] = 'read' if self.readable(r) else ''
            elif not self.hidden(r):
                self.said[r['id']] = 'known'

    def ahead(self, ids):
        """Reads what these items rest on in one go."""
        new = [i for i in ids if i not in self.uses]
        self.uses.update({i: set() for i in new})
        for r in self.db.execute('SELECT row_id,event_id FROM admin_uses WHERE row_id IN (SELECT value FROM json_each(?))', (json.dumps(new),)):
            self.uses[r['row_id']].add(r['event_id'])
        events = sorted(set().union(*(self.uses[i] for i in new)) if new else ())
        self._look(events)
        self.papers.update({r[0]: (r[1], json.loads(r[2]).get('billed')) for r in self.db.execute(
            'SELECT event_id,account_id,said FROM admin_papers WHERE event_id IN (SELECT value FROM json_each(?)) ORDER BY id', (json.dumps(events),))})

    def side(self, supplier):
        """What the owner chose for a supplier (payers.side), asked once."""
        key = papers.supplier_key(supplier or '')
        if key not in self.sides:
            self.sides[key] = payers.side(self.db, supplier)
        return self.sides[key]

    def plain(self, row):
        """An item for the model that answers a connected AI: without a pickup code, a meter or customer number."""
        row = {k: _clean(v) if isinstance(v, str) else v for k, v in row.items() if k not in ('meter', 'numbers')}
        if row.get('items'):
            row['items'] = [{**{k: v for k, v in i.items() if k != 'serial'}, 'name': _clean(i['name'])} for i in row['items']]
        if row.get('parcels'):
            row['parcels'] = [{k: v for k, v in p.items() if k != 'code'} for p in row['parcels']]
        return row

    def messages(self, row_id):
        self.ahead([row_id])
        return [i for i in sorted(self.uses[row_id]) if self.said.get(i) == 'read']

    def payer(self, row_id, row):
        """Who pays for an item, the one answer for the list, a single item and Ask: as the Admin page has it, worked out from all of Admin before
        anything is hidden (bills.who_pays). A purchase goes with its company when the owner moved that."""
        if row_id and row_id not in self.uses:
            self.ahead([row_id])
        if self.of is None:
            self.of, self.moved = bills.who_pays(self.db, self.accounts, self.owner)
        if row_id not in self.of:
            row = {**row, **self.side(row.get('supplier'))}
            self.of[row_id] = self.moved.get(papers.supplier_key(row.get('supplier') or '')) or self.who.group({'row': row, **self._papers(row)})
        return self.of[row_id]

    def _papers(self, row):
        """The account an item's newest message came to, and the name on its invoice."""
        found = self.papers
        last = [found[p['event']] for p in reversed(row.get('papers', ())) if p['event'] in found]
        return {'account': last[0][0] if last else None, 'billed': next((b for _, b in last if b), None)}

    def may(self, row_id, row):
        """Whether this connection may have an item: every message it rests on, who pays, and no health bill in Work."""
        if row_id not in self.uses:
            self.ahead([row_id])
        uses = self.uses[row_id]
        if not uses or any(i > 0 and not self.said.get(i) for i in uses) or not self.sided(row_id, row):
            return False
        if not self.own and not any(self.said.get(i) == 'read' for i in uses):
            self.by_hand += all(i < 0 for i in uses)
            return False
        return True

    def among(self, held):
        """Of find.py's rows, those it may have."""
        self.ahead([r['id'] for r in held])
        return [r for r in held if self.may(r['id'], r['row'])]

    def sided(self, row_id, row):
        """Whether the side this connection sees pays for it. In Work never what reads as someone's health, whoever the invoice names: an
        employer can pay for a treatment. Only the owner's own word puts it there."""
        if self.want is None:
            return True
        if (self.payer(row_id, row) == payers.PERSONAL) != (self.want == payers.PERSONAL):
            return False
        if self.want == payers.PERSONAL or {**row, **self.side(row.get('supplier'))}.get('side_by') == 'owner':
            return True
        return not HEALTH.search(' '.join(str(x or '') for x in (row.get('supplier'), row.get('firm'), row.get('plan'), row.get('product'), *(f"{i.get('name')} {i.get('is')}" for i in row.get('items', ())))))

    def row(self, r):
        """subs.section's and bills.section's own question for a row; it is kept, with all its payments."""
        if not self.may(r['id'], r['row']):
            return False
        self.raw[r['id']] = r
        return True


def _names(seen, groups):
    names = {g['id']: g['name'] for g in groups if g.get('name')}
    return lambda payer: 'Personal' if payer == payers.PERSONAL else names.get(payer) or dict(seen.who.all).get(payer) or 'Work'


def _back(row, today):
    """'back' when the page says it can go back now, 'maybe' when only the word that it arrived is missing: an AI has no Not sure to look under, and "nothing" would be wrong."""
    known = row.get('return') or {}
    if (known.get('day') or '') < today or 'back' in row.get('hide', ()):
        return ''
    if any(s == 'back' for s, _ in lines.of(row)):
        return 'back'
    return 'maybe' if any(s == 'back' for s, _ in lines.of({**row, 'return': {**known, 'how': 'owner'}})) else ''


def _within(days, on):
    return days[0] <= str(on)[:10] < days[1]


def _owed(events):
    """[{'total', 'currency', 'on', 'paid'}]: a line's invoices and payments. `on` the invoice's day, `paid` the day it was paid, only with a proof of that."""
    return [{'total': c.get('total'), 'currency': c.get('currency') or '', 'on': (c.get('on') or c.get('at'))[:10],
             'paid': (c['paid'][:10] if isinstance(c['paid'], str) else payments.paid_on(c)[:10]) if c.get('paid') else None} for c in events]


def _money_of(r, view):
    """All of a subscription's, the bills that stand in its line with them."""
    return _owed([*r['row'].get('charges', ()), *(view or {}).get('all_bills', ())])


def _in(days, owed):
    return any(_within(days, x['paid'] or x['on']) or _within(days, x['on']) for x in owed)


def _added(owed):
    out = {}
    for x in owed:
        if x['total']:
            out[x['currency']] = out.get(x['currency'], 0) + Decimal(x['total'])
    return [_money(t, c) for c, t in sorted(out.items())]


def _apart(owed, days):
    """What was paid on those days, by the day it was paid, and what was invoiced on them without a proof of payment."""
    return {'paid': _added(x for x in owed if x['paid'] and _within(days, x['paid'])), 'invoiced_no_proof_of_payment': _added(x for x in owed if not x['paid'] and _within(days, x['on']))}


def _purchase(row_id, row):
    parcels = [_some({'state': 'went back to the shop, not delivered' if p.get('back') else find.STATES.get(p.get('state'), 'on its way'), 'carrier': _mark(p.get('carrier')), 'expected': p.get('expected'),
                      'since': str(p.get('at') or '')[:10], 'pick_up_at': _mark(p.get('place')) if p.get('state') == 'pickup' else None,
                      'pick_up_until': p.get('until') if p.get('state') == 'pickup' else None}) for p in row.get('parcels', ())[:4]]
    return _some({'id': row_id, 'kind': 'purchase', 'shop': _mark(row.get('supplier')), 'things': [_mark(i['name']) for i in row.get('items', ())[:ITEMS]], 'bought': row.get('bought_on'),
                  'day_is': 'of the email' if row.get('bought_by') == 'mail' else None, 'total': _money(row.get('total'), row.get('currency')),
                  'refunded': [_money(x['total'], x['currency']) for x in row.get('refunds', ())], 'canceled': row.get('canceled') and True, 'paid_on': (row.get('paid') or {}).get('on'), 'parcels': parcels, 'return_by': _day(row.get('return')),
                  'warranty_until': _day(row.get('warranty')), 'not_sure': 'far more than this company usually costs' if row.get('odd') else 'only an invoice, from a sender that sent nothing else' if row.get('unconfirmed') else None})


def _contract(r, view, name, ended, have, own, days):
    row, view = r['row'], view or {}
    has = lambda k: view.get(k) or row.get(k)
    yearly, code = payers._a_year(row, rows.A_YEAR) if not (row.get('trial') or row.get('canceled') or ended) else (None, '')
    price = _money(row.get('price'), row.get('currency'))
    title, supplier = view.get('name') or subs._title(row), papers.shown_name(row.get('supplier'))
    return _some({'id': r['id'], 'kind': 'subscription', 'name': _mark(title), 'company': _mark(supplier) if supplier.casefold() != title.casefold() else None, 'what': row.get('utility'),
                  'price': price and price + (f" {find.PER[row['period']]}" if row.get('period') else ''), 'differs_each_time': payers.varies(row), 'a_year': {'amount': _money(yearly, code), 'how': (
                      'last yearly bill' if (row.get('yearly') or {}).get('how') == 'settlement' else find.HOW['worked out'])} if yearly is not None else None,
                  'in_that_time': _some(_apart(_money_of(r, view), days)) if days else None, 'next_payment': None if ended else _day(has('next')), 'trial': row.get('trial') and True,
                  'ends' if not row.get('renews') else 'renews_after': row.get('ends'), 'cancel_by': row.get('notice_by'), 'new_price': row.get('change') and {'amount': _money(row['change']['price'], row['change']['currency']), 'from': row['change'].get('from')},
                  'charged_after_canceled': row.get('after') and {'on': row['after']['on'], 'amount': _money(row['after']['total'], row['after']['currency'])},
                  'status': 'canceled' if row.get('canceled') else 'ended, as far as the emails say' if ended else None, 'paid_by': name})


def _bill(line, name, days):
    shown = [x for x in _owed(line['all_bills']) if not days or _in(days, [x])]
    return _some({'id': line['id'], 'kind': 'bill', 'company': _mark(line['name']), 'invoiced_past_year': _some({'total': _money(line.get('total'), line.get('currency')), 'bills': line['n'], 'without_amount': line.get('missing')}),
                  'bills': [_some({'day': x['on'], 'amount': _money(x['total'], x['currency']), 'paid_on': x['paid']}) for x in shown[:ITEMS]],
                  'bills_not_shown': max(0, len(shown) - ITEMS), 'paid_by': name})


def _voucher(line):
    return _some({'id': line['id'], 'kind': 'voucher', 'what': line.get('document'), 'name': _mark(line['name']), 'from': _mark(line.get('supplier')), 'worth': _money(line.get('price'), line.get('currency')),
                  'next_check' if line.get('document') == 'inspection' else 'counts_until': line.get('ends')})


def _held(seen, today, bare=False):
    """Everything this connection may have, as the page has it: {'purchase': [(id, row)], 'subs': section, 'ended': [r], 'bills': section, 'docs': [line]}.
    bare: without the bills, which take the longest and which what was bought doesn't need."""
    db = seen.db
    buys, part = [], []
    ids = [r[0] for r in db.execute('SELECT id FROM admin_buys ORDER BY bought_on DESC,id DESC')]
    for start in range(0, len(ids), READ):  # only what may be seen counts toward ALL
        rows_ = {r['id']: json.loads(r['said']) for r in db.execute('SELECT id,said FROM admin_buys WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids[start:start + READ]),))}
        seen.ahead(rows_)
        buys += [(i, rows_[i]) for i in ids[start:start + READ] if i in rows_ and seen.may(i, rows_[i])]
        if len(buys) >= ALL and start + READ < len(ids):
            part.append(f"purchases from before {buys[-1][1]['bought_on']} are left out, also in the totals")
            break
    apart = {r[0]: r[1] for r in db.execute("SELECT row_id,section FROM admin_lines WHERE section IN ('bill','none')")}
    contracts = [r[0] for r in db.execute("SELECT id FROM admin_contracts WHERE kind<>'document'")]
    if len(contracts) > subs.READ:
        part.append(f'only the newest {subs.READ} subscriptions are read')
    seen.ahead(contracts)
    seen.payer('', {})  # who pays, once for all
    listed = subs.section(db, today, ALL, seen.accounts, seen.owner, seen=seen.row, of=seen.of)
    shown = {r['id'] for r in listed['rows']}
    again = payers.doubles(list(seen.raw.values()))
    ended = [r for i, r in seen.raw.items() if i not in shown and i not in again]
    bills_ = {'rows': []} if bare else bills.section(db, listed, seen.accounts, seen.owner, today, seen=seen.row, of=seen.of)
    docs = documents.section(db, today, ALL)['rows']
    return {'purchase': [(i, row) for i, row in buys if i not in apart and not row.get('only_parcel')], 'loose': [(i, row) for i, row in buys if row.get('only_parcel')], 'partial': part,
            'subs': listed, 'ended': ended, 'bills': bills_, 'docs': [d for d in docs if seen.may(d['id'], d)]}


def _finds(db, query, may):
    """(id, its words) -> how well it answers the query, 0 for not at all: every word in what it says, or by the papers' own words ("phone" for a Voltaro P9). may: the ids
    it may see, so what is hidden never decides what is good enough."""
    words = [w for w in (papers.plain(w).casefold() for w in str(query).split()) if w][:8]
    by, _ = find.by_words(db, words, lambda held: [r for r in held if r['id'] in may], 2 * ALL)
    most = max((r['hits'] for r in by), default=0)
    by = {r['id']: r['hits'] for r in by if r['hits'] >= max(1, most - 1)}

    def score(row_id, *said, of=()):
        text = papers.plain(' '.join(str(x or '') for x in said)).casefold()
        return 100 if words and all(w in text for w in words) else max(by.get(i, 0) for i in (row_id, *of))
    return score


def _said(row):
    return (row.get('supplier'), row.get('plan'), row.get('product'), row.get('utility'), row.get('number'), *(row.get('senders') or ()), *(f"{i['name']} {i.get('is', '')}" for i in row.get('items', ())))


def _sums(found, today, own, have, days, groups):
    """The totals over all that was found, not only over what is shown."""
    of = lambda kind: [x for x in found if x['kind'] == kind]
    out, spent = {}, find.sums([{'kind': 'purchase', 'row': x['row']} for x in of('purchase')])
    money = lambda amounts: [_money(t, c) for c, t in sorted(amounts.items())]
    counted = [x['row'] for x in of('purchase') if not any(x['row'].get(k) for k in ('canceled', 'unconfirmed', 'only_parcel'))]
    if of('purchase'):
        out['purchases'] = _some({'count': spent['purchases'], 'total': money(spent['spent']), 'of_which_paid': _added({'total': r.get('total'), 'currency': r.get('currency') or ''} for r in counted if r.get('paid')) or 'no proof of payment seen', 'refunded': money(spent['back']), 'without_amount': spent['without']})
    running = [x for x in of('subscription') if not x['ended']]
    if of('subscription'):
        by = {}
        for x in running:
            by.setdefault(x['payer'], []).append(x['r'])
        costs = []
        for payer, of_them in by.items():
            each = [payers.total([r], rows.A_YEAR, own, have) for r in of_them]
            costs.append(_some({'paid_by': groups(payer), 'count': len(of_them), 'a_year': _money(payers.total(of_them, rows.A_YEAR, own, have), own), 'without_yearly_cost': sum(x is None for x in each)}))
        out['subscriptions'] = costs
        if days:
            out['subscriptions_in_that_time'] = _some(_apart([y for x in of('subscription') for y in _money_of(x['r'], x['view'])], days)) or 'no payment or invoice seen'
        elif any(len({(r['row'].get('yearly') or {}).get('currency'), own}) > 1 for of_them in by.values() for r in of_them if r['row'].get('yearly')):
            out['converted'] = f'Amounts in other currencies are turned into {own} at the European Central Bank’s rate.'
    if billers := of('bill'):
        owed = [y for x in billers for y in _owed(x['line']['all_bills'])]
        time = days or (bills._since(today), '9999')
        invoiced = [y for y in owed if _within(time, y['on'])]
        out['bills'] = _some({'companies': len(billers), 'invoiced_in_that_time' if days else 'invoiced_past_year': _added(invoiced), 'without_amount': sum(not y['total'] for y in invoiced),
                              'of_which_paid' if not days else 'paid_in_that_time': _added(y for y in (owed if days else invoiced) if y['paid'] and (not days or _within(days, y['paid']))) or 'no proof of payment seen'})
    return out


def _span(args):
    ai_message_search.dates(args)  # says what is wrong with them
    return (args.get('after') or '0000', args.get('before') or '9999') if args.get('after') or args.get('before') else None


def _payer(seen, said, groups):
    """The payers a name means."""
    want = ' '.join(str(said).split()).casefold()
    if want in ('personal', 'work', 'company', 'my company'):
        return {payers.PERSONAL} if want == 'personal' else {i for i in (*seen.who.ids, payers.WORK) if i != payers.PERSONAL}
    ids = {i for i in seen.who.ids if want and want in groups(i).casefold()}
    if not ids:
        raise ValueError('Nobody pays under that name here. Use: ' + ', '.join(sorted({groups(i) for i in seen.who.ids if seen.want is None or (i == payers.PERSONAL) == (seen.want == payers.PERSONAL)})))
    return ids


def _matches(seen, args, today):
    """(what was asked for, best first: {'kind', 'id', 'day', 'payer', 'row' | 'r' | 'line'}; the sections read; the days; the payers' names)."""
    kind, query, days = args.get('kind'), args.get('query'), _span(args)
    kind = kind or (None if query else 'purchase')
    held = _held(seen, today, kind in ('purchase', 'parcel', 'return', 'voucher'))
    groups = _names(seen, held['subs']['groups'])
    score = _finds(seen.db, query, {i for i, _ in held['purchase'] + held['loose']} | set(seen.raw) | {d['id'] for d in held['docs']}) if query else lambda *_, **__: 1
    way = {r[0] for r in seen.db.execute("SELECT row_id FROM admin_lines WHERE section='way' AND until>=?", (today,))}
    wants, found = lambda k: kind in (None, k), []

    def add(what, row_id, day, payer, hits, **more):
        if hits:
            found.append({'kind': what, 'id': row_id, 'day': day or '', 'payer': payer, 'hits': hits, **more})
    if kind in (None, 'purchase', 'parcel', 'return'):
        # who pays for a purchase: the owner's own word, a company on the invoice, else the side of its mailbox
        for i, row in held['purchase'] + (held['loose'] if kind == 'parcel' or query else []):
            if kind == 'parcel' and i not in way or kind == 'return' and not _back(row, today) or days and not _within(days, row['bought_on']):
                continue
            add('purchase', i, row['bought_on'], seen.payer(i, row), score(i, *_said(row)), row=row)
    if wants('subscription'):
        for view in held['subs']['rows']:
            r = seen.raw[view['id']]
            if days and not _in(days, _money_of(r, view)):
                continue
            add('subscription', r['id'], '', view['payer'], score(r['id'], view['name'], *_said(r['row'])), r=r, view=view, ended=False)
        for r in held['ended'] if query or days else ():
            if not days or _in(days, _money_of(r, None)):
                add('subscription', r['id'], '', seen.payer(r['id'], r['row']), score(r['id'], *_said(r['row'])), r=r, view=None, ended=True)
    if wants('bill'):
        for line in held['bills']['rows']:
            if _in(days, _owed(line['all_bills'])) if days else query or line['n']:  # without either: those of the past year, as the page
                add('bill', line['id'], line['bills'][0]['at'], line['payer'], score(line['id'], line['name'], of=line.get('of', ())), line=line)
    if wants('voucher') and not days:
        for line in held['docs']:
            add('voucher', line['id'], line.get('ends'), seen.payer(line['id'], line), score(line['id'], line['name'], line.get('supplier'), line.get('document')), line=line)
    if query:
        top = max((x['hits'] for x in found), default=0)
        found = [x for x in found if top < 100 or x['hits'] >= 100]
    if args.get('paid_by'):
        ids = _payer(seen, args['paid_by'], groups)
        found = [x for x in found if x['payer'] in ids]
    if kind in ('parcel', 'return'):  # what needs them first
        found.sort(key=lambda x: page._urgent(x['row']) if kind == 'parcel' else x['row']['return']['day'])
    return found, held, days, groups


def _shown(x, seen, days, groups, own, have):
    if x['kind'] == 'purchase':
        return {**_purchase(x['id'], x['row']), 'paid_by': groups(x['payer']), **({'arrived': 'no email says so yet'} if _back(x['row'], timeutil.local_day_text(timeutil.now())) == 'maybe' else {})}
    if x['kind'] == 'subscription':
        return _contract(x['r'], x['view'], groups(x['payer']), x['ended'], have, own, days)
    return _bill(x['line'], groups(x['payer']), days) if x['kind'] == 'bill' else _voucher(x['line'])


def listed(app, connection, args):
    """list_purchases: (result, the line in Activity)."""
    limit, offset = min(max(int(args.get('limit') or LIMIT), 1), MOST), max(int(args.get('offset') or 0), 0)
    stamp = timeutil.now()
    today = timeutil.local_day_text(stamp)
    with app.store.connect() as db:
        subs.subscriptions.ensure(db)
        seen = Seen(app, db, connection, args.get('area') or None)
        found, held, days, groups = _matches(seen, args, today)
        own, have = payers.home(db), rates.held(db)
        out = [_shown(x, seen, days, groups, own, have) for x in found[offset:offset + limit]]
        reading = page.reading(db, stamp, any(a.get('service') in MAIL_SERVICES for a in seen.accounts))
        result = {'items': out, 'found': len(found), 'totals': _sums(found, today, own, have, days, groups), 'today': today}
        by_hand = seen.by_hand
    if offset + len(out) < len(found):
        result['next_offset'] = offset + len(out)
    if days and any(x['kind'] == 'subscription' and x['r']['row'].get('more') and days[0] < x['r']['row']['charges'][0]['on'] for x in found):
        held['partial'].append('older payments of a subscription are no longer kept one by one')
    if held['partial']:
        result['partial'] = 'Not all of it: ' + '; '.join(held['partial']) + '.'
    if reading is not None:
        result['still_reading'] = 'The Machine has not begun to read older mail for this yet: what was bought can be missing, also in the totals.' if reading.get('starts') else 'The Machine still reads older mail' + (f", and is back to {reading['to']}" if reading.get('to') else '') + ': what is older can be missing, also in the totals.'
    if not found:
        result['nothing'] = 'Nothing in Admin fits this' + (': try other words or the shop’s name, or ask, which reads their messages too.' if args.get('query') else '.')
    result['note'] = NOTE + (' ' + BY_HAND if by_hand else '')
    return result, i18n.t('{} purchases and bills', len(out))


def _item_emails(seen, row_id, papers_):
    """The emails it comes from that this connection may open: id, day, subject and what it is. Never the name of a file: account numbers stand in those."""
    may, roles = set(seen.messages(row_id)), {}
    for p in papers_:
        roles.setdefault(p['event'], p.get('role'))
    ids = sorted(may, reverse=True)
    at = {r['id']: r for r in seen.db.execute('SELECT id,occurred_at,title FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    out = [_some({'id': i, 'what': roles.get(i), 'day': at[i]['occurred_at'][:10], 'subject': _mark(ai_access.readable(at[i]['title']))}) for i in ids if i in at]
    first = {'invoice': 0, 'receipt': 1, 'order': 2, 'contract': 3}
    return sorted(out, key=lambda e: first.get(e.get('what'), 9))[:EMAILS], len(ids)


def one(app, connection, args):
    """get_purchase: (result, the line in Activity)."""
    stamp = timeutil.now()
    today, row_id = timeutil.local_day_text(stamp), str(args.get('id') or '')[:80]
    with app.store.connect() as db:
        subs.subscriptions.ensure(db)
        seen = Seen(app, db, connection)
        bought = row_id[:2] == 'b:' and not db.execute("SELECT 1 FROM admin_lines WHERE row_id=? AND section='bill'", (row_id,)).fetchone()
        held = _held(seen, today, bought)
        groups, own, have = _names(seen, held['subs']['groups']), payers.home(db), rates.held(db)
        rows_ = {**dict(held['purchase']), **dict(held['loose'])}
        views = {v['id']: v for v in held['subs']['rows']}
        line = next((x for x in (*held['bills']['rows'], *held['docs']) if x['id'] == row_id), None)
        ended = next((r for r in held['ended'] if r['id'] == row_id), None)
        if row_id in rows_:
            row = rows_[row_id]
            item = {**_purchase(row_id, row), 'paid_by': groups(seen.payer(row_id, row)),
                    'things': [_some({'name': _mark(i['name']), 'count': i.get('qty'), 'price': _money(i.get('price'), row.get('currency'))}) for i in row.get('items', ())[:MOST]],
                    'order_number': ai_access.untrusted(_clean(row.get('number')), 'messages') or None, 'proof_of_payment': (row.get('paid') or {}).get('on') or 'none seen'}
            papers_ = row['papers']
        elif row_id in views or ended:
            r = seen.raw[row_id]
            item, papers_ = _contract(r, views.get(row_id), groups(views[row_id]['payer'] if row_id in views else seen.payer(row_id, r['row'])), bool(ended), have, own, None), r['row']['papers']
            owed = sorted(_money_of(r, views.get(row_id)), key=lambda x: x['paid'] or x['on'], reverse=True)
            item['payments'] = [_some({'paid_on': x['paid'], 'amount': _money(x['total'], x['currency'])}) for x in owed if x['paid']][:CHARGES]
            item['invoices_no_proof_of_payment'] = [_some({'day': x['on'], 'amount': _money(x['total'], x['currency'])}) for x in owed if not x['paid']][:CHARGES]
        elif line:
            item, papers_ = (_bill({**line}, groups(line['payer']), None), []) if 'bills' in line else (_voucher(line), line.get('papers') or [])
            if 'bills' in line:
                item['bills'] = [_some({'day': b['at'], 'amount': _money(b.get('total'), b.get('currency')), 'paid_on': b.get('paid'), 'email': b['event'] if seen.said.get(b['event']) == 'read' else None}) for b in line['bills']]
        else:
            raise ValueError('No such purchase or bill here. Take an id from list_purchases.')
        emails, n = _item_emails(seen, row_id, papers_)
    return {**_some({**item, 'emails': emails, 'emails_in_all': n if n > len(emails) else None}), 'note': NOTE + ' Open an email with read_thread and its id.'}, i18n.t('{} purchases and bills', 1)
