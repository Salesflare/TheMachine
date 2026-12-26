"""The quiet line over the box when the owner is about to write to someone a teammate was just in touch with ("Ada
emailed them yesterday"), in the Inbox, on a to-do's draft and in a new email (dashboard/events-teammate.js,
docs/help/team-graph.md). A mixin of assistant.App (APP_MIXINS).

The rule: the last of the company to write to or meet this person was a teammate, in the last DAYS days, in a
conversation the owner isn't in. What the person wrote is no contact by a teammate; once the owner wrote to them or met
them later, there is nothing to say. One line at most, the newest contact.

Only what the Team Graph already shares with this Machine (machine/shared_graph/core.py), read here: no model, no call to anyone.
Nothing unless every one of these holds, and nothing says why there is no line:
- the message goes from a mailbox Send would take, in Work, of that one Work Fleet's company (_fleet_of), and neither the
  to-do nor the conversation is Personal, also not by the owner's own move;
- sharing is on, for the Fleet and for the owner, and what came in is fresh (FETCHED, HEARD);
- the teammate is confirmed in the Fleet now and still shares: read from the directory this Machine has, each time;
- a meeting's own shared record has the teammate on it, not only the calendar it came from;
- the person is outside the company, not automated, and not private or personal to the owner;
- the thread or line went to the whole team. One shared by name can be sensitive, so it gives no line."""
import datetime as dt
import json

from machine.graph import core as graph
from machine import mail_senders
import next_actions
from machine.shared_graph import core as shared_graph
from machine.shared_graph import lines as shared_graph_lines
from machine import timeutil
from machine import todo_areas
from machine import kinds
from machine.app import inbox
from machine.fleet import trust
from machine.owner_error import OwnerError
from machine.store import message_view
from machine.store.review import own_message

DAYS = 7                           # how far back a teammate's contact is worth a line, in the owner's days
FETCHED = dt.timedelta(hours=1)    # the last whole round of what teammates sent (rounds are minutes apart)
HEARD = dt.timedelta(days=3)       # the last a teammate's own Machine said what it shares (it does daily)
MANY = 20                          # an email to more people than this is a mailing, not contact with one of them
PEOPLE = 10                        # recipients looked at
OWN_MAIL = tuple(k for k in kinds.of(family=kinds.MAIL) if k != 'salesflare.email')  # a CRM's copy of a teammate's email is not the owner's


def _at(value):
    try:
        return graph.parse_time(value)
    except (TypeError, ValueError):
        return None


def _addresses(value):
    """The addresses a header or a chip goes to, as Send reads them: never one written in a name."""
    return {a for _, a in mail_senders.addresses(value)}


def _plain(text):
    return str(text or '').strip().casefold()


