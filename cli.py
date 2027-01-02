#!/usr/bin/env python3
"""Command line for The Machine's personal assistant.

Reads tasks, evidence, sources and review history from the running service,
can save a preparation for an accepted task, runs a first-run preview review and drafts USER.md
lines from your own messages (profile, shown before saving). Sets up
sources (connect) and checks the whole setup (doctor). Owner decisions (accept, snooze,
done, dismiss, feedback) stay with the dashboard and Telegram (optional); the service
refuses them from here.
"""
import argparse
import contextlib
import datetime as dt
import importlib.util
import json
import sqlite3
import os
import sys
import textwrap
import time
import urllib.error
import urllib.request
from pathlib import Path

if __name__ == '__main__':
    from machine import own_place
    own_place.enter(sys.argv)  # before anything reads where its files are

_spec = importlib.util.spec_from_file_location('assistant', Path(__file__).resolve().with_name('assistant.py'))
assistant = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(assistant)
_spec = importlib.util.spec_from_file_location('onboarding', Path(__file__).resolve().with_name('onboarding.py'))
onboarding = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(onboarding)
onboarding._assistant = assistant
from machine.ai import reach as ai_reach  # noqa: E402
from machine.setup import google_pair  # noqa: E402
from machine import notify  # noqa: E402
from machine.sources import office_files  # noqa: E402
from machine.fleet import pairing  # noqa: E402
from machine.setup import service  # noqa: E402
from machine.setup import support  # noqa: E402
from machine import openclaw_cli, openclaw_off, openclaw_use, services, todo_states
from machine.cards import looks_done, waits_on_others
from machine.dashboard_link import dashboard_link
from machine.runs import activity, going, todo_worth
from machine.web import local_sign_in, passkey
import timeutil

_spec = importlib.util.spec_from_file_location('machine.export.moving', Path(__file__).resolve().parent / 'machine/export/moving.py')
moving = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(moving)

TZ = assistant.local_tz()
GROUPS = {
    'outstanding': todo_states.OPEN_NOT_SNOOZED,
    'later': (todo_states.SNOOZED,),
    'done': todo_states.CLOSED,
}
LABELS = {'pending': 'Needs you', 'accepted': 'Accepted', 'instructions': 'Changes requested',
          'prepared': 'Prepared', 'snoozed': 'Later', 'completed': 'Done', 'rejected': 'Not needed'}


def state_label(task):
    """A task's state as the dashboard says it: a prepared one with nothing ready, only a need of yours, is Needs you;
    one that looks done or waits on others says so (machine/cards.py, the dashboard's own rule)."""
    if looks_done(task):
        return 'Looks done'
    if waits_on_others(task):
        return 'Waiting on others'
    return LABELS['pending'] if task.get('needs_owner') else LABELS.get(task['status'], task['status'])


def group_of(task):
    """Where the dashboard lists a task: one that looks done is in Done / dismissed, still open (looks_done)."""
    return next((g for g in ('done', 'later') if task['status'] in GROUPS[g]), 'done' if looks_done(task) else 'outstanding')


class CliError(Exception):
    pass


def setup_failed(error):
    """A SetupError in a terminal: its words and fix, then its code on a line of its own (for developers: Microsoft's
    no_lasting_access, declined and expired read alike otherwise)."""
    return CliError(error.message + (f'\n  fix: {error.fix}' if error.fix else '') + (f'\n  code: {error.code}' if error.code else ''))


def load_config(path):
    global TZ
    try:
        config = json.loads(Path(path).read_text())
        if config.get('timezone'):
            TZ = timeutil.zone(config['timezone'])
        assistant.locale_prefs.configure(config)
        openclaw_cli.closed, openclaw_cli.gateway = openclaw_off.on(config), config
        openclaw_use.start(config)
        return config
    except OSError as error:
        raise CliError(f'Cannot read config {path}: {error.strerror}') from None


def call(config, action, args=None, upload=False):
    if action in assistant.OWNER_ACTIONS:
        raise CliError('Owner decisions and feedback come from Telegram or the dashboard, not the CLI.')
    if action in ('events', 'related') and os.environ.get('ASSISTANT_RUN'):  # asked in a to-do's own shell (machine/engine/tools/commands.py)
        args = {**(args or {}), '_in_run': os.environ['ASSISTANT_RUN']}
    request = urllib.request.Request(
        f"http://127.0.0.1:{config['port']}/api/action",
        data=json.dumps({'action': action, 'args': args or {}}).encode(),
        headers={'Authorization': 'Bearer ' + assistant.credential(config, 'api-token'),
                 'Content-Type': 'application/json', 'X-Assistant-Client': 'local-cli',
                 **({'X-Upload': upload if isinstance(upload, str) else 'skill-import'} if upload else {})})
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        try:
            message = json.loads(error.read()).get('error')
        except ValueError:
            message = None
        raise CliError(message or f'Service answered HTTP {error.code}') from None
    except urllib.error.URLError:
        raise CliError('The assistant service is not reachable. Check: assistant service status') from None


def local(value):
    """Sat, Oct 24 14:05 (or Sat 24 Oct 2:05 PM: the owner's region and time format, locale_prefs)."""
    if not value:
        return '-'
    try:
        t = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00')).astimezone(TZ)
        return assistant.locale_prefs.day_text(t) + ' ' + assistant.locale_prefs.clock_text(t)
    except ValueError:
        return str(value)


def loads(value, default):
    if isinstance(value, str):
        try:
            return json.loads(value)
        except ValueError:
            return default
    return value if value is not None else default


def find_task(status, task_id):
    matches = [s for s in status['suggestions'] if s['id'].startswith(task_id)]
    if not matches:
        raise CliError(f'No task with id {task_id}. List them with: assistant tasks --all')
    if len(matches) > 1:
        raise CliError(f'Id {task_id} is ambiguous: ' + ', '.join(s['id'] for s in matches))
    return matches[0]


def out_json(value):
    print(json.dumps(value, indent=2, ensure_ascii=False))


def wrap(text, indent='    '):
    return '\n'.join(textwrap.fill(line, 100, initial_indent=indent, subsequent_indent=indent) if line.strip() else ''
                     for line in str(text).splitlines())


def evidence_for(config, task):
    ids = loads(task.get('event_ids'), [])
    accounts = loads(task.get('account_ids'), [])
    if not ids:
        return []
    configured = [a['id'] for a in config['accounts']]
    return call(config, 'events', {'account_ids': [a for a in accounts if a in configured] or configured,
                                   'event_ids': ids, 'limit': max(len(ids), 1), 'full': True})


def print_event(event, full=False):
    meta = loads(event.get('metadata'), {})
    who = meta.get('sender_display') or meta.get('from') or ''
    print(f"  [{event['id']}] {local(event['occurred_at'])} · {event['account_id']} · {event['kind']}" + (f' · {who}' if who else ''))
    print(f"    {event.get('title') or '(no title)'}")
    if meta.get('source_url'):
        print(f"    {meta['source_url']}")
    body = event.get('body') or ''
    if not full and len(body) > 1500:
        body = body[:1500] + f'\n… ({len(event["body"])} characters; use --full for all)'
    print(wrap(body))


def cmd_tasks(config, args):
    status = call(config, 'status', {'full': True})
    groups = ['outstanding', 'later', 'done'] if args.all else [g for g in ('outstanding', 'later', 'done') if getattr(args, g)] or ['outstanding']
    tasks = sorted((s for s in status['suggestions'] if group_of(s) in groups), key=lambda s: s['created_at'], reverse=True)
    if args.json:
        return out_json(tasks)
    if not tasks:
        print('No tasks in ' + ', '.join(groups) + '.')
        return
    for group in groups:
        rows = [s for s in tasks if group_of(s) == group]
        if not rows:
            continue
        print(f'{group.capitalize()} ({len(rows)})')
        for s in rows:
            extra = f" until {local(s['snoozed_until'])}" if s.get('snoozed_until') else ''
            print(f"  {s['id']}  {state_label(s)}{extra} · {local(s['created_at'])}")
            print(f"    {s['title']}")
        print()


def cmd_promises(config, args):
    promises = call(config, 'status', {'full': True}).get('promises', [])
    promises = [p for p in promises if args.all or p['state'] in ('open', 'card')]
    if args.json:
        return out_json(promises)
    if not promises:
        print('No open promises.' if not args.all else 'No promises in the last two weeks.')
        return
    for direction, heading in (('mine', 'You promised'), ('theirs', 'Promised to you')):
        rows = [p for p in promises if p['direction'] == direction]
        if not rows:
            continue
        print(f'{heading} ({len(rows)})')
        for p in rows:
            due = f" · due {assistant.locale_prefs.day_text(dt.date.fromisoformat(p['due']))}" if p['due'] else ''
            state = {'card': ' · to-do out', 'kept': ' · kept', 'dropped': ' · dropped', 'answered': ' · they wrote again'}.get(p['state'], '')
            print(f"  #{p['id']}  {p['who']}: {p['what']}{due}{state}")
            print(f"    said {local(p['made_at'])}" + (f" · {p['note']}" if p.get('note') and p['state'] != 'open' else ''))
        print()


def cmd_show(config, args):
    status = call(config, 'status', {'full': True})
    task = find_task(status, args.id)
    decisions = [d for d in status['decisions'] if d['suggestion_id'] == task['id']]
    evidence = [] if args.no_evidence else evidence_for(config, task)
    if args.json:
        return out_json({'task': task, 'decisions': decisions, 'evidence': evidence})
    print(f"{task['title']}\n  {task['id']} · {state_label(task)} · created {local(task['created_at'])}"
          + (f" · until {local(task['snoozed_until'])}" if task.get('snoozed_until') else ''))
    if task.get('needs_owner'):
        print(f"  Needs you: {task['needs_owner']}")
    print(f"  Accounts: {', '.join(loads(task.get('account_ids'), []))}\n")
    print(wrap(task['body'], '  '))
    if task.get('latest_feedback'):
        print('\nYou asked:\n' + wrap(task['latest_feedback'], '  '))
    if decisions:
        print('\nDecisions (recent):')
        for d in sorted(decisions, key=lambda d: d['created_at']):
            print(f"  {local(d['created_at'])} {d['choice']} via {d['source']}" + (f": {d['feedback']}" if d.get('feedback') else ''))
    if evidence:
        print(f'\nEvidence ({len(evidence)}):')
        for event in evidence:
            print_event(event, args.full)
            print()


def cmd_search(config, args):
    accounts = args.account or [a['id'] for a in config['accounts']]
    events = call(config, 'events', {'account_ids': accounts, 'query': args.query, 'limit': args.limit, 'full': True})
    if args.json:
        return out_json(events)
    if not events:
        print('Nothing found.')
    for event in events:
        print_event(event, args.full)
        print()


def cmd_events(config, args):
    request = {'account_ids': args.account, 'limit': args.limit, 'full': True}
    if args.ids:
        request['event_ids'] = [int(i) for i in args.ids.split(',') if i.strip()]
        request['limit'] = max(args.limit, len(request['event_ids']))
    if args.query:
        request['query'] = args.query
    events = call(config, 'events', request)
    if args.json:
        return out_json(events)
    for event in events:
        print_event(event, args.full)
        print()


def cmd_attachment(config, args):
    if args.open:
        return out_json(call(config, 'mail_attachment', {'open': str(Path(args.open).expanduser().resolve()), 'job_id': args.job}))
    request = {'event_id': args.event} if args.event is not None else {'account_id': args.account, 'message_id': args.message}
    if args.save:
        request.update(save=args.save, job_id=args.job)
    result = call(config, 'mail_attachment', request)
    if args.json or args.save:
        return out_json(result)
    for a in result['attachments']:
        print(f"{a['name']}  ({a['mime']}, {a['size']:,} bytes, id {a['id']})" + (f" - {a['note']}" if a.get('note') else ''))
    if not result['attachments']:
        print('No attachments.')


def cmd_doc(config, args):
    if (args.event is None) == (args.file is None):
        raise SystemExit('Give --event or --file')
    result = call(config, 'doc_text', {'job_id': args.job, **({'event_id': args.event} if args.event is not None else {'file_id': args.file}),
                                      **({'range': args.range} if args.range else {})})
    if args.json:
        return out_json(result)
    print(f"{result.get('title') or 'Untitled document'}" + (f"  {result['url']}" if result.get('url') else ''))
    print()
    print(result.get('text') or '')
    if result.get('note') or result.get('truncated'):
        print(f"\n[{result.get('note') or 'cut: the doc is longer'}]")


def cmd_note_find(config, args):
    result = call(config, 'note_find', {'words': args.words, 'job_id': args.job})
    if args.json:
        return out_json(result)
    print(result.get('note') or '')
    for n in result.get('notes') or []:
        print(f"\nnote {n['id']} · {n['name']}" + (f" · in {n['folder']}" if n.get('folder') else '') + f" · changed {str(n['changed'])[:10]}")
        print(n['text'])
    if result.get('pages'):
        print('\n' + result.get('pages_note', ''))
    for d in result.get('pages') or []:
        print(f"page {d['title']} · file {d['file_id']}" + (f" · changed {str(d['changed'])[:10]}" if d.get('changed') else ''))
    for error in result.get('errors') or []:
        print(error)
    if not result.get('notes') and not result.get('pages'):
        print('No notes found.')


def cmd_note(config, args):
    result = call(config, 'note_read', {'id': args.id, 'job_id': args.job})
    if args.json:
        return out_json(result)
    n = result['note']
    print(result.get('about') or '')
    print(f"\nnote {n['id']} · {n['name']}" + (f" · in {n['folder']}" if n.get('folder') else '') + f" · changed {str(n['changed'])[:10]}\n")
    print(n['text'])


