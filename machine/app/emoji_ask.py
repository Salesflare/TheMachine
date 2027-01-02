"""Allow a Slack workspace's own emojis right where one shows as ":name:" in a message (machine/sources/slack_emoji.py
is what reads them; dashboard/events-own-emoji.js draws the line). Asked at one message, once per workspace: after Allow or
No it never comes back. The line on Slack's card stays, for whoever wants it later. Allow goes straight to Slack's page,
and the dashboard it comes back to opens that message again (back), also at another address of this Machine than it left
from. Question, answer and press belong to the message's own sign-in (slack_api.key: workspace and person): Slack's page
opens on that workspace, a sign-in for another one isn't taken (refused), and the page says which one is still missing."""
from __future__ import annotations

import json
import re
import sqlite3
import time

import i18n
from machine.fleet import core as fleet
from machine.owner_error import OwnerError
from machine.sources import mail_grants, slack_api, slack_emoji
from machine.store.first_look import keep_detail

NAME = 'slack-emoji-ask'  # its row in milestones: {a sign-in's key: {state: shown, no or allow, event: the message it is asked at, and of
# the last Allow: at, back: the message to open again or 0, signs: which sign-ins were kept then, other: another one came back}}
BACK = 1800  # seconds Slack's page may take
OWN = re.compile(r':(?=[^\s:]*[a-z])[^\s:]{2,100}:', re.I)


def _accounts(app):
    """{key: account} of the owner's own Slack sign-ins."""
    return {slack_api.key(a): a for a in app.config.get('accounts') or [] if a.get('service') == 'slack' and a.get('transport') == 'broker'
            and not a.get('shared') and slack_api.key(a)}


def _of_event(app, db, event):
    row = db.execute("SELECT account_id FROM events WHERE id=? AND kind='slack.message'", (event,)).fetchone()
    return next((k for k, a in _accounts(app).items() if row and a['id'] == row[0]), None)


def _kept(app, db):
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (NAME,)).fetchone()
    kept = json.loads(row[0]) if row and row[0] else {}
    if 'state' in kept:  # version 59 kept one answer for all: it was about its message's workspace
        key = _of_event(app, db, kept.get('event'))
        return {key: {'state': kept['state'], 'event': kept['event']}} if key else {}
    return kept


def _pressed(kept):
    """The key of the Allow that waits for Slack, the newest; None without one."""
    return max((k for k, v in kept.items() if v.get('at', 0) > time.time() - BACK), key=lambda k: kept[k]['at'], default=None)


def _signs(app):
    return {k: mail_grants.mark(app.config, 'slack', k) for k in _accounts(app)}


def _name(app, key):
    account = _accounts(app).get(key) or {}
    return str(account.get('display_name') or account.get('slack_host') or 'Slack')


def mark(app, found):
    """Says at which Slack messages of an opened conversation the line may show (emoji_ask: the connection); the page knows
    the standard emojis and shows it at the first one with a name that isn't. Never fails what it is part of."""
    asking = {a['id']: k for k, a in _accounts(app).items() if slack_emoji.ask(a)}
    if not asking:
        return found
    around = found.get('around') or {}
    said = [o for o in [*(found.get('originals') or ()), *(around.get('before') or ()), *(around.get('after') or ())]
            if o.get('event_id') and not o.get('emoji') and OWN.search(str(o.get('body') or ''))]
    if not said:
        return found
    try:
        with app.store.connect() as db:
            kept = _kept(app, db)
            of = {r[0]: r[1] for r in db.execute("SELECT id,account_id FROM events WHERE kind='slack.message' AND id IN (SELECT value FROM json_each(?)) "
                                                 'AND account_id IN (SELECT value FROM json_each(?))', (json.dumps([o['event_id'] for o in said]), json.dumps(list(asking))))}
    except (sqlite3.Error, ValueError):
        return found
    for o in said:
        was = kept.get(asking.get(of.get(o['event_id']))) or {}
        if o['event_id'] in of and was.get('state') not in ('no', 'allow') and was.get('event') in (None, o['event_id']):
            o['emoji_ask'] = of[o['event_id']]
    return found


