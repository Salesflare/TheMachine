"""An AI that has finished no review for days while messages wait is never silent, whatever the cause (2026-12: two
Machines waited for weeks): one line in Needs you for the owner of an AI of their own (item), and one a day in the
error reports for the team (App.reviews_silent_note). Not while another line already says it: a sign-in that ended, no
AI at all, a usage limit's banner. Counts and fixed codes only."""
import datetime as dt
import logging
import sqlite3
import time

import model_check
from machine.store import review_pause, review_wait
from machine.store.events import SET_ASIDE_AFTER
from models import included as models_included, main_model
from timeutil import now

LOG = logging.getLogger('personal-assistant')
SILENT_DAYS = 3
LOOK_SECONDS = 3600  # the worker looks this often whether the team should hear it
SAID = ('claude-signed-out', 'chatgpt-signed-out', 'model-signed-out', 'no-ai')  # Needs you's own lines for an AI that can't run
WAITS = {'limit', 'week', '5h'}  # review_pause: the owner's plan is what holds the reviews
TEXT = 'Your AI hasn’t finished checking any messages for days. They wait, nothing is lost.'
LIMIT_TEXT = 'Your messages have waited for days because your AI plan is near its limit. Checks go on when it resets.'


def silent(db, config, sources, current=None):
    """None, or why nothing was reviewed: {'why': review_pause's window or None, 'error': the last review's code}. Silent:
    reviews are on, a message has waited SILENT_DAYS and no review finished well since then."""
    if not (config.get('review_worker') or {}).get('enabled'):
        return None
    since = ((current or dt.datetime.fromisoformat(now())) - dt.timedelta(days=SILENT_DAYS)).isoformat()
    if db.execute("SELECT 1 FROM review_runs WHERE status='ok' AND finished_at>? LIMIT 1", (since,)).fetchone():
        return None
    first = db.execute('SELECT min(started_at) FROM review_runs').fetchone()[0]
    if not first or first > since:  # reviews that only just began, or never did: the first look says how it goes
        return None
    if not db.execute(f'SELECT 1 FROM events WHERE analyzed_version<version AND deferrals<? AND ingested_at<? AND {review_wait.CONNECTED} LIMIT 1',
                      (SET_ASIDE_AFTER, since, sources)).fetchone():
        return None
    last = db.execute('SELECT error FROM review_runs WHERE finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 1').fetchone()
    return {'why': (review_pause.report(db) or {}).get('window'), 'error': last and last[0]}


def item(found, manage_step):
    """Needs you's line for it, with the one step that helps: the AI step of the account's page, else Settings."""
    if found['why'] in WAITS:
        return {'id': 'ai-silent', 'text': LIMIT_TEXT, 'url': '#settings/model', 'action': 'Show', 'stay': True}
    return {'id': 'ai-silent', 'text': TEXT, 'url': manage_step or '#settings/model', 'action': 'Fix it' if manage_step else 'Show', **({'sheet': 'pick'} if manage_step else {}), 'stay': True}


class SilentApp:
    ACTIONS = {}

    def reviews_silent(self):
        """silent() for this Machine, or None; a database that can't be read now says nothing."""
        try:
            with self.store.connect() as db:
                return silent(db, self.config, self.review_waiting(db)[1])
        except (sqlite3.Error, ValueError) as error:
            LOG.info('reviews silent error=%s', type(error).__name__)
            return None

    def silent_item(self, items, last_completed, limited):
        """Needs you's line, or None. Looked for only when no review finished for SILENT_DAYS (`last_completed`, already
        read for the page), on an AI of the owner's own, and while nothing on the page says why (`items`, `limited`)."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=SILENT_DAYS)).isoformat()
        if (last_completed or '') > since or limited or models_included(self.config) or any(i.get('id') in SAID for i in items):
            return None
        found = self.reviews_silent()
        if not found or found['why'] in ('signin', 'night', 'memory'):
            return None
        from machine.app import ai_signin
        manage = str(self.config.get('manage_url') or '')
        return item(found, ai_signin.ai_step(manage) if manage.startswith('https://') else None)

    def reviews_silent_note(self):
        """The team's line, once a day while it lasts: why, as a fixed code. Nothing for what only the owner can end and
        was told (a sign-in that ended, a plan at its limit)."""
        if time.monotonic() - getattr(self, 'silent_looked', float('-inf')) < LOOK_SECONDS:
            return False
        self.silent_looked = time.monotonic()
        day = now()[:10]
        if getattr(self, 'silent_noted', None) == day:
            return False
        found = self.reviews_silent()
        if not found or found['why'] == 'signin' or found['why'] in WAITS:
            return False
        with self.store.connect() as db:
            check = model_check.last(db)
        if model_check.oauth_signed_out(self.config, check, main_model(self.config)):
            return False
        self.silent_noted = day
        self.store.record_error('review', 'ReviewsSilent.' + (found['error'] or 'none'), 'no review result', 'machine/app/ai_silent.py', 'reviews_silent_note')
        LOG.error('reviews silent error=%s check_ok=%s', found['error'] or '-', (check or {}).get('ok'))
        return True
