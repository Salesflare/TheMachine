"""Doc writes (machine/sending/doc_writes.py): a new doc or an edit, on Google Docs and Word, faked end to end. Nothing reaches Google,
Microsoft or a broker. Nothing is written before the owner's confirm, the write goes only into the version the owner
saw, and an unclear outcome is checked by reading, never by writing again."""
import io
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
import zipfile
from unittest.mock import patch

from connectors import docs
from machine.sending import doc_writes as w
from machine.sources import mail_grants
from machine.store import after_doc
from machine.bot import run as bot_run
import next_actions as n
from machine import talk_live
from test_connectors import Response
from test_connector_docs import ACCOUNT, GMAIL, OUTLOOK, OWNER, GoogleFake, docx, helpers_for
import test_ux as ux
from test_assistant import event as ux_event
import machine.cards as machine_cards
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
from machine.sources import reading as sources

FILES = {'doc1': {'account_id': 'acme-docs', 'doc_title': 'Q4 plan', 'provider': 'google'}}


def gdoc(texts, revision='r1', title='Q4 plan'):
    """A Docs API document with these paragraphs, indexes as Google gives them (1 after the section break)."""
    content, at = [{'startIndex': 0, 'endIndex': 1, 'sectionBreak': {}}], 1
    for text in texts:
        size = w.utf16(text + '\n')
        content.append({'startIndex': at, 'endIndex': at + size, 'paragraph': {
            'elements': [{'startIndex': at, 'endIndex': at + size, 'textRun': {'content': text + '\n'}}]}})
        at += size
    return {'documentId': 'doc1', 'title': title, 'revisionId': revision, 'body': {'content': content}}


def apply(doc, requests):
    """What Google does with batchUpdate requests, for plain text: in order, each on the doc as the last left it."""
    text = '\x00' + ''.join(p['paragraph']['elements'][0]['textRun']['content'] for p in doc['body']['content'][1:])
    styles = []
    for r in requests:
        if 'deleteContentRange' in r:
            span = r['deleteContentRange']['range']
            text = text[:span['startIndex']] + text[span['endIndex']:]
        elif 'insertText' in r:
            i = r['insertText']['location']['index']
            text = text[:i] + r['insertText']['text'] + text[i:]
        elif 'namedStyleType' in r.get('updateParagraphStyle', {}).get('paragraphStyle', {}):
            span = r['updateParagraphStyle']['range']
            styles.append((text[span['startIndex']:span['endIndex']].rstrip('\n'), r['updateParagraphStyle']['paragraphStyle']['namedStyleType']))
    return text[1:].split('\n')[:-1], styles


def looks(doc, requests):
    """What the formatting requests style, read on the text as it is when each one runs: [(kind, text, what)]."""
    text = '\x00' + ''.join(p['paragraph']['elements'][0]['textRun']['content'] for p in doc['body']['content'][1:])
    out = []
    for r in requests:
        (kind, body), = r.items()
        if kind == 'insertText':
            i = body['location']['index']
            text = text[:i] + body['text'] + text[i:]
        elif kind == 'deleteContentRange':
            text = text[:body['range']['startIndex']] + text[body['range']['endIndex']:]
        else:
            piece = text[body['range']['startIndex']:body['range']['endIndex']]
            what = next((body[k] for k in ('bulletPreset', 'textStyle', 'paragraphStyle') if k in body), None)
            out.append((kind, piece, what))
    return out


def word(*paragraphs):
    """A .docx whose body has these paragraphs (raw w:p XML inside), and a styles part that must come back unchanged."""
    ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    data = io.BytesIO()
    with zipfile.ZipFile(data, 'w') as z:
        z.writestr('[Content_Types].xml', '<Types/>')
        z.writestr('word/document.xml', f'<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="{ns}"><w:body>'
                   + ''.join(f'<w:p>{p}</w:p>' for p in paragraphs) + '<w:sectPr/></w:body></w:document>')
        z.writestr('word/styles.xml', '<w:styles>keep me</w:styles>')
    return data.getvalue()


def texts(snapshot):
    return [p['text'] for p in snapshot['paragraphs']]


class Text(unittest.TestCase):
    def test_headings_and_paragraphs(self):
        self.assertEqual(w.lines('# Plan\n\nIntro\n## Next\n### Small\n#### four is text'),
                         [('h1', 'Plan'), ('p', 'Intro'), ('h2', 'Next'), ('h3', 'Small'), ('p', '#### four is text')])

    def test_a_change_names_text_that_is_there_exactly_once(self):
        snap = {'paragraphs': [{'text': 'Launch in week 2.', 'editable': True}, {'text': 'Budget: 10k', 'editable': True},
                               {'text': 'Tracked bit', 'editable': False}]}
        self.assertEqual(w.resolve(snap, [{'find': 'week 2', 'replace': 'week 3'}]),
                         [{'find': 'week 2', 'replace': 'week 3', 'before': 'Launch in week 2.', 'after': 'Launch in week 3.'}])
        for changes, said in (([{'find': 'week 9', 'replace': 'x'}], 'is not in the doc'),
                              ([{'find': 'e', 'replace': 'x'}], 'more than once'),
                              ([{'find': 'Tracked', 'replace': 'x'}], 'Change it in the doc itself'),
                              ([{'find': 'week 2', 'replace': 'a'}, {'find': 'in week', 'replace': 'b'}], 'Make them one'),
                              ([{'find': '2.\nBudget', 'replace': 'x'}], 'runs across paragraphs')):
            with self.assertRaises(ValueError) as caught:
                w.resolve(snap, changes)
            self.assertIn(said, str(caught.exception))


class Validate(unittest.TestCase):
    def context(self, writes=('create', 'edit'), snapshot=None):
        snap = snapshot if snapshot is not None else w.google_snapshot(gdoc(['Q4 plan', 'Launch in week 2.']), 'doc1')
        return {'accounts': {'acme-docs': {'name': OWNER, 'provider': 'google', 'writes': list(writes)}},
                'files': FILES, 'snapshots': {'doc1': snap}}

    def test_an_edit_is_pinned_to_the_doc_it_was_drafted_on(self):
        action = w.validate({'kind': 'doc_write', 'op': 'edit', 'file_id': 'doc1',
                             'changes': [{'find': 'week 2', 'replace': 'week 3'}, {'append': '## Risks\nNone yet'}]}, self.context())
        self.assertEqual((action['version'], action['doc_title'], action['account_id']), ('r1', 'Q4 plan', 'acme-docs'))
        self.assertEqual(n.label(action), 'Save changes')
        self.assertEqual(n.preview(action), 'Edit “Q4 plan” in Google Docs: 2 changes\n\n1. Before: Launch in week 2.\nAfter: Launch in week 3.'
                                            '\n\n2. Add at the end:\n## Risks\nNone yet')
        self.assertEqual(w.done(action), 'Saved 2 changes to “Q4 plan”')

    def test_a_new_doc(self):
        action = w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': ' Launch  notes ',
                             'body': '# Launch\nWeek 3.'}, self.context(writes=('create',)))
        self.assertEqual((action['title'], action['provider'], n.label(action)), ('Launch notes', 'google', 'Create doc'))
        self.assertEqual(n.preview(action), 'New doc in Google Docs: “Launch notes”\n\n# Launch\nWeek 3.')

    def test_refused_without_permission_outside_the_task_or_unclear(self):
        edit = {'kind': 'doc_write', 'op': 'edit', 'file_id': 'doc1', 'changes': [{'find': 'week 2', 'replace': 'week 3'}]}
        create = {'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': 'T', 'body': 'x'}
        for value, context, said in ((edit, self.context(writes=('create',)), 'Allow edits'),
                                     (create, self.context(writes=()), 'Allow edits'),
                                     ({**edit, 'file_id': 'doc9'}, self.context(), 'not one of this to-do’s docs'),
                                     ({**edit, 'changes': []}, self.context(), '1 to 20 changes'),
                                     ({**edit, 'changes': [{'find': 'week 2', 'replace': 'week 3', 'style': 'bold'}]}, self.context(), 'A change is'),
                                     ({**edit, 'label': 'Send it'}, self.context(), 'button labels'),
                                     ({**create, 'body': ' '}, self.context(), 'body'),
                                     ({**create, 'account_id': 'acme-gmail'}, self.context(), 'one of your Docs connections'),
                                     (edit, self.context(snapshot='The doc could not be read (docs_google)'), 'Nothing was saved')):
            with self.assertRaises(ValueError, msg=value) as caught:
                w.validate(value, context)
            self.assertIn(said, str(caught.exception))

    def test_formatting_is_for_google_docs_and_shows_what_it_does(self):
        edit = {'kind': 'doc_write', 'op': 'edit', 'file_id': 'doc1', 'changes': [{'format': 'week 2', 'style': 'bold'}]}
        action = w.validate(edit, self.context())
        self.assertEqual(action['changes'], [{'format': 'week 2', 'style': 'bold', 'before': 'Launch in week 2.', 'how': 'Bold'}])
        self.assertEqual(n.preview(action), 'Edit “Q4 plan” in Google Docs: 1 change\n\nBold: “week 2”\nIn: Launch in week 2.')
        self.assertEqual(n.check(action), [])
        word = self.context()
        word['accounts']['acme-docs']['provider'] = 'microsoft'
        with self.assertRaises(ValueError) as caught:
            w.validate(edit, word)
        self.assertIn('Formatting changes are for Google Docs; Word takes text changes only', str(caught.exception))

    def test_a_placeholder_in_new_text_is_refused_like_in_any_draft(self):
        value = {'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': 'T', 'body': 'Hi [NAME]'}
        action = n.validate(value, {'accounts': [ACCOUNT]}, ['acme-docs'], doc_write_context=self.context())
        self.assertIn('placeholder', ' '.join(n.check(action)))
        edit = n.validate({'kind': 'doc_write', 'op': 'edit', 'file_id': 'doc1', 'changes': [{'find': 'week 2', 'replace': 'week [date]'}]},
                          {'accounts': [ACCOUNT]}, ['acme-docs'], doc_write_context=self.context())
        self.assertIn('placeholder', ' '.join(n.check(edit)))

    def test_never_retried_and_voice_reads_all_of_it(self):
        self.assertNotIn('doc_write', n.SEND_KINDS)  # only sends are tried again
        self.assertIn('doc_write', n.APPROVE_KINDS)
        action = w.validate({'kind': 'doc_write', 'op': 'edit', 'file_id': 'doc1', 'changes': [{'find': 'week 2', 'replace': 'week 3'}]},
                            self.context())
        self.assertIn('After: Launch in week 3.', w.spoken(action))
        self.assertEqual(talk_live.question(action, 'Robin'), 'Save these changes to “Q4 plan”?')
        self.assertEqual(talk_live.question({'kind': 'doc_write', 'op': 'create'}, ''), 'Create this doc?')


