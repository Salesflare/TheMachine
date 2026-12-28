"""The Birthdays template, the App's part: its routine template (routine_templates.Template), listed in machine/main.py's
ROUTINE_TEMPLATES with its Facebook import (docs/code-map.md).

Its run (run, from machine.app.routines.routine_template_run) is plain code, no model: whose birthday it is today among the
people the owner is close to (machine/routines/birthdays.py), from the calendars, Google's birthday events and its contacts' Birthdays
calendar (read here with calendar.readonly), Outlook's Birthdays calendar (read here with Calendars.Read: the scopes the
calendars already have, never a new one), Google contacts' birthdays and Birthday fields in the Graph. Each
of them the owner didn't wish a happy birthday yet today (birthdays_wished) gets one to-do on the channel the owner usually writes to them on, prepared ahead: the draft greeting is
written in that conversation, so in their language and the owner's voice, and nothing is sent until the owner says
so. A day without birthdays makes nothing. The small model is asked one thing, and only when the owner wrote to them today."""
import datetime as dt
import logging

from machine.routines import birthdays, defaults
import i18n
import model_service
from machine import locale_prefs
from machine.sources import ms_graph
from machine.routines import templates as routine_templates
from machine.routines import core as routines
from machine.sources.reading import SourceError, credential, gog_read
from timeutil import local_tz
from machine.prompts.draft_language import draft_language_answer
from models import small_model
import timeutil

LOG = logging.getLogger('personal-assistant')
FROM = {'google': 'Google contacts', 'google_calendar': 'Google Calendar', 'linkedin_catch_up': 'LinkedIn', 'facebook': 'Facebook', 'notes': 'your notes'}  # whose date it is, where two differ
WISHED_SECONDS = 20  # the small model's yes or no on whether they were wished already
CALENDAR_READ = 'https://www.googleapis.com/auth/calendar.readonly'  # the scope the calendar already has


