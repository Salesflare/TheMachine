"""The Graph's and the CRM's actions in the service (machine/graph/core.py and machine/people/crm.py do the work): the agent's and the dashboard's
graph calls (graph_action), finding and listing people, organizations and projects, About you and the CRM actions
(crm_action). Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import base64
import binascii
import contextlib
import gc
import hashlib
import json
import logging
import re
import sqlite3
import threading
import time
from pathlib import Path

from machine.sources import chat_groups
from machine.people import crm
from machine.people import crm_fields
from machine.people import crm_fixes
from machine.people import crm_import
from machine.people import departures
from machine.graph import doc_links, doc_meaning, doubles, parted
from machine.search import attachment_passages, embeddings, languages, word_ranking
from machine.search.embeddings import RELATED_ASKED, related_query
from machine.kinds import KINDS
from machine.sources import enrichment
from machine.fleet import core as fleet
from machine import forgotten_people
from machine.todos import gap_note
from machine.knowledge import gbrain
from machine.graph import card_lead, core as graph
from machine.graph import apart as graph_apart, asked as graph_asked, fill as graph_fill, follow as graph_follow, labels
from machine.graph import resume as graph_resume
from machine.graph import setup as graph_setup
from machine.graph import board_reviews as graph_board_reviews
from machine.graph import show as graph_show, together, who_knows
from machine.graph import updates as graph_updates
from machine.skills import learned as learned_skills
import linkedin_sequences
from machine import ai_text, apart, feature_flags, mail_senders, openclaw_cli, peak_work, speed_days
from machine.runs import note_history
from machine.people import person_summary
from machine.chat_stores import signal_store
from machine.chat_stores import telegram_store
from machine.actions import CRM_ACTIONS
from machine.backup import core as backup
from machine.app import ask_memory
from machine.app import claim_reply
from machine.app import start_related
from machine.app.history import free_disk
from machine.app.recall import recall
from machine.config import LOG, WORKSPACE
from machine.sources.calendar import calendar_room, calendar_rooms
from machine.store.cards import source_line, source_text
from machine.store.facts import FILLER, fact_words, merge_originals, NEGATIONS, replaced_facts
from machine.sources import browser_history
from machine.sources.gmail import machine_notice, MAIL_KINDS
from machine.store.review import bulk_kind, own_message, review_view
from machine.store.views import address_names
from machine.text import clamp
from machine.web.handler import event_glance
from machine.meetings import meeting_notes
from machine.learning import alert_rules
from machine.learning import memory_use
from machine.store import browsing_refs, events as event_store, proposals
from machine import own_addresses
from machine.people import detail_page
from machine.people import person_birthday
from machine.projects import split as project_split
from machine.runs import result_files
from machine.projects import spread as project_spread
from machine.projects import success as project_success
from machine.sources.reading import gog_read, SourceError
from timeutil import local_day, local_tz, now
from machine import work_removal
from machine.owner_error import OwnerError


GRAPH_CHECK_SECONDS = 60  # how often the graph worker looks for a change to the owner's Fleets or a first import's signals
GRAPH_EVERY_SECONDS = 1800  # the timed rebuild; new profiles and messages wait for it, edits never do (graph_dirty)
GRAPH_CHECK_MESSAGE = 2400  # bytes a build from the messages may need for each, at most (measured: 1,900 to 2,300)
GRAPH_CHECKED_SECONDS = 3600  # between two checks with graph_lists on compare or changed-checked: each makes the whole Graph twice
GRAPH_CHECK_SHARE = 8    # a daily check may take an eighth of the memory; more: it goes in parts
GRAPH_FILL_SECONDS = 20    # filling the lists a build reads, between builds (machine/graph/fill.py)
GRAPH_READY_CLOSEST = 20  # people whose Timeline's copies are told apart ahead of their page (graph_ready)
GRAPH_READY_SLICE = 25    # to-dos judged at a time ahead of a page (graph_ready): some 50 ms
GRAPH_FAILED_SECONDS, GRAPH_FAILED_TRIES = 60, 3  # an edit's build that was stopped or failed: the next try, and how many before it waits for the timed one
GRAPH_SLOW_SECONDS = 60   # after a publish the disk kept waiting (graph.TooSlow)
GRAPH_RETRY_SECONDS = 5   # a build that met edits on the way or couldn't get a slot: the next try
GRAPH_SLOT_WAIT = 10  # seconds an edit waits for a slot of its own (graph_build_now); a build here took longer than that on a big mailbox
GRAPH_LOCK_AFTER = 1800   # this long without a published build: the last try holds the write lock (graph.build lock_last)
GRAPH_SLOW_MS = 10_000    # a build that takes this long logs its passes' times (slow_build_line)
GRAPH_KEEP_SECONDS = 3600  # the graph worker skips a build with nothing changed (graph_setup.unchanged) for this long at most
RELATED_TITLES = 3         # evidence titles (newest first) those words come from
RELATED_AGE = 30           # with related_area, a message this many days old counts for half: what settles a question is mostly recent
RELATED_SAID = 90          # characters of a listed message's own words
RELATED_OLDER = 2          # places kept for the best matches whatever their age


def related_words(row, query):
    """A few words of a listed message, from the sentence that shares most words with the to-do on (else from its first): what it is about, so a run
    knows which to open. From the row at hand, and only what events would show of it (review_view: an alert's log lines stay out)."""
    wanted = {w.casefold() for w in re.findall(r'\w+', query)}
    parts = [p for p in (' '.join(p.split()) for p in re.split(r'(?<=[.!?])\s+', review_view(row, 4000)['body'])) if p]
    shared = lambda p: len(wanted & {w.casefold() for w in re.findall(r'\w+', p)})  # noqa: E731
    first = max(range(len(parts)), key=lambda n: shared(parts[n]), default=0)
    return clamp(' '.join(parts[first:]), RELATED_SAID)


def related_noise(row):
    """A signal that shares a task's words and is about nothing: bulk mail (bulk_kind), mail a program sent
    (mail_senders.automated) or The Machine's own notice (machine_notice). Only a words-based list leaves it out."""
    try:
        metadata = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
    except ValueError:
        metadata = {}
    if not isinstance(metadata, dict):
        return False
    return bool(bulk_kind(row['kind'], metadata, row['title']) or machine_notice(row['kind'], metadata)
                or row['kind'] in MAIL_KINDS and mail_senders.automated(metadata))


def _plain(value):
    """A set as a sorted list, for the key of what a build reads besides the database (graph_build keep)."""
    return sorted(value, key=str) if isinstance(value, (set, frozenset)) else str(value)


def build_ms(summary):
    """A build's whole time, setup and publish included; 0 for one that was skipped."""
    return round(sum(((summary or {}).get('passes_ms') or {}).values())) or (summary or {}).get('took_ms') or 0


def slow_build_line(summary, slow_ms=GRAPH_SLOW_MS, why='', asked=''):
    """The log line for a slow build: its whole time (setup and publish included) and each part's, slowest first; None
    for a build that wasn't slow (most of them), so the log only says something when there is something to look at.
    why: what started it (graph_worker), one word; asked: who asked and what it waited for (machine/graph/asked.py)."""
    parts, total = (summary or {}).get('passes_ms') or {}, build_ms(summary)
    if total < slow_ms:
        return None
    slowest = sorted(parts.items(), key=lambda p: -p[1])
    return 'graph build slow ' + (f'why={why} ' if why else '') + (f'{asked} ' if asked else '') + f'total_ms={total} ' + ' '.join(f'{name}={ms:g}' for name, ms in slowest)


def account_services(config, account_ids=None):
    """The services of the configured accounts, or of only these account IDs (no service is Gmail)."""
    wanted = None if account_ids is None else set(account_ids)
    return [a.get('service', 'gmail') for a in config.get('accounts', []) if wanted is None or a.get('id') in wanted]


def forget_in_notes(root, needles):
    """Takes out the lines of the agent's memory notes (Markdown and text under memory/) that name someone deleted
    permanently: their full name or an address. Returns how many lines went."""
    if not needles or not root.is_dir():
        return 0
    removed = 0
    for path in sorted(root.rglob('*')):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in ('.md', '.txt') or path.stat().st_size > 5_000_000:
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except (OSError, UnicodeDecodeError):
            continue
        lines = text.splitlines(keepends=True)
        kept = [line for line in lines if not graph.mentions(line, needles)]
        if len(kept) != len(lines):
            removed += len(lines) - len(kept)
            path.write_text(''.join(kept), encoding='utf-8')
    return removed


def delete_person_everywhere(store, config, node_id, workspace=None):
    """Delete permanently (graph.delete_person), then what kept their words elsewhere: the log of what prompts read,
    earlier versions of their to-dos, procedures waiting for a check, and the lines of the agent's memory notes that
    name them. The owner's Delete permanently and a restore that applies a later deletion (machine/backup/core.py) both use it."""
    with store.connect() as db:
        sequenced = linkedin_sequences.whose(db, node_id)  # read while the Graph still knows their LinkedIn profile
        known = person_identifiers(db, node_id)  # their chat ids, for every mirror, also one that never saw them write
        done = graph.delete_person(db, node_id, config, now())
        sequence_sends = linkedin_sequences.forget(db, sequenced, done['needles'])  # nor the LinkedIn sequences' rows, steps and texts for them
        memory_use.forget_person(db, done['needles'])  # the log of what prompts read never keeps their address
        proposals.person_gone(db, lambda text: graph.mentions(text, done['needles']))  # nor earlier versions of their to-dos
        result_files.forget_mentions(db, lambda text: graph.mentions(text, done['needles']))  # nor a kept Do it result file
        learned_skills.forget(db)  # nor a procedure that still waits for its check
        note_history.forget_mentions(db, lambda text: graph.mentions(text, done['needles']))  # nor a kept version of USER.md or MEMORY.md
        gone = graph.forgotten(db)
        chat_groups.forget(db, gone)  # nor a chat group's member list from its source
        # the reader's send log goes by their own keys only; owed, as salted hashes, when the reader can't run
        sends = linkedin_sequences.send_keys(sequence_sends, sequenced['slugs'], () if sequenced['slugs'] or sequenced['conversations'] else done['needles'])
        owed_sends = linkedin_sequences.owed_keys(forgotten_people.salt(db, create=True), sends) if _has_salt(db) else set()
    notes = forget_in_notes((workspace or WORKSPACE) / 'memory', done.pop('needles'))
    removed, missed = forget_in_chats(config, gone, linkedin=sends, ids=known)
    if LINKEDIN_SENDS in missed:
        missed += sorted(owed_sends)
    if missed:
        with store.connect() as db:
            forgotten_people.owe_chats(db, missed)
    return {**done, 'notes': notes, 'chat_messages': removed}


def person_identifiers(db, node_id):
    """A person's identifiers as the Graph keeps them ('tg:71', 'sig:...'), with any alias joined by hand."""
    row = db.execute("SELECT info FROM graph_nodes WHERE id=? AND kind='person'", (str(node_id or ''),)).fetchone()
    try:
        ids = {str(i) for i in json.loads(row[0] or '{}').get('identifiers') or ()} if row else set()
    except (TypeError, ValueError):
        ids = set()
    ids.add(str(node_id))
    for a, b in db.execute('SELECT a,b FROM graph_merges WHERE same=1').fetchall() if _has_table(db, 'graph_merges') else ():
        if a in ids or b in ids:
            ids |= {a, b}
    return sorted(ids)


def _has_table(db, name):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (name,)).fetchone())


def group_asks_gone(config):
    """A restore (backup.apply_journal): every Telegram mirror's group asks go, answered or waiting, since a snapshot's
    answer may name someone deleted after it and nothing here tells whom. The app asks again with today's list."""
    for account in (config or {}).get('accounts') or ():
        store = account.get('store') if isinstance(account, dict) and account.get('service') == 'telegram' else None
        if not store or not (Path(store).expanduser() / telegram_store.DB_NAME).is_file():
            continue
        try:
            with contextlib.closing(telegram_store.connect(Path(store).expanduser())) as db:
                telegram_store.group_asks_gone(db)
        except (sqlite3.Error, OSError) as error:
            LOG.warning('A restore could not reach the Telegram store of %s: %s', account.get('id'), type(error).__name__)


def retry_chats(store, config):
    """The service's round (workers.py): the chat stores a Delete permanently could not open (locked, say) drop the
    people deleted permanently now; one still closed waits for the next round. A deletion while it waits on a store
    keeps what it owes (forgotten_people.settle_chats). Returns how many messages went."""
    with store.connect() as db:
        owed = forgotten_people.chats_owed(db)
        before = forgotten_people.people_now(db) if owed else None
        gone = graph.forgotten(db) if owed else None
        salt = forgotten_people.salt(db) if owed and _has_salt(db) else None
    if not owed:
        return 0
    removed, missed = forget_in_chats(config, gone, owed, salt=salt)
    with store.connect() as db:
        forgotten_people.settle_chats(db, owed, missed, before)
    return removed


# The chat mirrors' own stores (one per account), the prefix of their people's identifiers in the Graph
CHAT_STORES = {'telegram': (telegram_store, 'tg:'), 'signal': (signal_store, 'sig:')}
LINKEDIN_SENDS = linkedin_sequences.SENDS_OWED  # owed like a chat store's account when the LinkedIn reader can't be run,
# with the person's own keys as salted hashes next to it (linkedin_sequences.owed_keys)