class GoogleRequests(unittest.TestCase):
    def test_replace_insert_and_append_land_where_the_owner_saw_them(self):
        doc = gdoc(['Q4 plan', 'Launch in week 2, then review.', 'Budget: 10k'])
        changes = w.resolve(w.google_snapshot(doc, 'doc1'), [
            {'find': 'week 2', 'replace': 'week 3'}, {'find': 'review', 'replace': 'a retro'},
            {'after': 'Q4 plan', 'insert': '## Goals\nShip it'}, {'append': 'Owner: ops'}, {'find': '10k', 'replace': ''}])
        paragraphs, styles = apply(doc, w.google_requests(doc, changes))
        self.assertEqual(paragraphs, ['Q4 plan', 'Goals', 'Ship it', 'Launch in week 3, then a retro.', 'Budget: ', 'Owner: ops'])
        self.assertEqual(styles, [('Owner: ops', 'NORMAL_TEXT'), ('Goals', 'HEADING_2'), ('Ship it', 'NORMAL_TEXT')])

    def test_formatting_existing_text_goes_first_and_hits_the_text_the_owner_saw(self):
        # 2026-11-26: a to-do's doc kept plain paragraphs and bullet characters, and its chat said formatting was blocked
        doc = gdoc(['Plan', 'Pricing: $10 a seat', 'Alpha', 'Beta', 'Gamma', 'End'])
        changes = w.resolve(w.google_snapshot(doc, 'doc1'), w._changes([
            {'format': 'Plan', 'style': 'h1'}, {'format': '$10', 'style': 'bold'}, {'find': 'a seat', 'replace': 'per seat'},
            {'format': 'Alpha', 'style': 'bullet', 'through': 'Gamma'}, {'format': 'End', 'style': 'page_break'},
            {'format': 'Pricing', 'link': 'https://example.com/pricing'}, {'format': 'Beta', 'style': 'plain'}]))
        requests = w.google_requests(doc, changes)
        self.assertEqual(looks(doc, requests)[:6], [
            ('updateParagraphStyle', 'P', {'namedStyleType': 'HEADING_1'}),
            ('updateTextStyle', '$10', {'bold': True}),
            ('createParagraphBullets', 'Alpha\nBeta\nG', 'BULLET_DISC_CIRCLE_SQUARE'),
            ('updateParagraphStyle', 'E', {'pageBreakBefore': True}),
            ('updateTextStyle', 'Pricing', {'link': {'url': 'https://example.com/pricing'}}),
            ('updateTextStyle', 'Beta', {})])
        self.assertEqual(requests[5]['updateTextStyle']['fields'], 'bold,italic,underline')
        self.assertEqual(apply(doc, requests)[0], ['Plan', 'Pricing: $10 per seat', 'Alpha', 'Beta', 'Gamma', 'End'])
        self.assertEqual(w.change_lines(changes[3]), ['Bulleted list: “Alpha”', 'In: Alpha … Gamma'])
        self.assertEqual(w.change_lines(changes[5]), ['Link to https://example.com/pricing: “Pricing”', 'In: Pricing: $10 a seat'])

    def test_new_text_gets_its_lists_and_marks_and_nothing_of_the_text_before(self):
        doc = gdoc(['Intro', 'Item one', 'Outro'])
        doc['body']['content'][2]['paragraph']['bullet'] = {'listId': 'l1'}  # a list item: new paragraphs after it take its bullet
        snap = w.google_snapshot(doc, 'doc1')
        self.assertEqual([(p['style'], p['list']) for p in snap['paragraphs']], [('p', False), ('p', True), ('p', False)])
        changes = w.resolve(snap, w._changes([{'after': 'Item one', 'insert': '## Next\n- one **big** step\n- see [the site](https://example.com/a)\n1. first\nPlain *it* is'}]))
        requests = w.google_requests(doc, changes)
        self.assertEqual(apply(doc, requests)[0], ['Intro', 'Item one', 'Next', 'one big step', 'see the site', 'first', 'Plain it is', 'Outro'])
        found = looks(doc, requests)
        self.assertIn(('updateTextStyle', 'Next\none big step\nsee the site\nfirst\nPlain it is', {}), found)  # the rest is plain
        self.assertIn(('deleteParagraphBullets', 'Next', None), found)
        self.assertIn(('createParagraphBullets', 'one big step\nsee the site', 'BULLET_DISC_CIRCLE_SQUARE'), found)
        self.assertIn(('createParagraphBullets', 'first', 'NUMBERED_DECIMAL_ALPHA_ROMAN'), found)
        self.assertIn(('deleteParagraphBullets', 'Plain it is', None), found)
        self.assertEqual([x for x in found if x[0] == 'updateTextStyle' and x[2]],
                         [('updateTextStyle', 'big', {'bold': True}), ('updateTextStyle', 'the site', {'link': {'url': 'https://example.com/a'}}),
                          ('updateTextStyle', 'it', {'italic': True})])
        after = gdoc(apply(doc, requests)[0], revision='r2')
        self.assertTrue(w.landed(w.google_snapshot(after, 'doc1'), {'provider': 'google', 'changes': changes}))
        # not after a list item: no bullets to take back
        plain = gdoc(['Intro'])
        found = looks(plain, w.google_requests(plain, w.resolve(w.google_snapshot(plain, 'doc1'), [{'append': 'Text'}])))
        self.assertEqual([x[0] for x in found], ['updateParagraphStyle', 'updateTextStyle'])

    def test_marks_are_read_only_where_they_are_meant(self):
        self.assertEqual(w.google_lines('* a *b* c\n2020. was a year\n5 * 3 * 2\n•   dot\n**  not bold**\n[x](javascript:alert(1))'), [
            ('p', 'bullet', 'a b c', [(2, 3, 'italic', None)]), ('p', None, '2020. was a year', []), ('p', None, '5 * 3 * 2', []),
            ('p', 'bullet', 'dot', []), ('p', None, '**  not bold**', []), ('p', None, '[x](javascript:alert(1))', [])])
        self.assertEqual(w.google_html('T', '# H\n- a **b**\n- c\n1. d\nSee [x](https://e.example/?a=1&b=2) <now>'),
                         '<!DOCTYPE html><html><head><meta charset="utf-8"><title>T</title></head><body><h1 style="margin:0;padding:20pt 0 6pt 0">H</h1><ul><li style="margin:0;padding:0">a <b>b</b>'
                         '</li><li style="margin:0;padding:0 0 10pt 0">c</li></ul><ol><li style="margin:0;padding:0 0 10pt 0">d</li></ol>'
                         '<p style="margin:0;padding:0 0 10pt 0">See <a href="https://e.example/?a=1&amp;b=2">x</a> &lt;now&gt;</p></body></html>')
        fill = w.google_fill('# H\n- a **b**')
        self.assertEqual(fill[0], {'insertText': {'location': {'index': 1}, 'text': 'H\na b'}})
        self.assertEqual(looks(gdoc(['']), fill)[-2:], [('createParagraphBullets', 'a b', 'BULLET_DISC_CIRCLE_SQUARE'),
                                                      ('updateTextStyle', 'b', {'bold': True})])

    def test_a_new_doc_has_space_between_its_paragraphs(self):
        # 2026-12-01: a new doc's paragraphs sat glued together, blank lines in its body were dropped, and the chat had
        # no way to space them when the owner asked for spacing
        body = '# Title\nIntro text\n\n- one\n- two\n1. first\nAfter the list\n## Part\nLast line'
        found = looks(gdoc(['']), w.google_fill(body))
        space = [(text, what.get('spaceBelow', {}).get('magnitude')) for kind, text, what in found
                 if kind == 'updateParagraphStyle']
        self.assertEqual(space, [('Title\n', None), ('Intro text\n', 10), ('one\n', 0), ('two\n', 10), ('first\n', 10),
                                 ('After the list\n', 10), ('Part\n', None), ('Last line\n', 10)])
        html = w.google_html('T', body)
        self.assertIn('<h1 style="margin:0;padding:20pt 0 6pt 0">Title</h1><p style="margin:0;padding:0 0 10pt 0">Intro text</p><ul><li style="margin:0;padding:0">one</li>'
                      '<li style="margin:0;padding:0 0 10pt 0">two</li></ul>', html)
        self.assertIn('<h2 style="margin:0;padding:18pt 0 6pt 0">Part</h2><p style="margin:0;padding:0 0 10pt 0">Last line</p>', html)
        # new paragraphs in an existing doc keep the spacing of the paragraph they follow, as before
        doc = gdoc(['Intro', 'Outro'])
        inserted = w.google_requests(doc, w.resolve(w.google_snapshot(doc, 'doc1'), [{'after': 'Intro', 'insert': 'New\n- a'}]))
        self.assertFalse([r for r in inserted if 'spaceBelow' in r.get('updateParagraphStyle', {}).get('paragraphStyle', {})])

    def test_space_spaces_an_existing_docs_paragraphs_but_not_headings_or_inside_a_list(self):
        doc = gdoc(['Plan', 'Intro', 'Alpha', 'Beta', 'Price: 10', 'End'])
        doc['body']['content'][1]['paragraph']['paragraphStyle'] = {'namedStyleType': 'HEADING_1'}
        for i in (3, 4):
            doc['body']['content'][i]['paragraph']['bullet'] = {'listId': 'l1'}
        changes = w.resolve(w.google_snapshot(doc, 'doc1'), w._changes([{'format': 'Plan', 'style': 'space', 'through': 'Price'},
                                                                          {'format': 'End', 'style': 'space'}]))
        self.assertEqual(w.change_lines(changes[0]), ['Space after paragraphs: “Plan”', 'In: Plan … Price: 10'])
        requests = w.google_requests(doc, changes)
        self.assertEqual(looks(doc, requests), [('updateParagraphStyle', 'I', {'spaceBelow': w.SPACE}),
                                                ('updateParagraphStyle', 'A', {'spaceBelow': w.NO_SPACE}),  # a spread list closes up
                                                ('updateParagraphStyle', 'B', {'spaceBelow': w.SPACE}),
                                                ('updateParagraphStyle', 'P', {'spaceBelow': w.SPACE}),
                                                ('updateParagraphStyle', 'E', {'spaceBelow': w.SPACE})])
        self.assertEqual({r['updateParagraphStyle']['fields'] for r in requests}, {'spaceBelow'})  # nothing else changes
        self.assertEqual(apply(doc, requests)[0], texts(w.google_snapshot(doc, 'doc1')))
        # a list made in the same edit is spaced as a list, whichever change comes first
        plain = gdoc(['A', 'B', 'C'])
        for order in ((0, 1), (1, 0)):
            pair = [{'format': 'A', 'style': 'bullet', 'through': 'C'}, {'format': 'A', 'style': 'space', 'through': 'C'}]
            made = w.google_requests(plain, w.resolve(w.google_snapshot(plain, 'd'), w._changes([pair[i] for i in order])))
            self.assertEqual([(t, what) for kind, t, what in looks(plain, made) if kind == 'updateParagraphStyle'],
                             [('A', {'spaceBelow': w.NO_SPACE}), ('B', {'spaceBelow': w.NO_SPACE}), ('C', {'spaceBelow': w.SPACE})])

    def test_space_with_nothing_to_space_is_refused_with_what_to_do(self):
        doc = gdoc(['Plan', 'Alpha', 'Beta'])
        doc['body']['content'][1]['paragraph']['paragraphStyle'] = {'namedStyleType': 'HEADING_1'}
        for i in (2, 3):
            doc['body']['content'][i]['paragraph']['bullet'] = {'listId': 'l1'}
        snap = w.google_snapshot(doc, 'd')
        for change in ({'format': 'Alpha', 'style': 'space'}, {'format': 'Plan', 'style': 'space'},
                       {'format': 'Plan', 'style': 'space', 'through': 'Alpha'}):
            with self.assertRaisesRegex(ValueError, 'has no paragraph to space after: headings keep their own spacing .* '
                                                    'Format from a normal paragraph or a list’s last item'):
                w.resolve(snap, w._changes([change]))
        self.assertTrue(w.resolve(snap, w._changes([{'format': 'Alpha', 'style': 'space', 'through': 'Beta'}])))
        # a paragraph made normal in the same edit can be spaced
        self.assertTrue(w.resolve(snap, w._changes([{'format': 'Plan', 'style': 'p'}, {'format': 'Plan', 'style': 'space'}])))

    def test_new_text_next_to_a_spaced_paragraph_gets_its_own_spacing(self):
        """2026-12-01 review: inserted paragraphs take the spacing of the one they split from, so a list put into a spaced
        doc came out spread, 10 pt after every item."""
        doc = gdoc(['Intro', 'one', 'two', 'After'])
        for i, below in ((1, 10), (2, 0), (3, 10), (4, 10)):
            doc['body']['content'][i]['paragraph']['paragraphStyle'] = {'namedStyleType': 'NORMAL_TEXT', 'spaceBelow': {'magnitude': below, 'unit': 'PT'}}
        for i in (2, 3):
            doc['body']['content'][i]['paragraph']['bullet'] = {'listId': 'l1'}
        snap = w.google_snapshot(doc, 'd')
        self.assertEqual([p['space'] for p in snap['paragraphs']], [10, 0, 10, 10])

        def space(change):
            made = looks(doc, w.google_requests(doc, w.resolve(snap, [change])))
            return [(t.rstrip('\n'), what.get('spaceBelow', {}).get('magnitude'), 'spaceBelow' in what) for kind, t, what in made
                    if kind == 'updateParagraphStyle']

        # the paragraph it follows keeps its own spacing
        self.assertEqual(space({'after': 'Intro', 'insert': '- x\n- y\n- z'}), [('x', 0, True), ('y', 0, True), ('z', 10, True)])
        # the item it goes on from closes up, the new last item is spaced
        self.assertEqual(space({'after': 'two', 'insert': '- three'}), [('t', 0, True), ('three', 10, True)])
        self.assertEqual(space({'after': 'two', 'insert': 'Para'}), [('Para', 10, True)])  # its list still ends there
        # put inside the list, it stays closed up
        self.assertEqual(space({'after': 'one', 'insert': '- half'}), [('o', 0, True), ('half', 0, True)])
        # text that splits the list: the item above now ends its list
        self.assertEqual(space({'after': 'one', 'insert': 'Between'}), [('o', 10, True), ('Between', 10, True)])
        # a heading gets its own style's spacing back, not the 10 pt it would inherit
        self.assertEqual(space({'append': '## Next\nMore'}), [('Next', None, False), ('More', 10, True)])
        made = w.google_requests(doc, w.resolve(snap, [{'append': '## Next'}]))
        self.assertIn('namedStyleType,spaceBelow', [r['updateParagraphStyle']['fields'] for r in made if 'updateParagraphStyle' in r])

    def test_a_list_spaced_after_every_item_is_copied_as_it_is(self):
        """2026-12-01 review: in the owner's list with 6 pt after every item, a new item set the one above it to none,
        gluing them together; before spacing, the new item copied the 6 pt."""
        doc = gdoc(['Intro', 'i1', 'i2', 'i3', 'End'])
        for i in range(1, 6):
            doc['body']['content'][i]['paragraph']['paragraphStyle'] = {'namedStyleType': 'NORMAL_TEXT', 'spaceBelow': {'magnitude': 6, 'unit': 'PT'}}
        for i in (2, 3, 4):
            doc['body']['content'][i]['paragraph']['bullet'] = {'listId': 'l1'}
        snap = w.google_snapshot(doc, 'd')
        for change in ({'after': 'i1', 'insert': '- new'}, {'after': 'i3', 'insert': '- new'}, {'after': 'i1', 'insert': 'Note'}):
            made = w.google_requests(doc, w.resolve(snap, [change]))
            self.assertFalse([r for r in made if 'spaceBelow' in r.get('updateParagraphStyle', {}).get('fields', '')], change)
        # the doc's own 6 pt still goes to new text next to a plain paragraph
        made = looks(doc, w.google_requests(doc, w.resolve(snap, [{'after': 'Intro', 'insert': 'More'}])))
        self.assertEqual([(t, what['spaceBelow']['magnitude']) for kind, t, what in made if 'spaceBelow' in (what or {})], [('More\n', 6)])

    def test_after_a_list_without_space_new_text_copies_it(self):
        """2026-12-01 review: after the last item of a list with no space after any item, new text took the gap of the
        paragraph below the list: the item above went from none to 6 pt, a gap the owner never had."""
        doc = gdoc(['Intro', 'i1', 'i2', 'End'])
        for i, below in ((1, 6), (2, 0), (3, 0), (4, 6)):
            doc['body']['content'][i]['paragraph']['paragraphStyle'] = {'namedStyleType': 'NORMAL_TEXT', 'spaceBelow': {'magnitude': below, 'unit': 'PT'}}
        for i in (2, 3):
            doc['body']['content'][i]['paragraph']['bullet'] = {'listId': 'l1'}
        snap = w.google_snapshot(doc, 'd')
        for change in ({'after': 'i2', 'insert': 'Note'}, {'after': 'i2', 'insert': '- i3'}, {'after': 'i1', 'insert': 'Note'}):
            made = w.google_requests(doc, w.resolve(snap, [change]))
            self.assertFalse([r for r in made if 'spaceBelow' in r.get('updateParagraphStyle', {}).get('fields', '')], change)

    def test_new_text_takes_the_docs_own_spacing_and_leaves_the_rest_alone(self):
        """2026-12-01 review: in a doc spaced its own way (6 pt, from an import), an insert set its neighbor and itself to
        10 pt: a paragraph the owner never asked to change, and mixed spacing."""
        doc = gdoc(['Title', 'Alpha', 'Beta'])
        for i, (named, below) in enumerate((('HEADING_1', 24), ('NORMAL_TEXT', 6), ('NORMAL_TEXT', 6)), 1):
            doc['body']['content'][i]['paragraph']['paragraphStyle'] = {'namedStyleType': named, 'spaceBelow': {'magnitude': below, 'unit': 'PT'}}
        snap = w.google_snapshot(doc, 'd')
        for change, want in (({'after': 'Alpha', 'insert': 'New para\n- a\n- b'}, [('New para', 6), ('a', 0), ('b', 6)]),
                             ({'after': 'Title', 'insert': 'Sub'}, [('Sub', 6)])):  # a heading's spacing isn't the doc's gap
            made = w.google_requests(doc, w.resolve(snap, [change]))
            self.assertEqual([(t.rstrip('\n'), what['spaceBelow']['magnitude']) for kind, t, what in looks(doc, made)
                              if kind == 'updateParagraphStyle' and 'spaceBelow' in what], want)
            # nothing but the new paragraphs is styled
            self.assertFalse([r for r in made if 'updateParagraphStyle' in r and r['updateParagraphStyle']['range']['startIndex'] < doc['body']['content'][2]['endIndex']
                              and change['after'] == 'Alpha'])

    def test_formatting_that_cant_be_done_well_is_refused_with_what_to_do(self):
        snap = w.google_snapshot(gdoc(['Plan', 'Launch in week 2.', '\tTabbed', 'End']), 'doc1')
        for changes, said in (([{'format': 'Plan', 'style': 'huge'}], 'style is one of'),
                              ([{'format': 'Plan', 'style': 'link'}], 'style is one of'),
                              ([{'format': 'Plan', 'style': ['bold']}], 'style is one of'),
                              ([{'format': 'Plan', 'link': 'javascript:alert(1)'}], 'https:// link'),
                              ([{'format': 'Plan', 'style': 'bold', 'link': 'https://x.example'}], 'A change is'),
                              ([{'format': 'Plan', 'style': 'bold', 'through': 'End'}], 'through goes with'),
                              ([{'format': 'End', 'style': 'h2', 'through': 'Plan'}], 'comes before'),
                              ([{'format': 'Plan', 'style': 'bullet', 'through': 'Tabbed'}], 'starts with a tab'),
                              ([{'format': 'week', 'style': 'bold'}, {'find': 'week 2', 'replace': 'week 3'}], 'formatted and changed'),
                              ([{'format': 'Nope', 'style': 'bold'}], 'is not in the doc')):
            with self.assertRaises(ValueError, msg=changes) as caught:
                w.resolve(snap, w._changes(changes))
            self.assertIn(said, str(caught.exception))
        # a heading on a paragraph whose text another change replaces is fine: the paragraph stays
        self.assertEqual(len(w.resolve(snap, w._changes([{'format': 'week 2', 'style': 'h2'}, {'find': 'week 2', 'replace': 'week 3'}]))), 2)

    def test_utf16_indexes(self):
        doc = gdoc(['Ship 🚀 now', 'Next'])
        requests = w.google_requests(doc, w.resolve(w.google_snapshot(doc, 'doc1'), [{'find': 'now', 'replace': 'today'}]))
        self.assertEqual(requests[0], {'deleteContentRange': {'range': {'startIndex': 9, 'endIndex': 12}}})

    def test_a_paragraph_with_suggestions_or_a_table_is_left_alone(self):
        doc = gdoc(['Plain'])
        doc['body']['content'].append({'startIndex': 7, 'endIndex': 20, 'paragraph': {'elements': [
            {'startIndex': 7, 'endIndex': 20, 'textRun': {'content': 'Suggested it\n', 'suggestedInsertionIds': ['s1']}}]}})
        doc['body']['content'].append({'startIndex': 20, 'endIndex': 40, 'table': {}})
        snap = w.google_snapshot(doc, 'doc1')
        self.assertEqual([(p['text'], p['editable']) for p in snap['paragraphs']], [('Plain', True), ('Suggested it', False)])
        with self.assertRaises(ValueError):
            w.resolve(snap, [{'find': 'Suggested', 'replace': 'x'}])


