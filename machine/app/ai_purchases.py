"""What the owner bought and pays for, for connected AIs: list_purchases and get_purchase (docs/ai-connections.md, Purchases and bills). The same
lines and sums as the Admin page (machine/admin): plain code, no model call, nothing changed or sent.

It comes from the owner's messages, so a connection needs Messages on, and an item is given only when
- one of the messages it rests on is an email this connection's read_thread gives, and none of the others is kept from it (area, exclusions,
  kept private, sensitive, Only you), so one that rests on nothing but the owner's own typing isn't here;
- it is paid by that side, for a connection with Work or Personal only. A mailbox alone is a guess: from a work mailbox, what reads as someone's
  health stays out too.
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
from machine.store import first_pass
import timeutil

LIMIT, MOST, ALL = 10, 30, 10_000
ITEMS, CHARGES, EMAILS = 4, 13, 12
KINDS = {'purchase': 'purchase', 'subscription': 'subscription', 'utility': 'subscription', 'document': 'voucher'}
# Only a second lock, for a private bill in a work mailbox that nobody sorted yet: starts of words, in the languages most mail here is in
HEALTH = re.compile(r'(?i)(?<!\w)(?:pharma|farma|apothe|apote[ek]|clinic|klini|hospit|hôpit|zieken|kranken|doctor|dokter|médec|medic|medisch|mediz|dentist|dental|tandarts|zahn|dentaire|'
                    r'physio|kinesi|kiné|fysio|psych|therap|optic|optik|opticien|mutual|mutuel|santé|gezond|gesundheit|health|salud|salute|saúde|zdrow|farmac|laborator)')
IBAN = re.compile(r'(?<![A-Z0-9])[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?(?![A-Z0-9])')
CARD = re.compile(r'(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)')
NOTE = ("Worked out by The Machine from the owner's emails. Use the totals as they are, never add amounts up yourself. A `how` says which days and amounts were worked out. "
        'It sees no bank account: say "no proof of payment", never "unpaid". To change or cancel one, the owner opens Admin in The Machine.')
BY_HAND = 'What the owner typed in themselves, without an email, is only in The Machine.'


def _clean(text):
    """A name or number out of a mail, without anything that looks like a bank or card number."""
    return CARD.sub('…', IBAN.sub('…', ' '.join(str(text or '').split())))[:160]


def _mark(text):
    return ai_access.untrusted(_clean(text), 'messages')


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
        self.said, self.uses, self.raw, self.by_hand = {}, {}, {}, 0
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
        self._look(sorted(set().union(*(self.uses[i] for i in new)) if new else ()))

    def ids_of(self, ids):
        """All of them: may() decides, per item."""
        return set(ids)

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

    def may(self, row_id, row, sided=None):
        sided = sided or self.sided
        if row_id not in self.uses:
            self.ahead([row_id])
        uses = self.uses[row_id]
        if not uses or any(i > 0 and not self.said.get(i) for i in uses):
            return False
        if not self.own and not any(self.said.get(i) == 'read' for i in uses):
            self.by_hand += all(i < 0 for i in uses) and sided(row)
            return False
        return sided(row)

    def sided(self, row, group=None):
        """Whether the side this connection sees pays for it."""
        if self.want is None:
            return True
        row = {**row, **payers.side(self.db, row.get('supplier'))}
        side = payers.PERSONAL if group == payers.PERSONAL else row.get('side') or payers.PERSONAL
        return side == self.want and not self.health(row)

    def health(self, row):
        said = ' '.join(str(x or '') for x in (row.get('supplier'), row.get('firm'), row.get('plan'), *(f"{i.get('name')} {i.get('is')}" for i in row.get('items', ()))))
        return bool(self.want == payers.WORK and row.get('side_by') not in ('owner', 'billed') and HEALTH.search(said))

    def contract(self, r):
        """subs.section's own question for a row; the row itself is kept, with all its payments."""
        if not self.may(r['id'], r['row']) or not self.sided(r['row'], self.who.group(r)):
            return False
        self.raw[r['id']] = r
        return True

    def bill(self, r):
        """bills.section's question: its messages only. Who pays is known when a company's bills are together (one of them can move the others),
        so its lines are looked at afterwards (pays)."""
        return self.may(r['id'], r['row'], lambda row: not self.health(row))

    def pays(self, payer):
        return self.want is None or (payer == payers.PERSONAL) == (self.want == payers.PERSONAL)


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


