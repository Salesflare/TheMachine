"""The text of a file added to a new to-do (machine/file_text.py): a PDF's text in page order (plain and compressed content,
fonts with a ToUnicode map, objects packed in object streams), plain text files, and nothing (no error) for a scanned
page, an encrypted or broken file. Bounded for files from anywhere. All files here are made up."""
import base64
import hashlib
import importlib.util
import random
import time
import unittest
import zlib
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('file_text_under_test', Path(__file__).parent.parent / 'machine/file_text.py')
file_text = importlib.util.module_from_spec(spec)
spec.loader.exec_module(file_text)


def stream(body, dictionary=b'', compress=False):
    data = zlib.compress(body) if compress else body
    return b'<<' + dictionary + (b'/Filter/FlateDecode' if compress else b'') + b'/Length %d>>stream\n' % len(data) + data + b'\nendstream'


def pdf(objects, root=1, trailer=b''):
    """A PDF of numbered objects (1, 2, ...), with a trailer naming the catalog. No xref: readers (and this one) cope."""
    out = b'%PDF-1.7\n'
    for n, body in enumerate(objects, 1):
        out += b'%d 0 obj\n' % n + body + b'\nendobj\n'
    return out + b'trailer\n<</Root %d 0 R' % root + trailer + b'>>\n%%EOF\n'


def two_pages(compress=False):
    return pdf([
        b'<</Type/Catalog/Pages 2 0 R>>',
        b'<</Type/Pages/Kids[3 0 R 4 0 R]/Count 2>>',
        b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 7 0 R>>>>/Contents 5 0 R>>',
        b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 7 0 R>>>>/Contents 6 0 R>>',
        stream(b'BT /F1 18 Tf 72 720 Td (Invoice 4471) Tj 0 -24 Td (Zanzibarquill Supplies \\(made up\\)) Tj '
               b'T* [(Total due: EUR 2)-20(55.00)] TJ ET', compress=compress),
        stream(b'BT /F1 11 Tf 72 720 Td (Please pay by 20 November 2026.) Tj ET', compress=compress),
        b'<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>',
    ])


# A font whose codes are glyph numbers (as Chrome and Word write them): only its ToUnicode map says what they are
CMAP = (b'/CIDInit /ProcSet findresource begin 12 dict begin begincmap\n1 begincodespacerange <0000> <FFFF> endcodespacerange\n'
        b'2 beginbfchar\n<0003> <0020>\n<0010> <00E9>\nendbfchar\n'
        b'2 beginbfrange\n<0020> <0039> <0041>\n<0040> <0042> [<0066006C> <0031> <0032>]\nendbfrange\nendcmap end end')


def glyphs(text):
    """Codes for CMAP: A-Z are 0x20.., space 0x03, é 0x10, 'fl' 0x40, 1 and 2 are 0x41 and 0x42."""
    codes = {' ': 3, 'é': 0x10, '1': 0x41, '2': 0x42}
    out, i = b'', 0
    while i < len(text):
        if text.startswith('fl', i):
            out += (0x40).to_bytes(2, 'big')
            i += 2
            continue
        c = text[i]
        out += (codes[c] if c in codes else 0x20 + ord(c) - ord('A')).to_bytes(2, 'big')
        i += 1
    return b'<' + out.hex().upper().encode() + b'>'


