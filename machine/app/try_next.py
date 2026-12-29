"""Try next: one feature the owner could use, at the top of To-dos, at most one every GAP_DAYS days (dashboard/
try-next.js, docs/help/dashboard.md#try-next). Setup's own suggestions (setup_nudge.py) have the first weeks; this
takes over after them, for new and long-time owners alike, with features that are new and ones that have been there.

What can be suggested:
- CATALOG: a feature or an app (the phone app, the watch app, a connected AI, Siri, The Machine in Slack), each with how this Machine knows it is used, what it needs first and the signal that says it fits. Nothing
  without its signal: quality or nothing.
- What's new's pool (machine/store/whats_new.py): an entry with weight 3 and a button that this person never saw
  (it shipped before they started, expired unseen, or a morning had no room for it), through What's new's own filter
  (applies). An entry with `feature` is left out where that catalog feature is used. Every new entry joins by itself.
Never Included AI, never keep-in-touch, and never a source to connect: Connections' Suggested for you
(machine/sources/suggest.py), setup_nudge and a connected AI's suggestion (ai_suggest.py) have those (LEADS_TO_SOURCE).
Never a routine either while Routines' Suggested or the cleanup offer (machine/routines/offers.py) has one: the routines tip
only fits an owner with no routine at all and none waiting. On the dashboard it shows only when no other offer line
(Repeat?, the cleanup offer, a usage reset) is at the top of To-dos.

Take care of this on a to-do it fits (flag `care_hints`, machine/app/care_hints.py) takes a day's turn like a feature does.

When: the pick runs on the worker's ten-minute round (WorkersApp), once a day, and only
- from START_DAYS after the first look; on the dashboard only once the setup to-do is closed or done, or SETUP_DAYS
  after the first look with it still open (view's setup_until, read by try-next.js), so nobody is led out of setup;
- GAP_DAYS after the last one shown, and not on a day with a What's new notice;
- not when the owner turned it off (Settings, General, Suggestions to try; try_state OFF).
It shows that day only, and not while the day is busy (busy(): more new to-dos than the owner's usual day). Try it and
Not for me end it for good; × is Later (LATER_DAYS); one shown and left alone comes back once at most, LATER_DAYS on.

Everything is read on this Machine from what it keeps anyway (signals()): counts only, never a message, a name or an
address, and nothing leaves the Machine. No model call.

The measure (features are kept only if better, report()): a HOLDOUT share of Machines, chosen once on each, logs what
it would have shown and shows nothing. try_log keeps per pick: id, day, held, the answer, and when the feature was
first used after it (adopted, within ADOPT_DAYS). Adoption among shown against held, and the Not for me share, decide
whether Try next stays."""
from __future__ import annotations

import datetime as dt
import json
import random
import sqlite3
import statistics

import i18n
import timeutil
from machine import kinds, table_names
from machine.app import care_hints
from machine.delivery import desk
from machine.owner_error import OwnerError
from machine.sources.mail_senders import mails_from
from machine.store import whats_new
from machine.shared_accounts import received

START_DAYS = 1    # the first pick: a day after the first look
SETUP_DAYS = 7    # with the setup to-do still open, it shows from this many days after the first look
GAP_DAYS = 3       # at most one shown in this many days
LATER_DAYS = 30    # × (Later), or shown and left alone: not before this many days
IGNORED_MAX = 2    # shown and left alone this often: never again
WEEK = 7           # the counts a line says are this week's
BUSY_MIN = 3       # a day with at most this many new to-dos is never busy
HOLDOUT = 0.1      # this share of Machines shows nothing and logs what it would have shown
ADOPT_DAYS = 14    # a feature used within this many days of its suggestion counts as adopted
ANSWERS = ('tried', 'never', 'later')
OFF = 'off'      # try_state: the owner turned Try next off
GROUP = 'group'  # try_state: 'held' or 'shown', chosen once

# try_log: one row a pick, with the row it shows (view, JSON) and what came of it; try_state: the off switch and the group
SCHEMA = ('CREATE TABLE IF NOT EXISTS try_log(id TEXT NOT NULL,day TEXT NOT NULL,held INTEGER NOT NULL,picked_at TEXT NOT NULL,'
          'shown_at TEXT,answer TEXT,answered_at TEXT,used_at TEXT,view TEXT,PRIMARY KEY(id,day));'
          'CREATE TABLE IF NOT EXISTS try_state(name TEXT PRIMARY KEY,value TEXT NOT NULL,at TEXT NOT NULL)')