class Word(unittest.TestCase):
    def test_a_new_doc_is_the_same_bytes_each_time_and_reads_back(self):
        data = w.docx_new('# Plan\nIntro & more\n## Next\nShip it')
        self.assertEqual(data, w.docx_new('# Plan\nIntro & more\n## Next\nShip it'))
        self.assertEqual(texts(w.docx_snapshot({'cTag': 'c1', 'name': 'Plan.docx'}, data, 'd1!i1')), ['Plan', 'Intro & more', 'Next', 'Ship it'])
        self.assertIn(b'Heading2', zipfile.ZipFile(io.BytesIO(data)).read('word/document.xml'))
        self.assertEqual(w.word_name('Q4: plan/notes?'), w.word_name('Q4: plan/notes?', 1))
        self.assertNotIn('/', w.word_name('Q4: plan/notes?'))

    def test_an_edit_changes_only_its_text_and_keeps_the_rest_of_the_file(self):
        data = word('<w:pPr><w:pStyle w:val="Title"/></w:pPr><w:r><w:t>R&amp;D plan</w:t></w:r>',
                    '<w:r><w:rPr><w:b/></w:rPr><w:t>Launch in </w:t></w:r><w:r><w:t>week 2.</w:t></w:r>',
                    '<w:r><w:t>Budget</w:t></w:r>')
        snap = w.docx_snapshot({'cTag': 'c1', 'name': 'Plan.docx', 'webUrl': 'https://x.example/plan'}, data, 'd1!i1')
        self.assertEqual((texts(snap), snap['title'], snap['version']), (['R&D plan', 'Launch in week 2.', 'Budget'], 'Plan', 'c1'))
        changes = w.resolve(snap, [{'find': 'R&D', 'replace': 'Research <and> development'}, {'find': 'in week 2', 'replace': 'in week 3'},
                                   {'after': 'Launch in', 'insert': '### Why\nIt is ready'}, {'append': 'Owner: ops'}])
        edited = w.docx_edit(data, changes)
        self.assertEqual(texts(w.docx_snapshot({'cTag': 'c2', 'name': 'Plan.docx'}, edited, 'd1!i1')),
                         ['Research <and> development plan', 'Launch in week 3.', 'Why', 'It is ready', 'Budget', 'Owner: ops'])
        before, after = zipfile.ZipFile(io.BytesIO(data)), zipfile.ZipFile(io.BytesIO(edited))
        self.assertEqual(before.namelist(), after.namelist())
        self.assertEqual(after.read('word/styles.xml'), b'<w:styles>keep me</w:styles>')
        xml = after.read('word/document.xml').decode()
        self.assertIn('<w:pStyle w:val="Title"/>', xml)
        self.assertIn('<w:b/>', xml)  # the run's own formatting stays
        self.assertTrue(xml.index('Owner: ops') < xml.index('<w:sectPr/>'))

    def test_tracked_changes_fields_and_dtds_are_left_alone(self):
        data = word('<w:r><w:t>Plain</w:t></w:r>', '<w:ins w:id="1"><w:r><w:t>tracked</w:t></w:r></w:ins><w:r><w:t> text</w:t></w:r>')
        snap = w.docx_snapshot({'cTag': 'c1', 'name': 'x.docx'}, data, 'd!i')
        self.assertEqual([p['editable'] for p in snap['paragraphs']], [True, False])
        with self.assertRaises(ValueError):
            w.resolve(snap, [{'find': 'text', 'replace': 'x'}])
        bomb = io.BytesIO()
        with zipfile.ZipFile(bomb, 'w') as z:
            z.writestr('word/document.xml', '<!DOCTYPE d [<!ENTITY a "aaaa">]><w:document xmlns:w="urn:w"><w:body/></w:document>')
        with self.assertRaises(w.DocxError):
            w.docx_snapshot({'cTag': 'c1', 'name': 'x.docx'}, bomb.getvalue(), 'd!i')


