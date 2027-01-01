"""Voice's own table (the owner's choices for voice input and Talk, and the day's count of calls for WhatsApp voice notes)
and the voices Talk offers. machine/voice/voice_input.py reads and sets the choices."""

LAYER = 0  # one table and a few fixed lists (a leaf)

# Talk live's voices (OpenAI Realtime, gpt-realtime). ChatGPT's Cove isn't one of them (only Talk through Codex
# has it, as the voice picked in ChatGPT); Cedar, calm and low, is the closest, so it's the default. Samples: brand/voices/<name>.mp3.
TALK_VOICES = ('cedar', 'marin', 'ash', 'ballad', 'coral', 'echo', 'sage', 'shimmer', 'verse', 'alloy')
# Talk on GPT-Live (machine/gpt_live.py) offers four, by the owner's language: two that speak all of them, then two made for
# that language where there are. OpenAI has no native voice for the others; five of its voices are refused on Azure.
LIVE_VOICES = ('cedar', 'marin')   # the first is the default
LIVE_MORE = {'': ('gleam', 'meridian'), 'de': ('nuri', 'flitz'), 'fr': ('brise', 'sillage'), 'es': ('calandria', 'compas'),
             'pt': ('bossa', 'tempo'), 'ja': ('harema', 'shida'), 'ko': ('noeul', 'meridian')}
LIVE_ALL = tuple(dict.fromkeys((*LIVE_VOICES, *(v for more in LIVE_MORE.values() for v in more))))


def initialize(db):
    db.execute('CREATE TABLE IF NOT EXISTS voice_prefs(key TEXT PRIMARY KEY, value TEXT NOT NULL)')


def keep(db, key, value):
    db.execute('INSERT INTO voice_prefs(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',
               (key, value))


def known(db, key):
    row = db.execute('SELECT value FROM voice_prefs WHERE key=?', (key,)).fetchone()
    return row[0] if row else None


def calls_on(db, key, day, add=0):
    """A day's transcription calls kept under key as "<day> <calls>" (a new day starts at 0); add counts more first.
    WhatsApp voice notes count theirs here, toward their daily cap."""
    row = db.execute('SELECT value FROM voice_prefs WHERE key=?', (key,)).fetchone()
    kept, _, calls = str(row[0] if row else '').partition(' ')
    count = (int(calls) if kept == day and calls.isdigit() else 0) + add
    if add:
        keep(db, key, f'{day} {count}')
    return count


def tally(db, key, add=0):
    """A running count kept under key; add counts more first. WhatsApp voice notes count their calls that worked and
    failed here, to tell a clip's own failure from the provider's."""
    row = db.execute('SELECT value FROM voice_prefs WHERE key=?', (key,)).fetchone()
    count = (int(row[0]) if row and str(row[0]).isdigit() else 0) + add
    if add:
        keep(db, key, str(count))
    return count