class Birthdays(routine_templates.Template):
    KEYS = ('birthdays',)
    # Its greetings are ordinary to-dos; the one kind of its own is its Import birthdays from Facebook to-do
    # (machine/app/birthdays_facebook.py, which machine/main.py composes with this into BirthdaysTemplate)
    KIND = 'facebook_birthdays'
    ACTIONS = {}  # its run starts from routines; the owner's tap on a greeting's to-do is any to-do's

    def run(self, run, key):
        """A Birthdays run (routine_template_run): plain code too; Outlook's Birthdays calendar is read in it."""
        self.routine_spawn(lambda _: self.birthdays_run(run), run['id'])
        with self.store.connect() as db:
            asked = not defaults.ours(db, run['routine_id'])
        if asked:  # once: Import birthdays from Facebook (machine/app/birthdays_facebook.py); not for one they didn't add
            self.birthdays_facebook_spawn(self.birthdays_facebook_offer, run)
        return True

    def ready(self):
        """A birthday is known here, or on one of their calendars."""
        with self.store.connect() as db:
            if birthdays.known(db):
                return True
        tz = local_tz()
        today = timeutil.clock(tz).date()
        return bool(self.birthdays_google(today, tz, days=366) or self.birthdays_outlook(today, tz, days=366))

    def birthdays_run(self, run):
        """A Birthdays run: today's to-dos (a test run only names them), then the run's result: who has one."""
        tz = local_tz()
        today = timeutil.clock(tz).date()
        outlook, code = self.birthdays_outlook(today, tz), self.birthdays_code()
        self.birthdays_save(self.birthdays_google(today, tz), code)
        with self.store.connect() as db:
            people = birthdays.today(db, today, tz, outlook, code)
        maybe = [p for p in people if p.get('either')]  # named with both dates, never a to-do: the day may be wrong
        done = [p for p in people if p not in maybe and not routines.is_test(run) and self.birthdays_wished(p, today)]
        made = [(p['name'], None if routines.is_test(run) else self.birthdays_todo(p, today)) for p in people if p not in maybe and p not in done]
        wished = [name for name, todo in made if todo or routines.is_test(run)]
        lines = [i18n.t('Birthdays today: {}.', ', '.join(wished))] if wished else []
        lines += [i18n.t('Wished a happy birthday already: {}.', ', '.join(p['name'] for p in done))] if done else []
        lines += [i18n.t('{}’s birthday is {} or {}. Pick the right one on their page.', p['name'], *(
            f"{locale_prefs.day_text(dt.date(2000, d['month'], d['day']), weekday=False)} ({i18n.t(FROM.get(d['source'], d['source'].capitalize()))})" for d in p['either'][:2])) for p in maybe]
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for todo in [t for _, t in made if t][:1]:
                defaults.first(db, run['routine_id'], todo)
            if lines:
                routines.report(db, run['id'], text=' '.join(lines), stamp=self.routines_stamp())
            else:
                routines.report(db, run['id'], nothing=True, why=self.birthdays_none(today, tz), stamp=self.routines_stamp())
        return True

    def birthdays_none(self, day, tz):
        """Why a run found nobody: no birthdays today, or no birthday info on this Machine at all, with what would add
        some given the calendars it reads (Google and Outlook show contacts' birthdays on them)."""
        with self.store.connect() as db:
            if birthdays.known(db):
                return i18n.t('No birthdays today')
        if self.birthdays_outlook(day, tz, days=366) or self.birthdays_google(day, tz, days=366):
            return i18n.t('No birthdays today')
        own = [a for a in self.config.get('accounts', []) if not a.get('shared') and a.get('calendar_id', 'primary') == 'primary']
        google = any(a.get('service') == 'calendar' for a in own)
        outlook = any(a.get('service') == 'outlook_calendar' for a in own)
        if google and outlook:
            return i18n.t('No birthday info yet. Add birthdays to your contacts.')
        if google:
            return i18n.t('No birthday info yet. Add birthdays to your Google contacts.')
        if outlook:
            return i18n.t('No birthday info yet. Add birthdays to your Outlook contacts.')
        return i18n.t('No birthday info yet. Connect your calendar, or add a Birthday field to people in the Graph.')

    def birthdays_outlook(self, day, tz, days=1):
        """The titles on the owner's Outlook Birthdays calendars today (or in the days from it). An account that can't
        be read is skipped."""
        start, end = birthdays.window(day, tz, days)
        titles = []
        for account in self.config.get('accounts', []):
            if account.get('service') != 'outlook_calendar' or account.get('shared') or account.get('calendar_id', 'primary') != 'primary':
                continue
            try:
                with ms_graph.budget(ms_graph.ROUND_SECONDS):  # a read Graph fails now and then is tried again
                    found = ms_graph.call(self.config, credential, account, 'calendars.list', {'$select': 'id,name', '$top': 50})
                    for calendar in found.get('value') or ():
                        if birthdays.fold(calendar.get('name')) not in birthdays.CALENDAR_NAMES or not calendar.get('id'):
                            continue
                        page = ms_graph.call(self.config, credential, account, 'calendars.view',
                                             {'id': calendar['id'], 'startDateTime': start, 'endDateTime': end, '$select': 'id,subject,isAllDay,isCancelled,start,end,originalStartTimeZone,originalEndTimeZone', '$top': 50})
                        found_events = [e for e in page.get('value') or () if not e.get('isCancelled')]
                        for raw, event in zip(found_events, ms_graph.calendar_items(found_events, '')):
                            # the view gives every event the hours touch: away from UTC, the day before's or after's too
                            if days > 1 or (event.get('start') or {}).get('date', day.isoformat()) == day.isoformat():
                                titles.append(str(raw.get('subject') or ''))
            except (ms_graph.GraphError, ValueError, RuntimeError, OSError) as error:
                LOG.info('birthdays outlook unread error=%s', type(error).__name__)
        return titles

    def birthdays_google(self, day, tz, days=1):
        """Today's birthdays (or in the days from it) on the owner's Google calendars, read now with calendar.readonly:
        Google's birthday events on the main calendar and the contacts' Birthdays calendar, also when it isn't
        connected or the sync leaves them out. Each Google account once; one that can't be read is skipped."""
        start, end = birthdays.window(day, tz, days)
        found, seen = [], set()
        for account in self.config.get('accounts', []):
            if (account.get('service') != 'calendar' or account.get('shared') or account.get('calendar_id', 'primary') != 'primary'
                    or account.get('transport') not in ('gog', 'broker') or str(account.get('email') or '').lower() in seen):
                continue
            seen.add(str(account.get('email') or '').lower())
            for calendar_id, only in (('primary', {'eventTypes': 'birthday'}), (birthdays.CONTACTS_CALENDAR, {})):
                params = {'calendarId': calendar_id, 'timeMin': start, 'timeMax': end, 'singleEvents': True, 'maxResults': 250, **only}
                try:
                    page = gog_read(self.config, account, 'calendar', 'v3', 'calendar.events.list', params, CALENDAR_READ)
                except (SourceError, ValueError, RuntimeError, OSError) as error:
                    LOG.info('birthdays google unread error=%s', type(error).__name__)
                    continue
                found += birthdays.google_birthdays(page.get('items'), day if days == 1 else None, calendar_id != 'primary')
        return found

    def birthdays_save(self, google, code):
        """Each Google birthday that is a close person's becomes their Birthday (source google_calendar), so their page
        shows it and the run reads it there: never over the owner's own (set or removed), and not again when the page
        already has that day (a year it knows stays)."""
        if not google:
            return 0
        from machine.people import person_birthday
        saved, now = 0, timeutil.clock().isoformat()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for node, value in birthdays.google_people(db, birthdays.close_people(db), google, code).items():
                had = person_birthday.get(db, node, code)
                if had and (had['source'] == person_birthday.SOURCE or (f"--{had['month']:02d}-{had['day']:02d}" == value)):
                    continue
                saved += bool(person_birthday.offer(db, node, value, 'google_calendar', now))
        return saved

    def birthdays_wished(self, person, day):
        """Whether the owner wished them a happy birthday today already. The small model is asked only when the owner wrote to them
        one to one today; no answer: not known to be, so the to-do is made."""
        with self.store.connect() as db:
            texts = birthdays.sent_on(db, person['id'], day, local_tz(), self.store.owner_user_ids)
        if not texts:
            return False
        ask = getattr(self, 'wished_model', None)  # tests and the sandbox: (prompt) -> answer
        prompt = birthdays.wished_prompt(person['name'], texts)
        try:
            model = None if ask else small_model(self.config)
            if not ask and not model:
                return False
            answer = ask(prompt) if ask else model_service.run(self.config, prompt, model[0], model[1], timeout=WISHED_SECONDS, purpose='birthday_wished')
        except Exception as error:  # noqa: BLE001 - the to-do is made, as without the look
            LOG.info('birthday wish look failed error=%s', type(error).__name__)
            return False
        return draft_language_answer(answer) is True

    def birthdays_todo(self, person, day):
        """One person's to-do (its id, also when it was made earlier today), on the channel the owner usually writes to
        them on, prepared ahead; None without such a channel."""
        with self.store.connect() as db:
            channel = birthdays.usual_channel(db, person['id'], timeutil.clock(), self.store.owner_user_ids)
            account = channel and db.execute('SELECT account_id FROM events WHERE id=?', (channel[1],)).fetchone()
        if not account:
            return None
        name = person['name']
        try:
            saved = self.store.suggest(f"birthday:{person['id']}:{day.isoformat()}", i18n.t('Wish {} a happy birthday', name)[:90],
                                       i18n.t('It’s {}’s birthday today.', name), [channel[1]], 'now', work=self.is_work([account[0]]),
                                       ahead=True, owner_step=False,
                                       expires_at=day.isoformat(), expires_what=i18n.t('{}’s birthday', name)[:80])
        except ValueError as error:
            LOG.info('birthday to-do not saved error=%s', type(error).__name__)
            return None
        return saved['id']