class TeammateLineApp:
    ACTIONS = {'teammate_line': 'teammate_line_action'}

    def teammate_line_action(self, name, args, owner_dashboard=False):
        """{'line': {'who', 'at', 'how': 'email' or 'meeting', 'to', ...}} or {}. args: to (an email's addresses),
        event (the message answered), account_id (an email's From), suggestion_id and revision (a to-do's draft)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner writes an email, from the dashboard')
        if not getattr(self, 'fleet', None):
            return {}
        with self.store.connect() as db:
            account, addresses, nodes = self._writing_to(db, args)
        if not self._work(account) or not (addresses or nodes):
            return {}
        now, found = timeutil.clock(), []
        for group, sharers in self._sharing_groups(account, now):  # before the database is held: it may keep a pin
            internal, mine = self.fleet.internal(group['id']), {a.lower() for a in self.fleet.my_emails()}
            with self.store.connect() as db:
                found += self._contacts(db, group, sharers, addresses, nodes, internal, mine, now)
        if not found:
            return {}
        newest = max(found, key=lambda c: c['when'])
        return {'line': {k: v for k, v in newest.items() if k != 'when'}}

    def _writing_to(self, db, args):
        """(the account it goes from, the addresses it goes to, the chat person's Graph ids)."""
        to = args.get('to') if isinstance(args.get('to'), list) else []
        addresses = list(dict.fromkeys(a for t in to[:PEOPLE] for a in sorted(_addresses(t))))[:PEOPLE]
        if args.get('suggestion_id'):
            row = db.execute('SELECT next_action,event_ids,area,account_ids FROM suggestions WHERE id=?', (str(args['suggestion_id']),)).fetchone()
            draft = row and next_actions.selected(row['next_action'], str(args.get('revision') or ''))
            if not draft or todo_areas.current(row['account_ids'], self.config.get('accounts', []), row['area']) == todo_areas.PERSONAL \
                    or any(self._area(db, e) == 'personal' for e in json.loads(row['event_ids'] or '[]')):
                return None, [], []
            if draft['kind'] == 'email':
                return draft.get('account_id'), addresses, []
            # a chat's: the person its evidence is with, when that is who the draft names
            return draft.get('account_id'), [], self._chat_person(db, json.loads(row['event_ids'] or '[]'), draft.get('account_id'), draft.get('to_name'))
        if args.get('event') is not None:
            row = db.execute('SELECT id,account_id,kind FROM events WHERE id=? AND deleted=0', (int(args['event']),)).fetchone()
            if not row or self._area(db, row['id']) != 'work':
                return None, [], []
            if addresses:  # an email's reply, from its own mailbox or another one picked
                pick = str(args.get('account_id') or row['account_id'])
                return pick if pick == row['account_id'] or self._sends(pick) else None, addresses, []
            return row['account_id'], [], self._chat_person(db, [row['id']], row['account_id'])
        pick = str(args.get('account_id') or '')
        return pick if self._sends(pick) else None, addresses, []

    def _sends(self, account):
        """Whether an email can go from this mailbox, as Send decides it."""
        return any(a['id'] == account for a in self.compose_mailboxes())

    def _account(self, account):
        return next((a for a in self.config.get('accounts', []) if a['id'] == account), {})

    def _work(self, account):
        return todo_areas.area_of_account(self._account(account)) not in (None, todo_areas.PERSONAL)

    def _area(self, db, event):
        """'work' or 'personal' for the Inbox conversation a message is in, the owner's own move first; None for no conversation."""
        accounts = self.inbox_accounts()
        found = inbox.anchor_for(db, int(event), accounts)
        return inbox.conversation_area(db, found[0], found[1], inbox.thread_id(found[2]), accounts) if found else None

    @staticmethod
    def _chat_person(db, event_ids, account, named=None):
        """[Graph id] of the one person these chat messages are with; [] for a group, several people or someone unknown."""
        rows = db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND +account_id=? AND deleted=0',
                          (json.dumps(event_ids), account)).fetchall()
        one = [r['id'] for r in rows if not message_view.in_group(r['kind'], json.loads(r['metadata'] or '{}'))]
        found = {p['node'] for p in message_view.event_people(db, one).values() if p.get('node')} if len(one) == len(rows) and one else set()
        if len(found) != 1:
            return []
        node = found.pop()
        row = db.execute('SELECT name FROM graph_nodes WHERE id=?', (node,)).fetchone()
        return [node] if row and (named is None or str(row['name'] or '').casefold() == str(named).casefold()) else []

    def _fleet_of(self, account):
        """The one Work Fleet whose company this account is, or None. Two Fleets can be at one email domain: then only the
        owner's own marking of the account says which (its company is that Fleet's name), never a guess."""
        box, a = self.fleet, self._account(account)
        groups = [g for g in box._kept_groups() if box._me_in(g)]
        fits = [g for g in groups if account in box.fleet_accounts(g['id'])]
        named = [g for g in groups if _plain(g.get('name')) == _plain(str(a.get('boundary') or '').partition(':')[2])]
        if len(fits) > 1 or named:
            fits = [g for g in fits if named == [g] and (len(fits) == 1 or a.get('boundary_by') == 'owner')]
        return fits[0] if fits else None

    def _sharing_groups(self, account, now):
        """[(the account's Work Fleet, {member id: member} who share with the owner now)], [] with sharing off."""
        box, out = self.fleet, []
        fetched = _at(box.meta('graph_fetched_at'))
        if not fetched or now - fetched > FETCHED:
            return out
        if group := self._fleet_of(account):
            me = box._me_in(group)
            found, trusted, _ = box.confirmed(group)
            if me['member_id'] not in found or box.graph_paused(group, trusted) or box.graph_off(group, trusted) == 'off':
                return out
            stopped = trust.optouts(group, trusted)
            sharers = {m['member_id']: m for m in group.get('members') or [] if not m.get('me') and m.get('member_id') in found and m['member_id'] not in stopped}
            if sharers:
                out.append((group, sharers))
        return out

    def _contacts(self, db, group, sharers, addresses, nodes, internal, mine, now):
        """The newest contact a teammate had with each person written to, when the owner had none since."""
        shared_graph.ensure(db)
        box, fleet = self.fleet, group['id']
        scope = box.scopes(db).get(fleet)
        team = {a.lower() for m in group.get('members') or [] for a in (*(m.get('emails') or ()), m.get('account_email')) if a}
        heard = {r['member'] for r in db.execute('SELECT member,at,left_at FROM team_sources WHERE fleet=?', (fleet,))
                 if not r['left_at'] and (at := _at(r['at'])) and now - at <= HEARD}
        sharers = {k: m for k, m in sharers.items() if k in heard}
        if not scope or not sharers:
            return []
        people = [(node, None) for node in nodes] + [(next((n for n, _ in graph.people_by_email(db, [a])), None), a) for a in addresses]
        out = []
        for node, address in people:
            row = db.execute("SELECT name,info FROM graph_nodes WHERE id=? AND kind='person'", (node,)).fetchone() if node else None
            known = {i[6:].lower() for i in json.loads(row['info'] or '{}').get('identifiers') or () if str(i).startswith('email:')} if row else set()
            theirs = known | ({address} if address else set())
            if not theirs or node in scope.private or any(
                    a in mine or a in team or scope.private_address(a) or not shared_graph.outside(a, internal) or graph.bulk(a) or graph.RELAY.search(a)
                    for a in theirs):
                continue
            contact = self._newest(db, group, sharers, node, theirs, mine, now)
            if contact and not self._own_since(db, node, contact['when'], now, mine):
                out.append({**contact, 'to': shared_graph._first_name(row['name']) if row and row['name'] else address})
        return out

    def _newest(self, db, group, sharers, node, theirs, mine, now):
        fleet, best = group['id'], None
        first = (now.astimezone(timeutil.local_tz()) - dt.timedelta(days=DAYS)).date()
        recent = lambda value: (at := _at(value)) and at <= now and at.astimezone(timeutil.local_tz()).date() >= first and at
        keys = [k['key'] for k in self.fleet.graph_keys(fleet).values()]
        hashes = {shared_graph.keyed(k, 'email:' + a) for k in keys for a in theirs}
        def whole(member, tag):  # sent to the whole team, not to chosen teammates by name
            row = db.execute("SELECT header FROM team_blobs WHERE fleet=? AND member=? AND kind='mail' AND tag=? ORDER BY seq DESC LIMIT 1",
                             (fleet, member, tag)).fetchone()
            return bool(row) and not json.loads(row['header']).get('only')
        have = self._own_refs(db, node, keys)
        records = [s for e in self.fleet.team_graph(db, ('person',)) for s in e['sources']
                   if s['fleet'] == fleet and s['member'] in sharers and hashes & set(s['record'].get('ids') or ())]
        for s in records:
            member = sharers[s['member']]
            wrote = {a.lower() for a in (*(member.get('emails') or ()), member.get('account_email')) if a} - mine
            who = shared_graph._first_name(member.get('label') or member.get('name'))
            if not who:
                continue
            offer = lambda at, **more: {'when': at, 'at': at.isoformat(timespec='seconds'), 'who': who, **more}
            for tag in s['record'].get('threads') or []:
                row = db.execute('SELECT body FROM team_mail WHERE fleet=? AND member=? AND tag=?', (fleet, s['member'], tag)).fetchone()
                body = json.loads(row['body']) if row and whole(s['member'], tag) else {}
                messages = body.get('messages') or []
                if body.get('private') or body.get('kind') or shared_graph.on_thread(body, mine) or any(m.get('ref') in have for m in messages if m.get('ref')):
                    continue
                for m in messages:
                    to = _addresses(m.get('to'))
                    if (at := recent(m.get('at'))) and _addresses(m.get('from')) & wrote and to & theirs and len(to) <= MANY and (not best or at > best['when']):
                        best = offer(at, how='email', thread=f"{fleet}:{s['member']}:{tag}", title=str(body.get('subject') or ''))
            for x in s['record'].get('timeline') or []:
                # a line alone says whose calendar it came from, not who was there: only a meeting that went whole does
                if x.get('source') != 'meetings' or x.get('private') or not x.get('tag') or not (at := recent(x.get('at'))) or best and at <= best['when']:
                    continue
                row = db.execute('SELECT body FROM team_mail WHERE fleet=? AND member=? AND tag=?', (fleet, s['member'], x['tag'])).fetchone()
                body = json.loads(row['body']) if row and whole(s['member'], x['tag']) else {}
                if body.get('private') or shared_graph.on_thread(body, mine):
                    continue
                if any(_at(m.get('at')) == at and (there := _addresses(m.get('to'))) & wrote and there & theirs for m in body.get('messages') or []):
                    best = offer(at, how='meeting', title=shared_graph.plain_line(x.get('line')))
        return best

    def _own_refs(self, db, node, keys):
        """What the owner's own mail with this person is called in the Team Graph (a message's ref): a teammate's thread
        with one of these is a conversation the owner has."""
        accounts = {a['id']: a for a in self.config.get('accounts', [])}
        rows = db.execute('SELECT e.account_id,e.source_id,e.kind,e.occurred_at,e.metadata FROM graph_events g JOIN events e ON e.id=g.event_id '
                          'WHERE g.node_id=? AND e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?)) ORDER BY g.at DESC LIMIT 200',
                          (node, json.dumps(OWN_MAIL))).fetchall() if node else []
        same = {shared_graph_lines.event_key(r['kind'], json.loads(r['metadata'] or '{}'), r['occurred_at'], accounts.get(r['account_id']), r['source_id'])
                for r in rows} - {None}
        return {shared_graph.keyed(k, 'event|' + x) for k in keys for x in same}

    def _own_since(self, db, node, since, now, mine):
        """Whether the owner wrote to this person, or met them, at that time or later."""
        if not node:
            return False
        rows = db.execute('SELECT e.kind,e.occurred_at,e.metadata FROM graph_events g JOIN events e ON e.id=g.event_id '
                          'WHERE g.node_id=? AND g.probable=0 AND e.deleted=0 AND g.at>=? ORDER BY g.at DESC LIMIT 200',
                          (node, (since - dt.timedelta(days=1)).isoformat())).fetchall()
        for r in rows:
            at, m = _at(r['occurred_at']), json.loads(r['metadata'] or '{}')
            if not at or not since <= at <= now:
                continue
            if r['kind'] in kinds.of(timeline='meetings') or own_message({'kind': r['kind'], 'metadata': m}, self.store.owner_user_ids) \
                    or mail_senders.header_address(m.get('from')) in mine:
                return True
        return False