def dropped(app):
    """Sign in with Slack from Connections: that one may be any workspace, so no Allow waits for its own any more."""
    with app.store.connect() as db:
        kept = _kept(app, db)
        if _pressed(kept):
            keep_detail(db, NAME, {k: {n: v for n, v in e.items() if n in ('state', 'event')} for k, e in kept.items()})


def refused(app, key):
    """Why a delivered Slack sign-in isn't taken: Allow was pressed for another workspace (or person). None: take it.
    The team connect_start sends is not in what it signs, so an older control plane just leaves it out: this check decides."""
    with app.store.connect() as db:
        kept = _kept(app, db)
        pressed = _pressed(kept)
        if not pressed or kept.get(key, {}).get('at', 0) > time.time() - BACK:
            return None
        keep_detail(db, NAME, {**kept, pressed: {**kept[pressed], 'other': True}})
    return i18n.t('That was another workspace. {} isn’t allowed yet.', _name(app, pressed))


def act(app, args):
    """Each for the workspace of `event`, or of `account` (Slack's card). shown: at this message. no: never again. allow: where
    to go for it ({url}, or {hosted, team}: that page's own way). back: the message of the last press, once, and its account
    (other: Slack said it was another workspace). state: these names' pictures once allowed, or missing: the workspace that
    still isn't, when another one came back."""
    do, event = args.get('do'), args.get('event') if type(args.get('event')) is int else None
    if do not in ('shown', 'no', 'allow', 'back', 'state'):
        raise OwnerError(i18n.t('Unknown action'))
    mine = _accounts(app)
    with app.store.connect() as db:
        kept = _kept(app, db)
        if do == 'back':
            key = _pressed(kept)
            if not key or 'back' not in kept[key]:
                return {'event': None}
            to = kept[key].pop('back')
            if args.get('other') is True:
                kept[key]['other'] = True
            keep_detail(db, NAME, kept)
            return {'event': to or None, **({'account': mine[key]['id']} if key in mine else {})}
        key = _of_event(app, db, event) if event else next((k for k, a in mine.items() if a['id'] == args.get('account')), None)
    if not key:
        raise OwnerError(i18n.t('Unknown action'))
    was = kept.get(key) or {}
    if do == 'state':
        if slack_emoji.allowed(mine[key]):
            names = [n for n in args['names'][:200] if isinstance(n, str) and OWN.fullmatch(n)] if isinstance(args.get('names'), list) else []
            return {'emoji': slack_emoji.used(app.config, mine[key]['team_id'], *names)}
        signs, then = _signs(app), was.get('signs') or {}
        other = was.get('other') or 'signs' in was and signs[key] == then.get(key) and any(v != then.get(k) for k, v in signs.items() if k != key)
        return {'emoji': {}, **({'missing': _name(app, key)} if other else {})}
    out = {'ok': True}
    if do == 'allow':
        team = str(mine[key]['team_id']).upper()
        if str(app.config.get('manage_url') or '').startswith('https://'):
            out = {'hosted': True, 'team': team}
        else:
            if getattr(app, 'fleet', None) is None or not getattr(app, 'config_path', None):
                raise OwnerError(i18n.t('Pair this Machine first'))
            try:
                out = {'url': app.fleet.connect_start('slack', team=team)}
            except fleet.SigninUnavailable:
                raise OwnerError(i18n.t('Sign in with {} isn’t available yet.', 'Slack')) from None
        was = {**was, 'state': 'allow', 'at': int(time.time()), 'back': event or 0, 'signs': _signs(app)}
        was.pop('other', None)
    elif do == 'no':
        was = {**was, 'state': 'no'}
    elif was or not event:
        return out
    else:
        was = {'state': 'shown', 'event': event}
    with app.store.connect() as db:
        keep_detail(db, NAME, {**_kept(app, db), key: was})
    return out
