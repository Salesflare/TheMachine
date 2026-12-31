"""A picture added to New to-do is read once by the Machine's model (flag `screenshot_todos`; machine/ai/picture_todo.py): the form
puts the to-do it asks for in its empty field, with a next step and Do it under it. Adding never waits for it: an answer that comes after fills
the to-do in (picture_late). A mixin of assistant.App (APP_MIXINS).

A reading lives in memory for an hour, never in the database: what is kept of it is the to-do's own text. After a restart a to-do
is as it is without the flag."""
import base64
import binascii
import logging
import threading
import time

import i18n
import timeutil
from machine import chat_files, feature_flags, message_seal, openclaw_cli
from machine.ai import photo_reading, picture_todo
from machine.owner_error import OwnerError
from machine.runs import run_stamp
from machine.sources import enrichment, whatsapp_images
from machine.store.facts import suggestion_scope
from timeutil import now

LOG = logging.getLogger('personal-assistant')
FLAG = 'screenshot_todos'
WAIT_SECONDS = 20   # one question of the form's; it asks again while the picture is being read
KEPT_SECONDS = 3600
AT_ONCE = 2         # pictures read side by side
MODEL_SECONDS = 30   # one model, before the next is asked: somebody looks at the form
SMALL_BYTES = 2_000_000


def smaller(sent):
    """The form's smaller copy of a picture (base64), or None: then the file itself is read."""
    try:
        data = base64.b64decode(sent, validate=True) if isinstance(sent, str) else b''
    except (binascii.Error, ValueError):
        return None
    return data if len(data) <= SMALL_BYTES and enrichment.image_type(data) else None


class PictureReadsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'picture_read': 'picture_read_action'}

    def picture_state(self):
        state = self.__dict__.get('_picture_reads')
        return state or self.__dict__.setdefault('_picture_reads', {'reads': {}, 'lock': threading.Lock(), 'room': threading.Semaphore(AT_ONCE)})

    def picture_read_action(self, name, args, owner_dashboard=False):
        """What the picture `id` of the form `draft` looks like: {'state': 'ready', what, title, next, date, area}, 'reading'
        (ask again) or 'none' (nothing to suggest, with what it is when that is known; or no model could read it now)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner does this, on the dashboard')
        if not feature_flags.on(self.config, FLAG):
            return {'state': 'none'}
        with self.store.connect() as db:
            row = next(iter(chat_files.check(db, 'new:' + str(args.get('draft')), [args.get('id')])), None)
        if not row or not row['mime'].startswith('image/'):
            return {'state': 'none'}
        read = self.picture_start(row['id'], smaller(args.get('small')))
        read['done'].wait(WAIT_SECONDS)
        if not read['done'].is_set():
            return {'state': 'reading'}
        said = read['said']
        return {'state': 'ready', **{k: said[k] for k in ('what', 'title', 'next', 'date', 'area')}} if said else {'state': 'none', **({'what': read['what']} if read['what'] else {})}

    def picture_start(self, file_id, small=None):
        """The one reading of this picture: begun now, or the one there is. small: a smaller copy the form made of it, which a model
        reads in a third of the time; the file itself stays as it was added."""
        state = self.picture_state()
        with state['lock']:
            for old in [k for k, r in state['reads'].items() if time.monotonic() - r['at'] > KEPT_SECONDS]:
                del state['reads'][old]
            if file_id in state['reads']:
                return state['reads'][file_id]
            read = state['reads'][file_id] = {'at': time.monotonic(), 'done': threading.Event(), 'said': None, 'what': '', 'todo': None}
        threading.Thread(target=self.picture_work, args=(file_id, read, small), name='picture-read', daemon=True).start()
        return read

    def picture_work(self, file_id, read, small=None):
        said = None
        try:
            with self.picture_state()['room']:
                said = self.picture_ask(file_id, small, read)
        except Exception as error:  # noqa: BLE001 - the to-do stays as it is without a reading
            LOG.warning('picture not read error=%s', type(error).__name__)
        with self.picture_state()['lock']:
            read['said'] = said
            read['done'].set()
            todo = read['todo']
        if said and todo:
            self.picture_late(file_id, todo, said)

    def picture_ask(self, file_id, small=None, read=None):
        """Ask the models that read photos (whatsapp_photo_models), the first that answers: what it said, or None. A
        press of the owner's, so it only waits for a used up plan."""
        if self.background_pause(owner=True):
            return None
        with self.store.connect() as db:
            data, mime, _ = chat_files.read(db, self.config, file_id)
        if small:
            data, mime = small, enrichment.image_type(small)
        today = timeutil.clock().date()
        text = picture_todo.prompt(today, i18n.language_name())
        with self.store.connect() as db:
            run_id = run_stamp.opened(db, self.config, 'photo', now(), self.store.code_version)
        said, folder = None, whatsapp_images.private_dir(self.config)
        try:
            path = folder / ('picture.' + mime.split('/')[1].replace('jpeg', 'jpg'))
            path.write_bytes(data)
            path.chmod(0o600)
            for model in self.whatsapp_photo_models(asked=True):
                with self.store.connect() as db:
                    attempt = run_stamp.tried(db, run_id, now(), dict(zip(('provider', 'model'), model.split('/', 1))) if model else None)
                seen = {}
                try:
                    answer = photo_reading.said(self.config, path, model, openclaw_cli.run, seen, text, thinking='off', asked=True, timeout=MODEL_SECONDS)
                except (photo_reading.SignedOut, openclaw_cli.SlotBusy):
                    answer = None
                seen.pop('failed', None)
                with self.store.connect() as db:
                    run_stamp.try_ended(db, run_id, attempt, 'ok' if answer else 'failed', now(), '' if answer else 'no_answer', seen)
                if answer:
                    said = picture_todo.parse(answer, today)
                    if read is not None and not said:
                        read['what'] = picture_todo.seen(answer)
                    break
            else:
                answer = None
        finally:
            whatsapp_images.drop(folder)
        with self.store.connect() as db:
            run_stamp.ended(db, run_id, 'ok' if answer else 'failed', now(), '' if answer else 'no_answer')
        if said and said['area'] and not any(suggestion_scope([a['id']], self.config.get('accounts', [])) == said['area']
                                             for a in self.config.get('accounts', [])):
            said['area'] = None  # nothing of that side is connected
        return said

    def picture_of(self, files):
        """(file id, what was read of it so far or None) of the first picture among a new to-do's files, being read from
        now on when it wasn't (a to-do added from the robot's box); (None, None) without one."""
        if not files or not feature_flags.on(self.config, FLAG):
            return None, None
        with self.store.connect() as db:
            file_id = next((str(i) for i in files if (row := db.execute('SELECT mime FROM chat_files WHERE id=?', (str(i),)).fetchone())
                            and row['mime'].startswith('image/')), None)
        return (file_id, self.picture_start(file_id)['said']) if file_id else (None, None)

    def picture_added(self, file_id, suggestion_id, had):
        """The to-do with this picture is made. had: what it was made with; an answer since, or still to come, fills it in."""
        if not file_id:
            return
        read = self.picture_start(file_id)
        with self.picture_state()['lock']:
            read['todo'] = suggestion_id
            said = read['said'] if read['done'].is_set() and not had else None
        if said:
            self.picture_late(file_id, suggestion_id, said)

    def picture_late(self, file_id, suggestion_id, said):
        try:
            self.store.picture_fill(suggestion_id, file_id, said['title'], picture_todo.body(said), said['date'], picture_todo.for_review(said))
        except (OSError, ValueError, message_seal.SealError) as error:
            LOG.warning('picture came late error=%s', type(error).__name__)