CHATS = kinds.of(flag='messenger')  # chats that read like a messenger app: what the phone app handles best
ROWS_READ = 2000  # the most recent browser visits or notifications read for a count: enough to see a habit
# The phone's companion app of a Wear OS watch: a notification from one says a watch is paired (Pixel Watch, Galaxy
# Wearable, Wear OS, TicWatch, Fossil)
WATCH_APPS = ('com.google.android.apps.wear.companion', 'com.google.android.wearable.app', 'com.samsung.android.app.watchmanager',
              'com.mobvoi.companion', 'com.fossil.wearables.fossil')
# A connected AI's name (ai_access.KNOWN), the places people use it, and who mails its receipts
# A connected AI: its name, the browser hosts where it is opened, and its maker (name, mail domain: receipts, notices
# and newsletters in the owner's mail, the signal most Machines have)
AIS = {'chatgpt': ('ChatGPT', ('chatgpt.com', 'chat.openai.com'), ('OpenAI', ('openai.com',))),
       'claude': ('Claude', ('claude.ai',), ('Anthropic', ('anthropic.com',))),
       'le-chat': ('Le Chat', ('chat.mistral.ai',), ('Mistral AI', ('mistral.ai',)))}
SLACK_MAIL = ('slack.com', 'slackbot.com')  # Slack's notification mails: a busy Slack where its messages don't come in
WATCH_MAIL = ('fitbit.com',)  # a Pixel Watch's account mail (Fitbit): a Wear OS watch on an owner who only has mail
MAIL_ENOUGH = 50  # the most mails counted for a signal
CHROME_EXTENSION = 'https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja'


def _meta(value):
    if isinstance(value, dict):
        return value
    try:
        out = json.loads(value or '{}')
    except (TypeError, ValueError):
        return {}
    return out if isinstance(out, dict) else {}


def _count(db, sql, args=()):
    try:
        return db.execute(sql, args).fetchone()[0] or 0
    except sqlite3.OperationalError:  # a table this Machine never made
        return 0


def signals(db, config, current):
    """What this Machine already knows about how its owner works, as counts (the module's docstring)."""
    week = (current - dt.timedelta(days=WEEK)).isoformat()
    month = (current - dt.timedelta(days=30)).isoformat()
    phones = dict(db.execute('SELECT platform,count(*) FROM notify_app_devices WHERE gone_at IS NULL GROUP BY platform').fetchall()) if _count(
        db, "SELECT count(*) FROM sqlite_master WHERE name='notify_app_devices'") else {}
    try:
        surfaces = dict(db.execute("SELECT surface,count(*) FROM decisions WHERE created_at>=? AND surface IS NOT NULL GROUP BY surface",
                                   (month,)).fetchall())
    except sqlite3.OperationalError:
        surfaces = {}
    try:
        ais = {str(r[0]).lower() for r in db.execute('SELECT name FROM ai_connections WHERE off_at IS NULL')}
    except sqlite3.OperationalError:
        ais = set()
    held = table_names.accounts(db)  # in front of each count, or SQLite reads every message for it, five times each round
    # Metadata is read row by row and decided here: on a sealed Machine SQL sees none of its hidden keys
    hosts = {}
    for row in db.execute("SELECT metadata FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='browser.visit' "
                          'AND deleted=0 AND occurred_at>=? LIMIT ?', (held, week, ROWS_READ)):
        host = str(_meta(row[0]).get('host') or '')
        hosts[host] = hosts.get(host, 0) + 1
    watch = sum(1 for row in db.execute("SELECT metadata FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='android.notification' "
                                        'AND occurred_at>=? LIMIT ?', (held, month, ROWS_READ)) if _meta(row[0]).get('package_name') in WATCH_APPS)
    return {
        'phones': phones,
        'surfaces': surfaces,
        'ais': ais,
        'services': {str(a.get('service') or '') for a in config.get('accounts') or [] if isinstance(a, dict) and not received(a)},
        'chats': _count(db, 'SELECT count(*) FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind IN (SELECT value FROM json_each(?)) '
                            'AND deleted=0 AND occurred_at>=?', (held, json.dumps(list(CHATS)), week)),
        'slack': _count(db, "SELECT count(*) FROM events WHERE kind='slack.message' AND deleted=0 AND occurred_at>=?", (week,)),
        'watch': watch,  # with watch_mail below
        'visits': {key: sum(n for h, n in hosts.items() if h in places) for key, (_, places, _) in AIS.items()},
        'receipts': {key: mails_from(db, senders, month, MAIL_ENOUGH) for key, (_, _, (_, senders)) in AIS.items()},
        'slack_mail': mails_from(db, SLACK_MAIL, week, MAIL_ENOUGH),
        'watch_mail': mails_from(db, WATCH_MAIL, month, 1),
        'todos': _count(db, 'SELECT count(*) FROM suggestions WHERE created_at>=?', (week,)),
        'desktop': desk.seen(db),
        'routines': _count(db, "SELECT count(*) FROM routines WHERE coalesce(json_extract(why,'$.kind'),'')!='default'"),  # any state: a Suggested one waiting counts too; not one turned on for them
        'routine_offer': _count(db, "SELECT count(*) FROM routine_offers WHERE status='open'"),  # Turn on Newsletter cleanup?
        'chrome': _count(db, 'SELECT count(*) FROM browser_devices WHERE paired_at IS NOT NULL AND ended_at IS NULL'),
        'slack_bot': (config.get('slack_bot') is True),
        'slack_asked': _count(db, 'SELECT count(*) FROM bot_jobs'),  # what they asked it there: a question leaves no decision
    }