def _purchase(row_id, row):
    parcels = [_some({'state': 'went back to the shop, not delivered' if p.get('back') else find.STATES.get(p.get('state'), 'on its way'), 'carrier': _mark(p.get('carrier')), 'expected': p.get('expected'),
                      'since': str(p.get('at') or '')[:10], 'pick_up_at': _mark(p.get('place')) if p.get('state') == 'pickup' else None,
                      'pick_up_until': p.get('until') if p.get('state') == 'pickup' else None}) for p in row.get('parcels', ())[:4]]
    return _some({'id': row_id, 'kind': 'purchase', 'shop': _mark(row.get('supplier')), 'things': [_mark(i['name']) for i in row.get('items', ())[:ITEMS]], 'bought': row.get('bought_on'),
                  'day_is': 'of the email' if row.get('bought_by') == 'mail' else None, 'total': _money(row.get('total'), row.get('currency')),
                  'refunded': [_money(x['total'], x['currency']) for x in row.get('refunds', ())], 'canceled': row.get('canceled') and True, 'parcels': parcels, 'return_by': _day(row.get('return')),
                  'warranty_until': _day(row.get('warranty')), 'not_sure': 'far more than this company usually costs' if row.get('odd') else 'only an invoice, from a sender that sent nothing else' if row.get('unconfirmed') else None})


def _contract(r, view, name, ended, have, own, days):
    row, view = r['row'], view or {}
    has = lambda k: view.get(k) or row.get(k)
    yearly, code = payers._a_year(row, rows.A_YEAR) if not (row.get('trial') or row.get('canceled') or ended) else (None, '')
    paid = {}
    for c in row.get('charges', ()) if days else ():
        if _within(days, c['on']):
            paid[c['currency']] = paid.get(c['currency'], 0) + Decimal(c['total'])
    price = _money(row.get('price'), row.get('currency'))
    title, supplier = view.get('name') or subs._title(row), papers.shown_name(row.get('supplier'))
    return _some({'id': r['id'], 'kind': 'subscription', 'name': _mark(title), 'company': _mark(supplier) if supplier.casefold() != title.casefold() else None, 'what': row.get('utility'),
                  'price': price and price + (f" {find.PER[row['period']]}" if row.get('period') else ''), 'differs_each_time': payers.varies(row), 'a_year': {'amount': _money(yearly, code), 'how': (
                      'last yearly bill' if (row.get('yearly') or {}).get('how') == 'settlement' else find.HOW['worked out'])} if yearly is not None else None,
                  'paid_in_that_time': [_money(t, c) for c, t in sorted(paid.items())], 'next_payment': None if ended else _day(has('next')), 'trial': row.get('trial') and True,
                  'ends' if not row.get('renews') else 'renews_after': row.get('ends'), 'cancel_by': row.get('notice_by'), 'new_price': row.get('change') and {'amount': _money(row['change']['price'], row['change']['currency']), 'from': row['change'].get('from')},
                  'charged_after_canceled': row.get('after') and {'on': row['after']['on'], 'amount': _money(row['after']['total'], row['after']['currency'])},
                  'status': 'canceled' if row.get('canceled') else 'ended, as far as the emails say' if ended else None, 'paid_by': name})


def _bill(line, name, days):
    shown = [b for b in line['bills'] if not days or _within(days, b['at'])]
    return _some({'id': line['id'], 'kind': 'bill', 'company': _mark(line['name']), 'past_year': _some({'total': _money(line.get('total'), line.get('currency')), 'bills': line['n'], 'without_amount': line.get('missing')}),
                  'bills': [_some({'day': b['at'], 'amount': _money(b.get('total'), b.get('currency'))}) for b in shown[:ITEMS]], 'paid_by': name})


def _voucher(line):
    return _some({'id': line['id'], 'kind': 'voucher', 'what': line.get('document'), 'name': _mark(line['name']), 'from': _mark(line.get('supplier')), 'worth': _money(line.get('price'), line.get('currency')),
                  'next_check' if line.get('document') == 'inspection' else 'counts_until': line.get('ends')})


def _held(seen, today, days=None):
    """Everything this connection may have, as the page has it: {'purchase': [(id, row)], 'subs': section, 'ended': [r], 'bills': section, 'docs': [line]}."""
    db = seen.db
    buys = [(r['id'], json.loads(r['said'])) for r in db.execute('SELECT id,said FROM admin_buys ORDER BY bought_on DESC,id DESC LIMIT ?', (ALL,))]
    apart = {r[0]: r[1] for r in db.execute("SELECT row_id,section FROM admin_lines WHERE section IN ('bill','none')")}
    seen.ahead([i for i, _ in buys] + [r[0] for r in db.execute('SELECT id FROM admin_contracts')])
    listed = subs.section(db, today, ALL, seen.accounts, seen.owner, seen=seen.contract)
    shown = {r['id'] for r in listed['rows']}
    again = payers.doubles(list(seen.raw.values()))
    ended = [r for i, r in seen.raw.items() if i not in shown and i not in again]
    bills_ = bills.section(db, listed, seen.accounts, seen.owner, today, seen=seen.bill)
    bills_['rows'] = [line for line in bills_['rows'] if seen.pays(line['payer'])]
    docs = documents.section(db, today, ALL)['rows']
    return {'purchase': [(i, row) for i, row in buys if i not in apart and not row.get('only_parcel') and seen.may(i, row)], 'loose': [(i, row) for i, row in buys if row.get('only_parcel') and seen.may(i, row)],
            'subs': listed, 'ended': ended, 'bills': bills_, 'docs': [d for d in docs if seen.may(d['id'], d)]}


