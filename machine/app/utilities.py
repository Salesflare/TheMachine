"""Utilities check, the App's part: its routine template (routine_templates.Template), listed in machine/main.py's ROUTINE_TEMPLATES
(docs/code-map.md). machine/admin/utilities.py has the rules: which contract is due, the to-do's words and what its run is told.

Its run (run, from machine.app.routines.routine_template_run, also once the owner edited its words: routine_templates.BOUND) is
plain code: every month, at most two ordinary quiet to-dos, or nothing new. The comparing is the to-do's own Do it. A test run
only shows what it would make."""
import logging
import sqlite3

import i18n
from machine.admin import utilities
from machine.routines import core as routines
from machine.routines import defaults
from machine.routines import templates as routine_templates

LOG = logging.getLogger('personal-assistant')
KEY = 'utilities'


class UtilitiesTemplate(routine_templates.Template):
    KEYS = (KEY,)  # its to-dos are ordinary ones

    def run(self, run, key):
        """A Utilities check run (routine_template_run): always done here, never an agent turn (True)."""
        today, made = self.routines_now().date().isoformat(), []
        if self.admin_on():
            with self.store.connect() as db:
                found = utilities.due(db, today)
            for x in found:
                title, body = utilities.text(x)
                if routines.is_test(run):
                    made.append(f'- **{title}**: {body}')
                elif self.utilities_todo(run, x, title, body, today):
                    made.append('- ' + title)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if made:
                routines.report(db, run['id'], text='\n'.join(made), stamp=self.routines_stamp())
            else:
                routines.report(db, run['id'], nothing=True, why=i18n.t('No contract to check now'), stamp=self.routines_stamp())
        return True

    def utilities_todo(self, run, found, title, body, today):
        row, work = found['row'], found['row']['side'] == 'work'
        events = utilities.evidence(row)
        try:
            saved = self.store.suggest(f'{utilities.KEY}{events[0]}:{today}', title, body, events, 'now', work=work, personal=not work, quiet=True, due=found['day'])
        except ValueError as error:
            LOG.info('utilities check not saved error=%s', type(error).__name__)
            return False
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            utilities.checked(db, row, today)
            defaults.first(db, run['routine_id'], saved['id'])
        return True

    def utilities_lines(self, job):
        """What the run of one of its to-dos is told on top (utilities.lines); '' for any other, or with Admin off."""
        if not self.admin_on():
            return ''
        try:
            with self.store.connect() as db:
                held = routine_templates.live(db, KEY)
                words = held['instructions'] if held else ''
                return utilities.lines(db, job['suggestion_id'], '' if not words or routine_templates.is_own(KEY, words) else words)
        except (sqlite3.Error, ValueError, KeyError) as error:
            LOG.error('utilities check lines error=%s', type(error).__name__)
            return ''
