"""What /api/graph answers for a record's page (record) and for the Graph's own lists (mine), and SAME: a page asked several
times at once is worked out once for all that wait for it."""
import sqlite3
import threading

from machine import feature_flags
from machine.config import LOG
from machine.fleet import core as fleet
from machine.graph import boards as graph_boards, by_name, core as graph, doubles, updates as graph_updates
from machine.people import crm, crm_fields, crm_import, detail_page, record_log
from machine.shared_graph import core as shared_graph
from machine.timing import phase
from timeutil import now


class Same:
    """Asks for the same answer share one. An ask joins only a turn that hasn't started: that one reads everything after
    the ask came in, so nobody gets an answer from before what they just saved. While one turn runs, all that come in
    meanwhile are the next one, together."""

    def __init__(self):
        self.lock, self.turns = threading.Lock(), {}  # {key: [the running turn, the next one or None]}

    def answer(self, key, make):
        """make()'s answer, which its callers only read."""
        with self.lock:
            pair = self.turns.setdefault(key, [None, None])
            before, turn = pair
            first = turn is None
            if first:
                turn = {'done': threading.Event()}
                pair[0 if before is None else 1] = turn
        if first:
            try:
                if before is not None:
                    with phase('graph_same'):
                        before['done'].wait()
                with self.lock:  # it starts: who asks from here on waits for the next one
                    if pair[1] is turn:
                        pair[0], pair[1] = turn, None
                turn['answer'] = make()
            except BaseException as error:
                turn['error'] = error
            finally:
                with self.lock:
                    if pair == [turn, None]:
                        del self.turns[key]
                turn['done'].set()
        else:
            with phase('graph_same'):
                turn['done'].wait()
        if 'error' in turn:
            raise turn['error']
        return turn['answer']


SAME = Same()


def record(app, node, source='', whose='team'):
    """A person's, an organization's or a project's page: the record, what is known about it and its timeline's first page."""
    # a run of chat messages is one row; the event ids only (lines: False), as the timeline below shows them
    with phase('graph_record'):
        found = app.graph_action({'node_id': node, 'limit': 10, 'events': 120, 'lines': False})
    found['owners'] = app.owner_choices()
    rows = app.store.events([a['id'] for a in app.config['accounts']], event_ids=[int(i) for i in found['recent']])
    found['documents'] = app.record_documents(found['id'])  # its Documents, on its side (machine/graph/doc_links.py)
    if found.get('kind') == 'person':
        found['invite'] = app.person_invite(found)  # Invite to The Machine (family_invites.person_invite)
    try:  # Recent changes: what The Machine changed or learned about it, each with its source (machine/people/record_log.py)
        with app.store.connect() as db:
            found['log'] = record_log.recent(db, graph.resolve(db, found['id']))
    except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
        LOG.info('recent changes error=%s', type(error).__name__)
    try:  # where each detail comes from, when asked (machine/people/detail_page.py)
        with app.store.connect() as db:
            found.update(detail_page.page(db, found))
    except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
        LOG.info('detail sources error=%s', type(error).__name__)
    if found.get('kind') == 'project':  # its follow-ups: on or not, the next one, what went out (machine/people/follow_ups.py)
        try:
            with app.store.connect() as db:
                found['follow_up'] = app.follow_up_project(db, found['id'])
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.info('follow-up detail error=%s', type(error).__name__)
    if app.fleet and found.get('kind') == 'person':  # sharing a contact (machine/people/contact_share.py)
        try:
            with app.store.connect() as db:
                found['shared_by'] = app.fleet.contact_mark(db, found['id'])
            found['can_share'] = app.contact_shareable()
        except (fleet.Off, sqlite3.Error, OSError, ValueError, KeyError, TypeError) as error:
            LOG.info('contact share detail error=%s', type(error).__name__)
    if app.fleet:  # the Shared Graph: Keep private, what teammates know
        try:
            with phase('graph_team'), app.store.connect() as db:
                labels = app.fleet.thread_labels(db, rows)
                if labels or app.fleet.is_private(db, node):
                    found['keep_private'] = app.fleet.is_private(db, node)
                    found['shared_with_team'] = app.fleet.record_shared(db, node)
                found['team'] = app.fleet.team_for(db, found['id'], refs=True)[1]
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.info('shared graph detail error=%s', type(error).__name__)
    # The timeline: every source, newest first, a page at a time (/api/graph/timeline for the next).
    team = found.get('team') or {}
    with phase('graph_timeline'):
        found['timeline'] = app.graph_timeline(found['id'], source, whose=whose, team=team)
    found['recent'] = found['timeline'].pop('items')
    found['slack_links'] = app.slack_links(found)
    if app.fleet and 'keep_private' not in found and any(r.get('share') for r in found['recent']):
        with app.store.connect() as db:
            found['keep_private'] = app.fleet.is_private(db, node)
            found['shared_with_team'] = app.fleet.record_shared(db, node)
    team.pop('rows', None)
    return found


