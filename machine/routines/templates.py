"""Routine templates (docs/help/routines.md, "Templates"): ready-made routines the owner adds with one tap on the
Routines page. A template's routine is an ordinary one (origin 'template:<key>'): it can be paused, stopped, run now,
moved to another time, renamed and edited like any routine. Its words are the template's own (WORDS, shown in the
owner's language) until the owner changes them in Edit.

While its words are the template's own and it has no script steps (own), its run is the template's own code, not a
turn on its words (machine.app.routines.routine_template_run): Newsletter cleanup is plain code, no model; Spam cleanup runs every
hour (HOURLY): plain code lists the mail by unknown senders that is new since its last run, and only when there is any
does one small model call (no tools, no agent) read just those. Each ends in at most one to-do with a
choice per item (machine/routines/mail_cleanup.py), and nothing changes until the owner confirms there. Birthdays is plain code too
(machine/routines/birthdays.py, machine/app/birthdays.py): a to-do per close contact with a birthday today, its greeting drafted on their usual
channel and sent only when the owner says so. Daily digest (machine/routines/reading_digest.py, machine/app/reading_digest.py): plain code lists
the new unread newsletters, and only when there are any does one small model call pick the few worth reading, for the
interests the owner sees and edits on its card. Subscriptions and trials runs every month (MONTHLY;
machine/routines/subscriptions.py, machine/app/subscriptions.py): plain code finds recurring charges and trial, renewal and price notices in the
mail, and only when there are any does one small model call confirm them; a daily plain-code check between runs warns
about a charge within 7 days. Stay in touch (machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py): plain code shortlists the people
the owner picked on its card who are due a nudge (a long gap and something concrete to say, at most two a week), and
only when there are any does one small model call name a specific reason per person, or none. A rename alone keeps
this cheap path.
Second-hand finds (machine/routines/secondhand.py, machine/app/secondhand.py) is the one template added many times,
each routine with its own search page and filters (`many`): every 3 hours it reads the search in The Machine's own
browser, filters the new listings in plain code, and only then has a small model call per listing judge its photo and
seller, under a daily cap. A rename alone keeps this cheap path.
Reorders (machine/routines/reorder.py, machine/app/reorder.py): every morning plain code lists the Shopify stores' order mail not read yet, and
only when there is any does one small model call read just those; plain code then makes a quiet to-do per item bought
at a steady pace that is nearly due again, with a link to the store.
Connect the dots runs every week (WEEKLY; machine/app/connect_dots.py): the weekly pass across threads (machine/routines/opportunities.py)
unchanged, with its checks, its dedup and Work and Personal apart, at most four to-dos. An owner who had config
`opportunities` on gets it once, as a routine of this template (ConnectDots.start), and the old weekly worker never
runs while one exists (ever).
Discoveries runs every week (WEEKLY; machine/routines/discoveries.py, machine/app/discoveries.py): plain code reads what the owner works on, and
only when there is any does one small model call pick what to look up; a few web searches with code-checked queries,
then, only when they found pages not read before, one more small call keeps what could change what the owner does,
each an ordinary quiet to-do with its pages as sources. A rename alone keeps this cheap path.
Utilities check runs every month (MONTHLY, with the flag `admin`; machine/admin/utilities.py, machine/app/utilities.py): plain code finds the
contracts that are due for a look on the Admin page, no model; the comparing is the to-do's own Do it.

Once the owner edits its words (or adds script steps), it runs as a normal routine on them: a read-only turn each run.
Its origin still names the template, so Templates shows it as added. An edited Newsletter or Spam cleanup still sees
the mail its template would list and may pick from it (machine.app.mail_cleanup.routine_cleanup_lines): its picks become the same
cleanup to-do, one choice per item. An edited Birthdays ends like any routine, in its result and at most one draft.
Back to the template in Edit (routine_edit back) puts the template's words back, drops script steps and runs its code
again.

No table: the catalog is here, and a template is added when a live routine has its origin.

A template's code is a Template (below), not an App mixin: machine/main.py lists them (ROUTINE_TEMPLATES), and the
routines worker and App.action load them from that list."""
import i18n

AT = '07:30'  # before the morning summary, so the to-do waits there; an hourly one runs at :30
DAILY = 'daily'  # recurring.PRESETS
HOURLY = 'hourly'  # routines.HOURLY: often enough to be there before the owner marks spam by hand
MONTHLY = 'monthly'  # recurring.PRESETS: on the day it was added; the 7-day warning in between is daily plain code
WEEKLY = 'weekly'  # recurring.PRESETS: Connect the dots and Discoveries, on the weekday it was added
EVERY_3_HOURS = {'unit': 'hour', 'n': 3}  # routines.hours: Second-hand finds, often enough for a good listing

