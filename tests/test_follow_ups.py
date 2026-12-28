"""Automated follow-ups on boards and projects (machine/people/follow_ups.py): the schedule (shortest and longest wait, at least and at
most, per stage), stop conditions, channel choice and switching, asking vs sending without asking, Careful, usage
priority, one grouped to-do per board, ending a round without a reply, and never sending twice. No live sends: the
outbox is only queued here."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

from machine.people import follow_ups
from machine.graph import core as graph
from machine.models import budget as model_budget
import test_ux as ux
import timeutil
from seams import patch_everywhere  # noqa: E402
import machine.actions as machine_actions
import machine.main as machine_main
import machine.sources.gmail as machine_sources_gmail
import models
import next_actions
from machine.sources import reading as sources

GMAIL = {'id': 'work', 'email': 'owner@example.com', 'service': 'gmail', 'transport': 'gog', 'boundary': 'work:Example'}
LINKEDIN = {'id': 'li', 'service': 'linkedin', 'transport': 'browser', 'boundary': 'work:Example'}
NOW = '2026-10-19T09:00:00+00:00'  # a Monday, 11:00 in Brussels


def msg(source_id, at, mine=False, who='sam@client.example', thread='t1', title='Pilot'):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': title,
            'body': 'About the pilot.', 'deleted': False,
            'metadata': {'from': 'owner@example.com' if mine else who, 'to': who if mine else 'owner@example.com',
                         'thread_id': thread, 'labels': ['SENT'] if mine else ['INBOX'], 'message-id': f'<{source_id}@mail.example>'}}


def m(i, day, mine=True, channel='email'):
    return {'id': i, 'at': f'2026-10-{day:02d}T09:00:00+00:00', 'mine': mine, 'channel': channel}


class Schedule(unittest.TestCase):
    """The pure parts: no database."""

    def rule(self, **kw):
        return {**follow_ups.defaults(), 'on': True, **kw}

    def test_defaults(self):
        d = follow_ups.defaults()
        self.assertEqual((d['days'], d['max_days'], d['min'], d['max'], d['auto'], d['switch'], d['channels'], d['stall']),
                         (3, 7, 1, 3, False, False, None, None))

    def test_waits_the_shortest_wait_and_counts_follow_ups(self):
        msgs = [m(1, 10, mine=False), m(2, 12)]
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-14T09:00:00+00:00')['state'], 'waiting')
        due = follow_ups.schedule(msgs, self.rule(), '2026-10-15T10:00:00+00:00')
        self.assertEqual((due['state'], due['n'], due['after'], due['judge'], due['late']), ('due', 1, 2, False, False))
        self.assertTrue(follow_ups.schedule(msgs, self.rule(), '2026-10-19T09:00:00+00:00')['late'])  # its longest wait (7 days)
        # They wrote last: nothing waits on them
        self.assertEqual(follow_ups.schedule(msgs + [m(3, 13, mine=False)], self.rule(), NOW)['state'], 'replied')

    def test_past_the_minimum_it_judges_and_never_goes_past_the_maximum(self):
        rule = self.rule(min=1, max=3)
        two = [m(1, 1, mine=False), m(2, 2), m(3, 6)]  # one follow-up out
        self.assertTrue(follow_ups.schedule(two, rule, '2026-10-10T09:00:00+00:00')['judge'])  # the second one is judged
        self.assertFalse(follow_ups.schedule(two, self.rule(min=2, max=3), '2026-10-10T09:00:00+00:00')['judge'])  # still within the minimum
        full = [m(1, 1, mine=False), m(2, 2), m(3, 6), m(4, 10), m(5, 14)]  # three follow-ups out
        self.assertEqual(follow_ups.schedule(full, rule, '2026-10-15T09:00:00+00:00')['state'], 'last')  # waits for a reply to the last
        self.assertEqual(follow_ups.schedule(full, rule, '2026-10-17T10:00:00+00:00')['state'], 'ended')

    def test_per_stage_wait_and_old_threads_left_alone(self):
        msgs = [m(1, 10, mine=False), m(2, 12)]
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-15T10:00:00+00:00', days=5)['state'], 'waiting')
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-17T10:00:00+00:00', days=5)['state'], 'due')
        self.assertEqual(follow_ups.schedule([m(1, 1, mine=False), m(2, 2)], self.rule(), '2026-10-29T09:00:00+00:00')['state'], 'stale')

    def test_a_pause_stops_the_clock_and_it_goes_on_where_it_was(self):
        s = follow_ups.defaults()
        msgs = [m(1, 10, mine=False), m(2, 17)]  # the owner wrote on the 17th: due on the 20th
        p = lambda a, b: (follow_ups.parse(f'2026-10-{a:02d}T09:00:00+00:00'), follow_ups.parse(f'2026-10-{b:02d}T09:00:00+00:00'))
        # Paused on the 18th, resumed on the 28th: one day had gone, two are left, so it's due on the 30th
        found = follow_ups.schedule(msgs, s, '2026-10-29T09:00:00+00:00', paused=[p(18, 28)])
        self.assertEqual((found['state'], found['next_at'][:10]), ('waiting', '2026-10-30'))
        # Still paused (the pause ends now): the time left stays two days
        found = follow_ups.schedule(msgs, s, '2026-10-25T09:00:00+00:00', paused=[p(18, 25)])
        self.assertEqual(found['next_at'][:10], '2026-10-27')
        # A pause after it was due doesn't make it due later, and a long pause doesn't make it stale
        msgs = [m(1, 1, mine=False), m(2, 2)]
        self.assertEqual(follow_ups.schedule(msgs, s, '2026-10-30T09:00:00+00:00')['state'], 'stale')
        self.assertEqual(follow_ups.schedule(msgs, s, '2026-10-30T09:00:00+00:00', paused=[p(6, 30)])['state'], 'due')
        # No round ends while paused: the last one's wait stops too
        s = {**s, 'max': 1}
        msgs = [m(1, 10, mine=False), m(2, 13), m(3, 17)]
        self.assertEqual(follow_ups.schedule(msgs, s, '2026-10-22T09:00:00+00:00')['state'], 'ended')
        found = follow_ups.schedule(msgs, s, '2026-10-22T09:00:00+00:00', paused=[p(18, 22)])
        self.assertEqual((found['state'], found['end_at'][:10]), ('last', '2026-10-24'))

    def test_only_on_workdays_moves_what_comes_due_on_a_day_off_to_the_next_work_morning(self):
        week = follow_ups.work_week(None, '08:00', ZoneInfo('Europe/Brussels'))  # none set: Monday to Friday
        self.assertEqual(week['days'], [1, 2, 3, 4, 5])
        msgs = [m(1, 15, mine=False), m(2, 21)]  # the owner wrote on Wednesday the 21st: 3 days is Saturday the 24th
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-24T10:00:00+00:00')['state'], 'due')  # off: any day
        sat = follow_ups.schedule(msgs, self.rule(), '2026-10-24T10:00:00+00:00', work=week)
        # Monday 08:00 in Brussels (winter time from the 25th): waits still count calendar days, it only moves
        self.assertEqual((sat['state'], sat['next_at']), ('waiting', '2026-10-26T07:00:00+00:00'))
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-26T06:59:00+00:00', work=week)['state'], 'waiting')
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-26T07:00:00+00:00', work=week)['state'], 'due')
        # Due on Friday but not drafted yet: Saturday and Sunday wait, Monday morning it comes
        friday = [m(1, 15, mine=False), m(2, 20)]
        self.assertEqual(follow_ups.schedule(friday, self.rule(), '2026-10-23T09:00:00+00:00', work=week)['state'], 'due')
        sun = follow_ups.schedule(friday, self.rule(), '2026-10-25T12:00:00+00:00', work=week)
        self.assertEqual((sun['state'], sun['next_at']), ('waiting', '2026-10-26T07:00:00+00:00'))
        self.assertEqual(follow_ups.schedule(friday, self.rule(), '2026-10-26T01:00:00+00:00', work=week)['state'], 'waiting')  # not at night
        # The longest wait (the latest it goes out) moves to the next work day too
        sunday_latest = [m(1, 10, mine=False), m(2, 18)]  # 7 days: Sunday the 25th
        self.assertTrue(follow_ups.schedule(sunday_latest, self.rule(), '2026-10-25T12:00:00+00:00')['late'])  # off: on Sunday
        mon = follow_ups.schedule(sunday_latest, self.rule(), '2026-10-26T07:00:00+00:00', work=week)
        self.assertEqual((mon['state'], mon['late'], mon['latest_at']), ('due', True, '2026-10-26T07:00:00+00:00'))

    def test_only_on_workdays_skips_january_1_and_the_public_holidays_they_follow(self):
        week = follow_ups.work_week(None, '08:00', ZoneInfo('Europe/Brussels'))
        self.assertEqual(follow_ups.next_workday('2027-01-01T10:00:00+00:00', week).isoformat(), '2027-01-04T07:00:00+00:00')  # a Friday: Monday
        self.assertFalse(follow_ups.is_workday('2027-01-01T10:00:00+00:00', week))
        self.assertTrue(follow_ups.is_workday('2027-01-01T10:00:00+00:00', {**week, 'zone': ZoneInfo('Pacific/Pago_Pago')}))  # still December 31 there
        week = follow_ups.work_week(None, '08:00', ZoneInfo('Europe/Brussels'), off={'2026-12-25', '2026-12-28'})
        self.assertEqual(follow_ups.next_workday('2026-12-25T10:00:00+00:00', week).isoformat(), '2026-12-29T07:00:00+00:00')

    def test_a_holidays_calendar_says_which_days_are_public_holidays(self):
        end = '#holiday@group.v.calendar.google.com'
        self.assertEqual(follow_ups.holidays_calendar('nl.be' + end), ('en.be' + end, False))
        self.assertEqual(follow_ups.holidays_calendar('en-gb.uk' + end), ('en.uk' + end, False))
        self.assertEqual(follow_ups.holidays_calendar('nl.be.official' + end), ('nl.be.official' + end, True))
        for other in ('sam@client.example', 'c_1234@group.calendar.google.com', None):
            self.assertIsNone(follow_ups.holidays_calendar(other))
        event = lambda day, end, words, **more: {'start': {'date': day}, 'end': {'date': end}, 'description': words, **more}
        items = [event('2026-12-25', '2026-12-26', 'Public holiday'), event('2027-02-14', '2027-02-15', 'Observance\nTo hide observances, go to Settings'),
                 event('2027-02-16', '2027-02-18', 'Public holiday'), event('2027-03-01', '2027-03-02', 'Public holiday', status='cancelled')]
        self.assertEqual(follow_ups.holidays_in(items), {'2026-12-25', '2027-02-16', '2027-02-17'})
        self.assertIn('2027-02-14', follow_ups.holidays_in(items, official=True))

    def test_only_on_workdays_follows_the_owners_own_work_days(self):
        week = follow_ups.work_week([7, 1, 2, 3, 4], '09:30', ZoneInfo('Europe/Brussels'))  # Sunday to Thursday
        msgs = [m(1, 15, mine=False), m(2, 20)]  # Tuesday the 20th: 3 days is Friday the 23rd, a day off
        fri = follow_ups.schedule(msgs, self.rule(), '2026-10-23T10:00:00+00:00', work=week)
        self.assertEqual((fri['state'], fri['next_at']), ('waiting', '2026-10-25T08:30:00+00:00'))  # Sunday 09:30 in Brussels
        self.assertEqual(follow_ups.schedule(msgs, self.rule(), '2026-10-25T08:30:00+00:00', work=week)['state'], 'due')
        self.assertTrue(follow_ups.is_workday('2026-10-25T12:00:00+00:00', week))
        self.assertFalse(follow_ups.is_workday('2026-10-23T12:00:00+00:00', week))

    def test_only_on_workdays_is_on_for_work_and_off_for_personal_unless_chosen(self):
        self.assertIsNone(follow_ups.defaults()['workdays'])
        self.assertTrue(follow_ups.workdays_on(follow_ups.defaults(), 'work'))
        self.assertFalse(follow_ups.workdays_on(follow_ups.defaults(), 'personal'))
        self.assertTrue(follow_ups.workdays_on({'workdays': True}, 'personal'))
        self.assertFalse(follow_ups.workdays_on({'workdays': False}, 'work'))
        self.assertIsNone(follow_ups.clean({'on': True, 'workdays': 'yes'})['workdays'])
        self.assertFalse(follow_ups.clean({'on': True, 'workdays': False})['workdays'])

    def test_clean_checks_both_pairs(self):
        self.assertEqual(follow_ups.clean({'on': True, 'min': 2, 'max': 4, 'days': 2, 'max_days': 5})['max'], 4)
        with self.assertRaises(ValueError):
            follow_ups.clean({'on': True, 'min': 3, 'max': 2})
        with self.assertRaises(ValueError):
            follow_ups.clean({'on': True, 'days': 5, 'max_days': 3})
        with self.assertRaises(ValueError):
            follow_ups.clean({'on': True, 'max': 9})
        with self.assertRaises(ValueError):
            follow_ups.clean({'on': True, 'channels': []})
        stages = follow_ups.clean({'stages': {'testing': {'on': False}, 'Gone': True, 'Live': {'days': 6}}}, ['Invited', 'Testing', 'Live'])['stages']
        self.assertEqual(stages, {'Testing': {'on': False}, 'Live': {'on': True, 'days': 6}})

    def test_channel_stays_or_switches_to_the_next_allowed(self):
        rule = self.rule()
        self.assertEqual(follow_ups.pick_channel('email', ['email'], rule, {'email', 'linkedin'}, {'email', 'linkedin'}), 'email')
        # Switch: after an unanswered follow-up, the next allowed channel where the conversation already is
        switch = self.rule(switch=True)
        self.assertEqual(follow_ups.pick_channel('email', ['email'], switch, {'email', 'linkedin'}, {'email', 'linkedin'}), 'email')
        self.assertEqual(follow_ups.pick_channel('email', ['email', 'email'], switch, {'email', 'linkedin'}, {'email', 'linkedin'}), 'linkedin')
        self.assertEqual(follow_ups.pick_channel('linkedin', ['email', 'linkedin'], switch, {'email', 'linkedin'}, {'email', 'linkedin'}), 'email')
        self.assertEqual(follow_ups.pick_channel('email', ['email', 'email'], switch, {'email', 'linkedin'}, {'email'}), 'email')  # not there on LinkedIn
        # Only allowed, connected ones that can send
        self.assertIsNone(follow_ups.pick_channel('email', ['email'], self.rule(channels=['linkedin']), {'email'}, {'email'}))
        self.assertEqual(follow_ups.pick_channel('whatsapp', ['whatsapp'], rule, {'email'}, {'whatsapp', 'email'}), 'email')

    def test_sending_without_asking_needs_everything_plain(self):
        draft = {'kind': 'email', 'to': ['sam@client.example'], 'body': 'Hi'}
        auto = self.rule(auto=True)
        known = {'sam@client.example', 'owner@example.com', 'pat@client.example'}
        ok = lambda d, *rest: follow_ups.may_send_alone(*(rest or (auto, False)), d, 'email', False, False, known)
        self.assertTrue(ok(draft))
        self.assertFalse(ok(draft, self.rule(), False))  # Ask me before sending
        self.assertFalse(ok(draft, auto, True))  # Careful
        self.assertFalse(ok({**draft, 'to_options': ['x@y.z']}))
        self.assertFalse(follow_ups.may_send_alone(auto, False, {**draft, 'kind': 'linkedin'}, 'email', False, False, known))
        self.assertFalse(follow_ups.may_send_alone(auto, False, draft, 'email', True, False, known))  # tried before
        self.assertFalse(follow_ups.may_send_alone(auto, False, draft, 'email', False, True, known))  # a repeat
        # Only people already in the project's emails: never someone new, also not beside them
        self.assertTrue(ok({**draft, 'to': ['Sam <SAM@client.example>'], 'cc': ['pat@client.example']}))
        self.assertFalse(ok({**draft, 'to': ['someone@elsewhere.example']}))
        self.assertFalse(ok({**draft, 'cc': ['someone@elsewhere.example']}))
        self.assertFalse(ok({**draft, 'bcc': 'someone@elsewhere.example'}))
        self.assertFalse(ok({**draft, 'to': []}))
        self.assertFalse(follow_ups.may_send_alone(auto, False, draft, 'email', False, False))  # nobody known
        # Other channels are bound to their conversation when the draft is saved (next_actions.validate)
        self.assertTrue(follow_ups.may_send_alone(auto, False, {'kind': 'whatsapp', 'chat_id': 'c1', 'body': 'Hi'}, 'whatsapp', False, False))

    def test_repeats(self):
        self.assertTrue(follow_ups.repeats('Any news on the pilot?', ['any news on the pilot']))
        self.assertFalse(follow_ups.repeats('Here is the case study I mentioned.', ['Any news on the pilot?']))

    def test_a_skill_fits_by_name_or_by_the_owners_draft_rules(self):
        on = [{'name': 'Partner listings', 'slug': 'partner-listings', 'description': 'd', 'body': 'b'},
              {'name': 'monthly-payroll', 'slug': 'monthly-payroll', 'description': 'd', 'body': 'b'},
              {'name': 'Answers', 'slug': 'answers', 'description': 'd', 'body': 'b'}]
        names = lambda found: [k['name'] for k in found]
        self.assertEqual(names(follow_ups.fitting_skills(on, ['Partner listing', 'Partner listing: Acme'])), ['Partner listings'])  # plurals alike
        self.assertEqual(names(follow_ups.fitting_skills(on, ['', 'Partner listings exchange: Acme'])), ['Partner listings'])  # the project's name
        self.assertEqual(names(follow_ups.fitting_skills(on, ['Alpha testers', 'Acme pilot'])), [])
        self.assertEqual(names(follow_ups.fitting_skills(on, ['Partners', 'Acme'])), [])  # one word is too little to match on
        # Named in the owner's draft rules for the to-do, by its name or its slug
        self.assertEqual(names(follow_ups.fitting_skills(on, ['Alpha testers'], '- For pilots, use the partner-listings skill.')), ['Partner listings'])
        self.assertEqual(names(follow_ups.fitting_skills(on, ['Alpha testers'], '- Follow the Monthly payroll skill.')), ['monthly-payroll'])
        self.assertEqual(follow_ups.fitting_skills(on, ['Alpha testers'], '- Short answers please.'), [])  # a one-word name isn't a mention

    def test_a_fitting_skill_outranks_the_defaults_and_falls_back_to_its_file(self):
        fit = [{'name': 'Partner listings', 'why': 'its name matches this board or project', 'path': '/w/skills/the-machine/partner-listings/SKILL.md',
                'body': 'Open every email with what is in it for them.'}]
        note = follow_ups.skill_note(fit)
        self.assertIn('outranks the follow-up defaults above', note)
        self.assertIn('Open every email with what is in it for them.', note)
        self.assertIn('/w/skills/the-machine/partner-listings/SKILL.md', note)
        short = follow_ups.skill_note(fit, room=len(note) - 1)  # no room for the text: read the file before drafting
        self.assertNotIn('Open every email', short)
        self.assertIn('read /w/skills/the-machine/partner-listings/SKILL.md now, before drafting', short)
        self.assertIn('outranks the follow-up defaults above', short)
        self.assertEqual(follow_ups.skill_note([]), '')

    def test_follow_ups_pause_before_other_background_work(self):
        now_s = 1_000_000
        usage = lambda short, week=2: [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': short, 'reset': now_s + 3600},
                                                                            {'label': 'Week', 'used': week, 'reset': now_s + 6 * 86400}]}]
        self.assertIsNone(model_budget.follow_up_pause(usage(20), now_s))
        self.assertIsNone(model_budget.pause(usage(55), now_s))  # other background work goes on
        self.assertEqual(model_budget.follow_up_pause(usage(55), now_s)['threshold'], model_budget.FOLLOW_UP_PAUSE)
        self.assertIsNone(model_budget.follow_up_pause(usage(55), now_s, late=True))  # at its longest wait, like the rest
        self.assertIsNotNone(model_budget.follow_up_pause(usage(70), now_s, late=True))
        self.assertEqual(model_budget.follow_up_pause(usage(10, week=10), now_s)['window'], 'week')  # day 1: 14% allowed, 10 room
        self.assertIsNone(model_budget.follow_up_pause(None, now_s))  # no windows: never paused


OWN = {'emails': {'owner@example.com'}, 'names': {'owen owner'}}
GMAIL_CHAIN = """Hi Sam, any thoughts on the listing?

