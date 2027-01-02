"""What follows from a change, the App's part (machine/routines/consequences.py).
A mixin of App (machine/main.py, APP_MIXINS).

consequences_step, about every ten minutes: plain code reads what changed in the last days and what that touches (a process of its own that only
reads). What is new is looked into, one change at a time and in a thread, as a look takes minutes: consequence_look gives the lines, the
gate (finding_gate) says whether it is worth a to-do, and findings.show makes it. Nothing touched: no model, no to-do, nothing kept but that it
was seen. The same booking that changes again is the same to-do with new lines, while it is open.

What was seen is one value of finding_state: {a change's key: {'mark' (what it was like then), 'at', 'days' (when it was looked into), 'finding',
'was' (before all of it), 'about' (what it is known by when it is told again, same_change.noted), 'as' (the key of the change it was before), 'over' (when
another took its place),
'other', 'of' and 'now' (the message of the other side, its matter and its times,
for a matter that crosses Work and Personal: only matters.annotate shows it, to the owner), 'left' ('gate' while the gate or the room for it is still to come), 'tries'}}."""
import datetime as dt
import hashlib
import json
import logging
import threading
import uuid

import models
import timeutil
from machine import kinds, steps_apart
from machine.learning import private_apart
from machine.owner_error import OwnerError
from machine.routines import consequence_look, counts_on, finding_gate, opportunities, said_changes, same_change
from machine.routines.consequences import FLAG, utc
from machine.store import events as event_store, findings, matters

LOG = logging.getLogger('personal-assistant')
DAYS = said_changes.DAYS  # a change is looked for this long after it was said: its mail may be read later than it came in
READ_DAYS = 7  # how long a message with nothing in it stays with the rest; longer than DAYS, or it would be read again
KEEP_DAYS = 120
LOOKS_A_DAY, LOOKS = 3, 12  # of one matter
TRIES = 2            # of a look that gave no answer, then plain code says it
SOON = dt.timedelta(hours=48)  # due this soon: it may notify


def mark(change):
    """What a change is like: another time, or something more that no longer fits, makes it news again."""
    sure = sorted(str(r.get('ref') or r.get('id')) for r in change['rows'] if r['sure'])
    return hashlib.sha256(json.dumps([change['kind'], change['now'], sure]).encode()).hexdigest()[:12]