# key -> its name, what it does (the Templates list) and its words (its routine's words, what Edit shows), in the
# owner's language at view time (scripts/i18n_extract.py SERVER_TEXT)
TEMPLATES = {
    # one for every cleanup (machine/routines/inbox_cleanup.py): with its flag on it takes the place of the two below
    'inbox': {'name': 'Inbox Cleanup', 'what': 'Clears what doesn’t need you. You decide what goes.', 'rule': HOURLY,
              'words': 'Find the emails I don’t need: spam that got through, newsletters I don’t read and automated mail that asks nothing of me. Put them in one to-do with '
                       'why for each, where I keep what I want and clean up the rest in one go.',
              # with `spam_auto` on, as for `spam` below
              'auto': {'what': 'Clears what doesn’t need you. Obvious spam goes by itself, you decide on the rest.',
                       'words': 'Find the emails I don’t need: spam that got through, newsletters I don’t read and automated mail that asks nothing of me. Move what is '
                                'surely spam to my spam folder. Put the rest in one to-do with why for each, where I keep what I want and clean up the rest in one go.'}},
    'newsletters': {'name': 'Newsletter cleanup', 'what': 'Every morning, one to-do with the past day’s newsletters. Keep or unsubscribe each one.',
                    'words': 'Find the newsletters and mailing list emails that came in since the last run, one per sender. '
                             'Put them in one to-do where I pick Keep or Unsubscribe for each.'},
    'spam': {'name': 'Spam cleanup', 'what': 'Every hour, a to-do with any new spam that got through. Mark each one as spam or not.',
             'rule': HOURLY, 'was': ('Every morning, one to-do with spam that got through. Mark each one as spam or not.',),
             'words': 'Find clear spam from unknown senders since the last run: cold sales pitches, scams, phishing and fake '
                      'invoices. Leave out newsletters I signed up for, receipts and real people. Put them in one to-do where '
                      'I pick Spam or Not spam for each.',
             # the offer above the to-dos (machine/routines/offers.py): true with `spam_auto` on or off
             'offer': 'Every hour, finds spam that got through and clears it with you.',
             # with `spam_auto` on (machine/routines/spam_auto.py)
             'auto': {'what': 'Every hour, moves obvious spam that got through to your spam folder. A to-do only for what may be worth a look.',
                      'words': 'Find spam from unknown senders since the last run. Move what is surely spam to my spam folder. Put the '
                               'rest in one to-do, with why it may be worth a look, where I pick Spam or Not spam for each.'}},
    'digest': {'name': 'Daily digest', 'what': 'Every morning, the few newsletter pieces worth your time, picked for what you care about.',
               'words': 'Read my newsletters since the last run and pick the few pieces most worth my time, for what I care about. '
                        'Put them in one to-do, each with one line on why it matters and a link to the original.'},
    'birthdays': {'name': 'Birthdays', 'what': 'Every morning, a to-do with a short greeting for each close contact who has a birthday.',
                  'words': 'Find my close contacts who have a birthday today. For each one, write a short greeting in their '
                           'language, where I usually talk with them, for me to send.'},
    'subscriptions': {'name': 'Subscriptions and trials', 'rule': MONTHLY,
                      'what': 'Every month, your subscriptions and trials and what they cost, plus a heads-up before one charges. Keep or cancel each one.',
                      'words': 'Find my subscriptions and free trials in receipts, invoices and renewal notices in my mail: what each '
                               'costs, when it charges next, trials that end and prices that go up. Put them in one to-do where I pick '
                               'Keep or Cancel for each, and warn me when one charges within 7 days.'},
    'touch': {'name': 'Stay in touch', 'what': 'Now and then, a nudge to reach out to someone close, when there’s a real reason. At most two a week.',
              'words': 'For the people I picked, when we haven’t talked in much longer than usual and there is something specific '
                       'to follow up on, make a to-do with the reason and a short message to send. At most two a week.'},
    'secondhand': {'name': 'Second-hand finds', 'rule': EVERY_3_HOURS, 'many': True,
                   'what': 'Every 3 hours, new listings on a second-hand search, each with a short check of its condition and seller.',
                   'words': 'Look at my second-hand search for new listings that fit my filters. For each, judge its condition from '
                            'the photos and description, and the seller from their reviews. Put the good ones in one to-do, each '
                            'with a one-line verdict, its photo and a link. Never contact a seller, bid or buy.'},
    'reorder': {'name': 'Reorders', 'what': 'A to-do when something you buy again and again from an online store is likely due again.',
                'words': 'Find things I buy again and again in my order confirmations from online stores. When one is likely '
                         'due again, make a to-do with the item, the store, the last price and when I last bought it. Never buy anything.'},
    'dots': {'name': 'Connect the dots', 'rule': WEEKLY,
             'what': 'Every week, up to four to-dos for work that only shows across separate threads.',
             'words': 'Read my recent threads side by side and find work that only shows when separate threads are put together, like '
                      'the same problem from several people, a need in one and an offer in another, or dates that clash. Quote '
                      'each thread, never mix Work and Personal, and make a to-do only with clear evidence, at most four a week.'},
    'revisit': {'name': 'What changed?', 'rule': WEEKLY,
                'what': 'Every week, a to-do only when a new message changes something you discussed or decided months ago.',
                'words': 'Compare new messages with older ones in my email and chats, never Work with Personal. Show what changed, both '
                         'messages and a draft or comparison. Skip anything dismissed.',
                'was': ('Compare new mail with older email in the same mailbox. Show what changed, both sources and a draft or comparison. Skip anything dismissed.',
                        'Every week, a to-do only when new mail changes something you discussed or decided months ago.')},
    'discover': {'name': 'Discoveries', 'rule': WEEKLY,
                 'what': 'Every week, a look outside for what could change what you do: a to-do only when it finds something.',
                 'words': 'Look on the web for developments that could change what I do, from my projects, open to-dos, interests and '
                          'what you know about me. Only what could lead to a decision or an action, never news to read. Make a '
                          'to-do for each, with a short why and its sources.'},
    'utilities': {'name': 'Utilities check', 'rule': MONTHLY,
                  'what': 'Every month, a look at your energy, internet and phone contracts: a to-do only when one is worth comparing now.',
                  'words': 'When an energy, internet or phone contract of mine ends soon, gets a new price or hasn’t been looked at for a year, make a '
                           'to-do to compare it: find out how it works where I live, use official sites, my own usage and what I pay now, and '
                           'show me at most three offers. Never sign up, switch or cancel.'},
}
CLEANUP = ('newsletters', 'spam')  # an edited one may still end in the cleanup to-do (machine.app.mail_cleanup.routine_cleanup_lines)
FLAGS = {'inbox': 'inbox_cleanup', 'revisit': 'what_changed', 'utilities': 'admin'}  # a template behind a config key, off unless it is true (docs/configuration.md)