def _ai(key):
    """A connected AI: it fits when its maker mails the owner (a receipt, a notice or a newsletter this month), or the
    owner opened it at least 5 times this week (browser history, where a Machine has it)."""
    name, maker = AIS[key][0], AIS[key][2][0]
    return {'id': key, 'icon': 'ai', 'run': 'go-settings-apps', 'focus': f'[data-ai-app~="{key}"]',
            'used': lambda s: name.lower() in s['ais'],
            'fit': lambda s: s['receipts'][key] or (s['visits'][key] if s['visits'][key] >= 5 else 0),
            'title': lambda s: (i18n.t('Use your Machine in {0}? {1} emails from {2} this month.', name, s['receipts'][key], maker)
                                if s['receipts'][key] else i18n.t('Use your Machine in {0}? {1} visits to {0} this week.', name, s['visits'][key]))}


# Each: id; used(s): the owner uses it already; needs(s) (optional): what must be there first; fit(s): the signal's
# count, 0 when it doesn't fit (no fit: only What's new entries tied to it); title(s): one line with its reason; and
# where Try it goes: run (a palette command, dashboard/shell-keys.js) or href (a help page or a store), never a source
# to connect. focus: the row on that page that offers it, scrolled to and lit (try-next.js); computer: only offered on a
# computer, so a phone never shows it. A feature's own run or href also takes over a What's new entry tied to it, so
# Try it always lands where the feature is offered (tests/test_try_next.py checks every target).
CATALOG = [
    {'id': 'phone-app', 'icon': 'phone', 'href': 'https://themachine.computer/app',
     'used': lambda s: bool(s['phones']) or s['surfaces'].get('phone_app', 0) > 0,
     'fit': lambda s: s['chats'] if s['chats'] >= 20 else s['todos'] if s['todos'] >= 10 else 0,
     'title': lambda s: (i18n.t('Get the phone app? {} chat messages came in this week.', s['chats']) if s['chats'] >= 20
                         else i18n.t('Your to-dos on your phone? {} new ones this week.', s['todos']))},
    {'id': 'watch-app', 'icon': 'watch', 'href': 'https://themachine.computer/help/wear-os',
     'used': lambda s: s['surfaces'].get('wear', 0) > 0,
     'needs': lambda s: s['phones'].get('fcm', 0) > 0,
     'fit': lambda s: 1 if s['watch'] or s['watch_mail'] else 0,
     'title': lambda s: i18n.t('Add a to-do from your watch? The Machine has a Wear OS app.')},
    _ai('chatgpt'),
    _ai('claude'),
    _ai('le-chat'),
    {'id': 'siri', 'icon': 'phone', 'href': 'https://themachine.computer/help/mobile-app#siri',
     'used': lambda s: s['surfaces'].get('siri', 0) > 0,
     'needs': lambda s: s['phones'].get('apns', 0) > 0,
     'fit': lambda s: s['surfaces'].get('phone_app', 0) if s['surfaces'].get('phone_app', 0) >= 5 else 0,
     'title': lambda s: i18n.t('Ask Siri what’s on your list? It works with the app already.')},
    {'id': 'slack-bot', 'icon': 'chat', 'run': 'go-connections-chat', 'focus': '.conn-bot',
     'used': lambda s: s['surfaces'].get('slack', 0) > 0 or s['slack_asked'] > 0,
     'needs': lambda s: s['slack_bot'] and 'slack' in s['services'],
     'fit': lambda s: s['slack'] if s['slack'] >= 30 else s['slack_mail'] if s['slack_mail'] >= 10 else 0,
     'title': lambda s: (i18n.t('Ask The Machine in Slack? {} Slack messages this week.', s['slack']) if s['slack'] >= 30
                         else i18n.t('Ask The Machine in Slack? {} emails from Slack this week.', s['slack_mail']))},
    # No signal of their own: what What's new entries name in `feature`, so they leave out people who use it
    {'id': 'desktop-app', 'run': 'go-settings-apps', 'focus': '[data-app-desk]', 'computer': True,
     'used': lambda s: s['desktop'], 'fit': lambda s: 0},
    {'id': 'routines', 'used': lambda s: s['routines'] > 0 or s['routine_offer'] > 0, 'fit': lambda s: 0},
    {'id': 'chrome-extension', 'href': CHROME_EXTENSION, 'computer': True, 'used': lambda s: s['chrome'] > 0, 'fit': lambda s: 0},
]
BY_ID = {f['id']: f for f in CATALOG}
LEADS_TO_SOURCE = ('add-connection',)  # palette commands that start connecting a source


