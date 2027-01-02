"""The bot's worker (docs/slack-bot.md): fetches what this Machine's person wrote to the bot, works it and sends the
replies. The Fleet's loop only says that something waits (Fleet.bot_waiting); everything else is in a thread of its own.

Off (`slack_bot` in config.json, false unless set) nothing is fetched, worked or sent; rows kept from before still go in
their own time."""
import base64
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import logging
import re
import sqlite3
import threading
import time

import i18n
from machine import ai_access, bot, chat_files
from machine.app import ask_connect, chat_reactions, main_chat, owner_turn, sent_files
from machine.bot import jobs, run
from machine.owner_error import OwnerError
from machine.sources import slack_bot
from machine.store import main_chat as chat_lines, proposals
from models import has_model
from machine.fleet import network
from machine import talk_live
import timeutil

LOG = logging.getLogger('personal-assistant')
INFO = b'themachine-bot-job-v1'
JOB_ID = re.compile(r'[A-Za-z0-9_-]{1,80}')
KINDS = ('dm', 'mention', 'followup', 'action', 'reaction')
FETCHED = 10        # jobs per look, the wire's
TRIES = 3           # times a job is started, each after a restart
AT_ONCE = 2         # jobs worked at the same time
BUSY, IDLE = 2, 60  # seconds between two looks while something is under way, and otherwise
RETRY_MAX = 300     # seconds between two tries of a reply, at most
LIMITED_MAX = 3600  # and when the cloud says how long to wait (its day's limit)
TURN_SECONDS = 60
HOUSEKEEPING = 3600
ASKING = ('To-dos that wait for an answer they were asked for in this private chat are listed below. When the message may be that answer and neither it nor the turns before say which one it is for, it is a '
          '"question": ask which one they mean, and that they can answer in the thread under that question. Never start work on it. They wait: ')


def expiry(value):
    """When a job ends, as this database keeps times (UTC), from ISO text or epoch seconds; None when unreadable."""
    try:
        at = dt.datetime.fromtimestamp(value, dt.timezone.utc) if isinstance(value, (int, float)) else dt.datetime.fromisoformat(str(value))
        return jobs.stamp(at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc))
    except (ValueError, OverflowError, OSError):
        return None