def cmd_doc_find(config, args):
    result = call(config, 'doc_find', {'words': args.words, 'job_id': args.job})
    if args.json:
        return out_json(result)
    for d in result.get('docs') or []:
        print(f"{d.get('title') or 'Untitled document'}  ({d['type'] + ', ' if d.get('type') else ''}file {d['file_id']}, {d['account_id']})" + (f"  {d['url']}" if d.get('url') else ''))
    if not result.get('docs'):
        print('No docs found.')
    for error in result.get('errors') or []:
        print(error)


def cmd_doc_draft(config, args):
    """Check a doc write for this preparation: an edit's doc as it is now, or the draft as the owner will see it."""
    action = None
    if args.changes or args.body:
        def read(path):
            return sys.stdin.read() if path == '-' else Path(path).read_text()
        if args.body:
            action = {'kind': 'doc_write', 'op': 'create', 'account_id': args.account, 'title': args.title, 'body': read(args.body)}
        else:
            changes = json.loads(read(args.changes))
            action = {'kind': 'doc_write', 'op': 'edit', 'changes': changes.get('changes') if isinstance(changes, dict) else changes}
    result = call(config, 'doc_write_draft', {'job_id': args.job, 'event_id': args.event, 'file_id': args.file, 'next_action': action})
    if args.json:
        return out_json(result)
    if 'paragraphs' in result:
        print(f"{result.get('title') or 'Untitled document'}  version {result['version']}" + (f"  {result['url']}" if result.get('url') else ''))
        for p in result['paragraphs']:
            look = ' '.join(x for x in (p.get('style') if p.get('style') not in (None, 'p') else '', 'list' if p.get('list') else '') if x)
            print(f"\n[{p['n']}]{'' if p['editable'] else ' (not editable here)'}{f' ({look})' if look else ''} {p['text']}")
        return
    print(result['preview'])
    print('\nnext_action:')
    print(json.dumps(result['next_action'], ensure_ascii=False))


def cmd_sources(config, args):
    connectors = call(config, 'status', {'full': True})['connectors']
    if args.json:
        return out_json(connectors)
    for c in connectors:
        state = 'ERROR ' + str(c['error']) if c.get('error') else 'ok'
        print(f"  {c['id']:<26} {c.get('service', ''):<11} {state:<10} last sync {local(c.get('last_success'))} · "
              f"{c.get('signals_24h', 0)} in 24h · {c.get('pending', 0)} not checked · {c.get('failures_24h', 0)} failures in 24h")


def cmd_reviews(config, args):
    status = call(config, 'status', {'full': True})
    analyses = sorted(status['analyses'], key=lambda a: a['started_at'], reverse=True)[:args.limit]
    runs = status.get('review_runs',[])[:args.limit]
    if args.json:
        return out_json({'review_health': status['review_health'], 'analyses': analyses, 'runs':runs})
    health = status['review_health']
    run = health.get('worker') or {}
    state = ('waiting for Gateway recovery; retry ' + local(run.get('retry_at'))) if run.get('status') == 'recovering' else \
            ('running since ' + local(run['started_at'])) if run.get('status') in ('starting', 'running') else \
            (f"last run {run['status']} at {local(run.get('finished_at'))}" if run else 'no run yet')
    aside = f" ({health['set_aside']} set aside)" if health.get('set_aside') else ''
    print(f"Backlog: {health.get('pending')} of {health.get('total')} signals not checked{aside}. "
          f"Last check saved {local(health.get('last_completed'))}. Check worker: {state}.\n")
    for a in analyses:
        print(f"  {local(a['started_at'])} {a['status']:<10} {len(loads(a['items'], []))} signals · {a.get('summary') or ''}"[:160])
    if runs:
        print('\nRecent runs:')
        for r in runs:
            outcome = f"{r['checked_count']} signal versions saved" if r.get('review_saved') else f"{r.get('pending_count',0)} still waiting" if r.get('pending_count') else 'no waiting signals from this run'
            error = r.get('error') or r.get('last_error')
            phase = r.get('error_phase') or r.get('last_error_phase')
            print(f"  {local(r['started_at'])} {r['status']} · {outcome} · {r.get('duration_seconds',0)}s"+
                  (f" · {error} ({phase or 'runtime'})" if error else ''))


def cmd_feedback(config, args):
    status = call(config, 'status', {'full': True})
    titles = {s['id']: s['title'] for s in status['suggestions']}
    decisions = sorted(status['decisions'], key=lambda d: d['created_at'], reverse=True)[:args.limit]
    if args.json:
        return out_json(decisions)
    for d in decisions:
        print(f"  {local(d['created_at'])} {d['choice']:<9} via {d['source']:<9} {titles.get(d['suggestion_id'], d['suggestion_id'])}"
              + (f"\n      “{d['feedback']}”" if d.get('feedback') else ''))


def cmd_prepare(config, args):
    body = args.body if args.body is not None else (sys.stdin.read() if args.file == '-' else Path(args.file).read_text())
    task = find_task(call(config, 'status', {'full': True}), args.id)
    result = call(config, 'prepare', {'suggestion_id': task['id'], 'body': body.strip(),
                                   **({'next_action':json.loads(Path(args.next_action).read_text())} if args.next_action else {})})
    if args.json:
        return out_json(result)
    print(f"Saved as Prepared: {task['title']}. The to-do in Telegram is updated and you'll get one notification.")


PREVIEW_POLL = 10


def dashboard_url(config):
    return dashboard_link(config) or None


def preview_cards(status, run):
    # Cards this preview saved: shown only (delivery 'previewed'), created during the run.
    shown = {d['suggestion_id'] for d in status.get('deliveries', []) if d['status'] == 'previewed'}
    return sorted((s for s in status['suggestions'] if s['id'] in shown and s['created_at'] >= run['started_at']), key=lambda s: s['created_at'])


def preview_progress(run, cards):
    elapsed = int((timeutil.clock() - dt.datetime.fromisoformat(run['started_at'])).total_seconds())
    phase = {'starting': 'starting the check', 'recovering': 'your AI is not answering; waiting for it'}.get(
        run['status'], f"checking {run['claimed_count']} signals" if run.get('claimed_count') else 'your agent is reading the signals')
    return f"  {elapsed // 60}m {elapsed % 60:02d}s · {phase} · {len(cards)} suggestion{'s' if len(cards) != 1 else ''} so far"


OLDER_WHY = {'you': 'you stopped it', 'undone': 'what it learned was removed', 'tokens': 'it used the tokens these messages take', 'refused': 'the model refused', 'price': 'it reached the price you set',
             'failed': 'three passes in a row failed', 'all_read': 'all of them are read'}


def cmd_learn(config, args):
    """More of the owner's own older messages, read once for what they say about them (machine/learning/learn_older.py). Counts only."""
    steps = [name for name in ('status', 'stop', 'undo', 'estimate') if getattr(args, name)] + ['start'] * (args.messages is not None or args.most is not None)
    if len(steps) > 1:
        raise CliError('Choose one: --messages, --most, --estimate, --status, --stop or --undo')
    chats = args.source == 'ai-chats'
    if args.messages is not None and chats or (args.most is not None or args.estimate) and not chats:
        raise CliError('--messages is for your messages; --most and --estimate go with --source ai-chats')
    found = call(config, 'learn_older', {'do': steps[0] if steps else 'status', 'messages': args.messages, 'source': args.source, 'most': args.most})
    if args.json:
        return out_json(found)
    if e := found.get('estimate'):
        return print(f"{e['turns']} messages of yours in {e['chats']} chats are new. About {e['tokens_in']} tokens in and {e['tokens_out']} out"
                     f" on {e['model']}: ${e['dollars']:.2f} at list price. Nothing was sent.")
    if gone := found.get('undone'):
        print(f"Removed {gone['removed']}, brought back {gone['back']} it had ended"
              + (f", left {gone['joined']} joined with what you said elsewhere" if gone['joined'] else '') + '.')
    o = found['older']
    if o['state'] == 'never':
        return print('Nothing read yet. Start: assistant learn older ' + ('--source ai-chats --most 1' if chats else '--messages 1000'))
    print({'running': 'Reading in the background', 'done': 'Done', 'stopped': 'Stopped'}[o['state']] + (f": {OLDER_WHY.get(o['why'], o['why'])}" if o['why'] else '')
          + (f". Next pass from {local(o['next'])}" if o['next'] else '') + '.')
    if o.get('waits'):
        print('It waits: the part of Included AI for learning is used for now. It goes on by itself.')
    print(f"Messages read: {o['read']}" + (f", {o['left']} to go" if o['left'] is not None else '' if chats else ', the rest is chosen at the first pass'))
    if o['chosen']:
        print('Chosen: ' + ', '.join(f"{n} {name.replace('_', '-')}" for name, n in o['chosen'].items())
              + f". From {o['chats']} chats: " + ', '.join(f'{year} {n}' for year, n in o['years'].items()))
    print(f"Facts kept: {o['kept']}" + (f" ({o['still_kept']} still there)" if o['still_kept'] != o['kept'] else '') + ', '
          + ', '.join(f'{name} {n}' for name, n in o['kinds'].items()))
    print(f"Known already: {o['known']}")
    print(f"Tokens: {o['tokens_in']} in, {o['tokens_out']} out" + (' (partly a guess)' if o['tokens_guessed'] else '') + (f" on {o['model']}" if o['model'] else '')
          + (f", ${o['dollars']:.2f} at list price" if 'dollars' in o else ''))


def cmd_check(config, args):
    """Check now: every source reads now and a check of what came in starts (machine/todos/check_now.py). --wait follows it."""
    found = call(config, 'check_now')
    view = found.get('check') or {}
    while args.wait and view.get('phase'):
        time.sleep(3)
        view = call(config, 'check_now', {'status': True}).get('check') or {}
    if args.json:
        return out_json({'started': found.get('started'), 'check': view})
    if view.get('phase'):
        print(('Checking now: reading every source, then a check of what came in.' if found.get('started') else
               'A check is running already.') + ' See it on the To-dos page.')
    elif view.get('ended'):
        new = view.get('found')
        print(f"Checked at {local(view['ended'])}." + (f" {new} new to-do{'' if new == 1 else 's'}." if new else ' Nothing new.'))
    if view.get('waiting'):
        print(f"{view['waiting']} new. Next check: " + ('soon.' if view.get('soon') or not view.get('next_review') else f"by {local(view['next_review'])}."))


def cmd_preview(config, args):
    started = call(config, 'preview_review')
    if not args.json:
        print('A preview is already running; following it.' if started.get('attached') else
              f"Checking {started['signals']} signals from the last {assistant.PREVIEW_DAYS} days with your AI"
              + (f" ({started['waiting']} are waiting; the rest are checked once activated)" if started['waiting'] > started['signals'] else '') + '.')
        print('Nothing is sent to Telegram and nothing is done in your accounts. This usually takes a few minutes.\n')
    settings = config.get('review_worker') or {}
    # The service stops a run after timeout + outage grace; wait a little longer for its verdict.
    deadline = time.monotonic() + settings.get('timeout_seconds', 1500) + settings.get('outage_grace_seconds', 600) + 120
    tty, last = sys.stdout.isatty() and not args.json, None
    try:
        while True:
            status = call(config, 'status', {'full': True})
            run = next((r for r in status.get('review_runs', []) if r['run_id'] == started['run_id']), None)
            if not run:
                raise CliError('The preview run is missing from the service status; see assistant reviews.')
            cards = preview_cards(status, run)
            if run['status'] in assistant.REVIEW_TERMINAL:
                break
            line = preview_progress(run, cards)
            if tty:
                print('\r' + line.ljust(78), end='', flush=True)
            elif not args.json and line.split(' · ', 1)[1] != last:
                print(line, flush=True)
                last = line.split(' · ', 1)[1]
            if time.monotonic() > deadline:
                raise CliError('The preview is still running. It continues in the service: run assistant preview again to follow it.')
            time.sleep(PREVIEW_POLL)
    except KeyboardInterrupt:
        print('\nStopped following. The check keeps running in the service; run assistant preview again to follow it.')
        return
    finally:
        if tty:
            print()
    if args.json:
        return out_json({'run': run, 'cards': cards})
    failed = run['status'] != 'ok' or not run.get('review_saved')
    if cards:
        print(f"{len(cards)} suggestion{'s' if len(cards) != 1 else ''} from your recent signals:\n")
        for n, card in enumerate(cards, 1):
            print(f"{n}. {card['title'].replace('**', '')}" + (f"  (due {card['due']})" if card.get('due') else ''))
            print(wrap(card['body'].replace('**', ''), '   '))
            if card.get('source_line'):
                print('   ' + card['source_line'])
            print()
    elif not failed:
        print(f"The check read {run.get('checked_count', 0)} signals and found nothing worth your time right now. "
              'That happens on a quiet week; regular checks will keep looking once activated.\n')
    dashboard = dashboard_url(config)
    print('These are real suggestions from your own signals. Nothing was sent and no action was taken in any account.')
    print('Checks and Telegram delivery are still off. ' + (f'The to-dos are on the dashboard: {dashboard} ' if dashboard else '')
          + "(assistant tasks lists them too); they won't be sent to Telegram later.")
    print('When you want this every day, with to-dos in Telegram and Do it: ./install.sh --activate')
    if failed:
        error = run.get('error') or run.get('last_error') or ('ended without saving its check' if run['status'] == 'ok' else run['status'])
        raise CliError(f"The preview check didn't finish ({error}). See assistant reviews and {openclaw_off.logs(config)}, then run assistant preview again.")


