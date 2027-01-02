"""A Slack workspace's own emojis (":party-parrot:") as the pictures they are: in Chat, the Inbox and the message viewer.

With the owner's own Slack sign-in and Slack's optional `emoji:read`, never the bot's (a Machine doesn't get its token). A
sign-in without it works as before: the names stay text, and its card offers Allow while the hosting can ask for it (ask).

The names and where their pictures are (emoji.list) are read in the Slack sync, once a day, and once more when a name turns
up that isn't among them, at most once an hour. An alias goes to what it stands for, also a standard emoji. They are kept
per workspace in slack-emoji/<team>.json next to the database, and each picture beside it from when it is first shown:
only from Slack's emoji host, https without redirects, at most PICTURE_BYTES, only what its own bytes say is a PNG, GIF,
JPEG or WebP. The page gets it from here (api/slack-emoji), never from Slack.

Nothing else changes: a message keeps its ":name:", which is what search, a copy, a quote and the AI get. What shows a
message sends the pictures of the names in it along (used), and the page puts them in (dashboard/events-own-emoji.js)."""
from __future__ import annotations

import hashlib
import json
import logging
import re
import threading
import time
import urllib.parse
from pathlib import Path

from machine import emoji_names
from machine.credentials.vault import write_private
from machine.sources import enrichment, slack_api
from machine.sources.reading import SourceError

LOG = logging.getLogger('personal-assistant')
SCOPE = 'emoji:read'
HOST = 'emoji.slack-edge.com'
DAY, HOUR = 86400, 3600
PICTURE_BYTES = 1_000_000
MISSING = 2000  # names Slack doesn't have (the standard ones, mostly) that are remembered, so none is asked about twice
AGAIN = 600  # seconds before a picture that didn't come is asked for again
NAME = re.compile(r'[^\s:]{1,100}')
CODE = re.compile(r':([^\s:]{1,100})(?=:)')  # the page decides where one may stand (emoPics)
ASKABLE = re.compile(r"[\w+'-]{2,100}")  # with a letter in it: never the middle of a time
TEAM = re.compile(r'[A-Z0-9]{3,30}')
KEY = re.compile(r'[0-9a-f]{32}')
_lock = threading.Lock()
_lists = {}   # a list's file -> (when it was written, the list, {a picture's key: its address})
_wanted = {}  # a list's file -> names that turned up and aren't in it
_failed = {}  # a picture's key -> when it may be asked for again


def folder(config):
    return Path(config['database']).expanduser().parent / 'slack-emoji'


def _team(account):
    """The workspace of the owner's own Slack sign-in, '' for any other account."""
    team = str(account.get('team_id') or '').upper()
    own = account.get('service') == 'slack' and account.get('transport') == 'broker' and not account.get('shared')
    return team if own and TEAM.fullmatch(team) else ''


def _path(config, team):
    return folder(config) / (team + '.json')


def _key(url):
    return hashlib.sha256(url.encode()).hexdigest()[:32]


def _read(path):
    """(the list, its pictures by key); empty ones without a file."""
    try:
        written = path.stat().st_mtime_ns
        kept = _lists.get(path)
        if not kept or kept[0] != written:
            found = json.loads(path.read_text(encoding='utf-8'))
            kept = _lists[path] = (written, found, {_key(v): v for v in found['names'].values() if v.startswith('https:')})
        return kept[1:]
    except (OSError, ValueError, KeyError, AttributeError):
        return {}, {}


def _write(path, found):
    write_private(path, json.dumps(found, ensure_ascii=False).encode())
    _lists.pop(path, None)  # two writes may share one file time


# ---------------------------------------------------------------- the names, in the Slack sync

def listed(raw):
    """What emoji.list says, as it is kept: {name: its picture's address, or 'alias:<name>'}."""
    out = {}
    for name, value in (raw if isinstance(raw, dict) else {}).items():
        if isinstance(value, str) and NAME.fullmatch(name):
            parts = urllib.parse.urlsplit(value) if value.startswith('https://') else None
            if value.startswith('alias:') or parts and parts.netloc == HOST:
                out[name] = value[:600]
    return out


def refresh(config, account, source, at=None):
    """Reads the workspace's emojis when that is due. Never stops the sync it is part of."""
    team, at = _team(account), at or time.time()
    if not team:
        return
    path = _path(config, team)
    if slack_api.cached_scopes(account) and not allowed(account):
        try:  # signed in again meanwhile (Allow emojis): a new token, with what it may do now; else the one it has
            slack_api.broker_token(config, account)
        except slack_api.TokenError as error:
            LOG.info('slack emoji sign-in error=%s', error.label)
            return  # the sync's own next call says so
    if not allowed(account):
        if slack_api.cached_scopes(account) and path.exists() and not any(allowed(a) for a in config.get('accounts') or () if _team(a) == team):
            path.unlink(missing_ok=True)
            tidy(config)
        return
    kept, _ = _read(path)
    wanted = _wanted.get(path, set()) - set(kept.get('missing') or ())
    if at - kept.get('asked', 0) < HOUR or at - kept.get('read', 0) < DAY and not wanted:
        return
    try:
        names = listed(source.get('emoji.list').get('emoji'))
    except SourceError as error:
        LOG.info('slack emoji list error=%s', str(error)[:80])
        _write(path, {'names': {}, **kept, 'asked': at})
        return
    missing = [n for n in dict.fromkeys([*sorted(wanted), *(kept.get('missing') or ())]) if n not in names][:MISSING]
    _write(path, {'read': at, 'asked': at, 'names': names, 'missing': missing})
    _wanted.pop(path, None)
    tidy(config)