def board_sharing(app, db, boards):
    """On each board: who it is shared with by name (Share board…), and what stays with the owner on one the team sees."""
    names = app.fleet.member_names()
    shared_graph.ensure(db)
    for b in boards:
        b['shared_with'] = [{'fleet': f, 'member': m, 'name': names.get((f, m), 'A teammate')}
                            for f, m in shared_graph.shared_with(db, 'board', b['id'])] if b['visibility'] == 'people' else []
    went = app.fleet.projects_went(db, [p['id'] for b in boards if b['visibility'] in ('team', 'people') for p in b['projects']])
    for b in boards:  # kept private, or someone of their own life
        if went is not None and b['visibility'] in ('team', 'people'):
            for p in b['projects']:
                if p['id'] not in went:
                    p['held'] = True
            b['held'] = sum(1 for p in b['projects'] if p.get('held'))


def team(app, lists=False):
    """The Team view (SharedGraph.team_overview), with what was held back this week; without the projects and boards if lists."""
    with app.store.connect() as db:
        with phase('graph_team'):
            found = app.fleet.team_overview(db, lists)
        with phase('graph_held'):
            found['held'] = app.fleet.held_back(db)
    return {**found, 'warmup': []}


def mine(app, lists=False):
    """The Graph's own lists; every board and the pickers' names too unless lists."""
    with phase('graph_lists'):
        found = app.graph_action({'limit': 15})
    with app.store.connect() as db:
        found['board_list'] = graph_boards.board_list(db)
        if not lists:
            with phase('graph_boards'):
                found['boards'] = graph.boards(db, now())  # the Projects board view
            found['board_suggestions'] = graph.board_suggestions(db)  # "Start a board for …?", saved by the owner or not
            found['project_names'] = graph_boards.project_names(db)  # the board editor's picker
            found['person_names'] = graph_boards.person_names(db)  # the project dialog's people picker
        found['org_doubles'] = crm.org_doubles(db, 12)  # "Same organization?"
        if doubles.on(app.config):  # each asked once, ten at a time (machine/graph/doubles.py)
            found.update(same_person=doubles.asked(db, 'person'), org_doubles=doubles.asked(db, 'org'))
        elif feature_flags.on(app.config, by_name.FLAG):
            found['same_person'] = doubles.listed(db)
        found['last_import'] = crm_import.last(db)  # "Undo last import"
        found['crm_fields'] = crm_fields.fields(db)  # the owner's own fields per record type
        found['tags'] = crm_fields.tags_in_use(db)  # for the filter sheet
        found['org_countries'] = crm.countries_in_use(db)  # the Organizations filter's Country
        found['describe'] = app.can_describe()  # the search field also takes a description (graph_describe)
        found['currency'] = app.currency()  # project values are in it
        try:  # what The Machine updated today: the quiet line on top of each list (machine/graph/updates.py)
            found['updated_today'] = graph_updates.today(db)
        except (sqlite3.Error, ValueError) as error:
            LOG.info('updated today error=%s', type(error).__name__)
        if app.fleet:
            try:  # contacts teammates, friends and Family shared here, waiting for Add or Dismiss (machine/people/contact_share.py)
                found['contacts_in'] = app.fleet.contacts_in()
            except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
                LOG.info('contacts in error=%s', type(error).__name__)
            try:
                found['sharing'] = app.fleet.sharing()  # the Shared Graph: Mine or Team, and when sharing starts
                if not lists:
                    board_sharing(app, db, found['boards'])
                found['teammates'] = [{'fleet': f, 'member': m, 'name': name} for (f, m), name in
                                      sorted(app.fleet.graph_teammates().items(), key=lambda x: x[1].lower())]
            except (sqlite3.Error, ValueError, KeyError, TypeError):
                pass
    found['owners'] = app.owner_choices()  # who can own a record: the Work Fleet
    return found