def shown(config, key):
    """Is this template there on this Machine: one behind a flag (FLAGS) only with that config key true. Off, Templates
    leaves it out, Add refuses it, it is never offered and a routine of it from before makes no to-do."""
    flag = FLAGS.get(key)
    return not flag or (config or {}).get(flag) is True


class Template:
    """A routine template's code: its run while the routine's words are its own, the to-do kind that run ends in, and
    the dashboard actions on that to-do. One per App, made on first use (load).
    KEYS: the TEMPLATES keys it runs (their name, words and rhythm stay in TEMPLATES, which the Routines page reads
      without the App). KIND: its to-do kind (machine/todo_kinds.py), or None when its to-dos are ordinary ones. ACTIONS: action name -> its method, called as
      method(name, args, owner_dashboard) (App.action). STEP: the name step() fails under in the routines worker, when
      it has a step of its own. START: the same for start(), its part of the service's start.
    A name it doesn't have itself is the App's (self.store, self.config, self.routine_spawn), so code moved here from
    an App mixin reads as it did. What it sets on itself stays its own: only the template reads it back
    (tests/test_app_mixins.py checks that no App mixin reads a name a template sets)."""
    KEYS = ()
    KIND = None
    ACTIONS = {}
    STEP = None
    START = None

    def __init__(self, app):
        self.app = app

    def __getattr__(self, name):
        try:
            app = self.__dict__['app']
        except KeyError:
            raise AttributeError(name) from None
        return getattr(app, name)

    def run(self, run, key):
        """A run of its routine (machine.app.routines.routine_template_run): True when it is done here, never an agent turn."""
        raise NotImplementedError

    def setup_of(self, args):
        """A template added many times (TEMPLATES 'many'): its setup from the template card's fields, checked, with the
        new routine's name ({'name', ...}); OwnerError says what is wrong."""
        raise NotImplementedError

    def setup_save(self, db, routine_id, made, stamp):
        """Keep setup_of's setup for the routine just made, in the same transaction."""
        raise NotImplementedError

    def ready(self):
        """Whether there is something here for it to work with, for a routine turned on by default (machine/routines/defaults.py)."""
        return False

    def step(self):
        """Its part of each round of the routines worker, if any (STEP)."""

    def start(self):
        """Its part of the service's start, if any (START)."""


