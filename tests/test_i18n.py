"""Languages (i18n/, i18n.py, glossary.md): the catalogs are complete and follow the glossary, the moved areas of the
dashboard have no English outside the catalog, and server text and dates read in the owner's language."""
import datetime as dt
import json
import pathlib
import re
import sys
import tempfile
import unittest
from unittest import mock

import i18n
from machine import locale_prefs
import machine.prompts.profile as machine_prompts_profile
import machine.prompts.review as machine_prompts_review
import machine.store.cards as machine_store_cards

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import i18n_extract  # noqa: E402
from translate import form_in, holes_ok, term_in  # noqa: E402

LANGS = [code for code in locale_prefs.LANGUAGES if code != 'en']
HOLE = re.compile(r'\{\d*\}')


def load(name):
    return json.loads((ROOT / 'i18n' / name).read_text(encoding='utf-8'))


def forms(value):
    return list(value.values()) if isinstance(value, dict) else [value]


def glossary():
    """(names, terms): names stay verbatim; terms {english: {lang: [accepted forms]}}."""
    text = (ROOT / 'i18n' / 'glossary.md').read_text(encoding='utf-8')
    names_part = text.split('## Names', 1)[1].split('## Terms', 1)[0]
    names_line = ' '.join(line for line in names_part.splitlines()[3:] if line.strip())
    names = [re.sub(r'\s*\(.*?\)', '', n).strip() for n in re.sub(r'\(.*?\)', '', names_line).rstrip('.').split(',')]
    table = text.split('## Terms', 1)[1].split('##', 1)[0]
    rows = [[c.strip() for c in line.strip('|').split('|')] for line in table.splitlines() if line.startswith('|')]
    head, terms = rows[0], {}
    for row in rows[2:]:
        terms[row[0]] = {head[i]: [f.strip() for f in row[i].split(',')] for i in range(1, len(head))}
    exceptions = set(re.findall(r'^- `(.+?)`', text.split('## Exceptions', 1)[1].split('##', 1)[0], re.M)) if '## Exceptions' in text else set()
    return [n for n in names if n], terms, exceptions


SLOT = re.compile(r'\$\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}')
PICKED = re.compile(r"\?\s*'([^'\n]*)'\s*:\s*'([^'\n]*)'\s*$|\|\|\s*'([^'\n]*)'\s*$")


def slot_words(code, en):
    """English words a template picks for a slot of a sentence, that the catalog doesn't have as a text of their own."""
    code, out = i18n_extract._uncomment(code), []
    for literal, start in i18n_extract.literals(code):
        if code[start] != '`':
            continue
        slots = []
        text = SLOT.sub(lambda m: (slots.append(m[1]), f'\x01{len(slots) - 1}\x02')[1], literal)
        for part in re.split(r'<[^>]*>|\n', text):
            if len(re.findall(r'[A-Za-z]{2,}', part)) < 2 or re.search(r'[<>="#]|\dpx|, sans-serif|gradient', part):
                continue
            for m in re.finditer('\x01(\\d+)\x02', part):
                picked = PICKED.search(slots[int(m[1])])
                words = [w for w in picked.groups() if w and re.fullmatch(r"[a-z][a-z' ]+", w) and w not in en] if picked else []
                if words:
                    out.append(f"{'|'.join(words)} in " + re.sub('\x01\\d+\x02', '${}', part).strip())
    return out


