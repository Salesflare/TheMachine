"""A look at a result just before a run saves it, by code: does the draft fit what this run itself was given and read? Only
what code can tell for sure is looked at, in any language. When something is off, the save is held back once with one line that
says what, and the model saves again, changed or not. Otherwise nothing is added and no model call is made.

Never a block: the second save goes through as it is, and when none comes (the run broke off) the runner saves the one held
back. Not looked at, because code can't tell without being wrong too often: a question whose answer was there, a name that is spelled otherwise, whether
the owner's change is in the draft in full."""
from __future__ import annotations

import datetime as dt
import itertools
import json
import logging
import re

from machine import kinds

LOG = logging.getLogger('personal-assistant')
READ_LIMIT = 2_000_000  # characters of what a run read that are kept to look in; past it nothing is looked at
FAR = 100               # days: a date without a year further off than this may be another year's
SENDS = {'handoff', *kinds.TO_PERSON}

# en nl fr de es it pt ru; Chinese, Japanese and Korean write 12月10日 and 12월 10일
_MONTHS = ('january jan januari janvier januar enero ene gennaio gen janeiro января', 'february feb februari février fevrier fév februar febrero febbraio fevereiro fev февраля',
           'march mar maart mrt mars märz marzo março marco марта', 'april apr avril avr abril abr aprile апреля', 'may mei mai mayo maggio mag maio мая',
           'june jun juni juin junio giugno giu junho июня', 'july jul juli juillet juil julio luglio lug julho июля',
           'august aug augustus août aout agosto ago августа', 'september sep sept septembre septiembre settembre set setembro сентября',
           'october oct oktober okt octobre octubre ottobre ott outubro out октября', 'november nov novembre noviembre novembro ноября',
           'december dec dezember dez décembre decembre déc diciembre dic dicembre dezembro декабря')
_DAYS = ('monday mon maandag lundi montag lunes lunedì lunedi segunda-feira segunda понедельник', 'tuesday tue tues dinsdag mardi dienstag martes martedì martedi terça-feira terça вторник',
         'wednesday wed woensdag mercredi mittwoch miércoles miercoles mercoledì mercoledi quarta-feira quarta среда среду',
         'thursday thu thurs donderdag jeudi donnerstag jueves giovedì giovedi quinta-feira quinta четверг', 'friday fri vrijdag vendredi freitag viernes venerdì venerdi sexta-feira sexta пятница пятницу',
         'saturday sat zaterdag samedi samstag sábado sabado sabato суббота субботу', 'sunday sun zondag dimanche sonntag domingo domenica воскресенье')