def load(app, templates):
    """{key: its Template} for this App: one of each class in templates, in their order."""
    out = {}
    for cls in templates:
        made = cls(app)
        for key in cls.KEYS:
            out[key] = made
    return out


def actions(templates):
    """{action name: the Template class that handles it}."""
    return {name: cls for cls in templates for name in cls.ACTIONS}


def rule(key):
    """How often a template's routine runs: its own rhythm, else daily."""
    return TEMPLATES[key].get('rule', DAILY)


def hourly_spam(db, stamp, ids=None):
    """A Spam cleanup added while it ran daily, still on the template's time (the owner never changed when): hourly
    from now on, its first hourly run right away. Changed when: left as the owner set it."""
    from machine.routines import core as routines  # machine/routines/core.py owns the table
    return routines.rerule(db, 'template:spam', {'unit': 'day', 'n': 1}, AT, routines.HOURLY, stamp, ids)


def key_of(origin):
    """The template a routine came from ('newsletters'), or None."""
    origin = str(origin or '')
    key = origin[9:] if origin.startswith('template:') else None
    return key if key in TEMPLATES else None


def _flat(text):
    return ' '.join(str(text or '').split())


def _now(key, config):
    """A template as it works on this Machine: Spam cleanup and Inbox Cleanup say what they do by themselves while `spam_auto` is on."""
    t = TEMPLATES[key]
    return t['auto'] if 'auto' in t and (config or {}).get('spam_auto') is True else t


def what(key, config=None):
    """What a template does, in the owner's language."""
    return i18n.t(_now(key, config)['what'])


def words(key, config=None):
    """A template's words in the owner's language: what its routine's card and Edit show while they are its own."""
    return i18n.t(_now(key, config)['words'])


def is_own(key, text):
    """Are these words the template's own? Its English words as stored, the same in the owner's language (Edit saved
    as shown), or what a routine added before the template had words was made with (its 'what')."""
    if key not in TEMPLATES:
        return False
    t = TEMPLATES[key]
    return _flat(text) in {_flat(t['words']), _flat(words(key)), _flat(t['what']), *map(_flat, t.get('was', ())),
                           *(_flat(x) for x in t.get('auto', {}).values()), *(_flat(i18n.t(x)) for x in t.get('auto', {}).values())}


BOUND = ('discover', 'inbox', 'revisit', 'utilities')  # edited searches stay inside their template's source and evidence checks


def bound(origin):
    """The template whose own code runs its routines whatever their words (BOUND), or None. Edited words then go to
    that code as the owner's wish, never to an agent turn with its own web search."""
    key = key_of(origin)
    return key if key in BOUND else None


def own(origin, text, steps=None):
    """The template whose own code runs a routine or a run with these words and steps, or None: one from a template
    with the template's words and no script steps."""
    key = key_of(origin)
    return key if key and not steps and is_own(key, text) else None


def view(db, spam_needs=None, config=None):
    """The Templates section: [{key, name, what, added}], added when a live routine (on or paused) has its origin. One
    behind a flag the config doesn't turn on (shown) is left out. Every
    template has an action on the page: Add, or for Spam cleanup with no mail account (spam_needs 'mail') a line saying
    so with Connect mail. One the owner adds many times, each with its own setup (many: Second-hand finds, one routine
    per search), is never added: Add opens its setup (setup) every time."""
    live = {r[0] for r in db.execute("SELECT origin FROM routines WHERE origin LIKE 'template:%' AND state IN ('on','paused')")}
    return [{'key': key, 'name': i18n.t(t['name']), 'what': what(key, config), 'added': not t.get('many') and 'template:' + key in live,
             **({'needs': spam_needs} if key in ('spam', 'inbox') and spam_needs else {}), **({'setup': True} if t.get('many') else {})}
            for key, t in TEMPLATES.items() if shown(config, key) and not (key in CLEANUP and shown(config, 'inbox'))]


def ever(db, key):
    """Has this template had a routine, in any state (a stopped one too)?"""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='routines'").fetchone():
        return False
    return db.execute('SELECT 1 FROM routines WHERE origin=? LIMIT 1', ('template:' + key,)).fetchone() is not None


def live(db, key):
    """The live routine (on or paused) of a template, or None."""
    return db.execute("SELECT * FROM routines WHERE origin=? AND state IN ('on','paused') ORDER BY created_at LIMIT 1",
                      ('template:' + key,)).fetchone()