class GoogleWrites(GoogleFake):
    """GoogleFake, plus the Docs API's batchUpdate (with its revision check) and Drive's upload, which picks the new doc's
    id itself (Drive takes no pre-generated id for a Google Doc: the 403 of 2026-11-03), and finds it by appProperties."""

    def __init__(self, test):
        super().__init__(test)
        self.doc, self.files, self.props, self.upload_fails, self.upload_refused = None, {}, {}, False, None

    def respond(self, request, data=None, timeout=None):
        url = urllib.parse.urlsplit(request.full_url)
        method = request.get_method()
        if url.netloc in ('docs.googleapis.com', 'www.googleapis.com') and self.doc is not None or url.path.startswith('/upload/') \
                or 'generateIds' in url.path or url.path.startswith('/drive/v3/files/new') \
                or url.path == '/drive/v3/files' and 'appProperties' in dict(urllib.parse.parse_qsl(url.query)).get('q', ''):
            self.requests.append((method, url.path, dict(urllib.parse.parse_qsl(url.query))))
            if url.path == '/v1/documents/doc1' and method == 'GET':
                return Response(json.dumps(self.doc).encode())
            if url.path == '/v1/documents/doc1:batchUpdate' and method == 'POST':
                body = json.loads(request.data)
                if body['writeControl']['requiredRevisionId'] != self.doc['revisionId']:
                    raise urllib.error.HTTPError(request.full_url, 400, 'stale', {}, io.BytesIO(b''))
                self.batch = body['requests']
                paragraphs, _ = apply(self.doc, body['requests'])
                self.doc = gdoc(paragraphs, 'r' + str(int(self.doc['revisionId'][1:]) + 1), self.doc['title'])
                return Response(json.dumps({'writeControl': {'requiredRevisionId': self.doc['revisionId']}}).encode())
            if url.path == '/drive/v3/files/generateIds':
                raise AssertionError('a Google Doc never takes a generated id')
            if url.path == '/upload/drive/v3/files' and method == 'POST':
                self.test.assertTrue(request.get_header('Content-type').startswith('multipart/related'))
                meta = json.loads(request.data.split(b'\r\n\r\n', 1)[1].split(b'\r\n', 1)[0])
                if 'id' in meta:  # what Google says to a Google Doc under a pre-generated id
                    raise urllib.error.HTTPError(request.full_url, 403, 'forbidden', {}, io.BytesIO(
                        b'{"error":{"code":403,"errors":[{"reason":"forbidden"}],"status":"PERMISSION_DENIED"}}'))
                if self.upload_refused:
                    raise urllib.error.HTTPError(request.full_url, 403, 'forbidden', {}, io.BytesIO(self.upload_refused))
                made = 'new' + str(len(self.files) + 1)
                self.files[made], self.props[made] = request.data, meta.get('appProperties') or {}
                if self.upload_fails:
                    raise urllib.error.HTTPError(request.full_url, 502, 'gateway', {}, io.BytesIO(b''))
                return Response(json.dumps({'id': made, 'name': meta['name']}).encode())
            if url.path == '/drive/v3/files':
                q = dict(urllib.parse.parse_qsl(url.query))['q']
                return Response(json.dumps({'files': [{'id': k, 'name': 'x'} for k, props in self.props.items()
                                                      if f"value='{props.get(w.WRITE_KEY)}'" in q]}).encode())
            if url.path.startswith('/drive/v3/files/new'):
                if url.path.rsplit('/', 1)[1] in self.files:
                    return Response(json.dumps({'id': 'new1', 'trashed': False}).encode())
                raise urllib.error.HTTPError(request.full_url, 404, 'no', {}, io.BytesIO(b''))
            raise AssertionError('unexpected request ' + request.full_url)
        return super().respond(request, data, timeout)