MONTHS = {w: n for n, names in enumerate(_MONTHS, 1) for w in names.split()}
DAYS = {w: n for n, names in enumerate(_DAYS) for w in names.split()}
CJK_DAYS = {**{c: n for n, c in enumerate('月火水木金土日')}, **{c: n for n, c in enumerate('一二三四五六')}, **{c: n for n, c in enumerate('월화수목금토일')}}
_M = '|'.join(sorted(map(re.escape, MONTHS), key=len, reverse=True))
_D = '|'.join(sorted(map(re.escape, DAYS), key=len, reverse=True))
_DATE = rf'(?:(?P<d1>\d{{1,2}})(?:st|nd|rd|th|er|e|º|\.)?\s+(?:of\s+|de\s+)?(?P<m1>{_M})\b\.?|(?P<m2>{_M})\b\.?\s+(?P<d2>\d{{1,2}})(?:st|nd|rd|th)?\b)(?:,?\s+(?:de\s+)?(?P<y>20\d\d)\b)?'
DATE = re.compile(rf'(?<![\w-])(?:(?P<w>{_D})\b\.?,?\s+(?:the\s+|de[nr]\s+|le\s+|el\s+|il\s+)?)?{_DATE}(?:,?\s*\((?P<w2>{_D})\))?', re.I)
CJK = re.compile(r'(?:(?P<y>20\d\d)\s*[年년]\s*)?(?P<m>\d{1,2})\s*[月월]\s*(?P<d>\d{1,2})\s*[日号일](?:\s*[(（]?\s*(?:周|星期|礼拜)?(?P<w>[月火水木金土日一二三四五六월화수목금토일])(?:曜日?|요일)?\s*[)）]|\s*(?:周|星期|礼拜)(?P<w2>[一二三四五六日]))?')
ISO = re.compile(r'\b(20\d\d)-(\d\d)-(\d\d)\b')
TIME = re.compile(r'(?<![\d:.,/-])(?<!half )(?<!halb )(?P<h>[01]?\d|2[0-3])(?:(?::|[hu]|\s[hu]\s|\.(?=[0-5]\d\s*(?:uur|uhr)\b))(?P<m>[0-5]\d)(?!\d)|(?=\s*[ap]\.?m\b)|(?=\s?(?:h|uur|uhr)\b)|(?=u\b))(?:\s*(?P<half>[ap])\.?m\b)?', re.I)
CODE = re.compile(r'(?<![\w/.@+-])(?=[\w./-]*\d)(?=[\w./-]*[A-Za-z])[A-Za-z0-9]+(?:[-/][A-Za-z0-9]+)+(?![\w/@-])|(?<![\w/.@-])[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?\b')
MAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
MONEY = re.compile(r'(?:(?P<a>[€$£¥₩]|\b(?:EUR|USD|GBP|CHF)\b)\s?(?P<n>\d[\d.,  \' ]*\d|\d)|(?P<n2>\d[\d.,  \' ]*\d|\d)\s?(?:(?P<b>[€$£¥₩]|(?:EUR|USD|GBP|CHF|euros?|dollars?|pounds?)\b)|(?P<pc>%)))', re.I)
DAY_NUMBER = re.compile(rf'(?<![\w-])({_D})\b\.?,?\s+(?:the|de[nrm]?|le|el|il)?\s*(\d{{1,2}})(?:st|nd|rd|th|er|e|º)?(?![\w:]|\.\d|\s*(?:uur|uhr|h|[ap]\.?m)\b)', re.I)
NUMBER = re.compile(r'\d[\d.,  \' ]*\d|\d')
SHOWN = re.compile(r'(?:[A-Z][a-z]{2} )?(\d{4}-\d\d-\d\d)[ T](\d\d:\d\d)(?::\d\d(?:\.\d+)?)? ?([+-]\d\d:\d\d|Z)?')

FEEDBACK = re.compile(r'^(?:latest_feedback, the owner\'s own words: )?(\{.*"feedback":.*\})\s*(?:\(|$)', re.M)


def _text(value):
    """All the words in what a run was given, however it is wrapped; JSON's own escapes read."""
    if isinstance(value, dict):
        return '\n'.join(_text(v) for k, v in value.items() if k not in ('encrypted_content', 'signature'))
    if isinstance(value, (list, tuple)):
        return '\n'.join(map(_text, value))
    return value if isinstance(value, str) else ''


def _plain(text):
    text = re.sub(r'\\+u([0-9a-fA-F]{4})', lambda m: chr(int(m[1], 16)), text)
    return re.sub(r'\\+[nrt]', ' ', text).replace('\\', '')


def given(told):
    """What a run starts with, as `read` keeps it: the rules and the owner's file, the session so far, the start message."""
    return [('told', _text(told.get('instructions')) + '\n' + _text(told.get('items')) + '\n' + _text(told.get('message')))]


def _args(arguments):
    try:
        said = json.loads(arguments or '{}')
    except ValueError:
        return None, {}
    if not isinstance(said, dict):
        return None, {}
    args = said.get('args')
    return said.get('action'), {**{k: v for k, v in said.items() if k not in ('action', 'args')}, **(args if isinstance(args, dict) else {})}  # some models leave args out


def drafts(args):
    """The messages in what was saved, each as (its action, its words)."""
    found = args.get('next_actions') or args.get('next_action') or []
    found = found.get('actions') or [found] if isinstance(found, dict) else found
    out = []
    for a in found if isinstance(found, list) else ():
        if isinstance(a, dict) and a.get('kind') in SENDS and isinstance(a.get('body'), str) and a['body'].strip():
            out.append((a, a['body']))
    return out


