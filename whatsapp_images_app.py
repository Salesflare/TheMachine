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
            if row and row['status'] in ('read', 'unread', 'kept'):
                # on the version it was checked on; a sync that changed it since joined the photo in itself (whatsapp_images.joined)
                self.whatsapp_photo_event(row['account_id'], row['source_id'], row.get('version'))
                done += row['status'] != 'kept'
        return done

    def whatsapp_media_live(self, db, account, row, kind, version=None):
        """Right before each step on a photo or voice note (kind 'photo' or 'voice'), and before what it gave is kept:
        its message as stored now (whatsapp_images.live), or None, and the work stops with nothing kept. Its row must
        still be as the step had it (status). Turned off by the switches since: it is dropped (forget). Left out by the
        owner's exclusions or a forgotten person now: the message goes with what came with it (whatsapp_media_out).
        version: the message's version the work began on; another one since means what was asked about may not be
        what is kept, so the work is done again later on what is there then."""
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
        (exclude_sources, as a sync would have left it out) with its photo and voice note (whatsapp_images.media_gone),
        marked left out under the rules as they are (whatsapp_images.suppress): one left out only by what its photo
        said comes back with the next sync, without it, and is not queued again."""
        rules = (getattr(self.store, 'exclusions', None) or {}).get(account_id)
        self.store.exclude_sources(db, account_id, list(source_ids), reason='owner_exclude_rule')
        whatsapp_images.media_gone(db, self.config, account_id, source_ids)
        whatsapp_voice.media_gone(db, account_id, source_ids)
        for source_id in set(source_ids):
            whatsapp_images.suppress(db, account_id, source_id, rules, now())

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
                db.execute('BEGIN IMMEDIATE')
                ids = {r[0] for q in ('SELECT source_id FROM whatsapp_photos WHERE account_id=?', 'SELECT source_id FROM whatsapp_voice_notes WHERE account_id=?')
                       for r in db.execute(q, (account_id,))}
                out = [i for i in ids if (live := whatsapp_images.live(db, account_id, i)) and self.store.left_out(db, account_id, live)]
                if out:
                    self.whatsapp_media_out(db, account_id, out)
                    LOG.info('whatsapp media left out count=%d', len(out))
            seen[account_id] = key

    def whatsapp_photo_fetch(self, account, row):
        """Download one photo read-only and keep it when it is one, if its message still qualifies then
        (whatsapp_media_live): the row as it is now, or None when it gave up or stopped."""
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
            if not self.whatsapp_media_live(db, account, row, 'photo', row.get('version')):
                return None  # changed or left out while it downloaded: nothing kept, no try counted
            if data is None:
                whatsapp_images.failed(db, row, now())
                return None
            mime = whatsapp_images.check(data, said.get('bytes') if isinstance(said, dict) and isinstance(said.get('bytes'), int) else None)
            if not mime:
                whatsapp_images.failed(db, row, now(), gone=True)
                return None
            whatsapp_images.keep(db, self.config, row, data, mime, now())
            return {**row, 'status': 'kept', 'mime': mime, 'size': len(data), 'tries': 0}

    def whatsapp_photo_read(self, account, row, run=openclaw_cli.try_run):
        """Have the Machine's model read one kept photo (whatsapp_photo_models, the first that answers). Its message is
        checked again before each model is asked and before the reading is kept (whatsapp_media_live): changed or left
        out since, the reading is thrown away and no try counted. The run and each try are written before the call and
        closed after it, each in a short transaction of its own, so a fallback and a crash mid-call still show. Raises
        openclaw_cli.SlotBusy when another `openclaw` command runs (background work, whatsapp_images.describe)."""
        try:
            with self.store.connect() as db:
                data, mime = whatsapp_images.data_of(db, self.config, row['id'])
        except (ValueError, OSError, message_seal.SealError):
            # its kept file is missing or can't be opened: a try, as a call that didn't answer (whatsapp_images.failed)
            with self.store.connect() as db:
                status = whatsapp_images.failed(db, row, now())
            return None if status == 'kept' else {**row, 'status': status}
        if run is openclaw_cli.try_run and not openclaw_cli.free():  # no run opened only to find the slot taken
            raise openclaw_cli.SlotBusy('openclaw', 0)
        folder, said, stamp, tried, code = whatsapp_images.private_dir(self.config), None, (None, None), set(), ''
        with self.store.connect() as db:
            run_id = run_stamp.opened(db, self.config, 'photo', now(), self.store.code_version)
        try:
            path = folder / ('photo.' + mime.split('/')[1].replace('jpeg', 'jpg'))
            path.write_bytes(data)
            path.chmod(0o600)
            for asked in self.whatsapp_photo_models():
                if asked in tried:
                    continue
                with self.store.connect() as db:
                    if not self.whatsapp_media_live(db, account, row, 'photo', row.get('version')):
                        code = 'stopped'
                        break
                    attempt = run_stamp.tried(db, run_id, now(), dict(zip(('provider', 'model'), asked.partition('/')[::2])) if asked else None)
                seen, outcome = {}, ('failed', 'no_answer')  # what answered, as OpenClaw says; asked None: its own image routing
                try:
                    said = whatsapp_images.describe(self.config, path, asked, run, seen)
                    outcome = ('ok', '') if said and any(said) else outcome
                except whatsapp_images.SignedOut:
                    outcome = ('failed', 'signed_out')
                    raise
                except openclaw_cli.SlotBusy:
                    outcome = ('failed', 'busy')
                    raise
                finally:
                    with self.store.connect() as db:
                        run_stamp.try_ended(db, run_id, attempt, *outcome[:1], now(), outcome[1], seen)
                    # never asked again: the model asked, and the one OpenClaw's own routing says it ran
                    tried |= {asked, *(['/'.join((seen['provider'], seen['model']))] if seen.get('provider') and seen.get('model') else [])}
                if outcome[0] == 'ok':
                    stamp = (run_id, attempt)
                    break
                said = None
        except whatsapp_images.SignedOut:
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
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')  # kept only if its message and row still qualify as the reading is written
            if code == 'stopped' or (said and not self.whatsapp_media_live(db, account, row, 'photo', row.get('version'))):
                run_stamp.ended(db, run_id, 'failed', now(), 'stopped')  # thrown away, no try counted
                run_stamp.failed(db, run_id, 'stopped')  # on its last try, when that one answered
                return None
            if not said:
                run_stamp.ended(db, run_id, 'failed', now(), 'no_answer')
                return {**row, 'status': whatsapp_images.failed(db, row, now())}
            run_stamp.ended(db, run_id, 'ok', now())
            whatsapp_images.read_done(db, row, said[0], said[1], now(), stamp)
        return {**row, 'status': 'read', 'description': said[0], 'text': said[1]}

    def whatsapp_photo_models(self):
        """The models a photo's read asks, in order, each at most once and only one known to read images
        (models.takes_images). The owner's own image route first when one is set (OpenClaw's
        `agents.defaults.imageModel`: models.image_route), then the background model. Without one: the main sign-in's
        small model (models.small_model, the one the first pass sorts with: GPT-6 Luna on a ChatGPT sign-in, Claude
        Code's Haiku on its route), OpenClaw's own image routing (None), then the background model, or the main model
        on Claude Code's route."""
        import chat_model
        chosen = models.image_route(self.config)
        swap = models.background_model(self.config)
        background = '/'.join(swap) if swap else None
        if chosen:
            order = [*chosen, background]
        else:
            small = models.small_model(self.config)
            main = models.openclaw_model(self.config)
            order = [small[0] if small else None, None, background or (main if main and chat_model.claude_code(self.config, main) else None)]
        found = []
        for ref in order:
            if ref is None and not chosen and None not in found:
                found.append(None)  # OpenClaw's own image routing, once
            elif ref and ref not in found and models.takes_images(self.config, ref):
                found.append(ref)
        return found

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
        text joined its message. Its message is checked first, again after the download and again before the text is
        kept (whatsapp_media_live: the switches, the owner's exclusions, a forgotten person, the same version): changed
        or left out since, it stops there, the text thrown away and nothing charged."""
        with self.store.connect() as db:
            live = self.whatsapp_media_live(db, account, row, 'voice')
        if not live:
            return False  # its message isn't stored (yet), went or is left out: the sweep decides
        event_id, row = live['id'], {**row, 'version': live['version']}
        if run is openclaw_cli.try_run and not openclaw_cli.free():  # no download only to find the slot taken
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
                        text = whatsapp_voice.transcribe(self.config, target, run, seen)
                    except openclaw_cli.SlotBusy:  # never asked: uncounted, no miss, written down on a later step
                        with self.store.connect() as db:
                            whatsapp_voice.not_asked(db, now())
                            run_stamp.try_ended(db, run_id, attempt, 'failed', now(), 'busy')
                            run_stamp.ended(db, run_id, 'failed', now(), 'busy')
                        raise
                    with self.store.connect() as db:
                        run_stamp.try_ended(db, run_id, attempt, 'ok' if text is not None else 'failed', now(), '' if text is not None else 'no_answer', seen)
        finally:
            whatsapp_voice.drop(folder)  # the audio is never kept
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')  # kept only if its message and row still qualify as the text is written
            if text is not None and not self.whatsapp_media_live(db, account, row, 'voice', row['version']):
                run_stamp.ended(db, run_id, 'failed', now(), 'stopped')  # thrown away, nothing charged
                run_stamp.failed(db, run_id, 'stopped')  # on its try, which answered
                return False
            if said is not None and length is None:
                whatsapp_voice.gone(db, row, now())  # not a voice note, too big or too long
                return False
            if text is None:
                # the download or the call didn't work, and nothing says whose fault: the clip backs off, uncharged
                # until another clip is written down after it (whatsapp_voice.missed, heard)
                if length is not None:
                    whatsapp_voice.call_failed(db, now())
                    run_stamp.ended(db, run_id, 'failed', now(), 'no_answer')
                whatsapp_voice.missed(db, row, now())
                return False
            # the text names the call that wrote it down, with the provider OpenClaw says answered (run_stamp.py)
            run_stamp.ended(db, run_id, 'ok', now())
            whatsapp_voice.heard(db, row, event_id, size, length, text, now(), (run_id, attempt))
        LOG.info('whatsapp voice note seconds=%.0f chars=%d', length, len(text))
        self.whatsapp_voice_event(row['account_id'], row['source_id'], row['version'])
        return True
