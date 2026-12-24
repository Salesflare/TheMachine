"""A review sees what came after a chat message (Store.conversation_later, later_in_conversation), and the shared review
rules for whose work it is and offers nobody asked for (machine/prompts/review.py).

Why (2026-12): on an active Machine a chat to-do often came for a question the owner had already answered in that chat:
a review only saw what came before a chat message, so an answer an earlier review read was invisible. Chats are still
reviewed as fast as before; a to-do the owner answers after it came closes by itself (answered_elsewhere, looks_handled)."""
import datetime as dt
from pathlib import Path
import shutil
import tempfile
import unittest

from seams import flag_off, patch_everywhere  # noqa: E402
import review_day

a = review_day.load()
import machine.prompts.batch_review as batch_prompts  # noqa: E402
import machine.prompts.review as review_prompts  # noqa: E402
from machine.store.review import INTERCOM_ASSIGNED  # noqa: E402

T = dt.datetime(2026, 12, 7, 10, 0, tzinfo=dt.timezone.utc)


def chat(n, text, mine, at, chat_id='111@s.whatsapp.net'):
    return {'account_id': 'wa', 'source_id': f'wa{n}', 'kind': 'whatsapp.message', 'occurred_at': at.isoformat(),
            'title': 'Robin Example', 'body': text, 'deleted': False,
            'metadata': {'chat_id': chat_id, 'chat_name': 'Robin Example', 'from': 'You' if mine else 'Robin Example',
                         'from_me': mine, 'sender_display': 'You' if mine else 'Robin Example'}}


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class LaterInChat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kept = tempfile.TemporaryDirectory(); cls.addClassCleanup(cls.kept.cleanup)
        a.Store(Path(cls.kept.name) / 'events.sqlite')

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        shutil.copytree(self.kept.name, temp.name, dirs_exist_ok=True)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')

    def add(self, at, rows):
        with patch_everywhere(a, 'now', return_value=at.isoformat()):
            self.store.commit_page('wa', {}, rows)

    def claim(self, at):
        with patch_everywhere(a, 'now', return_value=at.isoformat()):
            return self.store.begin_analysis(['wa'], 120)

    def finish(self, claim, at):
        with patch_everywhere(a, 'now', return_value=at.isoformat()):
            self.store.finish_analysis(claim['analysis_id'], 'Reviewed')

    def test_a_new_chat_message_is_reviewed_right_away(self):
        self.add(T, [chat(1, 'Can you send me the address?', False, T)])
        self.assertEqual(self.claim(T + dt.timedelta(minutes=1))['claimed'], 1)

    def test_a_review_sees_the_owners_answer_that_came_after_it(self):
        # the owner's answer was read by an earlier review; the question, older, comes in a later one
        self.add(T, [chat(2, 'Sure, it is Main Street 4', True, T + dt.timedelta(minutes=8))])
        self.finish(self.claim(T + dt.timedelta(hours=1)), T + dt.timedelta(hours=1))
        self.add(T + dt.timedelta(hours=1), [chat(1, 'Can you send me the address?', False, T)])
        claim = self.claim(T + dt.timedelta(hours=2))
        view = claim['events'][0]
        self.assertEqual([line.split(' ', 2)[2] for line in view['later_in_conversation']], ['the owner: Sure, it is Main Street 4'])
        page = self.store.analysis_page(claim['analysis_id'], 0)['events'][0]
        self.assertEqual(page['later_in_conversation'], view['later_in_conversation'])

    def test_only_that_chat(self):
        self.add(T, [chat(6, 'Yes!', True, T + dt.timedelta(minutes=5), '333@s.whatsapp.net')])
        self.finish(self.claim(T + dt.timedelta(hours=1)), T + dt.timedelta(hours=1))
        self.add(T + dt.timedelta(hours=1), [chat(5, 'Are you coming?', False, T)])
        self.assertNotIn('later_in_conversation', self.claim(T + dt.timedelta(hours=2))['events'][0])

    def test_not_what_the_batch_itself_shows(self):
        self.add(T, [chat(5, 'Are you coming?', False, T), chat(7, 'Yes, at eight', True, T + dt.timedelta(minutes=6))])
        views = self.claim(T + dt.timedelta(hours=1))['events']
        self.assertFalse([v for v in views if v.get('later_in_conversation')])


class Prompts(unittest.TestCase):
    def test_both_reviews_read_what_came_after_and_whose_it_is(self):
        batched, agent = batch_prompts.instructions(), review_prompts.instructions()
        self.assertIn(review_prompts.LATER_IN_CHAT, batched)
        self.assertIn(review_prompts.COLD_OFFER, batched)
        for text in (batched, agent):  # the agent turn gets only where to look (its room is smaller)
            self.assertIn('later_in_conversation', text)
            self.assertIn('shared support inbox', text)
        self.assertIn('picks it up', INTERCOM_ASSIGNED['team'])
        # the owner's own says what follows from it, as the others do: as a bare label it was read as "on their list already"
        # and the request got no to-do (evals/support-asks)
        for words in ('asked of the owner', 'a to-do, unless', 'answered or solved since', 'why it needs one'):
            self.assertIn(words, INTERCOM_ASSIGNED['owner'])
        # what still counts, so the rules don't drop real work: an ask still open, a new question, a prospect, a
        # request to the owner in a group whoever else replies
        self.assertIn('still open', review_prompts.LATER_IN_CHAT)
        self.assertIn('new question', review_prompts.LATER_IN_CHAT)
        self.assertIn('buy from the owner', review_prompts.COLD_OFFER)
        self.assertIn('whoever else replies', review_prompts.WHOSE_WORK)


if __name__ == '__main__':
    unittest.main()
