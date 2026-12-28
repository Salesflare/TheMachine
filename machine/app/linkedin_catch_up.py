"""What LinkedIn's Catch Up is worth to the owner (machine/people/linkedin_catch_up.py reads it): now and then a to-do for a
job change, and a birthday that is today through the Birthdays routine. Plain code picks, no model; the draft is prepared as any other's
and goes only when the owner sends it.

A job change becomes a to-do only when all of this holds (worth): it is another company, not a new title or a headline
put differently; it is at most WAIT_DAYS old (their headline, which says where to,
may come later) and Catch Up told it (not only an
edited headline); the owner is close to them (birthdays.close_people) and both wrote one to one in the past
TOUCH_DAYS; they haven't been in touch since the change; and no to-do is with them or names them already, so LinkedIn's
own mail and Catch Up never make two. At most one a day and WEEK_MAX a week. Most days bring none."""
import datetime as dt
import json
import logging

import i18n
from machine import feature_flags, todo_states
from machine.graph import core as graph
from machine.people import job_news, linkedin_catch_up, linkedin_connections
from machine.routines import birthdays, stay_in_touch
from machine.routines import templates as routine_templates
import timeutil
from timeutil import local_tz

LOG = logging.getLogger('personal-assistant')
KEY = 'job_move:'  # its to-dos' dedupe keys: job_move:<node id>:<day of the change>
TOUCH_DAYS = 365
LATEST = 100  # of their messages looked at
WEEK_MAX = 2
WAIT_DAYS = 7


def _names(db, name, since):
    """Whether a to-do of these days names this person already (LinkedIn's mail about the same change, the review's own)."""
    full = f' {graph.folded_words(name)} '
    return any(full in f" {graph.folded_words(f'{title} {body}')} " for title, body in
               db.execute("SELECT title,body FROM suggestions WHERE created_at>=? AND +created_at>''", (since,)))  # by its index suggestions_first


def last_spoke(db, node, now, owner_slack=()):
    """When they last wrote to each other one to one, once both have in the past TOUCH_DAYS; else None. From their latest messages."""
    since, both, last = (now - dt.timedelta(days=TOUCH_DAYS)).astimezone(dt.timezone.utc).isoformat(), set(), None
    for row in db.execute('SELECT e.kind,e.occurred_at,e.metadata FROM graph_events g JOIN events e ON e.id=g.event_id WHERE g.node_id=? AND g.direct=1 AND g.at>=? '
                          'AND e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?)) ORDER BY g.at DESC LIMIT ?', (node, since, json.dumps(birthdays.CHANNELS), LATEST)):
        meta = json.loads(row['metadata'] or '{}')
        if birthdays._one_to_one(row['kind'], meta, owner_slack):
            last = last or graph.parse_time(row['occurred_at'])
            both.add(birthdays._mine(row['kind'], meta, owner_slack))
        if len(both) == 2:
            return last
    return None


