"""Tell the owner when a LinkedIn sequence stopped by itself (machine/people/linkedin_trouble.py): one to-do per reason and
account, which says which sequences, how many people wait and what ends it, with the button that does (Resume, or
LinkedIn's sign-in first). It closes itself once they run again.

todos() keeps those to-dos right, from the sequences' own worker. step(), from the delivery worker, tells each once on the
owner's channels for Results and questions, on a work day within their hours, and once more three working days later
while it still waits: the way a source that stopped is told (machine/app/source_stopped.py), which stays quiet about a
LinkedIn sign-in told here, and the other way around. A pause of the owner's own is none of this."""
import datetime as dt

import i18n
import linkedin_sequences as seq
from machine import notify
from machine.app import source_stopped
from machine.delivery.push import push_send
from machine.delivery.telegram import fleet_telegram
from machine.people import linkedin_trouble
from machine.store import machine_cards
import timeutil
from timeutil import local_tz

NAME = 'sequence_stopped:'  # with the to-do's id, in milestones: when it was told, times only


def standing(db, config):
    """{(why, account): the sequences that paused by themselves for it}: only ones Resume can start, on an account that is
    still connected."""
    out = {}
    for s in seq.sequences(db):
        if s['state'] == 'paused' and s['why'] in seq.PAUSES and s['approved'] == s['revision'] and s['account'] \
                and seq.flag_on(s, config) and seq.account(config, s['account']):
            out.setdefault((s['why'], s['account']), []).append(s)
    return out


def _until(found):
    looks = [t['look'] for s in found if (t := s['trouble'] or {}).get('look')]
    return i18n.locale_prefs.day_text(dt.datetime.fromisoformat(min(looks)).astimezone(local_tz())) if looks else ''


def words(db, why, found):
    """(title, text) of the to-do: which sequences, what stopped them, who waits, and what happens next."""
    t, names = i18n.t, [notify.clip(s['name'], 45) for s in found]
    title = t('LinkedIn sequence “{}” is paused', names[0]) if len(found) == 1 else t('{} LinkedIn sequences are paused', len(found))
    waiting = sum(seq.counts(db, s['id'])['waiting'] for s in found)
    until = _until(found) if why == 'limit' else ''
    said = {'signed-out': t('LinkedIn is signed out in your Machine’s browser.'),
            'security-check': t('LinkedIn asks for a security check in your Machine’s browser.'),
            'limit': t('LinkedIn’s own limit was reached.'),
            'failed': t('Your Machine couldn’t get through to LinkedIn for a working day.')}[why]
    then = {'signed-out': t('Sign in and it goes on by itself.'),
            'security-check': t('Finish it there, then press Resume.'),
            'limit': t('It goes on by itself on {}, at a slower pace.', until) if until else t('It goes on by itself in a week, at a slower pace.'),
            'failed': t('It looks again once a day and goes on when that works. Resume tries now.')}[why]
    return title, ' '.join(filter(None, (
        ', '.join(f'“{n}”' for n in names) + '.' if len(names) > 1 else '', said, t('{} people are waiting.', waiting) if waiting else '', then)))


def todos(store, config):
    """Makes, rewords and closes the to-dos. One the owner closed stays closed: a sequence is in one to-do per stop (its
    trouble's `todo`), and one that stops later joins the open to-do of the same reason. Returns how many are new."""
    with store.connect() as db:
        found, cards = standing(db, config), {(c['why'], c['account']): c for c in machine_cards.sequence_cards(db)}
        if not found and not cards:
            return 0
        text = {key: words(db, key[0], stopped) for key, stopped in found.items()}
        for key, card in cards.items():
            if key not in found:
                machine_cards.close_by_itself(db, card['id'], 'No longer paused for this.', timeutil.now())
            elif (card['title'], card['body']) != text[key]:
                machine_cards.reconnect_reword(db, card['id'], card['title'] if card['renamed'] else text[key][0], text[key][1])
    made = 0
    for key, stopped in found.items():
        new = [s for s in stopped if not (s['trouble'] or {}).get('todo')]
        if not new:
            continue
        if key not in cards:
            title, body = text[key]
            area = stopped[0]['area'] if stopped[0]['area'] in ('work', 'personal') else None
            made += store.machine_card(key[1], machine_cards.SEQUENCE_KIND, f"sequences:{key[0]}:{new[0]['id']}:{timeutil.stamp()}", title, body, body,
                                       {'why': key[0], 'account': key[1]}, quiet=True, area=area)  # step() tells it
        with store.connect() as db:
            for s in new:
                fresh = seq.get(db, s['id'])
                if fresh and fresh['state'] == 'paused' and fresh['why'] == key[0]:
                    seq.keep_trouble(db, s['id'], {**(fresh['trouble'] or linkedin_trouble.stopped(key[0], timeutil.now())), 'todo': 1})
    return made


def step(app, current=None, push=push_send, telegram=fleet_telegram, mail=None):
    """Tells each open to-do once, and once more later (source_stopped.tell_once). Returns {its id: the channels it went to}."""
    at = current or timeutil.clock()
    with app.store.connect() as db:
        cards = machine_cards.sequence_cards(db)
        sources = source_stopped.kept(db) if cards else {}
    accounts = {a.get('id'): a for a in app.config.get('accounts') or ()}
    plain, found = i18n.t('A LinkedIn sequence is paused'), {}
    for card in cards:
        source = sources.get(source_stopped.ref(accounts[card['account']])) if card['account'] in accounts else None
        found[card['id']] = {'full': (card['title'], plain, card['body']), 'plain': (plain, plain, ''), 'tag': card['id'],
                             'links': source_stopped.links(app.config, card['id'], '#card='), 'waits': card['status'] == 'snoozed',
                             # its source's own notice asks for the same sign-in
                             'said': bool(card['why'] == 'signed-out' and source and source.get('told') and not source.get('over'))}
    return source_stopped.tell_once(app, NAME, found, at, push, telegram, mail, clear=False)
