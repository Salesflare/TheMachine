"""The LinkedIn welcome: one LinkedIn sequence (linkedin_sequences.py), the preset "Welcome new sign-ups", as its card
on the LinkedIn connection and the tool start_linkedin_welcome have always seen it: a connection request with a note,
and once they accept, a first message 2 hours later and a second one 3 days after that, for each person a key adds.

This keeps the welcome's own shape (three texts, a daily invite cap, the one key that adds people) on top of the
sequence that holds it, so the card shown while the flag "linkedin_sequences" is off, and the tool, work as before.
The engine, its pacing and its records are the sequences'."""
from __future__ import annotations

import linkedin_sequences as seq
from linkedin_sequences import (CAP, NOTE_MAX, READER, SENDS_OWED, WHY, Reader, abilities, account, connected_in_graph, folded,  # noqa: F401
                                forget, forget_sends, owed_keys, same_person, send_keys, slug_of, step, subprocess, whose)
from machine import i18n
from machine import feature_flags
from machine.timeutil import now as now_iso

TEXTS = ('invite', 'dm1', 'dm2')


def _welcome(db):
    if not seq._has(db, 'linkedin_sequences'):
        return None
    r = db.execute("SELECT id FROM linkedin_sequences WHERE preset='welcome' ORDER BY id LIMIT 1").fetchone()
    return seq.get(db, r['id']) if r else None


def _texts(s):
    by = {x['key']: x['text'] for x in s['steps']}
    return {k: by.get(k, '') for k in TEXTS}


def settings(db):
    """The welcome as stored: {'texts': {invite, dm1, dm2}, 'cap', 'source', 'account', 'revision', 'approved', 'state',
    'why'}. state: off (never turned on, or stopped), on, or paused (by the owner, a change, or a pause reason in why)."""
    s = _welcome(db)
    if not s:
        return {'texts': dict.fromkeys(TEXTS, ''), 'cap': CAP, 'source': None, 'account': None, 'revision': 0, 'approved': None,
                'state': 'off', 'why': None, 'id': None, 'hash': None}
    return {'texts': _texts(s), 'cap': s['cap'], 'source': (s['sources'] or [None])[0], 'account': s['account'], 'revision': s['revision'],
            'approved': s['approved'], 'state': s['state'], 'why': s['why'], 'id': s['id'], 'hash': seq.approved_hash(s)}


def problem(texts, cap):
    """Why these texts and cap can't be approved, or None."""
    if any(not str(texts.get(k) or '').strip() for k in TEXTS):
        return 'Fill in all three texts first.'
    if any('_FN_' in texts[k] for k in TEXTS):  # another tool's placeholder would go out as is
        return 'Write {first_name} where their first name goes, not _FN_.'
    if seq.uses_line([{'text': texts[k]} for k in TEXTS]):  # this card and its tool give no line
        return 'Use only {first_name} in the texts.'
    if len(seq.fill(texts['invite'], seq.LONG)[0] or '') > NOTE_MAX:
        return 'The invite note is longer than LinkedIn allows (200 characters).'
    if not isinstance(cap, int) or not 1 <= cap <= 50:
        return 'The daily cap is 1 to 50 invites.'
    return None


def save(db, texts, cap, source, at=None, by='owner'):
    """The owner changed the texts, cap or source: a new revision, paused until approved again when it ran."""
    at, texts = at or now_iso(), {k: str(texts.get(k) or '').strip() for k in TEXTS}
    s = _welcome(db)
    if not s:
        seq.create(db, 'LinkedIn welcome', 'welcome', at=at, by=by, texts=texts, cap=int(cap), sources=[source] if source else [])
        return settings(db)
    steps = [{**x, 'text': texts.get(x['key'], x['text'])} for x in s['steps']]
    _room(db, s['account'], int(cap), at)
    seq.save(db, s['id'], {'steps': steps, 'cap': int(cap), 'sources': [source] if source else []}, at, by, check=False)
    return settings(db)


def _room(db, account_id, cap, at):
    """The card's own cap goes up to 50 invites a day: the account's invite limit follows it."""
    lim = seq.limits(db, account_id)
    if account_id and cap > lim['invites_day']:
        seq.save_limits(db, account_id, {**lim, 'invites_day': cap, 'invites_hour': lim['invites_hour']}, at)


def approve(db, revision, at=None, by='owner', account=None):
    """Approve and turn on exactly the revision the owner saw, sending from this LinkedIn account."""
    s = settings(db)
    if s['id'] is None or revision != s['revision']:
        raise ValueError('These texts changed since you looked. Check them again.')
    why = problem(s['texts'], s['cap']) or (None if s['source'] else 'Pick the key connection that adds people.')
    if why:
        raise ValueError(why)
    _room(db, account or s['account'], s['cap'], at or now_iso())
    return seq.approve(db, s['id'], revision, at, by, account)


def approved_hash(s):
    """What the owner approved, as a hash (linkedin_sequences.approved_hash), from settings()."""
    return s.get('hash')


def pause(db, why=None, at=None, by='system'):
    s = settings(db)
    if s['id'] is not None:
        seq.pause(db, s['id'], why, at, by)


def resume(db, at=None, by='owner'):
    s = settings(db)
    return s['id'] is not None and seq.resume(db, s['id'], at, by)


def stop(db, at=None, by='owner'):
    s = settings(db)
    if s['id'] is not None:
        seq.stop(db, s['id'], at, by)


def running(db, config):
    s = _welcome(db)
    return seq.running(db, s, config) if s else 'off' if feature_flags.linkedin_welcome_on(config) else 'flag'


def add(db, name, slug, source, at=None):
    """A person to welcome: 'added', 'resumed' (stopped for another name on their profile: on again with this one), or
    why not ('exists': they are or were in it already)."""
    s = _welcome(db) or seq.create(db, 'LinkedIn welcome', 'welcome', at=at)  # off until approved, as before
    return seq.add(db, s['id'], name, slug, source, at)


def people(db, limit=100):
    s = settings(db)
    return seq.people(db, s['id'], limit) if s['id'] is not None else []


def view(db, connections=()):
    """The card on the LinkedIn connection: the texts, cap and source, whether it runs and why not, who is in it.
    connections: [(id, name)] of the key connections that may add people (Read & edit)."""
    s = settings(db)
    why = seq.WHY.get(s['why'])
    return {'texts': s['texts'], 'cap': s['cap'], 'source': s['source'], 'revision': s['revision'],
            'approved': s['approved'] == s['revision'], 'state': s['state'], 'why': i18n.t(why) if why else None,
            'connections': [{'id': c, 'name': n} for c, n in connections], 'note_max': NOTE_MAX,
            'people': [{**p, 'why': i18n.t(WHY[p['why']]) if p['why'] in WHY else None} for p in people(db, 50)]}