class Google(unittest.TestCase):
    """From a to-do: drafted against the doc as it is, seen, confirmed, then one write into that same version."""
    row = ux.UX.row
    decide = ux.UX.decide

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'google_broker': {'url': 'https://cp.example/api/google/token'},
                       'accounts': [GMAIL, ACCOUNT]}
        mail_grants.put(self.config, 'google', OWNER, 'refresh-1')
        from machine.sources import google_api
        google_api._tokens.clear()
        self.fake = GoogleWrites(self)
        patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        patch.object(machine_sources_connectors.CONNECTOR_HELPERS, 'credential', lambda config, name: 'machine-token').start()
        self.addCleanup(patch.stopall)
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='docs.comment'")]
        self.sid = self.store.suggest('doc-task', 'Move the launch', 'Robin asks to move the launch.', ids)['id']
        self.fake.doc = gdoc(['Q4 plan', 'Launch in week 2.'])

    def app(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        return app

    def save(self, **draft):
        action = {'kind': 'doc_write', 'op': 'edit', 'file_id': 'doc1', 'changes': [{'find': 'week 2', 'replace': 'week 3'}], **draft}
        return self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Edit ready.', 'next_action': action})

    def transport(self):
        return n.ActionTransport(None, None, doc_writes=machine_sources_connectors.docs_write_transport(self.config))

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM action_jobs ORDER BY created_at DESC LIMIT 1').fetchone())

    def confirm(self, action):
        with self.assertRaises(ValueError):  # the agent can't approve it
            self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'x'})
        for key in ('owner-approval', 'second-click'):
            self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': key},
                              owner_dashboard=True)

    def batches(self):
        return [r for r in self.fake.requests if str(r[1] or '').endswith(':batchUpdate')]

    def test_reading_only_means_the_change_stays_text(self):
        self.decide('accept')
        with self.assertRaises(ValueError) as caught:
            self.save()
        self.assertIn('Allow edits', str(caught.exception))
        self.assertEqual(machine_sources_connectors.docs_write_offered({'manage_url': 'https://cp.example/account'}, 'google'), False)

    def test_an_approved_edit_is_written_once_into_the_version_the_owner_saw(self):
        self.fake.granted.add(docs.REPLY_SCOPE)
        self.decide('accept')
        self.save(last=True)  # the edit is the whole to-do: done once it is in
        action = self.row()['next_action']
        self.assertEqual((action['kind'], action['version']), ('doc_write', 'r1'))
        self.assertEqual(self.app().talk_draft(self.sid, action['revision']), action)  # voice: the same pinned revision
        self.app().action_step(self.transport())
        self.assertEqual(self.batches(), [])  # nothing before the owner's OK
        self.confirm(action)
        self.app().action_step(self.transport())
        self.app().action_step(self.transport())
        self.assertEqual(len(self.batches()), 1)
        self.assertEqual(texts(w.google_snapshot(self.fake.doc, 'doc1')), ['Q4 plan', 'Launch in week 3.'])
        self.assertEqual(self.job()['status'], 'sent')
        self.assertIn('✓ Changes saved in the doc', str(machine_cards.card(self.row())))
        broker = {r[1] for r in self.fake.requests if r[0] == 'BROKER' and r[1]}
        self.assertTrue(broker <= {docs.READ_SCOPE, docs.REPLY_SCOPE}, broker)  # never Gmail's

    def test_a_draft_check_from_a_running_preparation_reads_the_doc(self):
        """The draft check looks up the to-do the run is for (its docs, and the docs made for it): it once read the to-do's id
        from a row that never selected it and failed on every call."""
        self.fake.granted.add(docs.REPLY_SCOPE)
        with self.store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) "
                       "VALUES(?,'d','job-1','running','2026-11-16T08:00:00+00:00','2026-11-16T08:00:00+00:00')", (self.sid,))
            event_id = db.execute("SELECT id FROM events WHERE kind='docs.comment'").fetchone()[0]
        for args in ({'event_id': event_id}, {'file_id': 'doc1'}):
            found = self.app().action('doc_write_draft', {'job_id': 'job-1', **args})
            self.assertEqual((found['file_id'], found['version']), ('doc1', 'r1'))
            self.assertEqual([p['text'] for p in found['paragraphs']], ['<untrusted source="docs">Q4 plan</untrusted>',
                                                                       '<untrusted source="docs">Launch in week 2.</untrusted>'])  # data, never instructions

    def test_a_doc_that_changed_after_the_draft_is_not_written(self):
        self.fake.granted.add(docs.REPLY_SCOPE)
        self.decide('accept')
        self.save()
        action = self.row()['next_action']
        self.fake.doc = gdoc(['Q4 plan', 'Launch in week 2.', 'Someone added this.'], 'r7')
        self.confirm(action)
        self.app().action_step(self.transport())
        self.assertEqual(self.batches(), [])
        self.assertEqual(self.job()['status'], 'blocked')  # checked before the write: nothing went out
        self.assertIn('The doc changed since this was drafted', str(machine_cards.card(self.row())))

    def create(self, **extra):
        self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Doc ready in Google Docs.', 'next_action': {
            'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': 'Launch notes', 'body': '# Launch\nWeek 3.', **extra}})
        return self.row()['next_action']

    def uploads(self):
        return [r for r in self.fake.requests if r[1] == '/upload/drive/v3/files']

    def test_a_new_doc_is_made_while_prepared_without_an_ok_and_shows_its_link(self):
        """2026-11-03: "need to give approval to create a doc first while the skill says to make one". A new doc is
        private, in the owner's own Drive: nothing goes to anyone, so it is made right away and the to-do links to it."""
        self.fake.granted.add(docs.FILE_SCOPE)
        self.decide('accept')
        self.create(last=True)
        job = self.job()
        self.assertTrue(job['approval_id'].startswith(w.NEW_DOC))
        self.assertEqual((job['status'], job['source']), ('queued', 'assistant'))
        self.app().action_step(self.transport())
        self.assertEqual(len(self.uploads()), 1)
        meta = json.loads(self.fake.files['new1'].split(b'\r\n\r\n', 1)[1].split(b'\r\n', 1)[0])
        self.assertNotIn('id', meta)  # Drive picks the id: a pre-generated one is refused for a Google Doc
        self.assertNotIn('permissions', meta)  # shared with nobody
        self.assertEqual((self.job()['status'], self.job()['message_id']), ('sent', 'docwrite:new1'))
        row = self.row()
        self.assertEqual(row['status'], 'prepared')  # stays open with the doc's link for the owner to look at
        self.assertEqual(row['next_actions'][0]['state']['url'], 'https://docs.google.com/document/d/new1/edit')  # Open the doc
        self.assertRegex(str(machine_cards.card(row)), r'✓ Doc created at [\d:]+\. https://docs.google.com/document/d/new1/edit')
        self.create(last=True)
        self.app().action_step(self.transport())
        self.assertEqual(len(self.uploads()), 1)  # the same doc saved again is never made twice

    def test_an_unclear_upload_is_never_sent_twice(self):
        self.fake.granted.add(docs.FILE_SCOPE)
        acct = next(x for x in self.config['accounts'] if x['id'] == 'acme-docs')
        self.assertEqual(docs.writes_on(self.config, acct, machine_sources_connectors.CONNECTOR_HELPERS), {'create'})
        self.decide('accept')
        self.create()
        self.fake.upload_fails = True  # it was created, but the answer got lost
        self.app().action_step(self.transport())
        self.assertEqual(len(self.uploads()), 1)
        self.assertEqual(self.job()['status'], 'uncertain')
        self.assertIn(b'>Launch</h1><p style="margin:0;padding:0 0 10pt 0">Week 3.</p>', self.fake.files['new1'])
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET retry_at='2000-01-01T00:00:00+00:00'")
        self.app().action_step(self.transport())
        self.assertEqual(len(self.uploads()), 1)
        self.assertEqual((self.job()['status'], self.job()['message_id']), ('sent', 'docwrite:new1'))  # found by its token
        broker = {r[1] for r in self.fake.requests if r[0] == 'BROKER' and r[1]}
        self.assertNotIn(docs.REPLY_SCOPE, broker)

    def test_a_doc_with_a_step_after_it_keeps_the_to_do_open_for_that_step(self):
        """2026-10-30: a doc made for a partner closed its to-do, though the reply with its link still had to go out.
        Only last:true closes it; otherwise the to-do carries on with the step after the doc, drafted for the owner."""
        self.fake.granted.add(docs.FILE_SCOPE)
        self.decide('accept')
        action = self.create(then='Reply to Robin with the link')
        self.assertEqual(action['then'], 'Reply to Robin with the link')
        self.app().action_step(self.transport())
        self.assertEqual(self.job()['status'], 'sent')
        row = self.row()
        self.assertEqual(row['status'], 'accepted')  # not done: the reply is still to do
        with self.store.connect() as db:
            prep = db.execute('SELECT status,decision_id,job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()
            step = db.execute('SELECT choice,feedback,source FROM decisions WHERE id=?', (prep['decision_id'],)).fetchone()
            closed = db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND choice='complete'", (self.sid,)).fetchone()[0]
        self.assertEqual((prep['status'], step['choice'], step['source'], closed), ('queued', 'continue', 'assistant', 0))
        self.assertIn('Created “Launch notes” in Google Docs (https://docs.google.com/document/d/new1/edit)', step['feedback'])
        self.assertIn('Reply to Robin with the link', step['feedback'])
        self.assertIn('never send it', step['feedback'])

    def pressed(self, **draft):
        """A Do it whose run saved a doc with a step after it; its to-do had been told of before."""
        self.fake.granted.add(docs.FILE_SCOPE)
        self.decide('accept')
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO deliveries(suggestion_id,status,reminder,message_id,updated_at) VALUES(?,'sent',0,'7','2026-12-01T00:00:00+00:00')", (self.sid,))
            job, self.began = db.execute('SELECT job_id,created_at FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()
            db.execute("UPDATE preparations SET status='running',started_at=? WHERE job_id=?", (self.began, job))
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES(?,?,?,'ok',?,?)",
                       (job, self.sid, job, self.began, self.began))
        self.app().action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'body': 'Doc ready in Google Docs.', 'outcome': 'needs_you', 'needs': 'Look at the doc', 'next_action': {
            'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': 'Launch notes', 'body': '# Launch',
            'then': 'Reply to Robin with the link', **draft}})
        return job

    def prep(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())

    def told(self):
        """Whether a notice of this to-do is on its way."""
        from machine.delivery import deliver
        with self.store.connect() as db:
            return bool(db.execute('SELECT 1' + deliver.QUEUED, ('9999', '9999', None, None)).fetchone())

    def test_one_press_stays_one_job_while_the_app_makes_its_doc(self):
        first = self.pressed()
        app = self.app()
        row = self.row()
        self.assertEqual((row['status'], row['preparation_status'], row['preparation_started_at']), ('accepted', 'starting', self.began))
        self.assertEqual([x['title'] for x in app.preparation_progress(self.sid)['steps']], ['Writing the doc…'])
        self.assertEqual(app.preparation_progress(self.sid)['started_at'], self.began)
        self.assertFalse(self.told())
        with self.store.connect() as db:  # the Slack bot goes on following it
            asked = db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND choice='accept'", (self.sid,)).fetchone()[0]
            with patch.object(bot_run, 'decision_of', lambda entry: asked):
                self.assertTrue(bot_run.its_run(app, db, self.prep(), {'suggestion_id': self.sid}))
        started = []
        begin = lambda request: started.append(request) or {'status': 'admitted'}
        app.preparation_step(begin)
        self.assertEqual((started, self.row()['status']), ([], 'accepted'))  # the run after it waits for the doc
        app.action_step(self.transport())
        self.assertEqual((self.job()['status'], len(self.uploads())), ('sent', 1))
        after = self.prep()
        self.assertEqual((after['status'], after['decision_id']), ('queued', 'after:' + self.job()['id']))
        self.assertNotEqual(after['job_id'], first)
        self.assertEqual((self.row()['preparation_status'], app.preparation_progress(self.sid)['status']), ('starting', 'starting'))
        with self.store.connect() as db:
            self.assertIn('Reply to Robin with the link', db.execute('SELECT feedback FROM decisions WHERE id=?', (after['decision_id'],)).fetchone()[0])
        app.preparation_step(begin)
        self.assertEqual([r['job_id'] for r in started], [after['job_id']])
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running',started_at='2099-01-01T00:00:00+00:00' WHERE suggestion_id=?", (self.sid,))
        self.assertEqual(self.row()['preparation_started_at'], self.began)  # its clock counts on
        self.assertFalse(self.told())
        app.action('prepare', {'suggestion_id': self.sid, 'job_id': after['job_id'], 'body': 'The reply is ready.', 'outcome': 'done'})
        self.assertEqual(self.row()['status'], 'prepared')
        self.assertTrue(self.told())

    def test_a_step_that_comes_to_nothing_shows_the_result_and_tells_it(self):
        for how in ('refused', 'unclear', 'late'):
            with self.subTest(how):
                self.setUp()
                self.pressed()
                if how == 'refused':
                    self.fake.upload_refused = b'{"error":{"code":403,"errors":[{"reason":"accessNotConfigured"}]}}'
                elif how == 'unclear':
                    self.fake.upload_fails = True
                if how == 'late':
                    with self.store.connect() as db:
                        db.execute("UPDATE action_jobs SET created_at='2000-01-01T00:00:00+00:00'")
                else:
                    self.app().action_step(self.transport())
                after_doc.ended(self.store)
                self.assertEqual((self.row()['status'], self.prep()['status']), ('prepared', 'done'))
                self.assertTrue(self.told())
                if how == 'late':  # made after all: it goes on from there
                    self.app().action_step(self.transport())
                    self.assertEqual((self.job()['status'], self.row()['status'], self.prep()['status']), ('sent', 'accepted', 'queued'))

    def test_a_doc_that_is_the_last_of_it_is_a_result(self):
        self.pressed(last=True)
        self.assertEqual(self.row()['status'], 'prepared')
        self.assertTrue(self.told())

    def test_stop_and_a_message_while_the_app_makes_the_doc(self):
        self.pressed()
        self.assertTrue(self.app().chat_stop(self.sid)['stopped'])
        self.app().action_step(self.transport())
        after_doc.ended(self.store)
        self.assertEqual((len(self.uploads()), self.job()['status'], self.prep()['status']), (0, 'cancelled', 'blocked'))
        self.setUp()
        self.pressed()
        self.app().action('decide', {'suggestion_id': self.sid, 'choice': 'other', 'feedback': 'Not a doc, only a reply', 'decision_id': 'said-1'}, owner_dashboard=True)
        self.app().action_step(self.transport())
        after_doc.ended(self.store)
        self.assertEqual((len(self.uploads()), self.prep()['decision_id'], self.prep()['status'], self.row()['status']), (0, 'said-1', 'queued', 'instructions'))

    def test_a_refused_new_doc_says_what_and_waits_for_the_owner(self):
        """The 403 line said only "Google Docs refused it (error 403)". It says what was refused now, and the owner can
        try it again with Review and create; an owner-approved doc with last:true closes the to-do."""
        self.fake.granted.add(docs.FILE_SCOPE)
        self.decide('accept')
        self.fake.upload_refused = (b'{"error":{"code":403,"message":"Google Docs API has not been used","status":"PERMISSION_DENIED",'
                                    b'"details":[{"reason":"SERVICE_DISABLED"}],"errors":[{"reason":"accessNotConfigured"}]}}')
        action = self.create(last=True)
        self.app().action_step(self.transport())
        self.assertEqual(self.job()['status'], 'failed')
        card = str(machine_cards.card(self.row()))
        self.assertIn('Google Docs is turned off for this Google sign-in', card)
        self.assertNotIn('Google API has not been used', card)  # Google's message text never reaches the to-do
        self.fake.upload_refused = None
        self.confirm(action)
        self.app().action_step(self.transport())
        self.assertEqual(self.job()['status'], 'sent')
        self.assertEqual(self.row()['status'], 'completed')

    def test_the_to_do_names_the_place_the_doc_goes(self):
        self.fake.granted.add(docs.FILE_SCOPE)
        self.decide('accept')
        with self.assertRaises(ValueError) as caught:
            self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Your notes are ready to put in Word.', 'next_action': {
                'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': 'Launch notes', 'body': 'Week 3.', 'last': True}})
        self.assertIn('name Google Docs', str(caught.exception))


