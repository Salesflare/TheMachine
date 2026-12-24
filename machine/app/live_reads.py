"""What a to-do's run reads live from the owner's calendars and mail (the engine's service_lookup), with the connections' own sign-ins:
- calendar_look: a stretch of days, also beyond what is collected. Calendars of the to-do's own area whole; of another only when the owner is busy.
- signin_code: the code a site just mailed, for the browser sign-in that run is in the middle of. No action, so nothing outside the app can
  ask for it: only the engine's runner calls it, with the site its browser is on. Nothing of it is stored or logged.
Finding other mail is assistant_signals' events with mailbox:true (machine/app/mail.py). Only reading."""
import datetime as dt
import re

import journal_scrub
import timeutil
from machine.site_names import registrable
from machine.sources import exclusions, live_lookup
from machine.sources.calendar import Calendar, calendar_event, shown_times
from machine.sources.gmail import Gmail, message_event
from machine.sources.reading import CALENDAR_SERVICES, MAIL_SERVICES, SourceError

DAYS, MOST, PAGES = 62, 80, 5  # of one calendar question: its days, the events of its answer, the pages read of one calendar
FRESH, MAILS = 15 * 60, 10  # seconds a code's mail may be old; the newest mails looked at in one mailbox
# where anyone puts up a page of their own: a page there is not the company whose name is in the address
ANYONES = ('sites.google.com', 'docs.google.com', 'script.google.com', 'forms.gle', 'storage.googleapis.com', 'github.io', 'gitlab.io', 'vercel.app', 'netlify.app',
           'pages.dev', 'workers.dev', 'web.app', 'firebaseapp.com', 'herokuapp.com', 'blogspot.com', 'wixsite.com', 'weebly.com', 'notion.site', 'sharepoint.com',
           'forms.office.com', 'cloudfront.net', 'amazonaws.com', 'azurewebsites.net', 'windows.net')


class LiveReadsApp:
    ACTIONS = {'calendar_look': 'calendar_look'}

    def calendar_look(self, name, args, owner_dashboard=False):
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
                if ours and (not words or words in f"{event['title']} {event['body']}".casefold()):
                    found.append((event['occurred_at'], {'title': event['title'], **shown_times(event['occurred_at'], about), 'text': event['body'][:500], 'calendar': account['id'],
                                                         **({'shows_as': 'free'} if about.get('transparency') == 'transparent' else {})}))
                elif not ours and not words and about.get('transparency') != 'transparent' and not about.get('event_type'):
                    found.append((event['occurred_at'], {'title': 'Busy', **shown_times(event['occurred_at'], about), 'calendar': 'one outside this to-do’s area'}))
        if failed and len(failed) == len(there):
            raise live_lookup.Refused('The calendars gave no answer just now. Carry on with the calendar messages that are collected.')
        found.sort(key=lambda pair: pair[0])
        return {'found': [event for _, event in found[:MOST]], **({'more': 'Not all of it: ask for fewer days.'} if more or len(found) > MOST else {}),
                **({'not_read': failed} if failed else {})}

    def signin_code(self, job, host):
        """The newest code that came by mail for this site, in the to-do's own area: {'code', 'from', 'arrived'}."""
        host = str(host or '').lower().rstrip('.')
        site = registrable(host)
        if '.' not in site or re.fullmatch(r'[\d.]+', host) or any(host == a or host.endswith('.' + a) for a in ANYONES):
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
                    codes = _for(site, event) and codes_in(f"{event['title']}\n{event['body']}")
                    if codes and at >= since and (best is None or at > best[0]):
                        best = at, codes, event
            except (SourceError, KeyError, OSError, ValueError):
                failed += 1
        if best is None:
            raise live_lookup.Refused('The mailbox gave no answer just now. Ask again in a moment.' if failed == len(boxes) else
                                      f'No mail with a code for {site} came in the last {FRESH // 60} minutes. It can take a minute: wait in the browser, then ask again.')
        at, codes, event = best
        return {'codes': codes, 'from': event['metadata'].get('from'), 'arrived': f'{at.astimezone(timeutil.local_tz()):%H:%M}'}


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
    return bool(sender and registrable(sender[1]) == site) or bool(re.search(r'(?<![\w-])' + re.escape(site) + r'(?![\w-]|\.\w)', f"{event['title']}\n{event['body']}", re.I))


def codes_in(text):
    """The one-time codes a mail says, at most three: those the journal's scrubber knows, and one alone on its line in a mail about signing in."""
    text = text[:20_000]
    found = journal_scrub.codes(text)
    if not found and journal_scrub.about_signing_in(text):
        found = [line.strip() for line in text.split('\n') if journal_scrub.is_code(line.strip())]
    return list(dict.fromkeys(found))[:3]
