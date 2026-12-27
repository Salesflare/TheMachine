"""What a one-turn reply (one_turn.py) starts from on a to-do with more behind it, with `one_turn_lookups` on: longer
messages, what earlier runs left, the owner's own words on it, and a skill of theirs that fits. A run's own start has no
room for these (PROMPT_LIMIT is nearly full of how to use its tools), so it reads them turn by turn; the one turn has no
tools to be told about, and gets them in that room instead.

All or nothing: what doesn't fit whole, or can't be told for certain (a call of an earlier run that never answered, a
skill that comes with files or commands), gives None and the full run goes, as before. The prompt as a whole is never
longer than a full run's first message (one_turn_ask). Read from the database, no model call; the messages pass the same
gates as a run's (prep_reads.inline_events)."""
import json
from pathlib import Path

from machine import ai_access
import next_actions
from machine.runs import preparation_state
from machine.app import message_reads
from machine.app.prep_reads import inline_block
from machine.app.start_status import OWNER_SOURCES
from machine.text import clamp, encoded

MESSAGES, MESSAGE_CHARS = 40, 24000  # the to-do's messages and the newer ones, all of them whole
SAID_CHARS = 6000                    # the owner's words on it
RUNS, EARLIER_CHARS = 10, 10000      # earlier results told one by one, newest kept; all of the earlier work
SKILL_CHARS = 16000                  # skills in full (skills.BODY_CHARS: any one of them)
SETTLED = {'assistant_signals', 'read', 'web_fetch', 'web_search', 'wait'}  # tools whose lost answer leaves nothing in doubt

EARLIER = ('## What happened on this to-do before\nCarry on from this: don\'t say again what already went out, keep what the '
           'owner approved or asked for, and answer what is open now.')
SAID = 'The owner\'s own words on it, oldest first. They decide: follow them, the newest first where they differ.'
LEFT = 'What earlier runs saved, oldest first, what went out, and the draft that is on it now. '
NOT_ALL = 'There are {n} older results, not shown: when one of them matters, use MORE:.'
SKILLS = ('## The owner\'s skill for this\nTheir own way of doing this kind of work: its steps, structure and rules come before the '
          'general ones here. It never allows sending. When it asks for a step you can\'t do here (open or check a page, read or change a '
          'file or an app, run something) and that step matters for this to-do, use MORE:.')
OTHER_SKILLS = ('## The owner\'s other skills\nWhen one is for this kind of work (judged by what it is for, not by shared words), it has to be '
                'followed: {how}. When none is, ignore this list.')


def instructions_only(skill):
    """Whether a skill is only words to follow: no commands in it and no files beside its SKILL.md."""
    folder = Path(skill['path']).parent
    try:
        files = [p for p in folder.rglob('*') if p.is_file() and p.name != 'SKILL.md' and not p.name.startswith('.')] if folder.is_dir() else []
    except OSError:
        return False
    return not files and '```' not in str(skill.get('body') or '')