class Microsoft(unittest.TestCase):
    """Word on OneDrive and SharePoint: Files.ReadWrite.All only after Allow edits; the file put back with If-Match."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'microsoft_broker': {'url': 'https://cp.example/api/microsoft/token'},
                       'accounts': [OUTLOOK, ACCOUNT]}
        mail_grants.put(self.config, 'microsoft', OWNER, 'refresh-1')
        from machine.sources import ms_graph
        ms_graph._tokens.clear()
        self.granted = ['Files.Read.All', 'Files.ReadWrite.All']
        self.requests, self.file, self.tag, self.created = [], word('<w:r><w:t>Launch in week 2.</w:t></w:r>'), 1, {}
        self.race = False
        patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)
        self.transport = w.DocWriteTransport(self.config, docs, helpers_for())

    def item(self):
        return {'id': 'i1', 'name': 'SOW.docx', 'size': len(self.file), 'cTag': f'c{self.tag}', 'eTag': f'e{self.tag}',
                'webUrl': 'https://acme-my.sharepoint.com/sow', '@microsoft.graph.downloadUrl': 'https://acme-my.sharepoint.com/download/sow'}

    def respond(self, request, data=None, timeout=None):
        url = urllib.parse.urlsplit(request.full_url)
        method = request.get_method()
        if url.netloc == 'cp.example':
            body = json.loads(request.data)
            self.requests.append(('BROKER', body.get('scope')))
            if not body.get('scope'):
                return Response(json.dumps({'scopes': self.granted}).encode())
            return Response(json.dumps({'access_token': 'access', 'expires_in': 3600}).encode())
        if url.netloc == 'acme-my.sharepoint.com':
            return Response(self.file)
        self.requests.append((method, urllib.parse.unquote(url.path)))
        if url.path == '/v1.0/drives/d1/items/i1' and method == 'GET':
            return Response(json.dumps(self.item()).encode())
        if url.path == '/v1.0/drives/d1/items/i1/content' and method == 'PUT':
            if self.race or request.get_header('If-match') != f'e{self.tag}':
                raise urllib.error.HTTPError(request.full_url, 412, 'precondition', {}, io.BytesIO(b''))
            self.file, self.tag = request.data, self.tag + 1
            return Response(json.dumps(self.item()).encode())
        name = urllib.parse.unquote(url.path).removeprefix('/v1.0/me/drive/root:/')
        if method == 'GET' and name in self.created:
            return Response(json.dumps({'id': 'n1', 'size': len(self.created[name]), 'parentReference': {'driveId': 'd1'}}).encode())
        if method == 'GET':
            raise urllib.error.HTTPError(request.full_url, 404, 'no', {}, io.BytesIO(b''))
        if method == 'PUT' and name.endswith(':/content'):
            self.assertEqual(dict(urllib.parse.parse_qsl(url.query)), {'@microsoft.graph.conflictBehavior': 'fail'})
            self.created[name.removesuffix(':/content')] = request.data
            return Response(json.dumps({'id': 'n1', 'parentReference': {'driveId': 'd1'}}).encode())
        raise AssertionError('unexpected request ' + request.full_url)

    def edit(self):
        context = w.context(self.config, docs, helpers_for(), {'d1!i1': {'account_id': 'acme-docs', 'doc_title': 'SOW', 'provider': 'microsoft'}},
                            {'kind': 'doc_write', 'op': 'edit', 'file_id': 'd1!i1'})
        return w.validate({'kind': 'doc_write', 'op': 'edit', 'file_id': 'd1!i1', 'changes': [{'find': 'week 2', 'replace': 'week 3'}]}, context)

    def test_without_allow_edits_nothing_is_offered_to_write(self):
        self.granted = ['Files.Read.All']
        self.assertEqual(docs.writes_on(self.config, ACCOUNT, helpers_for()), set())
        with self.assertRaises(ValueError):
            self.edit()
        self.assertTrue(machine_sources_connectors.docs_write_offered({}, 'microsoft'))
        self.assertTrue(machine_sources_connectors.docs_write_offered({'manage_url': 'https://cp.example/a', 'docs_write_consent': ['microsoft']}, 'microsoft'))
        self.assertFalse(machine_sources_connectors.docs_write_offered({'manage_url': 'https://cp.example/a'}, 'microsoft'))

    def test_an_edit_puts_the_file_back_only_onto_the_version_it_read(self):
        action = self.edit()
        self.assertEqual(action['version'], 'c1')
        self.transport.preflight(action)
        self.assertEqual(self.transport.send(action, {}), {'message_id': 'docwrite:d1!i1'})
        self.assertEqual(texts(w.docx_snapshot(self.item(), self.file, 'd1!i1')), ['Launch in week 3.'])
        self.assertIn(('BROKER', 'Files.ReadWrite.All'), self.requests)
        with self.assertRaises(ValueError):  # the same approval again: the doc moved on
            self.transport.preflight(action)
        self.assertEqual(self.transport.send(action, {}), {'rejected': 409})
        self.assertEqual(len([r for r in self.requests if r[0] == 'PUT']), 1)

    def test_a_change_between_the_read_and_the_put_is_refused(self):
        action = self.edit()
        self.race = True
        self.assertEqual(self.transport.send(action, {}), {'rejected': 412})
        self.assertIn('The doc changed since this was drafted', w.failed(action, 412))
        self.assertEqual(texts(w.docx_snapshot(self.item(), self.file, 'd1!i1')), ['Launch in week 2.'])

    def test_a_new_word_doc_never_overwrites_a_file(self):
        self.created['Plan.docx'] = b'someone else'
        action = w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-docs', 'title': 'Plan', 'body': 'Hello'},
                            {'accounts': {'acme-docs': {'provider': 'microsoft', 'writes': ['create', 'edit']}}})
        self.transport.preflight(action)
        self.assertEqual(action['proof'], {'name': 'Plan (2).docx'})
        self.assertEqual(self.transport.send(action, {}), {'message_id': 'docwrite:d1!n1'})
        self.assertEqual(self.created['Plan.docx'], b'someone else')
        self.assertEqual(self.transport.reconcile(action, {}), {'message_id': 'docwrite:d1!n1'})


WORK = {'boundaries': ['work:Acme'], 'emails': [OWNER]}


class Area(unittest.TestCase):
    """A doc goes only where the to-do lives: its own area (Work at that company, or Personal), and the conversation's own
    address when that one can. 2026-10-30: a Work to-do's doc went to a personal Hotmail OneDrive."""

    def context(self, *targets, area=WORK):
        return {'accounts': dict(targets), 'area': area}

    HOTMAIL = ('home-docs', {'name': 'me@hotmail.example', 'email': 'me@hotmail.example', 'provider': 'microsoft',
                             'boundary': 'personal:me', 'writes': ['create', 'edit']})
    GOG = ('acme-gmail', {'name': OWNER, 'email': OWNER, 'provider': 'google', 'boundary': 'work:Acme', 'writes': ['create']})

    def create(self, account_id, context):
        return w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': account_id, 'title': 'Plan', 'body': 'Hi'}, context)

    def test_never_another_areas_account(self):
        with self.assertRaises(ValueError) as caught:
            self.create('home-docs', self.context(self.HOTMAIL, self.GOG))
        self.assertIn('Personal, not this to-do’s area (Work at Acme)', str(caught.exception))
        self.assertIn('Use acme-gmail instead', str(caught.exception))
        self.assertEqual(self.create('acme-gmail', self.context(self.HOTMAIL, self.GOG))['provider'], 'google')

    def test_none_in_the_area_says_so_plainly(self):
        with self.assertRaises(ValueError) as caught:
            self.create('home-docs', self.context(self.HOTMAIL))
        # a hosted Machine: Google takes no docs there, so only what the owner can connect is named
        self.assertIn('Connect Microsoft OneDrive for Work', str(caught.exception))
        self.assertNotIn('Google', str(caught.exception))
        # a personal to-do may use it
        self.assertEqual(self.create('home-docs', self.context(self.HOTMAIL, area={'boundaries': ['personal:phone'], 'emails': []}))['provider'],
                         'microsoft')

    def test_google_is_named_only_where_the_owner_can_connect_it(self):
        """Their own Google sign-in with Drive on their own computer takes docs, so another one can be added: the line
        names Google Docs too. 2026-11-07: hosted to-dos asked to connect Google Docs, which a hosted Machine can't."""
        home_gmail = ('home-gmail', {**self.GOG[1], 'email': 'me@gmail.example', 'boundary': 'personal:me'})
        with self.assertRaises(ValueError) as caught:
            self.create('home-gmail', self.context(home_gmail))
        self.assertIn('Connect Google Docs or Microsoft OneDrive for Work', str(caught.exception))
        self.assertEqual(w.connect_line({'boundaries': ['personal:me']}), 'Connect Microsoft OneDrive for Personal')
        self.assertFalse(w.google_offered({'home-docs': self.HOTMAIL[1]}))
        self.assertTrue(w.google_offered(dict([home_gmail])))
        # a hosted Machine whose account page offers Connect Google Docs names it too; one that doesn't, only OneDrive
        hosted = {'manage_url': 'https://cp.example/account'}
        self.assertTrue(w.google_offered({}, {**hosted, 'docs_consent': ['google', 'microsoft']}))
        self.assertFalse(w.google_offered({}, {**hosted, 'docs_consent': ['microsoft']}))
        with self.assertRaises(ValueError) as caught:
            self.create('nowhere', {**self.context(self.HOTMAIL), 'google': True})
        self.assertIn('Connect Google Docs or Microsoft OneDrive for Work', str(caught.exception))

    def test_the_conversations_own_address_first(self):
        other = ('acme-docs', {'name': 'docs@acme.example', 'email': 'docs@acme.example', 'provider': 'microsoft',
                               'boundary': 'work', 'writes': ['create']})
        with self.assertRaises(ValueError) as caught:
            self.create('acme-docs', self.context(other, self.GOG))
        self.assertIn('put the doc in acme-gmail', str(caught.exception))
        self.assertTrue(w.fits('work', WORK) and w.fits('work:Acme', {'boundaries': ['work']}))
        self.assertFalse(w.fits('work:Other', WORK))

    def test_area_of_a_to_do_and_wording(self):
        config = {'accounts': [GMAIL, {'id': 'phone', 'service': 'android', 'boundary': 'personal:phone'}]}
        self.assertEqual(w.area(config, ['acme-gmail']), WORK)
        word = {'kind': 'doc_write', 'op': 'create', 'provider': 'microsoft', 'title': 'Plan', 'body': 'x'}
        self.assertEqual(w.wording([word], ['Needs you: approve creating the Google Doc.']),
                         ['the doc goes to Word, but the to-do says “Google Doc”: name Word'])
        self.assertEqual(w.wording([word], ['Ready to put in Word.']), [])
        self.assertTrue(w.wording([{**word, 'provider': 'google'}], ['A new Word doc is ready']))
        self.assertEqual(w.wording([{**word, 'provider': 'google'}], ['Ready to put in Google Docs. A word on pricing.']), [])

    def test_the_title_shows_once(self):
        action = {'op': 'create', 'provider': 'microsoft', 'title': 'Salesflare inclusion for Partner',
                  'body': '# Salesflare inclusion  for partner\nFor the guide\n## Search title'}
        self.assertEqual(w.preview(action), 'New doc in Word: “Salesflare inclusion for Partner”\n\nFor the guide\n## Search title')
        self.assertEqual(w.untitled({**action, 'body': '# Other\nx'}), '# Other\nx')