def cmd_profile(config, args):
    path = onboarding.user_md_path(args.workspace)
    current = path.read_text() if path.exists() else onboarding.starter_user_md(config)
    if onboarding.user_md_is_template(path):
        current = current.rstrip() + '\n\n' + onboarding.starter_user_md(config)
    room = onboarding.profile_room(current)
    started = call(config, 'profile_start', {'again': bool(args.again), 'room': max(room, 0)})
    if not args.json:
        if room < 400:
            print(f'USER.md already uses {len(onboarding.without_profile(current)):,} of the {onboarding.USER_MD_BUDGET:,} characters chats load,'
                  ' so only the most useful lines of the draft fit. Make room in USER.md, or keep everything with --all.\n')
        counts = started.get('counts') or {}
        print('Following the profile draft that is already running.' if started.get('attached') else
              'Your AI reads ' + ', '.join(f'{n} {k}' for k, n in sorted(counts.items(), key=lambda c: -c[1]))
              + ' of your own recent messages once and drafts how you write, what matters to you and what your closest people are to you.')
        print('Nothing is sent. Roles go into the graph, where you can change them; USER.md only changes when you say yes. Usually a few minutes.\n')
    deadline, tty = time.monotonic() + assistant.PROFILE_SECONDS + 1500, sys.stdout.isatty() and not args.json
    try:
        while True:
            run = call(config, 'profile_status', {'run_id': started['run_id']})
            if run['status'] not in ('starting', 'running'):
                break
            if time.monotonic() > deadline:
                raise CliError('The profile draft is still running. Run assistant profile again to pick it up.')
            if tty:
                elapsed = int((timeutil.clock() - dt.datetime.fromisoformat(run['started_at'])).total_seconds())
                print(f"\r  {elapsed // 60}m {elapsed % 60:02d}s · " + ('starting' if run['status'] == 'starting' else 'your agent is reading'),
                      end='', flush=True)
            time.sleep(5)
    except KeyboardInterrupt:
        print('\nStopped following. The draft keeps going in the service; run assistant profile again to see it.')
        return
    finally:
        if tty:
            print()
    if run['status'] != 'ok' or not run.get('draft'):
        raise CliError(f"The profile draft didn't finish ({run.get('error') or run['status']}). See {openclaw_off.logs(config)}, then run assistant profile --again.")
    if args.json:
        return out_json(run)
    save_draft(config, args, path, run)
    if started.get('roles_run_id'):
        print()
        follow_roles(config, started['roles_run_id'])


def save_draft(config, args, path, run):
    day = timeutil.clock(TZ).date().isoformat()
    while True:
        # The owner can edit USER.md while inference or the save prompt is running.
        observed = path.read_text() if path.exists() else None
        current = observed if observed is not None else onboarding.starter_user_md(config)
        if onboarding.user_md_is_template(path):
            current = current.rstrip() + '\n\n' + onboarding.starter_user_md(config)
        if args.all:
            merged, left_out = onboarding.merge_profile(current, run['draft'], day), []
        else:
            merged, left_out = onboarding.fit_profile(current, run['draft'], day)
        print(merged[merged.index(onboarding.PROFILE_HEADING):] if merged else onboarding.render_profile(run['draft'], day))
        if left_out:
            print(f'Left out to stay within the {onboarding.USER_MD_BUDGET:,} characters chats load (keep them with --all, or make room in USER.md):')
            print('\n'.join(f'  - {line}' for line in left_out) + '\n')
        if merged is None:
            print(f'{path} already has an "{onboarding.PROFILE_HEADING}" section you made your own, so it stays as it is. Copy what you like from above.')
            return
        if not (args.yes or (sys.stdin.isatty() and input(f'Add this to {path}? You can edit it afterwards [Y/n]: ').strip().lower() in ('', 'y', 'yes'))):
            print('Not saved. Run assistant profile again any time.')
            return
        if (path.read_text() if path.exists() else None) != observed:
            print('USER.md changed meanwhile. Keeping those edits and refreshing the draft.\n')
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        onboarding.write_private(path, merged)
        break
    print(f'Saved to {path}. Checks and drafts read it from the next turn on.'
          + (f' It is now {len(merged):,} characters; chats load the first {onboarding.USER_MD_BUDGET:,}.'
             if len(merged) > onboarding.USER_MD_BUDGET else ''))


def follow_roles(config, run_id, quiet=False):
    """Follow a roles turn and list what it named; it runs in the service either way."""
    if not quiet: print('Now your agent reads the first and latest messages with your closest people and notes what each, and their organization, is to you.')
    deadline, tty = time.monotonic() + assistant.PROFILE_SECONDS + 1500, (sys.stdout.isatty() and not quiet)
    try:
        while True:
            run = call(config, 'profile_status', {'run_id': run_id})
            if run['status'] not in ('starting', 'running'):
                break
            if time.monotonic() > deadline:
                raise CliError('Still naming roles. They show up in the dashboard\'s Graph tab when done.')
            if tty:
                elapsed = int((timeutil.clock() - dt.datetime.fromisoformat(run['started_at'])).total_seconds())
                print(f"\r  {elapsed // 60}m {elapsed % 60:02d}s · " + ('starting' if run['status'] == 'starting' else 'your agent is reading'),
                      end='', flush=True)
            time.sleep(5)
    except KeyboardInterrupt:
        if not quiet: print('\nStopped following. Roles keep coming in the service; see the dashboard\'s Graph tab.')
        return None
    finally:
        if tty:
            print()
    if run['status'] != 'ok':
        raise CliError(f"Naming roles didn't finish ({run.get('error') or run['status']}). See {openclaw_off.logs(config)}, then run assistant roles --again.")
    if not quiet and run.get('roles'):
        print('What your closest people and organizations are to you (confirm or change them in Who\'s who, in the dashboard\'s Graph tab):')
        print('\n'.join(f"  - {r['name']}: {r['role']}" for r in run['roles']))
    elif not quiet:
        print('Their messages didn\'t make it clear for anyone yet. Checks keep asking as more comes in.')
    return run


def cmd_roles(config, args):
    started = call(config, 'roles_start', {'again': bool(args.again)})
    if not started.get('run_id'):
        if args.json: return out_json(started)
        print('Everyone you are close to already has a role. See the dashboard\'s Graph tab.')
        return
    run = follow_roles(config, started['run_id'], quiet=args.json)
    if args.json and run:
        return out_json(run)


def cmd_enrich(config, args):
    if args.domain:
        found = call(config, 'enrich', {'domain': args.domain})
        if args.json:
            return out_json(found)
        profile = found['profile']
        if not profile:
            print(f"The enrichment service doesn't know {found['domain']}.")
            return
        print(f"{profile.get('name') or found['domain']} ({found['domain']})")
        for label, key in (('Industry', 'industry'), ('Size', 'size'), ('Employees', 'employees'), ('Location', 'location'), ('Founded', 'founded'),
                           ('Type', 'type'), ('LinkedIn', 'linkedin_url'), ('Website', 'website'), ('About', 'about')):
            if profile.get(key):
                print(f'  {label + ":":<11}{profile[key]}')
        return
    state = call(config, 'enrich', {})
    if args.json:
        return out_json(state)
    people = state.get('people') or {}
    people_line = (f"Work contacts: {people.get('found', 0)} found, {people.get('unknown', 0)} unknown"
                   + ('. Look up work contacts is off in Settings.' if people.get('on') is False else '.'))
    if not state['service']:
        print('Enrichment is off. Add "enrichment" to the config to look up the organizations you deal with (see README, Enrichment).')
        if people.get('found') or people.get('unknown'):
            print(people_line)
        return
    print(f"Organization data from {state['service']}: {state['found']} found, {state['unknown']} unknown"
          + (f", {state['errors']} errors (last {state['last_error_at'][:16].replace('T', ' ')})" if state['errors'] else '')
          + f". Each is looked up again after {state['refresh_days']} days.")
    if people:
        print(people_line)


DETAIL_WORDS = {'linkedin_url': 'LinkedIn', 'x': 'X', 'timezone': 'Time zone', 'linkedin_since': 'Connected on LinkedIn since', 'phones': 'Phone', 'emails': 'Email', 'city': 'Location',
                'company': 'Organization'}
SOURCE_WORDS = {'google': 'Google contacts', 'google_calendar': 'Google Calendar', 'outlook': 'Outlook contacts',
                'notes': 'your notes', 'owner': 'you', 'lookup': 'looked up', 'messages': 'your messages', 'address': 'their email address', 'unknown': 'source not kept'}
RULE_WORDS = {'owner': 'your word', 'rank': 'said by a better source', 'picked': 'picked on an import', 'changed': 'changed last', 'domain': 'the organization they write from',
              'sources': 'more sources say it', 'newest': 'heard last', 'undecided': 'not clear which is right', 'only': 'the only one', 'not_right': 'you said Not right', 'gone': 'its source no longer says it',
              'counted': 'used most in their messages'}


def cmd_details(config, args):
    found = call(config, 'details', {'name': args.name})
    if args.json:
        return out_json(found)
    if found.get('off'):
        print('Where details come from is off: set "detail_sources" to true in the config.')
        return
    record = found.get('record')
    if not record:
        print('Several match. Ask again with one of these ids:' if found['matches'] else 'Nobody by that name. Try another part of it, or an email address.')
        for m in found['matches']:
            print(f"  {m['id']}  {m['name']}")
        if found.get('more'):
            print('  and more')
        return
    word = lambda field: DETAIL_WORDS.get(field) or str(field).replace('_', ' ').capitalize()  # noqa: E731
    service_names = services.field('name')
    source = lambda s: SOURCE_WORDS.get(s) or service_names.get(s) or str(s or 'unknown').split(':')[0].replace('_', ' ').capitalize()  # noqa: E731
    print(f"{record['name']}\n  {record['id']}")
    for d in record['details']:
        print(f"\n{word(d['field'])}" + ('' if any(v['agrees'] for v in d['values']) or not d['values'] else ' (not shown)'))
        for v in d['values']:
            print(f"  {v['value'] or '(a picture)'}: " + ', '.join(f"{source(s['source'])} {s['at']}".strip() + (f" [{s['event_id']}]" if s['event_id'] else '') for s in v['said']))
        for b in d['before']:
            print(f"  before: {b['value']}, {source(b['source'])}, until {b['until']}")
    same = lambda r: (r['at'], r['field'], r['old'], r['new'])  # noqa: E731
    shown = {str(same(r)) for r in record['log'] if r['counts']}
    lines = [r for r in record['log'] if r['counts'] or args.all and str(same(r)) not in shown]
    if lines:
        print('\nChanges')
    for r in lines[:None if args.all else 20]:
        gone, plain = '(from a deleted message)', lambda v: ', '.join(map(str, v)) if isinstance(v, list) else 'changed' if isinstance(v, dict) else v  # noqa: E731
        old = plain(r['old']) or (gone if r['deleted'] else '(none)')
        new = plain(r['new']) or (gone if r['deleted'] and r['why'] == 'set' else '(none)')
        if r['field'] == 'picture':
            old, new = 'a picture', 'another one' if r['new'] else '(none)'
        print(f"  {str(r['at'])[:10]} {word(r['field'])}: {old} -> {new} ({source(r['source'])}" + (f", {RULE_WORDS.get(r['rule'], r['rule'])}" if r['rule'] else '')
              + ('' if r['counts'] else ', not the one shown') + ')')


def cmd_connect(config, args):
    if not args.source:
        if args.json:
            return out_json([{'id': a['id'], 'service': a.get('service', 'gmail'), 'missing': onboarding.missing(config, a)}
                             for a in config.get('accounts', [])])
        print('Sources: ' + ', '.join(onboarding.sources()) + '\n')
        for account in config.get('accounts', []):
            reason = onboarding.missing(config, account)
            print(f"  {account['id']:<26} {onboarding.label(account.get('service', 'gmail')):<22} "
                  + (f'not set up ({reason}): assistant connect {onboarding.connect_name(account, config)}' if reason else 'set up'))
        found = onboarding.discover(config)
        if found:
            print('\nOn this machine, not connected yet:')
            for what, command in found:
                print(f'  {what}: {command}')
        print('\nConnect, redo or add one: assistant connect <source> [--account <id>]')
        return
    if not sys.stdin.isatty():
        raise CliError('assistant connect asks a few questions; run it in a terminal.')
    try:
        google_pair.connect(onboarding, args.config, args.source, onboarding.UI(), args.account)
    except onboarding.SetupError as error:
        raise setup_failed(error) from None
    except (KeyboardInterrupt, EOFError):
        raise CliError('stopped; nothing was saved to config.json') from None
    except Exception as error:  # say what broke instead of a traceback; config.json is only written after a good read
        raise CliError(f'connecting {args.source} failed unexpectedly: {type(error).__name__}: {str(error)[:300]}\n'
                       '  config.json was not changed; try again, or see what else is off with: assistant doctor') from None


def cmd_doctor(config, args):
    results = onboarding.doctor(args.config)
    if args.json:
        out_json([{'status': {'✓': 'ok', '!': 'warn', '✗': 'fail'}[m], 'check': t, 'fix': f} for m, t, f in results])
        sys.exit(1 if any(m == '✗' for m, *_ in results) else 0)
    print('The Machine: doctor\n')
    sys.exit(onboarding.print_doctor(results, onboarding.UI(False)))


