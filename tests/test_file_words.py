"""Files in the look back (machine/routines/file_words.py, machine/store/came_with.py): every prompt names them, how a file that was read already begins goes
with them where that is allowed, and a file's name or text ties a message to a matter. Made-up data on a sealed database, stand-ins for the models."""
import datetime as dt
import json
import unittest

import test_finding_gate as gate
import test_handled_first as handled
from machine.routines import beside, file_words, finding_gate, look_further, settled
from machine.search import attachment_passages, passages

PDF = 'application/pdf'


class Files(gate.Judged):
    def mail(self, name, day, files, body='Here you go.', who='pat@other.example', inside=None, sent=False):
        row = handled.email(name, f'2026-{day}T08:00:00+00:00', sent=sent, who=who, thread=name, title='FYI', body=body)
        row['metadata']['attachments'] = [{'name': f, 'type': PDF} for f in files]
        self.store.commit_page('work', None, [row], record_sync=False, history=True)
        with self.store.connect() as db:
            e = dict(db.execute('SELECT * FROM events WHERE source_id=?', (name,)).fetchone())
            if inside:
                attachment_passages.ensure(db)
                passages.write(db, e['id'], 'FYI', [{'text': inside, 'file': files[0]}], db.sealer)
        return e

    def tied(self, words, scan=True, area='work', until='9999'):
        with self.store.connect() as db:
            return file_words.tied(db, ['work'], area, '2026-01-01', until, words, beside.shared_in, scan=scan)

    def test_every_prompt_names_them_and_says_what_they_mean(self):
        e = self.mail('f', '09-01', ['Contract Brandt.pdf', 'IMG_2231.jpg'], body='')
        said = finding_gate.all_of(e)
        self.assertIn('[came with: document "Contract Brandt.pdf", ', said)
        self.assertNotIn('IMG_2231', said)
        rows, today = [(e, json.loads(e['metadata']))], dt.date(2026, 10, 19)
        reader = look_further.ask([rows], today, lambda e: False)
        other = look_further.ask([self.chat('image')], today, lambda e: False, beside={1: rows})
        wide = settled.ask([e], rows, dt.datetime(2026, 10, 19), finding_gate.all_of, lambda *_: 'Pat')
        fid = self.finding(e['id'], quote='Contract Brandt.pdf')
        self.says = [{**gate.YES, 'why': 'Pat sent the contract. Nothing was sent since.'}, gate.RIGHT]
        self.assertEqual(finding_gate.passes(self.app, fid)['reason'], None)
        for text in (reader, other, wide, *self.asked[-2:]):
            self.assertIn('"Contract Brandt.pdf"', text)
            self.assertIn(finding_gate.TOLD_FILES, text)
        self.assertIn('[came with: photo] Look at this', ' '.join(other.split()))
        self.assertNotIn(finding_gate.TOLD_FILES, look_further.ask([self.chat('')], today, lambda e: False))  # nobody sent a file

    def chat(self, media):
        return [({'id': 900, 'kind': 'whatsapp.message', 'occurred_at': '2026-09-02T08:00:00+00:00', 'title': '', 'body': 'Look at this', 'metadata': json.dumps({'media_type': media})}, {'media_type': media, 'from': 'Kim'})]

    def test_how_a_file_begins_and_not_where_a_rule_keeps_it_out(self):
        e = self.mail('s', '09-01', ['Scan_0012.pdf'], inside='Proof of address. The town says who lives at Lime Street 8. ' + 'More of it. ' * 30)
        with self.store.connect() as db:
            shown, kept = (file_words.opened(db, [e], refused)[0] for refused in (None, lambda row: 'Lime Street' in row['body']))
            self.assertEqual(db.execute('SELECT metadata FROM events WHERE id=?', (e['id'],)).fetchone()[0], e['metadata'])  # only in memory
        self.assertIn('document (it begins: Proof of address.', finding_gate.all_of(shown))
        self.assertLess(len(finding_gate.all_of(shown)), 260)
        self.assertEqual(finding_gate.all_of(kept), finding_gate.all_of(e))

    def test_a_name_or_a_text_ties_it_in_its_own_area_only(self):
        named = self.mail('n', '09-01', ['Fire_certificate_hall.pdf'])
        read = self.mail('r', '09-02', ['Scan_0012.pdf'], inside='This is the insurance certificate of the hall.')
        self.assertEqual(self.tied(['certificate']), {named['id']: {'certificate'}, read['id']: {'certificate'}})
        self.assertEqual(self.tied(['certificate'], scan=False), {read['id']: {'certificate'}})
        self.assertEqual(self.tied(['hall', '4711', 'nothing']), {})  # short words and numbers alone tie too much together
        self.assertEqual(self.tied(['certificate'], area='personal', scan=True).get(named['id']), {'certificate'})  # its side isn't written yet: its connection decides
        with self.store.connect() as db:
            db.execute("UPDATE events SET side='personal' WHERE id=?", (named['id'],))
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (read['id'],))
        self.assertEqual(self.tied(['certificate']), {})

    def test_the_wide_look_finds_what_only_a_file_s_name_says(self):
        self.older('hall', '2026-08-01T08:00:00+00:00', 'ask', who='office@town.example', title='The hall', body='We still need the Brandschutznachweis.')
        there = self.mail('there', '09-01', ['Brandschutznachweis.pdf'], body='For you.')
        self.build()
        with self.store.connect() as db:
            e = dict(db.execute("SELECT * FROM events WHERE source_id='hall'").fetchone())
            found = settled.find(db, 'work', ['work'], [e], set(), dt.datetime(2026, 10, 19, tzinfo=dt.timezone.utc), finding_gate.all_of)
        self.assertIn(there['id'], [x['id'] for x, _ in found])


if __name__ == '__main__':
    unittest.main()
