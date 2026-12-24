"""A mail's own words and what it quotes: told by structure, in any language, and nothing the sender wrote is lost."""
import base64
import tempfile
import time
import unittest
from pathlib import Path

from machine.sources import ms_graph
from machine.sending import signatures
from machine.mail_quotes import mail_html, new_html
from machine.people import bounces
from machine.sources.gmail import attachment_names, message_event, unreadable
from machine.main import Store
from machine.store.voices import own_text
from machine.text import (QUOTED_MARK, message_attachments, message_body, message_html, message_images, own_part, quoted_history,
                          split_quoted_history, trim_quoted_history)

ACCOUNT = {'id': 'work', 'email': 'ann@example.com'}
PEOPLE = 'bob roe <bob@example.org> ann poe <ann@example.com>'
ASKED = 'Can you sign the contract before Friday?'
HEADERS = {
    'English': 'From: Ann Poe <ann@example.com>\nSent: Monday, 3 May 2027 10:00\nTo: Bob Roe\nSubject: Contract\n\n',
    'Dutch': 'Van: Ann Poe <ann@example.com>\nVerzonden: maandag 3 mei 2027 10:00\nAan: Bob Roe\nOnderwerp: Contract\n\n',
    'German': 'Von: Ann Poe <ann@example.com>\nGesendet: Montag, 3. Mai 2027 10:00\nAn: Bob Roe\nBetreff: Contract\n\n',
    'French': 'De : Ann Poe <ann@example.com>\nEnvoyé : lundi 3 mai 2027 10:00\nÀ : Bob Roe\nObjet : Contract\n\n',
    'Italian': 'Da: Ann Poe [mailto:ann@example.com]\nInviato: lunedì 3 maggio 2027 10:00\nA: Bob Roe\nOggetto: Contract\n\n',
    'Polish': 'Od: Ann Poe <ann@example.com>\nWysłano: poniedziałek, 3 maja 2027 10:00\nDo: Bob Roe\nTemat: Contract\n\n',
    'under a rule': '________________________________\nVan: Ann Poe <ann@example.com>\nVerzonden: maandag 3 mei 2027 10:00\nAan: Bob\n\n',
    'in bold': '*From:* Ann Poe <ann@example.com>\n*Date:* Monday, 3 May 2027 at 10:00\n*To:* Bob Roe\n*Subject:* Contract\n\n',
    'without an address': 'From: Ann Poe\nDate: Monday, 3 May 2027 at 10:00\nTo: Bob Roe\nSubject: Contract\n\n',
    'under its own line': '-----Ursprüngliche Nachricht-----\nVon: Ann Poe\nGesendet: 03.05.2027 10:00\nAn: Bob\n\n',
    'under a long line': '--------------- Oorspronkelijk bericht ---------------\nVan: Ann Poe [ann@example.com]\nVerzonden: 03-05-2027 10:00\nAan: Bob\n\n',
    'unmarked, English': 'On Mon, May 3, 2027 at 10:00 AM Ann Poe <ann@example.com> wrote:\n\n',
}
MARKED = {
    'marked itself': '> On 3 May 2027, at 10:00, Ann Poe <ann@example.com> wrote:\n>',
    'Dutch': 'Op ma 3 mei 2027 om 10:00 schreef Ann <ann@example.com>:',
    'Polish': 'pon., 3 maj 2027 o 10:00 Ann <ann@example.com> napisał(a):',
    'Czech': 'po 3. 5. 2027 v 10:00 odesílatel Ann <ann@example.com> napsal:',
    'Japanese': '2027年5月3日(月) 10:00 Ann <ann@example.com>:',
    'Turkish': 'Ann <ann@example.com>, 3 May 2027 Pzt, 10:00 tarihinde şunu yazdı:',
    'Finnish': 'ma 3. toukok. 2027 klo 10.00 Ann (ann@example.com) kirjoitti:',
    'Portuguese, wrapped': 'Ann Poe <ann@example.com> escreveu (segunda, 03/05/2027 à(s)\n10:00):',
    'Norwegian, in capitals elsewhere': 'man. 3. mai 2027 kl. 10:00 skrev Ann <ann@example.com>:',
    'a blank gap under it': 'On Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n\n\n\n',
}


def part(kind, text='', parts=(), **extra):
    out = {'mimeType': kind, 'parts': list(parts), **extra}
    if text:
        out['body'] = {'data': base64.urlsafe_b64encode(text.encode()).decode()}
    return out