def worth(db, now, owner_slack=()):
    """The job change worth a to-do now, the closest person's first: {'node', 'name', 'change', 'event', 'account'}, or None."""
    week = (now - dt.timedelta(days=7)).astimezone(dt.timezone.utc).isoformat()
    made = [r[0] for r in db.execute('SELECT created_at FROM suggestions WHERE dedupe_key>=? AND dedupe_key<? AND created_at>=?', (KEY, KEY[:-1] + ';', week))]
    if len(made) >= WEEK_MAX or any(graph.parse_time(at).astimezone(local_tz()).date() == now.astimezone(local_tz()).date() for at in made):
        return None
    since = (now - dt.timedelta(days=WAIT_DAYS)).astimezone(dt.timezone.utc).isoformat()
    changes = [c for c in job_news.recent(db, since) if linkedin_catch_up.ROUTE in c['routes'] and c['old'].get('company') and c['new'].get('company')
               and not linkedin_connections.same_company(c['old']['company'], c['new']['company'])]
    people = birthdays.close_people(db, [c['node_id'] for c in changes])
    strong = {r[0]: r[1] for r in db.execute('SELECT id,strength FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([c['node_id'] for c in changes]),))}
    for change in sorted((c for c in changes if c['node_id'] in people), key=lambda c: -strong[c['node_id']]):
        node = change['node_id']
        name = graph.person_name(people[node]['name'])
        last = last_spoke(db, node, now, owner_slack)
        if not last or last >= graph.parse_time(change['at']):
            continue
        if stay_in_touch.open_with(db, node) or _names(db, name, since):
            continue
        channel = birthdays.usual_channel(db, node, now, owner_slack)
        if channel:
            account = db.execute('SELECT account_id FROM events WHERE id=?', (channel[1],)).fetchone()[0]
            return {'node': node, 'name': name, 'change': change, 'event': channel[1], 'account': account}
    return None


class CatchUpApp:
    ACTIONS = {'linkedin_catch_up_on': 'linkedin_catch_up_on'}

    def linkedin_catch_up_on(self, name, args, owner_dashboard=False):
        """Turn back on, on LinkedIn's card."""
        account = next((a for a in linkedin_connections.accounts(self.config) if a['id'] == args.get('account')), None)
        if not account:
            raise ValueError('Unknown connection')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            linkedin_catch_up.turn_on(db, account['id'])
        return {'on': True}

    def linkedin_catch_up(self, account):
        """One look for the connections' worker: reads a page when it is time, then does what it is worth."""
        if not feature_flags.on(self.config, linkedin_catch_up.FLAG):
            return None
        found = linkedin_catch_up.step(self.store.connect, self.config, account, connected=lambda: self.account_live(account))
        if found.get('error') or found.get('seen') is not None:
            LOG.info('linkedin catch up account=%s %s', account['id'], ' '.join(f'{k}={len(v) if isinstance(v, list) else v}' for k, v in sorted(found.items())))
        if found.get('birthdays'):
            self.linkedin_birthdays(found['birthdays'])
        if found.get('kind') == linkedin_catch_up.KINDS[-1]:  # once a day, when the round is in
            self.linkedin_job_todo_step()
        return found

    def linkedin_birthdays(self, nodes):
        """A birthday LinkedIn told on the day itself, after the Birthdays routine ran: through that routine's own code, which makes
        the same to-do for the same person and day, so never a second."""
        today = timeutil.clock(local_tz()).date()
        with self.store.connect() as db:
            routine = routine_templates.live(db, 'birthdays')
            if not routine or routine['state'] != 'on':
                return
            people = [p for p in birthdays.today(db, today, local_tz(), (), self.birthdays_code()) if p['id'] in nodes and not p.get('either')]
        for person in people:
            self.template('birthdays').birthdays_todo(person, today)

    def linkedin_job_todo_step(self):
        now = timeutil.clock()
        with self.store.connect() as db:
            picked = worth(db, now, self.store.owner_user_ids)
        if not picked:
            return None
        name, change = picked['name'], picked['change']
        new, old = change['new'], change['old']['company']
        body = (i18n.t('{} is now {} at {}, was at {}. LinkedIn says so.', name, new['title'], new['company'], old) if new.get('title') else
                i18n.t('{} now works at {}, was at {}. LinkedIn says so.', name, new['company'], old))
        until = (graph.parse_time(change['at']) + dt.timedelta(days=job_news.NEWS_DAYS)).astimezone(local_tz()).date()
        try:
            return self.store.suggest(f"{KEY}{picked['node']}:{change['at'][:10]}", i18n.t('Congratulate {} on the new job', name)[:90], body[:700], [picked['event']], 'now',
                                      work=self.is_work([picked['account']]), ahead=True, owner_step=False,
                                      expires_at=max(until, now.date() + dt.timedelta(days=2)).isoformat(), expires_what=i18n.t('{}’s new job', name)[:80])['id']
        except ValueError as error:
            LOG.info('job change to-do not saved error=%s', type(error).__name__)
            return None
