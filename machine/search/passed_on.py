"""What others wrote about someone the Machine doesn't know: "when does the roofer come?" while Dad wrote "the roofer won't come before
March". Ask still says that it doesn't know who the roofer is, and may add what a message says, with who wrote it and when
(machine/search/ask.py _maybe_lines and parse; the messages: machine/app/search_ask.py search_ask_naming).

The answer's turn gives that on a line of its own, and code decides whether it is kept: only from a message that names what
they are (or, when none does, one the search found for the question, as it may be in another language), or one right beside it in the same chat; and with anything about health, money, a bank, law or insurance only from a
message the owner wrote. The turn says whether it is of that kind, by meaning, so in every language; said unclearly, it is.
Nothing is kept about who anyone is."""
import datetime as dt
import re

SAID = re.compile(r'^[ \t*_#]{0,30}SAID\b[*_: \t]{0,9}\[?(\d{1,2})\]?[*_ \t]{0,9}\|[ \t]{0,9}([^|\n]{0,60})\|[ \t]{0,9}([^\n]{1,900})$', re.M)
ANY = re.compile(r'^[ \t*_#]{0,30}SAID\b.*$', re.M)  # also one that isn't written as asked: never shown
MOST = 300  # characters of it


def lines(scope, found, data):
    """How the answer's turn may pass on what a message says, or nothing when no message here names what they are."""
    at = {s['id']: n for n, s in enumerate(found, 1)}
    naming, beside = ([str(n) for n in sorted(at[i] for i in scope.get(key) or () if i in at)] for key in ('naming', 'by_naming'))
    if not naming:
        return []
    return [f'Messages {", ".join(naming)} may speak of “{data(scope["unknown"])}”, by that or a word for it in any language' + (f', and {", ".join(beside)} were said right beside those' if beside else '') + '. When it is not plain who that is, but one of these '
            'answers what they ask, keep the sentence that you do not know who that is and add a line of its own after it: SAID, that message\'s number, | yes or no, | one short sentence in the language of the question: who '
            'wrote it (the name exactly as it stands on that message, never translated; “you” for their own), the day it was written as a date (October 20, never “Saturday”) and what it says of what they ask. yes when the one asked about or the question has to do with health, money, a bank, law or insurance, and when in doubt; else no. When two differ, the latest. '
            'No SAID line when the writer means their own (“my roofer”) and they do not ask about that writer\'s, when they ask who that is, or when none speaks of that person or answers it. Like: SAID 3 | no | Dad wrote on October 20 that the roofer won\'t come before March.']


def take(text, found, scope):
    """(the reply without that line, the sentence, its message's number); '' and 0 when there is none that may be passed on."""
    line, text = SAID.search(text), ANY.sub('', text).strip()
    if not line:
        return text, '', 0
    n, kind, said = int(line[1]), line[2].strip(' *_.').casefold(), ' '.join(re.sub(r'\s{0,9}\[[A-Z]?\d{1,2}\]|[*_#`]', '', line[3]).split())
    allowed = {*((scope or {}).get('naming') or ()), *((scope or {}).get('by_naming') or ())}
    if not 1 <= n <= len(found) or found[n - 1]['id'] not in allowed or not said or len(said) > MOST:
        return text, '', 0
    source = found[n - 1]
    own = source['from'] == 'You'
    if kind != 'no' and not own:
        return text, '', 0
    day = dt.datetime.fromisoformat(source['at'].replace('Z', '+00:00')).astimezone((scope or {}).get('tz') or dt.timezone.utc)
    name = next(iter(re.findall(r'\w+', source['from'])), '')
    if not re.search(rf'(?<!\d)0?{day.day}(?!\d)', said) or not own and name.casefold() not in said.casefold():  # always with who and when
        said = (f"{day:%Y-%m-%d}: " if own else f"{source['from'] or '?'}, {day:%Y-%m-%d}: ") + said
    return text, said, n