def raw(payload, subject='Re: Contract', labels=('INBOX',)):
    headers = [{'name': k, 'value': v} for k, v in (('Subject', subject), ('From', 'Bob Roe <bob@example.org>'), ('To', 'Ann <ann@example.com>'))]
    return {'id': 'm1', 'threadId': 't1', 'internalDate': '1809000000000', 'snippet': '', 'labelIds': list(labels), 'payload': {'headers': headers, **payload}}


class Quotes(unittest.TestCase):
    def test_header_blocks_in_any_language(self):
        for name, header in HEADERS.items():
            for subject in ('Re: Contract', 'AW: Contract', 'Contract'):
                with self.subTest(name, subject=subject):
                    new, history = split_quoted_history(f'Sure.\n\nBob\n{header}{ASKED}\nAnn', subject, PEOPLE)
                    self.assertEqual(new, 'Sure.\n\nBob')
                    self.assertIn(ASKED, history)

    def test_marked_lines_with_the_line_above_them_in_any_language(self):
        for name, above in {**MARKED, 'none': ''}.items():
            for newline in ('\n', '\r\n'):
                with self.subTest(name, newline=newline):
                    text = f'OK.\n\n{above}\n> {ASKED}\n>\n> Ann'.replace('\n', newline)
                    new, history = split_quoted_history(text, 'Re: Contract', PEOPLE)
                    self.assertEqual(new, 'OK.')
                    self.assertIn('> Ann', history)

    def test_prose_is_no_quote(self):
        for text in ('Hi team,\n\nOn Monday I met the client and as they wrote:\nbudget is ok.\nSee you',
                     'Hi,\n\nOn 3 May 2027 I met Ann and this is what she said and wrote:\nthe budget is fine',
                     'Hi,\n\nOn the pricing question, I talked with Ann.\nShe looked at what you wrote:\nit is fine',
                     'Hi,\n\n--- start of the plan ---\n\nPurpose: to sell more\nAudience: everyone\nTone: light\n\nMore to come',
                     'Hi,\n\n----- start of the plan -----\n\nPurpose: to sell more\nAudience: everyone\nTone: light\n\nMore',
                     'Our terms:\n\nPrice: 100\nStart: May 2027\nEnd: June 2027\n\nOK?',
                     'Hi,\n\n-------------\nMeeting room 3, 3 May 2027 10:00\n-------------\n\nSee you there',
                     'It is\n> 5 degrees outside'):
            with self.subTest(text):
                self.assertEqual(split_quoted_history(text, '', PEOPLE), (text, ''))
                self.assertEqual(own_part(text, '', PEOPLE), text)

    def test_a_help_desks_newest_message_is_the_mail_and_the_next_is_quoted(self):
        rule = '-' * 46
        new = f'##- Reply above this line -##\n\n{rule}\n\nBob Roe, 3 May 2027 17:30 CEST\n\nIt works now.'
        for subject in ('Re: Contract', '[Acme] Re: Contract'):
            self.assertEqual(split_quoted_history(new, subject, PEOPLE), (new, ''))
            self.assertEqual(split_quoted_history(f'{new}\n\n{rule}\n\nAnn Poe, 3 May 2027 17:26 CEST\n\n{ASKED}', subject, PEOPLE)[0], new)

    def test_unmarked_lines_under_who_wrote_them(self):
        for name, above in MARKED.items():
            if name != 'marked itself':
                with self.subTest(name):
                    self.assertEqual(split_quoted_history(f'OK.\n\n{above.strip()}\n\n{ASKED}\nAnn', 'Re: Contract', PEOPLE)[0], 'OK.')
                    prose = f'Hi,\n\n{above.strip()}\n\n{ASKED}'
                    if not above.startswith('O'):  # no answer: as written (a line that says "wrote" is a quote anyway)
                        self.assertEqual(split_quoted_history(prose, 'Contract', PEOPLE), (prose, ''))

    def test_answers_between_and_under_quoted_lines_stay(self):
        text = ('Hi Ann, see below.\n\nOn Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n> Can you pay the deposit?\n\n'
                'Yes, on Thursday.\n\n> And the keys?\nWith Tom.\n\n> Thanks,\n> Ann\n')
        self.assertEqual(own_part(text, 'Re: Keys', PEOPLE), 'Hi Ann, see below.\n\nYes, on Thursday.\n\nWith Tom.')
        new, history = split_quoted_history(text, 'Re: Keys', PEOPLE)
        self.assertTrue(new.endswith('With Tom.'))  # with what it answers, for the person
        self.assertEqual(history, '> Thanks,\n> Ann\n')
        bottom = f'On Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n> {ASKED}\n' + '> more\n' * 900 + '\nDone, signed it.'
        self.assertEqual(own_part(bottom, 'Re: Contract', PEOPLE), 'Done, signed it.')
        self.assertIn('Done, signed it.', trim_quoted_history(bottom, 'Re: Contract', PEOPLE)[0])
        long = bottom.replace('> more\n', '> more of what Ann wrote\n' * 4)
        self.assertTrue(trim_quoted_history(long, 'Re: Contract', PEOPLE)[0][:40000].endswith('Done, signed it.'))

    def test_a_quote_a_program_wrapped_is_no_answer(self):
        text = (f'OK.\n\nOn Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n> {ASKED} The import, which was one of the\n'
                'pain points back then, is now very\ndifferent.\n>\n> p. [555](\nhttps://example.com/t\n)\n>\n> Ann')
        self.assertEqual(own_part(text, 'Re: Contract', PEOPLE), 'OK.')

    def test_mail_stored_before_gives_its_answers_too(self):
        stored = ('Hi Ann.\n\n[Quoted earlier messages: first 90 of 90 characters kept. Earlier messages in this thread are separate signals.]\n'
                  'On Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n> The deposit?\n\nOn Thursday.\n\n> Ann')
        self.assertEqual(own_part(stored, 'Re: Keys', PEOPLE), 'Hi Ann.\n\nOn Thursday.')
        unmarked = stored.replace('> ', '')
        self.assertEqual(own_part(unmarked, 'Re: Keys', PEOPLE), 'Hi Ann.')
        self.assertIn('The deposit?', quoted_history(stored, 'Re: Keys', PEOPLE))

    def test_forwards_stay_whole(self):
        other = 'Carl Coe <carl@example.net>'
        for subject, text in (
                ('FW: Contract', f'FYI\n\nFrom: {other}\nSent: Monday, 3 May 2027 10:00\nTo: Bob\nSubject: Contract\n\n{ASKED}'),
                ('RV: Contract', f'FYI\n\nDe: {other}\nEnviado: lunes, 3 de mayo de 2027 10:00\nPara: Bob\nAsunto: Contract\n\n{ASKED}'),
                ('Contract', f'FYI\n\n---------- Forwarded message ---------\nFrom: {other}\nDate: Mon, May 3, 2027 at 10:00 AM\nSubject: Contract\nTo: Bob\n\n{ASKED}'),
                ('Contract', f'FYI\n\n---------- Forwarded message ---------\nFrom: Bob <bob@example.org>\nDate: Mon, May 3, 2027 at 10:00 AM\nSubject: Contract\nTo: Carl\n\n{ASKED}'),
                ('Re: Contract', f'FYI\n\n-------- Przekazana wiadomość --------\nOd: {other}\nData: 3 maja 2027 10:00\nTemat: Contract\nDo: Bob\n\n{ASKED}'),
                ('[EXT] FW: Contract', f'FYI\n\nFrom: {other}\nSent: Monday, 3 May 2027 10:00\nTo: Bob\nSubject: Contract\n\n{ASKED}'),
                ('I: Contract', f'FYI\n\nDa: {other}\nInviato: lunedì 3 maggio 2027 10:00\nA: Bob\nOggetto: Contract\n\n{ASKED}'),
                ('Contract', f'FYI\n\n> Begin forwarded message:\n>\n> From: {other}\n> Subject: Contract\n> Date: 3 May 2027 at 10:00\n> To: Bob\n>\n> {ASKED}')):
            with self.subTest(subject, text=text[:60]):
                self.assertEqual(split_quoted_history(text, subject, PEOPLE), (text, ''))
                self.assertIn(ASKED, own_part(text, subject, PEOPLE))

    def test_who_writes_from_a_second_address_is_answered_not_forwarded(self):
        text = f'Fine.\n\nVon: Anna Poe <anna@example.net>\nGesendet: Montag, 3. Mai 2027 10:00\nAn: Bob\nBetreff: Contract\n\n{ASKED}'
        self.assertEqual(split_quoted_history(text, 'AW: Contract', 'bob roe <bob@example.org> <anna@example.com>')[0], 'Fine.')