def cmd_telegram(config, args):
    from machine.delivery import openclaw_telegram, telegram_bot
    if args.state in ('hand-over', 'take-back'):
        over = args.state == 'hand-over'
        if (sys.stdout if over else sys.stdin).isatty():  # a token is never shown
            raise CliError('this one goes through a pipe: ' + ('assistant telegram hand-over | …' if over else '… | assistant telegram take-back'))
        try:
            return print(json.dumps(telegram_bot.hand_over(config))) if over else print(
                f'@{telegram_bot.take_back(config, sys.stdin.read(4000))} is this Machine’s own again, after: assistant service restart')
        except (ValueError, OSError, KeyError, telegram_bot.Refused) as error:
            raise CliError(str(error)) from None
    if args.state == 'status':
        owner = str(config.get('telegram_owner') or '')
        own = telegram_bot.own(config).get('name')  # or The Machine's, for everybody
        on = {'telegram': bool(owner), 'owner': owner or None, 'account': config.get('telegram_account') or ('default' if owner else None), 'own_bot': own}
        return out_json(on) if args.json else print(f"Telegram on: to-dos go to {owner} through {'@' + own if own else 'the ' + on['account'] + ' bot'}." if owner else
                                                    'Telegram off: to-dos reach you through the dashboard app (add it to your home screen, turn on notifications).')
    if args.state == 'on' and not args.owner:
        raise CliError('give your Telegram user ID: assistant telegram on 123456789')
    try:
        notes = onboarding.set_telegram(args.config, args.owner if args.state == 'on' else None, remove_bot=args.remove_bot)
        if args.state == 'on':
            openclaw_telegram.apply(args.config, onboarding.tool(onboarding.load(args.config), 'openclaw'), None, onboarding.run, notes.append)
    except onboarding.SetupError as error:
        raise setup_failed(error) from None
    if args.json:
        return out_json({'telegram': args.state == 'on', 'notes': notes})
    print('Telegram on: new to-dos go to Telegram again, next to the dashboard app.' if args.state == 'on' else
          'Telegram off: to-dos, reminders and the weekly recap reach you through the dashboard app.'
          ' Add it to your home screen and turn on notifications (Settings, the bell). Back on any time: assistant telegram on <your Telegram user ID>')
    for note in notes:
        print('  ' + note)


def cmd_ai(config, args):
    """Which AI a Machine without OpenClaw uses. The key comes over a prompt that shows nothing, or stdin; never an argument."""
    from machine import openclaw_off
    from machine.engine import own_ai, own_move
    try:
        if not args.use:
            if not openclaw_off.takes_over(config):
                own_ai.place(config)
            found = own_ai.chosen(config)
            return out_json({'model': found}) if args.json else print(f'Your Machine uses {found}.' if found else 'No AI chosen yet. Choose one: assistant ai ' + ' or '.join(own_ai.NAMES))
        ui = onboarding.UI(sys.stdin.isatty())
        key = None
        if args.use in own_ai.KEYS:
            key = ui.secret(f'Your key from {own_ai.KEYS[args.use]} (it doesn’t show)') if ui.interactive else sys.stdin.read(2000).strip()
        model = own_move.choose(args.config, config, args.use, key, args.model)
    except own_ai.Refused as refused:
        raise CliError(str(refused)) from None
    out_json({'model': model}) if args.json else print(f'Your Machine uses {own_ai.NAMES[args.use]} now ({model}).')


def cmd_openclaw(config, args):
    from machine import openclaw_switch
    problem, setup = [], openclaw_switch.onboarding
    if args.state == 'sign-ins':
        plan, (link, left) = openclaw_switch.plan_sign_in(args.config), openclaw_switch.sign_ins(args.config)
        if plan and not args.json:
            print(f'Sign in with ChatGPT for The Machine, and turn on “Also for work it does by itself”: {plan}')
        return out_json({'link': link, 'left': left, 'plan': plan}) if args.json else plan and not left or print(
            f"If to-dos should use them, sign in to {', '.join(left)} for The Machine, on a computer or a phone: {link or 'on the dashboard, Connections, Sign-ins'}"
            if left else 'Nothing to sign in to.')
    try:
        if args.state != 'status':
            getattr(openclaw_switch, args.state)(args.config, **({'agreed': args.yes, 'guard': not args.without_key_guard} if args.state == 'unused' else {'agreed': args.yes} if args.state in ('off', 'lean') else {'force': args.now} if args.state == 'back' else {}))
    except openclaw_switch.Refused as refused:
        problem = refused.reasons
    except setup.SetupError as error:
        raise setup_failed(error) from None
    found = openclaw_switch.state(args.config)
    if args.json:
        out_json({**found, 'refused': problem})
    elif not problem:
        if found['unfinished']:
            print('The last switch was cut off halfway. Finish it with: assistant openclaw ' + found['unfinished'])
        print('This Machine never had OpenClaw. The Machine does everything itself.' if found['never'] else
              'OpenClaw is off on this Machine. Its files are still here; back on: assistant openclaw back' if found['off'] else
              'OpenClaw only signs in to ChatGPT on this Machine. All of it again: assistant openclaw back' if found['lean'] else
              'OpenClaw runs for you alone on this Machine; The Machine doesn’t use it. To use it again: assistant openclaw back' if found['unused'] else
              'OpenClaw is on. ' + ('It is still needed here:\n  ' + '\n  '.join(found['needs']) if found['needs'] else 'Nothing here needs it; turn it off with: assistant openclaw off'))
        if args.state == 'unused' and found['unused']:
            print(openclaw_switch.ADD_THERE)
        if found['missing']:
            print(found['missing'])
        if found['take_over']:
            print('Its AI still comes from OpenClaw’s settings. To give The Machine its own copy: assistant openclaw unused')
        if found['needs']:
            print('The Machine can leave OpenClaw to you alone, with your own jobs and chats: assistant openclaw unused' if not found['cant_unused'] else
                  'What The Machine itself still needs OpenClaw for:\n  ' + '\n  '.join(found['cant_unused']))
        if found['can_lean']:
            print('It can run with only its ChatGPT sign-in, which takes less memory: assistant openclaw lean')
    if args.state == 'status' and not args.json and not found['never']:
        print(f"Running now: The Machine {'yes' if found['app'] else 'no'}, OpenClaw’s Gateway {'yes' if found['gateway'] == 'active' else found['gateway'] or 'no'}")
    if args.state == 'status' and not args.json and not found['needs'] and not found['never']:
        print('Without it, this does less:\n  ' + '\n  '.join(found['less']))
    if problem:
        raise CliError('nothing changed.\n  ' + '\n  '.join(problem))


def hours_text(hours):
    days = assistant.WORK_HOURS_DEFAULT['days'] if not hours.get('days') else hours['days']
    names = ', '.join(assistant.DAY_NAMES[d - 1].capitalize() for d in days)
    # the morning digest goes at least 5 minutes after the snoozes land (notify.digest_time), so they are in it
    morning = notify.digest_time(hours['digest_at'], hours['morning'], hours['start'], hours['end'])
    later = f' (set to {hours["digest_at"]}, after the snoozes land)' if morning != hours['digest_at'] else ''
    return (f"Work days: {names}\nHours: {hours['start']}–{hours['end']} (nothing is sent outside them)\n"
            f"Snoozes and returning threads land at {hours['morning']}; morning digest at {morning}{later}\n"
            f"Evening digest at {notify.evening_time(hours.get('evening_at'), hours['start'], hours['end'])}"
            f"{'' if hours.get('evening_at') else ' (15 minutes before the end)'}\n"
            f"Time zone: {hours['timezone']}")


def cmd_hours(config, args):
    changes = {key: value for key, value in (('days', args.days), ('start', args.start), ('end', args.end), ('morning', args.morning),
                                             ('digest_at', args.digest), ('timezone', args.timezone)) if value}
    if args.evening:  # 'auto': 15 minutes before the end again
        changes['evening_at'] = None if args.evening == 'auto' else args.evening
    try:
        values = assistant.hours_settings(config, changes)
    except ValueError as error:
        raise CliError(str(error)) from None
    if changes:
        assistant.save_hours(args.config, values)
        if not args.no_restart and service.available():
            service.restart(service.UNIT_NAME, run=onboarding.run)
    hours = {**values['work_hours'], 'timezone': values['timezone'], 'digest_at': values['digest_at'], 'evening_at': values['evening_at']}
    if args.json:
        return out_json(hours)
    print(('Saved. ' if changes else '') + hours_text(hours))
    if not changes:
        print('Change with e.g.: assistant hours --days mon-fri --start 08:00 --end 23:00 --morning 09:00 (or on the dashboard: Settings, the gear at the top)')


def _passphrase(confirm):
    import getpass
    if os.environ.get(moving.PASSPHRASE_ENV):
        return os.environ[moving.PASSPHRASE_ENV]
    if not sys.stdin.isatty():
        raise CliError(f'give the {"passphrase" if confirm else "export code or passphrase"} in {moving.PASSPHRASE_ENV}, or run this in a terminal')
    value = getpass.getpass('Passphrase: ' if confirm else 'Export code or passphrase: ')
    if confirm and getpass.getpass('Same passphrase again: ') != value:
        raise CliError('the two passphrases differ; nothing was written')
    return value


def cmd_export(config, args):
    try:
        if args.estimate:
            out = moving.estimate(args.config, secrets=args.keys)
            if args.json:
                return out_json(out)
            print(f'{out["files"]} files, about {out["bytes"] / 1e6:.1f} MB before compression')
            if out['left_out']:
                print('Left out (a computer rebuilds these): ' + moving.left_out_text(out['left_out']))
            return
        path, manifest = moving.export(args.config, args.out, passphrase=_passphrase(True) if args.keys else None, keys=args.keys)
    except moving.MoveError as error:
        raise CliError(str(error)) from None
    if args.json:
        return out_json({'file': str(path), 'bytes': path.stat().st_size, 'includes_keys': manifest['includes_keys'],
                         'left_out': manifest['left_out'], 'network_identity': manifest.get('network_identity'),
                         **({'code': manifest['code']} if manifest.get('code') else {})})
    print(f'Wrote {path} ({path.stat().st_size / 1e6:.1f} MB), encrypted' + (', keys included' if args.keys else ', without keys'))
    if manifest.get('code'):
        print(f'Export code: {manifest["code"]}\nSave it now: the import asks for it, and it is not kept anywhere.')
    if manifest.get('network_identity') == 'new':
        print('Without keys, a new Network identity will be made after the import; teammates and friends see a '
              'key-change notice once. Export with --keys to keep it.')
    if manifest['left_out']:
        print('Left out (a computer rebuilds these): ' + moving.left_out_text(manifest['left_out']))
    for part in manifest.get('parts', {}).values():
        print(f'  {part["label"]}: ' + ', '.join(x for x in (f'{part["rows"]:,} records' if part['rows'] else '',
                                                             f'{part["files"]:,} files' if part['files'] else '') if x))
    if manifest.get('not_exported'):
        print('Not in it:')
        by_why = {}
        for x in manifest['not_exported']:  # each reason once, then what it holds back, one per line
            by_why.setdefault(x['why'], []).append(x['what'] + (f' ({x["count"]:,} files)' if x.get('count') else ''))
        for why, whats in by_why.items():
            print(f'  {why[:1].upper()}{why[1:]}:')
            print('\n'.join(f'    {what}' for what in whats))
    print('Put it back on another computer with:  assistant import ' + path.name)


def cmd_export_knowledge(config, args):
    """Knowledge for another AI (machine/export/knowledge.py): what The Machine learned, as Markdown, JSONL and CSV."""
    from machine.export import knowledge
    store = assistant.Store(config['database'], protect=config.get('message_protection'))
    store.accounts = config.get('accounts', [])
    reader = knowledge.StoreReader(store, config, workspace=assistant.WORKSPACE)
    bundle = knowledge.collect(reader, knowledge.Options(messages=args.messages, private=args.private))
    out = Path(args.out).expanduser()
    name = f'{knowledge.FOLDER}-{timeutil.today().isoformat()}'
    try:
        if args.folder:
            target = out / name
            if target.exists():
                raise CliError(f'{target} is there already; pick another --out')
            knowledge.write(bundle, target)
        else:
            data = knowledge.zipped(bundle)
            target = out / (name + '.zip')
            if args.encrypt:
                data, target = knowledge.encrypt(data, _passphrase(True)), out / (name + '.zip.enc')
            out.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            os.chmod(target, 0o600)
    except ValueError as error:
        raise CliError(str(error)) from None
    if args.json:
        return out_json({'path': str(target), 'counts': {k: len(bundle[k]) for k in ('entities', 'facts', 'todos', 'sources')},
                         'left_out': bundle['left_out']})
    print(f'Wrote {target}: {len(bundle["entities"])} people, organizations and projects, {len(bundle["facts"])} facts, {len(bundle["todos"])} open to-dos.')
    print('Start with README.md in it.' + ('' if args.messages else ' Message text is not included (add --messages).'))


def cmd_import(config, args):
    if args.finish:
        result = moving.finish()
        if args.json:
            return out_json(result)
        print(f'Restored {len(result["restored"])} OpenClaw databases.')
        for note in result['notes']:
            print('  note: ' + note)
        return
    if not args.archive and not args.staged:
        raise CliError('give the export file: assistant import the-machine-export-<date>.tar.gz.enc')
    try:
        if args.staged:  # uploaded in Settings, Export: opened and checked there already
            result = moving.apply_staged(args.config, force=args.force)
        else:
            result = moving.import_(args.archive, args.config, passphrase=_passphrase(False) if args.archive.endswith('.enc') else None,
                                    force=args.force)
    except moving.MoveError as error:
        raise CliError(str(error)) from None
    if args.json:
        return out_json(result)
    print(f'Restored {len(result["restored"])} files.')
    for note in result['notes']:
        print('  note: ' + note)
    held = result.get('held') or {}
    if held.get('sends') or held.get('sends_unsure') or held.get('telegram'):
        print(f'Held {held.get("sends", 0) + held.get("sends_unsure", 0) + held.get("telegram", 0)} sends that were waiting: '
              'nothing goes out until you send it again.')
    if held.get('follow_up_boards'):
        print(f'Paused follow-ups on {held["follow_up_boards"]} boards: resume them on the board when you are ready.')
    if held.get('sequences'):
        print(f'Paused {held["sequences"]} LinkedIn sequences: resume them when they no longer run on the other computer.')
    print('\nConnect again:')
    for line in result['reconnect']:
        print('  - ' + line)
    print('\nThen start the service (assistant service start) and check with: assistant doctor')