class CatalogTest(unittest.TestCase):
    def test_every_translation_keeps_the_placeholders(self):
        # Pull requests change the English only: a key another language doesn't have yet (or has in another shape, or
        # still has after the English changed) is the daily translator's (scripts/translate.py), and main may show
        # English there for a day. scripts/release.py cut refuses a release with anything missing.
        en = load('en.json')
        self.assertTrue(en)
        for lang in LANGS:
            cat = load(f'{lang}.json')
            with self.subTest(lang=lang):
                for key, value in cat.items():
                    if key not in en or type(value) is not type(en[key]):
                        continue
                    for form in forms(value):
                        # with two or more they are numbered, so a count and a name can't trade places unseen
                        self.assertTrue(holes_ok(key, form), f'{lang}: {key!r} -> {form!r}')
                        self.assertNotIn('—', form, f'{lang}: no em dashes ({key!r})')

    def test_plural_entries_have_each_languages_forms(self):
        # CLDR: Russian one, few, many and other; Chinese, Japanese and Korean other only; the rest one and other
        want = {'ru': {'one', 'few', 'many', 'other'}, 'zh-CN': {'other'}, 'ja': {'other'}, 'ko': {'other'}}
        for lang in LANGS:
            bad = [k for k, v in load(f'{lang}.json').items() if isinstance(v, dict) and set(v) != want.get(lang, {'one', 'other'})]
            self.assertEqual(bad, [], lang)

    def test_english_count_forms_keep_the_placeholders(self):
        # "1 run" or "once" in the English one form has no {} to keep, so the translator refuses every language whose
        # one form must carry it (Russian's one is also 21, French's also 0) and leaves the entry in English.
        bad = [k for k, v in load('en.json').items() if isinstance(v, dict)
               and any(sorted(HOLE.findall(form)) != sorted(HOLE.findall(k)) for form in v.values())]
        self.assertEqual(bad, [])

    def test_a_context_is_never_shown(self):
        # "Items (an order)" tells one Items from another in the code and to the translator: people read "Items"
        bad = [k for k, v in load('en.json').items() for form in forms(v) if i18n_extract.CONTEXT.search(form) and form.count('(') == 1]
        self.assertEqual(bad, [], 'its English in en.json is the text without the part in brackets')

    def test_the_catalogs_are_sorted(self):
        # Sorted keys, one per line: pull requests that add different strings merge without conflicts.
        bad = [p.name for p in i18n_extract.unsorted()]
        self.assertLessEqual({f'{lang}.json' for lang in LANGS}, {p.name for p in i18n_extract.CATALOG.glob('*.json')})
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(i18n_extract, 'CATALOG', pathlib.Path(folder)):
            pathlib.Path(folder, 'xx.json').write_text('{"b": "B", "a": "A"}', encoding='utf-8')
            self.assertEqual([p.name for p in i18n_extract.unsorted()], ['xx.json'])
        self.assertEqual(bad, [], 'not in sorted form; fix with: python3 scripts/i18n_extract.py --sort')

    def test_the_catalogs_follow_the_glossary(self):
        names, terms, exceptions = glossary()
        self.assertIn('Graph', names)
        self.assertIn('to-do', terms)
        self.assertIn('Signal', names)  # the app, beside the term signal
        for term, english, counts in (('to-do', 'Find a to-do', True), ('to-do', 'To-dos', True), ('to-do', 'to-door', False),
                                      ('snooze', 'Snoozed', True), ('Ready', 'ready', False), ('skill', 'SKILL.md', False),
                                      ('signal', 'a signal', True), ('signal', 'Signals you set', True),
                                      ('signal', 'Signal sent you two signals', True), ('signal', 'Read it in Signal', False)):
            self.assertEqual(term_in(term, english, names), counts, english)
        # a separable verb counts split around its object, within one clause
        self.assertTrue(form_in(['overdragen', 'draag over'], 'Draag een gesprek over, ontdek wie iemand kent'))
        self.assertFalse(form_in(['overdragen', 'draag over'], 'Draag het, ontdek wie er iets over weet'))
        en, problems = load('en.json'), []
        for lang in LANGS:
            cat = load(f'{lang}.json')
            for key, value in cat.items():
                if key in exceptions:
                    continue
                text = ' '.join(forms(value))
                for name in names:
                    if re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', key) and name not in text:
                        problems.append(f'{lang}: keep {name!r} in {key!r} -> {text!r}')
                for term, by_lang in terms.items():
                    if term_in(term, key, names) and not form_in(by_lang[lang], text):
                        problems.append(f'{lang}: {term!r} reads {by_lang[lang][0]!r} in {key!r} -> {text!r}')
        self.assertEqual(problems, [], '\n'.join(problems[:40]))
        self.assertTrue(en)

    def test_the_machine_keeps_one_gender_in_each_language(self):
        # glossary.md, "The Machine is she (and he in Dutch)": forms that are always wrong for The Machine, an owner's
        # Machine, the assistant and The Machine speaking for itself
        wrong = {
            'nl': r'\bMachine (?:kan|heeft|wil|zet|doet) haar\b',
            'fr': r'\b(?:[Ll]e|[Dd]u|[Aa]u|[Uu]n|[Cc]e) Machine\b|(?:\b[Ll]’|\b[Uu]n |\b[Vv]otre )assistant\b(?!e)|\b[Jj]e suis (?:bloqué|prêt|connecté|occupé)\b(?!e)|\b[Jj]e continue tout seul\b',
            'de': r'\b(?:[Dd]er|[Dd]en|[Dd]es|[Ee]in|[Ee]inen|[Dd]ein|[Dd]einen) (?:KI-)?Assistent(?:en)?\b|\b(?:[Dd]einem|[Dd]einen|[Ss]einem|[Ee]inem|[Ee]inen) Machine\b',
            'es': r'\b(?:[Ee]l|[Dd]el|[Aa]l|[Uu]n) (?:propio )?(?:asistente|Machine)\b|\b[Ee]stoy (?:listo|atascado|seguro|ocupado)\b',
            'it': r'\b(?:[Ii]l|[Dd]el|[Aa]l|[Nn]el|[Uu]n|[Tt]uo|[Ss]uo) (?:tuo |suo )?(?:Machine|assistente)\b|\b[Ss]ono (?:riuscito|bloccato|pronto)\b',
            'pt-BR': r'\b(?:[Oo]|[Dd]o|[Nn]o|[Aa]o|[Pp]elo|[Uu]m) (?:próprio )?(?:assistente|Machine)\b|\b[Ee]stou (?:pronto|preso)\b|\b[Ee]u continuo sozinho\b',
            'ru': r'\bMachine (?:готов|подключен|занят|сам|прочитал|подготовил|нашёл|нашел)\b|\b[Яя] (?:застрял|готов|занят|сам)\b|\b(?:[Вв]аш|[Сс]вой) (?:Machine|ассистент)\b',
        }
        self.assertLessEqual(set(wrong), set(LANGS))
        for lang, text in (('nl', 'De Machine heeft haar mail'), ('fr', 'Le Machine lit'), ('de', 'Der Assistent liest'),
                           ('es', 'El asistente lee'), ('it', 'Il Machine legge'), ('pt-BR', 'O assistente lê'), ('ru', 'Machine готов')):
            self.assertRegex(text, wrong[lang])
        problems = [f'{lang}: {key!r} -> {text!r}' for lang, pattern in wrong.items()
                    for key, value in load(f'{lang}.json').items() for text in forms(value) if re.search(pattern, text)]
        self.assertEqual(problems, [], '\n'.join(problems[:40]))
        self.assertIn('## The Machine is "she"', (ROOT / 'i18n' / 'glossary.md').read_text(encoding='utf-8'))

    def test_owners_read_the_machine_not_openclaw(self):
        # Owners don't know what OpenClaw is: a status or error line says The Machine. OpenClaw stays only where it is
        # what the owner deals with: the OpenClaw app on an Android phone, and terminal-only text (setup errors, commands to type).
        allowed = {
            # Android: The Machine app first; the owner can still install and pair the OpenClaw app on their phone
            'Use the OpenClaw app instead',
            'In the OpenClaw app on your phone, add a Gateway and scan this code, or copy it and paste it there:',
            'Install OpenClaw from Google Play on your Android phone.',
            'The notifications on your Android phone, through the OpenClaw app.',
            '{} is connected. Now allow notification access for OpenClaw on the phone.',
            '{} is paired but not connected. Open the OpenClaw app on it.',
            'OpenClaw',  # "{} is not connected. Open {} on it." for a phone paired through it
            'Open the OpenClaw app on the phone.',
            'Uses OpenClaw’s notification feed, plus a catch-up check of your phone.',
            'No Android phone is paired with OpenClaw',
            # Only for an owner who ran `assistant openclaw unused` and whose OpenClaw folder is gone since (machine/engine/own_move.py)
            'OpenClaw’s folder is missing or not complete. Your Machine still needs the notes, skills and tool rules in it.',
            # Routines: only shown to an owner who made scheduled jobs in OpenClaw themselves (machine/routines/routine_imports.py)
            # What's new, on an owner's own computer: The Machine from their own OpenClaw (docs/ai-connections.md, From OpenClaw)
            'Use me from OpenClaw',
            'You can ask your own OpenClaw about your to-dos, people and routines. Connect it under Settings, Apps: one command, with skills that tell it when to ask me.',
            # a to-do's run that didn't start, on an owner's own computer: what is out of date is their OpenClaw (start_message.REFUSED_REASON)
            'Your OpenClaw is too old to work here without its own connection to The Machine. Update OpenClaw, then tap Try again.',
            'From your OpenClaw jobs. Each one ran once to show you.',
            'Turn off the old OpenClaw job?',
            'This Machine takes its AI from OpenClaw’s settings.',  # own_ai.place: only said where OpenClaw is
            # Settings, Model: only on an owner's own computer where OpenClaw still runs beside a finished ChatGPT sign-in, with the command that stops it
            'The Machine doesn’t need OpenClaw anymore. To turn it off:',
            # and only there: work that kept failing in our own engine and that OpenClaw does for a day (machine/engine/steps_back.py)
            'OpenClaw does some work for now',
            # A routine that would run twice, once in the owner's own OpenClaw beside The Machine (machine/app/routines.py)
            'OpenClaw still has this as a job of its own. Turn it off there first, then add it here.',
            # Learning, Bring these in: only shown when OpenClaw's own notes (MEMORY.md, USER.md) hold something to keep (machine/learning/bring_in.py)
            'From your OpenClaw notes. Only what you tick is kept.',
            # Terminal: `assistant` setup errors and commands to type
            'No OpenClaw Gateway systemd unit found',
            'This Machine takes its AI from OpenClaw’s settings.',  # `assistant ai`, where OpenClaw decides
            'OpenClaw could not remove the Telegram bot: {}',
            'Sign in to LinkedIn once in the OpenClaw browser first: openclaw browser --browser-profile openclaw open https://www.linkedin.com/login',
            'Sign in to X once in the OpenClaw browser first: openclaw browser --browser-profile openclaw open https://x.com/login',
            'The OpenClaw plugin changes too: it takes effect after openclaw plugins reload personal-assistant-bridge.',
        }
        found = {key for key in load('en.json') if 'OpenClaw' in key}
        self.assertEqual(sorted(found - allowed), [], 'say The Machine (or reword) instead of OpenClaw, or allow it here with why')
        self.assertEqual(sorted(allowed - found), [], 'no longer in en.json: take it off the list')

    def test_the_moved_areas_have_no_english_outside_the_catalog(self):
        # A new string in a moved area: add it with `python3 scripts/i18n_extract.py --add` (the daily translator
        # writes the other languages), or list it in i18n/not-ui.json when nobody reads it as is.
        self.assertEqual(i18n_extract.missing(), {})
        # each place it reads from still has its strings
        self.assertGreater(len(i18n_extract.dashboard_strings()), 1000)
        self.assertGreater(len(i18n_extract.server_strings()), 50)
        self.assertGreater(sum(map(len, i18n_extract.plugin_strings().values())), 10)
        self.assertGreater(len(i18n_extract.viewer_strings()), 10)


    def test_a_sentence_the_server_makes_for_a_to_do_or_needs_you_is_in_every_catalog(self):
        # "I tried twice but couldn't finish this" stayed English in a Dutch app, and "{} is not fully set up yet" was read
        # into another frame, half Dutch: neither was in a catalog, since only a plain string in a dict was looked at.
        found = {text for texts in i18n_extract.server_strings().values() for text in texts}
        said = {'I tried twice but couldn’t finish this. Tap Try again, or change the request.', '{} is not fully set up yet ({}).',
                'I couldn’t start this. Tap Try again, or change the request.', 'not signed in to Google yet'}
        self.assertLessEqual(said, found)
        for lang in LANGS:
            self.assertEqual([text for text in said if not load(f'{lang}.json').get(text)], [], lang)

    def test_a_count_with_one_word_is_read_from_a_plural_pair(self):
        # "64 organizations" under the Organizations title stayed English in every language: the extractor skipped
        # "{} organizations" (one word after the count), so no catalog had it.
        self.assertLessEqual({'{} organization', '{} organizations', '{} person', '{} people'}, set(i18n_extract.dashboard_strings()))
        self.assertTrue(all(load(f'{lang}.json').get('{} organizations') for lang in LANGS + ['en']))

    def test_the_stale_key_report_names_keys_no_code_reads(self):
        # python3 scripts/i18n_extract.py --stale: pruned by hand once a month, since each key lives in every catalog
        fake = {'Language': 'Language', 'A key no code reads': 'A key no code reads',
                '{} meetings': {'one': '{} meeting', 'other': '{} meetings'}}
        with mock.patch.object(i18n_extract, 'catalog', lambda lang: fake):
            self.assertEqual(i18n_extract.stale(), ['A key no code reads'])

    def test_no_words_are_glued_to_a_value(self):
        # "'Hand to '+name" reads English in every language: the page translates a line only when a catalog entry
        # frames it, so write t('Hand to {}', name) and add "Hand to {}" to en.json.
        planted = "<style></style><script>const a=name=>'Zz words for '+name+' and more';</script>"
        self.assertEqual([lit for lit, _ in i18n_extract.glued(planted)], ['Zz words for ', ' and more'])
        found = i18n_extract.glued()
        self.assertEqual(found, [], '\n'.join(f'{lit!r} in {ctx}' for lit, ctx in found[:30]))

    def test_a_count_in_two_forms_is_a_plural_entry(self):
        """t(['{} guest','{} guests'], n): with one plain text in the catalog, languages with more forms get none."""
        self.assertEqual(i18n_extract.pairs("x(t(['{} guest (new)','{} guests (new)'],n))"), [('{} guest (new)', '{} guests (new)')])
        en, plain = i18n_extract.catalog('en'), []
        for path in sorted((ROOT / 'dashboard').glob('*.js')):
            plain += [f'{path.name}: {other}' for _one, other in i18n_extract.pairs(path.read_text(encoding='utf-8')) if not isinstance(en.get(other), dict)]
        self.assertEqual(plain, [])

    def test_no_english_word_is_put_into_a_sentence(self):
        """`${who} ${many?'get':'gets'} this thread`: the word stays English inside every translated sentence. Write one
        whole sentence per case."""
        self.assertEqual(slot_words("`${who} ${many?'get':'gets'} this thread`", {}), ["get|gets in ${} ${} this thread"])
        self.assertEqual(slot_words("`${name||'them'} asks this`", {'them': 'them'}), [])
        en, found = i18n_extract.catalog('en'), []
        for path in sorted((ROOT / 'dashboard').glob('*.js')):
            found += [f'{path.name}: {line}' for line in slot_words(path.read_text(encoding='utf-8'), en)]
        self.assertEqual(found, [])


    def test_a_connected_ais_read_lines_say_what_it_did(self):
        # "Read the brief" in Settings, Activity reads as a command too: translated as one ("Brief lezen", 概要を読む)
        # until glossary.md said what each means, which the daily translator sends with it
        from machine import ai_access
        import translate
        means = translate.glossary()['means']
        reads = sorted({w for w in ai_access.TOOL_WORDS.values() if w.startswith('Read ')})
        self.assertTrue(reads)
        self.assertEqual([w for w in reads if 'past tense' not in means.get(w, '').lower()], [])

    def test_every_language_marks_only_the_label_of_a_briefings_part(self):
        for path in sorted(i18n_extract.CATALOG.glob('*.json')):
            strings = json.loads(path.read_text(encoding='utf-8'))
            for key, words in strings.items() if isinstance(strings, dict) else ():
                if key.startswith('**') and key.endswith(':** {}'):
                    self.assertTrue(words.endswith('{}'), f'{path.name}: {key}')