class Html(unittest.TestCase):
    def test_editor_spacing_survives_the_text_copy(self):
        for markup in ('<div>A</div><div><br></div><div>B</div>',
                       '<div>A</div><div></div><div>B</div>',
                       '<div>A</div><p>&nbsp;</p><div>B</div>',
                       '<div>A</div><p></p><div>B</div>',
                       '<div>A</div><p><br></p><div>B</div>',
                       'A<br><br>B', '<p>A</p><p>B</p>',
                       '<p style="margin:0 0 16px">A</p><p style="margin:0">B</p>',
                       '<p><br></p><div>A</div><div><br></div><p>&nbsp;</p><div><br></div><div>B</div><p></p>',
                       'A<br><br><br><br>B'):
            with self.subTest(markup=markup):
                self.assertEqual(mail_html(markup), 'A\n\nB')

    def test_adjacent_lines_and_source_indentation_do_not_add_spacing(self):
        for markup in ('<div>A</div><div>B</div>', 'A<br>B', '<div>A<br></div><div>B</div>',
                       '<div>A</div>\n\n  <div>B</div>',
                       '<div><div>A</div></div><div><div>B</div></div>',
                       '<p style="margin:0">A</p><p style="margin:0in">B</p>'):
            with self.subTest(markup=markup):
                self.assertEqual(mail_html(markup), 'A\nB')

    def test_spacing_inside_quotes_keeps_the_quote_mark(self):
        markup = ('<div>Thanks.</div><div>On Monday, Example &lt;sample@example.com&gt; wrote:</div>'
                  '<blockquote type="cite"><p>First.</p><p>Second.</p></blockquote>')
        text = mail_html(markup, 'Re: Sample')
        self.assertIn('> First.\n>\n> Second.', text)
        self.assertEqual(split_quoted_history(text, 'Re: Sample')[0], 'Thanks.')
        self.assertNotIn('Second.', new_html(markup))

    def test_quote_containers(self):
        header = '<b>Van:</b> Ann Poe &lt;ann@example.com&gt;<br><b>Verzonden:</b> maandag 3 mei 2027 10:00<br><b>Aan:</b> Bob<br><b>Onderwerp:</b> Contract'
        for name, quote in {
            'Gmail': f'<div class="gmail_quote"><div class="gmail_attr">Pe lun., 3 mai 2027 la 10:00, Ann &lt;ann@example.com&gt; a scris:<br></div><blockquote class="gmail_quote">{ASKED}</blockquote></div>',
            'Apple Mail': f'<blockquote type="cite"><div>On 3 May 2027, at 10:00, Ann &lt;ann@example.com&gt; wrote:</div><div>{ASKED}</div></blockquote>',
            'Thunderbird': f'<div class="moz-cite-prefix">Ann Poe schreef op 3-5-2027 om 10:00:<br></div><blockquote type="cite" cite="mid:1@example.com">{ASKED}</blockquote>',
            'Yahoo': f'<div class="yahoo_quoted"><div>On Monday, Ann wrote:</div><div>{ASKED}</div></div>',
            'Outlook web': f'<div id="appendonsend"></div><hr><div id="divRplyFwdMsg">{header}</div><div>{ASKED}</div>',
            'Outlook': f'<div style="border-top:solid"><p>{header}</p></div><p>{ASKED}</p>',
        }.items():
            with self.subTest(name):
                text = mail_html(f'<html><body><div>Perfect.</div><div>Bob</div>{quote}</body></html>', 'Re: Contract', PEOPLE)
                self.assertEqual(split_quoted_history(text, 'Re: Contract', PEOPLE)[0], 'Perfect.\nBob')
                self.assertIn(ASKED, text)
                self.assertEqual(new_html(f'<div>Perfect.</div><div>Bob</div>{quote}').replace('<div style="border-top:solid">', ''), '<div>Perfect.</div><div>Bob</div>')

    def test_an_answer_between_two_quotes(self):
        text = mail_html('<div>See below.</div><blockquote type="cite">The deposit?</blockquote><div>On Thursday.</div><blockquote type="cite">And the keys?</blockquote>', 'Re: Keys', PEOPLE)
        self.assertEqual(own_part(text, 'Re: Keys', PEOPLE), 'See below.\n\nOn Thursday.')

    def test_an_indented_paragraph_is_no_quote(self):
        self.assertEqual(mail_html('<p>Our motto is</p><blockquote><p>Less is more</p></blockquote>'), 'Our motto is\n\nLess is more')

    def test_inline_signature_stays_outside_the_following_quote(self):
        prefix = 'Thanks,<br><b>Example team</b>'
        for markup, quote in (
            ('<blockquote>Earlier message.</blockquote>', 'Earlier message.'),
            ('<blockquote type="cite">Earlier message.</blockquote>', '> Earlier message.'),
            ('<div class="gmail_quote"><blockquote>Earlier message.</blockquote></div>', 'Earlier message.'),
        ):
            with self.subTest(markup=markup):
                self.assertEqual(mail_html(prefix + markup), 'Thanks,\nExample team\n\n' + quote)

    def test_signature_under_a_mail_with_a_quote(self):
        body = '<div>Note.</div><div><b>Ann Poe</b></div>'
        self.assertEqual(signatures.new_part(body + f'<hr><div id="divRplyFwdMsg"><b>Od:</b> Bob</div><div>{ASKED}</div>'), body)
        self.assertEqual(signatures.new_part(body), body)