def _show_recovery_key(found, save=None):
    """The recovery key, once, on the owner's own terminal (or into a file they keep elsewhere): never logged."""
    words = ('Your recovery key. With it, and only with it, your backups can be put back on a new computer.\n'
             'Write it down, print this, or keep the file somewhere safe that is not this computer. It is not kept here.\n\n'
             f'  {found["key"]}\n\n  Key ID: {found["id"]}\n')
    if save:
        path = Path(save).expanduser()
        onboarding.write_private(path, words)
        print(f'Saved your recovery key to {path} (key ID {found["id"]}). Move it off this computer, or print it and delete the file.')
    else:
        print(words)


def cmd_backup(config, args):
    from machine.backup import core as backup  # noqa: PLC0415
    from machine import message_seal  # noqa: PLC0415
    database =Path(config.get('database') or assistant.DEFAULT_CONFIG).expanduser()
    try:
        if args.action == 'status':
            found = backup.status(config, database)
            if args.json:
                return out_json(found)
            print('Backup: ' + ('on' if found['on'] else 'off (assistant backup setup --repository <where>)'))
            if found['recovery_key']:
                print(f'Recovery key ID: {found["recovery_key"]}')
            for kind, label in (('nightly', 'Last snapshot'), ('check', 'Last restore check'), ('journal', 'Last deletions sent')):
                if found[kind]:
                    print(f'{label}: {found[kind]["at"]}')
            if (found['nightly'] or {}).get('unreadable'):
                print(f'Not in it, they could not be read: {found["nightly"]["unreadable"]} files or folders')
            if found['last_failure']:
                print(f'Last failure: {found["last_failure"]["kind"]} at {found["last_failure"]["at"]}: {found["last_failure"].get("error")}')
            return
        if args.action == 'setup':
            if not args.repository:
                raise CliError('give where the backups go: assistant backup setup --repository /media/disk/machine-backup')
            _show_recovery_key(backup.setup(args.config, args.repository, binary=args.restic or 'restic'), args.save)
            print('Backup is on: a snapshot every night. Make the first one now with: assistant backup now')
            return
        if args.action == 'key':
            _show_recovery_key(backup.new_key(args.config), args.save)
            print('The old recovery key no longer opens the backup. Keep it only if you may want a snapshot from before today.')
            return
        if args.action in ('now', 'check'):
            run = backup.nightly(args.config, timeutil.clock()) if args.action == 'now' else backup.check(args.config, timeutil.clock())
            if args.json:
                return out_json(run)
            print(('Done' if run['ok'] else 'Failed: ' + str(run.get('error'))) + f' ({run["kind"]}, {run["at"]})')
            return
        if args.action == 'restore':
            if not args.repository:
                raise CliError('give where the backups are: assistant backup restore --repository /media/disk/machine-backup')
            import getpass  # noqa: PLC0415
            found = backup.restore(getpass.getpass('Recovery key: '), args.repository, args.config, snapshot=args.snapshot,
                                   binary=args.restic or 'restic', env_file=args.env_file, restricted=args.restricted,
                                   earlier_key=getpass.getpass('Earlier recovery key: ') if args.earlier_key else None)
            if args.json:
                return out_json(found)
            applied = found['applied']
            print(f'Restored the snapshot of {found["made_at"]}. Applied since then: {applied["people"]} people deleted, '
                  f'{applied["facts"]} facts removed, {applied["events"]} messages deleted at their source, {applied["connections"]} connections removed, '
                  f'{applied["exclusions"]} exclusion rules added back, {applied["revoked"]} permissions taken back.')
            if applied['not_applied']:
                print(f'{len(applied["not_applied"])} kinds of settings kept as the snapshot had them. Keep or put back each one in Settings, General, Export, Backup.')
            if found.get('restricted'):
                print(f'Restored without its journal, so what changed after the snapshot is unknown. {len(found["restricted"])} settings are '
                      'restricted until you keep or put back each one in Settings, General, Export, Backup.')
            for line in found['reconnect']:
                print('  - ' + line)
            print('Then start the service (assistant service start) and check with: assistant doctor')
    except (backup.BackupError, message_seal.SealError, moving.MoveError) as error:
        raise CliError(str(error)) from None


def cmd_fleet_pair(config, args):
    try:
        found = assistant.fleet.pair(args.code, args.label or os.uname().nodename, assistant.fleet.account_emails(config))
    except (ValueError, OSError) as error:
        raise CliError(f'pairing failed: {error}') from None
    path = Path(config.get('database') or assistant.DEFAULT_CONFIG).expanduser().parent / 'fleet-token'
    onboarding.write_private(path, found['token'] + '\n')
    saved = onboarding.load(args.config)
    saved.pop('fleet_relay_url', None)  # from before the relay was built in
    saved.setdefault('credentials', {})['fleet'] = str(path)
    onboarding.save(args.config, saved)
    if args.json:
        return out_json({'paired': True, 'label': found.get('label'), 'token_file': str(path)})
    print(f'Paired as "{found.get("label")}". Its key is in {path} (only you can read it).\n'
          'Restart the service so it joins your Fleet; pick this Machine for a Fleet in your account there.')


def cmd_pair(config, args):
    """Pair with the account from a terminal (machine/fleet/pairing.py): its page opens, the person compares the code and confirms
    there, and this waits. With --json one line per state. The token is never shown."""
    def tell(state, text, **more):
        print(json.dumps({'state': state, **more}) if args.json else text, flush=True)

    def paired(text, found):
        name = str(found.get('username') or '').lower()
        address = f'https://{name}.mcp.themachine.computer/mcp' if name and not found.get('hosted') else None
        tell('paired', text + (f' Its address for AIs: {address}' if address else ''), address=address)

    if config.get('manage_url'):
        return tell('paired', 'A hosted Machine is on your account already.')
    token = lambda: assistant.credential(config, 'fleet')
    found = pairing.account(config, token)
    if found is not None:
        return paired('This Machine is paired with your account already. Nothing changed.', found)
    again = 'run assistant pair again'
    try:
        made = pairing.start(config, args.label or os.uname().nodename.split('.')[0])
    except pairing.fleet.Limited:
        raise CliError(f'Too many tries. Wait a few minutes, then {again}.') from None
    except (ValueError, OSError) as error:
        raise CliError(f'{error}\n  fix: check that this computer is online, then {again}') from None
    opened = pairing.open_page(made['url'])
    tell('waiting', ('Your account page is open in your browser. If not, open it yourself:' if opened else 'Open this page, on any device:')
         + f'\n  {made["url"]}\nCheck that it shows this code, then confirm there: {made["code"]}\nWaiting (up to 10 minutes; Ctrl+C stops)...',
         url=made['url'], code=made['code'], opened=opened)
    try:
        got = pairing.wait(config, made)
    except KeyboardInterrupt:
        raise CliError(f'Stopped; nothing changed. To pair, {again}.') from None
    if got['state'] != 'paired':
        if args.json:
            tell('gone', '')
        raise CliError(f'The page was canceled or ran out of time; nothing changed. For a new one, {again}.')
    pairing.keep(config, args.config, got['token'])
    found = pairing.account(config, token) or {}
    if onboarding.service_active(args.config):  # it reads the pairing at its start
        if service.restart(service.UNIT_NAME, run=onboarding.run).returncode or not onboarding.healthy(config, 30):
            paired('Paired with your account.', found)
            raise CliError('The service did not come back.\n  fix: assistant service logs')
        return paired('Paired with your account.', found)
    paired('Paired with your account. It is used once the service starts: assistant service start.', found)


def cmd_unpair(config, args):
    """Undo `assistant pair`, as Unpair this Machine in Settings does: the account lets go of it, and its token, its
    address's certificate and what used them go here."""
    def tell(text, **more):
        print(json.dumps(more) if args.json else text)

    if config.get('manage_url'):
        raise CliError('A hosted Machine stays on your account.')
    if not (config.get('credentials') or {}).get('fleet'):
        return tell('This Machine isn’t paired with an account. Nothing changed.', state='not-paired')
    if not args.yes:
        if not sys.stdin.isatty():
            raise CliError('Nothing changed. To unpair without a question: assistant unpair --yes')
        print('Your Fleet, sign-ins through your account and this Machine’s address for AIs stop until you pair it again.')
        if input('Unpair this Machine? [y/N] ').strip().lower() not in ('y', 'yes'):
            return print('Nothing changed.')
    told = pairing.leave(config, lambda: assistant.credential(config, 'fleet'))
    pairing.forget(config, args.config)
    ai_reach.drop(config)
    back = True
    if onboarding.service_active(args.config):  # it read the pairing at its start
        back = not service.restart(service.UNIT_NAME, run=onboarding.run).returncode and onboarding.healthy(config, 30)
    tell('Unpaired. To pair it again: assistant pair.' if told else
         'Unpaired here. Your account couldn’t be reached and may still list this Machine: press Unpair there too.\n  '
         + pairing.fleet.CONTROL + '/account', state='unpaired', account=told)
    if not back:
        raise CliError('The service did not come back.\n  fix: assistant service logs')