def leads_to_source(href, run):
    """Whether Try it would connect a source: Connections' own suggestions have those, so Try next never does."""
    return str(href or '').startswith('#connect') or run in LEADS_TO_SOURCE


def used(feature, sig):
    return bool(BY_ID[feature]['used'](sig)) if feature in BY_ID else False


def ensure(db):
    for sql in SCHEMA.split(';'):
        db.execute(sql)


def _state(db, name):
    try:
        row = db.execute('SELECT value FROM try_state WHERE name=?', (name,)).fetchone()
    except sqlite3.OperationalError:  # never written yet: status only reads
        return None
    return row[0] if row else None


def off(db):
    return _state(db, OFF) is not None


def held(db):
    """Whether this Machine is in the holdout: chosen once, at random, and kept."""
    kept = _state(db, GROUP)
    if kept:
        return kept == 'held'
    ensure(db)
    group = 'held' if random.random() < HOLDOUT else 'shown'
    db.execute('INSERT OR IGNORE INTO try_state(name,value,at) VALUES(?,?,?)', (GROUP, group, timeutil.now()))
    return group == 'held'


def _day(at):
    return dt.datetime.fromisoformat(at).astimezone(timeutil.local_tz()).date()


def closed(db, current):
    """The ids that may not be picked now: Try it or Not for me, Later or left alone within LATER_DAYS, or left alone
    IGNORED_MAX times. Held rows count as shown."""
    ensure(db)
    today, out, ignored = current.astimezone(timeutil.local_tz()).date(), set(), {}
    for r in db.execute('SELECT id,day,answer,answered_at,shown_at FROM try_log WHERE shown_at IS NOT NULL'):
        fid, day, answer, answered = r[0], dt.date.fromisoformat(r[1]), r[2], r[3]
        if answer in ('tried', 'never'):
            out.add(fid)
        elif answer == 'later' and (today - _day(answered)).days < LATER_DAYS:
            out.add(fid)
        elif not answer and day < today:
            ignored[fid] = ignored.get(fid, 0) + 1
            if (today - day).days < LATER_DAYS:
                out.add(fid)
    return out | {fid for fid, n in ignored.items() if n >= IGNORED_MAX}


def candidates(db, config, current, sig=None, team=False, model=None):
    """[(id, view)], best first: catalog features with their signal (in catalog order), then What's new entries that name their feature."""
    sig = sig or signals(db, config, current)
    shut = closed(db, current)
    found = []
    for f in CATALOG:
        if f['id'] in shut or f['used'](sig) or not f.get('needs', lambda s: True)(sig):
            continue
        if f['fit'](sig):
            if leads_to_source(f.get('href'), f.get('run')):
                continue
            found.append((f['id'], {'id': f['id'], 'title': f['title'](sig), 'icon': f['icon'], **target(f)}))
    seen = whats_new.seen(db)[1]
    # An entry joins once it names its catalog feature: without it, nothing says the owner doesn't use it already
    pool = [e for e in whats_new.applies(whats_new.ENTRIES, team, model, config)
            if e.get('weight') == 3 and e.get('action') and e.get('feature') in BY_ID and e['id'] not in seen
            and 'wn-' + e['id'] not in shut and e['date'] <= current.date().isoformat() and not used(e['feature'], sig)
            and 'included ai' not in (e['title'] + ' ' + e['text']).lower()  # never Included AI
            and not leads_to_source(None, e['action'].get('run'))]
    pool.sort(key=lambda e: e['date'], reverse=True)
    out = list(found)
    out += [('wn-' + e['id'], {'id': 'wn-' + e['id'], 'title': e['title'], 'text': e['text'], 'icon': 'hint',
                                **wn_target(e), 'translate': True}) for e in pool]
    return out