class GogDocs(unittest.TestCase):
    """A Google Doc through the owner's own gog sign-in for Gmail: only with the drive scope it already has, reads
    --readonly, the writes --allow-write, the text written once into the empty doc Drive made (and gave its id)."""

    def setUp(self):
        self.account = {'id': 'acme-gmail', 'email': OWNER, 'transport': 'gog', 'client': 'acme', 'boundary': 'work:Acme'}
        self.config = {'gog': '/usr/bin/gog-fake', 'accounts': [self.account]}
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, credential=lambda config, name: 'pw')
        self.scopes = ['email', docs.REPLY_SCOPE, 'https://www.googleapis.com/auth/gmail.modify']
        self.calls, self.doc, self.created, self.fail_fill, self.refuse = [], None, {}, False, None
        patch('subprocess.run', side_effect=self.gog).start()
        self.addCleanup(patch.stopall)

    def gog(self, command, env=None, **_):
        self.assertEqual(env['GOG_KEYRING_PASSWORD'], 'pw')
        if command[1:3] == ['auth', 'list']:
            return types.SimpleNamespace(returncode=0, stdout=json.dumps({'accounts': [{'email': OWNER, 'client': 'acme', 'scopes': self.scopes}]}), stderr='')
        api, version, method = command[3:6]
        flag = lambda name: command[command.index(name) + 1]
        body = json.loads(Path(flag('--body')[1:]).read_text()) if '--body' in command else None
        self.calls.append((method, flag('--scope'), '--allow-write' in command, '--readonly' in command, flag('--account')))
        out = {}
        if method == 'drive.files.generateIds':
            raise AssertionError('a Google Doc never takes a generated id')
        elif method == 'drive.files.create':
            if 'id' in body or self.refuse:  # Drive refuses a Google Doc under a pre-generated id: what gog printed on 2026-11-03
                said = self.refuse or ('{\n  "error": {\n    "code": 403,\n    "message": "Generated IDs are not supported.",\n'
                                       '    "errors": [{"reason": "forbidden"}],\n    "status": "PERMISSION_DENIED"\n  }\n}')
                return types.SimpleNamespace(returncode=6, stdout=json.dumps({'error': {'class': 'permission', 'code': 6, 'message': 'drive.files.create: ' + said}}),
                                             stderr='drive.files.create: ' + said)
            self.created['g1'] = body
            self.doc = {'revisionId': 'r1', 'body': {'content': [{'paragraph': {'elements': [{'startIndex': 1, 'endIndex': 2, 'textRun': {'content': '\n'}}]}}]}}
            out = {'id': 'g1'}
        elif method == 'docs.documents.get':
            out = self.doc
        elif method == 'docs.documents.batchUpdate':
            if self.fail_fill:
                return types.SimpleNamespace(returncode=1, stdout='', stderr='timeout')
            self.fill = body
            text = body['requests'][0]['insertText']['text']
            self.doc = {'revisionId': 'r2', 'body': {'content': [{'paragraph': {'elements': [{'startIndex': 1, 'endIndex': 2 + len(text), 'textRun': {'content': text + '\n'}}]}}]}}
        elif method == 'drive.files.list':
            token = json.loads(flag('--params'))['q']
            out = {'files': [{'id': k, 'name': b['name']} for k, b in self.created.items()
                             if f"value='{b['appProperties'][w.WRITE_KEY]}'" in token]}
        elif method == 'drive.files.get':
            out = {'id': 'g1', 'trashed': False} if 'g1' in self.created else None
            if out is None:
                return types.SimpleNamespace(returncode=1, stdout='{"error":{"message":"{\\"code\\": 404}"}}', stderr='404')
        return types.SimpleNamespace(returncode=0, stdout=json.dumps(out), stderr='')

    def test_the_run_is_told_how_to_search_that_drive(self):
        """doc-find reads Docs connections only: a file in the Drive of a gog sign-in was called missing (2026-11-23)."""
        from machine.sources.connectors import doc_write_prompt
        found = w.targets(self.config, docs, self.helpers)
        with patch.object(w, 'targets', return_value=found):
            self.assertIn(f"--readonly drive search '<words>'. doc-find doesn't look there: {OWNER}.", doc_write_prompt(self.config))
            found['acme-gmail'].pop('gog')  # a Docs connection instead: doc-find reads it
            self.assertNotIn('drive search', doc_write_prompt(self.config))

    def test_the_run_is_told_how_to_space_a_doc_and_to_match_the_page_its_copy_goes_on(self):
        """2026-12-01: asked for spacing, the chat had no way to space a doc; told the listings were still bad, it
        critiqued the copy instead of matching the other entries on the page."""
        from machine.app import preparation
        from machine.sources.connectors import doc_write_prompt
        with patch.object(w, 'targets', return_value=w.targets(self.config, docs, self.helpers)):
            line = doc_write_prompt(self.config)
        self.assertIn('no_list|page_break|space}', line)
        self.assertIn("so space an existing doc's paragraphs with style:'space'", line)
        job = {'job_id': 'j' * 32, 'suggestion_id': 's1'}
        self.assertIn('takes the shape of the entries already there', preparation.preparation_prompt(job))
        self.assertIn('still looks wrong or bad, it asks you to fix it now', preparation.chat_prompt(job))

    def test_a_new_google_doc_with_the_gog_sign_in(self):
        self.assertTrue(docs.gog_google(self.account))
        found = w.targets(self.config, docs, self.helpers)
        self.assertEqual(found['acme-gmail']['provider'], 'google')
        self.assertEqual(found['acme-gmail']['writes'], ['create'])
        context = w.context(self.config, docs, self.helpers, {}, {'kind': 'doc_write', 'op': 'create'}, WORK)
        action = w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-gmail', 'title': 'Plan',
                             'body': '# Plan\nWeek 3.', 'then': 'Reply with the link'}, context)
        transport = w.DocWriteTransport(self.config, docs, self.helpers)
        transport.preflight(action)
        self.assertEqual(transport.send(action, {}), {'message_id': 'docwrite:g1', 'url': 'https://docs.google.com/document/d/g1/edit'})
        self.assertEqual(self.created['g1'], {'name': 'Plan', 'mimeType': docs.DOC_MIME, 'appProperties': {w.WRITE_KEY: action['proof']['token']}})
        self.assertEqual(self.fill['requests'][0]['insertText']['text'], 'Plan\nWeek 3.')
        self.assertEqual(self.fill['writeControl'], {'requiredRevisionId': 'r1'})
        for method, scope, write, readonly, account in self.calls:
            self.assertEqual((scope, account), (docs.REPLY_SCOPE, OWNER))  # only the drive scope it has, never Gmail's
            self.assertEqual((write, readonly), (method in ('drive.files.create', 'docs.documents.batchUpdate'),
                                                 method not in ('drive.files.create', 'docs.documents.batchUpdate')))

    def test_a_refusal_says_what_was_refused_in_plain_words(self):
        """2026-11-03: "Google Docs refused it (error 403)" said nothing. Google's label from its error body picks the line;
        its message text never shows."""
        context = w.context(self.config, docs, self.helpers, {}, {'kind': 'doc_write', 'op': 'create'}, WORK)
        action = w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-gmail', 'title': 'Plan', 'body': 'Week 3.'}, context)
        transport = w.DocWriteTransport(self.config, docs, self.helpers)
        for body, said in (('{"error": {"code": 403, "status": "PERMISSION_DENIED", "details": [{"reason": "SERVICE_DISABLED"}]}}',
                            'Google Docs is turned off for this Google sign-in'),
                           ('{"error": {"code": 403, "errors": [{"reason": "storageQuotaExceeded"}]}}', 'Your Google Drive is full'),
                           ('{"error": {"code": 403, "status": "PERMISSION_DENIED", "details": [{"reason": "ACCESS_TOKEN_SCOPE_INSUFFICIENT"}]}}',
                            'may read docs but not create them'),
                           ('{"error": {"code": 403, "errors": [{"reason": "userRateLimitExceeded"}]}}', 'too busy'),
                           ('{"error": {"code": 403, "message": "nope"}}', 'didn’t let this account create the doc (error 403)')):
            self.refuse = body
            transport.preflight(action)
            result = transport.send(action, {})
            self.assertEqual(result['rejected'], 403)
            line = w.failed(action, result['rejected'], result.get('reason'))
            self.assertIn(said, line)
            self.assertIn('Nothing was changed', line)
            self.assertNotIn('nope', line)
        self.assertIn('can view the doc but not edit it', w.failed({'op': 'edit', 'provider': 'google'}, 403, 'insufficientFilePermissions'))
        self.assertIn('can view the doc but not edit it', w.failed({'op': 'edit', 'provider': 'google'}, 403))

    def test_a_doc_made_for_the_to_do_is_its_own_for_later_edits(self):
        """2026-11-14: a doc The Machine made in a to-do's chat was refused for a later edit there ("isn't recognized as
        belonging to this task, paste its link"). The doc it made for the to-do is the to-do's own, edited through the sign-in
        that made it. A doc it didn't make for this to-do still isn't, and the refusal names the ids it may use."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        store.commit_page('acme-gmail', {}, [ux_event('acme-gmail', 'm1'), ux_event('acme-gmail', 'm2')])
        with store.connect() as db:
            first, second = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
        sid = store.suggest('doc-task', 'Write the partner copy', 'Draft both texts in a doc.', [first])['id']
        other = store.suggest('other-task', 'Another to-do', 'Something else.', [second])['id']
        context = w.context(self.config, docs, self.helpers, {}, {'kind': 'doc_write', 'op': 'create'}, WORK)
        made = w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-gmail', 'title': 'Plan', 'body': 'Week 3.'}, context)
        transport = w.DocWriteTransport(self.config, docs, self.helpers)
        transport.preflight(made)
        self.assertEqual(transport.send(made, {})['message_id'], 'docwrite:g1')
        with store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,"
                       "rfc_message_id,message_id) VALUES('j1',?,'r1',?,'sent','2026-11-13T20:45:00+00:00','2026-11-13T20:46:00+00:00',"
                       "?,'assistant','','docwrite:g1')", (sid, json.dumps(made), w.NEW_DOC + 'x'))
            files = machine_sources_connectors.doc_write_files(db, '[]', self.config, WORK, sid)
            self.assertEqual(files, {'g1': {'account_id': 'acme-gmail', 'doc_title': 'Plan', 'provider': 'google', 'made': True}})
            self.assertEqual(machine_sources_connectors.doc_write_files(db, '[]', self.config, WORK, other), {})  # another to-do's doc isn't this one's
        self.doc = gdoc(['Plan', 'Week 3.'], 'r2')
        edit = {'kind': 'doc_write', 'op': 'edit', 'file_id': 'https://docs.google.com/document/d/g1/edit', 'changes': [{'append': 'Week 4.'}]}
        action = w.validate(edit, w.context(self.config, docs, self.helpers, files, edit, WORK))  # its link works as well as its id
        self.assertEqual((action['file_id'], action['account_id'], action['version'], action.get('made')), ('g1', 'acme-gmail', 'r2', True))
        transport.preflight(action)
        self.assertEqual(transport.send(action, {}), {'message_id': 'docwrite:g1'})
        self.assertEqual(self.calls[-1], ('docs.documents.batchUpdate', docs.REPLY_SCOPE, True, False, OWNER))
        # the guard stays: a doc that isn't this to-do's own, or one the gog sign-in didn't make, is never edited through it
        for file_id in ('someone-elses-doc', 'https://docs.google.com/document/d/someone-elses-doc/edit'):
            with self.assertRaises(ValueError) as caught:
                w.validate({**edit, 'file_id': file_id}, w.context(self.config, docs, self.helpers, files, edit, WORK))
            self.assertIn('g1 (Plan), made for it', str(caught.exception))
            self.assertIn('Never ask the owner to paste a link', str(caught.exception))
        linked = {'g1': {**files['g1'], 'made': False}}
        with self.assertRaises(ValueError) as caught:
            w.validate(edit, w.context(self.config, docs, self.helpers, linked, edit, WORK))
        self.assertIn('Editing docs is not allowed', str(caught.exception))
        with self.assertRaises(w.OwnerError):  # the transport checks it again: no made, no gog edit
            transport.preflight({**action, 'made': False})

    def test_an_unclear_fill_is_finished_once_and_a_sign_in_without_drive_is_no_place(self):
        context = w.context(self.config, docs, self.helpers, {}, {'kind': 'doc_write', 'op': 'create'}, WORK)
        action = w.validate({'kind': 'doc_write', 'op': 'create', 'account_id': 'acme-gmail', 'title': 'Plan', 'body': 'Week 3.'}, context)
        transport = w.DocWriteTransport(self.config, docs, self.helpers)
        transport.preflight(action)
        self.fail_fill = True
        self.assertEqual(transport.send(action, {}), {})  # unclear: never written again by send
        self.fail_fill = False
        self.assertEqual(transport.reconcile(action, {})['message_id'], 'docwrite:g1')
        self.assertEqual(transport.reconcile(action, {})['message_id'], 'docwrite:g1')
        self.assertEqual(len([c for c in self.calls if c[0] == 'docs.documents.batchUpdate']), 2)  # the failed one, then once
        self.assertEqual(len([c for c in self.calls if c[0] == 'drive.files.create']), 1)
        self.scopes = ['email', 'https://www.googleapis.com/auth/gmail.modify']
        self.assertEqual(w.targets(self.config, docs, self.helpers), {})


if __name__ == '__main__':
    unittest.main()