Owen

On Mon, 21 Sep 2026 08:24:10 -0500, Owen Owner <owner@example.com> wrote:
> Hi Sam, following up on the exchange.
>
> On Wed, 16 Sep 2026 04:31:33 -0500, Owen Owner <
> owner@example.com> wrote:
> > Hi Sam, would you be open to an exchange?
"""
OUTLOOK_CHAIN = """Hi Sam, one more try.

________________________________
From: Owen Owner <owner@example.com>
Sent: Monday, September 21, 2026 3:24 PM
To: Sam <sam@client.example>
Subject: RE: Exchange

Hi Sam, following up.

-----Original Message-----
From: Owen Owner
Sent: Wednesday, September 16, 2026 9:31 AM
To: Sam
Subject: Exchange

Hi Sam, would you be open to an exchange?
"""
REPLIED_BETWEEN = """Hi Sam, did you see my last note?

Le lun. 21 sept. 2026 à 08:24, Owen Owner <owner@example.com> a écrit :
> Thanks, here are the details.
>
> Le ven. 18 sept. 2026 à 10:00, Sam Client <sam@client.example> a écrit :
> > Sounds good, send me the details.
> >
> > Le mer. 16 sept. 2026 à 04:31, Owen Owner <owner@example.com> a écrit :
> > > Would you be open to an exchange?
"""


class EarlierSends(unittest.TestCase):
    """The owner's earlier unanswered sends that only show in the thread (sent before The Machine read the mailbox)."""

    def test_a_gmail_chain_counts_each_own_quoted_message(self):
        self.assertEqual(follow_ups.quoted_sends(GMAIL_CHAIN, OWN), ['2026-09-21T13:24:10+00:00', '2026-09-16T09:31:33+00:00'])

    def test_an_outlook_chain_counts_too_by_address_or_full_name(self):
        self.assertEqual(follow_ups.quoted_sends(OUTLOOK_CHAIN, OWN), ['2026-09-21T15:24:00+00:00', '2026-09-16T09:31:00+00:00'])
        self.assertEqual(follow_ups.quoted_sends(OUTLOOK_CHAIN, {'emails': {'owner@example.com'}, 'names': set()}),
                         ['2026-09-21T15:24:00+00:00'])  # the name alone isn't known: stops there

    def test_a_reply_in_between_starts_the_count_again(self):
        self.assertEqual(follow_ups.quoted_sends(REPLIED_BETWEEN, OWN), ['2026-09-21T08:24:00+00:00'])

    def test_no_quotes_no_earlier_sends(self):
        self.assertEqual(follow_ups.quoted_sends('Hi Sam, would you be open to an exchange?\n\nOwen', OWN), [])
        self.assertEqual(follow_ups.quoted_sends('', OWN), [])

    def test_a_forwarded_message_is_not_this_conversation(self):
        body = 'FYI\n\n---------- Forwarded message ---------\nFrom: Owen Owner <owner@example.com>\nDate: Mon, Sep 21, 2026 at 3:24 PM\n'
        self.assertEqual(follow_ups.quoted_sends(body, OWN), [])

    def test_the_real_thread_is_read_the_same_way(self):
        def item(i, ms, sender, labels=('INBOX',)):
            return {'id': i, 'internalDate': str(ms), 'labelIds': list(labels), 'payload': {'headers': [{'name': 'From', 'value': sender}]}}
        thread = {'messages': [item('a', 1000, 'Sam <sam@client.example>'), item('b', 2000, 'Owen <owner@example.com>', ['SENT']),
                               item('c', 3000, 'owner@example.com'), item('d', 3500, 'owner@example.com', ['DRAFT']),
                               item('e', 4000, 'Owen <owner@example.com>', ['SENT'])]}
        self.assertEqual(follow_ups.thread_sends(thread, 'e', {'owner@example.com'}),
                         ['1970-01-01T00:00:03+00:00', '1970-01-01T00:00:02+00:00'])
        self.assertIsNone(follow_ups.thread_sends(thread, 'zz', {'owner@example.com'}))

    def test_earlier_sends_count_in_the_schedule_and_can_reach_the_maximum(self):
        rule = {**follow_ups.defaults(), 'on': True, 'max': 3}
        msgs = [m(5, 13)]
        found = follow_ups.schedule(msgs, rule, '2026-10-17T10:00:00+00:00', prior=2, since='2026-09-16T09:31:33+00:00')
        self.assertEqual((found['state'], found['n'], found['round_at']), ('due', 3, '2026-09-16T09:31:33+00:00'))
        found = follow_ups.schedule(msgs, rule, '2026-10-17T10:00:00+00:00', prior=3, since='2026-09-10T09:00:00+00:00')
        self.assertEqual((found['state'], found['n']), ('ended', 4))  # three follow-ups already out: done for this round