class Parts(unittest.TestCase):
    HTML = part('text/html', f'<p>{ASKED} The bank needs it before the closing.</p>')
    FOOTER = part('text/plain', 'Board mailing list\nhttps://lists.example.org/board')
    EML = part('message/rfc822', filename='old.eml', parts=[part('multipart/alternative', parts=[
        part('text/plain', 'What Carl wrote last year, about something else entirely.'), part('text/html', '<p>What Carl wrote last year</p>')])])

    def test_a_plain_footer_never_stands_in_for_the_mail(self):
        text = message_body(part('multipart/mixed', parts=[self.HTML, self.FOOTER]))
        self.assertIn(ASKED, text)
        self.assertIn('Board mailing list', text)

    def test_an_attached_message_is_not_the_mails_text(self):
        payload = part('multipart/mixed', parts=[self.HTML, self.EML])
        self.assertEqual(message_body(payload), f'{ASKED} The bank needs it before the closing.')
        self.assertNotIn('Carl', message_html(payload))

    def test_a_bounce_keeps_its_delivery_status(self):
        status = part('message/delivery-status', parts=[part('text/plain', 'Final-Recipient: rfc822; carl@example.net\nStatus: 5.1.1')])
        text = message_body(part('multipart/report', parts=[part('text/plain', 'Not delivered.'), status, self.EML]))
        self.assertIn('carl@example.net', text)
        self.assertNotIn('last year', text)

    def test_a_message_sent_on_as_a_file_is_labeled_as_such(self):
        inner = part('text/plain', 'I will pay on Monday.', headers=[{'name': 'From', 'value': 'Carl <carl@example.net>'}, {'name': 'Subject', 'value': 'Invoice'}])
        payload = part('multipart/mixed', parts=[part('message/rfc822', parts=[inner], partId='1', body={'attachmentId': 'a', 'size': 9})])
        self.assertEqual(message_body(payload), '---------- Forwarded message ---------\nFrom: Carl <carl@example.net>\nSubject: Invoice\n\nI will pay on Monday.')
        self.assertEqual([x['name'] for x in message_attachments(payload)], ['Invoice.eml'])

    def test_an_attached_message_is_a_file_of_an_imap_or_outlook_mail(self):
        mime = ('From: a@example.com\r\nContent-Type: multipart/mixed; boundary=B\r\n\r\n--B\r\nContent-Type: text/plain\r\n\r\nSee below.\r\n'
                '--B\r\nContent-Type: message/rfc822\r\nContent-Disposition: attachment; filename="old.eml"\r\n\r\nSubject: Old\r\n\r\nOld text\r\n--B--\r\n')
        payload = ms_graph.payload(mime.encode())
        self.assertEqual([x['name'] for x in message_attachments(payload)], ['old.eml'])
        self.assertIn(b'Old text', base64.urlsafe_b64decode(payload['parts'][1]['body']['data'] + '=='))
        self.assertEqual(message_body(payload).strip(), 'See below.')

    def test_a_note_that_the_program_cannot_show_it_is_no_text(self):
        stub = part('text/plain', 'This email contains content that your mail reader can not show.')
        html = part('text/html', f'<p>{ASKED} The bank needs it before the closing, and Tom has the keys of the house on the other side of town.</p>' * 2)
        self.assertIn(ASKED, message_body(part('multipart/alternative', parts=[stub, html])))
        short = part('text/plain', f'{ASKED} The bank needs it.')
        self.assertEqual(message_body(part('multipart/alternative', parts=[short, html])), f'{ASKED} The bank needs it.')

    def test_both_versions_of_one_text_are_one(self):
        plain = part('text/plain', f'{ASKED} The bank needs it before the closing.')
        for kind in ('multipart/alternative', 'multipart/mixed', ''):
            self.assertEqual(message_body(part(kind, parts=[plain, self.HTML])).count(ASKED), 1, kind)
        related = part('multipart/related', parts=[part('multipart/alternative', parts=[plain, self.HTML]), part('image/png', filename='a.png')])
        self.assertEqual(message_body(part('multipart/mixed', parts=[related])).count(ASKED), 1)

    def test_a_mail_nested_thousands_of_parts_deep_reads_like_any_other(self):
        # a mail loop's bounces, each inside the next: the part walkers once recursed and hit Python's recursion limit
        deep = part('multipart/alternative', parts=[part('text/plain', f'{ASKED} The bank needs it.'),
                                                   part('text/html', f'<p>{ASKED} The bank needs it.</p>')])
        deep = part('multipart/mixed', parts=[deep, part('application/pdf', filename='deed.pdf', partId='9', body={'attachmentId': 'x', 'size': 3}),
                                              part('image/png', partId='8', headers=[{'name': 'Content-ID', 'value': '<logo>'}], body={'attachmentId': 'y'})])
        for n in range(2000):
            deep = part('multipart/mixed', parts=[deep], partId=str(n))
        self.assertEqual(message_body(deep), f'{ASKED} The bank needs it.')
        self.assertEqual(message_html(deep), f'<p>{ASKED} The bank needs it.</p>')
        self.assertEqual([x['name'] for x in message_attachments(deep)], ['deed.pdf'])
        self.assertEqual(message_images(deep), {'logo': '8'})
        event = message_event(ACCOUNT, raw(deep))
        self.assertIn(ASKED, event['body'])
        self.assertEqual(attachment_names(deep), [{'name': 'deed.pdf', 'type': 'application/pdf'}])
        self.assertEqual(unreadable(part('multipart/mixed', parts=[deep, part('application/pkcs7-mime')])), 'encrypted')
        self.assertIsNone(bounces.read_report(deep))
        forwards = part('text/plain', 'I will pay on Monday.')
        for _ in range(2000):  # attached messages inside attached messages, none with text of its own
            forwards = part('message/rfc822', parts=[forwards])
        self.assertEqual(message_body(forwards), '')  # read FORWARDS_READ deep, never failing

    def test_a_long_quote_above_a_signature_is_cut_to_its_start(self):
        quote = '\n'.join(f'> Line {n} of what was said before.' for n in range(900))
        body = trim_quoted_history(f'Sure.\n\nOn Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n{quote}\n\n--\nBob Roe', 'Re: Contract', PEOPLE)[0]
        self.assertLess(len(body), 3300 * 2)
        self.assertIn('Line 899', trim_quoted_history(f'On Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n{quote}', 'Re: Contract', PEOPLE)[0])
        kept = trim_quoted_history(f'Sure.\n\nOn Mon, May 3, 2027 at 10:00 AM Ann <ann@example.com> wrote:\n{quote}\n\nYes, with Tom.\nBob', 'Re: Contract', PEOPLE)[0]
        self.assertLess(len(kept), 3300)
        self.assertEqual(own_part(kept, 'Re: Contract', PEOPLE), 'Sure.\n\nYes, with Tom.\nBob')