class ServerTextTest(unittest.TestCase):
    def tearDown(self):
        locale_prefs.configure({})

    def test_t_translates_fills_and_falls_back_to_english(self):
        locale_prefs.configure({'language': 'nl'})
        nl, fr = i18n.catalog('nl'), i18n.catalog('fr')
        self.assertEqual(i18n.t('Language'), nl['Language'])
        self.assertEqual(i18n.t('Language', lang='fr'), fr['Language'])
        self.assertEqual(i18n.t('Not in any catalog {}', 3), 'Not in any catalog 3')
        forgot = nl['Forgot {} saved sign-ins.']
        self.assertEqual(i18n.t('Forgot {} saved sign-ins.', 1), i18n.fill(forgot['one'], [1]))
        self.assertEqual(i18n.t('Forgot {} saved sign-ins.', 2), i18n.fill(forgot['other'], [2]))
        self.assertEqual(i18n.t('Forgot {} saved sign-ins.', 1, lang='en'), 'Forgot 1 saved sign-in.')
        self.assertEqual(i18n.fill('{1} then {0}', ['a', 'b']), 'b then a')
        self.assertEqual(i18n.plural_form('fr', 0), 'one')
        self.assertEqual(i18n.plural_form('pt-BR', 0), 'one')
        self.assertEqual(i18n.plural_form('it', 0), 'other')
        self.assertEqual(i18n.t('{} meetings', 2, lang='pt-BR'), i18n.fill(i18n.catalog('pt-BR')['{} meetings']['other'], [2]))
        self.assertEqual(i18n.t('{} meetings', 1, lang='it'), i18n.fill(i18n.catalog('it')['{} meetings']['one'], [1]))
        # Russian counts one, few and many; Chinese, Japanese and Korean have one form for any number
        self.assertEqual([i18n.plural_form('ru', n) for n in (1, 21, 2, 4, 22, 5, 11, 12, 14, 0, 25, 111, 1.5)],
                         ['one', 'one', 'few', 'few', 'few', 'many', 'many', 'many', 'many', 'many', 'many', 'many', 'other'])
        ru = i18n.catalog('ru')['{} meetings']
        self.assertEqual([i18n.t('{} meetings', n, lang='ru') for n in (1, 3, 5)],
                         [i18n.fill(ru[form], [n]) for n, form in [(1, 'one'), (3, 'few'), (5, 'many')]])
        self.assertEqual({i18n.plural_form(lang, n) for lang in ('zh-CN', 'ja', 'ko') for n in (0, 1, 2)}, {'other'})
        self.assertEqual(i18n.t('{} meetings', 1, lang='ja'), i18n.t('{} meetings', 2, lang='ja').replace('2', '1'))
        self.assertEqual(i18n.language_name('zh-CN'), 'Simplified Chinese')
        self.assertEqual(i18n.language_name(), 'Dutch')
        locale_prefs.configure({})
        self.assertEqual(i18n.t('Language'), 'Language')

    def test_the_digest_reads_in_the_owners_language(self):
        from machine import notify
        locale_prefs.configure({'language': 'nl'})
        out = notify.compose([{'at': '2026-10-27T09:00', 'title': 'Standup', 'guests': []}], [{'title': 'A'}], [{'title': 'B'}, {'title': 'C'}],
                             name='Robin', total=14)
        subject = i18n.t('Morning {}, {} due today', 'Robin', 1, lang='nl')
        waiting = i18n.t('{} more can wait, about {} min to clear.', 13, 7, lang='nl')
        meeting = i18n.t('{} meetings today, the first at {}.', 1, '09:00', lang='nl')
        # "1 due today" lists that one: the rest can wait, the meetings come after
        self.assertEqual(out['subject'], subject)
        self.assertEqual(out['text'], '\n\n'.join([subject, '• A', waiting, meeting]))
        self.assertEqual(out['push']['body'], '\n'.join(['A', waiting, meeting]))
        locale_prefs.configure({})
        self.assertEqual(notify.compose([], [{'title': 'A'}], [])['subject'], 'Good morning, 1 due today')

    def test_prompts_ask_for_the_owners_language_and_drafts_in_the_threads(self):
        locale_prefs.configure({'language': 'fr'})
        prompt = machine_prompts_review.review_prompt('run1', ['mail'])
        self.assertIn('What the owner reads from you (to-do titles, summaries, bodies, notes, steps, chat replies) is in French', prompt)
        self.assertIn('a draft or message to someone else is in the language of that thread', prompt)
        self.assertIn('Write in French.', machine_prompts_profile.import_prompt('run1'))
        locale_prefs.configure({})
        self.assertIn('is in US English (organization, color, prioritize)', machine_prompts_review.review_prompt('run1', ['mail']))

    def test_dates_read_in_the_owners_language(self):
        moment = dt.datetime(2026, 10, 24, 14, 5)
        expected = {'en': 'Sat 24 Oct at 14:05', 'nl': 'za 24 okt om 14:05', 'fr': 'sam. 24 oct. à 14:05',
                    'de': 'Sa. 24. Okt. um 14:05', 'es': 'sáb 24 oct a las 14:05', 'it': 'sab 24 ott alle 14:05',
                    'pt-BR': 'sáb. 24 de out. às 14:05', 'zh-CN': '10月24日周六 14:05', 'ja': '10月24日(土) 14:05',
                    'ko': '10월 24일 (토) 14:05', 'ru': 'сб, 24 окт. в 14:05'}
        for lang, text in expected.items():
            locale_prefs.configure({'locale': 'en-BE', 'language': lang})
            self.assertEqual(locale_prefs.at_text(moment), text)
        locale_prefs.configure({'locale': 'en-BE', 'language': 'pt-BR'})
        self.assertEqual(locale_prefs.view()['date_locale'], 'pt-BR')  # Brazilian dates wherever the owner is
        locale_prefs.configure({'locale': 'en-BE', 'language': 'it'})
        self.assertEqual(locale_prefs.view()['date_locale'], 'it-BE')

    def test_a_cards_source_date_is_stored_in_english_words_in_the_regions_order(self):
        # The source line is stored and read later in whatever language the owner has then; the dashboard writes its
        # date again in that language. Stored in Dutch it read "di 27 okt" in an English UI.
        row = {'kind': 'email.message', 'occurred_at': '2026-10-27T12:00:00+00:00',
               'metadata': {'from': 'Sam Lee <sam@example.com>'}, 'title': 'Intro'}
        for lang in ('nl', 'fr', 'en'):
            locale_prefs.configure({'locale': 'en-BE', 'language': lang})
            self.assertTrue(machine_store_cards.source_text(row).endswith(' · Tue 27 Oct'), (lang, machine_store_cards.source_text(row)))
            self.assertEqual(locale_prefs.day_text(dt.date(2026, 10, 27)), {'nl': 'di 27 okt', 'fr': 'mar. 27 oct.', 'en': 'Tue 27 Oct'}[lang])
        locale_prefs.configure({'locale': 'en-US', 'language': 'nl'})
        self.assertTrue(machine_store_cards.source_text(row).endswith(' · Tue, Oct 27'), machine_store_cards.source_text(row))
        locale_prefs.configure({})

    def test_the_language_comes_from_the_choice_then_signup_then_english(self):
        self.assertEqual(locale_prefs.language_of({'language': 'de', 'locale': 'nl-BE'}), 'de')
        self.assertEqual(locale_prefs.language_of({'locale': 'nl-BE'}), 'nl')  # signup's Accept-Language
        self.assertEqual(locale_prefs.language_of({'locale': 'en-BE'}), 'en')
        self.assertEqual(locale_prefs.language_of({'language': 'xx'}), 'en')
        self.assertEqual(locale_prefs.view({'locale': 'en-BE'})['language_set'], False)
        self.assertEqual(locale_prefs.view({'language': 'fr'})['language_set'], True)
        self.assertEqual(locale_prefs.pick_language('nl-BE,nl;q=0.9,en;q=0.8'), 'nl')
        self.assertEqual(locale_prefs.pick_language('en-US,fr;q=0.5'), 'en')
        self.assertEqual(locale_prefs.pick_language('tr,fr-CA;q=0.4,de;q=0.6'), 'de')
        self.assertEqual(locale_prefs.pick_language(['tr', 'es-419']), 'es')
        # Chinese (any script, for now Simplified), Japanese, Korean and Russian
        self.assertEqual(locale_prefs.pick_language('zh-CN,zh;q=0.9'), 'zh-CN')
        self.assertEqual(locale_prefs.pick_language(['zh-TW']), 'zh-CN')
        self.assertEqual(locale_prefs.pick_language(['zh-Hant-HK']), 'zh-CN')
        self.assertEqual(locale_prefs.pick_language('ja-JP,en;q=0.5'), 'ja')
        self.assertEqual(locale_prefs.pick_language(['ko-KR']), 'ko')
        self.assertEqual(locale_prefs.pick_language('ru-RU,ru;q=0.9'), 'ru')
        self.assertEqual(locale_prefs.language_of({'locale': 'ja-JP'}), 'ja')
        self.assertEqual(locale_prefs.settings({'language': 'zh-cn'}), {'language': 'zh-CN'})
        self.assertEqual(locale_prefs.settings({'language': 'FR'}), {'language': 'fr'})
        self.assertEqual(locale_prefs.settings({'language': 'pt-br'}), {'language': 'pt-BR'})
        # Italian and Brazilian Portuguese; Portuguese from Portugal (or just pt) reads Brazilian for now
        self.assertEqual(locale_prefs.pick_language('it-CH,it;q=0.9'), 'it')
        self.assertEqual(locale_prefs.pick_language('pt-BR,pt;q=0.9'), 'pt-BR')
        self.assertEqual(locale_prefs.pick_language('pt-PT,en;q=0.5'), 'pt-BR')
        self.assertEqual(locale_prefs.pick_language(['pt']), 'pt-BR')
        self.assertEqual(locale_prefs.language_of({'locale': 'pt-BR'}), 'pt-BR')
        self.assertEqual(locale_prefs.language_of({'locale': 'it-IT'}), 'it')
        self.assertEqual(locale_prefs.language_of({'language': 'pt-BR'}), 'pt-BR')
        self.assertEqual(locale_prefs.normalize('pt-BR'), 'pt-BR')
        with self.assertRaises(ValueError):
            locale_prefs.settings({'language': 'xx'})


if __name__ == '__main__':
    unittest.main()