class _Straight(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


# For what carries the service's token and brings back a secret: to this computer only, through no proxy, following nothing.
DIRECT = urllib.request.build_opener(urllib.request.ProxyHandler({}), _Straight)


def cmd_open(config, args):
    """The dashboard in this computer's own browser, without Tailscale (machine/web/local_sign_in.py): the service makes
    a link that works once, for two minutes, and this opens it. --sign-out signs every browser here out."""
    if config.get('manage_url'):
        raise CliError('A hosted Machine opens from your account: ' + pairing.fleet.CONTROL)

    def ask(path):
        request = urllib.request.Request(f"http://127.0.0.1:{config['port']}{path}", data=b'{}', headers={
            'Authorization': 'Bearer ' + assistant.credential(config, 'api-token'), 'Content-Type': 'application/json'})
        try:
            with DIRECT.open(request, timeout=20) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as error:
            raise CliError(f'The service did not answer this (HTTP {error.code}).\n  fix: assistant service restart') from None
        except (OSError, ValueError):
            raise CliError('The service is not running.\n  fix: assistant service start') from None

    if args.if_browser and not pairing.opener():
        return None  # the installer's: on a server or over SSH there is nothing to open, and no link to print
    if args.sign_out:
        ask(local_sign_in.SIGN_OUT)
        return out_json({'signed_out': True}) if args.json else print(f'Every browser is signed out of http://127.0.0.1:{config["port"]}.')
    made = ask(local_sign_in.LINK)
    url = f'http://127.0.0.1:{config["port"]}{local_sign_in.OPEN}#{made["secret"]}'
    opened = False
    if not args.link:
        page = url
        if not made['checked']:  # other accounts here can read a program's arguments: the link goes through a file of yours
            path = Path(config['database']).expanduser().parent / 'open-dashboard.html'
            onboarding.write_private(path, local_sign_in.file_page(url))
            page = str(path)
        opened = pairing.open_page(page)
    if args.json:
        return out_json({'opened': opened, **({} if opened else {'url': url})})
    print('Your dashboard opens in your browser. If it doesn\'t: assistant open --link' if opened else
          f'Open this in a browser on this computer. It works once, for 2 minutes:\n  {url}')


def cmd_passkey(config, args):
    """A passkey for this Machine's address for AIs (machine/web/passkey.py): a page in this computer's browser adds
    one. `reset` removes them all; connected AIs stay connected."""
    if config.get('manage_url'):
        raise CliError('A hosted Machine signs in through your account: ' + pairing.fleet.CONTROL)

    def ask(path):
        request = urllib.request.Request(f"http://127.0.0.1:{config['port']}{path}", data=b'{}', headers={
            'Authorization': 'Bearer ' + assistant.credential(config, 'api-token'), 'Content-Type': 'application/json'})
        try:
            with DIRECT.open(request, timeout=30) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as error:
            try:
                why = json.loads(error.read()).get('error')
            except ValueError:
                why = None
            raise CliError({'unpaired': 'This Machine isn’t paired with your account yet.\n  fix: assistant pair',
                            'package': 'The address for AIs needs the cryptography package.\n  fix: assistant doctor',
                            'address': 'This Machine’s address for AIs isn’t ready yet. Try again in a few minutes.\n  fix: assistant doctor',
                            }.get(why, f'The service did not answer this (HTTP {error.code}).\n  fix: assistant service restart')) from None
        except (OSError, ValueError):
            raise CliError('The service is not running.\n  fix: assistant service start') from None

    if args.what == 'reset':
        removed = ask(passkey.RESET)['removed']
        return out_json({'removed': removed}) if args.json else print(
            f'Removed {removed} passkey{"" if removed == 1 else "s"}. Connected AIs stay connected. For a new one: assistant passkey')
    made = ask(passkey.START)
    path = Path(config['database']).expanduser().parent / passkey.LAUNCH_NAME  # the secret stays out of every program's arguments
    onboarding.write_private(path, passkey.file_page(made['host'], made['secret']))
    if not pairing.open_page(str(path)):
        path.unlink(missing_ok=True)
        raise CliError('Adding a passkey needs a browser on the computer your Machine runs on. Nothing changed.')
    if args.json:
        return out_json({'opened': True, 'host': made['host']})
    print(f'A page opens in your browser. Add the passkey there within 10 minutes, for {made["host"]}.')


def cmd_skills(config, args):
    view = call(config, 'status', {}).get('skills') or {'skills': []}
    if args.json:
        return out_json(view)
    if not view['skills']:
        print('No skills yet. Write one on the dashboard: Learning, Skills.')
    for skill in view['skills']:
        state = {'on': 'on', 'off': 'off', 'proposed': 'proposed, waits for you', 'incoming': f"from {skill['author']}, waits for you"}[skill['status']]
        print(f"{skill['name']}  ({state})\n  {skill['description']}")


def cmd_page_new(config, args):
    out = call(config, 'page_request', {'request': args.request})
    out_json(out) if args.json else print(out['said'])


def cmd_connector_build(config, args):
    gone = 0
    if args.state:
        return out_json(call(config, 'connector_build_state', {'job': args.state}))
    build = call(config, 'connector_build', json.load(sys.stdin))
    while args.wait and build['state'] == 'running':
        time.sleep(10)
        with contextlib.suppress(CliError):  # no answer: the app is starting again, and goes on with it
            build = call(config, 'connector_build_state', {'job': build['job']})
            gone = 0
            continue
        gone += 1
        if gone > 60:
            raise CliError('The app has not answered for ten minutes.')
    out_json(build)


def cmd_skills_propose(config, args):
    body = sys.stdin.read() if args.file == '-' else Path(args.file).read_text()
    out = call(config, 'skill_propose', {'name': args.name or '', 'description': args.description or '', 'body': body, 'why': args.why or '',
                                         'update': args.update, 'related': args.related, 'relation': args.relation, 'new': args.new, 'base': args.base,
                                         **({'job_id': args.job} if args.job else {}), **({'asked': True} if args.asked else {})})
    if args.json:
        return out_json(out)
    if out.get('rewrite'):  # an update: the skill as it is now, to rewrite as one and send again with --base
        print(f"{out['skill']} now says:\n\n{out['instructions']}\n\n{out['next']} (--base {out['base']}).")
        return
    print('Already proposed or on.' if out.get('duplicate') else
          f"Proposed an update to {out['update']}: the owner sees the before and after on the dashboard (Learning, Skills)." if out.get('update') else
          'Proposed: it waits for the owner\'s Approve on the dashboard (Learning, Skills).')


def cmd_skills_found(config, args):
    """The Find my skills turn's report: the owner's account skills it read and the ones it recommends."""
    report = json.loads(sys.stdin.read() if args.file == '-' else Path(args.file).read_text())
    if not isinstance(report, dict):
        raise CliError('The report is a JSON object: {"found": [...], "recommended": [...], "browser": {...}}')
    out = call(config, 'skill_import_report', {**report, 'run': args.run}, upload=True)
    if args.json:
        return out_json(out)
    print(f"Reported: {out.get('added', 0)} skill(s) from the owner's accounts added to the list.")


def cmd_task_import(config, args):
    """A task link someone sent by email: adding it is the owner's own step, so it opens on the dashboard."""
    invite_id, key = assistant.task_invites.parse_link(args.link)
    root = dashboard_url(config) or 'http://127.0.0.1:' + str(config.get('port', 8787)) + '/'
    print(f'Open this on your dashboard to add the task: {root}#task={invite_id}.{key}')


def cmd_service(config, args):
    """The background service, the same on Linux (systemd) and macOS (launchd)."""
    if not service.available():
        raise CliError(f'no service manager here ({service.manager()}); run it yourself: python3 {assistant.ROOT / "assistant.py"} serve')
    if args.action == 'logs':
        shown = service.logs(lines=args.lines, follow=args.follow, run=onboarding.run)
        if isinstance(shown, str):
            print(shown)
        return
    if args.action == 'status':
        print(service.status_text(run=onboarding.run))
        return
    result = {'start': service.start, 'stop': service.stop, 'restart': service.restart}[args.action](service.UNIT_NAME, run=onboarding.run)
    if result.returncode:
        raise CliError(f'{args.action} failed: ' + ((result.stderr or result.stdout or '').strip()[:300] or 'no details')
                       + f'\n  see: assistant service logs')
    print({'start': 'Started.', 'stop': 'Stopped. Start it again with: assistant service start', 'restart': 'Restarted.'}[args.action])


def cmd_message_key(config, args):
    """Where the message key is kept: its file next to the database, or the desktop's keyring (machine/message_keyring.py)."""
    from machine import message_keyring
    database = Path(config.get('database') or '').expanduser()
    if not config.get('database'):
        raise CliError('config.json has no database')
    try:
        if args.action == 'status':
            found = message_keyring.status(database)
            if args.json:
                out_json(found)
            else:
                for name, value in found.items():
                    print(f'{name}: {value}')
        elif args.action == 'to-keyring':
            message_keyring.to_keyring(database)
        else:
            message_keyring.to_file(database, keep_in_keyring=args.keep_in_keyring)
    except message_keyring.Unavailable as error:
        raise CliError(f'nothing changed: {error}') from None
    except assistant.message_seal.SealError as error:
        raise CliError(f'nothing changed: {error}') from None


def cmd_support_bundle(config, args):
    path = support.bundle(args.config, out=args.out, doctor=onboarding.doctor)
    print(f'Saved {path}\nIt holds versions, doctor, the service and Gateway logs and config.json without keys, tokens,\n'
          'passwords or addresses. Look through it, then send it to whoever helps you.')


def cmd_report_bug(config, args):
    """A problem with The Machine the owner told an agent about: written up for Report a bug, with the link that opens it
    filled in. Nothing is sent; the owner checks it there and taps Send."""
    found = call(config, 'bug_offer', {'words': args.words, 'summary': args.summary or ''})
    if args.json:
        return out_json(found)
    print(found.get('url') or found['say'])


def meeting_start(m):
    """A listed meeting's start (calendar.shown_times: "Thu 2026-12-10 14:00 +01:00", an all-day one's date) as every time here is shown."""
    day, _, rest = str(m['start'])[4:].partition(' ')
    return local(f"{day}T{rest.replace(' ', '')}") if rest else assistant.locale_prefs.day_text(dt.date.fromisoformat(day)) + ', all day'


def cmd_meeting_notes(config, args):
    """A calendar meeting's Notes and Transcript: list a day's meetings, read one's, or add one from a Markdown file."""
    if args.event is None:
        if args.file or args.remove:
            raise CliError('Pick the meeting with --event (list a day\'s meetings with --day)')
        found = call(config, 'meeting_notes', {**({'day': args.day} if args.day else {}), **({'query': args.query} if args.query else {})})
        if args.json:
            return out_json(found)
        if not found['meetings']:
            print(f"No meetings on {found['day']}" + (f' with "{args.query}"' if args.query else '') + '.')
        for m in found['meetings']:
            has = [w for w, on in (('notes', m['has_notes']), ('transcript', m.get('has_transcript'))) if on]
            print(f"  {m['event_id']:<8} {meeting_start(m)}  {m['title']}" + (f"  (has {' and '.join(has)})" if has else ''))
        return
    if args.file or args.remove:
        text = '' if args.remove else (sys.stdin.read() if args.file == '-' else Path(args.file).read_text())
        saved = call(config, 'meeting_notes', {'event_id': args.event, 'field': args.field, **({'remove': True} if args.remove else {'text': text}),
                                               **({'append': True} if args.append else {})}, upload='meeting-notes')
        if args.json:
            return out_json(saved)
        word = 'Transcript' if args.field == 'transcript' else 'Notes'
        if saved.get('removed') is not None:
            print(f"{word} removed from {saved['title']}." if saved['removed'] else f"{saved['title']} had no {word.lower()}.")
        else:
            print(f"{word} on {saved['title']}: {saved['chars']:,} characters" + (' (unchanged)' if saved.get('unchanged') else '') + '.')
        return
    found = call(config, 'meeting_notes', {'event_id': args.event})
    if args.json:
        return out_json(found)
    print(found['title'])
    zoom, meet, teams = found.get('zoom') or {}, found.get('google_meet') or {}, found.get('teams') or {}
    for key, word in (('notes', 'Notes'), ('transcript', 'Transcript')):
        print(f'\n## {word}')
        for part, label in ((found.get(key), ''), (zoom.get(key), ' (from Zoom)'), (meet.get(key), ' (from Google Meet)'), (teams.get(key), ' (from Teams)')):
            if part:
                if label:
                    print(label.strip())
                print(part['text'])
                if part.get('next_offset'):
                    print(f"[{part['chars']:,} characters in all; read the rest with --json and offset]")
        if not (found.get(key) or zoom.get(key) or meet.get(key) or teams.get(key)):
            print(f'No {word.lower()} yet.')


def cmd_office_check(config, args):
    """Each file opens: an Office file's package, XML and declared prefixes, a PDF's structure. Exit status 1 when one won't."""
    found = {str(path): office_files.problems(Path(path).expanduser()) for path in args.files}
    if args.json:
        out_json({'ok': not any(found.values()), 'files': found})
    else:
        for path, problems in found.items():
            print(f"{path}: {'ok' if not problems else '; '.join(problems)}")
    if any(found.values()):
        sys.exit(1)


def cmd_xlsx_set(config, args):
    values = {}
    for item in args.cells:
        ref, sep, value = item.partition('=')
        if not sep:
            raise CliError(f'{item}: give each cell as CELL=VALUE, like B2=2025-03-31')
        values[ref.strip()] = value
    try:
        target = office_files.set_cells(Path(args.source).expanduser(), Path(args.target).expanduser(), values, sheet=args.sheet)
    except ValueError as error:
        raise CliError(str(error)) from None
    if args.json:
        return out_json({'ok': True, 'file': str(target), 'cells': sorted(values)})
    print(f'{target}: {len(values)} cells set; the file checks out')


def cmd_raw(config, args):
    out_json(call(config, args.action, json.loads(args.args) if args.args else {}))


def cmd_busy(config, args):
    """Work a restart or an update would cut off, read straight from the database (also while the service is down).
    Exit status 0 when nothing runs, 3 when something does: port and update scripts rely on this state, not on age."""
    path = Path(config['database']).expanduser()
    try:
        db = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=15)
        db.execute('PRAGMA busy_timeout=15000')
        found = assistant.active_work(db)
        found.update(going.background(db))
        found['engine_runs'] = going.engine(db, [row['id'] for rows in found.values() for row in rows])
        db.close()
    except sqlite3.Error as error:
        raise CliError(f'Cannot read {path}: {error}') from None
    busy = sum(len(rows) for rows in found.values())
    if args.json:
        out_json({'busy': busy, **found})
    elif not busy:
        print('Nothing running.')
    else:
        for name, rows in found.items():
            for row in rows:
                print(f"  {name:<13} {row['status']:<18} {row['id']}" + (f" (task {row['suggestion_id']})" if row['suggestion_id'] else ''))
    if busy:
        sys.exit(3)


def cmd_activity(config, args):
    """The counts a hosted Machine's health report carries (machine/runs/activity.py, todo_worth.py), for this Machine: numbers per
    day and per week only. Read straight from the database, read-only and without the message key."""
    path = Path(config['database']).expanduser()
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=15)) as db:
            days = activity.report(db, TZ, timeutil.now())['days']
            worth = todo_worth.report(db, TZ, timeutil.now())
    except sqlite3.Error as error:
        raise CliError(f'Cannot read {path}: {error}') from None
    if args.json:
        return out_json({'days': days, 'worth': worth, 'fell': todo_worth.fell(worth, timeutil.today())})
    print(' ' * 20 + ''.join(f"{day['day'][5:]:>7}" for day in days))
    for kind in activity.KINDS:
        print(f"{kind.replace('_', ' '):<20}" + ''.join(f'{day[kind]:>7}' for day in days))
    print('\n'.join(todo_worth.lines(worth, timeutil.today())))



def cmd_look_back(config, args):
    """Takes back what the look back made: counts first, and with --yes for real (machine/store/findings.py clear)."""
    found = call(config, 'look_back_clear', {'do': args.yes})['look_back']
    if args.json:
        return out_json(found)
    print(('Removed: ' if found['done'] else 'Would remove: ') + f"{found['todos']} to-dos nobody touched, {found['found']} findings that waited, {found['left_out']} it had left out.")
    print(f"Stays: {found['kept_todos']} to-dos that were touched or are closed, {found['kept_noes']} you said no to.")
    if not found['done']:
        print('Nothing was changed. For real: switch look_further off, then assistant look-back clear --yes')


def cmd_drains(config, args):
    """What you do again and again, the most frequent first (machine/routines/drains.py). Reads the database itself, like the
    experience commands, and changes nothing."""
    from machine.routines import drains, takeover, takeover_follow, twice, work_only
    _, db, _ = _experience_db(config, None)
    work = work_only.accounts(config.get('accounts'))
    try:
        found = drains.report(db, timeutil.clock(), TZ, args.limit)
        found['work'] = takeover.report(db, timeutil.clock(), TZ, work, args.limit)
        found['taken'] = takeover_follow.report(db, timeutil.clock(), TZ, work)
        found['twice'] = twice.report(db, config, timeutil.clock(), TZ)
    except sqlite3.OperationalError:
        raise CliError('Nothing is counted here yet') from None
    finally:
        db.close()
    out_json(found) if args.json else print('\n'.join([*takeover_follow.lines(found['taken']), *takeover.lines(found['work']), *twice.lines(found['twice']), *drains.lines(found)]))


def cmd_changes(config, args):
    """How often something changed that touches something else, per kind and counts only (machine/routines/consequences.py). Reads the
    database itself and changes nothing; also while the flag is off and the service is down."""
    from machine import apart, message_seal
    from machine.routines import consequences
    path = str(Path(config['database']).expanduser())
    try:
        with contextlib.closing(apart.reading(path, message_seal.load_key(path), message_seal.state(path)[0])) as db:
            found = consequences.report(db, config, timeutil.clock(), TZ, max(1, min(args.days, 120)))
    except (sqlite3.Error, message_seal.SealError) as error:
        raise CliError(f'Cannot read {path}: {error}') from None
    out_json(found) if args.json else print('\n'.join(consequences.lines(found)))