class SentOn(unittest.TestCase):
    def test_a_mail_sent_on_is_never_the_senders_own_words(self):
        for note in ('', 'Can you take this one?'):
            for name, header in HEADERS.items():
                if 'unmarked' not in name and 'under' not in name and '@' in header:
                    for dashes in ('', '---------- Doorgestuurd bericht ---------\n'):
                        self.assertEqual(own_text(f'{note}\n\n{dashes}{header}{ASKED}'), note, (name, dashes))
            apple = 'Begin forwarded message:\n\n> From: Ann Poe <ann@example.com>\n> Subject: Contract\n> Date: 3 May 2027 at 10:00\n> To: Bob\n>\n> ' + ASKED
            self.assertNotIn(ASKED, own_text(f'{note}\n\n{apple}'))
            inner = part('text/plain', ASKED, headers=[{'name': 'From', 'value': 'Ann Poe <ann@example.com>'}])
            for subject in ('Contract', 'Fwd: Contract'):
                payload = part('multipart/mixed', parts=[part('text/plain', note), part('message/rfc822', parts=[inner])])
                self.assertEqual(own_text(message_event(ACCOUNT, raw(payload, subject, ('SENT',)))['body']), note, subject)

    def test_their_own_words_stay_theirs(self):
        for text in ('Hi,\n\nWhen: Friday 10:00\nWhere: the office\nWho: Ann and Bob\n\nSee you.', 'One\n\n----------\n\nTwo: 3 May 2027 10:00\n\nThree',
                     'Invoice: 12\nDate: 3 May 2027\nAmount: 40\n\nCan you pay it?'):
            self.assertEqual(own_text(text), text)

    def test_a_hostile_mail_is_read_fast(self):
        begun = time.process_time()
        for text in ('a' + '\n' * 40000 + 'b', 'a\n' * 20000, '> a\nb\n' * 6600, 'A: b\n' * 8000, '-----' * 8000):
            own_part(trim_quoted_history(text, 'Re: x', PEOPLE)[0], 'Re: x', PEOPLE)
            own_text(text)
        for text in ('<blockquote type="cite">a' * 2000, '<div>' * 8000, '<div id="divRplyFwdMsg">a</div>' * 1200):
            mail_html(text, 'Re: x', PEOPLE)
        self.assertLess(time.process_time() - begun, 20)


