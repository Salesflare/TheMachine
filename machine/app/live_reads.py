"""What a to-do's run reads live from the owner's calendars and mail (the engine's service_lookup), with the connections' own sign-ins:
- calendar_look: a stretch of days, also beyond what is collected. Calendars of the to-do's own area whole; of another only when the owner is busy.
- signin_code: the code a site just mailed, for the browser sign-in that run is in the middle of. No action, so nothing outside the app can
  ask for it: only the engine's runner calls it, with the site its browser is on. Nothing of it is stored or logged.
Finding other mail is assistant_signals' events with mailbox:true (machine/app/mail.py). Only reading."""
import datetime as dt
import json
import re
from urllib.parse import urlsplit

import journal_scrub
import timeutil
from machine import mail_quotes
from machine.meetings import calendar_busy
from machine.site_names import own_site, registrable
from machine.sources import exclusions, live_lookup, other_calendars
from machine.sources.calendar import Calendar, calendar_event, calendar_owned, calendar_owner_name, shown_times
from machine.sources.gmail import Gmail, message_event
from machine.sources.reading import CALENDAR_SERVICES, MAIL_SERVICES, SourceError

DAYS, MOST, PAGES = 62, 80, 5  # of one calendar question: its days, the events of its answer, the pages read of one calendar
FRESH, MAILS = 15 * 60, 25  # seconds a code's mail may be old; the newest mails looked at in one mailbox


class LiveReadsApp:
    ACTIONS = {'calendar_look': 'calendar_look'}

    def calendar_look(self, name, args, owner_dashboard=False):
        if args.get('look') == 'calendars' or args.get('id'):
            return self.calendar_elsewhere(args)
        first, last = _days(args.get('from'), args.get('to'))
        words = ' '.join(str(args.get('query') or '').split()).casefold()[:200]
        _, _, _, area = self.doc_run(args)
        zone = timeutil.local_tz()
        start, end = (dt.datetime.combine(day, dt.time(), zone) for day in (first, last + dt.timedelta(days=1)))
        found, failed, more, there = [], [], False, live_lookup.readable(self.config, CALENDAR_SERVICES)
        if not there:
            raise live_lookup.Refused('There is no calendar connected here.')
        for account in there:
            ours = self.doc_reaches(account, area)
            try:
                events, cut = _events(self.config, account, start, end)
            except (SourceError, KeyError, OSError, ValueError):
                failed.append(account['id'])
                continue
            more = more or cut
            for event in events:
                about = event['metadata']
                if not ours and not calendar_owned(about):
                    continue  # someone else's calendar says nothing of when the owner is busy
                if ours and (not words or words in f"{event['title']} {event['body']}".casefold()):
                    found.append((event['occurred_at'], {'title': event['title'], **shown_times(event['occurred_at'], about), 'text': event['body'][:500], 'calendar': account['id'],
                                                         **({'whose': calendar_owner_name(about)} if about.get('access') == 'shared_read_only' else {}),
                                                         **({} if calendar_busy.blocks(about) else {'shows_as': 'free'})}))
                elif not ours and not words and calendar_busy.blocks(about):
                    found.append((event['occurred_at'], {'title': 'Busy', **shown_times(event['occurred_at'], about), 'calendar': 'one outside this to-do’s area'}))
        if failed and len(failed) == len(there):
            raise live_lookup.Refused('The calendars gave no answer just now. Carry on with the calendar messages that are collected.')
        found.sort(key=lambda pair: pair[0])
        return {'found': [event for _, event in found[:MOST]], **({'more': 'Not all of it: ask for fewer days.'} if more or len(found) > MOST else {}),
                **({'not_read': failed} if failed else {})}

    def calendar_elsewhere(self, args):
        """The calendars on the owner's Google that are not connected here, or the days of one of them with its events' own ids."""
        _, _, _, area = self.doc_run(args)
        try:
            there = other_calendars.others(self.config, area)
            if args.get('look') == 'calendars':
                return {'not_connected': [{'id': c['id'], 'name': c['name'], 'can_change': c['role'] in ('writer', 'owner')} for _, c in there][:MOST]}
            first, last = _days(args.get('from'), args.get('to'))
            hit = other_calendars.pick(there, args['id'])
            if len(hit) != 1:
                raise live_lookup.Refused('There is no such calendar that isn’t connected here. Look calendars lists them; a connected one is in look days, without id.')
            account, zone = {**hit[0][0], 'calendar_id': hit[0][1]['id']}, timeutil.local_tz()
            found, more = _events(self.config, account, dt.datetime.combine(first, dt.time(), zone), dt.datetime.combine(last + dt.timedelta(days=1), dt.time(), zone))
        except (SourceError, KeyError, OSError):
            raise live_lookup.Refused('That calendar gave no answer just now. Carry on with what you have.') from None
        words = ' '.join(str(args.get('query') or '').split()).casefold()[:200]
        shown = [{'event': e['source_id'], 'title': e['title'], **shown_times(e['occurred_at'], e['metadata']), 'text': e['body'][:500]}
                 for e in sorted(found, key=lambda e: e['occurred_at']) if words in f"{e['title']} {e['body']}".casefold()]
        return {'found': shown[:MOST], **({'more': 'Not all of it: ask for fewer days.'} if more or len(shown) > MOST else {})}

    def confirmed_step(self, job):
        """Whether this run carries out a last step in Drive or a Google calendar that the owner pressed themselves (kind finish, its url
        there): the one run that may make such a change itself. One done on the chat's word (do_now) is not that. No action either."""
        with self.store.connect() as db:
            row = db.execute("SELECT j.payload,j.source FROM preparations p JOIN action_jobs j ON j.id=p.action_id WHERE p.job_id=? AND j.status='local_preparation'", (str(job),)).fetchone()
        step = json.loads(row[0]) if row and row[1] in ('dashboard', 'telegram') else {}
        page = urlsplit(str(step.get('url') or ''))
        return step.get('kind') == 'finish' and (page.hostname in ('drive.google.com', 'docs.google.com', 'calendar.google.com')
                                                 or page.hostname in ('www.google.com', 'google.com') and page.path.startswith('/calendar'))

    def signin_code(self, job, host):
        """The newest code that came by mail for this site, in the to-do's own area: {'code', 'site', 'from', 'arrived'}. The runner keeps
        the code from the model (machine/engine/tools/lookups.py)."""
        host = str(host or '').lower().rstrip('.')
        site = registrable(host)
        if not own_site(host):
            raise live_lookup.Refused('A code is only looked up for the site your browser is signing in to, and this page is not one.')
        _, _, _, area = self.doc_run({'job_id': job})
        boxes = [a for a in live_lookup.readable(self.config, MAIL_SERVICES) if self.doc_reaches(a, area)]
        if not boxes:
            raise live_lookup.Refused('No mailbox in this to-do’s area can be read. If the code is needed, it is for the owner.')
        since, best, failed = timeutil.clock() - dt.timedelta(seconds=FRESH), None, 0
        for account in boxes:
            try:
                for event in _new_mail(self.config, account, since):
                    at = dt.datetime.fromisoformat(event['occurred_at'])
                    codes = _for(site, event) and codes_in(_own_words(event))
                    if codes and at >= since and (best is None or at > best[0]):
                        best = at, codes, event
            except (SourceError, KeyError, OSError, ValueError):
                failed += 1
        if best is None:
            raise live_lookup.Refused('The mailbox gave no answer just now. Ask again in a moment.' if failed == len(boxes) else
                                      f'No mail with a code for {site} came in the last {FRESH // 60} minutes. It can take a minute: wait in the browser, then ask again.')
        at, codes, event = best
        return {'code': codes[0], 'site': site, 'from': event['metadata'].get('from'), 'arrived': f'{at.astimezone(timeutil.local_tz()):%H:%M}'}