def _near(month, day, today, year=None):
    """The date meant, or None where that can't be told."""
    try:
        if year:
            return dt.date(int(year), month, day)
        near = min((dt.date(y, month, day) for y in (today.year - 1, today.year, today.year + 1)), key=lambda d: abs((d - today).days))
    except ValueError:
        return None
    return near if abs((near - today).days) <= FAR else None


def dates(text, today):
    """[(where it stands, the date, the weekday said with it or None, the words)]"""
    out, near = [], _near
    if any(int(y) not in (today.year, today.year + 1) for y in re.findall(r'\b(?:19|20)\d\d\b', text)):  # it speaks of other years
        near = lambda month, day, on, year=None: _near(month, day, on, year) if year else None  # noqa: E731
    for m in DATE.finditer(text):
        word = (m['m1'] or m['m2']).lower()
        said = m['w'] or m['w2']
        on = near(MONTHS[word], int(m['d1'] or m['d2']), today, m['y'])
        if on and not (word in ('may', 'mar', 'set', 'out', 'ago', 'mag', 'gen') and not (m['m1'] or m['m2'])[0].isupper() and m['m2']):
            out.append((m.start(), on, DAYS[said.lower()] if said else None, m[0].strip()))
    for m in CJK.finditer(text):
        said = m['w'] or m['w2']
        on = near(int(m['m']), int(m['d']), today, m['y']) if 1 <= int(m['m']) <= 12 else None
        if on:
            out.append((m.start(), on, CJK_DAYS[said] if said else None, m[0].strip()))
    for m in ISO.finditer(text):
        try:
            out.append((m.start(), dt.date(int(m[1]), int(m[2]), int(m[3])), None, m[0]))
        except ValueError:
            pass
    return sorted(out, key=lambda x: x[0])


def wrong_weekday(texts, evidence, today):
    """A weekday that isn't the date's. One that stands so in the evidence is somebody else's words: left alone."""
    for text in texts:
        for _, on, said, words in dates(text, today):
            if said is not None and on.weekday() != said and words.lower() not in evidence.lower():
                return f'"{words}" does not fit: {on.isoformat()} is a {on:%A}'
    return None


def _value(text):
    """A number as written in any of these languages, or None."""
    text = re.sub(r"[  ' ]", '', text).rstrip('.,')
    cut = max(text.rfind('.'), text.rfind(','))
    if cut >= 0 and (len(text) - cut - 1 != 3 or {'.', ','} <= set(text)):
        whole, part = re.sub(r'[.,]', '', text[:cut]), text[cut + 1:]
    else:
        whole, part = re.sub(r'[.,]', '', text), ''
    try:
        return round(float(whole + '.' + (part or '0')), 2)
    except ValueError:
        return None


def _made(value, known):
    """Whether an amount follows from two others: a sum, a difference, so many times, a part of it, with or without a percentage."""
    near = lambda x: abs(x - value) < max(0.011, abs(value) * 0.0001)  # noqa: E731 - cents, however it was rounded
    known = sorted(known)[-400:]
    if any(near(a / 2) or near(a * 2) for a in known):
        return True
    if any(near(a + b) or near(a - b) or near(b - a) or near(a * b) or (b and near(a / b)) or near(a * b / 100) or near(a * (1 + b / 100))
           or near(a * (1 - b / 100)) or near(a / (1 + b / 100)) or (b and near(100 * a / b)) or (a and near(100 * b / a))
           or (a and near(100 * abs(a - b) / a)) or (b and near(100 * abs(a - b) / b)) for a, b in itertools.combinations_with_replacement(known, 2)):
        return True
    big = [k for k in known if k >= 1][-60:]
    return any(near(a + b + c) or near(a * b + c) or near(a * c + b) or near(b * c + a) for a, b, c in itertools.combinations(big, 3))


def _miscopied(value, known):
    """The amount it is a slip of: two digits that changed places, or one digit that is another. Any other new amount may be
    worked out in more steps than code can follow (so many people, less a discount, with tax), so it is left alone."""
    a = f'{value:.2f}'
    exact = len(a.replace('.', '').strip('0'))  # a round sum differs from another in one digit by chance
    if value < 100:
        return None
    for k in known:
        b = f'{k:.2f}'
        off = [i for i in range(len(a)) if a[i] != b[i]] if len(a) == len(b) else ()
        if len(off) == 1 and exact >= 4 or exact >= 3 and len(off) == 2 and off[1] == off[0] + 1 and a[off[0]] == b[off[1]] and a[off[1]] == b[off[0]]:
            return k
    return None


