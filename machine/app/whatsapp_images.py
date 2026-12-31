"""Photos in WhatsApp chats, the App's part: a domain mixin of App (only assistant.py composes it; docs/code-map.md).

The Read photos switch on a WhatsApp connection (whatsapp_photos), and the worker that fetches each noted photo
read-only through wacli, keeps it and has the Machine's model read it, then joins what it read to its message
(machine/sources/whatsapp_images.py). The same worker writes voice notes down under the same switches, keeping only the text
(machine/sources/whatsapp_voice.py). App gives it the WhatsApp source (whatsapp_source), the message's update (whatsapp_media_event,
whatsapp_media_left) and the usage check every background turn makes (background_pause)."""
import datetime as dt
import json
import logging
import sqlite3
import time

from machine import message_seal
import model_check
import models
from machine.runs import run_stamp
from machine.voice import voice_input
from machine.ai import photo_reading
from machine.voice import own_voice, voice_notes
from machine.sources import whatsapp_hd
from machine.sources import whatsapp_images
from machine.sources import whatsapp_voice
from machine import openclaw_cli
from machine.faults import loop_failed
from machine.sources.reading import SourceError
from timeutil import now
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')
STEP_SECONDS = 20


def _ref(ref):
    """{'provider', 'model'} of a `provider/model` ref, or None."""
    return dict(zip(('provider', 'model'), ref.split('/', 1))) if ref and '/' in ref else None


class WhatsAppImagesApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {
        'whatsapp_photos': 'whatsapp_photos_action',
        'whatsapp_same_photo': 'whatsapp_same_photo_action',
    }

    def whatsapp_photo_accounts(self):
        """{id: account} of this Machine's own WhatsApp connections (never one shared from a Fleet)."""
        return {a['id']: a for a in self.config.get('accounts', []) if a.get('service') == 'whatsapp' and a.get('store') and not a.get('shared')}

    def whatsapp_photos_action(self, name, args, owner_dashboard):
        """Read photos and voice notes on one WhatsApp connection: read (work chats), personal (personal chats too)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner turns Read photos and voice notes on or off, on Connections')
        account = self.whatsapp_photo_accounts().get(args.get('account'))
        if not account:
            raise OwnerError('That WhatsApp is not connected here')
        with self.store.connect() as db:
            chosen = whatsapp_images.set_prefs(db, account['id'], args.get('read') is True, args.get('personal') is True, now())
            # what waits for a switch now off goes at once: never fetched, read or written down, even if it is on again later
            whatsapp_images.drop_unwanted(db, self.config, account)
            whatsapp_voice.drop_unwanted(db, account)
            LOG.info('whatsapp photos read=%s personal=%s', chosen['read'], chosen['personal'])
            return whatsapp_images.view(db, account)

    # --- an HD photo's two messages are one (machine/sources/whatsapp_hd.py) ---

    def whatsapp_same_photo_action(self, name, args, owner_dashboard):
        """What the page found comparing two photos it shows (dashboard/events-photos-same.js): first and second (event
        ids), and same. Kept once; two that are one fold when their conversation is next opened."""
        if not owner_dashboard:
            raise OwnerError('Only the owner changes this, on the dashboard')
        first, second = args.get('first'), args.get('second')
        if type(first) is not int or type(second) is not int or type(args.get('same')) is not bool:
            raise OwnerError('Unknown photo')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return {'same': whatsapp_hd.told(db, self.whatsapp_photo_accounts(), first, second, args['same'], now())}

    def whatsapp_opened(self, card, ids):
        """A conversation is being opened (api/originals): photos known to be one since it was last open fold now.
        Returns {a second one's event id: its first one's} for the ids asked for."""
        try:
            with self.store.connect() as db:
                if card and not ids:
                    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (card,)).fetchone()
                    ids = [i for i in json.loads(row[0] or '[]') if isinstance(i, int)][:20] if row else []
                waits = whatsapp_hd.pending(db, ids)
            for account, chat, message in waits:
                self.whatsapp_fold(account, chat, message)
            if waits:
                self.whatsapp_photo_sharpen(self.whatsapp_photo_accounts(), here=True)
            with self.store.connect() as db:
                return whatsapp_hd.standing(db, ids)
        except (ValueError, OSError, sqlite3.Error) as error:  # the conversation opens as it is
            LOG.info('whatsapp photos not folded error=%s', type(error).__name__)
            return {}

    def whatsapp_fold(self, account, chat, message):
        """One pair known by its pictures becomes one message, the way a sync's page does it (whatsapp_hd.fold)."""
        with self.store.connect() as db:
            event = whatsapp_hd.stored(db, account, chat, message)

        self.store.commit_page(account, None, [event] if event else [], record_sync=False,
                               guard=lambda db: whatsapp_hd.folds(db, account, chat, message))

    def whatsapp_photo_sharpen(self, accounts, here=False):
        """Kept photos whose sharp file is known get it: from the second message's own kept photo when there is one, else
        fetched as any photo. here: only from kept ones, nothing fetched. Returns how many it changed."""
        done = 0
        with self.store.connect() as db:
            rows = whatsapp_hd.unsharp(db, accounts, now())
        for row in rows:
            account = accounts[row['account_id']]
            with self.store.connect() as db:
                live = self.whatsapp_media_live(db, account, row, 'photo')
                kept = db.execute("SELECT id FROM whatsapp_photos WHERE account_id=? AND chat_id=? AND message_id=? AND status IN ('kept','read','unread')",
                                  (row['account_id'], row['chat_id'], row['sharp_id'])).fetchone()
                data = mime = None
                if live and kept:
                    try:
                        data, mime = whatsapp_images.data_of(db, self.config, kept[0])
                    except (ValueError, OSError, message_seal.SealError):
                        pass
            if not live or here and data is None:
                continue
            if data is None:
                data, mime = self.whatsapp_photo_download(account, row['chat_id'], row['sharp_id'])
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if not self.whatsapp_media_live(db, account, row, 'photo', live['version']):
                    continue
                if mime and len(data) > (row['size'] or 0):
                    done += whatsapp_images.sharpen(db, self.config, row, data, mime, row['sharp_id'], now())
                else:
                    whatsapp_hd.tried(db, row, row['sharp_id'], now(), done=data is not None)
        return done

    def whatsapp_photo_download(self, account, chat, message):
        """One message's photo, read-only through a private folder: (bytes, type). (None, None): it didn't come this time;
        (b'', None) or bytes without a type: not a photo this keeps."""
        folder = whatsapp_images.private_dir(self.config)
        try:
            target = folder / 'photo'
            said = self.whatsapp_source(account).download(chat, message, target)
            data = target.read_bytes() if target.is_file() and target.stat().st_size <= whatsapp_images.IMAGE_BYTES else b''
        except (SourceError, OSError):
            return None, None
        finally:
            whatsapp_images.drop(folder)
        return data, whatsapp_images.check(data, said.get('bytes') if isinstance(said, dict) and isinstance(said.get('bytes'), int) else None)

    def whatsapp_photo_worker(self):
        while not self.stop.wait(STEP_SECONDS):
            try:
                self.whatsapp_photo_step()
            except Exception as error:  # noqa: BLE001 - tried again at the next step
                loop_failed(LOG, 'whatsapp photos', error)
            try:
                self.whatsapp_voice_step()
            except Exception as error:  # noqa: BLE001 - tried again at the next step
                loop_failed(LOG, 'whatsapp voice notes', error)

    def whatsapp_photo_step(self, run=openclaw_cli.try_run):
        """Fetch and read a few noted photos. Returns how many it finished (read, or set aside)."""
        accounts = self.whatsapp_photo_accounts()
        self.whatsapp_photo_sharpen(accounts)  # before the sweep takes a second message's own photo
        with self.store.connect() as db:
            connected = [a['id'] for a in self.config.get('accounts', []) if a.get('service') == 'whatsapp']  # removed ones' photos go
            whatsapp_images.sweep(db, self.config, connected, (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=1)).isoformat())
            rows = whatsapp_images.waiting(db, accounts, now())
        self.whatsapp_media_purge(accounts)
        if not rows:
            return 0
        paused = bool(self.background_pause(job='whatsapp_photos', signals=True))  # reads wait for the model's room; downloads don't
        done = 0
        for row in rows:
            account = accounts[row['account_id']]
            with self.store.connect() as db:  # right before: the switches, the owner's exclusions, a forgotten person
                live = self.whatsapp_media_live(db, account, row, 'photo')
            if not live:
                continue  # never fetched or read
            row = {**row, 'version': live['version']}
            if row['status'] == 'waiting':
                row = self.whatsapp_photo_fetch(account, row)
            if row and row['status'] == 'kept' and not paused:
                try:
                    row = self.whatsapp_photo_read(account, row, run)
                except openclaw_cli.SlotBusy:  # another `openclaw` command runs: kept, no try counted, read on a later step
                    LOG.info('whatsapp photos busy')
                    return done
                paused = bool(row and row.get('signed_out'))  # the rest of this step would fail the same way
            if row and row['status'] in ('unread', 'kept'):
                # shown with its message, on the version it was checked on (whatsapp_media_event; a read one is in already)
                self.whatsapp_media_event(account, row, 'photo', row)
            done += bool(row) and row['status'] in ('read', 'unread')
        return done

    def whatsapp_media_live(self, db, account, row, kind, version=None):
        """Right before each step on a photo or voice note (kind 'photo' or 'voice'), and in the write transaction that
        keeps what it gave: its message as stored now (whatsapp_images.live: not deleted), or None, and the work stops
        with nothing kept. Its row must still be as the step had it (status): a row dropped or changed since is never
        written over. Turned off by the switches since: it is dropped (forget). Left out by the owner's exclusions or a
        forgotten person now: the message goes with what came with it (whatsapp_media_out). version: the message's
        version the work began on; another one since means what was asked about may not be what is kept, so the work
        is done again later on what is there then."""
        table = 'whatsapp_photos' if kind == 'photo' else 'whatsapp_voice_notes'
        found = db.execute(f'SELECT status FROM {table} WHERE id=?', (row['id'],)).fetchone()
        if not found or found['status'] != row['status']:
            return None
        if not (whatsapp_images.wanted(db, account, row['chat_id']) if kind == 'photo' else whatsapp_voice.still_wanted(db, account, row)):
            whatsapp_images.forget(db, self.config, row) if kind == 'photo' else whatsapp_voice.forget(db, row)
            return None
        live = whatsapp_images.live(db, row['account_id'], row['source_id'])
        if live and self.store.left_out(db, row['account_id'], live):
            self.whatsapp_media_out(db, row['account_id'], [row['source_id']])
            return None
        return live if live and (version is None or live['version'] == version) else None

    def whatsapp_media_out(self, db, account_id, source_ids):
        """Messages the owner's exclusions or a forgotten person leave out now: each goes from the store
        (exclude_sources, as a sync would have left it out) with its photo and voice note, marked left out under the
        rules as they are (whatsapp_media_left): one left out only by what its photo said comes back with the next
        sync, without it, and is not queued again."""
        self.store.exclude_sources(db, account_id, list(source_ids), reason='owner_exclude_rule')
        self.whatsapp_media_left(db, account_id, source_ids, (getattr(self.store, 'exclusions', None) or {}).get(account_id))

    def whatsapp_media_purge(self, accounts):
        """Once the owner's exclusions of a connection change (and once after each start): its stored messages with a
        photo or voice note that they leave out now go, whatever their age, with their photo, its description and the
        voice note's text (whatsapp_media_out). A sync's reread only reaches its last few days."""
        seen = self.__dict__.setdefault('_wa_media_rules', {})
        for account_id in accounts:
            rules = (getattr(self.store, 'exclusions', None) or {}).get(account_id)
            key = whatsapp_images.rules_key(rules)
            if seen.get(account_id) == key:
                continue
            with self.store.connect() as db:
                ids = {r[0] for q in ('SELECT source_id FROM whatsapp_photos WHERE account_id=?', 'SELECT source_id FROM whatsapp_voice_notes WHERE account_id=?')
                       for r in db.execute(q, (account_id,))}
                left_out = lambda ids: [i for i in ids if (live := whatsapp_images.live(db, account_id, i)) and self.store.left_out(db, account_id, live)]
                if out := left_out(ids):  # each one's message is opened: before the write lock, and those to go once more under it
                    db.execute('BEGIN IMMEDIATE')
                    out = left_out(out)
                if out:
                    self.whatsapp_media_out(db, account_id, out)
                    LOG.info('whatsapp media left out count=%d', len(out))
            seen[account_id] = key

    def whatsapp_photo_fetch(self, account, row):
        """Download one photo read-only and keep it when it is one, if its message and row still qualify then
        (whatsapp_media_live, in the write transaction that keeps it or counts the try): the row as it is now, or None
        when it gave up or stopped. An HD photo's sharp file first; the normal one when that doesn't come."""
        with self.store.connect() as db:
            sharp = whatsapp_hd.copy_of(db, row['account_id'], row['chat_id'], row['message_id'])
        data = mime = None
        if sharp:
            data, mime = self.whatsapp_photo_download(account, row['chat_id'], sharp)
            if not mime:
                with self.store.connect() as db:
                    whatsapp_hd.tried(db, row, sharp, now(), done=data is not None)
                sharp = None
        if not sharp:
            data, mime = self.whatsapp_photo_download(account, row['chat_id'], row['message_id'])
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not self.whatsapp_media_live(db, account, row, 'photo', row.get('version')):
                return None  # changed or left out while it downloaded: nothing kept, no try counted
            if data is None:
                whatsapp_images.failed(db, row, now())
                return None
            if not mime:
                whatsapp_images.failed(db, row, now(), gone=True)
                return None
            whatsapp_images.keep(db, self.config, row, data, mime, now(), sharp)
            return {**row, 'status': 'kept', 'mime': mime, 'size': len(data), 'tries': 0}

    def whatsapp_photo_failed(self, account, row, run_id=None):
        """A read that kept no reading counts a try (whatsapp_images.failed), in one write transaction with its message
        and row checked again (whatsapp_media_live). Changed, dropped or left out since: nothing changes on its row (a
        stale worker never writes over the owner's switch) and the run ends 'stopped'. The row as it is now, or None."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not self.whatsapp_media_live(db, account, row, 'photo', row.get('version')):
                run_stamp.ended(db, run_id, 'failed', now(), 'stopped')
                run_stamp.failed(db, run_id, 'stopped')
                return None
            run_stamp.ended(db, run_id, 'failed', now(), 'no_answer')
            status = whatsapp_images.failed(db, row, now())
        return None if status == 'kept' else {**row, 'status': status}

    def whatsapp_photo_read(self, account, row, run=openclaw_cli.try_run):
        """Have the Machine's model read one kept photo (whatsapp_photo_models, the first that answers). Its message is
        checked again before each call and as the reading is kept (whatsapp_media_live): changed or left out since, the
        reading is thrown away and no try counted. The reading and its message are written in one transaction
        (whatsapp_media_event), so a revocation in between always wins. The run and each try are written before the
        call and closed after it, each in a short transaction of its own, and every model OpenClaw's image routing
        reached is a try of its own (whatsapp_photo_tries), so a fallback and a crash mid-call still show. Raises
        openclaw_cli.SlotBusy when another `openclaw` command runs (background work, photo_reading.describe)."""
        try:
            with self.store.connect() as db:
                data, mime = whatsapp_images.data_of(db, self.config, row['id'])
        except (ValueError, OSError, message_seal.SealError):
            # its kept file is missing or can't be opened: a try, as a call that didn't answer (whatsapp_images.failed)
            return self.whatsapp_photo_failed(account, row)
        asks = self.whatsapp_photo_models()
        if run is openclaw_cli.try_run and not photo_reading.way_of(self.config, asks[0]) and not openclaw_cli.free():
            raise openclaw_cli.SlotBusy('openclaw', 0)  # no run opened only to find the slot taken
        route = models.image_route(self.config)
        folder, said, stamp, tried, code = whatsapp_images.private_dir(self.config), None, (None, None), set(), ''
        with self.store.connect() as db:
            run_id = run_stamp.opened(db, self.config, 'photo', now(), self.store.code_version)
        try:
            path = folder / ('photo.' + mime.split('/')[1].replace('jpeg', 'jpg'))
            path.write_bytes(data)
            path.chmod(0o600)
            for asked in asks:
                if asked in tried:
                    continue
                with self.store.connect() as db:  # checked and written down right before each call
                    if not self.whatsapp_media_live(db, account, row, 'photo', row.get('version')):
                        code = 'stopped'
                        break
                    # None: OpenClaw's image routing, the owner's route when one is set (its first model asked first)
                    attempt = run_stamp.tried(db, run_id, now(), _ref(asked) or (_ref(route[0]) if route else None))
                seen, ok = {}, False
                try:
                    said = photo_reading.describe(self.config, path, asked, run, seen)
                    ok = bool(said and any(said))
                except photo_reading.SignedOut:
                    with self.store.connect() as db:
                        run_stamp.try_ended(db, run_id, attempt, 'failed', now(), 'signed_out', seen)
                    raise
                except openclaw_cli.SlotBusy:
                    with self.store.connect() as db:
                        run_stamp.try_ended(db, run_id, attempt, 'failed', now(), 'busy', seen)
                    raise
                attempt, reached = self.whatsapp_photo_tries(run_id, attempt, asked, seen, ok)
                tried |= {asked, *reached}  # never asked again: the model asked, and every one OpenClaw's routing reached
                if ok:
                    stamp = (run_id, attempt)
                    break
                said = None
        except photo_reading.SignedOut:
            # Claude Code is signed out: no try counted, the photo waits, and the AI's check is asked again, so reads
            # hold (background_pause's `signin`) once it says so too, and go again once it answers
            with self.store.connect() as db:
                run_stamp.ended(db, run_id, 'failed', now(), 'signed_out')
                model_check.ask_recheck(db)
            return {**row, 'status': 'kept', 'signed_out': True}
        except openclaw_cli.SlotBusy:
            with self.store.connect() as db:
                run_stamp.ended(db, run_id, 'failed', now(), 'busy')
            raise
        finally:
            whatsapp_images.drop(folder)
        if code == 'stopped':
            with self.store.connect() as db:
                run_stamp.ended(db, run_id, 'failed', now(), 'stopped')  # nothing asked after it changed, no try counted
                run_stamp.failed(db, run_id, 'stopped')
            return None
        if not said:
            return self.whatsapp_photo_failed(account, row, run_id)
        reading = {**row, 'status': 'read', 'description': said[0], 'text': said[1]}
        stored = self.whatsapp_media_event(account, row, 'photo', reading,
                                           lambda db: whatsapp_images.read_done(db, row, said[0], said[1], now(), stamp))
        with self.store.connect() as db:
            if stored is None:  # changed or left out as the reading came: thrown away, no try counted
                run_stamp.ended(db, run_id, 'failed', now(), 'stopped')
                run_stamp.failed(db, run_id, 'stopped')
                return None
            run_stamp.ended(db, run_id, 'ok', now())
        return reading if stored == 'stored' else None

    def whatsapp_photo_tries(self, run_id, attempt, asked, seen, ok):
        """Close a call's try (run_stamp.tried before it), and write down each other model OpenClaw's image routing
        reached in that call (photo_reading.reached: the ones that didn't answer, then the one that did) as a try of
        its own, in order. Returns (the last try's number, the refs reached)."""
        failed = list(dict.fromkeys(seen.pop('failed', None) or ()))
        answered = '/'.join((seen['provider'], seen['model'])) if ok and seen.get('provider') and seen.get('model') else None
        chain = [*failed, *([answered] if answered and answered not in failed else [])]
        with self.store.connect() as db:
            if len(chain) <= 1:
                run_stamp.try_ended(db, run_id, attempt, 'ok' if ok else 'failed', now(), '' if ok else 'no_answer', seen)
                return attempt, set(chain)
            run_stamp.try_ended(db, run_id, attempt, 'failed', now(), 'no_answer', _ref(chain[0]))
            for ref in chain[1:]:
                good = ok and ref == answered
                attempt = run_stamp.tried(db, run_id, now(), _ref(ref))
                run_stamp.try_ended(db, run_id, attempt, 'ok' if good else 'failed', now(), '' if good else 'no_answer',
                                    seen if good else _ref(ref))
        return attempt, set(chain)

    def whatsapp_photo_models(self, asked=False):
        """What a photo's read asks, in order, each at most once: the models The Machine's own ways reach (photo_reading.own_models;
        asked: the owner waits for it). Only on a Machine without any, OpenClaw's: a `provider/model` ref is that model alone, None is
        its own image routing. With an image route the owner set (OpenClaw's `agents.defaults.imageModel`:
        models.image_route), only that route, never the background model after it: its Claude models on Claude Code's
        route one by one (OpenClaw's image routing never takes that route), then the rest in one call (None: OpenClaw
        tries its primary, then its fallbacks; `--model` would add those fallbacks after any model named, with no way to
        turn them off). Without one: the main sign-in's small model (models.small_model, the one the first pass sorts
        with: GPT-6 Luna on a ChatGPT sign-in, Claude Code's Haiku on its route), OpenClaw's own image routing (None),
        then the background model, or the main model on Claude Code's route; each only when known to read images
        (models.takes_images)."""
        import chat_model
        if own := photo_reading.own_models(self.config, asked):
            return own
        route = models.image_route(self.config)
        if route:
            claude = [ref for ref in route if chat_model.claude_code(self.config, ref)]
            return [*claude, *([None] if len(claude) < len(route) else [])]
        swap = models.background_model(self.config)
        small = models.small_model(self.config)
        main = models.openclaw_model(self.config)
        order = [small[0] if small else None, None,
                 '/'.join(swap) if swap else (main if main and chat_model.claude_code(self.config, main) else None)]
        found = []
        for i, ref in enumerate(order):
            if ref is None and i == 1:
                found.append(None)  # OpenClaw's own image routing, once
            elif ref and ref not in found and models.takes_images(self.config, ref):
                found.append(ref)
        return found

    # --- voice notes (machine/sources/whatsapp_voice.py): the same switches, only the text kept ---------------------------------------

    def whatsapp_voice_ready(self, run=openclaw_cli.try_run):
        """What writes voice notes down here (voice_notes.way), kept 10 minutes; None when nothing does. While another
        `openclaw` command runs: not yet (nothing kept), asked again on the next step."""
        if own_voice.on(self.config) and not self.voice_away():
            return voice_notes.kept_here(self.config, self.dictation)
        kept = getattr(self, '_wa_voice_ready', None)
        if not kept or kept[0] < time.monotonic():
            try:
                kept = self._wa_voice_ready = (time.monotonic() + 600, voice_notes.way(self.config, run, self.dictation))
            except openclaw_cli.SlotBusy:
                return None
        return kept[1]

    def whatsapp_voice_step(self, run=openclaw_cli.try_run):
        """Write down a few noted voice notes. Returns how many it wrote down. Waits while a review or a preparation
        runs, while background work is paused, and while nothing here can (voice_notes.way)."""
        accounts = self.whatsapp_photo_accounts()
        with self.store.connect() as db:
            connected = [a['id'] for a in self.config.get('accounts', []) if a.get('service') == 'whatsapp']  # removed ones' notes go
            whatsapp_voice.sweep(db, connected, (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=1)).isoformat())
            rows = whatsapp_voice.waiting(db, accounts, now())
            busy = rows and db.execute("SELECT (SELECT count(*) FROM preparations WHERE status IN ('starting','running'))"
                                       "+(SELECT count(*) FROM review_runs WHERE status IN ('starting','running','recovering'))").fetchone()[0]
        if not rows or busy or self.background_pause(job='whatsapp_voice', signals=True) or not (through := self.whatsapp_voice_ready(run)):
            return 0
        done = 0
        for row in rows:
            try:
                done += self.whatsapp_voice_take(accounts[row['account_id']], row, run, through)
            except openclaw_cli.SlotBusy as busy:  # another `openclaw` command runs: the rest waits for a later step
                LOG.info('whatsapp voice notes busy')
                if isinstance(busy, voice_notes.NotNow):  # and nothing is asked, or downloaded, before then
                    self._wa_voice_ready = (time.monotonic() + busy.wait, None)
                break
        return done

    def whatsapp_voice_take(self, account, row, run=openclaw_cli.try_run, through='openclaw'):
        """Download one voice note read-only into a private folder, write it down, and delete the folder: True when its
        text joined its message. Its message is checked first, again after the download, and in the write transaction
        that keeps whatever came of it (whatsapp_media_live: the switches, the owner's exclusions, a forgotten person,
        the same version, its row as it was): changed or left out since, it stops there, the text thrown away, nothing
        charged and its row as it is. The text and its message are written in one transaction (whatsapp_media_event)."""
        with self.store.connect() as db:
            live = self.whatsapp_media_live(db, account, row, 'voice')
        if not live:
            return False  # its message isn't stored (yet), went or is left out: the sweep decides
        event_id, row = live['id'], {**row, 'version': live['version']}
        if through == 'openclaw' and run is openclaw_cli.try_run and not openclaw_cli.free() and not voice_input.direct(self.config, picked=False):  # no download only to find the slot taken
            raise openclaw_cli.SlotBusy('openclaw', 0)
        folder, seen, length, size, text, run_id, attempt = whatsapp_voice.private_dir(self.config), {}, None, 0, None, None, None
        try:
            target = folder / 'note.ogg'
            try:
                said = self.whatsapp_source(account).download(row['chat_id'], row['message_id'], target)
                data = target.read_bytes() if target.is_file() and target.stat().st_size <= whatsapp_voice.VOICE_BYTES else b''
            except (SourceError, OSError):
                said, data = None, None
            if data is not None:
                size = len(data)
                length = whatsapp_voice.check(data, said.get('bytes') if isinstance(said, dict) and isinstance(said.get('bytes'), int) else None)
                del data
                if length is not None:
                    with self.store.connect() as db:
                        if not self.whatsapp_media_live(db, account, row, 'voice', row['version']):
                            return False  # changed or left out while it downloaded: never written down
                        whatsapp_voice.asking(db, now())  # every call counts toward today's DAILY
                        run_id = run_stamp.opened(db, self.config, 'voice', now(), self.store.code_version)
                        attempt = run_stamp.tried(db, run_id, now())
                    try:
                        text = (voice_notes.included(self.config, target, seen, voice=self.dictation) if through == 'included'
                                else voice_notes.azure(self.config, target, seen, self.dictation, self.voice_away) if through == 'azure'
                                else voice_notes.here(self.config, self.dictation, target, seen) if through == 'local'
                                else voice_notes.transcribe(self.config, target, run, seen, self.dictation, self.voice_away))
                    except openclaw_cli.SlotBusy:  # never asked, or not now: uncounted, no miss, written down on a later step
                        with self.store.connect() as db:
                            whatsapp_voice.not_asked(db, now())
                            run_stamp.try_ended(db, run_id, attempt, 'failed', now(), 'busy')
                            run_stamp.ended(db, run_id, 'failed', now(), 'busy')
                        raise
                    with self.store.connect() as db:
                        run_stamp.try_ended(db, run_id, attempt, 'ok' if text is not None else 'failed', now(), '' if text is not None else 'no_answer', seen)
        finally:
            whatsapp_voice.drop(folder)  # the audio is never kept
        if text is not None:
            # the text names the call that wrote it down, with the provider OpenClaw says answered (machine/runs/run_stamp.py)
            note = {**row, 'status': 'heard', 'seconds': length, 'text': text}
            stored = self.whatsapp_media_event(account, row, 'voice', note,
                                               lambda db: whatsapp_voice.heard(db, row, event_id, size, length, text, now(), (run_id, attempt)))
            with self.store.connect() as db:
                if stored is None:  # changed or left out as the text came: thrown away, nothing charged
                    run_stamp.ended(db, run_id, 'failed', now(), 'stopped')
                    run_stamp.failed(db, run_id, 'stopped')  # on its try, which answered
                    return False
                run_stamp.ended(db, run_id, 'ok', now())
            LOG.info('whatsapp voice note seconds=%.0f chars=%d', length, len(text))
            return stored == 'stored'
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')  # its row changes only if its message and row still qualify now
            if not self.whatsapp_media_live(db, account, row, 'voice', row['version']):
                run_stamp.ended(db, run_id, 'failed', now(), 'stopped')  # nothing charged, its row as it is
                return False
            if said is not None and length is None:
                whatsapp_voice.gone(db, row, now())  # not a voice note, too big or too long
                return False
            # the download or the call didn't work, and nothing says whose fault: the clip backs off, uncharged
            # until another clip is written down after it (whatsapp_voice.missed, heard)
            if length is not None:
                whatsapp_voice.call_failed(db, now())
                run_stamp.ended(db, run_id, 'failed', now(), 'no_answer')
            whatsapp_voice.missed(db, row, now())
        return False
