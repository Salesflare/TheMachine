"""Where the app and its files are, and the app's fixed settings: the app folder (ROOT), the rule and source-note files,
the OpenClaw workspace, the config file, the brand assets the dashboard serves and the log every module writes to
(always the logger 'personal-assistant', never __name__). Moved out of assistant.py as is, apart from ROOT, which is
the app folder above machine/."""
import logging
import os
from pathlib import Path
from machine import services, voice_prefs


LAYER = 0

ROOT = Path(__file__).resolve().parent.parent


# How reviews and Do it work; edits show as markers on the hit-rate chart.
RULE_FILES = (ROOT / 'AGENTS.md', ROOT / 'PREPARATION.md')


# How to read each connector (source-notes/<service>.md): a review or Do it gets only the notes for sources it has.
SOURCE_NOTES = ROOT / 'source-notes'


SOURCE_NOTE_ALIASES = {'outlook_calendar': 'calendar', **{s: 'calendar' for s in ('icloud_calendar', 'caldav', 'proton_calendar', 'ics', 'exchange')}}
SOURCE_NOTE_ALIASES.update(dict.fromkeys(services.INTERNAL, 'coding_chats'))


# The OpenClaw agent workspace (memory/, data/, USER.md). Override with OPENCLAW_WORKSPACE.
WORKSPACE = Path(os.environ.get('OPENCLAW_WORKSPACE') or Path.home() / '.openclaw/workspace').expanduser()
if os.environ.get('THE_MACHINE_SANDBOX'):  # the sandbox (sandbox/load.py) never takes the real owner's workspace
    try:
        import pwd
        _real = Path(pwd.getpwuid(os.getuid()).pw_dir) / '.openclaw'
    except (ImportError, KeyError):
        _real = Path(os.environ.get('USERPROFILE') or Path.home()) / '.openclaw'
    if WORKSPACE.resolve().is_relative_to(_real.resolve()):
        raise RuntimeError('sandbox: machine.config was imported before the sandbox set HOME (the real workspace)')


BROWSER_LEASE = WORKSPACE / 'data/browser-lease/lease.json'


# The key your own Caddy proves itself with (machine/web/serving.py proxy_key): this Machine's own, next to its
# database, never in an export or import (machine/export/moving.py)
PROXY_KEY_NAME = 'tailnet-proxy-key'
LOCAL_SESSIONS_NAME = 'local-sessions.json'  # the browsers signed in here (machine/web/local_sign_in.py)
AI_PASSKEYS_NAME = 'ai-passkeys.json'  # the passkeys for the address for AIs (machine/web/passkey.py)
AI_CERTIFICATES_NAME = 'ai-certificates.json'  # which certificates this Machine asked for its address for AIs (ai_reach.asked_for)
ADD_PASSKEY_NAME = 'add-passkey.html'  # the page `assistant passkey` opens; holds a secret for ten minutes
STAYS_HERE = (PROXY_KEY_NAME, LOCAL_SESSIONS_NAME, AI_PASSKEYS_NAME, AI_CERTIFICATES_NAME, ADD_PASSKEY_NAME)  # in no export, and no import brings them


def proxy_key_path(config):
    return Path(config['database']).expanduser().parent / PROXY_KEY_NAME