class ConsequencesApp:
    ACTIONS = {'matter_line': 'matter_line'}

    def matter_line(self, name, args, owner_dashboard):
        """Not needed on one line of a to-do, a question on it answered, or that taken back (matters.answer)."""
        if not owner_dashboard:
            raise OwnerError('The owner picks this on the dashboard')
        sid, part, to = args.get('suggestion_id'), args.get('part'), args.get('to')
        out = matters.answer(self, sid, part, to, args.get('pick'))
        if to == 'waiting':  # a question they answered with what should happen: that line is prepared now, as with Ask for changes
            self.store.decide(sid, 'other', out.pop('said'), 'line:' + uuid.uuid4().hex, 'dashboard')
        return out

    # --- its turn -------------------------------------------------------------------------------------------------------------------------

    def consequences_step(self):
        """Its turn, about every ten minutes while `consequences` is on (machine/routines/finding_steps.py)."""
        going = getattr(self, '_consequences_thread', None)
        if going and going.is_alive():
            return
        change = self.consequences_next()
        unread = self.__dict__.pop('_consequences_unread', None)
        if change or unread:
            self._consequences_thread = threading.Thread(target=self.consequences_go if change else self.consequences_read, args=(change or unread,), name='consequences', daemon=True)
            self._consequences_thread.start()

    def consequences_next(self):
        """The change to look into now, or None. Closes the to-dos of which every line is settled on the way."""
        now = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for sid in matters.unsettled(db):
                matters.settle(db, sid)
            on = findings.state(db, FLAG, 'on')
            if not on:  # only what changes from now on
                findings.set_state(db, FLAG, 'on', now.isoformat())
                return None
            seen = self._seen(db)
        told = {k: v['was'] for k, v in seen.items() if v.get('finding') and v.get('was')}
        for v in seen.values():  # a ride that only has a to-do on the other side is followed for that one
            if v.get('of') and v.get('finding') and v.get('was'):
                told.setdefault(v['of'], v['was'])
        since = max(utc(on), now - dt.timedelta(days=DAYS)).isoformat()
        found = steps_apart.finder(self.store, FLAG, self.config, since, str(timeutil.local_tz()), told)
        self._consequences_unread = (found or {}).get('unread')
        today = now.date().isoformat()
        for change in (found or {}).get('changes') or ():
            was = seen.get(change['key']) or {}
            days = was.get('days') or []
            if was.get('over', '') >= change['at'] or was.get('mark') == mark(change) and was.get('left') != 'gate' and not self._retold(change, was):
                continue
            if was.get('left') != 'gate' and (days.count(today) >= LOOKS_A_DAY or len(days) >= LOOKS):
                continue
            return change
        return None

    def consequences_read(self, unread):
        """The small model reads what may say that something changed (said_changes.py), until the day's share of the purse is used (said_changes.day_room).
        Kept is only where in a message that stands. Gives how many were read."""
        small, messages = models.small_model(self.config), unread['messages']
        if not small and not getattr(self, 'finding_model', None):
            return 0
        text, model, today = said_changes.prompt(messages), small[0] if small else None, timeutil.clock().date()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            day = json.loads(findings.state(db, FLAG, 'reading') or '{}')
            if day.get('day') != today.isoformat():
                left = findings.left(db, self.config)
                day = {'day': today.isoformat(), 'room': None if left == float('inf') else said_changes.day_room(left, today), 'spent': 0, 'tokens': 0}
            if said_changes.over(day):
                return 0
            most = len(text) // 4, finding_gate.TOKENS_OUT
            self._read_cost(db, day, most, model)  # before it is asked: what fails is no reason to ask all day
        said, used, why = finding_gate.turn(self, text, model)
        if why:
            return 0
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self._read_cost(db, day, (used[0] - most[0], used[1] - most[1]), model)
        answer = opportunities.answers(said)
        if said_changes.found(answer) is None:
            return 0
        read = said_changes.parse(answer, messages)
        if (rest := said_changes.again(answer, read, messages)) and not said_changes.over(day):
            text = said_changes.prompt(rest)
            again, used, why = finding_gate.turn(self, text, model)
            if not why:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    self._read_cost(db, day, used, model)
                read = said_changes.both(read, said_changes.parse(opportunities.answers(again), rest))
        now = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            kept = json.loads(findings.state(db, FLAG, 'said') or '{}')
            kept |= {str(k): {**v, 'at': now.isoformat()} for k, v in read.items()}
            until, lately = ((now - dt.timedelta(days=n)).isoformat() for n in (KEEP_DAYS, READ_DAYS))
            if old := [k for k, v in kept.items() if not v['changes'] and v['at'] < lately]:  # nothing in it: only that it was read, apart, as this is written with every reading
                before = {k: v for k, v in json.loads(findings.state(db, FLAG, 'read') or '{}').items() if k >= until[:10]}
                for k in old:
                    before.setdefault(kept.pop(k)['at'][:10], []).append(int(k))
                findings.set_state(db, FLAG, 'read', json.dumps(before))
            findings.set_state(db, FLAG, 'said', json.dumps({k: v for k, v in kept.items() if v['at'] >= until}))
        LOG.info('consequences read=%d changes=%d', len(read), sum(len(v['changes']) for v in read.values()))
        return len(read)

    def _read_cost(self, db, day, tokens, model):
        day.update(spent=round(day['spent'] + findings._dollars(self.config, *tokens, model), 6), tokens=day['tokens'] + sum(tokens))
        findings.set_state(db, FLAG, 'reading', json.dumps(day))

    def _seen(self, db):
        return json.loads(findings.state(db, FLAG, 'seen') or '{}')

    def _see(self, change, **more):
        """Keeps how far this change is."""
        now = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            seen = self._seen(db)
            old = seen.get(change['key']) or {}
            seen[change['key']] = {**old, **more, 'at': now.isoformat()}
            until = (now - dt.timedelta(days=KEEP_DAYS)).isoformat()
            findings.set_state(db, FLAG, 'seen', json.dumps({k: v for k, v in seen.items() if v['at'] >= until}))

    @staticmethod
    def _retold(change, was):
        """Whether another message says the same since there is a to-do of it: it may add something."""
        return bool(was.get('finding') and was.get('about') and change['kind'].startswith('said_') and not change.get('apart') and change['event_id'] not in was['about']['told'])

    # --- one change -----------------------------------------------------------------------------------------------------------------------

    def consequences_go(self, change):
        """Looks into one change, and makes or renews its to-do. Gives what became of it, for the log and the tests."""
        try:
            out = self._consequences(change)
        except Exception as error:  # noqa: BLE001 - the thread has nobody to tell; tried again with the next turn
            LOG.warning('consequences error=%s', type(error).__name__)
            return 'error'
        LOG.info('consequences kind=%s rows=%d %s', change['kind'], len(change['rows']), out)
        return out

    def _consequences(self, change):
        sure = {**change, 'rows': [r for r in change['rows'] if not r.get('loose')]}
        with self.store.connect() as db:
            seen = self._seen(db)
            was = seen.get(change['key']) or {}
            sid, had = self._there(db, was['finding']) if was.get('finding') else (None, [])
            if sid and matters.busy(db, sid):
                return 'busy'
            waits = was.get('left') == 'gate' and was.get('mark') == mark(change)
            known = any(x['state'] == 'sent' for x in had)  # somebody got the time it was
            if not sid and not waits and (change['rows'] or known) and findings.room(db, FLAG, timeutil.now()) < 1 and not same_change.of(db, sure, seen)[0]:
                return 'room'
        new, about, there = mark(change), same_change.noted(change, was.get('about') if was.get('finding') else None), None
        if waits and not sid:
            return self._shown(change, was['finding'])
        if counts_on.asks(change):
            named = self._counting(change)
            if named is None:  # asked again with the next turn, TRIES times; then only what code is sure of
                if (was.get('tries') or 0) + 1 < TRIES:
                    self._see(change, tries=(was.get('tries') or 0) + 1)
                    return 'no answer'
                named = [r for r in change['rows'] if not r.get('loose')]
            there = next((r['ref'].partition(':')[2] for r in named if r.get('known')), None)
            all_of, change = change, {**change, 'rows': [r for r in named if not r.get('known')]}
        else:
            all_of = change
        # Told again, or changed once more in other words: the to-do that is there is the place for it
        again = {'mark': new, 'days': [*(was.get('days') or []), timeutil.clock().date().isoformat()][-LOOKS:], 'tries': 0, 'left': None}
        if was.get('finding') and was.get('mark') == new:
            return self._told_again(change, change['key'], was, again, about)
        joined = None
        if not was.get('finding'):
            with self.store.connect() as db:
                joined, how = same_change.of(db, change, seen, there)
            if joined and how == 'told':
                return self._told_again(change, joined, seen[joined], again, about)
            if joined:
                old, joined = joined, self._taken_over(change, joined, seen[joined])
                if joined == 'busy':
                    return joined
                if joined:
                    was = {**seen[old], 'days': was.get('days'), 'tries': was.get('tries'), 'left': None}
                    about = same_change.noted(change, {**was['about'], 'rows': [*was['about']['rows'], *about['rows']]})
                    with self.store.connect() as db:
                        sid, had = self._there(db, was['finding'])
                    known = any(x['state'] == 'sent' for x in had)
            if not sid:
                change = {**change, 'rows': self._new_here(change, change['rows'])}
        if sid and counts_on.asks(all_of):  # who has a line there still counts on it, whether or not it was named now
            there, here = {x['ref'] for x in had if x['state'] not in ('skipped', 'done')}, {same_change.ref(r) for r in change['rows']}
            told = (was.get('about') or {}).get('told', ())  # and who told it before doesn't
            change = {**change, 'rows': [r for r in [*change['rows'], *(r for r in all_of['rows'] if same_change.ref(r) in there - here)] if r.get('id') not in told]}
        # Moved back before anything went out: nothing to look into, the to-do closes
        got = self._look(change, had, was) if change['rows'] or known else (*consequence_look.heading(change), [])
        if isinstance(got, str):
            return got
        title, lead, lines = got
        if joined and sid and not lines:  # somebody else's words don't take away what still waits for the owner
            lines = self._kept_lines(was['finding'])
        today = timeutil.clock().date().isoformat()
        kept = {**({'other': change['other'], 'of': change['of'], 'now': change['now']} if change.get('apart') else {}), 'mark': new, 'days': [*(was.get('days') or []), today][-LOOKS:], 'tries': 0, 'left': None}
        if sid:
            self._again(change, was['finding'], sid, title, lead, lines)
            self._see(change, **kept, about=about, **({'finding': was['finding'], 'was': was.get('was') or change['was'], 'as': joined} if joined else {}))
            if joined:  # what it said before is over: only what changes after this one is news
                self._see({'key': joined}, over=change['at'])
            return 'again'
        if not lines:
            self._see(change, **kept)
            return 'nothing'
        says = change['event_id'], change['words']
        if change['kind'] == 'event_canceled':  # it is gone from the calendar, so it rests on what was there for it
            says = next(((r['id'], r['words']) for r in change['rows'] if r.get('id') and r.get('words')), says)
        quote = next((x.strip()[:300] for x in says[1].split('\n') if len(x.strip()) >= 12), says[1].strip()[:300])
        clash = {r.get('ref') or f"{r['what']}:{r['id']}" for r in change['rows'] if r.get('clash')}
        known = consequence_look.known(change, lines, title)
        judged, left = consequence_look.judged(change, lines, known, lead)
        known = f'{left} more lines have no room here. {known}' if left and known else known
        text = {'clash': any(x['sure'] and x['ref'] in clash for x in lines), 'title': title, 'why': lead, 'step': '; '.join(x['step'] for x in lines if x['step'])[:400], 'line': title, 'reason': 'changed', 'known': known, 'mine': {'title': title, 'why': lead}, 'judged': judged,
                'quotes': [{'event_id': says[0], 'quote': quote}]}
        # On the other side its own day: when the flight leaves would say something too
        first = (consequence_look._at(change['rows'][0]) if change.get('apart') and change['rows'] else (change['now'] or change['was'])['start'] or '')[:10] or None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            made = findings.add(db, FLAG, change['kind'], said_changes.side(change['area']), text, list(dict.fromkeys([*self._evidence(db, change, lines, f'{title} {lead}'), says[0]])), 3, True, matter=joined or was.get('finding') and was.get('as') or change['key'], due=first)
            if made:
                findings.keep_parts(db, made, self._parts(change, lines))
        if not made:
            self._see(change, **kept)
            return 'rests'
        self._see(change, **{**kept, 'finding': made, 'was': was.get('was') or change['was'], 'left': 'gate', 'about': about, **({'as': joined} if joined else {})})
        if joined:
            self._see({'key': joined}, over=change['at'])
        return self._shown(change, made)

    def _kept_lines(self, finding):
        """The lines of its to-do that are open, as they are."""
        with self.store.connect() as db:
            rows = db.execute("SELECT id,text,sure,event_id,ref FROM finding_parts WHERE finding_id=? AND state='open' ORDER BY n", (finding,)).fetchall()
        return [{'id': r['id'], 'sure': r['sure'] == 'certain', 'event_id': r['event_id'], 'ref': r['ref'], **json.loads(r['text'] or '{}')} for r in rows]

    @staticmethod
    def _there(db, finding):
        """Its open to-do and its own lines: another change of the same conversation may have lines on that one too."""
        sid, lines = matters.of_finding(db, finding)
        own = {r[0] for r in db.execute('SELECT id FROM finding_parts WHERE finding_id=?', (finding,))}
        return sid, [x for x in lines if x['id'] in own]

    def _taken_over(self, change, key, there):
        """The key of the change this one goes on from, 'busy' while something of its to-do is on its way, or None when nobody saw it yet: then its finding
        goes, as it is out of date, and this one is looked into as any other."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            sid, _ = matters.of_finding(db, there['finding'])
            if sid and matters.busy(db, sid):
                return 'busy'
            if db.execute('SELECT state FROM findings WHERE id=?', (there['finding'],)).fetchone()[0] not in ('found', 'waiting'):
                return key
            findings.looked(db, there['finding'], False, reason='moved')
        self._see({'key': key}, over=change['at'], left=None)
        return None

    def _told_again(self, change, key, there, kept, about):
        """The same news once more: what it adds becomes a line of the to-do that is there. Nothing when the owner dealt with that one. key: of the change
        it is, there: what was kept of that."""
        with self.store.connect() as db:
            sid, had = matters.of_finding(db, there['finding'])
            state = (db.execute('SELECT state FROM findings WHERE id=?', (there['finding'],)).fetchone() or ['gone'])[0]
            if sid and matters.busy(db, sid):
                return 'busy'
            rows = same_change.new_rows(db, change, there['about'], there['finding'])[:max(0, consequence_look.LINES - len(had))] if sid and there.get('about') else []
        if not sid and state in ('found', 'waiting'):  # it goes first
            return self._shown(change, there['finding'])
        lines = []
        if rows:
            got = self._look({**change, 'rows': rows}, (), there)
            if isinstance(got, str):
                return got
            lines = [{**x, 'id': None} for x in got[2] if x['ref'] not in {h['ref'] for h in had}][:consequence_look.LINES - len(had)]
        if lines:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if matters.of_finding(db, there['finding'])[0] != sid or matters.busy(db, sid):
                    return 'busy'
                old = [{'id': r['id'], 'text': json.loads(r['text'] or '{}'), 'sure': r['sure'], 'event_id': r['event_id'], 'ref': r['ref']} for r in db.execute('SELECT * FROM finding_parts WHERE finding_id=? ORDER BY n', (there['finding'],))]
                findings.keep_parts(db, there['finding'], [*old, *self._parts(change, lines)])
                row = db.execute('SELECT title,body,event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
                self.store.suggest(f"change:{there['finding']}:{change['event_id']}", row['title'], row['body'], list(dict.fromkeys([*json.loads(row['event_ids'] or '[]'), *self._evidence(db, change, lines)])), match=True, card_id=sid, quiet=True,
                                   ahead=any(x['sure'] for x in lines), _db=db)
        if there.get('about'):
            self._see({'key': key}, about={**there['about'], 'told': sorted({*there['about']['told'], *about['told']}), 'rows': sorted({*there['about']['rows'], *about['rows']})})
        self._see(change, **kept, **({} if key == change['key'] else {'as': key}))
        return 'added' if lines else 'told'

    def _new_here(self, change, rows):
        """Without what a to-do about another change of the same message has: "Paul is ill" and "the text comes later" are one to who waits for it."""
        with self.store.connect() as db:
            there = {r[0] for r in db.execute("SELECT p.event_id FROM finding_events e JOIN findings f ON f.id=e.finding_id JOIN finding_parts p ON p.finding_id=f.id WHERE e.event_id=? AND f.maker=? AND f.state<>'dropped'", (change['event_id'], FLAG))} - {None}
        return [r for r in rows if r.get('id') not in there]

    def _counting(self, change):
        """The rows that count on what somebody said changed, by the small model (counts_on.py), or None without an answer. It only gives their numbers."""
        small = None if change.get('apart') else models.small_model(self.config)
        if not change.get('apart') and not small and not getattr(self, 'finding_model', None):
            return [r for r in change['rows'] if not r.get('loose')]
        said, _, why = finding_gate.turn(self, counts_on.prompt(change, timeutil.clock(timeutil.local_tz()).strftime('%A, %Y-%m-%d')), small[0] if small else None)
        named = None if why else counts_on.kept(opportunities.answers(said), change)
        LOG.info('consequences asked=%d counting=%s', len(change['rows']), 'none' if named is None else len(named))
        return named

    def _look(self, change, had, was):
        """(title, lead, lines), or why not now. On the other side code says it all: a model might tell what it runs into."""
        if change.get('apart') or consequence_look.only_asks(change) or consequence_look.waits(change):
            return consequence_look.lines(change, None, had=had)
        got = self.finding_ask(said_changes.side(change['area']), consequence_look.prompt(change, had, timeutil.clock(timeutil.local_tz()).strftime('%A, %Y-%m-%d')), consequence_look.SCHEMA)
        if got['reason'] in ('waits', 'purse'):
            return got['reason']
        if not got['ok'] and got['reason'] != 'no_engine' and (was.get('tries') or 0) + 1 < TRIES:
            self._see(change, tries=(was.get('tries') or 0) + 1)
            return got['reason']
        return consequence_look.lines(change, got['answer'] if got['ok'] else None, lambda event_id: self._words(change, event_id), had)

    def _words(self, change, event_id):
        """A message the look found itself, as its words; None when it isn't of this area or may not be read today."""
        with self.store.connect() as db:
            row = db.execute('SELECT id,account_id,kind,title,body,metadata,side FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
            if not row or row['kind'] in kinds.BROWSING or row['side'] not in (None, said_changes.side(change['area'])) or event_store.message_check(db, self.config, said_changes.side(change['area']))(row):
                return None
            return f"{row['title'] or ''}\n{row['body'] or ''}"

    def _evidence(self, db, change, lines, heading=''):
        """The messages a to-do rests on. heading: a day in it that only a message without a line gives needs that one too."""
        said = {x['event_id'] for x in lines if x['event_id']}
        whose = {consequence_look._address(r['who']) for r in change['rows'] if r.get('id') in said} - {''}  # a line for somebody rests on all they wrote about it
        ids = [change['event_id'], *(change.get('with') or ()), *(x['event_id'] for x in lines if x['event_id']), *(r['after_id'] for r in change['rows'] if r.get('id') in said and r.get('after_id')), *(r['id'] for r in change['rows'] if r.get('id') and consequence_look._address(r['who']) in whose)]
        days = opportunities.dates_in(heading) - opportunities.dates_in(' '.join([change['words'], *(r['words'] for r in change['rows'] if r.get('id') in ids)]))
        ids += [r['id'] for r in change['rows'] if r.get('id') and days & opportunities.dates_in(r['words'])][:1]
        here = {r[0] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND (side IS NULL OR side=?) AND id IN (SELECT value FROM json_each(?))', (said_changes.side(change['area']), json.dumps(ids)))}
        return [i for i in dict.fromkeys(ids) if i in here]

    def _parts(self, change, lines):
        return [{'id': x['id'], 'text': {'text': x['text'], 'step': x['step'], **({'apart': True, 'name': x.get('name') or ''} if change.get('apart') else {}), **({'picks': x['picks']} if x.get('picks') else {})}, 'sure': 'certain' if x['sure'] else 'maybe', 'event_id': x['event_id'], 'ref': x['ref']} for x in lines]

    def _shown(self, change, finding):
        """Through the gate and onto a to-do; what has to wait is taken up with the next turn."""
        with self.store.connect() as db:
            row = db.execute('SELECT state,text FROM findings WHERE id=?', (finding,)).fetchone()
            ahead = bool(db.execute("SELECT 1 FROM finding_parts WHERE finding_id=? AND sure='certain' AND state='open'", (finding,)).fetchone())  # only questions: nothing to prepare yet
        if not row or row['state'] not in ('found', 'waiting') or not row['text']:
            self._see(change, left=None)
            return 'gone'
        kept = json.loads(row['text'])
        mine = kept['mine']
        if row['state'] == 'found':
            # Two stored times that overlap need no judge, who doesn't see them. All that code checks there stays (_proven)
            said = self._proven(finding) if kept.get('clash') else finding_gate.passes(self, finding, words={**mine, **kept['judged']})
            if not said['ok']:
                if said['reason'] not in ('purse', 'waits', 'model', 'moved'):
                    self._see(change, left=None)
                return 'gate ' + said['reason']
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.looked(db, finding, True, said['value'], True, text={**mine, 'step': ''})  # the to-do says what changed, its lines what to do
        begins = utc((change['now'] or change['was'])['start'])
        sid = findings.show(self, finding, f'change:{finding}:{mark(change)}', quiet=not begins or begins - timeutil.clock() > SOON, ahead=ahead)
        if not sid:
            with self.store.connect() as db:
                if (db.execute('SELECT state FROM findings WHERE id=?', (finding,)).fetchone() or ['gone'])[0] != 'waiting':
                    self._see(change, left=None)
            return 'room'
        self._see(change, left=None)
        with self.store.connect() as db:
            if change.get('apart'):  # kept off the shared Graph, team learnings and every example, as one with a private matter
                private_apart.given(db, f'todo:{sid}')
            started = matters.busy(db, sid)
        if ahead and not started:  # it joined a to-do that was there: its lines are prepared on that one
            self._prepare(sid)
        return 'shown'

    def _proven(self, finding):
        """The gate without its judges: its messages are there, of one area, say what is quoted, and the day is still to come."""
        with self.store.connect() as db:
            found, why = finding_gate.gather(db, self.finding_since, finding)  # reads far: never while others wait to write
        if not found and why != 'gone':
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.looked(db, finding, False, reason=why)
        return {'ok': bool(found), 'value': 3, 'reason': why}

    def _prepare(self, sid):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self.store.start_ahead(db, sid, 'ahead:' + uuid.uuid4().hex)

    def _again(self, change, finding, sid, title, lead, lines):
        """The same matter changed again: the to-do gets its new words and lines, and what wasn't sent is prepared again."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.keep_parts(db, finding, self._parts(change, lines))
            matters.stale(self.store, db, sid)
            if not matters.settle(db, sid, emptied=True):
                ids = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()[0] or '[]')
                self.store.suggest(f'change:{finding}:{mark(change)}', title, lead, list(dict.fromkeys([*self._evidence(db, change, lines), *ids])), match=True, card_id=sid, quiet=True,
                                   ahead=any(x['sure'] for x in lines), _db=db)