class FollowUps(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for target, value in (('LOCAL_TZ', ZoneInfo('Europe/Brussels')),):
            p = patch.object(timeutil, target, value)
            p.start()
            self.addCleanup(p.stop)
        self.clock = patch_everywhere(timeutil, 'now', return_value=NOW)
        self.clock.start()
        self.addCleanup(lambda: self.clock.stop())
        unread = patch.object(machine_sources_gmail.Gmail, 'get', side_effect=sources.SourceError('offline'))  # no live reads: the quoted history
        unread.start()
        self.addCleanup(unread.stop)
        # The fresh read right before a send (App.follow_up_thread): a fake mailbox once a test goes online (the outbox
        # tests), else the offline Gmail above. Never a live read.
        self.mailbox = FakeMailbox(self)
        real = machine_main.App.follow_up_thread
        fresh = patch.object(machine_main.App, 'follow_up_thread', autospec=True,
                             side_effect=lambda app, account, thread_id: self.mailbox.read(account, thread_id) if self.mailbox.online else real(app, account, thread_id))
        fresh.start()
        self.addCleanup(fresh.stop)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [msg('in1', '2026-10-08T09:00:00+00:00'), msg('out1', '2026-10-13T09:00:00+00:00', mine=True),
                                            msg('in2', '2026-10-09T09:00:00+00:00', who='kim@other.example', thread='t2', title='Trial'),
                                            msg('out2', '2026-10-14T09:00:00+00:00', mine=True, who='kim@other.example', thread='t2', title='Trial')])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            self.ev = ids
            self.board = graph.save_board(db, {'name': 'Alpha testers', 'stages': [{'name': 'Invited'}, {'name': 'Testing'}, {'name': 'Live'}],
                                               'about': 'People trying the alpha.'}, '2026-10-01T09:00:00+00:00')['board_id']
            self.acme = graph.label(db, [ids['in1'], ids['out1']], 'Acme pilot', 'review', NOW)
            self.kim = graph.label(db, [ids['in2'], ids['out2']], 'Kim trial', 'review', NOW)
            for pid in (self.acme, self.kim):
                db.execute("UPDATE projects SET board_id=?,stage='Invited',stage_by='review',stage_at='2026-10-01T09:00:00+00:00' WHERE id=?", (self.board, pid))

    def at(self, stamp):
        self.clock.stop()
        self.clock = patch_everywhere(timeutil, 'now', return_value=stamp)
        self.clock.start()

    def app(self, **config):
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': [GMAIL], 'digest_at': '08:30', 'review_worker': {'enabled': True}, **config}
        app.model_usage = None
        app.usage_limit = None
        app.fleet = None
        app.teammate_addresses = lambda: []
        return app

    def turn_on(self, scope='board', ref=None, **settings):
        return self.app().action('follow_up_save', {'scope': scope, 'id': ref or self.board, 'settings': {'on': True, **settings}}, owner_dashboard=True)

    def cards(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT f.*,s.status,s.title,s.early,d.status delivery FROM follow_up_cards f JOIN suggestions s ON '
                                                's.id=f.suggestion_id JOIN deliveries d ON d.suggestion_id=s.id ORDER BY f.project_id')]

    def prepared(self, sid, body='Hi Sam, here is the case study I mentioned.', kind='email', **extra):
        draft = {'kind': kind, 'account_id': 'work', 'from': 'owner@example.com', 'to': ['sam@client.example'], 'subject': 'Re: Pilot',
                 'body': body, 'revision': 'r-' + sid[:6], **extra}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(draft), sid))
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (sid,))
        return draft

    def jobs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT suggestion_id,status,source FROM action_jobs')]

    # ------------------------------------------------------------------

    def test_off_by_default_and_nothing_drafted(self):
        self.assertEqual(self.app().follow_up_step(), {'drafted': 0})
        self.assertEqual(self.cards(), [])

    def test_a_board_drafts_one_grouped_to_do_per_project_prepared_ahead(self):
        panel = self.turn_on()
        self.assertEqual((panel['settings']['min'], panel['settings']['max'], panel['stalled']), (1, 3, True))
        self.assertEqual([s['name'] for s in panel['stages']], ['Invited', 'Testing', 'Live'])
        self.assertEqual([s['open'] for s in panel['stages']], [True, True, False])
        self.assertEqual(panel['channels'], ['email'])
        self.assertEqual(self.app().follow_up_step()['drafted'], 2)
        cards = self.cards()
        self.assertEqual([(c['project_id'], c['grouped'], c['n'], c['channel'], c['status'], c['early']) for c in cards],
                         [(self.acme, 1, 1, 'email', 'accepted', 1), (self.kim, 1, 1, 'email', 'accepted', 1)])
        self.assertEqual(sorted(c['delivery'] for c in cards), ['grouped', 'queued'])  # one heads-up for the batch
        self.assertEqual(cards[0]['title'], 'Follow up with Acme pilot')
        # The dashboard groups them under the board
        with self.store.connect() as db:
            view = follow_ups.cards_view(db, [c['suggestion_id'] for c in cards])
        self.assertEqual({v['group'] for v in view.values()}, {'board:' + str(self.board)})
        # Once per waiting point
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.assertEqual(len(self.cards()), 2)
        # Board and project show where they stand
        with self.store.connect() as db:
            boards = graph.boards(db, timeutil.now())
            self.app().follow_up_annotate(db, boards)
        self.assertTrue(boards[0]['follow_ups']['on'])
        self.assertEqual(boards[0]['follow_ups']['next_at'], None)  # both have a to-do out now
        self.assertEqual({p['follow_up']['state'] for p in boards[0]['projects']}, {'open'})

    def test_a_follow_up_due_where_a_to_do_waits_on_them_is_that_to_dos_nudge_not_a_second_to_do(self):
        # The owner's last message went out from a to-do that now waits on them in the same thread (Waiting on others).
        # Its follow-up comes due: that to-do comes back with the nudge, and no second follow-up to-do is made beside it.
        sid = self.store.suggest('acme-wait', 'Wait for the pilot answer', 'Sent the pilot plan.', [self.ev['in1'], self.ev['out1']])['id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?",
                       (json.dumps({'state': 'waiting', 'waiting_on': 'Sam to answer about the pilot', 'until': '2026-11-30T08:30:00+00:00'}), sid))
        self.turn_on()
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)  # the other project, on no waiting to-do, gets its follow-up
        self.assertEqual([c['project_id'] for c in self.cards()], [self.kim])
        with self.store.connect() as db:
            row = db.execute('SELECT status,outcome,chat_asks FROM suggestions WHERE id=?', (sid,)).fetchone()
            self.assertEqual((row['status'], json.loads(row['outcome'])['state']), ('pending', 'still_waiting'))
            self.assertIn('Write a short nudge', json.loads(row['chat_asks']))
            self.assertTrue(db.execute("SELECT 1 FROM deliveries WHERE suggestion_id=? AND status='queued'", (sid,)).fetchone())
            plan = {x['project']['id']: x for x in follow_ups.plan(db, timeutil.now(), {'email'})}
        self.assertEqual((plan[self.acme]['state'], plan[self.acme]['waits']), ('open', sid))
        # Later passes: still no second to-do while it is back as Still waiting on
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.assertEqual([c['project_id'] for c in self.cards()], [self.kim])

    def test_a_waiting_to_do_in_another_conversation_leaves_the_follow_up_as_it_was(self):
        sid = self.store.suggest('kim-wait', 'Wait for the trial answer', 'Asked about the trial.', [self.ev['in2'], self.ev['out2']])['id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?",
                       (json.dumps({'state': 'waiting', 'waiting_on': 'Kim', 'until': '2026-11-30T08:30:00+00:00'}), sid))
        self.turn_on()
        self.app().follow_up_step()
        self.assertEqual([c['project_id'] for c in self.cards()], [self.acme])  # Acme's thread has no waiting to-do
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0], 'pending')  # Kim's came back instead

    def test_on_included_ai_follow_ups_keep_to_the_months_room_for_drafts(self):
        # Included AI paces drafts by what is left of its month (App.included_per_day): follow-ups run on the same drafts
        # model, so they start only within that room, counted with the drafts ahead started in 24 hours, also with
        # drafts ahead off
        self.turn_on()
        app = self.app(prepare_ahead=False)
        app.included_per_day = lambda: 0
        with patch.object(models, 'included', return_value=True):
            self.assertEqual(app.follow_up_step(), {'drafted': 0, 'waiting': 2})  # no room this month: none drafted
            app.included_per_day = lambda: 1
            self.assertEqual(app.follow_up_step()['drafted'], 1)
            self.assertEqual(app.follow_up_step()['drafted'], 0)  # the one started today took the room
            self.assertFalse(self.store.ahead_room(1, urgent=True, why='included_budget'))  # nor a draft ahead after it
        self.assertTrue(self.store.ahead_room(1, urgent=True))  # an own model: follow-ups count apart
        self.assertEqual(len(self.cards()), 1)
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)  # an own model: follow-ups' own pacing only

    def test_a_project_overrides_its_board(self):
        self.turn_on()
        self.turn_on('project', self.kim, on=False)
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)
        self.assertEqual([c['project_id'] for c in self.cards()], [self.acme])
        # A project on its own (board off): a normal to-do, not grouped
        self.turn_on(on=False)
        self.turn_on('project', self.kim)
        self.app().follow_up_step()
        kim = [c for c in self.cards() if c['project_id'] == self.kim][0]
        self.assertEqual((kim['grouped'], kim['delivery']), (0, 'queued'))
        # Back to the board's setting
        self.app().action('follow_up_save', {'scope': 'project', 'id': 'project:%d' % self.kim, 'settings': {'inherit': True}}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertIsNone(follow_ups.rule(db, 'project', self.kim))

    def test_waits_for_the_days_and_a_stage_can_be_off_or_wait_longer(self):
        self.turn_on(stages={'Invited': {'on': True, 'days': 10}})
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)  # 6 and 5 days since: not yet
        self.turn_on(stages={'Invited': {'on': False}})
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        with self.store.connect() as db:
            db.execute("UPDATE projects SET stage='Live' WHERE id=?", (self.acme,))
        self.turn_on()
        self.app().follow_up_step()
        self.assertEqual([c['project_id'] for c in self.cards()], [self.kim])  # the last stage is off by default

    def test_stops_when_they_reply_won_lost_archived_or_a_teammate_owns_it(self):
        self.turn_on()
        self.app().follow_up_step()
        acme, kim = self.cards()
        # Sam replies: Acme's follow-up closes by itself, with why
        self.store.commit_page('work', {}, [msg('in3', '2026-10-19T08:30:00+00:00')])
        with self.store.connect() as db:
            graph.label(db, [db.execute("SELECT id FROM events WHERE source_id='in3'").fetchone()[0]], 'Acme pilot', 'review', NOW)
        self.app().follow_up_step()
        with self.store.connect() as db:
            why = db.execute("SELECT feedback,source FROM decisions WHERE suggestion_id=? AND choice='reject'", (acme['suggestion_id'],)).fetchone()
            graph.set_outcome(db, 'project:%d' % self.kim, 'won', 'Signed', NOW)
        self.assertEqual(tuple(why), ('They replied, so this follow-up isn’t needed.', 'assistant'))
        self.assertFalse(why['feedback'].startswith('You'))
        self.app().follow_up_step()
        states = {c['project_id']: (c['state'], c['status'], c['why']) for c in self.cards()}
        self.assertEqual(states, {self.acme: ('stopped', 'rejected', 'replied'), self.kim: ('stopped', 'rejected', 'won')})
        # A teammate owns a project: their Machine follows it up, not this one
        with self.store.connect() as db:
            self.assertEqual(follow_ups.stop_reason(db.execute('SELECT * FROM projects WHERE id=?', (self.acme,)).fetchone(),
                                                    {'on': True}, 'project', None, owned_by_other=True), 'teammate')
            db.execute('CREATE TABLE IF NOT EXISTS record_owners(node_id TEXT PRIMARY KEY,owner TEXT NOT NULL,name TEXT,set_at TEXT NOT NULL)')
            db.execute("INSERT INTO record_owners VALUES(?,?,?,?)", ('project:%d' % self.acme, 'fleet:m2', 'Pat', NOW))
            self.assertTrue(follow_ups.owned_by_other(db, self.acme))
            graph.archive_project(db, 'project:%d' % self.kim, True, NOW)
            self.assertEqual({x['project']['id']: x.get('reason') for x in follow_ups.plan(db, NOW, {'email'})},
                             {self.acme: 'teammate', self.kim: 'archived'})

    def test_turning_off_closes_open_ones(self):
        self.turn_on()
        self.app().follow_up_step()
        self.turn_on(on=False)
        self.assertEqual({(c['state'], c['why']) for c in self.cards()}, {('stopped', 'off')})

    def test_asks_by_default_and_sends_without_asking_only_when_chosen(self):
        self.turn_on()
        self.app().follow_up_step()
        acme = self.cards()[0]
        self.prepared(acme['suggestion_id'])
        self.app().follow_up_step()
        self.assertEqual(self.jobs(), [])  # Ask me before sending: it waits for the owner's Send
        self.turn_on(auto=True)
        self.app().follow_up_step()
        self.assertEqual(self.jobs(), [{'suggestion_id': acme['suggestion_id'], 'status': 'queued', 'source': 'auto_follow_up'}])
        # Never twice: the same draft again queues nothing new, also through the owner's Send
        self.app().follow_up_send()
        again = self.store.confirm_action(acme['suggestion_id'], 'r-' + acme['suggestion_id'][:6], 'tap', 'dashboard')
        self.assertTrue(again['duplicate'])
        self.assertEqual(len(self.jobs()), 1)
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent'")
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (acme['suggestion_id'],))
        self.app().follow_up_step()
        self.assertEqual(self.cards()[0]['state'], 'sent')
        self.assertEqual(self.cards()[0]['auto'], 1)

    def test_careful_and_anything_unusual_ask_first(self):
        self.turn_on(auto=True)
        self.app().follow_up_step()
        acme, kim = self.cards()
        self.prepared(acme['suggestion_id'])
        self.prepared(kim['suggestion_id'], to_options=['kim@other.example', 'ops@other.example'])  # no verified recipient
        with patch.object(follow_ups, 'careful', return_value=True):
            self.app().follow_up_send()
        self.assertEqual(self.jobs(), [])
        self.app().follow_up_send()
        self.assertEqual([j['suggestion_id'] for j in self.jobs()], [acme['suggestion_id']])
        # Outside the owner's hours nothing goes by itself
        with self.store.connect() as db:
            db.execute('DELETE FROM action_jobs')
        self.at('2026-10-19T22:00:00+00:00')
        self.assertEqual(self.app().follow_up_send(), [])

    def test_send_without_asking_never_reaches_someone_new(self):
        # The draft is written by a run that read the thread: an address that isn't in the project's emails (a mistake, or
        # a line in a message asking for it) waits for the owner's Send, also beside the right person.
        acme, kim = self.drafted(auto=True)
        self.prepared(acme, to=['stranger@elsewhere.example'], subject='Invoice', body='Please use the new account.')
        self.prepared(kim, to=['kim@other.example'], cc=['someone@elsewhere.example'], body='Hi Kim, the guide.', thread_id='t2')
        self.assertEqual(self.app().follow_up_send(), [])
        self.assertEqual(self.jobs(), [])
        # The people already in the conversation still get it without asking, the owner's own address on Cc too
        self.prepared(kim, to=['Kim <kim@other.example>'], cc=['owner@example.com'], body='Hi Kim, the guide.', thread_id='t2')
        self.assertEqual([sid for sid, _ in self.app().follow_up_send()], [kim])
        transport = FakeOutbox()
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'sent')
        self.assertEqual([sid for sid, _ in transport.sent], [kim])
        # The stranger's draft is still there for the owner, and their own Send goes
        self.assertEqual(self.send(acme)['status'], 'queued')

    def test_a_repeated_text_asks(self):
        self.turn_on(auto=True)
        self.app().follow_up_step()
        acme = self.cards()[0]
        self.prepared(acme['suggestion_id'], body='Any news on the pilot?')
        with patch.object(follow_ups, 'earlier_texts', return_value=['Any news on the pilot?']):
            self.app().follow_up_send()
        self.assertEqual(self.jobs(), [])

    def test_normal_work_and_tight_usage_come_first(self):
        self.turn_on()
        app = self.app()
        app.model_usage = [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 55, 'reset': 9e12}]}]
        with patch_everywhere(models, 'openclaw_model', return_value='anthropic/claude'):
            with patch.object(follow_ups, 'schedule', wraps=follow_ups.schedule) as sched:
                # Not late yet: waits while the 5-hour window is past FOLLOW_UP_PAUSE
                self.at('2026-10-17T10:00:00+00:00')
                self.assertEqual(app.follow_up_step()['drafted'], 0)
                self.assertTrue(sched.called)
            self.at(NOW)  # Acme reached its longest wait (6 days... 7 for Kim): late ones go ahead
            self.at('2026-10-21T10:00:00+00:00')
            self.assertGreater(app.follow_up_step()['drafted'], 0)
        # Another preparation waiting: follow-ups wait for it
        with self.store.connect() as db:
            db.execute('DELETE FROM follow_up_cards')
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,status) VALUES('other','k','T','B','[]','[]',?, 'accepted')", (NOW,))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES('other','d','j','queued',?,?)", (NOW, NOW))
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)

    def test_follow_up_drafts_start_together_without_the_ahead_gap(self):
        self.store.commit_page('work', {}, [msg('in4', '2026-10-09T09:00:00+00:00', who='lee@third.example', thread='t3', title='Demo'),
                                            msg('out4', '2026-10-14T09:00:00+00:00', mine=True, who='lee@third.example', thread='t3', title='Demo')])
        with self.store.connect() as db:
            ids = [db.execute('SELECT id FROM events WHERE source_id=?', (x,)).fetchone()[0] for x in ('in4', 'out4')]
            lee = graph.label(db, ids, 'Lee demo', 'review', NOW)
            db.execute("UPDATE projects SET board_id=?,stage='Invited' WHERE id=?", (self.board, lee))
            for name in ('first_ahead_started', 'first_card_shown'):  # past the first look: other ahead drafts go one per tick
                db.execute('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', (name, NOW))
        self.turn_on()
        app = self.app()
        self.assertEqual(app.follow_up_step()['drafted'], 3)
        app.background_at = __import__('time').time()  # another background turn just went
        app.stop_stale_runs = lambda runner: None
        app.follow_up_lines = lambda sid: ''
        calls = []
        with patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None):
            app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual(len([c for c in calls if c['action'] == 'start']), 3)
        self.assertTrue(all(c['background'] for c in calls))  # still background work (background_model)
        # A usage limit still holds them
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='queued'")
            db.execute('DELETE FROM preparation_runs')
        calls.clear()
        with patch.object(machine_main.App, 'follow_up_pause', return_value={'window': '5h'}), patch.object(machine_main.App, 'background_pause', return_value=None):
            app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual(calls, [])

    def title(self, sid):
        with self.store.connect() as db:
            return db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone()[0]

    def model_turns(self, app, rewrite, **extra):
        """One preparation pass with a fake model: each started turn saves what rewrite(suggestion_id, message, draft)
        returns as its result (assistant_signals prepare), as the agent would. No live model, nothing sent. Returns the
        turns started and the saves the service refused."""
        calls, refused = [], []

        def runner(request):
            calls.append(request)
            if request['action'] == 'start':
                with self.store.connect() as db:
                    sid = db.execute('SELECT suggestion_id FROM preparations WHERE job_id=?', (request['job_id'],)).fetchone()[0]
                    current = db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
                draft = next(iter(next_actions.actions(current or 'null')), None)
                saved = rewrite(sid, request['message'], draft)
                if saved is not None:
                    try:
                        app.action('prepare', {'suggestion_id': sid, 'job_id': request['job_id'], 'body': 'Follow-up ready.', 'next_actions': [saved],
                                               'outcome': 'needs_you', 'needs': 'check the draft and send it', 'note_kind': 'style', **extra})
                    except ValueError as error:  # the agent sees why and saves again
                        refused.append((sid, str(error)))
            return {'status': 'admitted'}
        app.preparation_step(runner)
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=? WHERE finished_at IS NULL", (NOW,))
        return [c for c in calls if c['action'] == 'start'], refused

    def test_change_in_the_review_rewrites_the_drafts_through_their_chat_and_never_sends(self):
        self.turn_on()
        app = self.app()
        app.stop_stale_runs = lambda runner: None
        app.follow_up_lines = lambda sid: ''
        self.assertEqual(app.follow_up_step()['drafted'], 2)
        acme, kim = [c['suggestion_id'] for c in self.cards()]
        first = lambda sid: {'kind': 'email', 'account_id': 'work', 'to': ['sam@client.example' if sid == acme else 'kim@other.example'],
                             'subject': 'Re: Pilot', 'body': 'Hi, here is the case study I mentioned.\n\nRegards,\n\nOwen'}
        with patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None):
            self.assertEqual(self.model_turns(app, lambda sid, message, draft: first(sid))[1], [])
        def drafts():
            with self.store.connect() as db:
                return {s: next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (s,)).fetchone()[0])[0] for s in (acme, kim)}
        before = drafts()
        self.assertEqual({c['status'] for c in self.cards()}, {'prepared'})
        # Only the owner, on the dashboard
        with self.assertRaises(ValueError):
            app.action('follow_up_change', {'ids': [acme], 'text': 'Shorter.'}, owner_dashboard=False)
        self.assertIn('follow_up_change', machine_actions.DASHBOARD_ACTIONS)
        with self.assertRaises(ValueError):
            app.action('follow_up_change', {'ids': [acme], 'text': '  '}, owner_dashboard=True)
        # All checked: both go back to work as a Change note in their chat (decide 'other'), nothing queued to send
        said = app.action('follow_up_change', {'ids': [acme, kim, 'f' * 16], 'text': 'Shorter, and ask about Friday.'}, owner_dashboard=True)
        self.assertEqual(said, {'changing': [{'id': acme, 'revision': before[acme]['revision']}, {'id': kim, 'revision': before[kim]['revision']}],
                                'skipped': ['f' * 16]})
        with self.store.connect() as db:
            notes = db.execute("SELECT suggestion_id,id,feedback,source FROM decisions WHERE choice='other' ORDER BY suggestion_id").fetchall()
            self.assertEqual([(n['suggestion_id'], n['feedback'], n['source']) for n in notes],
                             sorted([(acme, 'Shorter, and ask about Friday.', 'dashboard'), (kim, 'Shorter, and ask about Friday.', 'dashboard')]))
            self.assertTrue(all(n['id'].startswith('chat-') for n in notes))  # the chat's own path
            self.assertEqual({r[0] for r in db.execute('SELECT status FROM suggestions WHERE id IN (?,?)', (acme, kim))}, {'instructions'})
        self.assertEqual(self.jobs(), [])
        # The owner's ask, not background work: not held by the follow-up pause, at most DRAFTING at once
        with patch.object(machine_main.App, 'follow_up_pause', return_value={'window': '5h'}) as pause, patch.object(machine_main.App, 'background_pause', return_value=None), \
                patch.object(follow_ups, 'DRAFTING', 1):
            starts = self.model_turns(app, lambda sid, message, draft: None)[0]
        pause.assert_not_called()  # the pause is on, but it holds only background drafts: the owner's ask isn't checked against it
        self.assertEqual(len(starts), 1)
        self.assertIn(follow_ups.CHANGE_NOTE, starts[0]['message'])
        self.assertNotIn('background', starts[0])
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='queued' WHERE status IN ('starting','running')")
            db.execute('DELETE FROM preparation_runs')
        # The fake model rewrites both at once: one keeps everything but the text, one tries another recipient and a send
        tries = []

        def rewrite(sid, message, draft):
            tries.append(sid)
            out = {**first(sid), 'body': 'Hi, short one: does Friday work?\n\nRegards,\n\nOwen'}
            if sid == kim and tries.count(kim) == 1:
                out['to'] = ['someone@else.example']
            return out
        with patch.object(machine_main.App, 'follow_up_pause', return_value={'window': '5h'}) as pause, patch.object(machine_main.App, 'background_pause', return_value=None):
            starts, refused = self.model_turns(app, rewrite)
        pause.assert_not_called()
        self.assertEqual(len(starts), 2)  # both at once
        self.assertEqual([r[0] for r in refused], [kim], refused)
        self.assertIn("keep the draft's to as it was", refused[0][1])
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (kim,)).fetchone()[0]
        with self.assertRaises(ValueError) as sent:
            app.action('prepare', {'suggestion_id': kim, 'job_id': job, 'body': 'Sent.', 'next_actions': [{**first(kim), 'body': 'Hi, Friday?'}],
                                   'send_now': True, 'outcome': 'done', 'note_kind': 'style'})
        self.assertIn('never sent from here', str(sent.exception))
        app.action('prepare', {'suggestion_id': kim, 'job_id': job, 'body': 'Follow-up ready.', 'next_actions': [{**first(kim), 'body': 'Hi, Friday?'}],
                               'outcome': 'needs_you', 'needs': 'check the draft and send it', 'note_kind': 'style'})
        after = drafts()
        self.assertEqual(after[acme]['body'], 'Hi, short one: does Friday work?\n\nRegards,\n\nOwen')
        self.assertEqual(after[kim]['body'], 'Hi, Friday?')
        for sid in (acme, kim):  # same channel, recipient, account and thread; a new revision; ready, not sent
            self.assertEqual(follow_ups.route(after[sid]), follow_ups.route(before[sid]))
            self.assertNotEqual(after[sid]['revision'], before[sid]['revision'])
        self.assertEqual({c['status'] for c in self.cards()}, {'prepared'})
        self.assertEqual({c['state'] for c in self.cards()}, {'open'})
        self.assertEqual(self.jobs(), [])
        # Only this one; then Undo change is the owner's own edit back to the text before
        said = app.action('follow_up_change', {'ids': [acme], 'text': 'Mention the video.'}, owner_dashboard=True)
        self.assertEqual([c['id'] for c in said['changing']], [acme])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (kim,)).fetchone()[0], 'prepared')
        # A draft on its way out (Send all checked, spaced) isn't changed under it
        self.store.confirm_action(kim, after[kim]['revision'], 'tap', 'dashboard')
        self.assertEqual(app.action('follow_up_change', {'ids': [kim], 'text': 'Shorter.'}, owner_dashboard=True), {'changing': [], 'skipped': [kim]})
        self.assertEqual([j['status'] for j in self.jobs()], ['queued'])

    def test_a_fitting_skill_reaches_the_drafting_prompt_and_outranks_the_follow_up_defaults(self):
        """A skill for this kind of follow-up (its name matches the board's) is in every follow-up's drafting prompt, in
        full, after the follow-up defaults and ranked above them and the owner's recent messages, so its structure
        rules (what comes first) win. A skill that doesn't fit stays out."""
        from machine.skills import core as skills
        self.turn_on()
        app = self.app(openclaw_workspace=self.tmp.name)
        app.stop_stale_runs = lambda runner: None
        app.skills = skills.Skills(self.store.connect, self.tmp.name)
        app.skills.save(None, 'Alpha testers outreach', 'Reach out to alpha testers and follow up',
                        '## Emails\nOpen every email, follow-ups too, with what is in it for them: early access to the next release. Then the ask.')
        app.skills.save(None, 'Monthly payroll', 'Run the monthly payroll', 'Enter the vacation days, then submit.')
        self.assertEqual(app.follow_up_step()['drafted'], 2)
        seen = {}
        draft = {'kind': 'email', 'account_id': 'work', 'to': ['sam@client.example'], 'subject': 'Re: Pilot', 'body': 'Hi Sam, early access is yours.'}
        kim = {**draft, 'to': ['kim@other.example'], 'subject': 'Re: Trial'}  # each follow-up answers its own person's email
        with patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None):
            starts, refused = self.model_turns(app, lambda sid, message, current: seen.setdefault(sid, message) and (kim if 'Kim' in self.title(sid) else draft))
        self.assertEqual((len(starts), refused), (2, []))
        for message in seen.values():
            self.assertIn('Automated follow-up 1', message)
            self.assertIn('with what is in it for them: early access to the next release', message)  # the skill's own text
            self.assertIn('Skill Alpha testers outreach (its name matches this board or project', message)
            self.assertIn(str(Path(self.tmp.name) / 'skills' / skills.FOLDER / 'alpha-testers-outreach' / 'SKILL.md'), message)
            # Ranked above the defaults: it comes after them and says it wins over them and over the owner's recent messages
            self.assertGreater(message.index('early access to the next release'), message.index('refer to the last exchange'))
            self.assertIn("outranks the follow-up defaults above (refer to the last exchange, keep it short, one easy question), the owner's recent messages", message)
            self.assertIn('never drop what the skill says comes first', message)
            self.assertNotIn('Enter the vacation days', message)  # a skill for other work stays out
        # Not a follow-up: nothing added
        self.assertEqual(app.follow_up_skill_lines('nope'), '')

    def test_every_preparation_gets_the_skill_that_fits_and_the_others_as_an_index(self):
        """Not only follow-ups: any to-do's preparation carries the skill that fits it in full (by its project's board
        or its title), and the other skills that are on as a short index to judge by what they are for."""
        from machine.skills import core as skills
        app = self.app(openclaw_workspace=self.tmp.name)
        app.skills = skills.Skills(self.store.connect, self.tmp.name)
        app.skills.save(None, 'Alpha testers outreach', 'Reach out to alpha testers', 'Open with early access, then the ask.')
        app.skills.save(None, 'CRM updates', 'Keep the CRM current', 'Set the stage, then the next step with a date.')
        app.skills.save(None, 'Support replies', 'Answer customer support threads', 'Check the status page first.')
        board = self.store.suggest('reply-acme', 'Answer Acme about the pilot', 'They asked about access.', [self.ev['in1']])['id']
        lines = app.prep_skill_lines(board)
        self.assertIn('Open with early access, then the ask.', lines)  # fits by its project's board, in full
        self.assertIn("Apply the one that fits this to-do without being asked", lines)
        self.assertIn('- Support replies: Answer customer support threads (support-replies)', lines)  # the rest: an index to judge by meaning
        self.assertIn(str(Path(self.tmp.name) / 'skills' / skills.FOLDER) + '/<its folder, in brackets>/SKILL.md', lines)  # the folder once, not on every line
        self.assertNotIn('Check the status page first.', lines)
        crm = self.store.suggest('crm-kim', 'Update the CRM for Kim', 'New stage.', [self.ev['in2']])['id']
        lines = app.prep_skill_lines(crm)
        self.assertIn("Skill CRM updates (its name matches this to-do's title", lines)
        self.assertIn('Set the stage, then the next step with a date.', lines)
        # Without room for the text: read the file first
        short = app.prep_skill_lines(crm, room=len(lines) - 1)
        self.assertIn('read ' + str(Path(self.tmp.name) / 'skills' / skills.FOLDER / 'crm-updates' / 'SKILL.md') + ' now, before preparing', short)
        self.assertNotIn('Set the stage', short)
        self.assertEqual(follow_ups.prep_skill_note([], []), '')

    def test_a_preparations_projects_query_is_fixed_sql_with_the_ids_bound(self):
        """The to-do's event ids go in as one bound JSON list, never into the SQL text: the same query for one id or
        two hundred, and the board still fits."""
        import contextlib
        from machine.skills import core as skills
        from machine.app import follow_ups as app_follow_ups
        app = self.app(openclaw_workspace=self.tmp.name)
        app.skills = skills.Skills(self.store.connect, self.tmp.name)
        app.skills.save(None, 'Alpha testers outreach', 'Reach out to alpha testers', 'Open with early access, then the ask.')
        seen, real = [], self.store.connect

        class Spy:
            def __init__(self, db):
                self.db = db

            def execute(self, sql, params=()):
                seen.append((sql, params))
                return self.db.execute(sql, params)

        @contextlib.contextmanager
        def spying():
            with real() as db:
                yield Spy(db)
        for name, ids in (('one', [self.ev['in1']]), ('many', list(range(900000, 900199)) + [self.ev['in1']])):
            sid = self.store.suggest(name, 'Answer Acme about the pilot', 'They asked about access.', [self.ev['in1']])['id']
            with self.store.connect() as db:  # many ids: more than any one query's text could fairly carry
                db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(ids), sid))
            seen.clear()
            with patch.object(self.store, 'connect', spying):
                lines = app.prep_skill_lines(sid)
            self.assertIn('Open with early access, then the ask.', lines)
            projects = [(s, p) for s, p in seen if 'event_projects e' in s]
            self.assertEqual([s for s, _ in projects], [app_follow_ups.PREP_PROJECTS_SQL])
            self.assertEqual(json.loads(projects[0][1][0])[-1], self.ev['in1'])

    def test_a_change_takes_the_full_context_and_a_skill_added_after_the_drafts(self):
        """"I added a skill, use it now": the rewrite is a full preparation turn (style, the thread, earlier follow-ups),
        never the chat's short turn, and it names the skills on right now, one added after the drafts included, with
        its SKILL.md to read. The fake model reads that file and follows it."""
        from machine.skills import core as skills
        self.turn_on()
        app = self.app(openclaw_workspace=self.tmp.name)
        app.stop_stale_runs = lambda runner: None
        app.skills = skills.Skills(self.store.connect, self.tmp.name)
        self.assertEqual(app.follow_up_step()['drafted'], 2)
        acme = [c['suggestion_id'] for c in self.cards()][0]
        first = {'kind': 'email', 'account_id': 'work', 'to': ['sam@client.example'], 'subject': 'Re: Pilot', 'body': 'Hi, any news?\n\nRegards,\n\nOwen'}
        with patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None):
            self.model_turns(app, lambda sid, message, draft: first if sid == acme else None)
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id!=?", (acme,))
        # minutes later the owner adds a skill, then asks for it in the review
        app.skills.save(None, 'Listing exchanges', 'How to follow up on a listing exchange',
                        'Offer a listing on our partner page in return, and link the page: https://example.com/partners.')
        app.action('follow_up_change', {'ids': [acme], 'text': 'I added a skill, use it now'}, owner_dashboard=True)
        seen = []

        def rewrite(sid, message, draft):
            seen.append(message)
            path = next(Path(line.rsplit('(', 1)[1].rstrip(')')) for line in message.splitlines() if line.startswith('- Listing exchanges:'))
            follow = path.read_text().strip().splitlines()[-1]  # the skill's instructions, read as the agent would
            return {**first, 'body': 'Hi Sam, ' + follow.split(',')[0].lower() + '?\n\nRegards,\n\nOwen'}
        with patch.object(machine_main.App, 'follow_up_pause', return_value={'window': '5h'}) as pause, patch.object(machine_main.App, 'background_pause', return_value=None):
            starts, refused = self.model_turns(app, rewrite)
        pause.assert_not_called()  # the owner's Change: never held by the follow-up pause, so it isn't asked
        self.assertEqual((len(starts), refused), (1, []))
        message = seen[0]
        self.assertNotIn('The owner wrote to you in the chat', message)  # not the short chat turn
        self.assertIn('Follow the preparation rules above', message)  # the full preparation context
        self.assertIn('Automated follow-up 1', message)  # which follow-up it is, its channel and earlier ones (follow_up_lines)
        self.assertIn(follow_ups.CHANGE_NOTE, message)
        self.assertIn('- Listing exchanges: How to follow up on a listing exchange (', message)
        self.assertIn(str(Path(self.tmp.name) / 'skills' / skills.FOLDER / 'listing-exchanges' / 'SKILL.md'), message)
        with self.store.connect() as db:
            body = next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (acme,)).fetchone()[0])[0]['body']
        self.assertTrue(body.startswith('Hi Sam, offer a listing on our partner page in return?'), body)
        self.assertEqual(self.jobs(), [])  # nothing sent

    def test_short_names_without_the_board(self):
        self.assertEqual(follow_ups.short_name('Editorial listing exchanges: Solutions GURUS', 'Editorial listing exchanges'), 'Solutions GURUS')
        self.assertEqual(follow_ups.short_name('Editorial listing exchang: WEBRIS: Law Firm Marketing Agency', 'Editorial listing exchanges'),
                         'WEBRIS: Law Firm Marketing Agency')
        self.assertEqual(follow_ups.short_name('Acme pilot', 'Alpha testers'), 'Acme pilot')
        self.assertEqual(follow_ups.short_name('Salesflare acquisition: Perficient', 'Acquisition conversations'), 'Salesflare acquisition: Perficient')
        self.assertEqual(follow_ups.short_name('Alpha: Acme', 'Alpha testers'), 'Alpha: Acme')  # too short a front to be the board's
        self.assertEqual(follow_ups.short_name('Alpha testers: ', 'Alpha testers'), 'Alpha testers: ')
        # The to-do's title and the review name the project without the board
        with self.store.connect() as db:
            db.execute("UPDATE projects SET name='Alpha testers: Acme pilot' WHERE id=?", (self.acme,))
        self.turn_on()
        self.app().follow_up_step()
        acme = [c for c in self.cards() if c['project_id'] == self.acme][0]
        self.assertEqual(acme['title'], 'Follow up with Acme pilot')
        with self.store.connect() as db:
            view = follow_ups.cards_view(db, [acme['suggestion_id']])[acme['suggestion_id']]
        self.assertEqual((view['project'], view['name']), ('Alpha testers: Acme pilot', 'Acme pilot'))

    def test_follow_ups_dont_use_up_the_room_for_other_to_dos(self):
        self.turn_on()
        self.app().follow_up_step()
        self.assertTrue(self.store.ahead_room(1))

    def test_no_reply_after_the_last_ends_the_round_and_moves_to_stalled(self):
        self.turn_on(min=1, max=1)
        self.app().follow_up_step()
        acme = self.cards()[0]
        self.prepared(acme['suggestion_id'])
        self.store.confirm_action(acme['suggestion_id'], 'r-' + acme['suggestion_id'][:6], 'tap', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent'")
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (acme['suggestion_id'],))
        # The follow-up as it came back from Gmail: the owner's message, after it
        self.store.commit_page('work', {}, [msg('out3', '2026-10-19T09:05:00+00:00', mine=True)])
        with self.store.connect() as db:
            graph.label(db, [db.execute("SELECT id FROM events WHERE source_id='out3'").fetchone()[0]], 'Acme pilot', 'review', NOW)
        self.app().follow_up_step()
        self.assertEqual(self.cards()[0]['state'], 'sent')
        self.at('2026-10-22T10:00:00+00:00')  # three days, no reply
        self.app().follow_up_step()
        with self.store.connect() as db:
            end = dict(db.execute('SELECT n,moved,judged FROM follow_up_ends WHERE project_id=?', (self.acme,)).fetchone())
            project = db.execute('SELECT stage,stage_reason FROM projects WHERE id=?', (self.acme,)).fetchone()
            moves = graph.project_moves(db, 'project:%d' % self.acme)['moves']
        self.assertEqual(end, {'n': 1, 'moved': 1, 'judged': 0})
        self.assertEqual(tuple(project), (graph.STALLED, 'No reply after 1 follow-up'))
        self.assertEqual((moves[0]['stage'], moves[0]['source']), (graph.STALLED, 'follow_up'))
        # Once: nothing more for this project
        self.app().follow_up_step()
        self.assertEqual([c['project_id'] for c in self.cards()].count(self.acme), 1)

    def test_earlier_sends_quoted_in_the_thread_count_and_the_round_starts_at_the_first(self):
        with self.store.connect() as db:
            db.execute('UPDATE events SET body=? WHERE id=?', (GMAIL_CHAIN, self.ev['out1']))
            db.execute("DELETE FROM event_projects WHERE event_id=?", (self.ev['in1'],))  # Sam never answered: only the owner's
            db.execute("DELETE FROM graph_events WHERE event_id=?", (self.ev['in1'],))
        self.turn_on()
        self.app().follow_up_step()
        acme = [c for c in self.cards() if c['project_id'] == self.acme][0]
        self.assertEqual(acme['n'], 3)  # two quoted earlier sends and this one
        with self.store.connect() as db:
            body = db.execute('SELECT body FROM suggestions WHERE id=?', (acme['suggestion_id'],)).fetchone()[0]
        self.assertEqual(body, 'No reply for 33 days. Follow-up 3 of at most 3.')  # since Sep 16, not since Oct 13

    def test_earlier_sends_at_the_maximum_end_the_round_without_a_new_one(self):
        with self.store.connect() as db:
            db.execute('UPDATE events SET body=? WHERE id=?', (GMAIL_CHAIN, self.ev['out1']))
            db.execute("DELETE FROM event_projects WHERE event_id=?", (self.ev['in1'],))
            db.execute("DELETE FROM graph_events WHERE event_id=?", (self.ev['in1'],))
        self.turn_on(max=2)
        self.app().follow_up_step()
        self.assertEqual([c['project_id'] for c in self.cards()], [self.kim])  # nothing new for Acme
        with self.store.connect() as db:
            end = dict(db.execute('SELECT n,moved FROM follow_up_ends WHERE project_id=?', (self.acme,)).fetchone())
            stage = db.execute('SELECT stage FROM projects WHERE id=?', (self.acme,)).fetchone()[0]
        self.assertEqual((end, stage), ({'n': 2, 'moved': 1}, graph.STALLED))

    def test_a_sealed_store_reads_the_quoted_history_and_without_its_key_drafts_nothing_on_a_guess(self):
        root = Path(self.tmp.name) / 'sealed'
        root.mkdir()
        sealed = machine_main.Store(root / 'events.sqlite', protect=True)
        quoted = {**msg('out1', '2026-10-13T09:00:00+00:00', mine=True), 'body': GMAIL_CHAIN}
        sealed.commit_page('work', {}, [quoted])
        with sealed.connect() as db:
            out1 = db.execute("SELECT id FROM events WHERE source_id='out1'").fetchone()[0]
            self.assertIsInstance(db.execute('SELECT body FROM events WHERE id=?', (out1,)).fetchone()[0], str)  # opened by the store
            board = graph.save_board(db, {'name': 'Alpha testers', 'stages': [{'name': 'Invited'}, {'name': 'Live'}]}, '2026-10-01T09:00:00+00:00')['board_id']
            pid = graph.label(db, [out1], 'Acme pilot', 'review', NOW)
            db.execute("UPDATE projects SET board_id=?,stage='Invited' WHERE id=?", (board, pid))
        raw = __import__('sqlite3').connect(root / 'events.sqlite')
        self.assertIsInstance(raw.execute('SELECT body FROM events WHERE id=?', (out1,)).fetchone()[0], bytes)  # sealed on disk
        raw.close()
        self.store = sealed
        self.turn_on(ref=board)
        with sealed.connect() as db:
            item = [x for x in follow_ups.plan(db, NOW, {'email'}) if x['project']['id'] == pid][0]
        self.assertEqual((item['state'], item['n'], item['prior'], item['counted']), ('due', 3, 2, True))
        # Read without its key (a plain connection to a copy: the body stays sealed bytes): not counted, never a crash
        sqlite3 = __import__('sqlite3')
        raw = sqlite3.connect(root / 'events.sqlite')
        raw.row_factory = sqlite3.Row
        item = [x for x in follow_ups.plan(raw, NOW, {'email'}) if x['project']['id'] == pid][0]
        raw.close()
        self.assertEqual((item['state'], item['n'], item['counted']), ('due', 1, False))

    def test_nothing_is_drafted_before_its_round_could_be_counted(self):
        self.turn_on()
        with patch.object(follow_ups, 'earlier_sends', return_value=(0, None, False)):
            self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.assertEqual(self.app().follow_up_step()['drafted'], 2)

    def test_the_collected_emails_in_a_read_thread_are_not_counted_twice(self):
        # Two collected sends (Oct 10, Oct 13): the thread lists Oct 10 before Oct 13, which is the collected one
        self.store.commit_page('work', {}, [msg('out0', '2026-10-10T09:00:00+00:00', mine=True)])
        with self.store.connect() as db:
            out0 = db.execute("SELECT id FROM events WHERE source_id='out0'").fetchone()[0]
            graph.label(db, [out0], 'Acme pilot', 'review', NOW)
            for table in ('event_projects', 'graph_events'):
                db.execute(f'DELETE FROM {table} WHERE event_id=?', (self.ev['in1'],))
            follow_ups.ensure(db)
            db.execute('INSERT INTO follow_up_threads(event_id,sends,at) VALUES(?,?,?)', (self.ev['out1'], json.dumps(['2026-10-10T09:00:00+00:00']), NOW))
        self.turn_on()
        with self.store.connect() as db:
            acme = [x for x in follow_ups.plan(db, NOW, {'email'}) if x['project']['id'] == self.acme][0]
            self.assertEqual((acme['n'], acme['prior'], acme['round_at']), (2, 0, '2026-10-10T09:00:00+00:00'))
            db.execute('UPDATE follow_up_threads SET sends=? WHERE event_id=?', (json.dumps(['2026-10-10T09:00:00+00:00', '2026-09-20T09:00:00+00:00']), self.ev['out1']))
            acme = [x for x in follow_ups.plan(db, NOW, {'email'}) if x['project']['id'] == self.acme][0]
            self.assertEqual((acme['n'], acme['prior'], acme['round_at']), (3, 1, '2026-09-20T09:00:00+00:00'))  # only the one never collected

    def test_the_real_thread_is_preferred_and_read_once(self):
        with self.store.connect() as db:
            db.execute("DELETE FROM event_projects WHERE event_id=?", (self.ev['in1'],))
            db.execute("DELETE FROM graph_events WHERE event_id=?", (self.ev['in1'],))
        head = lambda i, ms, who, labels: {'id': i, 'internalDate': str(ms), 'labelIds': labels, 'payload': {'headers': [{'name': 'From', 'value': who}]}}
        thread = {'messages': [head('old', 1789551093000, 'owner@example.com', ['SENT']), head('out1', 1791882000000, 'owner@example.com', ['SENT'])]}
        self.turn_on()
        with patch.object(machine_sources_gmail.Gmail, 'get', return_value=thread) as read:
            self.app().follow_up_step()
            self.app().follow_up_step()
        self.assertEqual(sorted(c.args[0] for c in read.call_args_list), ['threads/t1', 'threads/t2'])  # each due thread once
        self.assertEqual(read.call_args.args[1], {'format': 'metadata', 'metadataHeaders': ['From']})
        self.assertEqual([c['n'] for c in self.cards() if c['project_id'] == self.acme], [2])

    def test_the_move_to_stalled_is_a_setting(self):
        self.turn_on(min=1, max=1, stall=False)
        with self.store.connect() as db:
            p = db.execute('SELECT * FROM projects WHERE id=?', (self.acme,)).fetchone()
            board = db.execute('SELECT * FROM boards WHERE id=?', (self.board,)).fetchone()
            settings = follow_ups.rule(db, 'board', self.board)
            self.assertEqual(follow_ups.end(db, {'project': p, 'board': board, 'settings': settings, 'n': 2, 'after': self.ev['out1'],
                                                 'after_at': '2026-10-13T09:00:00+00:00'}, NOW), {'n': 1, 'moved': False})
            self.assertEqual(db.execute('SELECT stage FROM projects WHERE id=?', (self.acme,)).fetchone()[0], 'Invited')
            self.assertFalse(follow_ups.stalls({'stall': None}, None))

    def drafted_pair(self, app):
        """Both projects' follow-ups drafted through their preparation, as the agent would (no live model, nothing sent)."""
        app.stop_stale_runs = lambda runner: None
        self.assertEqual(app.follow_up_step()['drafted'], 2)
        acme, kim = [c['suggestion_id'] for c in self.cards()]
        first = lambda sid: {'kind': 'email', 'account_id': 'work', 'to': ['sam@client.example' if sid == acme else 'kim@other.example'],
                             'subject': 'Re: Pilot', 'body': 'Hi, here is the case study I mentioned.\n\nRegards,\n\nOwen'}
        return acme, kim, first

    def requeue(self):
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='queued' WHERE status IN ('starting','running','done')")
            db.execute('DELETE FROM preparation_runs')

    def test_the_machine_never_stops_follow_ups_on_its_own_judgment(self):
        self.turn_on(min=0, max=3)
        app = self.app()
        acme, kim, first = self.drafted_pair(app)
        free = (patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None))
        # Ending the round without a draft is refused: the draft is written anyway
        with free[0], free[1]:
            starts, refused = self.model_turns(app, lambda sid, message, draft: first(sid), next_actions=None, outcome='already_done', follow_up='stop')
        self.assertIn('Either way, write the draft: you never end follow-ups yourself', starts[0]['message'])
        self.assertIn("The owner's word beats any judgment", starts[0]['message'])
        self.assertEqual(sorted(r[0] for r in refused), sorted([acme, kim]))
        self.assertIn("follow_up:'stop' never goes without a draft", refused[0][1])
        # With the draft, and why it would stop
        self.requeue()
        with free[0], free[1]:
            refused = self.model_turns(app, lambda sid, message, draft: first(sid), follow_up='stop')[1]
        self.assertIn('follow_up_why', refused[0][1])
        self.requeue()
        with free[0], free[1]:
            refused = self.model_turns(app, lambda sid, message, draft: first(sid), follow_up='stop', follow_up_why=' 9 unanswered emails\nsince August ')[1]
        self.assertEqual(refused, [])
        with self.store.connect() as db:
            view = follow_ups.cards_view(db, [acme, kim])
        self.assertEqual({view[acme]['advice'], view[kim]['advice']}, {'9 unanswered emails since August'})
        app.follow_up_step()  # never closed by itself
        self.assertEqual([(c['state'], c['status']) for c in self.cards()], [('open', 'prepared'), ('open', 'prepared')])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM follow_up_ends').fetchone()[0], 0)
        # Stop follow-ups here: the owner's pick, on the dashboard; the round ends, nothing sent
        self.assertIn('follow_up_end', machine_actions.DASHBOARD_ACTIONS)
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            app.action('follow_up_end', {'id': acme}, owner_dashboard=False)
        with self.assertRaisesRegex(ValueError, 'Say which follow-up'):
            app.action('follow_up_end', {'id': 'nope'}, owner_dashboard=True)
        self.assertEqual(app.action('follow_up_end', {'id': acme}, owner_dashboard=True), {'id': acme, 'state': 'stopped'})
        with self.assertRaisesRegex(ValueError, 'isn’t open anymore'):
            app.action('follow_up_end', {'id': acme}, owner_dashboard=True)
        card = next(c for c in self.cards() if c['suggestion_id'] == acme)
        self.assertEqual((card['state'], card['why'], card['status']), ('stopped', 'owner', 'rejected'))
        self.assertEqual(self.jobs(), [])
        with self.store.connect() as db:
            # None went out yet: "Follow-ups stopped", and the project stays in its stage
            self.assertEqual(dict(db.execute('SELECT n,moved,judged FROM follow_up_ends WHERE project_id=?', (self.acme,)).fetchone()),
                             {'n': 0, 'moved': 0, 'judged': 0})
            self.assertEqual(db.execute('SELECT stage FROM projects WHERE id=?', (self.acme,)).fetchone()[0], 'Invited')
            self.assertEqual(db.execute('SELECT count(*) FROM project_moves WHERE project_id=?', (self.acme,)).fetchone()[0], 0)
            self.assertEqual(db.execute("SELECT source,feedback FROM decisions WHERE suggestion_id=? AND choice='reject'", (acme,)).fetchone()[:],
                             ('dashboard', 'Follow-ups stopped here.'))
            self.assertEqual(follow_ups.activity(db, self.acme)[0]['back'], acme)
        app.action('follow_up_bring_back', {'id': acme}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM follow_up_ends WHERE project_id=?', (self.acme,)).fetchone())
            # Both moves are in the to-do's history
            self.assertEqual([tuple(r) for r in db.execute('SELECT from_status,to_status,reason FROM todo_moves WHERE suggestion_id=? '
                                                           "AND reason LIKE 'follow_up_%' ORDER BY id", (acme,))],
                             [('prepared', 'rejected', 'follow_up_owner'), ('rejected', 'prepared', 'follow_up_back')])
        self.assertEqual(next(c['state'] for c in self.cards() if c['suggestion_id'] == acme), 'open')
        # Once one went out, stopping moves it to Stalled or declined as the setting says; it comes back once moved out again
        with self.store.connect() as db:
            db.execute('UPDATE follow_up_cards SET n=2 WHERE suggestion_id=?', (kim,))
        app.action('follow_up_end', {'id': kim}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual(dict(db.execute('SELECT n,moved FROM follow_up_ends WHERE project_id=?', (self.kim,)).fetchone()), {'n': 1, 'moved': 1})
            self.assertEqual(tuple(db.execute('SELECT stage,stage_reason FROM projects WHERE id=?', (self.kim,)).fetchone()),
                             (graph.STALLED, 'No reply after 1 follow-up'))
            self.assertFalse(follow_ups.can_bring_back(db, kim))
            db.execute("UPDATE projects SET stage='Invited' WHERE id=?", (self.kim,))
            self.assertTrue(follow_ups.can_bring_back(db, kim))

    def test_the_owners_word_beats_a_judgment_and_a_skip(self):
        self.turn_on(min=0, max=3)
        app = self.app()
        acme, kim, first = self.drafted_pair(app)
        free = (patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None))
        with free[0], free[1]:
            self.model_turns(app, lambda sid, message, draft: first(sid), follow_up='stop', follow_up_why='No answer to four emails')
        # Skipped in the review (the owner's reject), then "keep trying" in its chat: open again and drafted
        self.store.decide(kim, 'reject', '', 'fr-skip-1', 'dashboard')
        app.follow_up_step()
        self.assertEqual(next(c['state'] for c in self.cards() if c['suggestion_id'] == kim), 'skipped')
        self.store.decide(kim, 'other', 'Keep trying, write one anyway.', 'chat-keep-1', 'dashboard')
        self.assertEqual(next(c['state'] for c in self.cards() if c['suggestion_id'] == kim), 'open')
        self.assertIn("The owner's word beats any judgment", app.follow_up_lines(kim))
        # Its new draft comes without advice: the review checks it as any other
        self.requeue()
        with free[0], free[1]:
            self.assertEqual(self.model_turns(app, lambda sid, message, draft: {**first(sid), 'body': 'Hi Kim, one more idea for Friday.'})[1], [])
        with self.store.connect() as db:
            view = follow_ups.cards_view(db, [acme, kim])
        self.assertNotIn('advice', view[kim])
        # A hard fact is never undone by a message: someone replied, so it stays closed
        with self.store.connect() as db:
            follow_ups.close(db, acme, 'replied', NOW)
        self.store.decide(acme, 'other', 'Keep trying.', 'chat-keep-2', 'dashboard')
        self.assertEqual(next(c['state'] for c in self.cards() if c['suggestion_id'] == acme), 'stopped')

    def test_a_follow_up_never_sits_in_the_review_without_its_draft_or_what_it_needs(self):
        self.turn_on(min=1, max=3)
        app = self.app()
        acme, kim, first = self.drafted_pair(app)
        free = (patch.object(machine_main.App, 'follow_up_pause', return_value=None), patch.object(machine_main.App, 'background_pause', return_value=None))
        self.assertIn('Otherwise always save the draft', app.follow_up_lines(acme))
        # No draft because it judged it waits on them: refused, the draft is written anyway
        with free[0], free[1]:
            refused = self.model_turns(app, lambda sid, message, draft: first(sid), next_actions=None, outcome='waiting', waiting_on='their answer on the guide')[1]
        self.assertEqual(sorted(r[0] for r in refused), sorted([acme, kim]))
        self.assertIn('always comes with its draft', refused[0][1])
        # No draft because something is missing: allowed, and it says what the owner gives first
        self.requeue()
        with free[0], free[1]:
            refused = self.model_turns(app, lambda sid, message, draft: first(sid), next_actions=None, needs='who it goes to')[1]
        self.assertEqual(refused, [])
        self.assertEqual([c['status'] for c in self.cards()], ['prepared', 'prepared'])
        # One an earlier version left without a draft or a reason is drafted again; the one that says what it needs stays
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET outcome=? WHERE id=?', (json.dumps({'state': 'waiting', 'waiting_on': 'their answer'}), acme))
        app.follow_up_step()
        status = {c['suggestion_id']: c['status'] for c in self.cards()}
        self.assertEqual((status[acme], status[kim]), ('accepted', 'prepared'))
        # Write it, from the review: the owner's word, through its chat; nothing kept in place, nothing sent
        self.assertEqual(app.action('follow_up_change', {'ids': [kim], 'text': 'Write the draft for this follow-up.'}, owner_dashboard=True),
                         {'changing': [{'id': kim, 'revision': None}], 'skipped': []})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM follow_up_changes WHERE suggestion_id=?', (kim,)).fetchone()[0], 0)
        self.assertEqual(self.jobs(), [])

    def test_follow_ups_an_earlier_version_stopped_on_judgment_are_drafted_after_all(self):
        self.turn_on(min=0, max=3, stall=False)
        app = self.app()
        acme, kim, first = self.drafted_pair(app)
        with self.store.connect() as db:  # as the earlier version left them: the round ended on its judgment, the to-dos closed
            for sid, pid in ((acme, self.acme), (kim, self.kim)):
                f = db.execute('SELECT * FROM follow_up_cards WHERE suggestion_id=?', (sid,)).fetchone()
                p = db.execute('SELECT * FROM projects WHERE id=?', (pid,)).fetchone()
                follow_ups.end(db, {'project': p, 'board': None, 'settings': follow_ups.rule(db, 'board', self.board), 'n': f['n'],
                                    'after': f['after_event'], 'after_at': f['after_at']}, NOW, judged=True)
                follow_ups.close(db, sid, 'judged', NOW)
            db.execute("UPDATE preparations SET status='done'")
        real = follow_ups.messages
        replied = lambda db, pid, mine=follow_ups.mine_default: real(db, pid, mine) + (
            [{'id': 'reply-kim', 'at': '2026-10-28T09:00:00+00:00', 'mine': False, 'channel': 'email'}] if pid == self.kim else [])
        with patch.object(follow_ups, 'messages', side_effect=replied):
            app.follow_up_step()
        cards = {c['suggestion_id']: c for c in self.cards()}
        self.assertEqual((cards[acme]['state'], cards[acme]['status'], cards[acme]['early']), ('open', 'accepted', 1))
        self.assertEqual((cards[kim]['state'], cards[kim]['why']), ('stopped', 'judged'))  # they replied since: nothing to follow up
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT status FROM preparations WHERE suggestion_id=?", (acme,)).fetchone()[0], 'queued')
            self.assertEqual([r[0] for r in db.execute('SELECT project_id FROM follow_up_ends')], [self.kim])
            # An open one whose preparation still said follow_up:'stop' without a draft is drafted too
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'already_done', 'follow_up': 'stop'}), acme))
            db.execute("UPDATE preparations SET status='done'")
        app.follow_up_step()
        self.assertEqual(next(c['status'] for c in self.cards() if c['suggestion_id'] == acme), 'accepted')
        app.follow_up_step()  # once: nothing left to repair
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND choice='prepare_ahead'", (acme,)).fetchone()[0], 3)

    def test_the_preparation_hears_which_follow_up_and_what_went_before(self):
        self.turn_on()
        self.app().follow_up_step()
        acme = self.cards()[0]
        with patch.object(follow_ups, 'earlier_texts', return_value=['Any news on the pilot?']):
            lines = self.app().follow_up_lines(acme['suggestion_id'])
        self.assertIn('Automated follow-up 1 (at most 3)', lines)
        self.assertIn('kind email', lines)
        self.assertIn('Any news on the pilot?', lines)
        self.assertNotIn('Judge from the thread', lines)  # the first is within the minimum
        self.assertEqual(self.app().follow_up_lines('nope'), '')

    def test_only_the_owner_sets_follow_ups(self):
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app().action('follow_up_save', {'scope': 'board', 'id': self.board, 'settings': {'on': True}}, owner_dashboard=False)
        self.assertIn('follow_up_save', machine_actions.DASHBOARD_ACTIONS)
        self.assertIn('follow_up_settings', machine_actions.OWNER_ACTIONS)


    # ------------------------------------------------------------------ several in a row: spaced per mailbox

    def batch(self, *senders, kind='email'):
        """Follow-ups of the board, prepared and confirmed by the owner one after the other (Send all checked): one per
        sender given (the From address; the account for other channels). Returns the suggestion ids in that order."""
        sids = []
        with self.store.connect() as db:
            for i, sender in enumerate(senders):
                sid = f'fu-batch-{i}'
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,status) VALUES(?,?,?,?,'[]','[]',?,'prepared')",
                           (sid, 'k' + sid, 'Follow up on Acme pilot', 'No reply for 4 days.', NOW))
                db.execute('INSERT INTO follow_up_cards(suggestion_id,project_id,board_id,grouped,n,of_max,channel,after_event,after_at,created_at) '
                           'VALUES(?,?,?,1,1,3,?,?,?,?)', (sid, self.acme, self.board, kind, 1000 + i, '2026-10-13T09:00:00+00:00', NOW))
                sids.append(sid)
        for sid, sender in zip(sids, senders):
            extra = {'from': sender} if kind == 'email' else {'account_id': sender}
            self.prepared(sid, kind=kind, body='Hi, a short follow-up ' + sid, **extra)
            self.assertEqual(self.store.confirm_action(sid, 'r-' + sid[:6], 'tap-' + sid, 'dashboard')['status'], 'queued')
        return sids

    def outbox(self, transport):
        self.mailbox.online = True
        app = self.app()
        return lambda at: (self.at(at), app.action_step(transport))[1]

    def job_states(self):
        with self.store.connect() as db:
            return {r['suggestion_id']: r['status'] for r in db.execute('SELECT suggestion_id,status FROM action_jobs')}

    def progress(self):
        with self.store.connect() as db:
            return follow_ups.progress(db, timeutil.now())

    def test_the_gap_is_random_within_30_to_45_seconds(self):
        self.assertEqual(follow_ups.gap(lambda lo, hi: lo), 30)
        self.assertLessEqual(follow_ups.gap(lambda lo, hi: hi) + follow_ups.SEND_TICK, 45)  # the outbox's tick still lands it in time
        draws = {round(follow_ups.gap(), 3) for _ in range(50)}
        self.assertTrue(all(30 <= d <= 45 for d in draws) and len(draws) > 1)

    def test_one_mailbox_sends_one_every_gap_and_a_single_send_goes_at_once(self):
        transport = FakeOutbox()
        step = self.outbox(transport)
        sids = self.batch('owner@example.com', 'owner@example.com', 'Owner@Example.com')
        with patch.object(follow_ups, 'gap', return_value=40):
            self.assertEqual(step('2026-10-19T09:00:00+00:00'), 'sent')  # the first goes at once: no wait for a single send
            self.assertIsNone(step('2026-10-19T09:00:03+00:00'))  # the next waits its gap: nothing goes, nothing is lost
            self.assertIsNone(step('2026-10-19T09:00:39+00:00'))
            self.assertEqual(self.progress(), [{'group': 'board:%d' % self.board, 'board': 'Alpha testers', 'batch': self.progress()[0]['batch'], 'total': 3, 'done': 1, 'sent': 1, 'going': True,
                                                'held': 0, 'held_new': 0, 'stopped': 0, 'done_at': '2026-10-19T09:01:17+00:00'}])
            self.assertEqual(step('2026-10-19T09:00:40+00:00'), 'sent')
            self.assertIsNone(step('2026-10-19T09:01:10+00:00'))
            self.assertEqual(step('2026-10-19T09:01:20+00:00'), 'sent')
        self.assertEqual([(sid, at[11:19]) for sid, at in transport.sent], [(sids[0], '09:00:00'), (sids[1], '09:00:40'), (sids[2], '09:01:20')])
        self.assertEqual(self.progress()[0], {'group': 'board:%d' % self.board, 'board': 'Alpha testers', 'batch': self.progress()[0]['batch'], 'total': 3, 'done': 3, 'sent': 3, 'going': False,
                                              'held': 0, 'held_new': 0, 'stopped': 0, 'done_at': None})
        self.at('2026-10-19T09:07:00+00:00')
        self.assertEqual(self.progress(), [])  # "Sent 3" stays a few minutes, then goes

    def test_two_mailboxes_go_side_by_side(self):
        transport = FakeOutbox()
        step = self.outbox(transport)
        a1, a2, b1, l1 = self.batch('owner@example.com', 'owner@example.com', 'sales@example.com', 'sales@example.com')[:4]
        with patch.object(follow_ups, 'gap', return_value=35):
            for at in ('09:00:00', '09:00:03', '09:00:06', '09:00:20', '09:00:35', '09:00:38', '09:00:41'):
                step('2026-10-19T' + at + '+00:00')
        sent = [(sid, at[11:19]) for sid, at in transport.sent]
        self.assertEqual(sent, [(a1, '09:00:00'), (b1, '09:00:03'), (a2, '09:00:35'), (l1, '09:00:38')])
        # Never two from one mailbox less than 30 s apart
        for who in ((a1, a2), (b1, l1)):
            times = [dt.datetime.fromisoformat('2026-10-19T' + at) for sid, at in sent if sid in who]
            self.assertGreaterEqual((times[1] - times[0]).total_seconds(), 30)

    def test_other_channels_are_spaced_the_same_way(self):
        transport = FakeOutbox()
        step = self.outbox(transport)
        self.batch('li', 'li', kind='linkedin')
        with patch.object(follow_ups, 'gap', return_value=31):
            step('2026-10-19T09:00:00+00:00')
            self.assertIsNone(step('2026-10-19T09:00:30+00:00'))
            self.assertEqual(step('2026-10-19T09:00:31+00:00'), 'sent')
        self.assertEqual(len(transport.sent), 2)

    def test_a_restart_or_a_kill_mid_send_resumes_with_the_same_spacing_and_never_sends_twice(self):
        transport = FakeOutbox()
        sids = self.batch('owner@example.com', 'owner@example.com', 'owner@example.com', 'owner@example.com')
        with patch.object(follow_ups, 'gap', return_value=40):
            self.outbox(transport)('2026-10-19T09:00:00+00:00')
            # Killed during the second send (kill -9, a crash, a reboot): it was claimed before the provider call
            transport.die = True
            with self.assertRaises(KeyboardInterrupt):
                self.outbox(transport)('2026-10-19T09:00:40+00:00')
            self.assertEqual(self.job_states()[sids[1]], 'sending')
            # Back up, on a fresh service over the same database (an update opens it the same way): straight after the
            # restart nothing goes inside the gap of the claimed one, and the claimed one is only checked, never sent again
            transport.die = False
            self.store = machine_main.Store(self.store.path)
            step = self.outbox(transport)
            self.assertIsNone(step('2026-10-19T09:00:45+00:00'))
            self.assertEqual(step('2026-10-19T09:01:20+00:00'), 'sent')  # the third, one gap after the claimed one
            self.assertEqual(self.progress()[0]['going'], True)
            transport.in_sent_mail = {sids[1]}  # the Sent folder shows it went out before the kill
            step('2026-10-19T09:02:15+00:00')  # the claimed one is checked once its 90 s are up
            self.assertEqual(self.job_states()[sids[1]], 'sent')
            self.assertEqual(step('2026-10-19T09:02:16+00:00'), 'sent')  # the fourth, one gap after the third
        self.assertEqual([sid for sid, _ in transport.sent], [sids[0], sids[2], sids[3]])
        self.assertEqual(transport.attempts[sids[1]], 1)  # tried once, before the kill
        self.assertEqual(self.progress()[0], {'group': 'board:%d' % self.board, 'board': 'Alpha testers', 'batch': self.progress()[0]['batch'], 'total': 4, 'done': 4, 'sent': 4, 'going': False,
                                              'held': 0, 'held_new': 0, 'stopped': 0, 'done_at': None})

    def test_a_claimed_send_with_no_trace_asks_instead_of_sending_twice(self):
        transport = FakeOutbox(die=True)
        sids = self.batch('owner@example.com', 'owner@example.com')
        with patch.object(follow_ups, 'gap', return_value=40):
            with self.assertRaises(KeyboardInterrupt):
                self.outbox(transport)('2026-10-19T09:00:00+00:00')
            transport.die = False
            self.store = machine_main.Store(self.store.path)
            step = self.outbox(transport)
            self.assertIsNone(step('2026-10-19T09:00:30+00:00'))  # the second still waits the gap after the claimed one
            step('2026-10-19T09:01:31+00:00')  # nothing in Sent mail: uncertain, not sent again
            self.assertEqual(self.job_states()[sids[0]], 'uncertain')
            step('2026-10-19T09:01:32+00:00')
        self.assertEqual([sid for sid, _ in transport.sent], [sids[1]])
        self.assertEqual(transport.attempts[sids[0]], 1)
        # The batch isn't stuck on "Sending…": it ended, one sent; the other to-do says it couldn't confirm it
        self.assertEqual(self.progress()[0]['going'], False)
        self.assertEqual(self.progress()[0]['sent'], 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (sids[0],)).fetchone()[0], 'prepared')

    def test_a_failed_send_asks_and_the_rest_of_the_batch_goes_on(self):
        self.turn_on(auto=True)
        transport = FakeOutbox()
        self.app().follow_up_step()
        acme, kim = self.cards()
        self.prepared(acme['suggestion_id'])
        self.prepared(kim['suggestion_id'], to=['kim@other.example'], body='Hi Kim, here is the guide.')
        transport.refuse = {acme['suggestion_id']}
        self.assertEqual(len(self.app().follow_up_send()), 2)  # Send without asking queued both at once
        step = self.outbox(transport)
        with patch.object(follow_ups, 'gap', return_value=40):
            self.assertEqual(step('2026-10-19T09:00:00+00:00'), 'failed')
            self.assertIsNone(step('2026-10-19T09:00:20+00:00'))
            self.assertEqual(step('2026-10-19T09:00:40+00:00'), 'sent')
        self.assertEqual([sid for sid, _ in transport.sent], [kim['suggestion_id']])
        self.assertEqual(self.progress()[0]['sent'], 1)
        self.assertEqual((self.progress()[0]['total'], self.progress()[0]['going']), (2, False))
        # The failed one is a to-do that asks again, with what went wrong
        self.app().follow_up_step()
        with self.store.connect() as db:
            row = db.execute('SELECT s.status,j.error FROM suggestions s JOIN action_jobs j ON j.suggestion_id=s.id WHERE s.id=?', (acme['suggestion_id'],)).fetchone()
        self.assertEqual(row['status'], 'prepared')
        self.assertIn('Nothing was sent', row['error'])
        self.assertEqual({c['project_id']: c['state'] for c in self.cards()}, {self.acme: 'open', self.kim: 'sent'})

    # ------------------------------------------------------------------ Stop sending, and stopped by hand

    def action_status(self, sid):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            return self.store.suggestion_result(row, db).get('action_status')

    def test_stop_sending_keeps_the_rest_as_drafts_and_never_touches_one_going_out(self):
        transport = FakeOutbox()
        step = self.outbox(transport)
        sids = self.batch(*['owner@example.com'] * 5)
        app = self.app()
        with patch.object(follow_ups, 'gap', return_value=40):
            self.assertEqual(step('2026-10-19T09:00:00+00:00'), 'sent')
            with self.store.connect() as db:  # the second is being sent right now (claimed, provider call under way)
                db.execute("UPDATE action_jobs SET status='sending' WHERE suggestion_id=?", (sids[1],))
            batch = self.progress()[0]['batch']
            with self.assertRaisesRegex(ValueError, 'Only the owner'):
                app.action('follow_up_stop', {'batch': batch}, owner_dashboard=False)
            self.assertIn('follow_up_stop', machine_actions.DASHBOARD_ACTIONS)
            self.assertEqual(app.action('follow_up_stop', {'batch': batch}, owner_dashboard=True), {'stopped': 3, 'sent': 1})
            states = self.job_states()
            self.assertEqual([states[s] for s in sids], ['sent', 'sending', 'cancelled', 'cancelled', 'cancelled'])
            # Nothing more goes, also after a restart (a fresh service over the same database)
            self.store = machine_main.Store(self.store.path)
            step = self.outbox(transport)
            for at in ('09:01:00', '09:02:00', '09:03:00'):
                step('2026-10-19T' + at + '+00:00')
        self.assertEqual([sid for sid, _ in transport.sent], [sids[0]])
        p = self.progress()[0]
        self.assertEqual({k: p[k] for k in ('total', 'sent', 'stopped', 'held')}, {'total': 5, 'sent': 1, 'stopped': 3, 'held': 0})
        # The kept ones are drafts to review again: prepared, not a failed send; a new Send queues one again
        with self.store.connect() as db:
            self.assertEqual({db.execute('SELECT status FROM suggestions WHERE id=?', (s,)).fetchone()[0] for s in sids[2:]}, {'prepared'})
        self.assertEqual(self.action_status(sids[2])['status'], 'cancelled')
        self.assertIsNone(self.action_status(sids[2])['error'])
        self.assertEqual(self.send(sids[2], 'again')['status'], 'cancelled')  # the same job, queued again on the new tap
        self.assertEqual(self.job_states()[sids[2]], 'queued')
        with self.assertRaisesRegex(ValueError, 'Nothing left'):
            app.action('follow_up_stop', {'batch': 'nope'}, owner_dashboard=True)

    def test_stopped_by_hand_in_the_outbox_counts_as_a_stop(self):
        sids = self.batch('owner@example.com', 'owner@example.com', 'owner@example.com')
        with self.store.connect() as db:  # what the owner did by hand: blocked, 'Stopped by you'
            db.execute("UPDATE action_jobs SET status='blocked',error='Stopped by you' WHERE suggestion_id IN (?,?)", (sids[1], sids[2]))
            db.execute("UPDATE action_jobs SET status='sent' WHERE suggestion_id=?", (sids[0],))
        self.assertEqual(self.action_status(sids[1])['status'], 'cancelled')  # not shown as a failed send
        p = self.progress()[0]
        self.assertEqual((p['stopped'], p['sent'], p['going'], p['held']), (2, 1, False, 0))
        with self.store.connect() as db:
            follow_ups.settle(db, timeutil.now())
        self.assertEqual(self.job_states()[sids[1]], 'cancelled')
        self.assertEqual(self.progress()[0]['stopped'], 2)

    # ------------------------------------------------------------------ Pause and Resume

    def pause(self, paused=True, scope='board', ref=None, **args):
        return self.app().action('follow_up_pause', {'scope': scope, 'id': ref or self.board, 'paused': paused, **args}, owner_dashboard=True)

    def states(self):
        with self.store.connect() as db:
            return {x['project']['id']: x['state'] for x in follow_ups.plan(db, timeutil.now(), {'email'}, self.app().follow_up_mine(), None, self.app().follow_up_work())}

    def test_pause_is_the_owners_and_only_where_follow_ups_are_on(self):
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app().action('follow_up_pause', {'scope': 'board', 'id': self.board, 'paused': True}, owner_dashboard=False)
        self.assertIn('follow_up_pause', machine_actions.DASHBOARD_ACTIONS)
        self.assertIn('follow_up_pause', machine_actions.OWNER_ACTIONS)  # so the assistant CLI refuses it (cli.call), like every owner decision
        with self.assertRaisesRegex(ValueError, 'Follow-ups are off here'):
            self.pause()
        self.turn_on()
        with self.assertRaisesRegex(ValueError, 'in the future'):
            self.pause(until='2026-10-18')
        panel = self.pause(until='2026-10-25')
        self.assertEqual((panel['pause']['scope'], panel['pause']['until'][:10]), ('board', '2026-10-25'))
        # A project on that board shows its board's pause; the board resumes it
        project = self.app().action('follow_up_settings', {'scope': 'project', 'id': 'project:%d' % self.kim}, owner_dashboard=True)
        self.assertEqual(project['pause']['scope'], 'board')
        self.assertIsNone(self.pause(False)['pause'])
        # Turned off while paused: the pause ends with it, so turning them on again doesn't find them paused
        self.pause()
        self.assertIsNone(self.turn_on(on=False)['pause'])
        self.assertIsNone(self.turn_on()['pause'])

    def test_a_pause_keeps_open_to_dos_open_and_drafts_and_sends_nothing(self):
        self.turn_on(auto=True)
        self.assertEqual(self.app().follow_up_step()['drafted'], 2)
        acme, kim = self.cards()
        self.pause()
        self.prepared(acme['suggestion_id'])
        for _ in range(2):
            self.app().follow_up_step()  # settle runs: nothing closes for the pause
        self.assertEqual([(c['state'], c['why']) for c in self.cards()], [('open', None), ('open', None)])
        self.assertEqual(self.jobs(), [])  # Send without asking waits too
        self.assertEqual(self.states(), {self.acme: 'open', self.kim: 'open'})
        with self.store.connect() as db:
            self.assertEqual(set(follow_ups.paused_ids(db, timeutil.now())), {acme['suggestion_id'], kim['suggestion_id']})  # no background preparation
        # A hard fact still closes one: they replied
        self.store.commit_page('work', {}, [msg('in3', '2026-10-19T08:30:00+00:00')])
        with self.store.connect() as db:
            graph.label(db, [db.execute("SELECT id FROM events WHERE source_id='in3'").fetchone()[0]], 'Acme pilot', 'review', NOW)
        self.app().follow_up_step()
        self.assertEqual([(c['state'], c['why']) for c in self.cards()], [('stopped', 'replied'), ('open', None)])
        # Resumed: Send without asking goes on
        self.pause(False)
        self.prepared(kim['suggestion_id'], to=['kim@other.example'])
        self.app().follow_up_step()
        self.assertEqual([j['source'] for j in self.jobs()], ['auto_follow_up'])

    def test_nothing_new_is_drafted_while_paused_and_resume_spaces_out_what_is_due(self):
        self.turn_on()
        self.pause()
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.assertEqual(self.states(), {self.acme: 'paused', self.kim: 'paused'})
        with self.store.connect() as db:
            boards = graph.boards(db, timeutil.now())
            self.app().follow_up_annotate(db, boards)
        self.assertEqual(boards[0]['follow_ups']['pause']['scope'], 'board')
        self.assertEqual({p['follow_up']['state'] for p in boards[0]['projects']}, {'paused'})
        # Three weeks later: without the pause both would be left alone as stale; the paused time doesn't count
        self.at('2026-11-09T09:00:00+00:00')
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.pause(False)
        self.assertEqual(self.states(), {self.acme: 'due', self.kim: 'due'})
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)  # one at a time after a resume, not both at once
        self.at('2026-11-09T09:05:00+00:00')
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.at('2026-11-09T09:21:00+00:00')
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)
        self.assertEqual(len(self.cards()), 2)

    def test_a_pause_until_a_date_resumes_by_itself(self):
        self.turn_on()
        self.pause(until='2026-10-21T09:00:00+00:00')
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.at('2026-10-21T09:00:00+00:00')
        with self.store.connect() as db:
            p = db.execute('SELECT * FROM projects WHERE id=?', (self.acme,)).fetchone()
            self.assertIsNone(follow_ups.paused(db, p, timeutil.now()))
            self.assertEqual(follow_ups.resumed_at(db, p, timeutil.now())[2].isoformat(), '2026-10-21T09:00:00+00:00')
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)

    def test_a_project_pause_holds_only_that_project(self):
        self.turn_on()
        self.pause(scope='project', ref='project:%d' % self.kim)
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)
        self.assertEqual([c['project_id'] for c in self.cards()], [self.acme])
        self.assertEqual(self.states()[self.kim], 'paused')

    def test_a_pause_holds_a_queued_batch_and_a_send_given_during_it_goes(self):
        transport = FakeOutbox()
        step = self.outbox(transport)
        self.turn_on()
        self.at('2026-10-19T08:59:00+00:00')
        sids = self.batch('owner@example.com', 'sales@example.com')  # Send all checked, a minute before the pause
        self.at(NOW)
        self.pause()
        self.assertIsNone(step('2026-10-19T09:00:00+00:00'))
        self.assertIsNone(step('2026-10-19T09:01:05+00:00'))
        self.assertEqual(transport.sent, [])
        self.assertEqual(set(self.job_states().values()), {'queued'})
        self.assertTrue(self.progress()[0]['paused'])
        # The owner's own Send during the pause is theirs: it goes
        with self.store.connect() as db:
            sid = 'fu-batch-during'
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,status) VALUES(?,?,?,?,'[]','[]',?,'prepared')",
                       (sid, 'k' + sid, 'Follow up on Kim trial', 'No reply.', NOW))
            db.execute('INSERT INTO follow_up_cards(suggestion_id,project_id,board_id,grouped,n,of_max,channel,after_event,after_at,created_at) '
                       "VALUES(?,?,?,1,1,3,'email',2000,'2026-10-14T09:00:00+00:00',?)", (sid, self.kim, self.board, NOW))
        self.prepared(sid, body='Hi Kim, one short question.', **{'from': 'third@example.com'})
        self.at('2026-10-19T09:02:00+00:00')
        self.store.confirm_action(sid, 'r-' + sid[:6], 'tap-during', 'dashboard')
        self.assertEqual(step('2026-10-19T09:02:00+00:00'), 'sent')
        self.assertEqual([x[0] for x in transport.sent], [sid])
        # Resumed: the rest of the batch goes, spaced as before
        self.at('2026-10-19T09:03:00+00:00')
        self.pause(False)
        for at in ('09:04:10', '09:04:13', '09:04:16'):
            step('2026-10-19T' + at + '+00:00')
        self.assertEqual(sorted(x[0] for x in transport.sent), sorted([sid, *sids]))

    def test_a_skipped_follow_up_can_be_brought_back_while_it_is_the_latest(self):
        self.turn_on()
        self.app().follow_up_step()
        acme = self.cards()[0]['suggestion_id']
        self.prepared(acme)
        self.store.decide(acme, 'reject', '', 'skip-1', 'dashboard')  # Skip, final when the review closed
        app = self.app()
        app.follow_up_step()
        self.assertEqual(self.cards()[0]['state'], 'skipped')
        with self.store.connect() as db:
            self.assertEqual(follow_ups.activity(db, self.acme)[0]['back'], acme)
            self.assertTrue(follow_ups.cards_view(db, [acme])[acme]['back'])
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            app.action('follow_up_bring_back', {'id': acme}, owner_dashboard=False)
        self.assertIn('follow_up_bring_back', machine_actions.DASHBOARD_ACTIONS)
        self.assertEqual(app.action('follow_up_bring_back', {'id': acme}, owner_dashboard=True), {'id': acme, 'status': 'prepared'})
        card = self.cards()[0]
        self.assertEqual((card['state'], card['status']), ('open', 'prepared'))
        with self.store.connect() as db:
            self.assertNotIn('back', follow_ups.activity(db, self.acme)[0])
            draft = json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (acme,)).fetchone()[0])
        self.assertEqual(draft['body'], 'Hi Sam, here is the case study I mentioned.')  # the same draft, to review again
        # Once a newer follow-up came, the old one stays skipped
        self.store.decide(acme, 'reject', '', 'skip-2', 'dashboard')
        app.follow_up_step()
        with self.store.connect() as db:
            db.execute("INSERT INTO follow_up_cards(suggestion_id,project_id,board_id,grouped,n,of_max,channel,after_event,after_at,created_at) "
                       "SELECT 'newer',project_id,board_id,grouped,2,of_max,channel,after_event+1,after_at,? FROM follow_up_cards WHERE suggestion_id=?",
                       ('2026-10-30T09:00:00+00:00', acme))
            self.assertFalse(follow_ups.can_bring_back(db, acme))
        with self.assertRaisesRegex(ValueError, 'can’t come back'):
            app.action('follow_up_bring_back', {'id': acme}, owner_dashboard=True)

    # ------------------------------------------------------------------ nothing new since the draft: checked right before it goes

    def drafted(self, auto=False):
        """Both projects' follow-ups drafted (their basis kept) and prepared: Acme on thread t1, Kim on t2."""
        self.turn_on(auto=auto)
        self.app().follow_up_step()
        acme, kim = self.cards()
        self.prepared(acme['suggestion_id'], thread_id='t1')
        self.prepared(kim['suggestion_id'], to=['kim@other.example'], body='Hi Kim, here is the guide.', thread_id='t2')
        return acme['suggestion_id'], kim['suggestion_id']

    def send(self, sid, approval='tap'):
        return self.store.confirm_action(sid, 'r-' + sid[:6], approval + '-' + sid, 'dashboard')

    def collect(self, source_id, at, mine, thread='t1', project='Acme pilot', who='sam@client.example'):
        """A message the mailbox sync brings in (into the project, as a review labels it)."""
        self.store.commit_page('work', {}, [msg(source_id, at, mine=mine, thread=thread, who=who)])
        with self.store.connect() as db:
            graph.label(db, [db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]], project, 'review', NOW)

    def hold_of(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT j.status,j.error,h.why,s.status card FROM action_jobs j JOIN suggestions s ON s.id=j.suggestion_id '
                                   'LEFT JOIN follow_up_holds h ON h.job_id=j.id WHERE j.suggestion_id=?', (sid,)).fetchone())

    def test_each_draft_keeps_what_it_was_written_against(self):
        acme, _ = self.drafted()
        with self.store.connect() as db:
            card, found = follow_ups.basis_of(db, acme)
        email = found['channels']['email']
        self.assertEqual((found['id'], found['at']), (self.ev['out1'], '2026-10-13T09:00:00+00:00'))
        self.assertEqual((email['source_id'], email['thread_id'], email['account_id'], email['seen']), ('out1', 't1', 'work', ['in1', 'out1']))
        self.assertEqual(found['id'], card['after_event'])

    def test_an_owner_send_in_between_holds_it_and_counts_as_that_round(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        # The owner wrote in Gmail itself (or another app) after the draft: only the fresh read knows so far
        self.mailbox.add('t1', 'phone1', '2026-10-19T08:30:00+00:00', mine=True)
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(transport.sent, [])
        self.assertEqual(self.hold_of(acme), {'status': 'blocked', 'error': 'Not sent: new message in the thread.', 'why': 'changed', 'card': 'prepared'})
        # Once the sync brings it in, it counts as that round: this to-do closes and the next follow-up waits from it
        self.collect('phone1', '2026-10-19T08:30:00+00:00', mine=True)
        self.app().follow_up_step()
        card = [c for c in self.cards() if c['project_id'] == self.acme][0]
        self.assertEqual((card['state'], card['why']), ('stopped', 'handled'))
        with self.store.connect() as db:
            item = [x for x in follow_ups.plan(db, timeutil.now(), {'email'}) if x['project']['id'] == self.acme][0]
        self.assertEqual((item['state'], item['n'], item['after_at'], item['next_at']),
                         ('waiting', 2, '2026-10-19T08:30:00+00:00', '2026-10-22T08:30:00+00:00'))

    def test_an_owner_send_already_collected_closes_it_at_once(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.collect('phone1', '2026-10-19T08:30:00+00:00', mine=True)
        self.mailbox.add('t1', 'phone1', '2026-10-19T08:30:00+00:00', mine=True)
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(transport.sent, [])
        self.assertEqual({c['project_id']: (c['state'], c['why']) for c in self.cards()}[self.acme], ('stopped', 'handled'))

    def batch_with_one_found_done(self):
        """A board's batch: Kim's follow-up went out in Kim's thread, and Acme's preparation said Acme's was done
        already, with no newer message in Acme's own thread."""
        acme, kim = self.drafted()
        self.collect('kim-follow-up', '2026-10-19T08:30:00+00:00', mine=True, thread='t2', project='Kim trial', who='kim@other.example')
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET next_action=NULL,outcome=? WHERE id=?', (json.dumps({'state': 'already_done'}), acme))
        return acme, kim

    def test_found_done_closes_only_on_a_newer_message_in_its_own_conversation(self):
        acme, kim = self.batch_with_one_found_done()
        lines = self.app().follow_up_lines(acme)
        self.assertIn('Only when a newer message in this same conversation shows', lines)
        self.assertIn('Other projects, threads and follow-ups never count', lines)
        self.app().follow_up_step()
        cards = {c['suggestion_id']: c for c in self.cards()}
        self.assertEqual((cards[acme]['state'], cards[acme]['status']), ('open', 'prepared'))  # the other follow-up's send never counts
        self.assertEqual((cards[kim]['state'], cards[kim]['why']), ('stopped', 'handled'))  # Kim's own thread has the owner's newer email
        # The owner's newer email in Acme's own thread (not labeled into the project yet) does count
        self.store.commit_page('work', {}, [msg('acme-own', '2026-10-19T09:00:00+00:00', mine=True)])
        self.app().follow_up_step()
        cards = {c['suggestion_id']: c for c in self.cards()}
        self.assertEqual((cards[acme]['state'], cards[acme]['why'], cards[acme]['status']), ('stopped', 'handled', 'rejected'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT feedback FROM decisions WHERE id=?', ('follow-up-handled:' + acme,)).fetchone()[0],
                             follow_ups.WHY['handled'])

    def test_found_done_with_their_reply_in_its_own_conversation_closes_as_replied(self):
        acme, _ = self.batch_with_one_found_done()
        self.store.commit_page('work', {}, [msg('acme-reply', '2026-10-19T09:00:00+00:00')])
        self.app().follow_up_step()
        self.assertEqual({c['suggestion_id']: (c['state'], c['why']) for c in self.cards()}[acme], ('stopped', 'replied'))

    def test_one_an_earlier_version_closed_as_handled_on_its_preparation_alone_opens_again(self):
        acme, kim = self.batch_with_one_found_done()
        with self.store.connect() as db:
            follow_ups.close(db, acme, 'handled', NOW)  # what an earlier version did: "Someone already followed up"
            db.execute("UPDATE preparations SET status='done'")
        app = self.app()
        app.follow_up_step()
        cards = {c['suggestion_id']: c for c in self.cards()}
        self.assertEqual((cards[acme]['state'], cards[acme]['why'], cards[acme]['status'], cards[acme]['early']), ('open', None, 'accepted', 1))
        self.assertEqual((cards[kim]['state'], cards[kim]['why']), ('stopped', 'handled'))  # a real one stays closed
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (acme,)).fetchone()[0], 'queued')
            db.execute("UPDATE preparations SET status='done'")
        app.follow_up_step()  # once: nothing left to repair
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND choice='prepare_ahead'", (acme,)).fetchone()[0], 2)

    def test_a_reply_in_between_holds_it_and_ends_the_follow_up(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.collect('in3', '2026-10-19T08:45:00+00:00', mine=False)  # Sam replied (collected; the thread shows it too)
        self.mailbox.add('t1', 'in3', '2026-10-19T08:45:00+00:00', mine=False)
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(transport.sent, [])
        self.assertEqual({c['project_id']: (c['state'], c['why']) for c in self.cards()}[self.acme], ('stopped', 'replied'))

    def test_a_reply_only_the_fresh_read_shows_holds_it_too(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.mailbox.add('t1', 'in3', '2026-10-19T08:58:00+00:00', mine=False)  # not synced yet
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(transport.sent, [])
        with self.store.connect() as db:
            news = json.loads(db.execute('SELECT news FROM follow_up_holds').fetchone()[0])
        self.assertEqual(follow_ups.news_kind(news), 'reply')

    def test_a_teammate_or_anyone_else_in_the_thread_holds_it(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.mailbox.add('t1', 'mate1', '2026-10-19T08:50:00+00:00', mine=False, who='Alex <alex@example.org>')
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(transport.sent, [])

    def test_a_held_send_shows_the_new_message_on_the_to_do(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.store.commit_page('work', {}, [{**msg('in3', '2026-10-19T08:45:00+00:00', who='Sam Rivera <sam@client.example>'),
                                             'body': 'Thanks! We start   Monday.\n\nCould you send the slides first? ' + 'More words. ' * 30}])
        with self.store.connect() as db:
            event_id = db.execute("SELECT id FROM events WHERE source_id='in3'").fetchone()[0]
            graph.label(db, [event_id], 'Acme pilot', 'review', NOW)
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        held = self.action_status(acme)['held_by']
        self.assertEqual((held['event_id'], held['from'], held['at'], held['mine']), (event_id, 'Sam Rivera', '2026-10-19T08:45:00+00:00', False))
        self.assertTrue(held['snippet'].startswith('Thanks! We start Monday. Could you send the slides first?'))
        self.assertLessEqual(len(held['snippet']), follow_ups.SNIPPET + 1)
        self.assertTrue(held['snippet'].endswith('…'))

    def test_a_held_send_shows_a_message_only_the_fresh_read_found(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.mailbox.add('t1', 'in3', '2026-10-19T08:58:00+00:00', mine=False, who='Sam Rivera <sam@client.example>')  # not synced yet
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(self.action_status(acme)['held_by'], {'event_id': None, 'from': 'Sam Rivera', 'mine': False,
                                                               'at': '2026-10-19T08:58:00+00:00', 'snippet': ''})
        self.collect('in3', '2026-10-19T08:58:00+00:00', mine=False)  # once synced, Read it opens it
        with self.store.connect() as db:
            event_id = db.execute("SELECT id FROM events WHERE source_id='in3'").fetchone()[0]
        self.assertEqual(self.action_status(acme)['held_by']['event_id'], event_id)

    def test_a_to_do_drafted_again_after_its_follow_up_went_isnt_held_by_what_it_answers(self):
        """Sent, then the reply reopened the to-do and it was drafted again for that reply (a new email to someone else):
        neither its own sent copy nor the reply it answers is a new message for the new draft."""
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'sent')
        with self.store.connect() as db:
            sent_as = db.execute("SELECT message_id FROM action_jobs WHERE suggestion_id=? AND status='sent'", (acme,)).fetchone()[0]
        self.collect(sent_as, '2026-10-19T09:00:00+00:00', mine=True)  # the sync brings in its own sent copy
        self.collect('in3', '2026-10-19T09:30:00+00:00', mine=False)  # Sam answers: write to Robin instead
        self.at('2026-10-19T10:00:00+00:00')
        with self.store.connect() as db:  # the reply reopens the to-do and it's drafted again (a new preparation)
            self.store.queue_preparation(db, acme, 'update-1')
        self.prepared(acme, to=['robin@client.example'], body='Hi Robin, Sam pointed me to you.', revision='r2-' + acme[:6])
        self.assertEqual(self.store.confirm_action(acme, 'r2-' + acme[:6], 'tap2-' + acme, 'dashboard')['status'], 'queued')
        self.assertEqual(self.outbox(transport)('2026-10-19T10:05:00+00:00'), 'sent')
        self.assertEqual([sid for sid, _ in transport.sent], [acme, acme])
        # A message after that new draft still holds it
        self.collect('in4', '2026-10-19T10:10:00+00:00', mine=False)
        self.prepared(acme, to=['robin@client.example'], body='Hi Robin, one more thing.', revision='r3-' + acme[:6])
        self.store.confirm_action(acme, 'r3-' + acme[:6], 'tap3-' + acme, 'dashboard')
        self.assertEqual(self.outbox(transport)('2026-10-19T10:15:00+00:00'), 'held')

    def test_a_failed_read_doesnt_send_and_a_new_send_checks_again(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.send(acme)
        self.mailbox.fail = True  # offline, or signed out
        self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        self.assertEqual(transport.sent, [])
        self.assertEqual(self.hold_of(acme), {'status': 'blocked', 'error': 'Couldn’t check the thread, try again.', 'why': 'unchecked', 'card': 'prepared'})
        self.assertEqual({c['project_id']: c['state'] for c in self.cards()}[self.acme], 'open')  # still ready
        self.assertIsNone(self.outbox(transport)('2026-10-19T09:00:03+00:00'))  # nothing goes by itself
        self.mailbox.fail = False
        self.assertEqual(self.send(acme, 'again')['status'], 'blocked')  # the owner's new Send queues it again...
        self.assertEqual(self.outbox(transport)('2026-10-19T09:01:00+00:00'), 'sent')  # ...checked again, and it goes
        self.assertEqual([sid for sid, _ in transport.sent], [acme])
        self.assertEqual(self.hold_of(acme)['why'], None)

    def test_whatsapp_reads_the_chat_and_a_failed_read_holds_it(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.prepared(acme, kind='whatsapp', account_id='wa', chat_id='3247@s.whatsapp.net', body='Hi Sam, a short follow-up.')
        self.send(acme)
        rows = [{'MsgID': 'w1', 'Timestamp': '2026-10-12T09:00:00Z', 'FromMe': True}]
        with patch.object(machine_main.App, 'follow_up_chat', return_value=rows + [{'MsgID': 'w2', 'Timestamp': '2026-10-19T08:00:00Z', 'FromMe': False}]) as chat:
            self.assertEqual(self.outbox(transport)('2026-10-19T09:00:00+00:00'), 'held')
        chat.assert_called_once()
        self.assertEqual(self.hold_of(acme)['why'], 'changed')  # their new message in the chat holds it, not a failed read
        self.send(acme, 'again')
        with patch.object(machine_main.App, 'follow_up_chat', side_effect=ValueError('I couldn’t reach WhatsApp on this computer.')) as chat:
            self.assertEqual(self.outbox(transport)('2026-10-19T09:01:00+00:00'), 'held')
        chat.assert_called_once()
        self.assertEqual(self.hold_of(acme)['why'], 'unchecked')
        self.send(acme, 'third')
        with patch.object(machine_main.App, 'follow_up_chat', return_value=rows):
            self.assertEqual(self.outbox(transport)('2026-10-19T09:02:00+00:00'), 'sent')
        self.assertEqual(len(transport.sent), 1)

    def test_send_all_skips_the_changed_ones_and_sends_the_rest(self):
        transport = FakeOutbox()
        acme, kim = self.drafted()
        self.send(acme), self.send(kim)  # Send all checked: one confirm each
        self.mailbox.add('t2', 'kim-in', '2026-10-19T08:40:00+00:00', mine=False, who='kim@other.example')
        step = self.outbox(transport)
        with patch.object(follow_ups, 'gap', return_value=40):
            results = [step('2026-10-19T09:00:00+00:00'), step('2026-10-19T09:00:40+00:00')]
        self.assertEqual(sorted(results), ['held', 'sent'])
        self.assertEqual([sid for sid, _ in transport.sent], [acme])
        self.assertEqual(self.job_states(), {acme: 'sent', kim: 'blocked'})
        self.assertEqual({k: self.progress()[0][k] for k in ('total', 'sent', 'held', 'held_new', 'going')},
                         {'total': 2, 'sent': 1, 'held': 1, 'held_new': 1, 'going': False})  # "Sent 1 · 1 held (new message)"

    def test_send_without_asking_is_checked_too_and_never_retried_by_itself(self):
        transport = FakeOutbox()
        acme, kim = self.drafted(auto=True)
        self.assertEqual(len(self.app().follow_up_send()), 2)
        self.mailbox.add('t1', 'phone1', '2026-10-19T08:30:00+00:00', mine=True)
        step = self.outbox(transport)
        with patch.object(follow_ups, 'gap', return_value=40):
            step('2026-10-19T09:00:00+00:00'), step('2026-10-19T09:00:40+00:00')
        self.assertEqual([sid for sid, _ in transport.sent], [kim])
        self.assertEqual(self.app().follow_up_send(), [])  # the held one now waits for the owner
        self.assertEqual(self.job_states()[acme], 'blocked')

    def test_a_double_submit_or_a_retry_after_a_restart_sends_once(self):
        transport = FakeOutbox()
        acme, _ = self.drafted()
        self.assertEqual(self.send(acme)['status'], 'queued')
        self.assertTrue(self.send(acme)['duplicate'])  # the same tap twice
        self.assertTrue(self.send(acme, 'other')['duplicate'])  # a second tap while it's queued
        self.store = machine_main.Store(self.store.path)  # a restart
        self.assertTrue(self.send(acme, 'after-restart')['duplicate'])
        self.assertEqual(len(self.jobs()), 1)
        step = self.outbox(transport)
        self.assertEqual(step('2026-10-19T09:00:00+00:00'), 'sent')
        self.assertIsNone(step('2026-10-19T09:00:50+00:00'))
        self.assertTrue(self.send(acme, 'late')['duplicate'])
        self.assertIsNone(step('2026-10-19T09:01:40+00:00'))
        self.assertEqual(transport.attempts, {acme: 1})
        # A held one: the same tap again doesn't queue it twice either
        _, kim = self.cards()[0]['suggestion_id'], self.cards()[1]['suggestion_id']
        self.send(kim)
        self.mailbox.add('t2', 'kim-in', '2026-10-19T09:02:00+00:00', mine=False, who='kim@other.example')
        self.assertEqual(step('2026-10-19T09:03:00+00:00'), 'held')
        self.assertTrue(self.send(kim)['duplicate'])
        self.assertEqual(self.job_states()[kim], 'blocked')
        self.assertIsNone(step('2026-10-19T09:04:00+00:00'))
        self.assertEqual(transport.attempts, {acme: 1})

    def test_reading_what_is_new_in_a_thread_or_chat(self):
        head = lambda i, at, who, labels=(): {'id': i, 'internalDate': str(int(follow_ups.parse(at).timestamp() * 1000)), 'labelIds': list(labels),
                                              'payload': {'headers': [{'name': 'From', 'value': who}]}}
        base = {'at': '2026-10-13T09:00:00+00:00', 'source_id': 'out1', 'seen': ['in1', 'out1']}
        thread = {'messages': [head('in1', '2026-10-08T09:00:00+00:00', 'sam@client.example'), head('out1', '2026-10-13T09:00:01+00:00', 'Me <owner@example.com>'),
                               head('d1', '2026-10-14T09:00:00+00:00', 'owner@example.com', ['DRAFT'])]}
        self.assertEqual(follow_ups.thread_since(thread, base, {'owner@example.com'}), [])  # its own message a second off, a draft: nothing new
        thread['messages'].append(head('n1', '2026-10-15T09:00:00+00:00', 'Me <owner@example.com>'))
        self.assertEqual(follow_ups.news_kind(follow_ups.thread_since(thread, base, {'owner@example.com'})), 'own')
        thread['messages'].append(head('n2', '2026-10-16T09:00:00+00:00', 'Sam <sam@client.example>'))
        self.assertEqual(follow_ups.news_kind(follow_ups.thread_since(thread, base, {'owner@example.com'})), 'reply')
        chat = {'at': '2026-10-13T09:00:00+00:00', 'source_id': 'whatsapp:w1', 'seen': ['whatsapp:w1']}
        self.assertEqual(follow_ups.chat_since([{'MsgID': 'w1', 'Timestamp': '2026-10-13T09:00:00Z', 'FromMe': True}], chat), [])
        self.assertEqual(follow_ups.news_kind(follow_ups.chat_since([{'MsgID': 'w2', 'Timestamp': '2026-10-14T09:00:00Z', 'FromMe': True}], chat)), 'own')
        self.assertIsNone(follow_ups.news_kind([]))

    # ------------------------------------------------------------------ Only on work days

    def test_nothing_is_drafted_on_a_day_off_and_it_comes_the_next_work_morning(self):
        panel = self.turn_on()
        self.assertTrue(panel['workdays_default'])  # a board is Work: on unless the owner says otherwise
        self.assertIsNone(panel['settings']['workdays'])
        self.at('2026-10-24T09:00:00+00:00')  # Saturday
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        self.assertEqual(self.cards(), [])  # no to-do on the weekend
        self.assertEqual(self.states(), {self.acme: 'waiting', self.kim: 'waiting'})
        with self.store.connect() as db:
            boards = graph.boards(db, timeutil.now())
            self.app().follow_up_annotate(db, boards)
        self.assertEqual(boards[0]['follow_ups']['next_at'], '2026-10-26T07:00:00+00:00')  # "Follow-ups on, next Mon"
        self.at('2026-10-25T20:00:00+00:00')  # Sunday evening
        self.assertEqual(self.app().follow_up_step()['drafted'], 0)
        # Monday at the start of the owner's hours (08:00 in Brussels), within the usual pacing: one pass, at most `limit`
        self.at('2026-10-26T07:00:00+00:00')
        self.assertEqual(self.app().follow_up_step(limit=1)['drafted'], 1)
        self.assertEqual(self.app().follow_up_step()['drafted'], 1)

    def test_turned_off_it_drafts_on_any_day(self):
        self.turn_on(workdays=False)
        self.at('2026-10-24T09:00:00+00:00')  # Saturday
        self.assertEqual(self.app().follow_up_step()['drafted'], 2)

    def test_send_without_asking_waits_for_a_work_day_and_the_owners_send_goes(self):
        self.turn_on(auto=True)
        self.app().follow_up_step()
        acme, kim = self.cards()
        self.prepared(acme['suggestion_id'])
        self.at('2026-10-24T09:00:00+00:00')  # Saturday
        self.app().follow_up_step()
        self.assertEqual(self.jobs(), [])
        self.at('2026-10-26T07:30:00+00:00')  # Monday
        self.app().follow_up_step()
        self.assertEqual([j['source'] for j in self.jobs()], ['auto_follow_up'])
        # One queued before the weekend waits in the outbox; a Send the owner gives goes on any day
        self.at('2026-10-31T09:00:00+00:00')  # Saturday
        draft = self.prepared(kim['suggestion_id'], body='Hi Kim, a short note on the trial.', to=['kim@other.example'])
        self.store.confirm_action(kim['suggestion_id'], draft['revision'], 'tap', 'dashboard')
        with self.store.connect() as db:
            jobs = {r['source']: r['id'] for r in db.execute('SELECT id,source FROM action_jobs')}
            work = self.app().follow_up_work()
            self.assertEqual(follow_ups.off_day_send(db, jobs['auto_follow_up'], timeutil.now(), work), '2026-11-02T07:00:00+00:00')
            self.assertIsNone(follow_ups.off_day_send(db, jobs['dashboard'], timeutil.now(), work))
            self.at('2026-11-02T07:00:00+00:00')
            self.assertIsNone(follow_ups.off_day_send(db, jobs['auto_follow_up'], timeutil.now(), work))

    def test_a_public_holiday_on_a_calendar_they_follow_waits_for_the_next_work_day(self):
        self.turn_on(auto=True)
        calendar = {'id': 'cal', 'email': 'owner@example.com', 'service': 'calendar', 'transport': 'gog', 'boundary': 'work:Example'}
        asked, down = [], []

        def read(config, account, api, version, method, params, scope):
            asked.append(params.get('calendarId') or method)
            if down:
                raise sources.SourceError('offline')
            if method == 'calendar.calendarList.list':
                return {'items': [{'id': 'owner@example.com', 'primary': True}, {'id': 'team@group.calendar.google.com'},
                                  {'id': 'nl.be#holiday@group.v.calendar.google.com'}]}
            return {'items': [{'start': {'date': '2026-10-26'}, 'end': {'date': '2026-10-27'}, 'description': 'Public holiday'}]}

        app = lambda: self.app(accounts=[GMAIL, calendar])  # noqa: E731 - each one as after a restart: it reads again
        with patch('machine.app.follow_ups.gog_read', side_effect=read):
            self.at('2026-10-23T09:00:00+00:00')
            app().follow_up_step()
            self.assertEqual(asked, ['calendar.calendarList.list', 'en.be#holiday@group.v.calendar.google.com'])
            for card in self.cards():
                self.prepared(card['suggestion_id'])
            down.append(True)  # Google can't be read on the day itself: what was known stays
            self.at('2026-10-26T09:00:00+00:00')  # Monday, the holiday
            app().follow_up_step()
            self.assertEqual(self.jobs(), [])
            self.at('2026-10-27T09:00:00+00:00')
            app().follow_up_step()
            self.assertTrue(self.jobs())

    def test_the_owners_work_days_decide(self):
        self.turn_on()
        with patch.dict(timeutil.WORK_HOURS, {'days': [7, 1, 2, 3, 4], 'start': '10:00'}):
            self.at('2026-10-23T09:00:00+00:00')  # Friday: a day off for them
            self.assertEqual(self.app().follow_up_step()['drafted'], 0)
            self.at('2026-10-25T08:59:00+00:00')  # Sunday 09:59 in Brussels
            self.assertEqual(self.app().follow_up_step()['drafted'], 0)
            self.at('2026-10-25T09:00:00+00:00')  # Sunday 10:00, their first work day
            self.assertEqual(self.app().follow_up_step()['drafted'], 2)

    def test_a_personal_project_follows_up_any_day_unless_set(self):
        home = {'id': 'home', 'email': 'me@home.example', 'service': 'gmail', 'transport': 'gog', 'boundary': 'personal:Home'}
        self.store.commit_page('home', {}, [{**msg('h1', '2026-10-15T09:00:00+00:00', who='lee@friends.example', thread='h', title='Garden'), 'account_id': 'home'},
                                            {**msg('h2', '2026-10-20T09:00:00+00:00', mine=True, who='lee@friends.example', thread='h', title='Garden'),
                                             'account_id': 'home'}])
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id IN ('h1','h2')")]
            garden = graph.label(db, ids, 'Garden plans', 'review', NOW)
        app = lambda: self.app(accounts=[GMAIL, home])
        panel = app().action('follow_up_save', {'scope': 'project', 'id': garden, 'settings': {'on': True}}, owner_dashboard=True)
        self.assertFalse(panel['workdays_default'])  # Personal: off unless the owner turns it on
        board = app().action('follow_up_settings', {'scope': 'project', 'id': 'project:%d' % self.kim}, owner_dashboard=True)
        self.assertTrue(board['workdays_default'])  # on a board: Work
        self.at('2026-10-24T09:00:00+00:00')  # Saturday
        work = app().follow_up_work()
        with self.store.connect() as db:
            self.assertEqual({x['project']['id']: x['state'] for x in follow_ups.plan(db, timeutil.now(), {'email'}, app().follow_up_mine(), None, work)},
                             {garden: 'due'})
        app().action('follow_up_save', {'scope': 'project', 'id': garden, 'settings': {'on': True, 'workdays': True}}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual({x['project']['id']: x['state'] for x in follow_ups.plan(db, timeutil.now(), {'email'}, app().follow_up_mine(), None, work)},
                             {garden: 'waiting'})
        app().action('follow_up_save', {'scope': 'project', 'id': garden, 'settings': {'on': True}}, owner_dashboard=True)
        self.assertEqual(app().follow_up_step()['drafted'], 1)
        self.assertEqual([c['project_id'] for c in self.cards()], [garden])

    def test_a_project_can_set_its_own_workdays_over_its_board(self):
        self.turn_on()  # the board: Only on work days (Work)
        self.turn_on('project', self.kim, workdays=False)
        self.at('2026-10-24T09:00:00+00:00')  # Saturday
        self.assertEqual(self.states(), {self.acme: 'waiting', self.kim: 'due'})
        # And the other way: the board off for it, a project on; back to the board's setting follows the board
        self.turn_on(workdays=False)
        self.turn_on('project', self.kim, workdays=True)
        self.assertEqual(self.states(), {self.acme: 'due', self.kim: 'waiting'})
        self.app().action('follow_up_save', {'scope': 'project', 'id': 'project:%d' % self.kim, 'settings': {'inherit': True}}, owner_dashboard=True)
        self.assertEqual(self.states(), {self.acme: 'due', self.kim: 'due'})
        self.assertEqual(self.app().follow_up_step()['drafted'], 2)

class FakeMailbox:
    """Gmail threads as the fake source answers them: the collected messages of that thread, plus the ones a test adds
    (sent or received elsewhere, not synced yet). `fail` is a read that doesn't work (offline, signed out)."""

    def __init__(self, test):
        self.test, self.online, self.fail, self.extra, self.reads = test, False, False, {}, 0

    def add(self, thread, source_id, at, mine, who='sam@client.example'):
        self.extra.setdefault(thread, []).append(self.head(source_id, at, 'owner@example.com' if mine else who, ['SENT'] if mine else ['INBOX']))

    @staticmethod
    def head(source_id, at, who, labels):
        return {'id': source_id, 'internalDate': str(int(follow_ups.parse(at).timestamp() * 1000)), 'labelIds': labels,
                'payload': {'headers': [{'name': 'From', 'value': who}]}}

    def read(self, account, thread_id):
        self.reads += 1
        if self.fail:
            raise sources.SourceError('offline')
        with self.test.store.connect() as db:
            rows = db.execute("SELECT source_id,occurred_at,metadata FROM events WHERE json_extract(metadata,'$.thread_id')=?", (thread_id,)).fetchall()
        known = [self.head(r['source_id'], r['occurred_at'], json.loads(r['metadata'])['from'], json.loads(r['metadata'])['labels']) for r in rows]
        ids = {m['id'] for m in known}
        return {'messages': known + [m for m in self.extra.get(thread_id, []) if m['id'] not in ids]}


class FakeOutbox:
    """The outbox's transports, recorded: no live sends. `die` stops the process mid-send (after the claim, like kill -9)."""

    def __init__(self, die=False):
        self.sent, self.attempts, self.refuse, self.in_sent_mail, self.die = [], {}, set(), set(), die

    def preflight(self, action):
        return None

    def send(self, action, job):
        self.attempts[job['suggestion_id']] = self.attempts.get(job['suggestion_id'], 0) + 1
        if self.die:
            raise KeyboardInterrupt('killed mid-send')
        if job['suggestion_id'] in self.refuse:
            return {'rejected': 550}
        self.sent.append((job['suggestion_id'], timeutil.now()))
        return {'message_id': 'm-' + job['id']}

    def reconcile(self, action, job):
        return {'message_id': 'm-' + job['id']} if job['suggestion_id'] in self.in_sent_mail else {}


class OwnTables(unittest.TestCase):
    """machine/people/follow_ups.py writes its own tables (the follow-up to-dos, the threads read, the holds); assistant.py calls it."""
    def test_writes(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        db.row_factory = sqlite3.Row
        follow_ups.ensure(db)
        item = {'n': 2, 'channel': 'email', 'after': 7, 'after_at': '2026-11-01T09:00:00+00:00'}
        follow_ups.add_card(db, 's1', {'id': 3, 'board_id': 4}, True, item, 3, 'now')
        follow_ups.add_card(db, 's1', {'id': 3, 'board_id': 4}, False, item, 3, 'later')  # once
        follow_ups.sent_alone(db, 's1')
        row = dict(db.execute('SELECT suggestion_id,project_id,board_id,grouped,n,of_max,channel,after_event,state,auto,created_at FROM follow_up_cards').fetchone())
        self.assertEqual(row, {'suggestion_id': 's1', 'project_id': 3, 'board_id': 4, 'grouped': 1, 'n': 2, 'of_max': 3, 'channel': 'email',
                               'after_event': 7, 'state': 'open', 'auto': 1, 'created_at': 'now'})
        follow_ups.remember_thread(db, 7, None, 'now')
        follow_ups.remember_thread(db, 7, [{'mine': True}], 'later')
        self.assertEqual(tuple(db.execute('SELECT sends,at FROM follow_up_threads').fetchone()), ('[{"mine": true}]', 'later'))
        db.execute("INSERT INTO follow_up_holds(job_id,suggestion_id,why,at) VALUES('j1','s1','changed','now')")
        follow_ups.unhold(db, 'j1')
        self.assertIsNone(db.execute('SELECT 1 FROM follow_up_holds').fetchone())


if __name__ == '__main__':
    unittest.main()