def unknown_figure(texts, evidence):
    """A reference or an address in a draft that nothing this run was given or read holds, or an amount copied with a slip."""
    packed = re.sub(r'[\s().-]', '', evidence).lower()
    known = {v for m in NUMBER.finditer(evidence) if (v := _value(m[0])) is not None and v < 1e9}
    known |= {v for m in NUMBER.finditer(evidence) for piece in re.split(r"[  ' ]|,\s", m[0]) if (v := _value(piece)) is not None and v < 1e9}
    for text in texts:
        for m in MAIL.finditer(text):
            if m[0].lower().rstrip('.') not in evidence.lower():
                return f'{m[0]} is in nothing you were given or read'
        bare = MAIL.sub(' ', re.sub(r'https?://\S+', ' ', text))
        for m in CODE.finditer(bare):
            code = re.sub(r'[\s().-]', '', m[0]).lower()
            if len(re.sub(r'\D', '', code)) >= 4 and len(code) >= 6 and code not in packed:
                return f'{m[0]} is in nothing you were given or read'
        for m in MONEY.finditer(bare):
            value = _value(m['n'] or m['n2'])
            if value and value not in known and (meant := _miscopied(value, known)) and not _made(value, known):
                return f'{m[0].strip()} is in nothing you were given or read; {meant:,.2f}'.removesuffix('.00') + ' is'
    return None


def unknown_recipient(args, evidence):
    """An address to send to that stands nowhere: made up, or misspelled."""
    low = evidence.lower()
    for action, _ in drafts(args):
        found = [*(action.get('to') if isinstance(action.get('to'), list) else [action.get('to')]), *(action.get('cc') or ()), *(action.get('bcc') or ()), action.get('to_email')]
        for address in found:
            if isinstance(address, str) and '@' in address and (m := MAIL.search(address)) and m[0].lower() not in low:
                return f'the recipient {m[0]} is in nothing you were given or read'
    return None


def _moment(value, zone):
    m = SHOWN.fullmatch(str(value or '').strip())
    if not m or not m[3]:
        return None
    return dt.datetime.fromisoformat(f'{m[1]}T{m[2]}{m[3].replace("Z", "+00:00")}').astimezone(zone)


def meetings(read, zone):
    """The timed meetings this run read (meeting_notes of a day), as (start, end, title). Not those in its start (machine/app/days_ahead.py): that says
    itself whether a time is taken, and a look here held almost only drafts that rightly decline it."""
    out = []
    for kind, text in read:
        if kind != 'meeting_notes':
            continue
        try:
            found = json.loads(text)
            rows = found['meetings']
        except (ValueError, KeyError, TypeError):
            continue
        for m in rows if isinstance(rows, list) else ():
            a, b = _moment(m.get('start'), zone), _moment(m.get('end'), zone)
            if a and b and a < b < a + dt.timedelta(hours=16) and not m.get('all_day'):
                out.append((a, b, str(m.get('title') or '')))
    return out


def times(text, today):
    """[(the moment, its words)]: each time that stands after a date in the same sentence, or right before it."""
    out = []
    for part in re.split(r'(?<=[a-zà-ÿ)][.!?])\s+|\n+', text):
        on = dates(part, today)
        if len({d for _, d, _, _ in on}) != 1:
            continue  # no date, or more than one: which time is whose can't be told
        out += [(dt.datetime.combine(on[0][1], at), words) for at, words in clocks(part)]
    return out


def clocks(text):
    """[(the time of day, its words)] in a text; one that may be something else ("6 h" can be how long) is left out."""
    out = []
    for m in TIME.finditer(text):
        hour = int(m['h'])
        if m['half']:
            hour = hour % 12 + (12 if m['half'].lower() == 'p' else 0)
        elif not m['m'] and hour < 7:
            continue
        out.append((dt.time(hour, int(m['m'] or 0)), m[0].strip()))
    return out