class Stored(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = Store(Path(temp.name) / 'events.sqlite')

    def put(self, body, labels=('INBOX',)):
        event = message_event(ACCOUNT, raw(part('text/plain', 'x'), labels=labels))
        self.store.commit_page('work', {}, [{**event, 'body': body}])
        with self.store.connect() as db:
            return [tuple(x) for x in db.execute('SELECT id,content_hash,body FROM events')]

    def test_mail_read_again_stays_as_stored(self):
        whole = f'Sure.\n\n{HEADERS["German"]}{ASKED}\n' + 'What we said before that. ' * 200
        quoted = '\n'.join('> ' + x for x in whole.split('\n')[2:])
        for before in (whole, f'Sure.\n\n{HEADERS["German"]}{ASKED}'):  # unsplit by the code of before, and a short one
            for after in (trim_quoted_history(before, 'Re: Contract', PEOPLE)[0], trim_quoted_history(before[:7] + before[7:].replace(whole[7:], quoted), 'Re: Contract')[0]):
                with self.subTest(before=len(before), after=after[:40]):
                    self.setUp()
                    first = self.put(before)
                    self.assertEqual(self.put(after), first)

    def test_a_mail_whose_text_changed_is_a_change(self):
        long = 'Sure.\n\n[Quoted earlier messages: first 3,000 of 4,000 characters kept.]\n' + 'word ' * 600
        for before, after in (('Sure', 'Sure. And Tom too.'), ('Sure.', ''), (long, long.replace('Sure', 'No')), (long, long.replace('4,000', '9,000')),
                              ('Sure.\n\n> Old', 'Sure.\n\n> Old\n\nAnd Tom.')):
            with self.subTest(before=before[:40], after=after[:40]):
                self.setUp()
                self.put(before)
                self.assertEqual(self.put(after)[0][2], after)

    def test_a_draft_and_a_moved_mail_are_taken_again(self):
        self.put('One', ('DRAFT',))
        self.assertEqual(self.put('Two', ('DRAFT',))[0][2], 'Two')
        self.assertEqual(self.put('Three', ('SENT',))[0][2], 'Three')

    def test_a_reply_collected(self):
        event = message_event(ACCOUNT, raw(part('text/plain', f'Sure.\n\n{HEADERS["German"]}{ASKED}')))
        self.assertEqual(QUOTED_MARK.split(event['body'])[0].strip(), 'Sure.')
        self.assertIn(ASKED, event['body'])


if __name__ == '__main__':
    unittest.main()