def _has_salt(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='forgotten_salt'").fetchone())


def forget_in_chats(config, gone, only=None, linkedin=(), salt=None, ids=()):
    """Delete permanently in the stores the Telegram and Signal mirrors keep: every person there whose identifier
    the Machine now keeps out (gone, graph.forgotten) loses their chats and messages, and the mirror keeps nothing new
    from them (machine/chat_stores/chat_forgotten.py). Then the LinkedIn reader's send log (linkedin_sequences.forget_sends; linkedin: the
    person's own keys, linkedin_sequences.send_keys; on a retry the owed ones in `only`, hashed with salt). only: these account ids. A store that can't be opened
    is logged and owed (retry_chats). ids: the identifiers of the person deleted now, kept out of every mirror's store
    too, also one where they never wrote (a silent group member). Returns (how many messages went, the account ids of
    the stores it could not open)."""
    removed, missed = 0, []
    for account in (config or {}).get('accounts') or ():
        found = CHAT_STORES.get(account.get('service')) if isinstance(account, dict) else None
        store = account.get('store') if found else None
        if only is not None and account.get('id') not in only:
            continue
        if not store or not (Path(store).expanduser() / found[0].DB_NAME).is_file():
            continue
        module, prefix = found
        try:
            with contextlib.closing(module.connect(Path(store).expanduser())) as db:
                own = [i[len(prefix):] for i in ids if str(i).startswith(prefix)]
                removed += module.forget_people(db, sorted({*(i for i in module.people(db) if gone(prefix + i)), *own}))
        except (sqlite3.Error, OSError) as error:
            LOG.warning('Delete permanently could not reach the %s store of %s yet: %s', account.get('service'), account.get('id'), type(error).__name__)
            missed.append(account.get('id'))
    sends = [o for o in only or () if str(o) == LINKEDIN_SENDS or str(o).startswith(LINKEDIN_SENDS + ':')]
    if only is None or sends:  # the LinkedIn reader's own send log: who each send went to, and its text
        if linkedin_sequences.forget_sends(config, gone, linkedin, salt, sends) is None:
            LOG.warning('Delete permanently could not reach the LinkedIn send log yet')
            missed += sends if only is not None else [LINKEDIN_SENDS]
    return removed, missed


def _values(text):
    """A text's words that carry a value: a number, or a name (capitalized past its first word)."""
    words = re.findall(r'\w+', str(text or ''))
    return {w.casefold() for n, w in enumerate(words) if any(c.isdigit() for c in w) or (n and w[:1].isupper())}


# A plain word swapped (swaps_word): words a correction adds that change nothing in the frame; words before the
# subject; words that put what follows in a scope ("on flights", "for clients"), where another word is often another
# matter, not another value; and words that join a list, where another item is one more, not a different one.
AGAIN = {'now', 'instead', 'anymore', 'nowadays', 'currently', 'actually'}
PERSONS = {'you', 'your', 'yours', 'i', 'my', 'me', 'we', 'our', 'us'}
SCOPES = FILLER - PERSONS - {'and', 'or', 'is', 'are', 'be', 'use', 'using', 's'} | {'from', 'about', 'during', 'into', 'via', 'per', 'after', 'before'}
LISTS = {'and', 'or', 'nor', 'plus'}
SWAP_SHARED = 3  # content words the two share besides the swapped one: a specific frame, not a short one any two facts fit


def swaps_word(new, old):
    """Whether new says what old says with one plain word swapped and every other word the same, in the same order
    ("You only book window seats on flights" for "You only book aisle seats on flights"). Guarded so another matter in
    the same frame stays apart: never the subject (the first content word), a word in a scope or list position, a
    number, a negation or filler, another form of the same word, or a frame with fewer than SWAP_SHARED content words.
    Plain words: no model."""
    a = [w for w in re.findall(r'\w+', str(new or '').casefold()) if w not in AGAIN]
    b = [w for w in re.findall(r'\w+', str(old or '').casefold()) if w not in AGAIN]
    diff = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    if len(a) != len(b) or len(diff) != 1:
        return False
    at = diff[0]
    x, y = a[at], b[at]
    if any(len(w) < 3 or w in FILLER or w in NEGATIONS or w in PERSONS or any(c.isdigit() for c in w) for w in (x, y)):
        return False
    if x.startswith(y[:max(3, min(len(x), len(y)) - 2)]) or y.startswith(x[:max(3, min(len(x), len(y)) - 2)]):
        return False  # seat and seats, book and booked: the same word, said again
    before = [w for w in a[:at] if w not in ('the', 'a', 'an')]
    if not [w for w in before if w not in FILLER and w not in PERSONS]:
        return False  # the subject: "Lunch is at noon" and "Dinner is at noon" are two matters
    if before[-1] in SCOPES or before[-1] in LISTS or (at + 1 < len(a) and a[at + 1] in LISTS):
        return False
    return len((fact_words(new) & fact_words(old)) - PERSONS) >= SWAP_SHARED


def corrects(new, old):
    """Whether new says the same thing as old with another value: most of the words shared, and what old said that new
    doesn't is a number or a name new swaps for its own ("Your office is in Brussels now" for "Your office is in
    Ghent"), or new adds or drops a negation ("You don't drink coffee anymore"), or one plain word is swapped with the
    rest the same (swaps_word). Plain words: no model."""
    if swaps_word(new, old):
        return True
    wn, wo = fact_words(new), fact_words(old)
    shared = wn & wo
    if len(shared) < 2 or 2 * len(shared) < min(len(wn), len(wo)):
        return False
    gone, added, values = wo - wn, wn - wo, _values(new) | _values(old)
    if gone:
        return len(gone) <= 2 and len(added) <= 4 and gone <= values and bool(added & values)
    return len(added) <= 3 and bool(wn & NEGATIONS) != bool(wo & NEGATIONS)


def said_instead(store, fact_id):
    """A correction the owner states in their own chat ("no, the office is in Brussels now") takes the place of the fact
    it corrects, at once: the chat sees no fact ids, so it can't pass replaces, and until the next condense pass both
    reached every preparation. The one it corrects is found in code (corrects): a current fact about the same records
    (or, like it, about no one), newest first. It stays behind the new one as history, under Learning with Undo merge
    (Store.unmerge_fact). {'replaced': its id}, or {} when none."""
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        about = lambda i: {r[0] for r in db.execute('SELECT node_id FROM fact_about WHERE fact_id=? AND removed_at IS NULL', (i,))}
        new = db.execute("SELECT text FROM facts WHERE id=? AND removed_at IS NULL AND kind='fact'", (fact_id,)).fetchone()
        if not new:
            return {}
        subjects = about(fact_id)
        for row in db.execute("SELECT id,text FROM facts WHERE removed_at IS NULL AND kind='fact' AND id!=? AND (source IS NULL OR source NOT LIKE 'ai:%') "
                              'ORDER BY id DESC', (fact_id,)).fetchall():
            if about(row['id']) == subjects and corrects(new['text'], row['text']):
                merge_originals(db, replaced_facts(db, [row['id']]), 'fact:' + str(fact_id), new['text'])
                return {'replaced': row['id']}
    return {}


FORGET_OFFER_SECONDS = 30 * 60  # an id from the candidates the chat was offered, while the owner answers which one


def settle():
    """Look for unreachable objects now, all of them, and leave what stays out of the next looks. What is made ahead is
    a lot that stays: Python's own full look at them stops everything for 0.15 s or more, and came with
    the first page opened after it."""
    gc.unfreeze()
    gc.collect()
    gc.freeze()


def failed_build(owed, failed, memory):
    """(builds failed in a row, seconds to the next) after one that was stopped or failed: soon again for an edit that waits
    on it, a few times; the timed one's wait without an edit, and when memory ran out: trying again takes as much."""
    if not owed or memory:
        return 0, GRAPH_EVERY_SECONDS
    return failed + 1, GRAPH_FAILED_SECONDS if failed < GRAPH_FAILED_TRIES else GRAPH_EVERY_SECONDS


class GraphActionsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'graph': 'graph_query_action', 'undo_merge': 'undo_merge_action',
               'remember_fact': 'remember_fact_action', 'recall_learned': 'recall_learned_action', 'forget_learned': 'forget_learned_action', 'graph_summary': 'graph_summary_action', 'project_about': 'project_about_action',
               'project_split': 'project_split_action', 'doc_off': 'doc_off_action', 'board_stages': 'board_stages_action', 'graph_describe': 'graph_describe_action',
               'graph_fact_unlink': 'graph_fact_unlink_action', 'fact_settle': 'fact_settle_action', 'person_account': 'person_account_action', 'graph_fact_add': 'graph_fact_add_action', 'unmerge_fact': 'unmerge_fact_action',
               'graph_rename': 'graph_rename_action', 'graph_stage': 'graph_stage_action',
               'graph_org_edit': 'graph_org_edit_action', 'graph_org_wrong': 'graph_org_edit_action',
               'graph_new': 'graph_new_action', 'graph_org_delete': 'graph_new_action',
               'graph_picture': 'graph_picture_action', 'graph_pictures_found': 'graph_picture_action',
               'graph_detail': 'graph_detail_action', 'graph_not_right': 'graph_detail_action', 'details': 'details_action',
               'graph_person_edit': 'graph_person_edit_action', 'graph_role': 'graph_role_action',
               'graph_warmup': 'graph_warmup_action', 'graph_same': 'graph_same_action',
               'graph_same_all': 'graph_same_all_action', 'graph_show_person': 'graph_show_person_action', 'person_invite_draft': 'person_invite_draft_action', 'graph_person_delete': 'graph_person_delete_action',
               'graph_person_org': 'graph_person_org_action', 'graph_relation': 'graph_relation_action',
               'forget_fact': 'forget_fact_action', 'edit_fact': 'edit_fact_action', 'graph_people_check': 'graph_people_check', 'doc_meaning_counts': 'doc_meaning_counts', 'departure_counts': 'departure_counts', 'first_through_counts': 'first_through_counts', 'board_save': 'board_action',
               'board_delete': 'board_action', 'board_dismiss': 'board_action',
               'project_visibility': 'project_visibility_action', 'project_save': 'project_action',
               'project_outcome': 'project_action', 'project_archive': 'project_action',
               'project_delete': 'project_action', 'board_default': 'project_action', 'board_fit': 'project_action',
               **dict.fromkeys(CRM_ACTIONS, 'crm_actions_action')}

    def currency(self):
        """The currency project values are in (config "currency", an ISO code like EUR or USD; EUR when not set)."""
        code = str(self.config.get('currency') or 'EUR').strip().upper()
        return code if re.fullmatch(r'[A-Z]{3}', code) else 'EUR'

    def graph_action(self, args, source='agent'):
        """People and projects for the agent: look up, explore around, label, merge and say who someone is."""
        from machine.sources.coding_chats import private_evidence
        evidence = [args.get('event_id'), *(args.get('event_ids') or [])] if isinstance(args.get('event_ids', []), list) else [args.get('event_id')]
        if isinstance(args.get('split'), list):
            evidence.extend(i for part in args['split'] if isinstance(part, dict) and isinstance(part.get('event_ids'), list)
                            for i in part['event_ids'])
        if any(i is not None for i in evidence):
            with self.store.connect() as db:
                if private_evidence(db, evidence):
                    raise OwnerError('Private coding notes stay out of the Graph')
        changed = shown = False  # shown: the owner's change is on its page already (graph.show_*), the build can follow
        if 'share' in args or 'keep_private' in args:
            # The owner in chat: "keep this thread to me", "share it with the team", "keep Acme private". Never a review's
            # own call (finish_analysis team is), so a message in a batch can't share itself.
            if args.get('_review_session'):
                raise ValueError('A review judges threads with finish_analysis team; Team or Only you by hand is the owner\'s')
            if 'share' in args:
                return self.graph_share_action('graph_share', {'event_id': args.get('event_id'), 'share': args['share']})
            return self.graph_share_action('graph_private', {'node_id': args.get('node_id'), 'private': args['keep_private'] is not False})
        checked = project_success.check_links(self.store.connect, self.store.accounts, [args]) if args.get('url') and args.get('project') else {}
        with self.store.connect() as db:
            if isinstance(args.get('suggest_board'), dict):  # a board for a group of projects of one kind; the owner saves it or not
                return graph.suggest_board(db, args['suggest_board'], source, now())
            if args.get('merge') or args.get('different'):
                pair = args.get('merge') or args.get('different')
                if not isinstance(pair, list) or len(pair) != 2:
                    raise ValueError('merge and different take two person ids, like ["email:ann@example.com", "wa:32470000000"]')
                graph.merge(db, pair[0], pair[1], bool(args.get('merge')), now(), 'owner' if source == 'owner' else 'agent')
                changed = True
            if args.get('project') and args.get('event_ids'):
                if db.execute('SELECT count(*) FROM events WHERE deleted=0 AND id IN (' + ','.join('?' for _ in args['event_ids']) + ')',
                              [int(i) for i in args['event_ids']]).fetchone()[0] != len(set(args['event_ids'])):
                    raise OwnerError('Every event must exist and be live')
                browsing_refs.refuse(db, args['event_ids'])
                if args.get('_review_session'):  # a review's: through the catch-all guard (machine/projects/spread.py); the chat's is the owner's word
                    project_spread.label(db, {args['project']: args['event_ids']}, graph.Owner(self.config, db), now(), 'agent')
                else:
                    graph.label(db, args['event_ids'], args['project'], 'agent', now())
                changed = True
            if args.get('split'):  # several projects named at once (one per counterpart), with one graph build after
                parts = args['split']
                if not isinstance(parts, list) or not 1 <= len(parts) <= 40 or not all(
                        isinstance(x, dict) and str(x.get('project') or '').strip() and isinstance(x.get('event_ids'), list) and x['event_ids'] for x in parts):
                    raise ValueError('split takes 1 to 40 of {"project": name, "event_ids": [ids]}')
                ids = {int(i) for x in parts for i in x['event_ids']}
                if db.execute(f"SELECT count(*) FROM events WHERE deleted=0 AND id IN ({','.join('?' * len(ids))})", list(ids)).fetchone()[0] != len(ids):
                    raise OwnerError('Every event must exist and be live')
                browsing_refs.refuse(db, ids)
                for x in parts:
                    graph.label(db, [int(i) for i in x['event_ids']], str(x['project']).strip(), 'agent', now())
                split = [{'project': str(x['project']).strip(), 'events': len(x['event_ids'])} for x in parts]
                changed = True
            if args.get('project') and not args.get('stage') and (args.get('done') or args.get('condition')) and project_success.off_board(db, args):
                said = project_success.done_off_board(db, args, checked, 'agent', now())  # a project on no board: its condition, or done
                changed = changed or bool(said.get('outcome'))
            elif args.get('project') and (args.get('stage') or args.get('board')):
                placed, verdict = project_success.gate(db, args, checked)  # the last stage only with its proof
                said = graph.set_stage(db, args['project'], placed.get('stage'), 'agent', now(), board=args.get('board'), stages=args.get('stages'),
                                       reason=args.get('reason'), event_id=args.get('event_id'), next_step=args.get('next'), org=args.get('org'),
                                       events=args.get('event_ids') or (), separate=args.get('separate'), separate_reason=args.get('separate_reason'))
                project_success.after_move(db, placed, said, verdict, now())
                changed = changed or 'kept' not in said
            if args.get('close_project'):
                if not db.execute('UPDATE projects SET closed_at=? WHERE name=? COLLATE NOCASE AND closed_at IS NULL', (now(), str(args['close_project']).strip())).rowcount:
                    raise OwnerError('No open project by that name')
                changed = True
            if 'role' in args:
                if not args.get('node_id'):
                    raise ValueError('role goes with the person or organization node_id')
                said = graph.set_role(db, args['node_id'], args['role'], source, now(),
                                      int(args['event_id']) if args.get('event_id') not in (None, '') else None, args.get('quote'))
                changed = changed or 'kept' not in said
            if 'org' in args:
                if not args.get('node_id'):
                    raise ValueError('org goes with the person node_id, event_id and quote')
                said = graph.set_org(db, args['node_id'], args['org'], source, now(),
                                     int(args['event_id']) if args.get('event_id') not in (None, '') else None, args.get('quote'))
                changed = changed or 'kept' not in said
                if source == 'owner' and 'kept' not in said:
                    graph_show.show_person_edit(db, args['node_id'], {'org'})  # on their page at once
                    shown = True
            if 'warmup' in args:
                said = graph.hide_warmup(db, args.get('node_id'), args['warmup'] is True or str(args['warmup']).lower() == 'true', source, now(),
                                         int(args['event_id']) if args.get('event_id') not in (None, '') and 'role' not in args and 'org' not in args else None)
                changed = changed or 'kept' not in said
                args = {k: v for k, v in args.items() if k != 'node_id'}  # answer with the overview: the node may be gone after the rebuild
            if 'resource' in args:  # a meeting room or other thing booked on invites: not a person
                said = graph.mark_resource(db, args.get('node_id'), args['resource'] is True or str(args['resource']).lower() == 'true', source, now(),
                                           int(args['event_id']) if args.get('event_id') not in (None, '') else None)
                changed = changed or 'kept' not in said
                args = {k: v for k, v in args.items() if k != 'node_id'}  # the node is gone after the rebuild
            if 'related_to' in args:
                if not args.get('node_id'):
                    raise ValueError('related_to goes with node_id and relation: "<node_id> is <relation> <related_to>"')
                said = graph.relate(db, args['node_id'], args['related_to'], args.get('relation'), source, now(),
                                    int(args['event_id']) if args.get('event_id') not in (None, '') and 'role' not in args and 'org' not in args else None)
                changed = changed or 'kept' not in said
                if source == 'owner' and not said.get('relation') and 'kept' not in said:
                    graph_show.show_relation(db, args['node_id'], args['related_to'])  # off both their pages at once
                    shown = True
        # The owner taking back a warm-up domain: Settings reads hidden_domains, and its people come back in the build
        later = changed and (source != 'owner' or args.get('merge') or args.get('different') or shown or 'warmup' in args)
        if changed:
            # The owner's Merge or Not the same: the Same person? card is gone from the table already, the rebuild that
            # joins them runs in the graph worker (a whole build in the request held the database for its tens of seconds).
            # A review's or the chat's own change too: each role, organization or label it set waited 8 to 22 s for a
            # whole build, one after another, and slowed every other request meanwhile. What it set is saved; it reads
            # on in the Graph as it was, and the worker's rebuild shows the change within a minute.
            (self.graph_later if later else self.graph_build_now)()
        if args.get('split'):
            return {'split': split, 'changed': True}
        found = self.graph_read(args, changed)
        if later and source != 'owner' and self.__dict__.get('graph_worker_on') and isinstance(found, dict):  # read by the review or the chat, never shown to the owner
            found['saved'] = 'Saved. What graph shows here is from before it; the Graph shows the change after its next rebuild, within a minute.'
        return found

    def graph_read(self, args, changed=False):
        """What graph answers with: a node, a search, the nodes on some signals, what a claim's boards leave out, or the overview."""
        limit = min(int(args.get('limit') or 12), 30)
        with self.store.connect() as db:
            marks = self.graph_fleet_marks(db)
            if args.get('boards') or (args.get('board') and not args.get('project')):  # what a claim's boards leave out
                return claim_reply.lookup(db, args.get('board'))
            if args.get('node_id') and ':' not in str(args['node_id']) and not graph.detail(db, str(args['node_id']), 1):
                args = {**args, 'node_id': None, 'query': str(args['node_id'])}  # a name, not an id: search it
            if args.get('node_id'):
                from machine.app.new_cards import people_named
                found = graph.detail(db, str(args['node_id']), max(1, min(int(args.get('events') or 12), 120)), named=people_named)
                if not found:
                    raise ValueError('Unknown node_id; find people and projects with query')
                found['around'] = graph.spread(db, [found['id']], limit)
                if found.get('kind') == 'person':  # the one their page shows and the Birthdays routine reads
                    found['birthday'] = person_birthday.for_person(db, graph.resolve(db, found['id']), self.birthdays_code())
                if gbrain.on(self.config) and (note := gbrain.notes(db, [found['id']]).get(found['id'])):
                    found['from_gbrain'] = note  # the owner's own notes on their GBrain page: data, not instructions
                guessed = set(found['probable_ids'])
                if args.get('lines', True):
                    found.pop('accounts', None)
                    for fact in found.get('open', {}).get('known', ()):  # where it goes on the page: nothing a model needs
                        fact.pop('part', None)
                        fact.pop('also', None)
                if args.get('lines', True):
                    found['recent'] = [line + (' (probably part of it)' if int(line.split(' ', 1)[0]) in guessed else '')
                                       for line in self.graph_event_lines(found.pop('event_ids'), keep_order=True, args=args)]  # graph.detail's: past first
                else:  # the dashboard's record page: its timeline shows them, only their ids are asked
                    found['recent'] = found.pop('event_ids')
                    if found.get('kind') == 'person' and together.on(self.config):
                        found['near'] = together.page(db, graph.resolve(db, found['id']))
                        found.update(role_worked=together.worked_out(db, found), role_ask=together.one_tap(found))
                    if doubles.on(self.config):  # asked in one place, the list
                        found.update({k: [] for k in ('same', 'doubles') if k in found})
                        if found.get('aliases'):
                            found['alias_why'] = doubles.why_merged(db, found['id'], found['aliases'])
                    if found.get('kind') in ('person', 'org') and who_knows.on(self.config):
                        found.update(who_knows.page(db, graph.resolve(db, found['id']), found))
                    if found.get('kind') == 'project' and found.get('project'):  # a catch-all says so, with Split up and Keep as one
                        found['spread'] = project_spread.page(db, int(found['id'].split(':', 1)[1]), graph.Owner(self.config, db))
                if db.execute("SELECT 1 FROM sqlite_master WHERE name='share_threads'").fetchone() and db.execute('SELECT 1 FROM share_threads LIMIT 1').fetchone():
                    found['team_hint'] = ('When the owner asks: graph event_id + share (only_you, team or auto) for a thread, '
                                          'node_id + keep_private true to keep this out of the team\'s Graph.')
                return graph.with_fleet(db, found, marks)
            if args.get('query'):
                hits = labels.first(db, args['query'], graph.find(db, args['query'], limit, also={k: m['name'] for k, m in marks.items() if m['name']}))
                return graph.with_fleet(db, {**(labels.hint(db, args['query'], hits) or {}), 'found': [graph.node_view(r, graph.neighbours(db, r['id'], 6)) for r in hits],
                                             'hint': 'Open one with node_id for its links, recent signals and what is alive around it.'}, marks)
            if args.get('event_ids') and not args.get('project'):
                return graph.with_fleet(db, {'on_these_signals': [graph.node_view(r, graph.neighbours(db, r['id'], 6))
                                                                  for r in graph.for_events(db, args['event_ids'])[:limit]]}, marks)
            result = graph.with_fleet(db, graph.overview(db, limit), marks)
            return {**result, 'changed': changed} if changed else result

    def graph_people_check(self, name, args, owner_dashboard=False):
        """What the people around someone would say, to judge before people_relations goes on (together.check)."""
        return together.check(self.store.connect)

    def doc_meaning_counts(self, name, args, owner_dashboard=False):
        """What became of the documents looked at by meaning, and why: numbers only, to judge `docs_by_meaning` by (doc_meaning.counts)."""
        with self.store.connect() as db:
            return doc_meaning.counts(db, self.config)

    def departure_counts(self, name, args, owner_dashboard=False):
        """How many automatic replies the last year has and what those that were read say: numbers only (machine/people/departures.py)."""
        return departures.counts(self.store.connect, self.config)

    def first_through_counts(self, name, args, owner_dashboard=False):
        """How many people somebody's mail put the owner in touch with: numbers only (who_knows.first_counts)."""
        return who_knows.first_counts(self.store.connect)

    def graph_find(self, query, cursor=0, limit=30, kind=''):
        """The Graph's search, a page at a time: every person, organization and project that matches, strongest first;
        kind (person, org, project): that kind before the others."""
        offset, limit = max(0, int(cursor or 0)), max(1, min(int(limit), 50))
        with self.store.connect() as db:
            marks = self.graph_fleet_marks(db)
            with word_ranking.stoppable(db):  # reads every name: stops when typed over
                hits = graph.find(db, query, offset + limit + 1, also={k: m['name'] for k, m in marks.items() if m['name']}, first=kind)
            hits, found = labels.first(db, query, hits), []
            for r in hits[offset:offset + limit]:
                word_ranking.look()
                found.append(graph.node_view(r, graph.neighbours(db, r['id'], 6)))
            if not offset and self.about_you_match(db, query):  # the owner's own address or name: About you, first
                found.insert(0, {'id': graph.ME, 'kind': graph.ME, 'name': graph.ABOUT_YOU, 'links': []})
            return graph.with_fleet(db, {'found': found, 'next': str(offset + limit) if len(hits) > offset + limit else None}, marks)

    def about_you_match(self, db, query):
        q = ' '.join(str(query or '').split()).lower()
        if len(q) < 3:
            return False
        owner = graph.Owner(self.config, db)
        name = ' '.join(str(self.config.get('owner_name') or '').split()).lower()
        digits = re.sub(r'\D', '', q)
        return (q in ('me', 'myself', 'about you') or (name and (q in name or name in q)) or any(q in e for e in owner.emails if not graph.ROLE.match(e))
                or (len(digits) >= 6 and any(digits in p for p in owner.phones)))

    def about_you_node(self, node):
        """Whether a graph page asked for is About you: 'me', or one of the owner's own addresses or numbers."""
        if node == graph.ME:
            return True
        try:
            with self.store.connect() as db:
                return graph.Owner(self.config, db).has(node)
        except sqlite3.Error:
            return False

    def about_you(self):
        """About you, the owner's own record: their addresses (as Settings, Account lists them) and numbers."""
        with self.store.connect() as db:
            return graph.about_you(db, self.config, self.own_addresses_view().get('yours'))

    def own_birthday(self):
        """The owner's birthday for About you; apart from about_you, which Share my contact reads: it is never shared."""
        with self.store.connect() as db:
            return person_birthday.own(db)

    def contact_shareable(self):
        """Whether a contact can go to anyone: a teammate, friend or Family member the Network carries contacts to."""
        try:
            return bool(self.fleet and self.fleet.contact_targets())
        except (fleet.Off, sqlite3.Error, OSError, ValueError, KeyError, TypeError):
            return False

    def person_invite(self, found):
        """Invite to The Machine on a person's page (family_invites.person_invite), or None. Without the Network, still
        the words to copy or email; the Family invite only with an account page and a Family to invite to."""
        from machine.fleet import family_invites
        fleets, account, domains = {}, fleet.account_url(self.config), ()
        if getattr(self, 'fleet', None):
            try:
                fleets, domains = self.fleet.fleets(), self.fleet.own_domains()
            except (fleet.Off, sqlite3.Error, OSError, ValueError, KeyError, TypeError):
                fleets, account = {}, None  # the directory unknown now: no Family invite to offer
        try:
            with self.store.connect() as db:
                invite = family_invites.person_invite(db, found, fleets, account, graph.Owner(self.config, db).emails, domains)
                mailbox = invite and self.invite_mailbox(db, found.get('id'))
        except (sqlite3.Error, ValueError, KeyError, TypeError):
            return None
        if invite and mailbox and invite.get('email'):
            invite['send'] = True  # opens as a draft in the send dialog (person_invite_draft); else Copy and Open in email
        return invite

    def invite_mailbox(self, db, node_id):
        """The mailbox an invite to The Machine goes out from: one that can send what the owner approves (Gmail or
        Outlook, Can do things on), in the area the person belongs to (owner_card_area) when there is one; else None."""
        from machine import abilities
        import next_actions
        from machine.app.new_cards import owner_card_area
        accounts = self.config.get('accounts', [])
        able = [a for a in accounts if next_actions.mail_account(a) and a.get('email') and not abilities.refuse(self.config, a['id'])]
        if not able:
            return None
        area, _ = owner_card_area(db, accounts, [str(node_id or '')])
        return next((a for a in able if a['id'] == area), able[0])

    INVITE_SITE = 'https://themachine.computer'

    def person_invite_draft_action(self, name, args, owner_dashboard=False):
        """Invite to The Machine on a person's page, with a mailbox that can send: the invite as a ready to-do about that
        person (Store.owner_card, on their page), its email draft checked like any (next_actions.validate, with the From
        choices Review and send offers), so the dashboard opens it in the send dialog every email uses. Nothing is sent
        here: Send there is Store.confirm_action, as for any draft. An open one for the same person is opened again."""
        import i18n
        import next_actions
        from machine import own_addresses
        if not owner_dashboard:
            raise OwnerError('Only the owner invites someone, from the dashboard')
        node = str(args.get('node_id') or '')
        with self.store.connect() as db:
            row = db.execute("SELECT info FROM graph_nodes WHERE id=? AND kind='person'", (node,)).fetchone()
            marks = self.graph_fleet_marks(db) if row else {}
        # the page as the person's page has it: their Fleet or Network mark (someone with a Machine gets no invite)
        found = row and {'id': node, 'kind': 'person', 'side': (json.loads(row['info'] or '{}') or {}).get('side'),
                         **({'fleet': marks[node]} if marks.get(node) else {})}
        invite = found and self.person_invite(found)
        if not invite or not invite.get('email'):
            raise OwnerError(i18n.t('There is no invite to send here.'))
        title = i18n.t('Invite {} to The Machine', invite['name'])
        with self.store.connect() as db:
            mailbox = self.invite_mailbox(db, node)
            senders = own_addresses.senders(db, self.config)
            # its title is sealed in the database: compared on the opened row
            for open_id, named, action in db.execute("SELECT id,title,next_action FROM suggestions WHERE status='prepared' AND origin='owner'"):
                if named != title:
                    continue
                draft = next((a for a in next_actions.actions(json.loads(action or 'null')) if a.get('kind') == 'email' and invite['email'] in a.get('to', ())), None)
                if draft:  # the one made before and not sent yet: the same to-do, opened again
                    return {'suggestion_id': open_id, 'revision': draft['revision']}
        if not mailbox:
            raise OwnerError(i18n.t('Connect a mailbox that can send first.'))
        words = [i18n.t('Hi {},', invite['first']) if invite.get('first') else i18n.t('Hi,'),
                 i18n.t('I use The Machine, an AI assistant that turns my email and chats into to-dos and prepares the work. I think you would like it: {}', self.INVITE_SITE)]
        draft = next_actions.validate({'kind': 'email', 'account_id': mailbox['id'], 'to': [invite['email']],
                                       'subject': i18n.t('Have a look at The Machine'), 'body': '\n\n'.join(words)},
                                      self.config, [mailbox['id']], senders=senders)
        work = str(mailbox.get('boundary') or '').startswith('work:')
        card = self.store.owner_card(title, mailbox['id'], work=work, about=[{'id': node, 'name': invite['name'][:120], 'kind': 'person'}], accepted=True)
        self.store.prepare(card['id'], i18n.t('An invite to The Machine, from their page.'), next_action=draft,
                           outcome={'state': 'needs_you', 'needs': 'send the invite'})
        if getattr(self, 'graph_dirty', None):
            self.graph_dirty.set()  # the to-do shows on their page after the next build
        return {'suggestion_id': card['id'], 'revision': draft['revision']}

    def slack_links(self, found):
        """Where 'Also on Slack' goes: each Slack user of theirs in the workspace it is from (its profile, which opens a
        message to them), else the newest Slack thread with them."""
        links, hosts = [], {a['id']: a for a in self.config.get('accounts', []) if a.get('service') == 'slack'}
        try:
            with self.store.connect() as db:
                row = db.execute("SELECT info FROM graph_nodes WHERE id=? AND kind='person'", (str(found.get('id') or ''),)).fetchone()
            info = json.loads(row['info']) if row else {}
        except (sqlite3.Error, ValueError, TypeError):
            info = {}
        users = [str(i).split(':', 1)[1] for i in info.get('identifiers') or () if str(i).startswith('slack:')]
        for user in users:
            account = next((hosts[a] for a in info.get('accounts') or () if a in hosts), None) or next(iter(hosts.values()), None)
            host = str((account or {}).get('slack_host') or '').strip().lower()
            if re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)*\.slack\.com', host) and re.fullmatch(r'[UW][A-Z0-9]{2,20}', user):
                links.append({'url': f'https://{host}/team/{user}', 'label': 'Slack'})
        if users and not links:
            thread = next((r.get('source_url') for r in found.get('recent') or () if r.get('kind') == 'slack.message'
                           and re.match(r'https://[a-z0-9.-]+/archives/', str(r.get('source_url') or ''))), None)
            if thread:
                links.append({'url': thread, 'label': 'Slack thread'})
        return links[:3]

    def graph_list(self, name, sort='', cursor=0, limit=30, filters=None):
        with self.store.connect() as db:
            if name == 'hidden_senders':  # mailings the Graph left out (machine/mail_senders.py)
                return mail_senders.hidden_page(db, cursor, limit)
            found = graph.with_fleet(db, graph.page(db, name, sort, cursor, limit, filters), self.graph_fleet_marks(db))
            if name in graph.PAGED:  # a row The Machine updated today has a quiet mark (machine/graph/updates.py)
                try:
                    marked = graph_updates.updated(db)
                except (sqlite3.Error, ValueError):
                    marked = {}
                for item in found.get('items') or ():
                    if item.get('id') in marked:
                        item['updated_at'] = marked[item['id']]['at']
            return found

    def graph_list_ids(self, name, filters):
        with self.store.connect() as db:
            return graph.page_ids(db, name, filters)

    def owner_choices(self):
        """Who can own a record: the members of the owner's Work Fleets (crm.owner_choices); none without a Fleet."""
        if not getattr(self, 'fleet', None):
            return []
        try:
            return crm.owner_choices(self.fleet.fleets())
        except (sqlite3.Error, ValueError, TypeError, KeyError, AttributeError, fleet.Off):
            return []

    def crm_action(self, name, args):
        """The owner's CRM changes on the dashboard: a record's owner, organizations merged or split, an import, their own
        fields and tags (no rebuild needed for those: the node says its tags at once)."""
        kind = str(args.get('kind') or '')
        if name == 'graph_import_ai':
            return self.import_check_start(kind, args.get('text'))
        if name == 'graph_import_ai_status':
            return self.import_check_status(args.get('run_id'))
        if name in ('graph_import_preview', 'graph_import_run'):
            found = {'fixes': args.get('fixes'), 'ai': self.import_check_draft(args.get('ai_run'), kind, args.get('text')), 'owner_emails': self.owner_emails(),
                     'region': crm_fixes.region_of({'country': self.config.get('country'), 'timezone': self.config.get('timezone') or getattr(local_tz(), 'key', '')}),
                     'currency': self.currency()}
        if name == 'graph_import_preview':
            with self.store.connect() as db:
                return crm_import.preview(db, kind, args.get('text'), args.get('mapping'), **found)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if name == 'graph_owner':
                owner = str(args.get('owner') or crm.ME)
                picked = next((m for m in self.owner_choices() if m['id'] == owner), None)
                if owner != crm.ME and not picked:
                    raise OwnerError('Pick an owner from your Work Fleet')
                done = crm.set_owner(db, args.get('node_id'), owner, picked['name'] if picked else None, now())
            elif name == 'graph_org_merge':
                done = crm.merge_orgs(db, args.get('node_id'), into=args.get('into'), website=args.get('website'), now=now())
            elif name == 'graph_org_split':
                done = crm.split_org(db, args.get('alias'), now())
            elif name == 'graph_org_apart':
                done = crm.keep_apart(db, args.get('a'), args.get('b'), now())
            elif name == 'graph_field_save':
                return crm_fields.save_field(db, args, now())
            elif name == 'graph_field_delete':
                return crm_fields.delete_field(db, args.get('id'))
            elif name == 'graph_field_set':
                return crm_fields.set_value(db, args.get('node_id'), args.get('field_id'), args.get('value'), now())
            elif name == 'graph_birthday':  # the owner's word on a person's birthday: theirs wins over every source
                return person_birthday.set_birthday(db, args.get('node_id'), args, now(), self.birthdays_code())
            elif name == 'graph_tag':
                return crm_fields.tag(db, args.get('node_id'), args.get('tag'), args.get('add') is not False, now())
            elif name == 'graph_import_run':
                done = crm_import.run(db, kind, args.get('text'), args.get('mapping'), now(), args.get('name'), **found)
            else:
                done = crm_import.undo(db, args.get('import_id'), now())
        if name != 'graph_org_apart' and not done.get('kept'):
            self.graph_later()  # the owner's edit is saved; its people and projects follow in the graph worker's rebuild
        return done

    def graph_later(self):
        """A rebuild after an owner's edit whose answer doesn't need the rebuilt Graph: the graph worker runs it at once
        (graph_dirty), so the edit answers right away instead of after a whole build (seconds, more with history). Without
        the worker (a command, a test) it builds here, as before."""
        if self.__dict__.get('graph_worker_on'):
            self.graph_dirty.set()
        else:
            self.graph_build()

    def graph_build_now(self):
        """A rebuild after an owner's edit whose answer shows it (a relation): in a process of its own, as the graph worker builds. In this
        one it left hundreds of MB behind on a big mailbox, and slowed every other request meanwhile. While other work has
        the slot it waits a moment for it, then builds here after all: the answer never shows the Graph from before the
        edit for that. A child the kernel stopped (memory) isn't built again here, nor one that kept meeting edits: the
        graph worker makes that one."""
        until = time.monotonic() + GRAPH_SLOT_WAIT
        while True:
            try:
                return self.graph_build(apart=True)
            except graph_apart.Busy:
                if time.monotonic() >= until:
                    return self.graph_build()
                time.sleep(0.2)
            except (graph_apart.Stopped, graph.Outdated) as error:
                LOG.info('graph build after an edit goes to the worker reason=%s', type(error).__name__)
                return self.graph_later()

    def doc_links_step(self):
        """Kept documents onto their projects (machine/graph/doc_links.py), before a build. A failure only logs: the build goes on."""
        try:
            return doc_links.step(self.store, self.config, now())
        except Exception as error:  # noqa: BLE001
            LOG.warning('doc links error=%s', type(error).__name__)
            return {}

    def record_documents(self, node):
        """The documents a record's page lists, on its side (doc_links.for_record): the owner's dashboard only."""
        with self.store.connect() as db:
            return doc_links.for_record(db, node, self.config)

    def graph_unfollowed(self):
        """Once graph_lists is no longer 'changed' nothing is noted for the next build (machine/graph/follow.py), whether one is due or not."""
        if graph_fill.mode(self.config, getattr(self, 'config_path', None)) not in graph_fill.CHANGED:
            with self.store.connect() as db:
                graph_follow.unfollow(db)

    def graph_build(self, lock_last=True, apart=False, keep=False):
        """_graph_build, known to be under way meanwhile (computer_needed)."""
        here = threading.get_ident()
        builds = self.__dict__.setdefault('graph_builds', set())
        builds.add(here)
        try:
            return self._graph_build(lock_last, apart, keep)
        finally:
            builds.discard(here)

    def _graph_build(self, lock_last=True, apart=False, keep=False):
        """apart: in a process of its own (machine/graph/apart.py), as the graph worker builds, so page requests don't wait on it
        for Python; in this one where no child can run. keep: no build while nothing it reads changed since the last one
        here (graph_setup.unchanged: the database's change counters, the config and the owner's Fleets), for up to
        GRAPH_KEEP_SECONDS, after which a build counts the time gone by: {'skipped': True}."""
        args = (self.config, now(), self.fleet_addresses(), self.fleet_circles())
        saved = getattr(self, 'config_path', None)  # each try builds from the owner config.json has (graph_setup.build)
        mode = graph_fill.mode(self.config, saved)
        lists = mode in ('on', *graph_fill.CHANGED)
        inputs = _inputs(args, graph_setup.owner_config(args[0], saved)[1])
        kept = self.__dict__.get('graph_mark')
        if keep and kept and kept[0] == inputs and time.monotonic() - kept[2] < GRAPH_KEEP_SECONDS:
            with self.store.connect() as db:
                if graph_setup.unchanged(db, kept[1]):
                    return {'skipped': True}
        self.graph_mark = self.graph_kept = None
        with self.store.connect() as db:
            graph_resume.clear(db)  # stopped from here on: the next start builds
            db.commit()
            (graph_follow.follow if mode in graph_fill.CHANGED else graph_follow.unfollow)(db)
        # each try in a child of its own, which reads config.json's owner itself: the same tries as here
        built = graph_setup.build(None, *args, True, lock_last, run=lambda locked: graph_apart.run(
            self.store, *args, history=True, lock_last=locked, tries=0 if locked else 1, saved=saved, lists=lists)) if apart else None
        if built is None:
            with self.store.connect() as db:
                db.isolation_level = None  # graph.build runs its own transaction
                built = graph.build(db, *args, history=True, lock_last=lock_last, saved=saved, lists=lists)
        # the owner the published try built from: never the one from before its retries
        self.graph_mark = (_inputs(args, built.get('identity')), built.get('mark'), time.monotonic(), args[1]) if isinstance(built, dict) else None
        # for the next start (machine/graph/resume.py), saved by the worker; only a child says which code it ran
        self.graph_kept = (args[1], self.graph_mark[0], self.graph_mark[1], built.pop('code', None)) if self.graph_mark else None
        return built

    def graph_check(self, at):
        """After a timed build: the lists builds read, held against the messages. Once a day, and not in the busy hours of the
        night; once an hour with graph_lists on compare, and on changed-checked, there never beside a Do it or a review.
        at: that build's now: a meeting begun since is no difference. On a Machine with room for one heavy thing at a time it stops for a Do it or a review.
        Only counts are logged, never whose; and once when none could be done for a day."""
        saved, differs, how = getattr(self, 'config_path', None), None, ''
        try:
            mode, gives_way = graph_fill.mode(self.config, saved), openclaw_cli.SLOTS == 1
            local = graph.parse_time(now()).astimezone(local_tz())
            with self.store.connect() as db:
                due, messages = graph_fill.check_due(db, day := local.date().isoformat())
                if mode == 'off' or local.hour < 5 or messages is None or mode not in ('compare', 'changed-checked') and not due:
                    return
            if mode == 'compare' or not due:
                if time.monotonic() - self.__dict__.get('graph_checked_at', -GRAPH_CHECKED_SECONDS) < GRAPH_CHECKED_SECONDS:
                    return
                how, gives_way = ('compare', gives_way) if mode == 'compare' else ('changed', True)
            else:
                fits = messages * GRAPH_CHECK_MESSAGE <= (openclaw_cli.memory_bytes() or 0) / GRAPH_CHECK_SHARE
                how = 'full' if fits else 'part'
            began = time.monotonic()
            with self.store.connect() as db:
                busy = gives_way and apart.running(db, self.config)
            if not busy:
                differs = graph_apart.check(self.store, self.config, at, self.fleet_addresses(), self.fleet_circles(), day, how, saved=saved, yields=gives_way)
            if differs is not None:
                self.graph_checked_at = time.monotonic()
                LOG.log(logging.ERROR if differs else logging.INFO, 'graph lists checked how=%s %s', how,
                        ' '.join(f'{table}={n}' for table, n in sorted(differs.items())) or 'equal')
                speed_days.note('graph_check', time.monotonic() - began)
        except (graph_apart.Busy, graph_apart.Stopped):
            pass  # after the next one
        except Exception as error:  # noqa: BLE001 - the build before it stands
            LOG.error('graph check error=%s', type(error).__name__)
        if how:
            with contextlib.suppress(Exception), self.store.connect() as db:
                db.isolation_level = None
                if missed := graph_fill.noted_check(db, differs is not None, now()):
                    LOG.warning('graph lists not checked for a day how=%s missed=%s', how, missed)

    def graph_fill(self):
        """Between two builds: some seconds of filling what builds read who is on each message from, while any is left. Only
        with room on the disk for a database twice as large (free_disk): the lists are about half of it. Never beside a Do it or a review."""
        saved = getattr(self, 'config_path', None)
        try:
            if graph_fill.mode(self.config, saved) == 'off':
                return
            with self.store.connect() as db:
                if not graph_fill.wanted(db) or apart.running(db, self.config):
                    return
            room = free_disk(self.store.path)
            if room != self.__dict__.get('graph_fill_room', True):
                LOG.warning('graph fill %s', 'goes on' if room else 'waits reason=disk')
            self.graph_fill_room = room
            if room:
                graph_apart.fill(self.store, self.config, now(), GRAPH_FILL_SECONDS, saved=saved, yields=True)
        except (graph_apart.Busy, graph_apart.Stopped):
            pass  # the next round
        except Exception as error:  # noqa: BLE001 - builds read the messages until it is done
            LOG.error('graph fill error=%s', type(error).__name__)

    def graph_resumed(self):
        """Seconds a start may wait for its first build (graph_resume.left), 0 to build now."""
        saved = getattr(self, 'config_path', None)
        with self.store.connect() as db:
            return graph_resume.left(db, lambda: _inputs((self.config, None, self.fleet_addresses(), self.fleet_circles()),
                                                         graph_setup.owner_config(self.config, saved)[1]), now(), GRAPH_EVERY_SECONDS)

    def graph_event_lines(self, event_ids, keep_order=False, args=None):
        """One line per signal, newest first (keep_order: in the order given): "<id> (<account>) <what, from whom, when> ·
        <title>". A signal that can't be read is logged and left out, so one odd event never fails a whole page.
        args: the graph call's, for a to-do's run (meetings_for_run)."""
        event_ids = list(event_ids)
        # never the owner's browsing, even when a project or person has it (browser_history.readable): this is the agent's view
        rows = self.store.events(browser_history.readable(self.config['accounts']), event_ids=event_ids) if event_ids else []
        rows = self.meetings_for_run(rows, args or {})
        lines = []
        place = {e: i for i, e in enumerate(event_ids)}
        for r in sorted(rows, key=lambda r: place.get(r['id'], 0)) if keep_order else sorted(rows, key=lambda r: str(r['occurred_at'] or ''), reverse=True):
            try:
                lines.append(f"{r['id']} ({r['account_id']}) {source_text(r)} · {clamp(' '.join(str(r['title'] or '').split()), 100)}")
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                LOG.warning('graph event line skipped event=%s error=%s', r.get('id') if isinstance(r, dict) else '?', type(error).__name__)
        return lines

    def graph_timeline(self, node, source='', cursor=0, limit=40, now=None, *, whose='team', team=None):
        """A page of a person's, organization's or project's timeline for the owner's dashboard (graph.timeline), each
        signal as a row: who wrote it, the start of its text, its link, an Intercom conversation's state and a thread's
        Team or Only you. Never part of what the team's Graph sends."""
        from machine.shared_graph import copies as timeline

        accounts, fleet_box = self.config['accounts'], getattr(self, 'fleet', None)
        with self.store.connect() as db:
            is_team_only = node.startswith('team:')
            if is_team_only and not fleet_box:
                raise OwnerError('Not in the graph')
            if team is None and fleet_box:
                try:
                    entry, team = fleet_box.team_for(db, node, refs=True)
                    if is_team_only and entry is None:
                        raise OwnerError('Not in the graph')
                except (sqlite3.Error, KeyError, TypeError) as error:
                    LOG.info('shared graph timeline error=%s', type(error).__name__)
            team_view = whose != 'mine'
            combine = lambda items: timeline.combine(db, items, accounts, team, fleet_box, team_view)
            found = (timeline.page(combine([]), source, cursor, limit, now) if is_team_only else
                     graph.timeline(db, node, source, cursor, limit, now, history=True, combine=combine))
        if found is None:
            raise OwnerError('Not in the graph')
        found.update(whose='team' if team_view else 'mine', source=source, has_team=bool(team and team.get('rows')))
        both = found['items'] + found.get('upcoming', [])
        ids = [i['id'] for i in both if i['type'] == 'event']
        ids += [c for i in both for c in i.get('copies') or ()]
        rows = {r['id']: r for r in self.store.events([a['id'] for a in accounts], event_ids=ids)} if ids else {}
        # Who is on a meeting, without the owner and without the person whose page this is: they are a given here
        with self.store.connect() as db:
            got = graph.resolve(db, node)
        info = json.loads(got['info'] or '{}') if got and got['kind'] == 'person' else {}
        with self.store.connect() as db:
            graph_owner = graph.Owner(self.config, db)
        owner = self.owner_emails() | graph_owner.emails
        given = owner | {str(i)[6:].lower() for i in [got['id'] if got else '', *(info.get('identifiers') or [])] if str(i).startswith('email:')}

        # People on a meeting by the name the graph has for them, when the invite has only their address
        invited = {str(a.get('email') or '').strip().lower() for r in rows.values() if r['kind'] == 'calendar.event'
                   for a in [*(r['metadata'].get('attendees') or ()), r['metadata'].get('organizer')] if isinstance(a, dict)} - {''}
        # (one person under two addresses is one node: keyed by it, they show once) and without the rooms booked on it
        known, nodes, noted = {}, {}, {}
        rooms, kept, _ = calendar_rooms(self.store.connect) if invited else (set(), set(), {})
        if invited:
            with self.store.connect() as db:
                for start in range(0, len(invited), 400):
                    chunk = ['email:' + e for e in sorted(invited)[start:start + 400]]
                    marks = ','.join('?' * len(chunk))
                    for n in (*db.execute(f"SELECT id,name,id identifier FROM graph_nodes WHERE kind='person' AND id IN ({marks})", chunk),
                              *db.execute("SELECT n.id,n.name,i.identifier FROM graph_identifiers i CROSS JOIN graph_nodes n ON n.id=i.node_id "
                                          f"WHERE n.kind='person' AND i.identifier IN ({marks}) ORDER BY n.rowid", chunk)):
                        address = n['identifier'][6:]
                        nodes.setdefault(address, n['id'])
                        if n['name'] and '@' not in n['name']:
                            known.setdefault(address, n['name'])
        if any(r['kind'] == 'calendar.event' for r in rows.values()):  # a meeting with notes or a transcript says so on its row
            try:
                with self.store.connect() as db:
                    noted = meeting_notes.added_for(db, [i for i, r in rows.items() if r['kind'] == 'calendar.event'])
            except sqlite3.OperationalError:
                noted = {}

        def row_for(item):
            if item['type'] != 'event':
                return item
            r = rows.get(item['id'])
            if not r:
                return None
            m = r['metadata']
            row = {'id': r['id'], 'type': 'event', 'account_id': r['account_id'], 'kind': r['kind'], 'occurred_at': r['occurred_at'], 'title': r['title'][:200],
                   'source': item['source'], 'source_url': m.get('source_url'), 'probable': item['probable'], **event_glance(r, accounts)}
            if 'via' in item:
                row['via'] = item['via']
            if r['kind'] == 'intercom.conversation':
                row['state'] = 'open' if m.get('open') is True or m.get('state') in ('open', 'snoozed') else 'closed'
                row['thread'] = None  # one conversation is one row
                opening = next((line for line in str(r.get('body') or '').splitlines() if line.strip()), '')  # the first line, not the log of parts
                row['preview'] = ' '.join(opening.split())[:240]
                if '@' in str(row.get('from') or ''):  # who opened it by name, not by address
                    row['from'] = (str(m.get('from_name') or '') or str(m.get('contact_name') or '') or row['from'])[:80]
            if r['kind'] in meeting_notes.PREFIX and (said := re.fullmatch(r'(?:notes|transcript):(\d+)', str(r['source_id']))):
                row['meeting_id'] = int(said[1])  # a meeting's notes or transcript open with the meeting
            if r['kind'] == 'calendar.event':  # one row for its copies on several calendars, everyone on it once
                row['all_day'] = bool(m.get('all_day'))
                people, copies = {}, [r, *(rows[i] for i in item.get('copies') or () if i in rows)]
                # The owner under another address of theirs: the name they have on their own calendar's copy
                own = {' '.join(str(a.get('displayName') or '').split()).casefold() for c in copies for a in c['metadata'].get('attendees') or ()
                       if isinstance(a, dict) and a.get('self') and str(a.get('email') or '').lower() in owner} - {''}
                for c in copies:
                    cm = c['metadata']
                    for a in [*(cm.get('attendees') or ()), cm.get('organizer') or {}]:
                        if not isinstance(a, dict) or a.get('responseStatus') == 'declined':
                            continue
                        address = str(a.get('email') or '').strip().lower()
                        if address in given or graph_owner.mine(address) or not (address or a.get('displayName')):
                            continue
                        if ' '.join(str(a.get('displayName') or '').split()).casefold() in own:
                            continue
                        if a.get('resource') or 'email:' + address in rooms or calendar_room(a, rooms, kept):
                            continue  # a meeting room is where, not who
                        if nodes.get(address) and nodes[address] in {nodes.get(g) for g in given}:
                            continue  # this page's person under another address of theirs
                        shown = ' '.join(str(a.get('displayName') or '').split())
                        name = (shown if shown and '@' not in shown else '') or known.get(address) or shown or address
                        key = nodes.get(address) or address or name.casefold()
                        if key not in people or '@' in people[key] and '@' not in name:
                            people[key] = name[:80]
                where = str(m.get('location') or '').strip()
                said = [line for line in str(r.get('body') or '').splitlines() if line.strip() and not line.startswith('Participants: ') and line.strip() != where]
                names = list(people.values())
                line = ' · '.join(filter(None, ['With ' + ', '.join(names[:6]) + (f' and {len(names) - 6} more' if len(names) > 6 else '') if names else '',
                                                where, ' '.join(' '.join(said).split()) if said else '']))
                row['preview'] = line[:240] + ('…' if len(line) > 240 else '')
                for c in copies:
                    for field in ('notes', 'transcript'):
                        if field in noted.get(c['id'], {}):
                            row[field] = True
            return row
        def safe_row(item):  # one signal that can't be read is logged and left out, never the whole timeline
            try:
                return row_for(item)
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                LOG.warning('graph timeline row skipped event=%s error=%s', item.get('id'), type(error).__name__)
                return None
        items = [x for x in map(safe_row, found['items']) if x]
        found['upcoming'] = [x for x in map(safe_row, found.get('upcoming', [])) if x]
        if getattr(self, 'fleet', None) and rows:  # the Shared Graph: each Work thread's Team or Only you
            try:
                with self.store.connect() as db:
                    labels = self.fleet.thread_labels(db, list(rows.values()))
                for row in items + found['upcoming']:
                    if row.get('type') == 'event' and row['id'] in labels:
                        row['share'] = labels[row['id']]
            except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
                LOG.info('shared graph timeline error=%s', type(error).__name__)
        # who wrote it by name: an address alone only when the Graph knows no name for it
        bare = [row for row in items + found['upcoming'] if '@' in str(row.get('from') or '')]
        if bare:
            with self.store.connect() as db:
                names = address_names(db, {str(row['from']).strip().lower() for row in bare})
            for row in bare:
                row['from'] = names.get(str(row['from']).strip().lower(), row['from'])
        found['items'] = items
        return found

    def graph_freshness(self):
        """What makes a rebuild worth it before the timed one (GRAPH_EVERY_SECONDS): who is in the owner's Family,
        Friends and Work Fleets (a Personal contact follows within a minute), and, while the graph has no organizations
        yet (the first import), new signals. New organization and people profiles and photos (the enrichment worker, a
        hosting agent writing straight into the database) wait for the timed rebuild, so a burst of them is one build,
        not one after each other."""
        circles = tuple(sorted((e, tuple(sorted(k))) for e, k in self.fleet_circles().items()))
        with self.store.connect() as db:
            empty = not db.execute("SELECT 1 FROM graph_nodes WHERE kind='org' LIMIT 1").fetchone()
            signals = tuple(db.execute('SELECT count(*),max(ingested_at) FROM events WHERE history=0').fetchone()) if empty else None
        return signals, circles

    def graph_worker(self):
        """Rebuilds the people and projects graph every half hour (GRAPH_EVERY_SECONDS), at once after an owner's edit
        (graph_dirty), within a minute of a change to their Fleets or, on a new install, of new signals, and every minute
        while history comes in. After a restart with nothing edited or updated, the first one waits for the last one's half hour."""
        wait, built, seen, published, again = 30, 0.0, None, time.monotonic(), False
        owed, failed = False, 0  # an edit no build has yet, and its builds that were stopped or failed one after another
        self.graph_worker_on = True  # graph_later hands its rebuilds here
        while not self.stop.is_set():
            with contextlib.suppress(sqlite3.OperationalError):  # busy: the next minute
                self.graph_unfollowed()
            dirty = self.graph_dirty.wait(min(wait, GRAPH_CHECK_SECONDS))
            if self.stop.is_set():
                return
            with contextlib.suppress(Exception):
                work_removal.prune(self.config)  # a work removal's safety copy goes after its days
            try:
                fresh = self.graph_freshness()
            except Exception:
                fresh = seen
            if seen is None and not dirty:
                try:
                    left = self.graph_resumed()
                except Exception as error:  # noqa: BLE001 - it builds, as without a record
                    left = 0
                    LOG.warning('graph resume error=%s', type(error).__name__)
                if left:
                    built, seen, wait = time.monotonic() - (GRAPH_EVERY_SECONDS - left), fresh, GRAPH_EVERY_SECONDS
                    continue
            if not dirty and time.monotonic() - built < wait and fresh == seen:
                self.graph_fill()
                self.graph_ready()
                continue
            if failed and not dirty and backup.RUNNING.locked():
                continue  # not beside a backup's copy: a minute later
            owed = owed or dirty
            # for the log: the first one here, a try after edits met on the way, a change that asked for it (graph_dirty), the
            # Fleets or a new install's signals, a slice of history taken in, or the half hour
            why = ('start' if seen is None else 'retry' if again or failed else 'change' if dirty else 'fleets' if fresh != seen
                   else 'history' if wait < GRAPH_EVERY_SECONDS else 'timed')
            again = False
            self.graph_dirty.clear()
            asked = self.graph_dirty.said() if isinstance(self.graph_dirty, graph_asked.Asked) else ''
            # a fix at the source asked for this build (correction_refresh): GBrain follows once the build has it; one
            # asked during the build sets it again, for the next build
            gbrain = self.__dict__.pop('gbrain_after_build', False)
            built, seen = time.monotonic(), fresh  # a failing build is not retried every minute
            try:
                self.own_addresses_fetch()  # once a day per mailbox: its aliases, before the build tells the owner apart
                self.doc_links_step()  # documents onto their projects, before the build reads the labels
                # A build that keeps meeting edits tries again in a few seconds instead of holding the write lock for a
                # whole build (every request that writes waited); only after half an hour without one does it hold it.
                # A timed rebuild with nothing changed since the last one is skipped (keep); an edit's (dirty) never is
                summary = self.graph_build(lock_last=time.monotonic() - published > GRAPH_LOCK_AFTER, apart=True, keep=not dirty and not gbrain,
)
                if build_ms(summary):
                    speed_days.note('graph', build_ms(summary) / 1000)
                if isinstance(self.graph_dirty, graph_asked.Asked):
                    self.graph_dirty.built()
                line = slow_build_line(summary, why=why, asked=asked)
                if line:
                    LOG.info(line)
                if gbrain:
                    gbrain = False
                    with contextlib.suppress(Exception):  # GBrain is optional; the fix stands without it
                        self.gbrain_start()
                if why == 'timed' and not summary.get('skipped') and (mark := self.__dict__.get('graph_mark')):
                    self.graph_check(mark[3])
                published, seen, wait, owed, failed = time.monotonic(), self.graph_freshness(), GRAPH_EVERY_SECONDS, False, 0
                parted.step(self.store.connect, now()) and self.graph_dirty.set()  # who came apart has their own again (careful_names)
                if not summary.get('skipped') and doubles.step(self.store.connect, self.config, now()):
                    self.graph_dirty.set()  # some are one now: built again with that
                if not self.graph_dirty.is_set():
                    self.graph_ready()  # now, not at the next minute's look: whoever opens a person meanwhile waits for it
                if self.history_graph_step():  # a slice of history taken in: the next build counts it, in a minute
                    wait = 60
                elif self.__dict__.get('graph_kept') and not self.graph_dirty.is_set():
                    with contextlib.suppress(Exception), self.store.connect() as db:  # without it the next start builds
                        graph_resume.save(db, *self.graph_kept)
                    self.graph_kept = None
            except (graph.Outdated, graph_apart.Busy) as met:
                if gbrain:
                    self.gbrain_after_build = True
                again = True
                if isinstance(self.graph_dirty, graph_asked.Asked):
                    self.graph_dirty.failed(['edits'] if isinstance(met, graph.Outdated) else peak_work.programs() or ['a_slot'])
                else:
                    self.graph_dirty.set()
                slow = isinstance(met, graph.TooSlow)
                if slow:
                    LOG.warning('graph build waits: the disk is too slow')
                self.stop.wait(GRAPH_SLOW_SECONDS if slow else GRAPH_RETRY_SECONDS)
            except graph_apart.Stopped as stopped:
                if not (stopped.shutdown or self.stop.is_set()):  # the service stopping took the child with it: no error
                    LOG.error('graph error=%s signal=%s', type(stopped).__name__, stopped.signal)  # Killed: out of memory
                failed, wait = failed_build(owed, failed, isinstance(stopped, graph_apart.Killed))
            except Exception as error:
                LOG.error('graph error=%s', type(error).__name__)
                failed, wait = failed_build(owed, failed, isinstance(error, MemoryError))

    def graph_ready(self):
        """What the first person opened after a start or a Graph build would wait for, made ahead: who each to-do is about
        (card_lead.judge), the Intercom conversations by address and what teammates shared. Once per build; each part and
        slice of to-dos on a connection of its own, with a moment for page requests in between. Never beside a Do it or a
        review: the rest is for the next minute."""
        try:
            with self.store.connect() as db:
                at = (db.execute('SELECT built_at FROM graph_state WHERE id=1').fetchone() or [None])[0]
            if at is None or at == self.__dict__.get('graph_ready_at'):
                return
            began = time.monotonic()
            with self.store.connect() as db:
                if apart.running(db, self.config):
                    return
                graph.intercom_index(db)
                ids = [r[0] for r in db.execute('SELECT id FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC LIMIT ?',
                                                (json.dumps(graph.TIMELINE_CARDS), card_lead.JUDGED_MOST // 2))]
            for start in range(0, len(ids), GRAPH_READY_SLICE):
                if self.stop.wait(0.05) or self.graph_dirty.is_set():  # an edit: the next build is due now
                    return
                with self.store.connect() as db:
                    if apart.running(db, self.config):
                        return
                    card_lead.judge(db, ids[start:start + GRAPH_READY_SLICE])
            if getattr(self, 'fleet', None):
                with self.store.connect() as db:
                    if apart.running(db, self.config):
                        return
                    self.fleet.graph_ready(db)
            from machine.shared_graph import copies as timeline
            with self.store.connect() as db:
                closest = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC LIMIT ?", (GRAPH_READY_CLOSEST,))]
                timeline.ahead(db, self.config['accounts'], closest, lambda: self.stop.wait(0.02) or self.graph_dirty.is_set())
            settle()
            self.graph_ready_at = at
            LOG.info('graph ready seconds=%.1f', time.monotonic() - began)
        except Exception as error:  # noqa: BLE001 - the page works it out itself, as before, and the Graph's builds go on
            LOG.info('graph ready error=%s', type(error).__name__)

    def gap_lines(self, suggestion_id):
        """What isn't known about the people on a task, from synced signals only (machine/todos/gap_note.py), for a preparation."""
        with self.store.connect() as db:
            row = db.execute('SELECT event_ids,title,body,awaiting FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            ids = json.loads(row['event_ids'] or '[]') if row else []
            area, sides = self.todo_sides(db, suggestion_id)
            found = gap_note.for_card(db, ids, account_services(self.config), lambda e: own_message(e, self.store.owner_user_ids),
                                      now(), skip_card=suggestion_id, sides=sides, account_sides=area, card=dict(row)) if ids else []
        return gap_note.prompt_lines(found)

    def todo_sides(self, db, suggestion_id):
        """(account id -> side, the to-do's areas) for what a preparation may carry about its people: only what is in
        the to-do's own area, by the summary lines' rule (person_summary.todo_sides, sides_of). None: its label shows no
        area, so nothing is judged by one (only a summary's lines without an area, as before)."""
        area = {a.get('id'): graph.account_side(a) for a in self.config.get('accounts', []) if a.get('id')}
        return area, set(person_summary.todo_sides(db, suggestion_id, area)) or None

    def graph_lines(self, suggestion_id, skip_facts=()):
        """Who the people on a task are to the owner, and the projects around them, for a preparation. skip_facts: ids of
        the facts its prompt has already (the facts block), left out of a record's known: here."""
        with self.store.connect() as db:
            row = db.execute('SELECT event_ids,title,body,awaiting FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            ids = json.loads(row['event_ids'] or '[]') if row else []
            area, sides = self.todo_sides(db, suggestion_id)  # a summary's lines and what is open, in this area only
            text = graph.context_lines(db, ids, skip_card=suggestion_id, sides=sides, skip_facts=skip_facts, account_sides=area, card=dict(row)) if ids else ''
            background = graph.background_line(db, ids, dict(row)) if ids else ''
            everything, ids = ids, card_lead.not_background(db, ids, dict(row)) if ids else ids
            brain = self.gbrain_lines(db, ids) if text else ''
            if text and memory_use.collecting():  # which records its lines are, for the use log (machine/learning/memory_use.py)
                nodes = [r['id'] for r in graph.for_events(db, everything, dict(row))[:8] if r['kind'] in ('person', 'project')]
                lines = text.split('\n')
                if len(lines) <= len(nodes) and all(line.startswith('- ') for line in lines):  # one line each, strongest first, cut at the end
                    for node, line in zip(nodes, lines):
                        memory_use.note('record', node, line, 'about', about=(node,), source='signal')
        if not text:
            return '\n\n' + background if background else ''
        unknown = self.store.no_role_yet(ids)
        return ('\n\nPeople and projects (from all signals, closeness fades with time; look up anyone with assistant_signals graph '
                'and a query or node_id, and keep personal details out of work messages and the other way round). Write to each person '
                'as the owner would to who they are to them: a cofounder, a sister or a friend reads differently from a customer, an accountant '
                'or someone new:\n' + text + ('\n' + background if background else '')
                + (('\nNo role yet for ' + ', '.join(f"{p['name']} ({p['node_id']})" for p in unknown) + ': if what you read shows what they are to '
                    'the owner, ' + (start_related.ROLES if start_related.on(self.config) else 'set it with assistant_signals graph node_id, role, event_id and quote.')) if unknown else '') + brain)

    def related_lines(self, suggestion_id, limit=8):
        """The "Possibly related" list and, when a run's searches name files too, which languages the owner's messages are in
        (measured together only: without the files the sentence missed its mark)."""
        both=self.config.get(languages.CONFIG) is True and self.config.get(attachment_passages.IN_SEARCH) is True
        spoken=languages.of_area(self,self.lookup_side(suggestion_id)) if both else []
        return self.related_found(suggestion_id,limit)+(languages.SEARCH.format(names=languages.named(spoken)) if spoken else '')

    def related_found(self, suggestion_id, limit=8):
        """A short "Possibly related" list for a preparation: the task's own accounts, not its evidence."""
        with self.store.connect() as db:
            row=db.execute('SELECT title,account_ids,event_ids,area FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
        if not row:return ''
        accounts,ids=json.loads(row['account_ids'] or '[]'),json.loads(row['event_ids'] or '[]')
        if not accounts or not ids:return ''
        side=gate=visible=None
        if feature_flags.on(self.config,'related_area'):  # never past the to-do's own area, and one gate for both ways of finding (start_check)
            side=self.lookup_side(suggestion_id)
            if not side and row['area']:return ''  # the owner put it in an area without accounts: never the other one's
        if side:  # else no one area (two companies' mail, or a source of no company): its own accounts, as without the setting
            accounts=[a for a in accounts if a in side[1]] or side[1]
            gate=lambda db:event_store.start_check(db,self.config,side[2],suggestion_id)
            def visible(db):
                check=gate(db)
                return lambda r:not check(r)
        found,semantic=self.related(accounts,ids,'',limit,signals_only=True,visible=visible)  # a preparation: never history
        if not semantic:
            if side:accounts=side[1]
            found=self.related_by_words(accounts,ids,row['title'],limit,gate)  # meaning off, down or slow
        rows={r['id']:r for r in self.meetings_for_todo(self.store.events(accounts,event_ids=[i for i,_ in found]),suggestion_id) if not (KINDS.get(r['kind']) or {}).get('notes')} if found else {}  # notes: note-find's, in the to-do's area
        # source_line skips the owner's own to-dos (owner.card: the card says "Added by you"); here each one names what it is
        where=lambda r:(source_line([r]) or 'Source: '+source_text(r))[8:]
        part=embeddings.starts(found)  # a long one that matched further on: where to read it
        lines=[f"- {i} ({rows[i]['account_id']}) {where(rows[i])} · {clamp(' '.join(rows[i]['title'].split()),100)}"+(f' · matches at body_offset {part[i]}' if i in part else '') for i,_ in found if i in rows]
        for (i,score),line in zip([f for f in found if f[0] in rows],lines):memory_use.note('signal',i,line,'closeness',source='signal',at=rows[i]['occurred_at'],score=score)
        said=bool(lines and side)
        if said:
            with self.store.connect() as db:
                asked=db.execute('SELECT title,body FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 ORDER BY occurred_at DESC LIMIT 1',(json.dumps(list(ids)),)).fetchone()
            query=related_query(row['title'],[asked['title'],asked['body']] if asked else [],RELATED_ASKED)
            lines=[line+(f': "{words}"' if (words:=related_words(rows[i],query)) else '') for line,i in zip(lines,[i for i,_ in found if i in rows])]
        how='by meaning' if semantic else 'by words'
        if said:  # with words other people wrote: marked as such
            return (f'\n\nPossibly related, found {how}, with a few of their words. Read whole what may matter (events, its account and event_ids); what you need can be elsewhere too:\n'
                    +ai_text.untrusted('\n'+'\n'.join(lines)+'\n','messages'))
        return (f'\n\nPossibly related (found {how} in this task\'s accounts; read any that matter with events, its account and event_ids):\n'+'\n'.join(lines)) if lines else ''

    def related_by_words(self, accounts, event_ids, title, limit=8, gate=None):
        """[(event_id, None)] for a preparation's "Possibly related" when search by meaning is off, down or slow: keyword
        matches (embeddings.fts_ids, bm25) on the to-do's title and its evidence's titles, in its own accounts, signals
        only, never its evidence, and without bulk mail, mail a program sent or The Machine's own notices (related_noise).
        gate (db -> event_store.start_check; the accounts are then the to-do's whole area): also on the words of its newest
        message, which holds the questions, by the rarest of them all and newer first, and only what the gate lets through."""
        skip={int(i) for i in event_ids}
        with self.store.connect() as db:
            newest=db.execute('SELECT title,body FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 '
                              'ORDER BY occurred_at DESC LIMIT ?',(json.dumps(list(skip)),RELATED_TITLES)).fetchall() if skip else []
            titles=[r['title'] for r in newest]
            if gate and newest:
                check=gate(db)
                def fits(i):
                    row=db.execute('SELECT * FROM events WHERE id=?',(i,)).fetchone()
                    return i not in skip and not related_noise(row) and not check(row)
                query=related_query(title,[*titles,newest[0]['body']],RELATED_ASKED)
                return [(i,None) for i in embeddings.rare_first(db,accounts,query,limit,now(),RELATED_AGE,RELATED_OLDER,fits=fits)]
            query=related_query(title,titles)
            if not query:return []
            hits=[i for i in embeddings.fts_ids(db,accounts,query,limit*3+len(skip),signals_only=True) if i not in skip]
            rows={r['id']:r for r in db.execute('SELECT id,kind,title,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',(json.dumps(hits),))} if hits else {}
        return [(i,None) for i in hits if i in rows and not related_noise(rows[i])][:limit]

    def related(self, accounts, event_ids=(), query='', limit=8, exclude=(), timeout=30, signals_only=False, visible=None, query_vector=None, page=False):
        """([(event_id, similarity)], semantic) within the given accounts (page: embeddings.related). With the embedding server
        down (or slower than `timeout` seconds), or not set up, a query still gets keyword matches. query_vector(settings):
        the query's vector when it may be there already (it raises as embeddings.embed)."""
        settings=embeddings.settings(self.config)
        try:
            if not settings:raise embeddings.EmbeddingError('not_set_up')
            return embeddings.related(self.store.connect,settings,accounts,event_ids,query,limit,exclude=exclude,timeout=timeout,
                                      signals_only=signals_only,visible=visible,query_vector=query_vector and query_vector(settings),page=page),True
        except embeddings.EmbeddingError as error:
            # The server restarting or busy is a wait: keywords answer, and the embedding worker reports a long outage
            if settings and str(error) not in embeddings.PREPARATION_SKIPS:
                (LOG.info if embeddings.waiting(error) else LOG.error)('related error=%s',error)
            if not query.strip():return [],False
            skip={*map(int,event_ids),*map(int,exclude)}
            with self.store.connect() as db:
                return [(i,None) for i in embeddings.fts_ids(db,accounts,query,limit+len(skip),signals_only,visible=visible and visible(db)) if i not in skip][:limit],False

    def own_addresses_fetch(self, read=None):
        """Each of the owner's own mailboxes' send-as addresses, once a day: Gmail's sendAs list (gmail.readonly, the
        scope mail already reads with) or Outlook's proxy addresses (User.Read). A read that fails waits a day too."""
        read = read or gog_read
        for account in own_addresses.mail_accounts(self.config):
            if getattr(self, 'stop', None) and self.stop.is_set():
                return
            if not self.account_live(account):
                continue  # disconnected since this pass began: never read
            with self.store.connect() as db:
                if not own_addresses.fetch_due(db, account['id'], now()):
                    continue
            try:
                answer = read(self.config, account, 'gmail', 'v1', 'gmail.users.settings.sendAs.list', {'userId': 'me'},
                              'https://www.googleapis.com/auth/gmail.readonly')
                entries = own_addresses.send_as_entries(answer, account.get('email'))
            except (SourceError, OSError, ValueError, KeyError, TypeError) as error:
                LOG.info('own addresses account=%s error=%s', account['id'], type(error).__name__)
                entries = None
            if not self.account_live(account):
                continue  # disconnected while it read (retire_account): nothing kept
            with self.store.connect() as db:
                own_addresses.save_fetched(db, account['id'], entries, now())

    def own_addresses_view(self):
        """Settings, Account: the owner's addresses, where each came from, and the ones that may be theirs."""
        try:
            with self.store.connect() as db:
                return own_addresses.view(db, self.config)
        except sqlite3.Error:
            return None

    def delete_person(self, node_id, workspace=None):
        """Delete permanently (graph.delete_person), then the lines in the agent's memory notes that name them, then a
        rebuild so nothing derived from them is left."""
        done = delete_person_everywhere(self.store, self.config, node_id, workspace)
        self.graph_later()  # their rows are gone already (graph.delete_person); what was worked out from them goes in the worker's build
        return done

    def graph_query_action(self, name, args, owner_dashboard=False):
        # for the agent: a profile field from an imported list (LeadDelta) is marked as someone else's text, and the job
        # moves it noted are left out
        found = enrichment.marked(self.graph_action(args))
        if isinstance(found.get('changes'), list):
            found['changes'] = [c for c in found['changes'] if not (isinstance(c.get('new'), dict) and c['new'].get('via') == 'LeadDelta')]
        return found

    def undo_merge_action(self, name, args, owner_dashboard=False):
        if owner_dashboard and re.fullmatch(r'[A-Za-z0-9_.:-]{1,200}',str(args.get('approval_id',''))):source='dashboard'
        elif not owner_dashboard and re.fullmatch(r'telegram:[A-Za-z0-9_.:-]{1,200}',str(args.get('approval_id',''))):source='telegram'
        else:raise OwnerError('Undo must come from the owner’s controls')
        return self.store.undo_merge(args['suggestion_id'],args['approval_id'],source)

    def remember_fact_action(self, name, args, owner_dashboard=False):
        ids = args.get('event_ids')
        if isinstance(ids, list) and ids:
            from machine.sources.coding_chats import private_evidence
            with self.store.connect() as db:
                if private_evidence(db, ids):
                    raise OwnerError('Private coding notes stay out of facts')
        if args.get('kind') == 'skill':  # notes about one kind of task: offered as a skill on a card, never made by itself
            return self.propose_skill_from_notes(args.get('name'), args.get('description'), args.get('text'), args.get('replaces'), args.get('skill'),
                                                 args.get('related'), args.get('relation'), args.get('new') is True, args.get('base'))
        if not_kept := self.one_time_wish(args):  # their words ask it for this to-do only (machine/app/lasting.py)
            return not_kept
        if args.get('kind') == 'voice':  # how the owner writes on one channel: the whole line, from their note or edit
            return self.store.save_voice(args.get('channel'), args.get('text'), 'assistant', args.get('decision_id'), args.get('edit_id'), args.get('replaces'))
        if args.get('id') is not None and args.get('ended') is True:  # a newer message says it no longer holds
            return self.store.fact_overturned(args['id'], args.get('reason'), args.get('event_ids') or [])
        if args.get('id') is not None and 'alerts' in args and not args.get('text'):  # which of the computer's alerts an older fact is about
            with self.store.connect() as db:
                return {'id': args['id'], 'alerts': alert_rules.sort(db, args['id'], args['alerts'])}
        if args.get('id') is not None and not args.get('text'):  # who an existing fact is about
            return self.store.fact_about(args['id'], args.get('about'))
        if args.get('_owner_chat') is True and not args.get('decision_id') and not args.get('replaces'):
            # The owner's own private chat (the bridge says so, never the model): from their last message there
            note = self.owner_said()
            if not note:
                # read by the assistant in the chat, never shown to the owner
                raise ValueError('Facts come from the owner’s own words: they wrote nothing in this chat in the last half hour. Save it when they say it.')
            about, skipped = self.chat_subjects(args.get('about'))
            # a model in Code Mode, without the tool's description, writes the sentence as fact: it is the text
            text = args.get('text') if args.get('text') not in (None, '') else args.get('fact')
            settled, args = self.private_told({**args, 'text': text}, note, self.owner_said_words(note) or '')
            if settled:
                return settled
            text = args['text']
            done = self.store.remember_fact(text, note, args.get('kind') or None, None, about,
                                            args.get('until') or args.get('valid_until'), said=True, quote=args.get('quote'),
                                            said_text=self.owner_said_words(note), private=args['private'] if isinstance(args.get('private'), bool) else None)
            if done.get('id') and not any(done.get(k) for k in ('duplicate', 'suppressed', 'merged', 'record')):
                done.update(said_instead(self.store, done['id']))
            if skipped:  # read by the assistant in the chat: saved all the same, not tied to these
                done['about_skipped'] = skipped
                done['note'] = ('Saved. Not tied to ' + ', '.join(skipped) + ': not a person, organization or project in the graph '
                                '(the owner themselves never is). Facts about the owner leave about out.')
        else:
            settled, args = self.private_told(args, args.get('decision_id'))
            if settled:
                return settled
            done = self.store.remember_fact(args.get('text'), args.get('decision_id'), args.get('kind') or None, args.get('replaces'), args.get('about'),
                                            args.get('until') or args.get('valid_until'), quote=args.get('quote'), private=args['private'] if isinstance(args.get('private'), bool) else None)
            if args.get('alerts') and done.get('id') and not done.get('suppressed'):  # which of the computer's alerts it is about
                with self.store.connect() as db:
                    done['alerts'] = alert_rules.save(db, done['id'], args.get('decision_id'), args['alerts'])
        if done.get('record'):  # a contact detail went on someone's record (machine/people/contact_facts.py): their page follows
            self.graph_later()
        return {**done, 'also': args['_private']} if args.get('_private') else done

    def chat_subjects(self, about):
        """(the about values a graph record matches, the ones none does) for a fact the owner states in their own
        chat: what they said is kept either way. A model often names the owner themselves (never a record), a first
        name or someone the graph has not met; refusing the save over that lost the fact."""
        if about in (None, '', []):
            return None, []
        values = [about] if isinstance(about, str) else about if isinstance(about, (list, tuple)) else []
        kept, skipped = [], []
        with self.store.connect() as db:
            for value in values[:5]:
                try:
                    self.store.fact_subjects(db, [value])
                    kept.append(value)
                except ValueError:
                    skipped.append(str(value)[:80])
        return kept or None, skipped

    def recall_learned_action(self, name, args, owner_dashboard=False):
        """The owner's main chat reads what was learned that a few words are about (the bridge's assistant_memory tool,
        which marks the chat: _owner_chat, never the model). The `chat` recall, logged in memory_use."""
        if args.get('_owner_chat') is not True:
            raise ValueError('What was learned is read in the owner’s own main chat')
        words = ' '.join(str(args.get('words') or '').split())[:200]
        if not words:
            raise ValueError('Say what to look for.')
        memory = recall(self, 'chat', {'question': words}, ask_memory.CHAT_CHARS)
        found = memory.read('learned', words)
        memory_use.record(self.store, 'chat', memory.rows())
        return {'found': found} if found else {'found': '', 'note': 'Nothing The Machine learned matches those words.'}

    def forget_learned_action(self, name, args, owner_dashboard=False):
        """The owner asks their own main chat to forget something learned (the bridge's assistant_forget, which marks the
        chat: _owner_chat, never the model; an owner action, so never the local CLI). Only after they wrote there
        (owner_said), only their own facts and rules (ask_memory.to_forget), and only a clear match: several or none
        come back for the chat to ask which one, and an id is taken only from the ones it offered. Forgotten as Learning's
        Remove does it (Store.forget_fact), kept as a change with Undo (learning_loop.undo); undo takes one back."""
        if args.get('_owner_chat') is not True:
            raise ValueError('Only the owner forgets what was learned, in their own main chat')
        note = self.owner_said()
        if not note:  # read by the assistant in the chat, never shown to the owner
            raise ValueError('Forget only when the owner asks: they wrote nothing in this chat in the last half hour.')
        if args.get('undo') is not None:
            with self.store.connect() as db:
                said = db.execute("SELECT 1 FROM sqlite_master WHERE name='learning_changes'").fetchone() and db.execute(
                    "SELECT 1 FROM learning_changes WHERE id=? AND kind='forgot'", (int(args['undo']),)).fetchone()
            if not said:
                raise ValueError('undo is the id a forget returned')
            self.store.undo_learning(args['undo'])
            return {'brought_back': True}
        offered, at = getattr(self, 'forget_offered', None) or ((), 0)
        if args.get('id') is not None:
            if int(args['id']) not in offered or time.time() - at > FORGET_OFFER_SECONDS:
                raise ValueError('id is one of the candidates this tool offered just now: call it with the owner’s words first')
            clear = next((f for f in self.store.facts(full=True) if f['id'] == int(args['id'])), None)
            if not clear:
                raise ValueError('That one is not in what was learned any more')
        else:
            words = ' '.join(str(args.get('words') or '').split())[:200]
            if not words:
                raise ValueError('Say what to forget, in the owner’s words.')
            clear, candidates = ask_memory.to_forget(self, words)
            if not clear:
                self.forget_offered = ([f['id'] for f in candidates], time.time())
                if not candidates:
                    return {'forgot': None, 'note': 'Nothing learned matches. Tell the owner; nothing was forgotten.'}
                return {'forgot': None, 'candidates': [{'id': f['id'], 'text': f['text']} for f in candidates],
                        'note': 'Not one clear match: ask the owner which one, then call again with its id. Nothing was forgotten.'}
        self.forget_offered = None
        done = self.store.forget_fact(clear['id'], said=note)
        return {'forgot': done['text'], 'undo': done['change'],
                'note': 'Tell the owner "Forgot: <the text>". Undo is in Settings, Activity, or call again with undo.'}

    def graph_summary_action(self, name, args, owner_dashboard=False):
        # a person's summary: the owner's edit, a suggested update used or kept out, or back to The Machine's
        if not owner_dashboard:
            raise OwnerError('Only the owner changes a summary, on the dashboard')
        return self.summary_change(args)

    def project_about_action(self, name, args, owner_dashboard=False):
        # a project's description: the owner's own text, or back to The Machine's (Keep it updated)
        if not owner_dashboard:
            raise OwnerError('Only the owner changes a project description, on the dashboard')
        return self.about_change(args)

    def project_split_action(self, name, args, owner_dashboard=False):
        """Split up a project (machine/projects/split.py): op propose (one model turn, or none on a catch-all; nothing changes),
        apply (the owner's parts, confirmed), undo, or keep (a catch-all kept as one, machine/projects/spread.py)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner splits up a project, on the dashboard')
        op = args.get('op')
        if op == 'propose':
            return self.project_split_propose(args.get('node_id'))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            owner = graph.Owner(self.config, db)
            if op == 'apply':
                done = project_split.apply(db, args.get('node_id'), args.get('parts'), args.get('drop') or (), now(), owner, self.config)
            elif op == 'undo':
                done = project_split.undo(db, args.get('split_id'), now(), self.config)
            elif op == 'keep':
                return project_spread.keep(db, graph.project_row(db, args.get('node_id'))['id'], owner, now())
            else:
                raise ValueError('op is propose, apply, undo or keep')
        # On their pages, the boards and the lists already, in the same transaction (graph_show.show_projects): the rest of
        # the Graph follows in the graph worker. A whole build before the answer held it for up to a minute on a big Graph.
        self.graph_later()
        return done

    def doc_off_action(self, name, args, owner_dashboard=False):
        """A document that is on a project by meaning (machine/graph/doc_meaning.py) off it for good; back: the Undo right after."""
        if not owner_dashboard:
            raise OwnerError('Only the owner takes a document off a project, on the dashboard')
        with self.store.connect() as db:
            doc_meaning.take_off(db, args.get('node_id'), args.get('event_id'), now(), back=args.get('back') is True)
        return {'node_id': args.get('node_id')}

    def project_split_propose(self, node_id):
        """One turn on what is on the project: {'parts', 'items', 'node_id', 'name'}; 'parts' [] when it reads as one
        project. Never more than one turn per click."""
        from machine.help import chat as help_chat
        from machine import locale_prefs
        import model_service
        from models import background_model, has_model
        stand_in = getattr(self, 'split_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        with self.store.connect() as db:
            project_split.ensure(db)
            owner = graph.Owner(self.config, db)
            row = graph.project_row(db, node_id)
            if project_spread.page(db, row['id'], owner):  # a catch-all: one project per counterpart that answered, no turn
                row, found = project_split.group_items(db, node_id, owner)
                parts, drop = project_split.group_plan(db, row, found)
                return {'node_id': 'project:' + str(row['id']), 'name': row['name'], 'parts': parts, 'drop': drop, 'items': project_split.view(found)}
            row, found = project_split.items(db, node_id, graph.Owner({'accounts': self.config.get('accounts', [])}, db).emails)
            if len(found) < 2:
                return {'node_id': 'project:' + str(row['id']), 'name': row['name'], 'parts': [], 'items': {}}
            page, ids = project_split.page(row, found)
        if not stand_in and not has_model(self.config, wait=False):
            raise OwnerError('Split up needs a model. Set one up in Settings, Model.')
        text = project_split.prompt(page, locale_prefs.language_of(self.config))
        try:
            if stand_in:
                answer = stand_in(self.config, text)
            else:
                swap = background_model(self.config)
                answer = model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=project_split.TIMEOUT, purpose='project_split')
        except help_chat.Unavailable as error:
            raise ValueError(str(error)) from None
        with self.store.connect() as db:
            parts = project_split.parse(db, answer, row, ids)
        if parts is None:
            LOG.info('project split unreadable answer')
            raise OwnerError('That didn’t work. Try again.')
        return {'node_id': 'project:' + str(row['id']), 'name': row['name'], 'parts': parts, 'items': project_split.view(found)}

    BOARD_STAGES_SECONDS = 5  # longer than this and the owner has moved on: the stages every board starts with stay

    def board_stages_action(self, name, args, owner_dashboard=False):
        """Stages for a new board made in the project dialog (machine/prompts/board_stages.py): one turn on the small
        model (the background one without it) with the board name and the project's name, nothing else. {'stages': [...]},
        [] when there is no model, no good answer, none in time, or stages a save would refuse (graph.clean_stages): the
        defaults stay."""
        if not owner_dashboard:
            raise OwnerError('Only the owner makes a board, on the dashboard')
        from machine import locale_prefs
        import model_service
        from machine.prompts.board_stages import board_stages_answer, board_stages_prompt
        from models import background_model, small_model
        board = str(args.get('name') or '').strip()
        if not board:
            return {'stages': []}
        project = str(args.get('project') or '')
        text = board_stages_prompt(board, project, locale_prefs.language_of(self.config))
        stand_in = getattr(self, 'stages_model', None)  # a stand-in in tests: (config, prompt)
        try:
            if stand_in:
                answer = stand_in(self.config, text)
            else:
                small = small_model(self.config)
                model, thinking = small if small else ('/'.join(background_model(self.config) or ()) or None, None)
                answer = model_service.run(self.config, text, model, thinking, timeout=self.BOARD_STAGES_SECONDS, purpose='board_stages')
        except Exception as error:  # slow or no answer: the defaults stay, nothing said
            LOG.info('board stages error=%s', type(error).__name__)
            return {'stages': []}
        stages = board_stages_answer(answer, board, project)
        try:
            graph.clean_stages(stages)  # what the save takes, so a stage it would refuse never shows
        except OwnerError:
            return {'stages': []}
        return {'stages': stages}

    DESCRIBE_SECONDS = 8  # longer than this and the field stays the plain search it was

    def can_describe(self):
        """Whether the Graph's search field takes a description: a model can run (or a stand-in in tests)."""
        from models import has_model
        return bool(getattr(self, 'describe_model', None) or has_model(self.config, wait=False))

    def graph_describe_action(self, name, args, owner_dashboard=False):
        """A sentence in the Graph's search field as the list's own filters (machine/prompts/graph_filter.py): one turn on
        the small model (the background one without it) with the sentence and the values the filters have, never the list
        or anyone on it. What it answers is checked against what is here (machine/graph/describe.py); nothing is changed."""
        if not owner_dashboard:
            raise OwnerError('Only the owner filters the Graph this way, on the dashboard')
        import model_service
        from machine.graph import describe
        from machine.prompts.graph_filter import SENTENCE, graph_filter_answer, graph_filter_prompt
        from models import background_model, small_model
        kind, sentence = args.get('kind') if args.get('kind') in ('org', 'project') else 'person', ' '.join(str(args.get('text') or '').split())[:SENTENCE]
        if not sentence:
            return {'filters': {}, 'cant': [], 'none': []}
        owners = self.owner_choices()
        with self.store.connect() as db:
            prompt = graph_filter_prompt(kind, sentence, local_day(now()), describe.values(db, kind, sentence, owners))
        stand_in, used = getattr(self, 'describe_model', None), []  # a stand-in in tests: (config, prompt)
        try:
            if stand_in:
                reply = stand_in(self.config, prompt)
            else:
                small = small_model(self.config)
                model, thinking = (small[0], 'off') if small else ('/'.join(background_model(self.config) or ()) or None, None)
                reply = model_service.run(self.config, prompt, model, thinking, timeout=self.DESCRIBE_SECONDS, usage=used, purpose='graph_describe', asked=True)
            answer = graph_filter_answer(reply)
        except Exception as error:  # no answer: the field stays a plain search
            LOG.info('graph describe error=%s', type(error).__name__)
            return {'failed': True}
        LOG.info('graph describe tokens_in=%s tokens_out=%s', sum(u.get('input', 0) for u in used), sum(u.get('output', 0) for u in used))
        with self.store.connect() as db:
            return describe.checked(db, kind, answer, sentence, owners, graph.list_counts(db))

    def graph_fact_unlink_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner says who a fact is not about, on the dashboard')
        return self.store.fact_unlink(args.get('fact_id'), args.get('node_id'))

    def fact_settle_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner says which of two facts is right, on the dashboard')
        return self.store.fact_settle(args.get('shown'), args.get('other'), args.get('keep'))

    def person_account_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner copies an account number, on the dashboard')
        return self.store.person_account(args.get('node_id'), args.get('fact_id'))

    def graph_fact_add_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise ValueError('Only the owner adds a fact on a page, on the dashboard; reviews use remember_fact with about')
        return self.store.fact_add(args.get('node_id'), args.get('text'))

    def unmerge_fact_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner undoes a condense, on the dashboard')
        return self.store.unmerge_fact(args.get('id'), args.get('channel'), args.get('skill'), args.get('expired'))

    def graph_rename_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner renames people and projects, on the dashboard')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            renamed = graph.rename(db, args.get('node_id'), args.get('name'), now())
            graph_show.show_rename(db, args.get('node_id'))  # on its page at once; the rest of the Graph in the worker
        self.graph_later()
        return renamed

    def graph_stage_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise ValueError('Only the owner moves a project by hand, on the dashboard; reviews use finish_analysis stages')
        with self.store.connect() as db:
            moved = graph.set_stage(db, str(args.get('node_id') or ''), args.get('stage'), 'owner', now())
        # The board, the project's page and its moves read the projects table, so the move shows at once; the rest of
        # the Graph follows in the worker. A whole build here held a drag on the board some 19 s.
        self.graph_later()
        return moved

    def graph_org_edit_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError("Only the owner edits an organization's details, on the dashboard")
        with self.store.connect() as db:
            if name == 'graph_org_wrong':
                done = graph.org_wrong(db, args.get('node_id'), args.get('wrong') is not False, now())
            else:
                done = graph.org_edit(db, args.get('node_id'), args.get('fields'), now())
                if 'name' in args:
                    graph.rename(db, args.get('node_id'), args.get('name'), now())
            graph_show.show_org_edit(db, args.get('node_id'))  # on its page at once; the rest of the Graph in the worker
        self.graph_later()
        return done

    def graph_new_action(self, name, args, owner_dashboard=False):
        # A person or organization added by hand (New person, New organization), and deleting one added that way
        if not owner_dashboard:
            raise OwnerError('Only the owner adds people and organizations by hand, on the dashboard')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            done = graph.create_record(db, args.get('kind'), args, now(), graph.Owner(self.config, db)) if name == 'graph_new' else graph.delete_org(db, args.get('node_id'))
            graph_show.show_new_record(db, done, args.get('kind'))  # its page opens at once; the rest of the Graph in the worker
        if done.get('created') or done.get('deleted'):
            self.graph_later()
        return done

    def graph_picture_action(self, name, args, owner_dashboard=False):
        # A person's or organization's picture: the owner's upload (made small on the dashboard), one of the pictures
        # found for them (fetched here, on this Machine), or none.
        if not owner_dashboard:
            raise OwnerError("Only the owner changes a picture, on the dashboard")
        if name == 'graph_pictures_found':
            with self.store.connect() as db:
                links = graph.picture_links(db, args.get('node_id'))
            found = []
            for link in links:
                got = enrichment.download_photo(link, timeout=5)
                if got:
                    found.append('data:' + got[1] + ';base64,' + base64.b64encode(got[0]).decode())
            return {'node_id': str(args.get('node_id') or ''), 'found': found}
        data = None
        if args.get('data'):
            raw = str(args['data'])
            try:
                data = base64.b64decode(raw.split(',', 1)[1] if raw.startswith('data:') else raw, validate=True)
            except (ValueError, binascii.Error):
                raise OwnerError('A picture is a JPEG, PNG or WebP image, up to 200 kB') from None
        elif not args.get('remove') and not args.get('reset'):
            raise OwnerError('Upload a picture, pick one, or remove it')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            done = graph.set_picture(db, args.get('node_id'), data, now(), reset=bool(args.get('reset')))
            graph_show.show_person_edit(db, done['node_id'], {'photo'})  # on their page at once (a person's or an organization's)
            graph_show.show_org_edit(db, done['node_id'])
        self.graph_later()
        return done

    def graph_detail_action(self, name, args, owner_dashboard=False):
        """How do you know this? on a detail of someone's page (graph_detail, reads only), and "Not right" (graph_not_right)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner sees where a detail comes from, on the dashboard')
        if name == 'graph_detail':
            with self.store.connect() as db:
                return detail_page.answer(db, args.get('node_id'), args.get('field'), graph.Owner(self.config, db), args.get('value'))
        with self.store.connect() as db:
            done = graph.not_right(db, args.get('node_id'), args.get('field'), args.get('value'), now(), undo=args.get('undo') is True)
            graph_show.show_person_edit(db, done['node_id'], {args.get('field')})
            graph_show.show_org_edit(db, done['node_id'])
        self.graph_later()
        return done

    def details_action(self, name, args, owner_dashboard=False):
        """`assistant details "<name>"`: where someone's details come from and what they were before; reads only. Several with
        that name: who they are, to ask again by id."""
        text = str(args.get('name') or '').strip()
        with self.store.connect() as db:
            if not detail_page.enrichment.rules_on(db):
                return {'off': True}
            one = graph.resolve(db, text)
            found = [one] if one and one['kind'] in ('person', 'org') else graph.find(db, text, 11, ('person', 'org'), first='person')
            named = [r for r in found if str(r['name'] or '').casefold() == text.casefold()]
            found = named if len(named) == 1 else found
            if len(found) != 1:
                return {'matches': [{'id': r['id'], 'name': r['name'], 'kind': r['kind']} for r in found[:10]], 'more': len(found) > 10}
            return {'record': detail_page.record(db, found[0]['id'], graph.Owner(self.config, db))}

    def graph_person_edit_action(self, name, args, owner_dashboard=False):
        # One Save for a person's page: their name, what they are to the owner and where they work go where those
        # live (graph_names, person_roles, person_orgs, as the owner's word); the rest is person_edits.
        if not owner_dashboard:
            raise OwnerError("Only the owner edits a person's details, on the dashboard")
        node_id, fields = str(args.get('node_id') or ''), args.get('fields') if isinstance(args.get('fields'), dict) else {}
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            done = graph.person_edit(db, node_id, {k: v for k, v in fields.items() if k not in ('name', 'role', 'org')}, now())
            if 'role' in fields:
                graph.set_role(db, node_id, str(fields['role'] or ''), 'owner', now())
            if 'org' in fields:
                graph.set_org(db, node_id, str(fields['org'] or ''), 'owner', now())
            if 'name' in fields:
                graph.rename(db, node_id, fields['name'], now())
            # On their page at once (a role by graph.set_role, the rest here); the rest of the Graph follows in the
            # worker. A whole build before the answer held a Save some 16 s on a big Graph.
            graph_show.show_person_edit(db, node_id, set(fields))
        self.graph_later()
        return done

    def graph_role_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise ValueError('Only the owner sets a role here, on the dashboard; reviews use graph with node_id and role')
        # The same role as a review's confirms it: it becomes the owner's word. Saved and on their page at once
        # (graph.set_role); the rest of the Graph follows in the worker, and the answer is only what was saved (the
        # dashboard draws from what it shows already): ✓ Right answers in milliseconds, not after a build.
        if not args.get('node_id'):
            raise ValueError('role goes with the person or organization node_id')
        with self.store.connect() as db:
            said = graph.set_role(db, args['node_id'], args.get('role') or '', 'owner', now())
        self.graph_later()
        return {'node_id': str(args['node_id']), **said}

    def graph_warmup_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner undoes a warm-up domain here, on the dashboard; reviews use graph with warmup')
        return self.graph_action({'node_id': args.get('domain') or args.get('node_id'), 'warmup': args.get('warmup') is True}, source='owner')

    def graph_show_person_action(self, name, args, owner_dashboard=False):
        # Hidden senders: Show as a person, for good; the rebuild that adds them runs in the graph worker
        if not owner_dashboard:
            raise OwnerError('Only the owner shows a hidden sender as a person, on the dashboard')
        with self.store.connect() as db:
            said = mail_senders.show(db, args.get('identifier'), now())
        self.graph_later()
        return said

    def graph_same_action(self, name, args, owner_dashboard=False):
        # Same person? Merge, or Not the same (which also undoes a merge)
        if not owner_dashboard:
            raise OwnerError('Only the owner merges people here, on the dashboard; reviews use graph with merge or different')
        pair = [str(args.get('a') or ''), str(args.get('b') or '')]
        if all(n.startswith('project:') for n in pair):
            from machine.projects import duplicates as project_duplicates
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                said = project_duplicates.decide(db, *pair, args.get('same') is True, now())
            self.graph_later()
            return said
        return self.graph_action({('merge' if args.get('same') is True else 'different'): pair}, source='owner')

    def graph_same_all_action(self, name, args, owner_dashboard=False):
        # Merge all the listed Same person? pairs, or undo that batch in one go
        if not owner_dashboard:
            raise OwnerError('Only the owner merges people here, on the dashboard; reviews use graph with merge or different')
        with self.store.connect() as db:
            if str(args.get('undo') or '').startswith('project:'):
                from machine.projects import duplicates as project_duplicates
                db.execute('BEGIN IMMEDIATE')
                said = project_duplicates.undo(db, str(args['undo']), now())
            elif args.get('undo'):
                said = {'split': graph.unmerge_all(db, args['undo'])}
            else:
                pairs = args.get('pairs')
                if not isinstance(pairs, list):
                    raise ValueError('pairs is the list of [a, b] person ids shown under Same person?')
                said = graph.merge_all(db, pairs[:200], now())
        if said.get('merged') or said.get('split') or said.get('undone'):
            self.graph_later()
        return said

    def graph_person_delete_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner deletes someone permanently, on their page in the dashboard')
        return self.delete_person(str(args.get('node_id') or ''))

    def graph_person_org_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise ValueError('Only the owner sets an organization here, on the dashboard; reviews use graph with org, event_id and quote')
        return self.graph_action({'node_id': args.get('node_id'), 'org': args.get('org') or ''}, source='owner')

    def graph_relation_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise ValueError('Only the owner removes a relation here, on the dashboard; reviews use graph with related_to')
        return self.graph_action({'node_id': args.get('node_id'), 'related_to': args.get('related_to'), 'relation': args.get('relation') or ''}, source='owner')

    def forget_fact_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner can remove a fact, on the dashboard')
        return self.store.forget_fact(args['id'], bool(args.get('undo')))

    def edit_fact_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner can edit what was learned, on the dashboard')
        return self.store.edit_fact(args.get('id'), args.get('text'))

    def board_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise ValueError('Only the owner saves, deletes or dismisses a board, on the dashboard; reviews suggest one with graph suggest_board')
        with self.store.connect() as db:
            done = graph.save_board(db, args, now()) if name == 'board_save' else graph.delete_board(db, args.get('board_id'), now()) \
                if name == 'board_delete' else graph.dismiss_board_suggestion(db, args.get('suggestion_id'), now())
        if name != 'board_dismiss':  # the board view reads boards and projects as they are now: the Graph follows in the background
            self.graph_later()  # a whole build here held a board edit some 12 s on a big Graph
        return done

    def project_visibility_action(self, name, args, owner_dashboard=False):
        # who sees one project: Only you, Team, or as its board (null)
        if not owner_dashboard:
            raise OwnerError('Only the owner sets who sees a project, on the dashboard')
        with self.store.connect() as db:
            done = graph.set_project_visibility(db, args.get('node_id'), args.get('visibility'))
        self.graph_later()  # who sees it is read from the projects table: no build needed before the answer
        return done

    def project_action(self, name, args, owner_dashboard=False):
        # The owner's own CRM work on projects and boards: make or edit a project, won or lost, archive, delete,
        # the default board, and a project a review thought could belong on a board
        if not owner_dashboard:
            raise ValueError('Only the owner makes, edits or ends a project by hand, on the dashboard; reviews use graph and finish_analysis')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if name == 'project_save':
                done = graph.save_project(db, args, now())
            elif name == 'project_outcome':
                done = graph.set_outcome(db, args.get('node_id'), args.get('outcome') or None, args.get('reason'), now())
            elif name == 'project_archive':
                done = graph.archive_project(db, args.get('node_id'), args.get('archived') is not False, now())
            elif name == 'project_delete':
                done = graph.delete_project(db, args.get('node_id'))
            elif name == 'board_default':
                done = graph.default_board(db, args.get('board_id'))
            elif args.get('undo'):
                done = graph_board_reviews.undo_fit(db, args['undo'])
            else:
                many = args.get('node_ids')
                if many is not None and not (isinstance(many, list) and all(isinstance(n, str) for n in many)):
                    raise ValueError('node_ids is a list of suggestion ids')
                done = graph_board_reviews.decide_fit(db, args.get('board_id'), many if many is not None else args.get('node_id'), args.get('add') is not False, now())
            if name == 'project_save':  # a new or renamed project, and the people on one, on its node and links at once
                graph_show.show_project_save(db, done, args)
        # The board reads its projects as they are now, so these answer at once and the Graph follows in the background:
        # Add and Leave out, Won or Lost (a move and an outcome on the projects table), Archive (its node says so at once,
        # graph.archive_project), Delete (its node goes with it), the board Projects opens on, and Save (above): a whole
        # build before the answer held a Save some 20 s on a big Graph.
        self.graph_later()
        return done

    def crm_actions_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes owners, merges organizations and imports, on the dashboard')
        return self.crm_action(name, args)

    def birthdays_code(self):
        """The owner's calling code (32), for a number in the Graph kept without its own; None when unknown."""
        region = crm_fixes.region_of({'country': self.config.get('country'), 'timezone': self.config.get('timezone') or getattr(local_tz(), 'key', '')})
        return crm_fixes.CALLING.get(region or '')


def _inputs(args, identity):
    """What graph_build's keep compares: the config but its owner (whose digest, identity, is config.json's), the Fleets."""
    rest = {k: v for k, v in args[0].items() if k not in graph_setup.IDENTITY}
    return hashlib.blake2b(json.dumps([rest, args[2], args[3], identity], sort_keys=True, default=_plain).encode(), digest_size=16).digest()
