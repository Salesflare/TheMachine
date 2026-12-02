"""Photos in WhatsApp chats, the App's part: a domain mixin of App (only assistant.py composes it; docs/code-map.md).

The Read photos switch on a WhatsApp connection (whatsapp_photos), and the worker that fetches each noted photo
read-only through wacli, keeps it and has the Machine's model read it, then joins what it read to its message
(whatsapp_images.py). The same worker writes voice notes down under the same switches, keeping only the text
(whatsapp_voice.py). App gives it the WhatsApp source (whatsapp_source), the message's update (whatsapp_photo_event,
whatsapp_voice_event) and the usage check every background turn makes (background_pause)."""
import datetime as dt
import logging
import time

import message_seal
import model_check
import models
import run_stamp
import whatsapp_images
import whatsapp_voice
from machine import openclaw_cli
from machine.faults import loop_failed
from sources import SourceError
from timeutil import now
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')
STEP_SECONDS = 20


class WhatsAppImagesApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {
        'whatsapp_photos': 'whatsapp_photos_action',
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
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            connected = [a['id'] for a in self.config.get('accounts', []) if a.get('service') == 'whatsapp']  # removed ones' photos go
            whatsapp_images.sweep(db, self.config, connected, (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=1)).isoformat())
            rows = whatsapp_images.waiting(db, accounts, now())
        if not rows:
            return 0
        paused = bool(self.background_pause(job='whatsapp_photos', signals=True))  # reads wait for the model's room; downloads don't
        done = 0
        for row in rows:
            account = accounts[row['account_id']]
            with self.store.connect() as db:  # the switches again, right before: turned off since, it goes unread
                if not whatsapp_images.wanted(db, account, row['chat_id']):
                    whatsapp_images.forget(db, self.config, row)
                    continue
                if not whatsapp_images.message_of(db, row['account_id'], row['source_id']):
                    continue  # its message isn't kept (left out, deleted): never fetched or read, the sweep takes it
            if row['status'] == 'waiting':
                row = self.whatsapp_photo_fetch(account, row)
            if row and row['status'] == 'kept' and not paused:
                try:
                    row = self.whatsapp_photo_read(row, run)
                except openclaw_cli.SlotBusy:  # another `openclaw` command runs: kept, no try counted, read on a later step
                    LOG.info('whatsapp photos busy')
                    return done
                paused = bool(row and row.get('signed_out'))  # the rest of this step would fail the same way
            if row and row['status'] in ('read', 'unread', 'kept'):
                self.whatsapp_photo_event(row['account_id'], row['source_id'])
                done += row['status'] != 'kept'
        return done

    def whatsapp_photo_fetch(self, account, row):
        """Download one photo read-only and keep it when it is one: the row as it is now, or None when it gave up."""
        folder = whatsapp_images.private_dir(self.config)
        try:
            target = folder / 'photo'
            try:
                said = self.whatsapp_source(account).download(row['chat_id'], row['message_id'], target)
                data = target.read_bytes() if target.is_file() and target.stat().st_size <= whatsapp_images.IMAGE_BYTES else b''
            except (SourceError, OSError):
                said, data = None, None
        finally:
            whatsapp_images.drop(folder)
        with self.store.connect() as db:
            if data is None:
                whatsapp_images.failed(db, row, now())
                return None
            mime = whatsapp_images.check(data, said.get('bytes') if isinstance(said, dict) and isinstance(said.get('bytes'), int) else None)
            if not mime:
                whatsapp_images.failed(db, row, now(), gone=True)
                return None
            whatsapp_images.keep(db, self.config, row, data, mime, now())
            return {**row, 'status': 'kept', 'mime': mime, 'size': len(data), 'tries': 0}

    def whatsapp_photo_read(self, row, run=openclaw_cli.try_run):
        """Have the Machine's model read one kept photo (whatsapp_photo_models, the first that answers). Raises
        openclaw_cli.SlotBusy when another `openclaw` command runs (background work, whatsapp_images.describe)."""
        try:
            with self.store.connect() as db:
                data, mime = whatsapp_images.data_of(db, self.config, row['id'])
        except (ValueError, OSError, message_seal.SealError):
            return None
        folder = whatsapp_images.private_dir(self.config)
        try:
            path = folder / ('photo.' + mime.split('/')[1].replace('jpeg', 'jpg'))
            path.write_bytes(data)
            path.chmod(0o600)
            started, said = now(), None
            for asked in self.whatsapp_photo_models():
                seen = {}  # what answered, as OpenClaw says; asked None: its own image routing
                said = whatsapp_images.describe(self.config, path, asked, run, seen)
                if said and any(said):
                    break
        except whatsapp_images.SignedOut:
            # Claude Code is signed out: no try counted, the photo waits, and the AI's check is asked again, so reads
            # hold (background_pause's `signin`) once it says so too, and go again once it answers
            with self.store.connect() as db:
                model_check.ask_recheck(db)
            return {**row, 'status': 'kept', 'signed_out': True}
        finally:
            whatsapp_images.drop(folder)
        with self.store.connect() as db:
            # the call that read it, or the last one tried, from when it started, with the model that answered (run_stamp.py)
            stamp = run_stamp.direct(db, self.config, 'photo', started, self.store.code_version,
                                     dict(zip(('provider', 'model'), asked.partition('/')[::2])) if asked else None, seen)
            if not said or not any(said):
                run_stamp.ended(db, stamp[0], 'failed', now(), 'no_answer')
                return {**row, 'status': whatsapp_images.failed(db, row, now())}
            run_stamp.ended(db, stamp[0], 'ok', now())
            whatsapp_images.read_done(db, row, said[0], said[1], now(), stamp)
        return {**row, 'status': 'read', 'description': said[0], 'text': said[1]}

    def whatsapp_photo_models(self):
        """The models a photo's read asks, in order: the main sign-in's small model (models.small_model, the one the first
        pass sorts with: GPT-6 Luna on a ChatGPT sign-in, Claude Code's Haiku on its route), then OpenClaw's own image
        routing (None), then the background model or the main one. Each at most once."""
        small = models.small_model(self.config)
        swap = models.background_model(self.config)
        fallback = '/'.join(swap) if swap else models.openclaw_model(self.config)
        return list(dict.fromkeys((small[0] if small else None, None, fallback)))  # a None one is OpenClaw's routing, once

    # --- voice notes (whatsapp_voice.py): the same switches, only the text kept ---------------------------------------

    def whatsapp_voice_ready(self, run=openclaw_cli.try_run):
        """Whether OpenClaw has an audio provider here (whatsapp_voice.ready), kept 10 minutes. While another `openclaw`
        command runs: not yet (nothing kept), asked again on the next step."""
        kept = getattr(self, '_wa_voice_ready', None)
        if not kept or kept[0] < time.monotonic():
            try:
                kept = self._wa_voice_ready = (time.monotonic() + 600, whatsapp_voice.ready(self.config, run))
            except openclaw_cli.SlotBusy:
                return False
        return kept[1]

    def whatsapp_voice_step(self, run=openclaw_cli.try_run):
        """Write down a few noted voice notes. Returns how many it wrote down. Waits while a review or a preparation
        runs, while background work is paused, and while OpenClaw has no audio provider."""
        accounts = self.whatsapp_photo_accounts()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            connected = [a['id'] for a in self.config.get('accounts', []) if a.get('service') == 'whatsapp']  # removed ones' notes go
            whatsapp_voice.sweep(db, connected, (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=1)).isoformat())
            rows = whatsapp_voice.waiting(db, accounts, now())
            busy = rows and db.execute("SELECT (SELECT count(*) FROM preparations WHERE status IN ('starting','running'))"
                                       "+(SELECT count(*) FROM review_runs WHERE status IN ('starting','running','recovering'))").fetchone()[0]
        if not rows or busy or self.background_pause(job='whatsapp_voice', signals=True) or not self.whatsapp_voice_ready(run):
            return 0
        done = 0
        for row in rows:
            try:
                done += self.whatsapp_voice_take(accounts[row['account_id']], row, run)
            except openclaw_cli.SlotBusy:  # another `openclaw` command runs: the rest waits for a later step
                LOG.info('whatsapp voice notes busy')
                break
        return done

    def whatsapp_voice_take(self, account, row, run=openclaw_cli.try_run):
        """Download one voice note read-only into a private folder, write it down, and delete the folder: True when its
        text joined its message. The switches are checked again first: turned off since it was noted, it goes."""
        with self.store.connect() as db:
            if not whatsapp_voice.still_wanted(db, account, row):
                whatsapp_voice.forget(db, row)
                return False
            event_id = whatsapp_voice.message_of(db, row)
        if not event_id:
            return False  # its message isn't stored (yet), or went: the sweep decides
        if run is openclaw_cli.try_run and not openclaw_cli.free():  # no download only to find the slot taken
            raise openclaw_cli.SlotBusy('openclaw', 0)
        folder, seen, length, size, text = whatsapp_voice.private_dir(self.config), {}, None, 0, None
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
                        whatsapp_voice.asking(db, now())  # every call counts toward today's DAILY
                    try:
                        text = whatsapp_voice.transcribe(self.config, target, run, seen)
                    except openclaw_cli.SlotBusy:  # never asked: uncounted, no miss, written down on a later step
                        with self.store.connect() as db:
                            whatsapp_voice.not_asked(db, now())
                        raise
        finally:
            whatsapp_voice.drop(folder)  # the audio is never kept
        with self.store.connect() as db:
            if said is not None and length is None:
                whatsapp_voice.gone(db, row, now())  # not a voice note, too big or too long
                return False
            if text is None:
                # the download or the call didn't work, and nothing says whose fault: the clip backs off, uncharged
                # until another clip is written down after it (whatsapp_voice.missed, heard)
                if length is not None:
                    whatsapp_voice.call_failed(db, now())
                whatsapp_voice.missed(db, row, now())
                return False
            # the text names the call that wrote it down, with the provider OpenClaw says answered (run_stamp.py)
            stamp = run_stamp.direct(db, self.config, 'voice', now(), self.store.code_version, None, seen)
            run_stamp.ended(db, stamp[0], 'ok', now())
            whatsapp_voice.heard(db, row, event_id, size, length, text, now(), stamp)
        LOG.info('whatsapp voice note seconds=%.0f chars=%d', length, len(text))
        self.whatsapp_voice_event(row['account_id'], row['source_id'])
        return True