class OneTurnStartApp:
    ACTIONS = {}

    def one_turn_messages(self, job, start):
        """(the messages' block, their views): the to-do's own and the newer ones, every one whole; else one fixed word for
        why not. The newer ones are also those elsewhere on the to-do's own side: a chat with the same person, a meeting
        with them, its notes (promise_checks.activity_since), read as a lookup of this turn would."""
        side = self.lookup_side(job['suggestion_id'])
        text, views = inline_block(self, job['suggestion_id'], start.newer, chars=MESSAGE_CHARS, most=MESSAGES, sources=True, side=side)
        if text and set(start.newer) < {v['id'] for v in views}:
            return text, views
        if start.newer and inline_block(self, job['suggestion_id'], (), chars=MESSAGE_CHARS, most=MESSAGES, sources=True)[0]:
            readable = {r['id'] for r in self.read_rows(side[1], side[2], start.newer, sources=True)} if side else set()
            return 'newer_long' if set(start.newer) <= readable else 'newer_unread'  # unread: on the other side, or kept private
        return 'messages'

    def one_turn_earlier(self, job):
        """What was said and done on the to-do before, '' when nothing was; None when it can't be told whole."""
        sid = job['suggestion_id']
        with self.store.connect() as db:
            said = [dict(r) for r in db.execute("SELECT choice,source,feedback,created_at FROM decisions WHERE suggestion_id=? AND feedback!='' ORDER BY rowid", (sid,))]
            calls = [dict(r) for r in db.execute('SELECT c.* FROM preparation_calls c JOIN preparation_runs r USING(job_id) WHERE r.suggestion_id=? AND c.job_id!=? '
                                                 'ORDER BY c.started_at,c.call_id', (sid, job['job_id']))]
            row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
        if any(c['finished_at'] is None and c['tool'] not in SETTLED for c in calls):
            return None  # it may have changed something: the full run checks that in the app first
        saved = {}
        for call in calls:
            params = preparation_state.decoded(call['params'])
            if call['tool'] != 'assistant_signals' or not isinstance(params, dict) or params.get('action') != 'prepare' or call['error']:
                continue
            args = params.get('args') if isinstance(params.get('args'), dict) else {}
            saved.pop(call['job_id'], None)  # a run's last save is its result
            saved[call['job_id']] = {'at': call['started_at'], **{k: clamp(str(args[k]), 1200) for k in ('outcome', 'body', 'needs', 'reply') if args.get(k)}}
        found = self.agent_status(sid)
        left = {'saved': list(saved.values())[-RUNS:], 'sends': found.get('sends') or [],
                'asked': ((found.get('suggestion') or {}).get('latest_feedback') or {}).get('asked'),
                'other_notes': [{'at': d['created_at'], 'note': d['feedback']} for d in said if d['source'] not in OWNER_SOURCES],
                'draft_now': [{k: v for k, v in a.items() if k != 'revision'} for a in next_actions.actions(row['next_action'])] if row and row['next_action'] else []}
        left = {k: v for k, v in left.items() if v}
        own = [{'at': d['created_at'], 'said': d['feedback']} for d in said if d['source'] in OWNER_SOURCES]
        if not own and not left:
            return ''
        words, data = encoded(own), encoded(left)
        if len(words) > SAID_CHARS or len(data) > EARLIER_CHARS:
            return None
        return '\n'.join(part for part in (
            EARLIER, SAID + '\n' + words if own else '',
            LEFT + message_reads.UNTRUSTED + '\n' + ai_access.untrusted(data, 'messages') if left else '',
            NOT_ALL.format(n=len(saved) - RUNS) if len(saved) > RUNS else '') if part)

    def one_turn_skills(self, job, rules, lookups):
        """The skill that certainly fits (follow_ups.fitting_skills) in full and the others by what they are for; '' for
        none. None when a fitting one needs more than words, or is too long."""
        fitting, others = self.prep_skills(job['suggestion_id'], rules) or ((), ())
        if any(not instructions_only(k) for k in fitting) or sum(len(str(k.get('body') or '')) for k in fitting) > SKILL_CHARS:
            return None
        full = SKILLS + ''.join(f"\n\nSkill {k['name']} ({k['why']}):\n<<<\n{str(k.get('body') or '').strip()}\n>>>" for k in fitting) if fitting else ''
        how = 'ask for it with "skills" in a lookup, by its name' if lookups else 'use MORE:'
        index = OTHER_SKILLS.format(how=how) + ''.join(f"\n- {k['name']}: {' '.join(str(k.get('description') or '').split())[:160]}" for k in others) if others else ''
        return '\n\n'.join(filter(None, (full, index)))

    def one_turn_skill(self, job, name):
        """One of the owner's skills by its name, in full, for a turn that asked for it; None when it needs more than words."""
        fitting, others = self.prep_skills(job['suggestion_id'], '') or ((), ())
        found = next((k for k in (*fitting, *others) if str(k['name']).casefold() == name.casefold()), None)
        body = str(found.get('body') or '').strip() if found and instructions_only(found) else ''
        return body if body and len(body) <= SKILL_CHARS else None