class BotApp:
    ACTIONS = {}

    def bot_attach(self):
        """The Fleet's loop tells of waiting messages here (fleet_attach)."""
        self.fleet.bot_waiting = self.bot_waiting

    def bot_can_start(self, connection, sid):
        """Whether do_todo would start this to-do now."""
        try:
            with self.store.connect() as db:
                return bool(self.ai_may_decide(db, connection, str(sid), 'accept'))
        except ValueError:
            return False

    def bot_start(self, connection, sid, decision_id):
        """do_todo for a surface that follows the run itself (machine/bot/run.py, machine/app/telegram_chat.py): the owner's own Do it,
        held to what do_todo may start. The same decision again (after a restart) is a repeat, not a second start."""
        def check(db):
            if not db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                self.ai_may_decide(db, connection, sid, 'accept')
        return self.decide_action('decide', {'suggestion_id': sid, 'choice': 'accept', 'feedback': '', 'decision_id': decision_id}, owner_dashboard=True, check=check)

    def bot_waiting(self, count):
        """Only a note: never any work in the Fleet's own loop."""
        if count and bot.on(self.config):
            self.__dict__['bot_due'] = True
            self.bot_wake().set()

    def bot_wake(self):
        return self.__dict__.setdefault('bot_event', threading.Event())

    def bot_worker(self):
        with self.store.connect() as db:
            jobs.interrupted(db)
        pool = ThreadPoolExecutor(AT_ONCE, thread_name_prefix='bot')
        wake, wait = self.bot_wake(), 1
        while not self.stop.is_set():
            wake.wait(wait)
            wake.clear()
            if self.stop.is_set():
                break
            try:
                wait = BUSY if self.bot_tick(pool) else IDLE
            except Exception as error:  # noqa: BLE001 - the next look tries again
                LOG.error('bot error=%s', type(error).__name__)
                wait = IDLE
        pool.shutdown(wait=False, cancel_futures=True)

    def bot_tick(self, pool=None):
        """One look. True while something is under way. pool None works the jobs here, one by one (tests)."""
        on = bot.on(self.config) and getattr(self, 'fleet', None) is not None
        if time.monotonic() >= self.__dict__.get('bot_tidy_at', 0):
            self.bot_tidy()
            self.__dict__['bot_tidy_at'] = time.monotonic() + HOUSEKEEPING
        if not on:
            return False
        if self.__dict__.pop('bot_due', False):
            self.bot_fetch()
        with self.store.connect() as db:
            jobs.expire(db)
            ready, watched = jobs.ready(db), jobs.watched(db)
        running = self.__dict__.setdefault('bot_running', set())
        for entry in ready:
            if pool is None:
                self.bot_work(entry)
            elif len(running) < AT_ONCE and entry['id'] not in running:
                running.add(entry['id'])
                pool.submit(self.bot_work, entry).add_done_callback(lambda _f, ident=entry['id']: (running.discard(ident), self.bot_wake().set()))
        for entry in watched:
            try:
                if self.bot_member(entry['fleet']) is None:
                    with self.store.connect() as db:
                        jobs.ended(db, entry['id'], jobs.REFUSED)
                else:
                    run.follow(self, entry)
            except Exception as error:  # noqa: BLE001 - one job never holds up the others
                LOG.error('bot follow job=%s error=%s', entry['id'], type(error).__name__)
        self.bot_send()
        with self.store.connect() as db:
            return bool(running or jobs.ready(db) or jobs.watched(db) or jobs.waiting(db) or self.__dict__.get('bot_due'))

    def bot_tidy(self):
        """What is old goes, and what came through a Fleet this Machine left. Read from the directory kept here: no call."""
        fleet = getattr(self, 'fleet', None)
        directory = fleet.meta('directory') if fleet else None
        with self.store.connect() as db:
            jobs.prune(db)
            if fleet is None:
                jobs.keep_only(db, ())
            elif directory is not None:
                jobs.keep_only(db, fleet.fleets())

    def bot_member(self, ref):
        """This Machine's own membership in that Fleet now, or None."""
        group = self.fleet.fleets().get(ref) or {}
        return next((m.get('member_id') for m in group.get('members') or () if m.get('me') and m.get('member_id')), None)

    # ---------------------------------------------------------------- in
    def bot_fetch(self):
        """Takes what waits: opened, checked and kept before it is acked, so a crash in between only brings it again."""
        try:
            found = self.fleet.relay.call('GET', '/bot-jobs', timeout=30) or {}
            taken = [i['id'] for i in (found.get('jobs') or [])[:FETCHED] if isinstance(i, dict) and JOB_ID.fullmatch(str(i.get('id') or '')) and self.bot_take(i)]
            if taken:
                self.fleet.relay.call('POST', '/bot-jobs/ack', {'ids': taken}, timeout=30)
        except (network.Off, network.NetworkUnavailable, OSError, ValueError) as error:
            LOG.info('bot jobs not fetched error=%s', type(error).__name__)
            self.__dict__['bot_due'] = True  # looked again at the next tick

    def bot_take(self, item):
        """Keeps one job. False only when this Machine can't say anything about it (no Fleet, no key)."""
        private = getattr(self.fleet.relay, 'private', None)
        memberships = {ref: self.bot_member(ref) for ref in self.fleet.fleets()}
        memberships = {ref: member for ref, member in memberships.items() if member}
        if not private or not memberships:
            return False
        ident, body, ref = item['id'], None, next(iter(memberships))
        for fleet, member in memberships.items():
            try:
                body = network.nc.open_box(item.get('box'), private, f'{ident}|{fleet}|{member}'.encode(), info=INFO)
                ref = fleet
                break
            except (network.nc.SealError, ValueError, TypeError):
                continue
        why, until = self.bot_refusal(ident, body, ref)
        with self.store.connect() as db:
            if why == 'expired':
                return True
            if not why:
                jobs.add(db, ident, ref, str(body['conversation']), body['kind'], body, until)
                return True
            LOG.warning('bot job refused job=%s why=%s', ident, why)
            if jobs.add(db, ident, ref, '', 'refused', {'text': ''}, jobs.in_seconds(3600)):
                jobs.reply(db, jobs.job(db, ident), 'error', i18n.t('Your Machine can’t take this message. Check the Slack link on your account page.'),
                           final=True, state=jobs.REFUSED)
        return True

    def bot_refusal(self, ident, body, ref):
        """(why this job isn't worked or None, when it ends)."""
        if not isinstance(body, dict):
            return 'not_opened', None
        until = expiry(body.get('expires_at'))
        if body.get('v') != 1 or body.get('id') != ident or body.get('fleet') != ref or body.get('platform') != 'slack' \
                or body.get('kind') not in KINDS or not body.get('conversation') or not until:
            return 'not_valid', until
        if not slack_bot.person_fits(self.config, body.get('tenant'), body.get('person')):
            return 'not_the_owner', until
        return ('expired' if until <= jobs.stamp() else None), until

    # ---------------------------------------------------------------- work
    def bot_work(self, entry):
        with self.store.connect() as db:
            if not jobs.claim(db, entry['id']):
                return
        try:
            why, _until = self.bot_refusal(entry['id'], entry['body'], entry['fleet'])  # it may have waited a while
            if why or self.bot_member(entry['fleet']) is None:
                with self.store.connect() as db:
                    return jobs.ended(db, entry['id'], jobs.EXPIRED if why == 'expired' else jobs.REFUSED)
            if entry['tries'] >= TRIES:
                return self.bot_failed(entry)
            run.work(self, entry)
        except Exception as error:  # noqa: BLE001 - said once, never worked again: part of it may be done
            LOG.error('bot job=%s error=%s', entry['id'], type(error).__name__)
            try:
                self.bot_failed(entry)
            except sqlite3.Error as busy:
                LOG.error('bot job=%s not told error=%s', entry['id'], type(busy).__name__)

    def bot_failed(self, entry):
        run.say(self, entry, i18n.t('Something went wrong on your Machine. Try again.'), kind='error')

    def bot_turn(self, text, main=False, chat=False):
        """One short model turn's reply, or {'message'} with why there is none. main: on the owner's main model, not the
        lighter one background work uses. chat: of the one conversation, on Included AI's better model while Do it is (included_better)."""
        import chat_model
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'ask_model', None)  # a stand-in in the sandbox and tests, as Search's
        if stand_in:
            return stand_in(self.config, text)
        if not has_model(self.config, wait=False):
            return {'message': run.no_model()}
        better = self.included_better() if chat and not main else None
        if main:
            model, thinking = None, chat_model.nearest('low', self.turn_levels(chat_model.resolve(self.config, self.chat_models(read=False))['model']))
        else:
            model, thinking = better or self.search_ask_model()
        try:
            if better:
                return model_service.run(self.config, text, model, thinking, timeout=TURN_SECONDS, purpose='chat')  # always in our own engine (kinds.FOR)
            return model_service.run(self.config, text, model, thinking, timeout=TURN_SECONDS, purpose='bot')
        except help_chat.Unavailable as error:
            from machine.app.search_ask import ask_error
            found = ask_error('read', error)
            return {**found, 'message': (found['reason'] == 'unreachable' and self.why_no_answer(error)) or found['message']}

    # ---------------------------------------------------------------- the private chat with it, as part of Chat (machine/app/main_chat.py)
    def bot_line(self, entry, read=()):
        """A message in the private chat with the bot as a line of the one conversation, when that is on. Never one from a channel or a thread
        with others."""
        body = entry['body']
        if entry['kind'] != 'dm' or (body.get('place') or {}).get('type') not in (None, 'dm') or not main_chat.on(self.config):
            return None
        return main_chat.elsewhere(self, 'slack', entry['id'], str(body.get('text') or '').strip(), files=[name for name, _ in entry.get('sent') or ()], read=read, fleet=entry['fleet'], team=body.get('tenant'))

    def bot_said(self, entry, words, read=()):
        """An answer that needed no model. Gives the reaction that goes in its place, or None."""
        line = self.bot_line(entry, read)
        react = chat_reactions.thanks(self, [line], line['text'], 'slack') if line and entry['body'].get('reacts') is True else None
        if line:
            main_chat.finish(self, [line], words, react=react)
        return react and chat_reactions.for_slack(entry, react)

    def bot_reacted(self, entry):
        """Their reaction on something the bot said to them."""
        return chat_reactions.in_slack(self, entry)

    def bot_in_chat(self, entry, line):
        """The same turn as in the app. Its words go to both; its to-do is followed here as any other (run.follow)."""
        body = entry['body']
        entry['verdict'] = 'chat'
        with self.store.connect() as db:
            jobs.decided(db, entry['id'], 'chat', body)
            card, here = self.bot_about(db, entry, line)
        try:
            with run.looking(self, entry):
                found = main_chat.respond(self, [line], line['text'], entry.get('sent') or [], list(body.get('read') or ()), surface='slack', about=card and card['id'], here=here,
                                          reacts=body.get('reacts') is True)
        except OwnerError as error:
            found = {'problem': str(error)}
        if found.get('problem'):
            main_chat.came_to(self, line, found['problem'])
            return run.say(self, entry, found['problem'], kind='error')
        tell, words = found.pop('tell', None), found['words']
        words = words if words or tell else owner_turn.under_way(False)
        main_chat.finish(self, [line], **{**found, 'words': words})
        self.bot_told(entry, tell, words, found, card)

    def bot_went_on(self, ident, words, found):
        """The answer to a question that waited for a source (ask_connect), once that is there and while its job is open."""
        with self.store.connect() as db:
            entry = jobs.job(db, ident)
        if entry and entry['state'] == jobs.NEEDS:
            self.bot_told(entry, None, words or owner_turn.under_way(False), found)
            self.bot_wake().set()

    def bot_told(self, entry, tell, words, found, card=None):
        body = entry['body']
        if found.get('connect'):  # its job stays open: the answer goes there too, once the source is there
            offer = ask_connect.button(self, entry['id'])
            with self.store.connect() as db:
                jobs.reply(db, entry, 'answer', words + (f'\n{offer[0]}: {offer[1]}' if offer else ''))
                jobs.needs(db, entry['id'])
            return None
        if found.get('state') != 'working':
            return run.say(self, entry, tell or words, react=chat_reactions.for_slack(entry, found['react']) if found.get('react') else None)
        if card and card['id'] == found['sid']:
            body['alone'] = bool(card['alone'])  # work asked for privately in a channel stays so: what is written there next is told them alone too
        with self.store.connect() as db:
            jobs.tied(db, entry, found['sid'])
            jobs.reply(db, entry, 'status', words, stop=True)
            jobs.watch(db, entry['id'])

    def bot_about(self, db, entry, line):
        """(the to-do a message in the private chat is about, where Slack or a waiting question says so, and what the model is told). A reply in a
        thread is about that thread's to-do. Else the one that waits for an answer there: Chat itself doesn't know work asked for in a channel.
        With more than one, or once the chat went on about another to-do, there is no guess."""
        if entry['body'].get('quoted') and (card := run.open_card(db, entry)):
            return card, []
        waiting = run.asking(db, entry)
        if len(waiting) == 1 and not chat_lines.moved_on(db, line['id'], waiting[0]['at'], waiting[0]['id']):
            return waiting[0], []
        return None, [ASKING + ' | '.join(ai_access.untrusted(f"{w['title'][:120]}: {w['asks'][:200]}", 'messages') for w in waiting)] if waiting else []

    def bot_files(self, entry):
        """[(name, bytes, what it says)] of the files that came with a message, each asked of the cloud while its job is open. OwnerError: why not."""
        attached = [f for f in entry['body'].get('attached') or () if isinstance(f, dict)][:chat_files.MAX_FILES]
        out = []
        for f in attached:
            name = chat_files.plain_name(f.get('name')) or 'file'
            sent_files.fits(f.get('size'))
            try:
                data = base64.b64decode(self.fleet.relay.call('POST', '/bot-file', {'job': entry['id'], 'ref': f.get('ref')}, timeout=60)['data'], validate=True)
            except (network.Off, network.NetworkUnavailable, network.NetworkNotPaired, OSError, ValueError, KeyError, TypeError) as error:
                LOG.info('bot file not read job=%s error=%s code=%s', entry['id'], type(error).__name__, getattr(error, 'code', None))
                raise sent_files.NotRead(i18n.t('I couldn’t get that file from Slack. Try again in a minute.')) from None
            out.append((name, data, sent_files.words(self, name, data, str(entry['body'].get('text') or ''))))
        return out

    # ---------------------------------------------------------------- out
    def bot_send(self):
        """What waits in the outbox, each job's replies in order. The cloud takes a (job, seq) once, so one that may
        have arrived is simply sent again."""
        with self.store.connect() as db:
            rows = jobs.due(db)
        for row in rows:
            body = jobs.reply_body(row)
            shown = body.pop('shown', None) or []
            gone, wait, posted, went = False, 0, False, None
            try:
                went = self.fleet.relay.call('POST', '/bot-reply', body, timeout=30)
                posted = True
            except network.Limited as error:
                wait = max(5, min(LIMITED_MAX, int(error.retry_after or 0)))
            except (network.Off, network.NetworkUnavailable, network.NetworkNotPaired, OSError) as error:
                LOG.info('bot reply waits job=%s error=%s', row['job_id'], type(error).__name__)
                wait = min(RETRY_MAX, 2 ** min(row['tries'] + 1, 10))
            except ValueError as error:
                code = getattr(error, 'code', None)
                gone = code == 410
                LOG.info('bot reply not taken job=%s code=%s', row['job_id'], code)
            with self.store.connect() as db:
                if wait:
                    jobs.later(db, row, wait)
                elif gone:
                    jobs.ended(db, row['job_id'], jobs.GONE)
                else:
                    jobs.sent(db, row)
                if body.get('react') and not wait and (went or {}).get('why') != 'reacted':
                    chat_reactions.not_in_slack(db, row['job_id'], body['react'], body['text'])
                if posted and shown and row['suggestion_id']:  # in Slack now: what the owner's yes there may send
                    at = int(timeutil.clock().timestamp() * 1000)
                    for revision, digest in shown:
                        talk_live.saw(db, row['suggestion_id'], revision, digest, at, proposals.presented(db, row['suggestion_id'], revision), 'draft_on_slack')