def target(f):
    """Where Try it goes for a catalog feature: {href or run, focus?, computer?} (the CATALOG comment)."""
    return {k: f[k] for k in ('href', 'run', 'focus', 'computer') if f.get(k)}


def wn_target(entry):
    """Where Try it goes for a What's new entry: its feature's own place when that has one, else the entry's button."""
    f = BY_ID[entry['feature']]
    return target(f) if f.get('href') or f.get('run') else {'run': entry['action']['run']}


def busy(db, current):
    """Whether today brought more new to-dos than the owner's usual day (the median of the last 14) and more than BUSY_MIN."""
    tz = timeutil.local_tz()
    midnight = current.astimezone(tz).replace(hour=0, minute=0, second=0, microsecond=0)
    today = _count(db, 'SELECT count(*) FROM suggestions WHERE created_at>=?', (midnight.astimezone(dt.timezone.utc).isoformat(),))
    if today <= BUSY_MIN:
        return False
    days = []
    for n in range(1, 15):
        start = midnight - dt.timedelta(days=n)
        days.append(_count(db, 'SELECT count(*) FROM suggestions WHERE created_at>=? AND created_at<?',
                           (start.astimezone(dt.timezone.utc).isoformat(), (start + dt.timedelta(days=1)).astimezone(dt.timezone.utc).isoformat())))
    return today > statistics.median(days)


def _news_today(db, current):
    """What's new has a notice today (this morning's pick named something)."""
    _, detail = whats_new._detail(db, whats_new.PICK)
    return detail.get('day') == current.astimezone(timeutil.local_tz()).date().isoformat() and bool(detail.get('ids'))


def pick_step(store, config, current=None, team=False, model=None):
    """Once a day (the worker's round): today's suggestion, logged in try_log, or nothing. Also notes when a feature
    suggested in the last ADOPT_DAYS days was first used (the measure). The id picked, or None."""
    current = current or timeutil.clock()
    today = current.astimezone(timeutil.local_tz()).date()
    with store.connect() as db:
        ensure(db)
        if db.execute('SELECT 1 FROM try_log WHERE day=?', (today.isoformat(),)).fetchone():
            return None
        start = whats_new.onboarded(db)
        if off(db) or not start or dt.datetime.fromisoformat(start) + dt.timedelta(days=START_DAYS) > current:
            return None
        sig = signals(db, config, current)
        adopt_from = (today - dt.timedelta(days=ADOPT_DAYS)).isoformat()
        for fid, day in db.execute('SELECT id,day FROM try_log WHERE used_at IS NULL AND shown_at IS NOT NULL AND day>=?', (adopt_from,)).fetchall():
            if used(fid, sig):
                db.execute('UPDATE try_log SET used_at=? WHERE id=? AND day=?', (current.isoformat(), fid, day))
        last = db.execute('SELECT max(day) FROM try_log WHERE shown_at IS NOT NULL').fetchone()[0]
        if last and (today - dt.date.fromisoformat(last)).days < GAP_DAYS or _news_today(db, current):
            return None
        if hint := care_hints.pick(db, config, current, today):  # Take care of this, on a to-do: it takes the day's turn
            db.execute('INSERT INTO try_log(id,day,held,picked_at,view) VALUES(?,?,0,?,?)',
                       (care_hints.CARE + hint[0], today.isoformat(), current.isoformat(), json.dumps({'why': hint[1]})))
            return care_hints.CARE + hint[0]
        found = candidates(db, config, current, sig, team, model)
        if not found:
            return None
        fid = found[0][0]
        hold = held(db)
        db.execute('INSERT INTO try_log(id,day,held,picked_at,shown_at,view) VALUES(?,?,?,?,?,?)',
                   (fid, today.isoformat(), int(hold), current.isoformat(), current.isoformat() if hold else None,
                    json.dumps(found[0][1])))
        return fid


