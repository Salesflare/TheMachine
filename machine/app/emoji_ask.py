"""Allow a Slack workspace's own emojis right where one shows as ":name:" in a message (machine/sources/slack_emoji.py
is what reads them; dashboard/events-own-emoji.js draws the line). Asked at one message, once: after Allow or No it never
comes back. The line on Slack's card stays, for whoever wants it later. Allow goes straight to Slack's page, and the
dashboard it comes back to opens that message again (back), also at another address of this Machine than it left from."""
from __future__ import annotations

import json
import re
import sqlite3
import time

import timeutil
from machine.fleet import core as fleet
from machine.owner_error import OwnerError
from machine.sources import slack_emoji

NAME = 'slack-emoji-ask'  # its row in milestones: {state: shown, no or allow, event: the message it is asked at, at: when Allow was pressed}
BACK = 1800  # seconds Slack's page may take
OWN = re.compile(r':(?=[^\s:]*[a-z])[^\s:]{2,100}:', re.I)


def _kept(db):
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (NAME,)).fetchone()
    return json.loads(row[0]) if row and row[0] else {}


def _keep(app, db, kept):
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (NAME, timeutil.stamp(), json.dumps(kept)))


def mark(app, found):
    """Says at which Slack messages of an opened conversation the line may show (emoji_ask); the page knows the standard
    emojis and shows it at the first one with a name that isn't. Never fails what it is part of."""
    asking = [a['id'] for a in app.config.get('accounts') or [] if slack_emoji.ask(a)]
    if not asking:
        return found
    around = found.get('around') or {}
    said = [o for o in [*(found.get('originals') or ()), *(around.get('before') or ()), *(around.get('after') or ())]
            if o.get('event_id') and not o.get('emoji') and OWN.search(str(o.get('body') or ''))]
    if not said:
        return found
    try:
        with app.store.connect() as db:
            kept = _kept(db)
            if kept.get('state') in ('no', 'allow'):
                return found
            ids = {r[0] for r in db.execute("SELECT id FROM events WHERE kind='slack.message' AND id IN (SELECT value FROM json_each(?)) "
                                            'AND account_id IN (SELECT value FROM json_each(?))', (json.dumps([o['event_id'] for o in said]), json.dumps(asking)))}
    except (sqlite3.Error, ValueError):
        return found
    for o in said:
        if o['event_id'] in ids and kept.get('event') in (None, o['event_id']):
            o['emoji_ask'] = True
    return found


def act(app, args):
    """shown: at this message. no: never again. allow: where to go for it ({url}, or {hosted}: that page's own way), and
    the message to come back to. back: that message, once. state: whether it is allowed, with these names' pictures."""
    do, event = args.get('do'), args.get('event') if type(args.get('event')) is int else None
    if do == 'state':
        teams = {t for a in app.config.get('accounts') or [] if slack_emoji.allowed(a) and (t := str(a.get('team_id') or ''))}
        names = [n for n in (args.get('names') or ())[:200] if isinstance(n, str) and OWN.fullmatch(n)] if isinstance(args.get('names'), list) else []
        out = {}
        for team in teams:
            out.update(slack_emoji.used(app.config, team, *names))
        return {'emoji': out}
    if do not in ('shown', 'no', 'allow', 'back'):
        raise OwnerError('Choose Allow or No')
    url = None
    if do == 'allow' and not str(app.config.get('manage_url') or '').startswith('https://'):
        if getattr(app, 'fleet', None) is None or not getattr(app, 'config_path', None):
            raise OwnerError('Pair this Machine first')
        try:
            url = app.fleet.connect_start('slack')
        except fleet.SigninUnavailable:
            raise OwnerError('Sign in with Slack isn’t available yet.') from None
    with app.store.connect() as db:
        kept = _kept(db)
        if do == 'back':
            to = kept.pop('back', None)
            if to:
                _keep(app, db, kept)
            return {'event': to if to and time.time() - kept.get('at', 0) < BACK else None}
        if do == 'shown':
            if not kept and event:
                _keep(app, db, {'state': 'shown', 'event': event})
        elif do == 'no':
            _keep(app, db, {**kept, 'state': 'no'})
        else:
            _keep(app, db, {**kept, 'state': 'allow', 'at': int(time.time()), 'back': event})
    return {'url': url} if url else {'hosted': True} if do == 'allow' else {'ok': True}