def _finds(db, query):
    """(id, its words) -> how well it answers the query, 0 for not at all: every word in what it says, or by the papers' own words ("phone" for a Voltaro P9)."""
    words = [w for w in (papers.plain(w).casefold() for w in str(query).split()) if w][:8]
    by, _ = find.by_words(db, words)
    most = max((r['hits'] for r in by), default=0)
    by = {r['id']: r['hits'] for r in by if r['hits'] >= max(1, most - 1)}

    def score(row_id, *said):
        text = papers.plain(' '.join(str(x or '') for x in said)).casefold()
        return 100 if words and all(w in text for w in words) else by.get(row_id, 0)
    return score


def _said(row):
    return (row.get('supplier'), row.get('plan'), row.get('product'), row.get('utility'), row.get('number'), *(row.get('senders') or ()), *(f"{i['name']} {i.get('is', '')}" for i in row.get('items', ())))


def _sums(found, seen, own, have, days, groups):
    """The totals over all that was found, not only over what is shown."""
    of = lambda kind: [x for x in found if x['kind'] == kind]
    out, spent = {}, find.sums([{'kind': 'purchase', 'row': x['row']} for x in of('purchase')])
    money = lambda amounts: [_money(t, c) for c, t in sorted(amounts.items())]
    if of('purchase'):
        out['purchases'] = _some({'count': spent['purchases'], 'total': money(spent['spent']), 'refunded': money(spent['back']), 'without_amount': spent['without']})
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
            paid = {}
            for x in of('subscription'):
                for c in x['r']['row'].get('charges', ()):
                    if _within(days, c['on']):
                        paid[c['currency']] = paid.get(c['currency'], 0) + Decimal(c['total'])
            out['subscriptions_paid_in_that_time'] = money(paid) or 'no payment seen'
        elif any(len({(r['row'].get('yearly') or {}).get('currency'), own}) > 1 for of_them in by.values() for r in of_them if r['row'].get('yearly')):
            out['converted'] = f'Amounts in other currencies are turned into {own} at the European Central Bank’s rate.'
    if billers := of('bill'):
        billed, bare = {}, 0
        for x in billers:
            if days:
                for b in x['line']['bills']:
                    if _within(days, b['at']):
                        if b.get('total'):
                            billed[b.get('currency') or ''] = billed.get(b.get('currency') or '', 0) + Decimal(b['total'])
                        else:
                            bare += 1
            elif x['line'].get('total'):
                billed[x['line']['currency']] = billed.get(x['line']['currency'], 0) + Decimal(x['line']['total'])
            bare += 0 if days else x['line'].get('missing', 0)
        out['bills'] = _some({'companies': len(billers), 'in_that_time' if days else 'past_year': money(billed), 'without_amount': bare,
                              'at_least': any(x['line']['n'] > len(x['line']['bills']) for x in billers) if days else None})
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
    held = _held(seen, today)
    groups = _names(seen, held['subs']['groups'])
    score = _finds(seen.db, query) if query else lambda *_: 1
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
            side = payers.side(seen.db, row.get('supplier')).get('side') or row.get('side')
            add('purchase', i, row['bought_on'], payers.PERSONAL if side != payers.WORK else seen.who.group({'row': {**row, 'side': side}}), score(i, *_said(row)), row=row)
    if wants('subscription'):
        for view in held['subs']['rows']:
            r = seen.raw[view['id']]
            add('subscription', r['id'], '', view['payer'], score(r['id'], view['name'], *_said(r['row'])), r=r, view=view, ended=False)
        for r in held['ended'] if query or days else ():
            if not days or any(_within(days, c['on']) for c in r['row'].get('charges', ())):
                add('subscription', r['id'], '', seen.who.group(r), score(r['id'], *_said(r['row'])), r=r, view=None, ended=True)
    if wants('bill'):
        for line in held['bills']['rows']:
            if not days or any(_within(days, b['at']) for b in line['bills']):
                add('bill', line['id'], line['bills'][0]['at'], line['payer'], score(line['id'], line['name']), line=line)
    if wants('voucher') and not days:
        for line in held['docs']:
            add('voucher', line['id'], line.get('ends'), line.get('side') or payers.PERSONAL, score(line['id'], line['name'], line.get('supplier'), line.get('document')), line=line)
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
        reading = page.reading(db, stamp)
        result = {'items': out, 'found': len(found), 'totals': _sums(found, seen, own, have, days, groups), 'today': today}
        by_hand = seen.by_hand
    if offset + len(out) < len(found):
        result['next_offset'] = offset + len(out)
    if reading is not None:
        result['still_reading'] = 'The Machine still reads older mail' + (f", and is back to {reading['to']}" if reading.get('to') else '') + ': what is older can be missing, also in the totals.'
    if not found:
        result['nothing'] = 'Nothing in Admin fits this' + (': try other words or the shop’s name, or ask, which reads their messages too.' if args.get('query') else '.')
    result['note'] = NOTE + (' ' + BY_HAND if by_hand else '')
    return result, i18n.t('{} purchases and bills', len(out))