def view(store, current=None):
    """Today's suggestion for To-dos, in the owner's language, or None: {id, title, text?, icon, href or run,
    setup_until}: the dashboard keeps it back while the setup to-do is open, until setup_until (SETUP_DAYS after the
    first look). Only reads: it rides on every status, so it never waits for the write lock. The dashboard says when
    it showed (seen)."""
    current = current or timeutil.clock()
    today = current.astimezone(timeutil.local_tz()).date().isoformat()
    with store.connect() as db:
        try:
            row = db.execute('SELECT id,held,view FROM try_log WHERE day=? AND answer IS NULL', (today,)).fetchone()
        except sqlite3.OperationalError:  # no pick ever made
            return None
        if not row or row[1] or off(db) or busy(db, current):
            return None
        try:
            out = json.loads(row[2] or 'null')
        except ValueError:
            out = None
        if not isinstance(out, dict) or out.get('id') != row[0]:
            return None
        start = whats_new.onboarded(db)
    if start:
        out['setup_until'] = (dt.datetime.fromisoformat(start) + dt.timedelta(days=SETUP_DAYS)).isoformat()
    if out.pop('translate', False):
        out['title'], out['text'] = i18n.t(out['title']), i18n.t(out['text'])
    return {k: v for k, v in out.items() if v is not None}


def care_view(store, current=None):
    """Today's turn when it went to Take care of this, on its to-do (care_hints.shown), or None."""
    current = current or timeutil.clock()
    with store.connect() as db:
        try:
            row = db.execute("SELECT id,view FROM try_log WHERE day=? AND answer IS NULL AND id LIKE 'care:%'",
                             (current.astimezone(timeutil.local_tz()).date().isoformat(),)).fetchone()
        except sqlite3.OperationalError:
            return None
        return care_hints.shown(db, row) if row and not off(db) and not busy(db, current) else None


def answer(store, fid, said, current=None):
    """The dashboard showed today's suggestion (seen), or Try it (tried), Not for me (never) or × (later) on it."""
    if said not in ANSWERS + ('seen',) or not isinstance(fid, str) or len(fid) > 80:
        raise ValueError('Unknown answer')
    current = current or timeutil.clock()
    with store.connect() as db:
        ensure(db)
        db.execute('UPDATE try_log SET shown_at=? WHERE id=? AND answer IS NULL AND held=0 AND shown_at IS NULL',
                   (current.isoformat(), fid))
        if said != 'seen':
            db.execute('UPDATE try_log SET answer=?,answered_at=? WHERE id=? AND answer IS NULL AND held=0',
                       (said, current.isoformat(), fid))


def set_on(store, on):
    """Settings, General, Suggestions to try: on (the default) or off."""
    with store.connect() as db:
        ensure(db)
        if on:
            db.execute('DELETE FROM try_state WHERE name=?', (OFF,))
        else:
            db.execute('INSERT OR IGNORE INTO try_state(name,value,at) VALUES(?,?,?)', (OFF, 'off', timeutil.now()))


def report(db):
    """The measure, on this Machine: {'shown': {picks, tried, never, later, adopted}, 'held': {picks, adopted}}."""
    ensure(db)
    out = {}
    for group, flag in (('shown', 0), ('held', 1)):
        r = db.execute("SELECT count(*),sum(answer='tried'),sum(answer='never'),sum(answer='later'),"
                       "sum(used_at IS NOT NULL) FROM try_log WHERE held=? AND shown_at IS NOT NULL AND id NOT LIKE 'care:%'", (flag,)).fetchone()
        out[group] = {'picks': r[0], 'tried': r[1] or 0, 'never': r[2] or 0, 'later': r[3] or 0, 'adopted': r[4] or 0}
    return out


class TryNextApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'try_answer': 'try_next_action', 'try_setting': 'try_next_action'}

    def try_next_action(self, name, args, owner_dashboard):
        """Try it, Not for me or × on today's suggestion (try_answer), or Settings' switch (try_setting): the owner's
        own dashboard only."""
        if not owner_dashboard:
            raise OwnerError('Only the owner answers a suggestion, on the dashboard')
        if name == 'try_setting':
            set_on(self.store, args.get('on') is True)
        else:
            answer(self.store, args.get('id'), args.get('answer'))
        return {'try_next': view(self.store), 'try_next_on': self.try_next_on()}

    def try_next_on(self):
        with self.store.connect() as db:
            return not off(db)

    def try_next_pick(self):
        """The worker's round: today's pick (pick_step), with What's new's team and model."""
        return pick_step(self.store, self.config, team=self.whats_new_team(), model=self.whats_new_model())