# Served from the bundled brand/ folder. Replace these files to rebrand the dashboard.
BRAND_ASSETS = {
    '/brand/avatar.png': ROOT / 'brand/app-icon-192.png',
    '/brand/avatar-blink.png': ROOT / 'brand/avatar-blink.png',  # the same robot, eyes closed: replace it with avatar.png
    '/brand/favicon-32.png': ROOT / 'brand/app-icon-192.png',
    '/brand/favicon-512.png': ROOT / 'brand/app-icon-maskable-512.png',
    # The robot's moods (stickers, 512 px for sharp 2x screens): nothing to do, can't reach the assistant, nothing found.
    '/brand/sleepy.webp': ROOT / 'brand/sleepy.webp',
    '/brand/sad.webp': ROOT / 'brand/sad.webp',
    '/brand/thinking.webp': ROOT / 'brand/thinking.webp',
    # Inbox-zero game: poked awake, catching a Z, a new best.
    '/brand/wave.webp': ROOT / 'brand/wave.webp',
    # The waving robot while it works (the first look, setting up): eyes closed, a glance aside, the hand's lines moved.
    '/brand/wave-blink.webp': ROOT / 'brand/wave-blink.webp',
    '/brand/wave-look.webp': ROOT / 'brand/wave-look.webp',
    '/brand/wave-hand.webp': ROOT / 'brand/wave-hand.webp',
    '/brand/idea.webp': ROOT / 'brand/idea.webp',  # setup's AI step (shell-ai-setup.js)
    '/brand/laugh.webp': ROOT / 'brand/laugh.webp',
    # The robot at work next to a running to-do's step (-s) and big in Talk: a strip of frames per picture (todos-at-work.css).
    '/brand/work-read.webp': ROOT / 'brand/work-read.webp',
    '/brand/work-type.webp': ROOT / 'brand/work-type.webp',
    '/brand/work-think.webp': ROOT / 'brand/work-think.webp',
    '/brand/work-read-s.webp': ROOT / 'brand/work-read-s.webp',
    '/brand/work-type-s.webp': ROOT / 'brand/work-type-s.webp',
    '/brand/work-think-s.webp': ROOT / 'brand/work-think-s.webp',
    # His moods (robot_moods, todos-moods.js): Talk's, the ways between them, and the small ones on a to-do.
    '/brand/mood-listen.webp': ROOT / 'brand/mood-listen.webp',
    '/brand/mood-needs.webp': ROOT / 'brand/mood-needs.webp',
    '/brand/mood-sorry.webp': ROOT / 'brand/mood-sorry.webp',
    '/brand/mood-speak.webp': ROOT / 'brand/mood-speak.webp',
    '/brand/mood-ways.webp': ROOT / 'brand/mood-ways.webp',
    '/brand/mood-s.webp': ROOT / 'brand/mood-s.webp',
    '/brand/mood-did.webp': ROOT / 'brand/mood-did.webp',  # on it, done and thumbs up, from the owner's sticker pack
    '/brand/robot-eyes.webp': ROOT / 'brand/robot-eyes.webp',  # his empty screen and the parts of his face (robot-eyes.js)
    '/brand/robot-small.webp': ROOT / 'brand/robot-small.webp',  # him on a to-do and in a chat
    '/brand/robot-listen.webp': ROOT / 'brand/robot-listen.webp',  # as mood-listen, mood-needs and mood-s, with his own curved eyes
    '/brand/robot-needs.webp': ROOT / 'brand/robot-needs.webp',
    '/brand/robot-ways.webp': ROOT / 'brand/robot-ways.webp',
    '/brand/robot-did.webp': ROOT / 'brand/robot-did.webp',  # the wrench, the check and the thumb up, and the jump into them
    '/brand/robot-hand.webp': ROOT / 'brand/robot-hand.webp',  # his hand up
    # The robot from one model (robot_model, robot-model.js, brand/model): a sheet for each pose and for the steps between those that often follow each other
    '/brand/him-calm.webp': ROOT / 'brand/him-calm.webp',
    '/brand/him-listen.webp': ROOT / 'brand/him-listen.webp',
    '/brand/him-think.webp': ROOT / 'brand/him-think.webp',
    '/brand/him-speak.webp': ROOT / 'brand/him-speak.webp',
    '/brand/him-read.webp': ROOT / 'brand/him-read.webp',
    '/brand/him-type.webp': ROOT / 'brand/him-type.webp',
    '/brand/him-on.webp': ROOT / 'brand/him-on.webp',
    '/brand/him-done.webp': ROOT / 'brand/him-done.webp',
    '/brand/him-yes.webp': ROOT / 'brand/him-yes.webp',
    '/brand/him-needs.webp': ROOT / 'brand/him-needs.webp',
    '/brand/him-hand.webp': ROOT / 'brand/him-hand.webp',
    '/brand/him-sorry.webp': ROOT / 'brand/him-sorry.webp',
    '/brand/him-listen-think.webp': ROOT / 'brand/him-listen-think.webp',
    '/brand/him-think-speak.webp': ROOT / 'brand/him-think-speak.webp',
    '/brand/him-listen-speak.webp': ROOT / 'brand/him-listen-speak.webp',
    '/brand/him-think-type.webp': ROOT / 'brand/him-think-type.webp',
    '/brand/him-type-read.webp': ROOT / 'brand/him-type-read.webp',
    '/brand/him-on-done.webp': ROOT / 'brand/him-on-done.webp',
    '/brand/him-small.webp': ROOT / 'brand/him-small.webp',
    '/brand/party.webp': ROOT / 'brand/party.webp',
    # His stickers (machine/stickers.py), with sad, sleepy, thinking, wave, laugh and party above: in Chat, and sent in Telegram.
    '/brand/sticker-idea.webp': ROOT / 'brand/sticker-idea.webp',
    '/brand/sticker-love.webp': ROOT / 'brand/sticker-love.webp',
    '/brand/sticker-thumbs-up.webp': ROOT / 'brand/sticker-thumbs-up.webp',
    '/brand/sticker-unicorn.webp': ROOT / 'brand/sticker-unicorn.webp',
    '/brand/sticker-fixing.webp': ROOT / 'brand/sticker-fixing.webp',
    '/brand/sticker-done.webp': ROOT / 'brand/sticker-done.webp',
    '/brand/sticker-question.webp': ROOT / 'brand/sticker-question.webp',
    '/brand/sticker-good-night.webp': ROOT / 'brand/sticker-good-night.webp',
    '/brand/sticker-oh-no.webp': ROOT / 'brand/sticker-oh-no.webp',
    '/brand/sticker-working.webp': ROOT / 'brand/sticker-working.webp',
    '/brand/party-512.webp': ROOT / 'brand/party-512.webp',  # the milestone image to share, drawn at 1080 px
    # Home-screen app icons; maskable ones keep the robot inside Android's crop.
    '/brand/app-icon-192.png': ROOT / 'brand/app-icon-192.png',
    '/brand/app-icon-maskable-192.png': ROOT / 'brand/app-icon-maskable-192.png',
    '/brand/app-icon-maskable-512.png': ROOT / 'brand/app-icon-maskable-512.png',
    '/brand/app-icon-badge-96.png': ROOT / 'brand/app-icon-badge-96.png',  # monochrome status-bar icon for pushes
    # Heading typeface (Source Serif 4, SIL OFL; license in brand/fonts/OFL.txt).
    '/brand/serif.woff2': ROOT / 'brand/fonts/source-serif-4-latin.woff2',
    # Interface typeface (Inter, SIL OFL; license in brand/fonts/Inter-OFL.txt).
    '/brand/sans.woff2': ROOT / 'brand/fonts/inter-latin.woff2',
    # Its Cyrillic letters, loaded only by a page that shows them (unicode-range in dashboard/base-tokens.css)
    '/brand/sans-cyrillic.woff2': ROOT / 'brand/fonts/inter-cyrillic.woff2',
    '/brand/sans-cyrillic-ext.woff2': ROOT / 'brand/fonts/inter-cyrillic-ext.woff2',
    # Talk live's voices, a short sample each for Settings (voice_prefs.TALK_VOICES, LIVE_ALL)
    **{f'/brand/voices/{name}.mp3': ROOT / f'brand/voices/{name}.mp3' for name in {*voice_prefs.TALK_VOICES, *voice_prefs.LIVE_ALL}},
    # The services' logos for Connections, + Add, each loaded when shown (their sources and terms: dashboard/logos/NOTICE.md)
    **{f'/brand/logos/{logo.name}': logo for logo in sorted((ROOT / 'dashboard/logos').iterdir()) if logo.suffix in ('.svg', '.png')},
    # What's new's real screenshots, light and dark, each loaded when shown (sandbox/whats_new_shots.mjs)
    **{f'/brand/news/{shot.name}': shot for shot in sorted((ROOT / 'brand/news').glob('*.webp'))},
    # Every source's one-color mark for the small icons in rows (dashboard/todos-logos.js MONO; dashboard/logos/mono/NOTICE.md)
    **{f'/brand/logos/mono/{logo.name}': logo for logo in sorted((ROOT / 'dashboard/logos/mono').glob('*.svg'))},
}


DEFAULT_CONFIG = Path(os.environ.get('ASSISTANT_CONFIG') or Path.home() / '.local/share/personal-assistant/config.json').expanduser()


LOG = logging.getLogger('personal-assistant')


# A sync error that a new sign-in ends: Google's or Microsoft's sign-in expired or revoked, or Gmail's or Calendar's 401 (gog's
# "HTTP_401" once Google revoked the grant). The sync watches for that sign-in, and a reconnect clears it at once.
SIGNIN_ERROR = r'(google|microsoft)_signin_(expired|pending|blocked)|microsoft_broker|\b(gmail|calendar):HTTP_401\b|\bimap_auth_failed\b|\b(caldav|ews)_auth_failed\b|\bics_gone\b|\b(docs|google_meet|google_tasks|ms_todo|teams|trakkr|search_console)_signin_expired\b'