def _item_emails(seen, row_id, papers_):
    """The emails it comes from that this connection may open: id, day, what it is, and its files' names."""
    may, roles = set(seen.messages(row_id)), {}
    for p in papers_:
        roles.setdefault(p['event'], p.get('role'))
    ids = sorted(may, reverse=True)
    at = {r['id']: r for r in seen.db.execute('SELECT id,occurred_at,title,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    out = [_some({'id': i, 'what': roles.get(i), 'day': at[i]['occurred_at'][:10], 'subject': _mark(ai_access.readable(at[i]['title'])),
                  'files': [_mark(a['name']) for a in first_pass.meta(at[i]).get('attachments') or () if isinstance(a, dict) and a.get('name')][:ITEMS]}) for i in ids if i in at]
    first = {'invoice': 0, 'receipt': 1, 'order': 2, 'contract': 3}
    return sorted(out, key=lambda e: first.get(e.get('what'), 9))[:EMAILS], len(ids)


def one(app, connection, args):
    """get_purchase: (result, the line in Activity)."""
    stamp = timeutil.now()
    today, row_id = timeutil.local_day_text(stamp), str(args.get('id') or '')[:80]
    with app.store.connect() as db:
        subs.subscriptions.ensure(db)
        seen = Seen(app, db, connection)
        held = _held(seen, today)
        groups, own, have = _names(seen, held['subs']['groups']), payers.home(db), rates.held(db)
        rows_ = {**dict(held['purchase']), **dict(held['loose'])}
        views = {v['id']: v for v in held['subs']['rows']}
        line = next((x for x in (*held['bills']['rows'], *held['docs']) if x['id'] == row_id), None)
        ended = next((r for r in held['ended'] if r['id'] == row_id), None)
        if row_id in rows_:
            row = rows_[row_id]
            side = payers.side(db, row.get('supplier')).get('side') or row.get('side')
            item = {**_purchase(row_id, row), 'paid_by': groups(payers.PERSONAL if side != payers.WORK else seen.who.group({'row': {**row, 'side': side}})),
                    'things': [_some({'name': _mark(i['name']), 'count': i.get('qty'), 'price': _money(i.get('price'), row.get('currency'))}) for i in row.get('items', ())[:MOST]],
                    'order_number': _mark(row.get('number')) or None, 'proof_of_payment': (row.get('paid') or {}).get('on') or 'none seen'}
            papers_ = row['papers']
        elif row_id in views or ended:
            r = seen.raw[row_id]
            item, papers_ = _contract(r, views.get(row_id), groups(views[row_id]['payer'] if row_id in views else seen.who.group(r)), bool(ended), have, own, None), r['row']['papers']
            item['payments'] = [_some({'day': payments.paid_on(c), 'amount': _money(c['total'], c['currency']), 'proof_of_payment': bool(c.get('paid'))}) for c in r['row'].get('charges', ())[-CHARGES:]][::-1]
            item['bills'] = [_some({'day': b['at'], 'amount': _money(b.get('total'), b.get('currency'))}) for b in views.get(row_id, {}).get('bills', ())]
        elif line:
            item, papers_ = (_bill({**line}, groups(line['payer']), None), []) if 'bills' in line else (_voucher(line), line.get('papers') or [])
            if 'bills' in line:
                item['bills'] = [_some({'day': b['at'], 'amount': _money(b.get('total'), b.get('currency')), 'email': b['event'] if seen.said.get(b['event']) == 'read' else None}) for b in line['bills']]
        else:
            raise ValueError('No such purchase or bill here. Take an id from list_purchases.')
        emails, n = _item_emails(seen, row_id, papers_)
    return {**_some({**item, 'emails': emails, 'emails_in_all': n if n > len(emails) else None}), 'note': NOTE + ' Open an email with read_thread and its id.'}, i18n.t('{} purchases and bills', 1)
