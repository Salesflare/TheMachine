"""The Rust kernel (rust/) behind day_kernel.Day's interface: scan(owner) and sums(ctx, skip) give the same data. A day with
a value Rust has no rule for (rust_day.Unusual) is summed up by day_kernel.py as a whole, so nothing is ever guessed.

BUILD: cargo build --release in rust/, then the library next to this file as rust_day.so (build.sh)."""
import datetime as dt
import json
import time

import rust_day

import day_kernel
import graph
import mail_senders
import onepass
from graph import FREEMAIL, GENERIC_NAMES, org_from_name, person_name, plain_name, relayed, room_like, thread_key, touches
from graph_joins import CRM_KINDS  # noqa: F401  (the rule Rust has as text)
from machine.graph.identities import LATER, SOURCES
from mail_senders import addresses, bulk, header_address, person_shaped, relay

SPENT = {'unusual_days': 0, 'load_ms': 0.0}


class Help:
    """Today's rules on one address, name or moment: asked once per distinct value (rust/src/lib.rs keeps the answers)."""

    def __init__(self, db, owner):
        self.owner, self.ctx, self.opened = owner, None, onepass.opener(db)

    def addresses(self, text):
        return addresses(text)

    def from_primary(self, text):
        return header_address(text) in self.owner.mail_primaries

    def owner_email(self, address):
        return address in self.owner.emails

    def owner_slack(self, user):
        return user in self.owner.slack

    def ident(self, i):
        c = self.ctx
        address = i[6:] if i.startswith('email:') else ''
        return (bool(address) and bulk(address), bool(address) and relay(address), bool(address) and self.owner.mine(address), address in c.wrote_to if address else False,
                bool(address and i.rsplit('@', 1)[1] in c.warmup or i in c.rooms or c.gone(i)), i in c.people_kept, i in c.kept)

    def name(self, name):
        full = plain_name(name) if name and '@' not in name else None
        named = bool(name.strip()) and '@' not in name and name.strip().casefold() not in GENERIC_NAMES
        clean = person_name(name) if named else None
        return (full if full and full not in self.owner.names else None), (clean if clean is not None and clean.casefold() not in SOURCES else None), named

    def org(self, name, domain):
        return org_from_name(name, domain) or None

    def room(self, address, name):
        return room_like(address, name)

    def shape(self, name, domain):
        company = org_from_name(name, domain)
        folded = lambda text: ' '.join(str(text or '').casefold().split())
        shaped = person_shaped(name)
        return shaped, bool(company and folded(company) == folded(name) and not shaped)

    def side(self, account):
        return self.ctx.side_of_account.get(account) or None

    def time(self, text):
        at = graph.parse_time(text)
        return (at - day_kernel.EPOCH) // day_kernel.MICRO, at.isoformat()

    def offsets(self, day):
        start = day_kernel.EPOCH + dt.timedelta(days=day)
        return tuple(int((start + dt.timedelta(seconds=s)).astimezone(self.ctx.tz).utcoffset().total_seconds()) for s in (0, 86399))

    def local_day(self, micro):
        return ((day_kernel.EPOCH + dt.timedelta(microseconds=micro)).astimezone(self.ctx.tz).date() - day_kernel.EPOCH.date()).days

    def other(self, kind, stored):
        """A row of a kind Rust has no rules for, as day_kernel.Day.sums reads it."""
        m, owner = self.opened(stored), self.owner
        if m is None:
            raise rust_day.Unusual('no JSON')
        crm, appears, paying = None, [], []
        c = m.get('crm_account') if isinstance(m.get('crm_account'), dict) else None
        if c and c.get('domain') and c.get('name') and '@' not in str(c['name']):
            crm = (str(c['domain']).lower(), str(c['name']))
        if kind in ('salesflare.email', 'salesflare.meeting', 'salesforce.opportunity', 'salesforce.task', 'salesforce.activity'):
            for one in m.get('contacts') or ():
                if isinstance(one, dict) and '@' in str(one.get('email') or ''):
                    appears.append(('email:' + str(one['email']).lower(),
                                    f"a {kind.split('.')[0].title()} contact" + (' at ' + str(c['name']) if c and c.get('name') else '')))
        elif kind in ('stripe.event', 'intercom.conversation'):
            billed = ' '.join(str(m.get('customer_name') or '').split()) if kind == 'stripe.event' else ''
            for _, addr in addresses(relayed(kind, m).get('from'))[:1]:
                if addr.rsplit('@', 1)[1] in owner.domains or relay(addr):
                    continue
                appears.append(('email:' + addr, ('billed through Stripe' + (' as ' + billed if billed and '@' not in billed else ''))
                                if kind == 'stripe.event' else 'wrote to support (Intercom)'))
                if billed and '@' not in billed and addr.rsplit('@', 1)[1] not in FREEMAIL:
                    paying.append((addr.rsplit('@', 1)[1], billed))
        found = touches(kind, m, owner, self.ctx.wrote_to)
        head = ('li:' + str(m['conversation_id'])) if (kind == 'linkedin.message' and isinstance(m.get('headline'), str) and m['headline'].strip()
                                                       and not m.get('group')) else None
        screen = m['screen_name'] if m.get('screen_name') and not m.get('from_me') else None
        key, exact = thread_key(kind, m)
        if m.get('list_id'):
            raise rust_day.Unusual('a list id on another kind')
        return crm, appears, paying, found, head, screen, key, exact, json.dumps({k: m[k] for k in LATER if k in m}, ensure_ascii=False)


class Day:
    def __init__(self, kernel, help_, db, found, owner):
        self.kernel, self.help, self.db, self.found, self.owner = kernel, help_, db, found, owner
        self.text = None
        try:
            self.rows = kernel.day(found)
        except rust_day.Unusual:
            self.python()

    def python(self):
        SPENT['unusual_days'] += 1
        opened, out = onepass.opener(self.db), []
        for event_id, account, kind, at, text in self.found:
            m = opened(text)
            if m is not None:
                out.append((event_id, account, kind, graph.parse_time(at), at, m))
        self.rows = day_kernel.Day(out)

    def scan(self, owner):
        if not isinstance(self.rows, day_kernel.Day):
            msg, wrote, unsub = self.rows.scan(self.kernel)
            return {'msg': [list(x) for x in msg], 'wrote': [list(x) for x in wrote], 'unsub': unsub}
        return self.rows.scan(owner)

    def sums(self, ctx, skip):
        if self.help.ctx is not ctx:
            self.help.ctx = ctx
            self.kernel.context((ctx.current - day_kernel.EPOCH) // day_kernel.MICRO, [k for k in ctx.kept if type(k) is int])
        if not isinstance(self.rows, day_kernel.Day):
            try:
                self.text = self.rows.sums(self.kernel, list(skip.get('copy', ())), list(skip.get('unsub', ())), ctx.current.isoformat())
                at = time.process_time()
                found = json.loads(self.text[0])
                SPENT['load_ms'] += (time.process_time() - at) * 1000
                return found
            except rust_day.Unusual:
                self.python()
        return self.rows.sums(ctx, skip)


def make(db, owner):
    sealer = getattr(db, 'sealer', None)
    help_ = Help(db, owner)
    return rust_day.Kernel((sealer._enc, sealer._mac) if sealer else None, help_, bool(owner.mail_primaries)), help_