def _experience_db(config, as_of):
    """The database for the experience commands: read-only, also while the service is down (machine/export/experience_inspector.py)."""
    from machine.export import experience_inspector as experience
    if not config.get('database'):
        raise CliError('config.json has no database')
    path = Path(config['database']).expanduser()
    try:
        cutoff = experience.cutoff_of(as_of)
    except ValueError:
        raise CliError('--as-of takes a day (2026-10-05) or a time (2026-10-05T14:30:00+02:00)') from None
    try:
        return experience, experience.connect(path), cutoff
    except experience.Sealed:
        raise CliError(f'Cannot read {path}: its message text is sealed and the message key is not readable here') from None
    except (sqlite3.Error, ValueError) as error:
        raise CliError(f'Cannot read {path}: {error}') from None


def cmd_experience(config, args):
    """What is kept of the experience behind one to-do, and every piece that is not, read-only."""
    experience, db, cutoff = _experience_db(config, args.as_of)
    try:
        found = experience.experience(db, args.id, cutoff, config, detail=args.detail)
    except experience.NotFound:
        raise CliError(f'No to-do with id {args.id} is here now. List them with: assistant tasks --all') from None
    finally:
        db.close()
    out_json(found) if args.json else print(experience.text(found))


def cmd_experience_situation(config, args):
    """One situation from a message outward: its conversation, every to-do built on it and what made none, read-only."""
    experience, db, cutoff = _experience_db(config, args.as_of)
    try:
        found = experience.situation(db, args.id, cutoff, config, detail=args.detail)
    except experience.NotFound:
        raise CliError(f'No message with id {args.id} can be read here now') from None
    finally:
        db.close()
    out_json(found) if args.json else print(experience.situation_text(found))


def cmd_experience_coverage(config, args):
    """How many of each kind of gap the to-dos have, numbers only, read-only."""
    experience, db, cutoff = _experience_db(config, args.as_of)
    try:
        found = experience.coverage(db, cutoff, config, limit=args.limit)
    finally:
        db.close()
    out_json(found) if args.json else print(experience.coverage_text(found))


def cmd_journal_scan(config, args):
    """How many kept tool calls and run evidence rows hold a secret, a one-time code or a signed URL; counts only,
    read-only (machine/journal_scrub.py): nothing is changed or deleted."""
    from machine import journal_scrub
    _, db, _ = _experience_db(config, None)
    try:
        found = journal_scrub.scan(db, limit=args.limit)
    finally:
        db.close()
    out_json(found) if args.json else print(journal_scrub.scan_text(found))


def cmd_admin(config, args):
    """How many held messages Admin's reader would take and how long that takes: numbers only, read-only, no model call."""
    from machine.admin import papers, sieve
    since = (timeutil.today() - dt.timedelta(days=papers.LOOK_DAYS)).isoformat()
    _, db, _ = _experience_db(config, None)
    try:
        found = sieve.count(db, since)
    finally:
        db.close()
    if args.json:
        return out_json(found)
    (low, high), (soon, late) = found['tokens'], found['days']
    print(f"Of {found['messages']} messages since {since}, {found['read']} are read at once and {found['ask']} wait for the first question, about their {found['senders']} senders; {found['done']} are done.\n"
          f"About {low:,} tokens when none of those hold a purchase and {high:,} at most (it stops for good at {found['most']:,}), in {soon} to {late} days.")


def cmd_careful_names(config, args):
    """How many people the setting careful_names would tell apart, before it is on: numbers only, read-only."""
    from machine import apart, message_seal
    from machine.graph import parted
    path = str(Path(config['database']).expanduser())
    try:
        with contextlib.closing(apart.reading(path, message_seal.load_key(path), message_seal.state(path)[0])) as db:
            found = parted.dry_run(db, config, timeutil.stamp())
    except (sqlite3.Error, message_seal.SealError) as error:
        raise CliError(f'Cannot read {path}: {error}') from None
    out_json(found) if args.json else print('\n'.join(
        f'{what}: ' + (', '.join(f'{n} {k}' for k, n in value.items()) or 'none' if isinstance(value, dict) else str(value)) for what, value in found.items()))