def clash(args, read, zone, today):
    """A time in a draft inside a meeting this run read, when neither the draft nor the note is about that meeting."""
    taken = meetings(read, zone)
    if not taken:
        return None
    note = ' '.join(str(args.get(k) or '') for k in ('body', 'reply', 'title'))
    for action, text in drafts(args):
        about = f"{text} {note} {action.get('subject') or ''} {' '.join(map(str, action.get('to') or ()))} {action.get('to_name') or ''}".lower()
        for at, words in times(text, today):
            for a, b, title in taken:
                if not a.replace(tzinfo=None) <= at < b.replace(tzinfo=None) or at == a.replace(tzinfo=None) and re.search(
                        r'(?i)\d\s*(?:[ap]\.?m\.?|uhr|uur|h)?\s*(?:[-–—]|to|till?|until|tot|bis|à|a|al|até)\s*' + re.escape(words), text):
                    continue  # the end of a span ("from 1:00 to 3:00 pm"), as that meeting begins
                own = [w for w in re.findall(r'\w{2,}', title.lower()) if not w.isdigit() and (len(w) > 3 or not w.isascii())]
                if not own or any(w in about for w in own):
                    continue  # the draft or the note speaks of it
                if any(f'{e:%H:%M}' in note or f'{e.hour}:{e:%M}' in note for e in (a, b)):
                    continue  # the owner is told
                return f'{words} on {at:%A %Y-%m-%d} is during "{title[:60]}" ({a:%H:%M} to {b:%H:%M}) in the owner\'s calendar'
    return None


def _dated(text, today):
    """{a weekday: the day of the month said with it}: "Wednesday the 16th", "Wed 16 December"."""
    out = {on.weekday(): on.day for _, on, said, _ in dates(text, today) if said is not None}
    for m in DAY_NUMBER.finditer(text):
        weekday, number = DAYS[m[1].lower()], int(m[2])
        first = today + dt.timedelta(days=(weekday - today.weekday()) % 7)
        if any((first + dt.timedelta(days=7 * n)).day == number for n in range(5)):  # else it is a time or a count
            out.setdefault(weekday, number)
    return out


def lost_date(args, old, today):
    """A date the draft before had with its weekday, of which a new draft keeps the weekday alone. old: the texts of the drafts before."""
    for _, text in drafts(args):
        now, on = _dated(text, today), {d.day for _, d, _, _ in dates(text, today)}
        for before in old:
            had = _dated(before, today)
            if now.items() - had.items():
                continue  # another day is offered now: the old one may well be the one that is off
            for weekday, number in had.items():
                word = next((m[0] for m in re.finditer(rf'(?<![\w-])(?:{_D})(?![\w-])', text, re.I) if DAYS[m[0].lower()] == weekday and len(m[0]) > 3), None)
                if word and weekday not in now and number not in on:
                    return f'the draft before said which {word} it is (the {number}), this one says only "{word}"'
    return None


def _words(text):
    return ' '.join(re.findall(r'\w+', text.lower()))


def same_draft(args, before, asked):
    """After a message of the owner's in the chat: the draft from before it, word for word. A question may leave it so."""
    if not asked or re.search(r'[?？]', asked) or args.get('outcome') not in (None, 'needs_you', 'answered') or any(
            args.get(k) for k in ('send_now', 'do_now', 'rename', 'snooze_until')):
        return None
    now = [_words(body) for _, body in drafts(args)]
    if now and all(n in before for n in now):
        return 'the draft is word for word the one from before the owner\'s last message, which asked for something'
    return None


def no_draft(args, earlier):
    """The rules' own words for "check the draft and send it" on a save that holds no draft, and none was saved before."""
    if earlier or drafts(args) or args.get('next_actions') or args.get('next_action'):
        return None
    if re.search(r'\bcheck the draft\b', str(args.get('needs') or ''), re.I) or args.get('response_options') or args.get('still_owed') or re.match(
            r'\s*(?:(?:a|the|your|your reply|i|i[’\']ve|i have)\s+)?(?:draft(?:ed)?\s+(?!(?:is\s+)?not\b)\w|reply (?:is )?drafted\b)', str(args.get('body') or ''), re.I):
        return 'the note speaks of a draft, but next_actions holds none, so the owner sees no draft'
    return None


