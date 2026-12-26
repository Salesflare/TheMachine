"""The Team view (team_overview) and Shared Boards (docs/shared-graph.md), mixed into SharedGraph: the team's pipelines from
what teammates shared. A tile per project, laid out as on its owner's board: same order, days, next step, organization and
unanswered mail, with only what sharing withholds left out."""
import collections
import datetime as dt
import json

from machine.graph import core as graph
from machine.shared_graph import kept, logos, photos, series
from machine import timeutil

TEAM_AHEAD_DAYS = 14  # after a restart the team's records are read ahead when a page asked for them in the last days
TEAM_ROWS = {'person': 60, 'org': 30, 'project': 40}  # rows per list in the Team view, closest first


class TeamBoards:
    def _yours(self, db, e, rec, me_ids, my_mail, todos):
        """(yours, needs you) of a teammate's project here: this Machine's owner is on one of its shared threads, owns
        it, has it in their own Graph or has an open to-do about it; it needs them when that to-do is open or the newest
        message of a thread they're on came from someone else to them. From what was shared already, nothing more."""
        from machine.shared_graph import core as sg
        on, waiting = bool(e['local']) or rec.get('owner') in me_ids, False
        for s in e['sources']:
            for tag in (s['record'].get('threads') or [])[:40]:
                row = db.execute('SELECT body FROM team_mail WHERE fleet=? AND member=? AND tag=?', (s['fleet'], s['member'], tag)).fetchone()
                body = json.loads(row['body']) if row else {}
                if body.get('private') or not sg.on_thread(body, my_mail):
                    continue
                on = True
                last = (body.get('messages') or [{}])[-1]
                if isinstance(last, dict):
                    sender = sg.addresses({'from': last.get('from')})
                    waiting = waiting or bool(sender and not set(sender) & my_mail and set(sg.addresses({'to': last.get('to'), 'cc': last.get('cc')})) & my_mail)
        todo = todos.get(str(rec.get('name') or '').casefold(), 0) > 0
        return on or todo, todo or waiting

    @staticmethod
    def _last_line(e):
        """What happened last on a teammate's project, with its date: the newest line of its shared timeline from every
        source, a review's line or a move before a bare title ("Chat: …"), with chat markup (<mailto:a|b>) read as text."""
        from machine.shared_graph import core as sg
        lines = [x for s in e['sources'] for x in (s['record'].get('timeline') or []) if isinstance(x, dict) and x.get('line')]
        last = max(lines, key=lambda x: (not str(x['line']).startswith(sg.TITLE_WORDS), str(x.get('at') or '')), default=None)
        return {'line': sg.plain_line(last['line']), 'line_at': last.get('at')} if last else {}

    def team_boards(self, db, entries, shared):
        """Shared Boards: the team's pipelines. A tile per project, with its owner (the closest), its stage (the newest
        move by hand, else the newest a message showed), who moved it and its newest timeline line. Each tile says
        whether it is this Machine's owner's own (yours) and needs them (needs_you), for Mine and Needs me; the boards
        with most of theirs come first."""
        from machine.shared_graph import core as sg
        team_ids, hidden = graph.team_board_ids(db), {'project:' + str(i) for i in graph.hidden_project_ids(db)}
        mine = {b['name'].casefold(): b for b in graph.boards(db, sg.now()) if b['id'] in team_ids}  # an Only-you board never shows here
        me_ids = {m['member_id'] for m in (self._me_in(g) for g in self._kept_groups()) if m and m.get('member_id')}
        my_mail = {x.lower() for x in self.my_emails()}
        todos = collections.Counter()
        if graph._has_column(db, 'suggestions', 'project'):
            for r in db.execute("SELECT project FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) AND coalesce(project,'')<>''",
                                (json.dumps(graph.OPEN_CARD),)):
                todos[str(r['project']).casefold()] += 1
        index, pictures = self.hash_index(db), logos.pictures(db)  # read once: a tile each was most of a big Team view's time
        boards = {}
        for name, b in mine.items():
            projects = [dict(p, mine=True, yours=True, needs_you=bool(p.get('todos'))) for p in b['projects'] if p['id'] in shared and p['id'] not in hidden]
            boards[name] = {'name': b['name'], 'stages': b['stages'], 'projects': projects, 'stuck': 0, 'team': True, 'yours': True,
                            'seen': b['visibility'] if b['visibility'] in ('team', 'people') else None}
        names = {(f, m): (s.get('name') or '') for (f, m), s in self.team_sources().items()}
        for e in entries:
            if e['kind'] != 'project':
                continue
            mine_tile = next((p for b in boards.values() for p in b['projects'] if p['id'] == e['local']), None)
            local_record = None
            if mine_tile:
                local_record = {'stage': mine_tile['stage'], 'stage_hand': mine_tile['by'] == 'owner', 'stage_at': mine_tile['at'], 'board': None,
                                'score': next((n['strength'] for n in [graph.node_view(r) for r in db.execute('SELECT * FROM graph_nodes WHERE id=?', (e['local'],))]), 0)}
            rec = sg.resolve(e, local_record)
            board_name = next((s['record'].get('board') for s in e['sources'] if s['record'].get('board')), None)
            if not board_name:
                continue
            board = boards.get(board_name.casefold())
            if not board:
                stages = next((s['record'].get('stages') for s in e['sources'] if s['record'].get('stages')), None) or [graph.STALLED]
                board = boards[board_name.casefold()] = {'name': board_name, 'stages': [{'name': x} for x in stages if x != graph.STALLED] + [{'name': graph.STALLED, 'side': True}],
                                                         'projects': [], 'stuck': 0, 'team': True}
            for src in e['sources']:  # whose board it is, and whether it is the whole team's or shared with chosen teammates
                if not board.get('yours') and str(src['record'].get('board') or '').casefold() == board_name.casefold():
                    if (who := sg._first_name(names.get((src['fleet'], src['member']), ''))) and who not in board.setdefault('by', []):
                        board['by'].append(who)
                    if (seen := src['record'].get('board_seen')) == 'people' or (seen == 'team' and not board.get('seen')):
                        board['seen'] = seen
            names_ok = [x['name'] for x in board['stages']]
            stage = rec.get('stage') if rec.get('stage') in names_ok else names_ok[0]
            mover = names.get(next(((s['fleet'], s['member']) for s in e['sources'] if s['member'] == rec.get('stage_by')), None), '')
            best = max(e['sources'], key=lambda s: s['record'].get('score') or 0)['record']
            src = next((s['record'] for s in e['sources'] if s['member'] == rec.get('stage_by')), best)  # whose stage it shows
            # as on the owner's board: in a stage since its move (or since it was added), sorted newest first, and how
            # long the owner's last message has gone unanswered
            since = rec.get('stage_at') or src.get('since')
            age = lambda at: timeutil.days_since(at, timeutil.clock()) if at else None
            days, waited = age(since) or 0, age(src.get('waiting'))
            tile = {'id': e['local'] or e['key'], 'name': rec['name'], 'stage': stage, 'reason': rec.get('why') or best.get('why'),
                    'by': 'owner' if rec.get('stage_hand') else 'review', 'mover': sg._first_name(mover) if rec.get('stage_by') else None,
                    'at': rec.get('stage_at'), 'since': since, 'event_id': None, 'next': rec.get('next'), 'first': False, 'days': days, 'closed': False,
                    'no_reply_days': waited, 'org': {'name': rec['org'].get('name'), 'logo': self._org_logo(db, rec['org'], index, pictures)} if rec.get('org') else None, 'card': None,
                    'owner': rec.get('owner'), 'owner_name': rec.get('owner_name'), 'fleet': e['sources'][0]['fleet'], 'via': sg.via(e['sources']),
                    'team_only': not e['local'], 'owner_hand': bool(rec.get('owner_hand')), **self._last_line(e)}
            if mine_tile:
                mine_tile.update(owner=tile['owner'], owner_name=tile['owner_name'], via=tile['via'], fleet=tile['fleet'], stage=stage if rec.get('stage_by') else mine_tile['stage'])
            else:
                tile['yours'], tile['needs_you'] = self._yours(db, e, rec, me_ids, my_mail, todos)
                board['projects'].append(tile)
        for b in boards.values():  # the owner's board's order: the newest move first (machine.graph.boards.boards)
            b['projects'].sort(key=lambda p: str(p.get('since') or p.get('at') or ''), reverse=True)
            b['stuck'] = sum(1 for p in b['projects'] if (p.get('no_reply_days') or 0) >= graph.STUCK_DAYS and p['stage'] != graph.STALLED)
        out = [b for b in boards.values() if b['projects']]
        return sorted(out, key=lambda b: -sum(1 for p in b['projects'] if p.get('yours')))  # stable: otherwise as before

    @staticmethod
    def _org_logo(db, org, index, pictures):
        """A teammate's project's organization's logo: this Machine's own one when it knows the organization, else the
        LinkedIn one the teammate sent (team_logo), else the picture of its own site's logo a teammate sent with it."""
        from machine.shared_graph import core as sg
        local = next((index[h] for h in org.get('d') or () if str(index.get(h, '')).startswith('org:')), None)
        return (local and graph.org_card(db, local[4:])['logo']) or sg.team_logo(org.get('logo')) or logos.by_domain(org, pictures)

    def graph_ready(self, db):
        """What the Team view and a person's page read of the team, made again ahead of the next open (App.graph_ready), once
        a page asked for it, also before a restart (graph_team_asked: the last day one did): the team's records are the
        largest thing kept here, and many never open them."""
        from machine.shared_graph import core as sg
        if self._kept_groups():
            series.ahead(db)  # who is on each repeating meeting: any person's page asks, also when nobody looks at the Team
        today, asked = timeutil.clock().date(), self.meta('graph_team_asked')
        if self.__dict__.pop('team_asked', False) and asked != today.isoformat():
            self.set_meta('graph_team_asked', asked := today.isoformat())
        if not any(key[0] == 'team_graph' for key in list(kept.KEPT.items)) and (
                not asked or asked < (today - dt.timedelta(days=TEAM_AHEAD_DAYS)).isoformat()):
            return
        sg.ensure(db)
        self.team_graph(db)
        self.held_back(db)  # and the sharing rules (scopes)
        self._mine_shared(db)
        logos.pictures(db)

    def _mine_shared(self, db):
        """Local node ids this Machine shares with a Fleet now (published)."""
        from machine.shared_graph import core as sg
        secret = self.graph_secret()
        out_keys = {r['key'] for r in db.execute("SELECT key FROM share_out WHERE kind='record'")}
        if not out_keys:
            return set()
        return {node for node, hashed in kept.record_keys(db, secret, sg.keyed).items() if hashed in out_keys}

    def team_overview(self, db, people=False):
        """The Team view: the owner's shared records and teammates' ones, merged, with 'via <name>'. The lists are put in
        order by strength alone; only the rows they show are then read and worked out (a few of the thousands). people: for
        People and Organizations, so without the projects and the boards, which are most of the work."""
        from machine.shared_graph import core as sg
        sg.ensure(db)
        entries = self.team_graph(db)
        shared = self._mine_shared(db) - {'project:' + str(i) for i in graph.hidden_project_ids(db)}
        here = {r['id']: (r['kind'], round(r['strength'], 2)) for r in db.execute(
            'SELECT id,kind,strength FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?)) ORDER BY id',
            (json.dumps(sorted(shared | {e['local'] for e in entries if e['local']})),))}
        lists, seen = {'person': [], 'org': [], 'project': []}, set()  # each: (strength, this Machine's node id or None, the team's entry or None)
        for e in entries:
            node = e['local'] if e['local'] in here else None
            score = round(max((s['record'].get('score') or 0 for s in e['sources']), default=0), 2)
            lists[e['kind']].append((max(here[node][1] if node else 0, score), node, e))
            seen.add(node or e['key'])
        for node, (kind, strength) in here.items():
            if node not in seen and node in shared and kind in lists:
                lists[kind].append((strength, node, None))
        rows = {kind: sorted(found, key=lambda x: -x[0])[:TEAM_ROWS[kind]] for kind, found in lists.items()}
        if people:
            rows['project'] = []
        boards = [] if people else self.team_boards(db, entries, shared)
        # Mine and Needs me on the team's list as on its boards; a tile's state for the list's State filter
        marks = {p['id']: p for b in boards for p in b['projects']}
        shown = {node for found in rows.values() for _, node, _ in found if node} | (set(marks) & set(here))
        local = {r['id']: graph.node_view(r) for r in db.execute('SELECT * FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(shown)),))}
        pictures = logos.pictures(db)
        persons, orgs, projects = ([self._team_row(db, e, local.get(node) or {}, pictures) if e else local[node] for _, node, e in rows[kind] if e or node in local]
                                   for kind in ('person', 'org', 'project'))
        for item in projects:
            tile = marks.get(item['id'])
            item['yours'], item['needs_you'] = (bool(tile.get('yours')), bool(tile.get('needs_you'))) if tile else (not item.get('team_only'), False)
        for tile in marks.values():
            tile['state'] = (local.get(tile['id']) or {}).get('state') or 'active'
        return {'team': True, 'people': persons, 'orgs': orgs, **({} if people else {'projects': projects, 'boards': boards}),
                'quiet': [], 'new': [], 'counts': {kind: len(found) for kind, found in lists.items()},
                'sharing': self.sharing()}

    @staticmethod
    def _team_row(db, e, view, pictures):
        """One row of the Team view: the team's entry (team_graph) on this Machine's own node, when it has one (view)."""
        from machine.shared_graph import core as sg
        rec = sg.resolve(e, None)
        item = dict(view) or {'id': e['key'], 'kind': e['kind'], 'name': rec['name'] or '?', 'strength': round(rec['score'], 2), 'last_at': rec['last'],
                              'signals': 0, 'team_only': True, 'role': rec['role'], 'closeness': graph.closeness(rec['score'])}
        if e['kind'] == 'project' and not view:
            item.update(state='active', people=[])
        photos.fill(db, item, view, e, pictures)  # its own logo or photo first, else the closest teammate's
        if e['kind'] == 'person' and not view and rec.get('org'):
            item['org_name'] = rec['org'].get('name')
        if view and '@' in str(item.get('name') or '') and rec.get('name') and '@' not in rec['name']:
            item['name'] = rec['name']  # only an address here; a teammate knows their name
            item['role'] = item.get('role') or rec.get('role')
        item['via'] = sg.via(e['sources'])
        item['strength'] = max(item.get('strength') or 0, round(rec['score'], 2))
        return item