def parser():
    p = argparse.ArgumentParser(prog='assistant', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                epilog='Examples:\n  assistant tasks\n  assistant show 7b61\n  assistant search "Acme"\n'
                                       '  assistant promises\n  assistant prepare 7b61 --file brief.md\n  assistant preview\n  assistant connect gmail\n  assistant doctor')
    p.add_argument('--config', default=str(assistant.DEFAULT_CONFIG), help=argparse.SUPPRESS)
    sub = p.add_subparsers(dest='command', required=True, metavar='command')

    def add(name, help_text, func):
        command = sub.add_parser(name, help=help_text, description=help_text)
        command.add_argument('--json', action='store_true', help='machine-readable output')
        command.set_defaults(func=func)
        return command

    c = add('tasks', 'List tasks (default: Outstanding, as on the dashboard)', cmd_tasks)
    c.add_argument('--later', action='store_true', help='snoozed tasks')
    c.add_argument('--done', action='store_true', help='done and dismissed tasks')
    c.add_argument('--outstanding', action='store_true', help=argparse.SUPPRESS)
    c.add_argument('--all', action='store_true', help='every task')
    c = add('promises', 'Promises you made and promises made to you, from your messages', cmd_promises)
    c.add_argument('--all', action='store_true', help='also those closed in the last two weeks')
    c = add('show', 'Show one task with its decisions and evidence', cmd_show)
    c.add_argument('id', help='task id or a unique prefix')
    c.add_argument('--no-evidence', action='store_true')
    c.add_argument('--full', action='store_true', help='do not shorten long evidence')
    c = add('search', 'Full-text search over collected signals', cmd_search)
    c.add_argument('query')
    c.add_argument('--account', action='append', help='limit to an account id (repeatable; default all)')
    c.add_argument('--limit', type=int, default=20)
    c.add_argument('--full', action='store_true')
    c = add('events', 'Read signals from explicit accounts, by id or query', cmd_events)
    c.add_argument('--account', action='append', required=True, help='account id (repeatable)')
    c.add_argument('--ids', help='comma-separated event ids')
    c.add_argument('--query')
    c.add_argument('--limit', type=int, default=20)
    c.add_argument('--full', action='store_true')
    c = add('attachment', "An email's attachments (Gmail or Outlook), read-only: list them, or save one for a preparation", cmd_attachment)
    c.add_argument('--event', type=int, help="the collected email's event id")
    c.add_argument('--account', help='Gmail or Outlook account id (with --message)')
    c.add_argument('--message', help='message id (with --account)')
    c.add_argument('--save', help='attachment id or name to save')
    c.add_argument('--job', help='the preparation job id: saves under its attachments folder')
    c.add_argument('--open', help='a readable copy of an encrypted attachment saved earlier (with --job)')
    c = add('doc', "A doc's text (Google Docs or Word), or a linked Google Sheet's cells or Slides file's text, read-only, for a preparation "
            'of the task it belongs to', cmd_doc)
    c.add_argument('--event', type=int, help="the doc event's id (a comment, mention, suggestion or share)")
    c.add_argument('--file', help="a doc's file id: one linked in the task's messages or the owner's chat on it, or one doc-find gave this run")
    c.add_argument('--range', help="one part of a linked Google Sheet ('Tab!A1:H200') or Slides file ('21-40')")
    c.add_argument('--job', required=True, help='the preparation job id')
    c = add('doc-find', "Find docs and files that match some words, read-only, for a preparation", cmd_doc_find)
    c.add_argument('words', help='the words to look for (a title, a name, a phrase)')
    c.add_argument('--job', required=True, help='the preparation job id')
    c = add('note-find', "Find the owner's notes (Obsidian notes, Notion pages, and by title Notion pages never synced) that match some "
            "words, in the to-do's area, read-only, for a preparation", cmd_note_find)
    c.add_argument('words', help='the words to look for (a name, a project, a phrase)')
    c.add_argument('--job', required=True, help='the preparation job id')
    c = add('note', "One of the owner's Obsidian notes or Notion pages, whole, in the to-do's area, read-only, for a preparation", cmd_note)
    c.add_argument('id', type=int, help='the note id note-find or the preparation gave')
    c.add_argument('--job', required=True, help='the preparation job id')
    c = add('doc-draft','Check a new doc or an edit for the owner to approve (never writes): the doc as it is now, or the draft',
            cmd_doc_draft)
    c.add_argument('--job', required=True, help='the preparation job id')
    c.add_argument('--event', type=int, help="the doc event's id, for an edit")
    c.add_argument('--file', help='the doc id (or its link), for an edit of a doc made for this to-do or linked in its messages or chat')
    c.add_argument('--changes', help='JSON file (or -) with the edit: [{"find","replace"} | {"after","insert"} | {"append"} | '
                                     '{"format","style"} | {"format","link"}] (format: Google Docs)')
    c.add_argument('--account', help='the Docs connection id, for a new doc')
    c.add_argument('--title', help='the new doc\'s title')
    c.add_argument('--body', help='file (or -) with the new doc\'s text; "# " to "### " lines are headings (Google Docs: also '
                                  '"- " and "1. " lists, **bold**, *italic*, [text](https://link))')
    add('sources', 'Connection health per source', cmd_sources)
    c = add('learn', "Learn from more of your own older messages, once, in the background; counts only", cmd_learn)
    c.add_argument('what', choices=['older'])
    c.add_argument('--messages', type=int, help='start: how many of the messages you sent to read, 1000 at most')
    c.add_argument('--source', choices=['messages', 'ai-chats'], default='messages', help='your messages (the default), or what you typed to ChatGPT and Claude')
    c.add_argument('--most', type=float, help='ai-chats, start: stop at this price in dollars, 5 at most')
    c.add_argument('--estimate', action='store_true', help='ai-chats: how much is new and what reading it would cost; nothing is sent')
    c.add_argument('--status', action='store_true', help='how far it is and what it kept (the default)')
    c.add_argument('--stop', action='store_true', help='stop it; what it learned stays')
    c.add_argument('--undo', action='store_true', help='stop it and remove everything it learned')
    add('busy', 'What is running now (agent jobs, sends, preparations, reviews, routines and other background runs); exit status 3 while something runs, for scripts', cmd_busy)
    add('activity', 'Counts per day of the last 7 days: what you did with your to-dos and what The Machine closed itself; numbers only, read-only', cmd_activity)
    c = add('drains', 'What you do again and again, the most frequent first, while time_drains is on; read-only', cmd_drains)
    c.add_argument('--limit', type=int, default=10, help='how many (10)')
    c = add('look-back', 'Take back what the look back over older messages made and you never touched; counts only without --yes', cmd_look_back)
    c.add_argument('what', choices=['clear'])
    c.add_argument('--yes', action='store_true', help='remove them; the to-dos have Undo for a day')
    c = add('changes', 'What changed lately (a booking, an event, a promise) and how often that touched something else; counts only, read-only', cmd_changes)
    c.add_argument('--days', type=int, default=30, help='how far back (30, at most 120)')
    c = add('experience', 'What is kept of the experience behind a to-do (seen, proposed, shown, decided, executed, outcome, learned) and what is not; read-only',
            cmd_experience)
    c.add_argument('id', help='to-do id or a unique start of it')
    c.add_argument('--as-of', help='only what was written by then: a day (2026-10-05) or a time (2026-10-05T14:30:00+02:00)')
    c.add_argument('--detail', action='store_true', help="also each tool call's and memory read's own rows")
    c = add('experience-situation', 'One situation from a message outward: its conversation, every to-do built on it and what a review made no to-do of; read-only',
            cmd_experience_situation)
    c.add_argument('id', help='message (event) id')
    c.add_argument('--as-of', help='only what was written by then: a day (2026-10-05) or a time (2026-10-05T14:30:00+02:00)')
    c.add_argument('--detail', action='store_true', help="also each tool call's and memory read's own rows")
    c = add('experience-coverage','How many of each kind of gap the to-dos\' experiences have, numbers only; read-only', cmd_experience_coverage)
    c.add_argument('--as-of', help='count as of a day or a time')
    c.add_argument('--limit', type=int, help='only the newest that many to-dos')
    c = add('admin', "How many messages Admin's reader would take and how many days that is; numbers only, read-only, no model call", cmd_admin)
    c.add_argument('what', choices=['count'])
    add('careful-names', 'How many people the setting careful_names would tell apart, and why; numbers only, read-only, nothing is changed', cmd_careful_names)
    c = add('journal-scan', 'How many kept tool calls and run evidence rows written before journal_scrub hold a secret, a one-time code or a signed URL; counts only, read-only',
            cmd_journal_scan)
    c.add_argument('--limit', type=int, help='only the newest that many rows of each')
    c = add('reviews', 'Check backlog and recent check runs', cmd_reviews)
    c.add_argument('--limit', type=int, default=10)
    c = add('feedback', 'Recent owner decisions and written feedback', cmd_feedback)
    c.add_argument('--limit', type=int, default=20)
    c = add('meeting-notes', "A calendar meeting's Notes or Transcript: a day's meetings, one's notes and transcript, or add one from a Markdown file", cmd_meeting_notes)
    c.add_argument('--day', help='YYYY-MM-DD: list that day\'s meetings (default today)')
    c.add_argument('--query', help='only meetings whose title has these words')
    c.add_argument('--event', type=int, help="the meeting's event id")
    c.add_argument('--field', choices=('notes', 'transcript'), default='notes',
                   help='notes: a summary, decisions, action items; transcript: what was said, word for word (default notes)')
    c.add_argument('--file', help='Markdown file to add, or - for stdin (replaces what that field has)')
    c.add_argument('--append', action='store_true', help='add below what that field has')
    c.add_argument('--remove', action='store_true', help='take that field off')
    c = add('prepare', 'Save a short preparation (max 1000 chars) on an accepted task', cmd_prepare)
    c.add_argument('id')
    c.add_argument('--next-action', help='JSON file containing an exact email draft or original-page link; prepares only')
    source = c.add_mutually_exclusive_group(required=True)
    source.add_argument('--body')
    source.add_argument('--file', help='file with the text, or - for stdin')
    c = add('check', 'Check now: every source reads now and a check of what came in starts, outside the usual rhythm', cmd_check)
    c.add_argument('--wait', action='store_true', help='wait until it is done and say what it found')
    add('preview', f'First run: one check of the last {assistant.PREVIEW_DAYS} days, shown here and on the dashboard; nothing is sent', cmd_preview)
    c = add('enrich', 'Organization and work contact data from your enrichment service: status, or look up one domain now', cmd_enrich)
    c.add_argument('domain', nargs='?', help='a domain to look up now, like globex.com')
    c = add('details', "Where someone's details come from: each source's value, what it was before and why it changed", cmd_details)
    c.add_argument('name', help='a name, an email address or an id')
    c.add_argument('--all', action='store_true', help='every change, also of a source whose value is not shown')
    c = add('roles', 'Note what your closest people and organizations are to you, from your messages with them (also part of profile)', cmd_roles)
    c.add_argument('--again', action='store_true', help='run again even if it just ran')
    c = add('profile', 'Draft how you write and what matters to you from your own messages, for USER.md (you see it first), then note what your closest people are to you', cmd_profile)
    c.add_argument('--again', action='store_true', help='make a new draft even if one was just made')
    c.add_argument('--yes', action='store_true', help='save the draft without asking')
    c.add_argument('--all', action='store_true', help='keep every line, even past the 4,000 characters chats load')
    c.add_argument('--workspace', help='OpenClaw workspace with USER.md (default: OPENCLAW_WORKSPACE or ~/.openclaw/workspace)')
    c = add('connect', 'Set up a source: sign-in or key, IDs, a test read and the first sync', cmd_connect)
    c.add_argument('source', nargs='?', help='gmail, calendar, outlook, outlook_calendar, imap (other email), icloud_calendar, caldav, '
                   'proton_calendar, ics (a calendar link), exchange, slack, crm, whatsapp, telegram (your Telegram '
                   'chats), signal, android, browser (from the dashboard), obsidian (desktop app, Obsidian Sync or a folder here), imessage '
                   '(on a Mac, or from the desktop app there), gateway '
                   'or a connector plugin')
    c.add_argument('--account', help='account id, to redo one of several or add another')
    add('doctor', 'Check the whole setup; every problem comes with its fix', cmd_doctor)
    c = add('telegram', 'Telegram is optional: turn to-do delivery there off or back on (the dashboard app works either way)', cmd_telegram)
    c.add_argument('state', choices=('status', 'on', 'off', 'hand-over', 'take-back'), help='hand-over and take-back: only for whoever runs The Machine’s own bot')
    c.add_argument('owner', nargs='?', help='with on: your Telegram user ID')
    c.add_argument('--remove-bot', action='store_true', help='with off: also delete the Telegram bot and its token from OpenClaw')
    c = add('ai', 'The AI your Machine works with: your ChatGPT or Claude plan, or an API key (asked for, or on stdin)', cmd_ai)
    c.add_argument('use', nargs='?', choices=('chatgpt', 'claude', 'anthropic', 'openai', 'google', 'mistral', 'openrouter'))
    c.add_argument('--model', help='one of its models, instead of the usual one')
    c = add('openclaw', 'Turn OpenClaw off on this Machine once nothing here needs it, leave it only the ChatGPT sign-in (lean), leave it to you alone (unused), or bring it back', cmd_openclaw)
    c.add_argument('state', choices=('status', 'off', 'lean', 'sign-ins', 'unused', 'back'))
    c.add_argument('--yes', action='store_true', help='with off, lean or unused: you know what does less without OpenClaw (status lists it)')
    c.add_argument('--without-key-guard', action='store_true', help='with unused: also take out the small part that blanks keys in OpenClaw’s chats')
    c.add_argument('--now', action='store_true', help='with back: at once, also when work goes on, which is cut off then')
    c = add('hours', 'Your work hours: work days, when The Machine may message you, when snoozes land, the digest and time zone', cmd_hours)
    c.add_argument('--days', help='work days, like mon-fri, sun-thu or mon,tue,thu')
    c.add_argument('--start', help='messages from this time, like 08:00')
    c.add_argument('--end', help='until this time, like 23:00 (may be past midnight)')
    c.add_argument('--morning', help='when Tomorrow, 3 days and 1 week snoozes land, like 09:00')
    c.add_argument('--digest', help='morning digest time, like 08:30')
    c.add_argument('--evening', metavar='HH:MM', help="the evening digest's time (auto: 15 minutes before the end of the hours)")
    c.add_argument('--timezone', help='IANA time zone, like Europe/Brussels')
    c.add_argument('--no-restart', action='store_true', help='save only; the service picks it up at its next restart')
    c = add('export', 'Everything The Machine knows and how it is set up, in one encrypted archive to move to another computer', cmd_export)
    c.add_argument('--keys', action='store_true', help='include keys and tokens, with a passphrase you pick (without: an export code is made for you)')
    c.add_argument('--out', default='.', help='folder to write the archive to (default: here)')
    c.add_argument('--estimate', action='store_true', help='only say how big it would be')
    c = add('export-knowledge', 'What The Machine learned, as Markdown, JSONL and CSV for another AI (no keys, no message text unless asked)',
            cmd_export_knowledge)
    c.add_argument('--out', default='.', help='folder to write it to (default: here)')
    c.add_argument('--folder', action='store_true', help='write a folder instead of a .zip')
    c.add_argument('--messages', action='store_true', help='also the text of each source message')
    c.add_argument('--private', action='store_true', help='also private threads, Only-you projects and Careful team content')
    c.add_argument('--encrypt', action='store_true', help='encrypt the .zip with a passphrase you pick')
    c = add('import', 'Put an export back on this computer (a fresh install)', cmd_import)
    c.add_argument('archive', nargs='?', help='the .tar.gz.enc file (older .zip and .tar.gz exports too)')
    c.add_argument('--finish', action='store_true', help="put OpenClaw's conversations in place after stopping the OpenClaw Gateway")
    c.add_argument('--staged', action='store_true', help='the export uploaded in Settings, Export (stop the service first)')
    c.add_argument('--force', action='store_true', help='replace a setup that already has sources (a copy of it is kept)')
    c = add('backup', 'The built-in nightly backup with restic, off until set up, and your recovery key', cmd_backup)
    c.add_argument('action', choices=('status', 'setup', 'now', 'check', 'key', 'restore'),
                   help='setup: turn it on and show your recovery key; now: a snapshot now; check: a restore check now; '
                        'key: a new recovery key; restore: put a snapshot back on a fresh install (stop the service first)')
    c.add_argument('--repository', help='with setup and restore: where the backups go, a folder or any restic repository')
    c.add_argument('--save', help='with setup and key: write the recovery key to this file instead of showing it')
    c.add_argument('--snapshot', help='with restore: this snapshot instead of the newest')
    c.add_argument('--earlier-key', action='store_true', help='with restore: also ask for the key a snapshot from before a key change was made with')
    c.add_argument('--env-file', help="with restore: a file of KEY=value lines a cloud repository needs (its access keys)")
    c.add_argument('--restricted', action='store_true', help='with restore: go on when its journal of deletions and permissions '
                   'taken back can not be used; the Machine starts restricted and what went after the snapshot may be back')
    c.add_argument('--restic', help='the restic program, when it is not on the PATH')
    c = add('fleet-pair', 'Pair this Machine with your account for a Fleet, with a code from that account', cmd_fleet_pair)
    c.add_argument('code', help='the pairing code, like ABCD-EFGH')
    c.add_argument('--label', help='a name for this Machine there (default: this computer\'s name)')
    c.add_argument('--network', '--relay', help=argparse.SUPPRESS)  # ignored: commands copied from before the Network was built in
    c = add('pair', 'Pair this Machine with your account: opens a page there, shows the code to compare and waits for you', cmd_pair)
    c.add_argument('--label', help='a name for this Machine there (default: this computer\'s name)')
    c = add('unpair', 'Unpair this Machine from your account (asks first)', cmd_unpair)
    c.add_argument('--yes', action='store_true', help='without the question')
    c = add('passkey', 'Add a passkey for this Machine\'s address for AIs, in this computer\'s browser; `reset` removes them all', cmd_passkey)
    c.add_argument('what', nargs='?', choices=['reset'], help='remove every passkey (connected AIs stay connected)')
    c = add('open', 'Open your dashboard in this computer\'s browser, without Tailscale', cmd_open)
    c.add_argument('--link', action='store_true', help='print the link instead; it works once, for 2 minutes')
    c.add_argument('--if-browser', action='store_true', help='do nothing when this computer has no browser to open it in')
    c.add_argument('--sign-out', action='store_true', help='sign every browser on this computer out of it')
    c = add('page-new', 'With Pages on: a private page the owner asked for in a to-do chat, kept up to date from their messages',
            cmd_page_new)
    c.add_argument('--request', required=True, help='what the page should keep track of, in the owner\'s words')
    c = add('connector-build', 'With connector writing on: have a new connector written, from what stands on stdin as JSON (used by a hosted Machine)', cmd_connector_build)
    c.add_argument('--state', metavar='JOB', help='how that build stands')
    c.add_argument('--wait', action='store_true', help='answer when it is over')
    add('skills', 'Skills your agent follows: yours, proposed and shared ones (edit them on the dashboard: Learning, Skills)', cmd_skills)
    c = add('skills-propose', 'Propose a skill from repeated work; it stays off until the owner approves it on the dashboard. Check '
                              '`assistant skills` first: --update when one of theirs does the same job, --related when one is a separate job next to it, else --new',
            cmd_skills_propose)
    c.add_argument('--name', help='short name, like "Answer pricing questions" (not with --update: it keeps its name)')
    c.add_argument('--description', help='one line: when to use it (not with --update)')
    c.add_argument('--update', help='one of the owner\'s own skills that already does this job: the first call shows its instructions, '
                                    'then send the whole skill rewritten as one with --base')
    c.add_argument('--base', help='with --update: the version the first call gave')
    c.add_argument('--related', help='a skill next to this one (a separate job, like the other direction of an exchange)')
    c.add_argument('--relation', help='with --related: how they relate, one short line')
    c.add_argument('--new', action='store_true', help='none of the skills here does this job')
    c.add_argument('--file', required=True, help='markdown file with the instructions, or - for stdin')
    c.add_argument('--why', help='one line for the owner: what repeated work this comes from')
    c.add_argument('--job', help='the preparation job id, when a to-do asked for this skill: its card then offers Create skill '
                                 '(a newer proposal from the same to-do replaces its earlier one)')
    c.add_argument('--asked', action='store_true', help='with --job: the owner asked for this skill in the message that started this run')
    c = add('skills-found', 'Report from the Find my skills turn: the owner\'s account skills and the ones worth importing', cmd_skills_found)
    c.add_argument('--run', required=True, help='the skills run ID from the turn\'s message')
    c.add_argument('--file', required=True, help='the JSON report, or - for stdin')
    c = add('task-import', 'Add a task someone sent you by email, from its link (opens your dashboard to confirm)', cmd_task_import)
    c.add_argument('link', help="the task link from the email, in quotes: 'https://…/t/…#k=…'")
    c = add('service', 'The background service: status, start, stop, restart or its logs (systemd on Linux, launchd on macOS)', cmd_service)
    c.add_argument('action', choices=('status', 'start', 'stop', 'restart', 'logs'))
    c.add_argument('-n', '--lines', type=int, default=50, help='with logs: how many lines')
    c.add_argument('-f', '--follow', action='store_true', help='with logs: keep printing new lines')
    c = add('message-key', 'Where the message key is kept: status, to-keyring (the desktop keyring, Linux) or to-file (back next to the database)', cmd_message_key)
    c.add_argument('action', choices=('status', 'to-keyring', 'to-file'))
    c.add_argument('--keep-in-keyring', action='store_true', help='with to-file: leave a copy in the keyring')
    c = add('support-bundle', 'Save versions, doctor and recent logs in one file to send when asking for help; no keys or tokens', cmd_support_bundle)
    c.add_argument('--out', help='folder to save it in (default: here; on Windows WSL your Windows Desktop)')
    c = add('report-bug', 'Write up a problem with The Machine the owner told you about, for them to check and send from Report a bug', cmd_report_bug)
    c.add_argument('words', help='what the owner said, in their words')
    c.add_argument('--summary', help='one plain sentence')
    c = add('office-check', 'Check that files open before you upload or attach them: Excel, Word, PowerPoint and PDF (LibreOffice '
                            'opening a file is not enough; it forgives what Excel refuses)', cmd_office_check)
    c.add_argument('files', nargs='+')
    c = add('xlsx-set', 'Make an Excel file from another by setting some cells, keeping everything else as it was (styles, '
                        'formulas, the parts Excel needs); formulas recalculate when it opens', cmd_xlsx_set)
    c.add_argument('source', help='the .xlsx to start from, like last month\'s invoice')
    c.add_argument('target', help='the new .xlsx (its own name, like the earlier ones)')
    c.add_argument('cells', nargs='+', help="CELL=VALUE: a number, a date as YYYY-MM-DD, text, '... for text that looks like a number, "
                                            'or CELL= to clear it. A formula cell is refused: set the cells it uses')
    c.add_argument('--sheet', help='the sheet by name (default: the first)')
    c = add('raw', 'Call any non-owner service action with JSON args', cmd_raw)
    c.add_argument('action')
    c.add_argument('args', nargs='?', help='JSON object')
    return p


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        args.func({} if args.func in (cmd_doctor, cmd_import, cmd_service, cmd_support_bundle, cmd_office_check, cmd_xlsx_set) else load_config(args.config), args)
    except CliError as error:
        sys.exit(f'assistant: {error}')
    except BrokenPipeError:
        pass


if __name__ == '__main__':
    main()
