"""A new to-do and an open one of the same person: the same ask, or another one (2026-12)?

Before a review's new to-do is saved, the app asks it "the same matter?" about the open to-dos of the same people
(Store.suggest). Asked that, a review also merged asks that differ (41 of 130 made-up ones), and the older one was
gone. So the small model first gets one short question about each pair (machine/prompts/same_ask.py): only at "same"
is the review asked, and it decides. At "other" the new to-do is made without that question. Without an answer (no
small model the prompt is measured on, none within SECONDS, an unclear one) all goes as without this.

With `same_ask` on, open to-dos of someone with the sender's name count too. One person's mail address and chat are
often not linked yet, so a WhatsApp message about a to-do that came by mail got a second one."""
import json
import threading

import model_service
from machine import feature_flags, folding, people_names
from machine.config import LOG
from machine.prompts.same_ask import same_ask_answer, same_ask_prompt
from machine.store import cards, message_view
from machine.store.review import own_message
from models import small_model

SECONDS = 10  # the save waits for it meanwhile
PAIRS = 4  # open to-dos asked about at most, those of a known person first
EVIDENCE = 5  # messages of an open to-do its people are read from, the newest
CALIBRATED = ('gpt-6-luna',)  # evals/same-ask/run.py


def names(rows):
    """Each sender's name as a set of folded words, without the owner's own messages."""
    found = []
    for r in rows:
        if own_message(r):
            continue
        said = message_view.sender_name(r['kind'], r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}'))
        if said and '@' not in said and (words := frozenset(folding.words(people_names.person_name(said)))):
            found.append(words)
    return found


def one_name(a, b):
    """Two words in common ("Rob Lee", "Rob Lee painter"), or a name of one word that is part of the other's."""
    return len(a & b) >= 2 or min(len(a), len(b)) == 1 and bool(a & b)


def candidates(store, args, by_name=False):
    """(the messages, the open to-dos to ask about) for a new to-do; ([], []) when the review already said which it is,
    or when the save has its own way: the owner's own to-do, the same thread, the same key. by_name: those of someone with
    the sender's name too, not only of people the Graph knows to be the same."""
    if args.get('card_id') or args.get('separate') is True or args.get('awaiting_event_id'):
        return [], []
    ids = json.dumps(list(args['event_ids']))
    with store.connect() as db:
        rows = db.execute('SELECT id,account_id,kind,occurred_at,ingested_at,title,body,metadata FROM events WHERE deleted=0 AND id IN '
                          '(SELECT value FROM json_each(?))', (ids,)).fetchall()
        known = db.execute('SELECT 1 FROM suggestions WHERE dedupe_key=? OR id=(SELECT suggestion_id FROM suggestion_keys WHERE dedupe_key=?)',
                           (args['dedupe_key'],) * 2).fetchone()
        if not rows or known or cards.owner_card_of(db, rows) or cards.same_thread_card(db, rows, title=args['title'], taken=args.get('_taken')):
            return [], []
        wanted = [c['id'] for c in cards.same_matter_cards(db, args['event_ids'])]
        who = names(rows) if by_name else []
        if not wanted and not who:
            return [], []
        listed = {c['id']: c for c in db.execute('SELECT id,title,body,status,event_ids FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) '
                                                 'ORDER BY created_at DESC LIMIT 200', (json.dumps(cards.CARD_OPEN),))}
        evidence = {i: [e for e in json.loads(c['event_ids'] or '[]') if isinstance(e, int)][:EVIDENCE] for i, c in listed.items()}
        if who:
            senders = {r['id']: r for r in db.execute('SELECT id,account_id,kind,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                                                      (json.dumps(sorted({e for es in evidence.values() for e in es})),))}
            wanted += [i for i, es in evidence.items() if i not in wanted
                       and any(one_name(a, b) for a in who for b in names([senders[e] for e in es if e in senders]))]
        taken = args.get('_taken') or {}  # the same answer's to-dos: it just told them apart
        found = [listed[i] for i in wanted if i in listed and i not in taken and store.may_update(db, i, args['event_ids'])]
        return rows, [dict(c) for c in found[:PAIRS]]


def asked(app, prompts):
    """An answer for each prompt, side by side, within SECONDS; '' for none."""
    given, said = app.__dict__.get('same_ask_turn'), [''] * len(prompts)
    model = None if given else small_model(app.config)
    if not given and (not model or model[0].rpartition('/')[2] not in CALIBRATED):
        return said

    def ask(n):
        try:
            said[n] = given(prompts[n]) if given else model_service.run(app.config, prompts[n], model[0], model[1], timeout=SECONDS, purpose='same_ask')
        except Exception as error:  # noqa: BLE001 - no answer: saved as without the check
            LOG.info('same ask check error=%s', type(error).__name__)
    threads = [threading.Thread(target=ask, args=(n,), name='same-ask', daemon=True) for n in range(len(prompts))]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(SECONDS)
    return list(said)


def judged(app, args):
    """The ids of the open to-dos that are another ask, for Store.suggest not to ask about. Raises its question
    (cards.same_matter_question) when one is the same."""
    rows, found = candidates(app.store, args, by_name=feature_flags.on(app.config, 'same_ask'))
    if not found:
        return ()
    messages = [(message_view.sender_name(r['kind'], json.loads(r['metadata'] or '{}')), f"{r['title'] or ''} {r['body'] or ''}") for r in rows]
    answers = [same_ask_answer(a) for a in asked(app, [same_ask_prompt(messages, args, c) for c in found])]
    LOG.info('same ask check asked=%d same=%d other=%d unclear=%d', len(found), answers.count(True), answers.count(False), answers.count(None))
    if same := [c for c, a in zip(found, answers) if a]:
        raise ValueError(cards.same_matter_question(same))
    return tuple(c['id'] for c, a in zip(found, answers) if a is False)