_PASSED_ON = re.compile(r'(?:re|aw|antw|sv|vs|fwd?|wg|tr|doorst|rv|enc|i)\s?:', re.I)


def _days(first, last):
    try:
        first = dt.date.fromisoformat(str(first or ''))
        last = dt.date.fromisoformat(str(last)) if last else first
    except ValueError:
        raise live_lookup.Refused('Give from and to as dates, like 2027-01-31.') from None
    if not 0 <= (last - first).days < DAYS:
        raise live_lookup.Refused(f'Give at most {DAYS} days, from first.')
    return first, last


def _events(config, account, start, end):
    source, found, token = Calendar(config, account), [], None
    zone = source.profile().get('timeZone') or str(timeutil.local_tz())  # and that the sign-in is still of this address
    for _ in range(PAGES):
        page = source.get('events.list', {'singleEvents': True, 'maxResults': 100, 'timeMin': start.isoformat(), 'timeMax': end.isoformat(), **({'pageToken': token} if token else {})})
        for raw in page.get('items') or []:
            if not isinstance(raw, dict) or raw.get('status') == 'cancelled' or not raw.get('start') or not raw.get('end'):
                continue
            event = calendar_event(account, raw, zone)
            me = next((a for a in event['metadata']['attendees'] if a.get('self')), {})
            if me.get('responseStatus') != 'declined' and not exclusions.excluded_by_rules(account.get('exclude'), event) \
                    and not exclusions.calendar_title_excluded(account, event['title']):
                found.append(event)
        token = page.get('nextPageToken')
        if not token:
            break
    return found, bool(token)


def _new_mail(config, account, since):
    source = Gmail(config, account)
    source.profile()  # the sign-in is still of this address
    for ref in (source.get('messages', {'q': f'after:{int(since.timestamp())}', 'maxResults': MAILS}).get('messages') or [])[:MAILS]:
        event = message_event(account, source.get('messages/' + ref['id'], {'format': 'full'}), config)
        if event and not exclusions.excluded_by_rules(account.get('exclude'), event):
            yield event


def _for(site, event):
    """Whether this mail is the site's own: sent from its domain, or naming it. A page can't get another site's code this way."""
    sender = re.search(r'@([\w.-]+)', str(event['metadata'].get('from') or '').rpartition('<')[2] or str(event['metadata'].get('from') or ''))
    return bool(sender and registrable(sender[1]) == site) or bool(re.search(r'(?<![\w-])' + re.escape(site) + r'(?![\w-]|\.\w)', _own_words(event), re.I))


def _own_words(event):
    """The mail without what it quotes or passes on: an old code in there is no answer to this sign-in."""
    if _PASSED_ON.match(event['title'].strip()):
        return ''
    lines = str(event['body'] or '').replace('\r', '').split('\n')
    return '\n'.join([event['title'], *(line for line, old in zip(lines, mail_quotes.quoted(lines, event['title'])) if not old)])


def codes_in(text):
    """The one-time codes a mail says, at most three: those the journal's scrubber knows, and one alone on its line in a mail about signing in."""
    text = text[:20_000]
    found = journal_scrub.codes(text)
    if not found and journal_scrub.about_signing_in(text):
        found = [line.strip() for line in text.split('\n') if journal_scrub.is_code(line.strip())]
    return list(dict.fromkeys(found))[:3]