def cid_pdf(packed):
    font = b'<</Type/Font/Subtype/Type0/BaseFont/ABCDEF+Made/Encoding/Identity-H/ToUnicode 5 0 R>>'
    page = b'<</Type/Page/Parent 2 0 R/Resources<</Font<</G7 4 0 R>>>>/Contents 6 0 R>>'
    content = stream(b'BT /G7 12 Tf 1 0 0 1 72 700 Tm ' + glyphs('CAFé RENT') + b' Tj 1 0 0 1 72 680 Tm [' + glyphs('flAT ') + b' -300 '
                     + glyphs('12') + b'] TJ ET', compress=True)
    if not packed:
        return pdf([b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R]/Count 1>>', page, font, stream(CMAP, compress=True), content])
    # PDF 1.5: the catalog, pages and font packed in one compressed object stream (object 7)
    inner = [(1, b'<</Type/Catalog/Pages 2 0 R>>'), (2, b'<</Type/Pages/Kids[3 0 R]/Count 1>>'), (3, page), (4, font)]
    body, head, at = b'', b'', 0
    for n, obj in inner:
        head += b'%d %d ' % (n, at)
        body += obj + b' '
        at += len(obj) + 1
    packed_stream = stream(head + body, b'/Type/ObjStm/N 4/First %d' % len(head), compress=True)
    return pdf([b'null', b'null', b'null', b'null', stream(CMAP, compress=True), content, packed_stream])


SLOW = b'%PDF-1.4\n1 0 obj ' + b'/Font<<' * 100_000 + b' endobj'  # minutes of work for the reader


class PdfText(unittest.TestCase):
    def test_a_pdfs_text_in_page_order(self):
        for compress in (False, True):
            self.assertEqual(file_text.excerpt(two_pages(compress), 'application/pdf'),
                             'Invoice 4471\nZanzibarquill Supplies (made up)\nTotal due: EUR 255.00\n\nPlease pay by 20 November 2026.')

    def test_a_page_spelled_in_letters_reads_as_any_other(self):
        """ReportLab writes every page so (ASCII85 around Flate): its invoices and tickets had no text."""
        text, plain = b'BT /F1 12 Tf 1 0 0 1 72 700 Tm (Total due: EUR 255.00) Tj ET', 'Total due: EUR 255.00'
        flat = zlib.compress(text)
        for filters, raw in ((b'[ /ASCII85Decode /FlateDecode ]', base64.a85encode(flat, wrapcol=76) + b'~>'), (b'[/A85/Fl]', b'<~' + base64.a85encode(flat) + b'~>\n'),
                             (b'/ASCII85Decode', base64.a85encode(text) + b'~>'), (b'[/ASCIIHexDecode/FlateDecode]', flat.hex().encode() + b'>')):
            with self.subTest(filters=filters):
                page = b'<</Length %d/Filter %s>>\nstream\n%s\nendstream' % (len(raw), filters, raw)
                doc = pdf([b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R]/Count 1>>',
                           b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 4 0 R>>>>/Contents 5 0 R>>', b'<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>', page])
                self.assertEqual(file_text.excerpt(doc, 'application/pdf'), plain)
        for raw in (b'~~~~', b'\xff' * 40, b''):  # broken: no text, never an error
            self.assertEqual(file_text._stream(b'<</Filter[/ASCII85Decode/FlateDecode]>>', raw, file_text._Budget()) or b'', b'')
        self.assertIsNone(file_text._stream(b'<</Filter[/ASCII85Decode/DCTDecode]>>', b'abc~>', file_text._Budget()))

    def test_a_page_of_several_content_streams_stays_one_page(self):
        doc = pdf([
            b'<</Type/Catalog/Pages 2 0 R>>',
            b'<</Type/Pages/Kids[3 0 R 4 0 R]/Count 2>>',
            b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 8 0 R>>>>/Contents[5 0 R 6 0 R]>>',
            b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 8 0 R>>>>/Contents 7 0 R>>',
            stream(b'BT /F1 11 Tf 72 720 Td (Page one, top.) Tj ET'),
            stream(b'BT /F1 11 Tf 72 700 Td (Page one, bottom.) Tj ET'),
            stream(b'BT /F1 11 Tf 72 720 Td (Page two.) Tj ET'),
            b'<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>',
        ])
        pages = file_text.pdf_text(doc, sep='\f').split('\f')
        self.assertEqual([' '.join(p.split()) for p in pages if p.strip()], ['Page one, top. Page one, bottom.', 'Page two.'])

    def test_fonts_read_through_their_tounicode_map_also_in_object_streams(self):
        for packed in (False, True):
            self.assertEqual(file_text.excerpt(cid_pdf(packed), 'application/pdf'), 'CAFé RENT\nflAT 12', packed)

    def test_no_text_is_no_error(self):
        scanned = pdf([b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R]/Count 1>>',
                       b'<</Type/Page/Parent 2 0 R/Resources<</XObject<</Im1 5 0 R>>>>/Contents 4 0 R>>',
                       stream(b'q 612 0 0 792 0 0 cm /Im1 Do Q'), stream(b'\xff\xd8\xff' + b'\0' * 64, b'/Type/XObject/Subtype/Image/Filter/DCTDecode')])
        encrypted = two_pages() .replace(b'trailer\n<</Root 1 0 R', b'trailer\n<</Root 1 0 R/Encrypt 9 0 R')
        for data in (scanned, encrypted, b'%PDF-1.4\n' + bytes(range(256)) * 40, b'not a pdf', b'', two_pages()[:300]):
            self.assertIsInstance(file_text.excerpt(data, 'application/pdf'), str)
        self.assertEqual(file_text.excerpt(scanned, 'application/pdf'), '')
        self.assertEqual(file_text.excerpt(encrypted, 'application/pdf'), '')
        self.assertEqual(file_text.excerpt(b'%PDF-1.4\n' + bytes(range(256)) * 40, 'application/pdf'), '')

    def test_a_broken_file_never_raises(self):
        rng, base = random.Random(5), [two_pages(True), cid_pdf(True), cid_pdf(False)]
        for _ in range(200):
            data = bytearray(rng.choice(base))
            for _ in range(rng.randint(1, 20)):
                at = rng.randrange(len(data))
                if rng.random() < .5:
                    data[at] = rng.randrange(256)
                else:
                    del data[at:at + rng.randint(1, 80)]
            self.assertIsInstance(file_text._read(bytes(data), 'application/pdf', 4000), str)

    def test_bounded_for_files_from_anywhere(self):
        # A small file that inflates to a lot of text: cut at the limit, quickly
        bomb = pdf([stream(b'BT (Made up line) Tj ET\n' * 2_000_000, compress=True)] * 4)
        started = time.monotonic()
        text = file_text.excerpt(bomb, 'application/pdf', limit=500)
        self.assertLess(time.monotonic() - started, 5)
        self.assertLessEqual(len(text), 500)
        self.assertTrue(text.endswith('…'))
        # Odd bytes that look almost like object headers don't make the scan slow
        odd = b'%PDF-1.4\n' + (b'1 ' * 400_000) + b'obj'
        started = time.monotonic()
        file_text.excerpt(odd, 'application/pdf')
        self.assertLess(time.monotonic() - started, 5)


    def test_a_pdf_is_read_in_a_process_of_its_own_with_a_time_limit(self):
        self.assertIn('Total due: EUR 255.00', file_text.apart(two_pages(True)))
        self.assertEqual(file_text.apart(b'not a pdf'), '')
        with patch.object(file_text, 'pdf_text', side_effect=AssertionError('read in this process')):
            self.assertIn('Total due: EUR 255.00', file_text.excerpt(two_pages(), 'application/pdf'))
        # Made to keep the reader busy for minutes: it ends at the time limit
        started = time.monotonic()
        self.assertEqual(file_text.excerpt(SLOW, 'application/pdf', seconds=1), '')
        self.assertLess(time.monotonic() - started, 5)


def one_page(font, content, *more, resources=b''):
    """A page with font 4 as /F1 and content 5; more: objects 6, 7, ..."""
    return [b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R]/Count 1>>',
            b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 4 0 R>>' + resources + b'>>/Contents 5 0 R>>', font, content, *more]


WINDOWS = b'<</Type/Font/Subtype/Type1/BaseFont/Helvetica/Encoding/WinAnsiEncoding>>'


def locked(objects, revision, user=b''):
    """The same file encrypted by RC4 or, from revision 4, AES-128: it opens with `user` (made here by the format's own rules)."""
    first, owner, allowed, size = b'made-up-id-12345', b'o' * 32, 2 ** 32 - 44, 5 if revision == 2 else 16
    key = hashlib.md5((user + file_text._PAD)[:32] + owner + allowed.to_bytes(4, 'little') + first).digest()
    for _ in range(50 if revision > 2 else 0):
        key = hashlib.md5(key[:size]).digest()
    key = key[:size]
    said = file_text._PAD if revision == 2 else hashlib.md5(file_text._PAD + first).digest()
    for i in range(1 if revision == 2 else 20):
        said = file_text._rc4(bytes(b ^ i for b in key), said)
    out = []
    for n, body in enumerate(objects, 1):
        if b'stream\n' in body:
            head, raw = body.split(b'stream\n', 1)
            raw = raw[:raw.rindex(b'\nendstream')]
            one = hashlib.md5(key + n.to_bytes(4, 'little')[:3] + b'\0\0' + (b'sAlT' if revision == 4 else b'')).digest()[:size + 5]
            if revision == 4:
                pad = 16 - len(raw) % 16
                raw = b'v' * 16 + file_text._aes(one, b'v' * 16, raw + bytes([pad]) * pad, locks=True)
            else:
                raw = file_text._rc4(one, raw)
            body = file_text.re.sub(rb'/Length \d+', b'/Length %d' % len(raw), head) + b'stream\n' + raw + b'\nendstream'
        out.append(body)
    out.append(b'<</Filter/Standard/V %d/R %d/Length %d/O<%s>/U<%s>/P %d%s>>' % (
        {2: 1, 3: 2, 4: 4}[revision], revision, size * 8, owner.hex().encode(), said.ljust(32, b'\0').hex().encode(), allowed - 2 ** 32,
        b'/CF<</StdCF<</CFM/AESV2/Length 16>>>>/StmF/StdCF' if revision == 4 else b''))
    return pdf(out, trailer=b'/Encrypt %d 0 R/ID[<%s><%s>]' % (len(out), first.hex().encode(), first.hex().encode()))


class CommonTools(unittest.TestCase):
    """What the tools that make most invoices and tickets do (checked 2026-12-31 with files of 25 of them)."""

    def text(self, objects):
        return file_text.excerpt(pdf(objects), 'application/pdf')

    def test_the_euro_and_accents_of_a_standard_font(self):
        content = stream(b'BT /F1 12 Tf 72 700 Td (Total: \\200 1.234,56 Zo\\353 \\226 ok) Tj ET')
        self.assertEqual(self.text(one_page(WINDOWS, content)), 'Total: € 1.234,56 Zoë – ok')
        self.assertEqual(self.text(one_page(WINDOWS.replace(b'WinAnsi', b'MacRoman'), stream(b'BT /F1 12 Tf 72 700 Td (\\333 12,00 caf\\216) Tj ET'))), '€ 12,00 café')

    def test_glyphs_by_name(self):
        font = b'<</Type/Font/Subtype/Type1/BaseFont/Made/Encoding<</Differences[1/f_i/ffl/Euro/eacute/uni20AC/.notdef/seven]>>>>'
        self.assertEqual(self.text(one_page(font, stream(b'BT /F1 12 Tf 72 700 Td (\\001nal o\\002ine \\003\\007 \\004\\005\\006.) Tj ET'))), 'final offline €7 é€.')

    def test_a_moved_letter_is_no_new_word(self):
        """wkhtmltopdf places each letter, Chrome moves on after a kerned pair, Word starts a text anew."""
        font = b'<</Type/Font/Subtype/TrueType/BaseFont/Made/FirstChar 32/Widths[300 ' + b'600 ' * 94 + b']/Encoding/WinAnsiEncoding>>'
        letters = b' '.join(b'%s Td (%c) Tj' % (b'72 700' if i == 0 else b'7.1 0', c) for i, c in enumerate(b'Garden'))
        self.assertEqual(self.text(one_page(font, stream(b'BT /F1 12 Tf ' + letters + b' 11 0 Td (hose) Tj ET'))), 'Garden hose')
        self.assertEqual(self.text(one_page(font, stream(b'BT /F1 12 Tf 1 0 0 1 72 700 Tm (Gar) Tj ET BT 1 0 0 1 93.5 700 Tm (den) Tj ET BT 1 0 0 1 120 700 Tm (hose) Tj ET'))), 'Garden hose')

    def test_glyph_numbers_without_a_map_give_nothing_rather_than_noise(self):
        font = b'<</Type/Font/Subtype/Type0/BaseFont/Made/Encoding/Identity-H>>'
        self.assertEqual(self.text(one_page(font, stream(b'BT /F1 12 Tf 72 700 Td <002C005100590052> Tj ET'))), '')

    def test_a_form_the_page_draws(self):
        """A letterhead or a filled-in template: its text is the page's, with its own fonts, also a form in a form, never one that draws itself."""
        form = lambda content, more=b'': stream(content, b'/Type/XObject/Subtype/Form/Resources<</Font<</F1 4 0 R>>' + more + b'>>')  # noqa: E731
        doc = one_page(WINDOWS, stream(b'BT /F1 12 Tf 72 700 Td (Top) Tj ET /Fm1 Do BT 72 500 Td (Bottom) Tj ET'),
                       form(b'BT /F1 12 Tf 72 600 Td (Invoice 4471) Tj ET /Fm2 Do', b'/XObject<</Fm2 7 0 R>>'),
                       form(b'BT /F1 12 Tf 72 580 Td (Paid) Tj ET /Fm2 Do', b'/XObject<</Fm2 7 0 R>>'), resources=b'/XObject<</Fm1 6 0 R>>')
        self.assertEqual(self.text(doc).split()[:4], ['Top', 'Invoice', '4471', 'Paid'])
        self.assertTrue(self.text(doc).endswith('Bottom'))

    def test_two_pages_with_another_font_of_the_same_name(self):
        other = b'<</Type/Font/Subtype/Type1/BaseFont/Made/Encoding<</Differences[65/x/y/z]>>>>'
        doc = [b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R 4 0 R]/Count 2>>', b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 5 0 R>>>>/Contents 7 0 R>>',
               b'<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 6 0 R>>>>/Contents 7 0 R>>', WINDOWS, other, stream(b'BT /F1 12 Tf 72 700 Td (ABC) Tj ET')]
        self.assertEqual(self.text(doc).split(), ['ABC', 'xyz'])

    def test_a_file_that_opens_without_a_password(self):
        doc = one_page(WINDOWS, stream(b'BT /F1 12 Tf 72 700 Td (Statement 4471) Tj ET', compress=True))
        for revision in (2, 3):
            self.assertEqual(file_text.excerpt(locked(doc, revision), 'application/pdf'), 'Statement 4471', revision)
            self.assertEqual(file_text.excerpt(locked(doc, revision, b'secret'), 'application/pdf'), '', 'it asks for one')

    def test_and_one_with_aes(self):
        try:
            import cryptography  # noqa: F401
        except ImportError:
            self.skipTest('no cryptography here')
        doc = one_page(WINDOWS, stream(b'BT /F1 12 Tf 72 700 Td (Statement 4471) Tj ET', compress=True))
        self.assertEqual(file_text.excerpt(locked(doc, 4), 'application/pdf'), 'Statement 4471')


class PlainText(unittest.TestCase):
    def test_text_files_and_their_limit(self):
        self.assertEqual(file_text.excerpt('Agenda\r\n\r\n\r\n- Venue   quote\x00\n- Café'.encode(), 'text/plain'), 'Agenda\n\n- Venue quote\n- Café')
        self.assertEqual(file_text.excerpt(b'{"order": 4471}', 'application/json'), '{"order": 4471}')
        long = file_text.excerpt(('word ' * 2000).encode(), 'text/markdown', limit=100)
        self.assertLessEqual(len(long), 100)
        self.assertTrue(long.endswith('word…'))

    def test_images_and_office_files_give_no_text_here(self):
        for mime in ('image/png', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'):
            self.assertEqual(file_text.excerpt(b'\x89PNG\r\n\x1a\n', mime), '')


if __name__ == '__main__':
    unittest.main()