LINE = 'One check before this is saved: {}. Save it again, right; or the same again when it is meant so. Say nothing about this check to the owner.'


def look(args, read, before, asked, now, old=()):
    """The first thing that is off in what was saved, in a few words, or None."""
    if sum(len(t) for _, t in read) > READ_LIMIT:
        return None
    evidence = _plain('\n'.join(t for _, t in read))
    today, texts = now.date(), [body for _, body in drafts(args)]
    texts += [str(a.get('subject')) for a, _ in drafts(args) if a.get('subject')]
    return (no_draft(args, before) or same_draft(args, before, asked) or unknown_recipient(args, evidence) or wrong_weekday(texts, evidence, today)
            or lost_date(args, old, today) or clash(args, read, now.tzinfo, today) or unknown_figure(texts, evidence))


def before(run, name, arguments, now):
    """The refusal a save gets instead of going through, once a run and only when something is off in it; None: it goes through.
    The app takes one result a run, so it is looked at first. The runner keeps what was held back (Runner.save_held)."""
    try:
        action, args = _args(arguments)
        if action != 'prepare' or run.checked or args.get('send_now') or args.get('do_now'):  # those the owner approved
            return None
        run.checked = True
        drafts_before, asked = earlier(run.before, run.told)
        if off := look(args, run.read, drafts_before, asked, now.astimezone(), last_drafts(run.before)):
            LOG.info('engine check held a save once chars=%s', len(off))
            return json.dumps({'error': LINE.format(off)}, ensure_ascii=False)
    except Exception as error:  # noqa: BLE001 - a check never stands in the way of a result
        LOG.error('engine check failed error=%s', type(error).__name__)
    return None


def taken_up(run, items):
    """After a restart of the app: what this run had held back, from its own steps since its last fold (runtime_items.left).
    A text the journal hid a secret in is never saved for the owner: the model has seen the remark and saves again."""
    asked = {i['id']: i for i in items if i.get('type') == 'call'}
    for i in items:
        call = asked.get(i.get('call')) if i.get('type') == 'result' and str(i['output']).startswith('{"error": "' + LINE[:LINE.index('{')]) else None
        if call:
            run.checked = True
            run.held = None if '[redacted:' in call['arguments'] else {'call': call['id'], 'name': call['name'], 'arguments': call['arguments']}


def instead(run, said):
    """The call to do: when a save was held back and the run now wants to end stuck, the save that was held."""
    return {**said, 'arguments': run.held['arguments']} if run.held and _args(said['arguments'])[0] == 'preparation_blocked' else said


def after(run, name, arguments, output):
    """What a call gave: kept to look in, until the result is saved."""
    action, _ = _args(arguments)
    if action not in ('prepare', 'preparation_blocked'):
        if not run.checked:
            run.read.append((action or name, output))
    elif not output.startswith('{"error"'):
        run.held, run.read = None, []


def last_drafts(items):
    """The texts of the drafts in the last result saved earlier in this session."""
    for item in reversed(list(items or ())):
        action, args = _args(item.get('arguments')) if isinstance(item, dict) and item.get('arguments') else (None, {})
        if action == 'prepare' and drafts(args):
            return [body for _, body in drafts(args)]
    return []


def earlier(items, told=()):
    """The drafts saved earlier in this session, and the owner's message this run is about ('' when none)."""
    kept = set()
    for item in items or ():
        action, args = _args(item.get('arguments')) if isinstance(item, dict) and item.get('arguments') else (None, {})
        if action == 'prepare':
            kept |= {_words(body) for _, body in drafts(args)}
    for m in FEEDBACK.finditer(told[0] if told else ''):  # as machine/app/start_status.py gives it, never what a message says
        try:
            said = json.loads(m[1])
        except ValueError:
            continue
        if isinstance(said, dict) and said.get('source') in ('dashboard', 'telegram') and str(said.get('feedback') or '').strip():
            return kept, said['feedback'].strip()
    return kept, ''