def tidy(config):
    """Pictures no list has any more go, and the list of a workspace that isn't connected here."""
    if not config.get('database') or not folder(config).is_dir():
        return
    root, teams = folder(config), {_team(a) for a in config.get('accounts') or ()}
    for path in root.glob('*.json'):
        if path.stem not in teams:
            path.unlink(missing_ok=True)
    shown = {key for path in root.glob('*.json') for key in _read(path)[1]}
    for path in root.iterdir():
        if KEY.fullmatch(path.name) and path.name not in shown:
            path.unlink(missing_ok=True)


# ---------------------------------------------------------------- the sign-in

def allowed(account):
    return bool(_team(account)) and SCOPE in slack_api.cached_scopes(account)


def ask(account):
    """Whether the card offers Allow: the hosting can ask Slack for it, and this sign-in wasn't asked yet."""
    return bool(_team(account)) and not allowed(account) and SCOPE in slack_api.cached_offers(account)


# ---------------------------------------------------------------- shown

def only_team(config):
    """The one workspace connected here, '' with none or several."""
    teams = {_team(a) for a in config.get('accounts') or ()} - {''}
    return teams.pop() if len(teams) == 1 else ''


def used(config, team, *texts):
    """{name: its picture's address here, or the standard emoji it stands for} for the workspace's own emojis
    in these texts. A name that isn't known is looked for with the next sync."""
    names = {n for text in texts if text and ':' in text for n in CODE.findall(text)}
    team = str(team or '').upper()
    if not names or not config.get('database') or not TEAM.fullmatch(team):
        return {}
    path, out = _path(config, team), {}
    kept, _ = _read(path)
    if not kept:
        return {}
    for name in names:
        value, at = kept['names'].get(name), name
        for _ in range(5):
            if not value or not value.startswith('alias:'):
                break
            at = value[6:]
            value = kept['names'].get(at)
        if value and value.startswith('https:'):
            out[name] = 'api/slack-emoji?p=' + _key(value)
        elif at != name and not value:
            out[name] = emoji_names.emoji(at) or f':{at}:'  # one Slack got since: the page may know it
        elif (not value and ASKABLE.fullmatch(name) and any(c.isalpha() for c in name) and not name.startswith('skin-tone-')
              and name not in (kept.get('missing') or ())):
            with _lock:
                if len(_wanted.setdefault(path, set())) < MISSING:
                    _wanted[path].add(name)
    return out


def of_event(config, account, text, meta=None):
    """used, for a Slack message as it is shown: its text, and with its metadata its reactions too."""
    counts = (meta or {}).get('reaction_counts')
    return used(config, _team(account or {}), text, *(r[0] for r in (counts if isinstance(counts, list) else ()) if isinstance(r, list) and r and isinstance(r[0], str)))


def kind(data):
    return 'image/gif' if data[:6] in (b'GIF87a', b'GIF89a') else enrichment.image_type(data)


def picture(config, key, still=False, fetch=None):
    """(bytes, type) of a workspace's emoji by its key, else None. still: an animated one as its first frame."""
    if not KEY.fullmatch(str(key or '')) or not config.get('database'):
        return None
    root = folder(config)
    url = next((found[key] for path in sorted(root.glob('*.json')) if key in (found := _read(path)[1])), None)
    if not url:
        return None
    file = root / key
    try:
        data = file.read_bytes()
    except OSError:
        if _failed.get(key, 0) > time.monotonic():
            return None
        got = (fetch or enrichment._download)(url, 'image/png,image/gif,image/jpeg,image/webp', PICTURE_BYTES, 10)
        data = got[0] if got else b''
        if not kind(data):
            _failed[key] = time.monotonic() + AGAIN
            return None
        write_private(file, data)
    return (first_frame(data) if still else data), kind(data)


# ---------------------------------------------------------------- an animated one, standing still

def first_frame(data):
    """The picture without its movement, for who asked their device for less of it: the same bytes when it has none."""
    try:
        return {'image/gif': _gif, 'image/png': _png, 'image/webp': _webp}.get(kind(data), bytes)(data)
    except (IndexError, ValueError):
        return data


def _gif(data):
    at = 13 + (3 << (data[10] & 7) + 1 if data[10] & 0x80 else 0)
    while data[at] == 0x21:  # extensions: how the frame is drawn, and that it repeats
        at = _blocks(data, at + 2)
    if data[at] != 0x2C:
        return data
    at += 10 + (3 << (data[at + 9] & 7) + 1 if data[at + 9] & 0x80 else 0)
    return data[:_blocks(data, at + 1)] + b';'


def _blocks(data, at):
    while data[at]:
        at += data[at] + 1
    return at + 1


def _png(data):
    out, at = data[:8], 8
    while at < len(data):
        end = at + 12 + int.from_bytes(data[at:at + 4], 'big')
        if data[at + 4:at + 8] not in (b'acTL', b'fcTL', b'fdAT'):
            out += data[at:end]
        at = end
    return out


def _webp(data):
    at = 12
    while at < len(data):
        size = int.from_bytes(data[at + 4:at + 8], 'little')
        if data[at:at + 4] == b'ANMF':
            frame = data[at + 24:at + 8 + size]  # after where it sits, its size and how long it shows
            if frame[:4] == b'ALPH':
                frame = b'VP8X\x0a\0\0\0\x10\0\0\0' + data[at + 14:at + 20] + frame
            return b'RIFF' + (len(frame) + 4).to_bytes(4, 'little') + b'WEBP' + frame
        at += 8 + size + size % 2
    return data
