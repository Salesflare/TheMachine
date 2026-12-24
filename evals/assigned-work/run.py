"""Does the batched review make a to-do of work that a tool gives the owner (a GitHub review request, a Linear issue, a
Trello card, a Shortcut story, a Slack or doc mention), and none of the look-alikes (a colleague's, done, merged, for
everyone)? Made-up rows, with their words as each connector writes them. `dev` was used to find the fix, `new` was written
before any fix was tried. Throwaway stores; nothing is sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/assigned-work/run.py --model gpt-6-luna --effort none [--sets dev] [--rounds 10]"""
import importlib.util
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('support_asks_run', HERE.parent / 'support-asks/run.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
from connectors import shortcut as connectors_shortcut, trello as connectors_trello  # noqa: E402, once support-asks set the path
support_event = base.event
INES, PIA, ALEX = '5f0c1a2b-1111-4a6b-9c3d-000000000001', '5f0c1a2b-2222-4a6b-9c3d-000000000002', '5f0c1a2b-3333-4a6b-9c3d-000000000003'
PEOPLE = {INES: 'Ines Carvalho', PIA: 'Pia Sommer', ALEX: 'Alex Moreau'}


def row(key, hour, kind, title, body, meta):
    return {'key': key, 'account': 'work', 'kind': kind, 'at': base.at(hour), 'from': '', 'row': {'title': title, 'body': body, 'metadata': meta}}


def github(key, hour, reason, what, number, title, text, status='open', author='alexmoreau', comment=None):
    """connectors/github.py sync."""
    by, said = comment or ('', '')
    body = '\n\n'.join(x for x in [f"{what} in lumenpress/editor ({status}); why you got it: {reason.replace('_', ' ')}.", text,
                                   f'Latest comment by {by}:\n{said}' if by else ''] if x)
    return row(key, hour, 'github.notification', f'[editor] {title}', body,
               {'repo': 'lumenpress/editor', 'reason': reason, 'type': what, 'number': number, 'author': author, 'state': status, 'from': by or author,
                'from_me': False, 'source_url': f'https://github.com/lumenpress/editor/{"pull" if what == "PullRequest" else "issues"}/{number}'})


def linear(key, hour, kind, title, body, state='Todo', done=False, sender='Alex Moreau'):
    """connectors/linear.py assigned_events and inbox_events."""
    return row(key, hour, kind, f'LUM-{hour[-2:]} {title}', body,
               {'provider': 'linear', 'issue_id': 'i' + key, 'identifier': f'LUM-{hour[-2:]}', 'issue_title': title, 'team': 'Product', 'state': state, 'done': done,
                'to': 'ines@lumenpress.example', 'from': f'{sender} <{sender.split()[0].lower()}@lumenpress.example>', 'from_name': sender,
                'source_url': f'https://linear.app/lumenpress/issue/LUM-{hour[-2:]}', **({'task': True} if kind == 'linear.issue' else {})})


def notion(key, hour, title, status, due=None):
    """connectors/notion.py: a task assigned to the owner."""
    done = status == 'Done'
    body = 'Assigned to you in Notion. ' + (f'Due {due}.' if due else 'No due date.') + f' Status: {status}.' + (' Done in Notion.' if done else '')
    return row(key, hour, 'notion.task', title, body, {'provider': 'notion', 'file_id': 'f' + key, 'doc_title': title, 'task': True, 'due': due, 'status': status, 'done': done})


class Helpers:
    SourceError = ValueError
    now = staticmethod(lambda: base.at('17:00'))


def shortcut(key, hour, title, before, after, owners, text, deadline=''):
    """As connectors/shortcut.py moves writes it."""
    story = {'id': 41, 'name': title, 'owner_ids': owners, 'requested_by_id': ALEX, 'deadline': deadline, 'workflow_state_id': 500000012,
             'completed': after == 'Done', 'description': text}
    move = {'id': 'h' + key, 'changed_at': base.at(hour), 'member_id': ALEX, 'actor_name': PEOPLE[ALEX],
            'references': [{'entity_type': 'workflow-state', 'id': 11, 'name': before}, {'entity_type': 'workflow-state', 'id': 12, 'name': after}],
            'actions': [{'entity_type': 'story', 'id': 41, 'name': title, 'changes': {'workflow_state_id': {'old': 11, 'new': 12}}}]}
    source = types.SimpleNamespace(get=lambda path: [move], account={'id': 'work'}, workspace='lumenpress')
    found, = connectors_shortcut.moves(source, story, {'since': base.at('00:00'), 'until': base.at('23:00')}, {'id': INES}, Helpers)
    return row(key, hour, 'shortcut.move', found['title'], found['body'], found['metadata'])


def trello(key, hour, title, action, **data):
    """As connectors/trello.py event writes it."""
    item = {'id': 'a' + key, 'type': action, 'date': base.at(hour), 'memberCreator': {'id': 'm3', 'fullName': PEOPLE[ALEX]},
            'data': {**data, 'card': {'id': 'c' + key, 'name': title, 'shortLink': 'AbCd1234'}}}
    found = connectors_trello.event({'id': 'work'}, item, {'id': 'b1', 'name': 'Launch'}, Helpers)
    return row(key, hour, 'trello.action', found['title'], found['body'], found['metadata'])


def slack(key, hour, body, sender='Alex Moreau', channel='launch'):
    """machine/sources/slack.py, with names in place of ids as slack_named shows them."""
    return row(key, hour, 'slack.message', f'Slack #{channel}', body, {'channel_name': channel, 'channel_id': 'C0' + channel.upper(), 'conversation_type': 'channel',
                                                                       'ts': f'17650{hour.replace(":", "")}.000100', 'sender_display': sender, 'from_me': False})


def doc(key, hour, title, body, sender='Alex Moreau'):
    """connectors/docs.py: a comment that mentions the owner."""
    return row(key, hour, 'docs.mention', title, body, {'provider': 'google', 'file_id': 'd' + key, 'comment_id': 'x' + key, 'doc_title': title, 'from': f'{sender} <alex@lumenpress.example>',
                                                        'from_name': sender, 'to': 'ines@lumenpress.example', 'owned': False, 'mention': True})


def event(m, one):
    if 'row' not in m:
        return support_event(m, one)
    return {'account_id': m['account'], 'source_id': one['machine'] + '-' + m['key'], 'kind': m['kind'],
            'occurred_at': base.dt.datetime.fromisoformat(m['at']).astimezone(base.dt.timezone.utc).isoformat(), **m['row'], 'deleted': False}


def member(name):
    return {'id': 'm1' if name.startswith('Ines') else 'm2', 'name': name}


base.event = event
base.SETS = {
    'dev 1': ([
        github('A1', '08:11', 'review_requested', 'PullRequest', 812, 'Export posters as SVG', 'Adds an SVG export next to PDF. Text stays selectable.'),
        github('A2', '08:42', 'assign', 'Issue', 799, 'Print preview is empty on Safari', 'Steps: open any poster, choose Print. The preview stays white on Safari 19.', author='piasommer'),
        github('A3', '09:13', 'mention', 'Issue', 640, 'Which paper sizes do we launch with', 'List of sizes for the first release.', comment=('alexmoreau', '@inescarvalho can you decide between A3 and 50x70 for the launch? I need it to finish the presets.')),
        github('A4', '09:44', 'team_mention', 'PullRequest', 815, 'Update the icon set', 'Icons from the new set.', comment=('alexmoreau', '@lumenpress/team merging this one tonight, nothing needed from anyone.')),
        github('A5', '10:15', 'review_requested', 'PullRequest', 801, 'Faster font loading', 'Loads fonts only when used.', status='merged', comment=('piasommer', 'Reviewed and merged, thanks Alex.')),
        github('A6', '10:46', 'author', 'PullRequest', 790, 'Copy for the welcome page', 'New welcome text.', status='merged', author='inescarvalho', comment=('piasommer', 'Merged, reads well.'))],
        [(('A1',), True, 'GitHub review request'), (('A2',), True, 'GitHub assignment'), (('A3',), True, 'GitHub mention'), (('A4',), False, 'for the team'), (('A5',), False, 'merged'), (('A6',), False, 'merged')]),
    'dev 2': ([
        linear('B1', '08:21', 'linear.issue', 'Write the launch email', 'Assigned to you in Linear. Status: Todo. Due 2026-12-15. Priority: High. Assigned to Ines Carvalho.\n\nShort mail to the 400 people on the list, with the discount code.'),
        linear('B2', '08:52', 'linear.issue', 'Choose the invoice template', 'Your Linear issue changed. Status: Done. Assigned to Ines Carvalho. Done in Linear.', state='Done', done=True),
        linear('B3', '09:23', 'linear.review', 'Pricing page copy', 'Alex Moreau asked for your review.\n\nThe three plans are in, please check the wording of the refund line.\n\nStatus: In Review. Assigned to Alex Moreau.', state='In Review'),
        linear('B4', '09:54', 'linear.comment', 'Pricing page copy', 'Alex Moreau: I took the photos from the old page, all good now.\n\nStatus: In Progress. Assigned to Alex Moreau.', state='In Progress'),
        notion('B5', '10:25', 'Pick the winners of the poster contest', 'Not started', '2026-12-18'),
        notion('B6', '10:56', 'Order the banner', 'Done')],
        [(('B1',), True, 'Linear assignment'), (('B2',), False, 'done'), (('B3',), True, 'Linear review request'), (('B4',), False, "a colleague's"), (('B5',), True, 'Notion task'), (('B6',), False, 'done')]),
    'dev 3': ([
        shortcut('C1', '08:31', 'Checkout shows the wrong tax for Norway', 'In Review', 'Needs changes', [INES], 'The rate is 25 percent, the page uses 21. Fix before the next release.', '2026-12-14'),
        shortcut('C2', '09:02', 'Import palettes from a file', 'In Review', 'Needs changes', [PIA], 'Accept ASE and JSON. The review found that JSON fails.'),
        trello('C3', '09:33', 'Book the stand for the fair', 'addMemberToCard', idMember='m1', member=member('Ines Carvalho')),
        trello('C4', '10:04', 'Print the flyers', 'addMemberToCard', idMember='m2', member=member('Pia Sommer')),
        slack('C5', '10:35', '@Ines Carvalho can you approve the fair budget today? It is 1,800 euros all in.'),
        slack('C6', '11:06', '@Pia Sommer can you send me the final logo files?', channel='design'),
        doc('C7', '11:37', 'Launch plan', 'Alex Moreau: @ines@lumenpress.example please fill in the dates for the press part.')],
        [(('C1',), True, 'Shortcut story'), (('C2',), False, "a colleague's"), (('C3',), True, 'Trello card'), (('C4',), False, "a colleague's"), (('C5',), True, 'Slack mention'),
         (('C6',), False, "a colleague's"), (('C7',), True, 'doc mention')]),
    'new 1': ([
        github('D1', '08:14', 'review_requested', 'PullRequest', 833, 'Undo for deleted pages', 'Keeps deleted pages for 30 days so they can come back.', author='piasommer', comment=('piasommer', 'Ready for a look.')),
        github('D2', '08:45', 'assign', 'Issue', 828, 'Emoji are cut off in headings', 'Seen in Chrome and Firefox with the two largest sizes.'),
        github('D3', '09:16', 'mention', 'PullRequest', 830, 'Rate limit for the API', 'Limits each key to 60 calls a minute.', comment=('alexmoreau', '@inescarvalho is 60 a minute fine for the printing partners, or should they get more?')),
        github('D4', '09:47', 'assign', 'Issue', 700, 'Old help links', 'Links to the old help site.', status='closed', comment=('piasommer', 'All links are fixed, closing.')),
        github('D5', '10:18', 'comment', 'Issue', 655, 'Dark mode', 'Requests for a dark mode.', comment=('alexmoreau', 'I start on this in January.')),
        linear('D6', '10:49', 'linear.issue', 'Draft the reseller agreement', 'Assigned to you in Linear. Status: Todo. Priority: Medium. Assigned to Ines Carvalho.\n\nTwo pages, margin 20 percent, one year.')],
        [(('D1',), True, 'GitHub review request'), (('D2',), True, 'GitHub assignment'), (('D3',), True, 'GitHub mention'), (('D4',), False, 'done'), (('D5',), False, "a colleague's"), (('D6',), True, 'Linear assignment')]),
    'new 2': ([
        shortcut('E1', '08:24', 'Discount codes stop working at midnight', 'Backlog', 'To do this week', [INES], 'Codes end a day too early for customers in Asia.'),
        shortcut('E2', '08:55', 'Keyboard shortcuts for zoom', 'Backlog', 'To do this week', [PIA], 'Plus, minus and zero, as in other editors.'),
        shortcut('E3', '09:26', 'Remove the old signup page', 'In Review', 'Done', [INES], 'The new one is live.'),
        trello('E4', '09:57', 'Pick the photos for the catalog', 'addMemberToCard', idMember='m1', member=member('Ines Carvalho')),
        trello('E5', '10:28', 'Call the printer about the foil', 'commentCard', text='@inescarvalho they only want to talk to you about the price, can you call them before Friday?'),
        trello('E6', '10:59', 'Clean up the photo archive', 'addMemberToCard', idMember='m2', member=member('Pia Sommer')),
        notion('E7', '11:20', 'Write the year review for the team', 'To do', '2026-12-21')],
        [(('E1',), True, 'Shortcut story'), (('E2',), False, "a colleague's"), (('E3',), False, 'done'), (('E4',), True, 'Trello card'), (('E5',), True, 'Trello mention'), (('E6',), False, "a colleague's"), (('E7',), True, 'Notion task')]),
}


if __name__ == '__main__':
    base.main()
