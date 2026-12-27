"""Every source reads well in the message viewer (machine/store/message_view.py, dashboard/events-email.js): each event
kind declares its view (email, chat, notification or card), and one made-up message of every kind keeps the rules:
no raw ids, Unix times or internal type names; nothing said twice; Slack's link brackets and ids gone; mail headers out
of the body; the real author, not the notifying bot. A new connector kind fails here until it has a view and a sample.
The dashboard test (test_message_view_dashboard.mjs) renders the same samples (dump()). All names and data are made up."""
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
from machine.store import message_view, views  # noqa: E402
from machine.sources.connectors import connector_services, load_connector  # noqa: E402
from machine.sources.salesflare import salesflare_email_event  # noqa: E402
import machine.main as machine_main

AT = '2026-11-10T14:01:00+00:00'
GH_ISSUE = ('Exports stop at 10,000 rows. Steps:\n\n1. Open **Reports**\n2. Run `export --all`\n\n'
            '```\nError: limit reached\n```\n\nExpected: every row, see [the docs](https://docs.example/exports).')


def ev(account, sid, kind, title, body, **meta):
    return {'account_id': account, 'source_id': sid, 'kind': kind, 'occurred_at': AT, 'title': title, 'body': body,
            'deleted': False, 'metadata': meta}


# One message of every kind the viewer opens. Key: the kind (a second sample of a kind as kind#name).
SAMPLES = {
    'gmail.message': ev('mail', 'g1', 'gmail.message', 'Booth quote for the spring fair',
                        'Hi Robin,\n\nHere is the quote for the booth.\nIt includes the stand and two chairs.\n\nBest,\nAvery',
                        **{'from': 'Avery Stone <avery@booths.example>', 'to': 'Robin Hale <robin@owner.example>, Dana Reyes <dana@owner.example>',
                           'cc': 'Mira Holt <mira@owner.example>', 'source_url': 'https://mail.google.com/mail/u/0/#all/g1'}),
    'gmail.message#bare': ev('mail', 'g2', 'gmail.message', 'Fair stand sizes',
                             'Hi,\n\nThe stand comes in two sizes.\n\nAvery',
                             **{'from': 'avery@booths.example', 'to': 'robin@owner.example, nobody@unknown.example',
                                'source_url': 'https://mail.google.com/mail/u/0/#all/g2'}),
    'gmail.message#group': ev('mail', 'g3', 'gmail.message', 'Stand for the autumn fair',
                              'Hi,\n\nIs there still a stand free?\n\nPat',
                              **{'from': "\"'Pat Shop' via hello@team.example readers\" <hello@team.example>", 'to': 'hello@team.example',
                                 'source_url': 'https://mail.google.com/mail/u/0/#all/g3'}),
    # Details only when it adds something: To that is the address the header line shows ('"x" <x>'), a Reply-To to the
    # sender itself and a Sender on the sender's own domain add nothing, so no Details at all
    'gmail.message#to-only': ev('mail', 'g4', 'gmail.message', 'Volunteer day in spring',
                                'Hello,\n\nWe are planning a volunteer day.\n\nLee',
                                **{'from': 'Lee Park <lee@cause.example>', 'to': '"desk@owner.example" <desk@owner.example>',
                                   'reply-to': 'lee@cause.example', 'sender': 'bounces@lists.cause.example',
                                   'source_url': 'https://mail.google.com/mail/u/0/#all/g4'}),
    # a Reply-To elsewhere and a mail service's Sender: Details has those two rows, and no To row
    'gmail.message#reply-to': ev('mail', 'g5', 'gmail.message', 'This week in the paper',
                                 'Hi,\n\nHere is what we wrote this week.\n\nThe desk',
                                 **{'from': 'News Desk <news@paper.example>', 'to': 'desk@owner.example',
                                    'reply-to': 'Reader Team <readers@paper.example>', 'sender': 'bounce-77@mail2.sendhub.example',
                                    'source_url': 'https://mail.google.com/mail/u/0/#all/g5'}),
    # Cc with a name the header line shortens: a Cc row, no To row
    'gmail.message#cc': ev('mail', 'g6', 'gmail.message', 'Studio photos are ready',
                           'Hi,\n\nThe photos from the shoot are ready to pick.\n\nKai',
                           **{'from': 'Kai Brook <kai@studio.example>', 'to': 'desk@owner.example',
                              'cc': 'Noor Vance <noor@studio.example>, ops@studio.example', 'bcc': 'archive@owner.example',
                              'source_url': 'https://mail.google.com/mail/u/0/#all/g6'}),
    # Outlook mail reads through the same headers: it opens in Outlook, with Outlook's mark
    'gmail.message#outlook': ev('mail', 'g7', 'gmail.message', 'Room booking for Thursday',
                                'Hi,\n\nThe meeting room is booked for Thursday.\n\nJo',
                                **{'from': 'Jo Marsh <jo@office.example>', 'to': 'desk@owner.example',
                                   'source_url': 'https://outlook.office.com/mail/inbox/id/g7'}),
    'salesflare.email': salesflare_email_event(
        {'id': 'crm', 'user_id': 1, 'email': 'owner@example.com', 'app_base': 'https://app.salesflare.example'},
        {'id': 1}, {}, {'id': 1, 'time': AT, 'email': {'user_id': 2, 'subject': 'Checking in on your setup',
         'addresses': {'from': {'name': 'Sam Rivera', 'email': 'sam@client.example'},
                       'to': [{'name': 'Dana Reyes', 'email': 'dana@team.example'},
                              {'name': 'Mira Holt', 'email': 'mira@team.example'}]},
         'body': [{'type': 'text/html', 'content': '<div>Hi Dana,</div><div><br></div>'
                   '<div>How is the setup going?</div><div>Anything we can help with?</div>'
                   '<p>&nbsp;</p><div>Thanks,<br><br>Sam</div><p></p>'}]}}),
    'slack.message': ev('slack', 'C1:1.1', 'slack.message', '#development-planning: Planning for :spiral_calendar_pad: next week',
                        'Planning for :spiral_calendar_pad: next week\nFeatures: <@U0KITNAVA1> and <@U0NOBODY01>, see <https://tracker.example/b/12|the board>'
                        ' and <https://tracker.example/b/13>. *Ship it* _soon_ ~maybe~ in <#C0GENERAL1|general> <!here>',
                        **{'channel_name': 'development-planning', 'conversation_type': 'channel', 'channel_id': 'C1',
                           'user_id': 'U0ROBIN001', 'sender_display': 'Rowan Vale', 'source_url': 'https://acme.slack.example/archives/C1/p11'}),
    'whatsapp.message': ev('wa', 'w1', 'whatsapp.message', 'Climbing crew',
                           'Who is in for Saturday?\nMeet at the main entrance.\n\nBring your own *gear*.',
                           **{'chat_name': 'Climbing crew', 'chat_id': '1203@g.us', 'sender_display': 'Sasha Brook', 'from': 'Sasha Brook'}),
    'telegram.message': ev('tg', 't1', 'telegram.message', 'Milo Grant', 'Landed, see you at 6',
                           **{'chat_name': 'Milo Grant', 'chat_id': '42', 'sender_display': 'Milo Grant'}),
    'teams.message': ev('teams', 'tm1', 'teams.message', 'Launch room: Ready for review', 'Ready for review',
                        **{'chat_name': 'Launch room', 'sender_display': 'Kit Navarro', 'source_url': 'https://teams.example/l/1'}),
    'linkedin.message': ev('li', 'l1', 'linkedin.message', 'Dana Wolfe', 'Thanks for connecting!',
                           **{'chat_name': 'Dana Wolfe', 'conversation_id': 'c1', 'sender_display': 'Dana Wolfe'}),
    'x.dm': ev('x', 'xd1', 'x.dm', 'Pat Lowe', 'Is the beta still open?', **{'chat_name': 'Pat Lowe', 'conversation_id': 'x1', 'sender_display': 'Pat Lowe'}),
    'x.mention': ev('x', 'xm1', 'x.mention', 'Pat Lowe mentioned @owner', 'Loving the new release, @owner', **{'from': 'Pat Lowe'}),
    'intercom.conversation': ev('ic', '9101', 'intercom.conversation', 'Hi, how do I export my contacts?',
                                'Jordan Lake\nFacebook\nHi, how do I export my contacts?\n'
                                'We are moving to a new workspace and want to take along the notes and tags our team added.\n\n'
                                'I need the full list.\n'
                                '1794488402 · Fin · conversation_attribute_updated_by_admin: \n'
                                '1794488430 · Fin · comment: I can help with that. Which plan are you on?\n'
                                '1794488463 · Andrea Cole · assignment: Hi Jordan, what is the email of your account?\n'
                                '1794488500 · Jordan Lake · comment: jordan@lake.example',
                                **{'conversation_id': '9101', 'from': 'jordan@lake.example', 'from_name': 'Jordan Lake',
                                   'contact_name': 'Jordan Lake', 'created_at': 1794488400, 'channel': 'facebook',
                                   'source_url': 'https://app.intercom.example/a/inbox/w1/inbox/shared/all/conversation/9101'}),
    # opened by Intercom's Operator bot: stored from its relay address, the customer named beside it
    'intercom.conversation#bot': ev('ic', '9102', 'intercom.conversation', 'Question about invoices',
                                    'Question about invoices\n1794488430 · Fin · comment: Happy to help. What is the invoice number?',
                                    **{'conversation_id': '9102', 'from': 'operator+abc123@intercom.io', 'from_name': 'Fin',
                                       'contact_email': 'sam@reed.example', 'contact_name': 'Sam Reed', 'created_at': 1794488400,
                                       'source_url': 'https://app.intercom.example/a/inbox/w1/inbox/shared/all/conversation/9102'}),
    # opened by a teammate (a campaign): their words first, the contact's answer after
    'intercom.conversation#team': ev('ic', '9103', 'intercom.conversation', 'The fair’s program is out',
                                     'The fair’s program is out 🎪\n1794488700 · Toby Lark · comment: Which day is best for a school group?\n'
                                     '1794488800 · Mira Holt · note_and_unsnooze: They came last year too.',
                                     **{'conversation_id': '9103', 'from': 'mira@fair.example', 'from_name': 'Mira Holt', 'contact_email': 'toby@lark.example',
                                        'contact_name': 'Toby Lark', 'author_roles': {'Mira Holt': 'team', 'Toby Lark': 'customer'}, 'created_at': 1794488400,
                                        'channel': 'conversation', 'source_url': 'https://app.intercom.example/a/inbox/w1/inbox/shared/all/conversation/9103'}),
    'android.notification': ev('phone', 'n1', 'android.notification', 'Your daily digest is ready', 'Your daily digest is ready',
                               **{'package_name': 'com.medium.reader', 'app_name': 'Medium'}),
    # a group's summary notification, stored with its package id as the title (as older events were)
    'android.notification#summary': ev('phone', 'n2', 'android.notification', 'com.acmeshop.app', '',
                                       **{'package_name': 'com.acmeshop.app', 'app_name': 'com.acmeshop.app'}),
    'github.notification': ev('gh', 'n:1', 'github.notification', '[widgets] Exports stop at 10,000 rows when the report has filters',
                              'Issue in acme/widgets (open); why you got it: author.\n\n' + GH_ISSUE +
                              '\n\nLatest comment by sweeper[bot]:\nThis issue has had no activity for 30 days and will be closed.',
                              **{'repo': 'acme/widgets', 'reason': 'author', 'type': 'Issue', 'number': 812, 'state': 'open',
                                 'from': 'sweeper[bot]', 'source_url': 'https://github.example/acme/widgets/issues/812'}),
    'github.ci': ev('gh', 'ci:1', 'github.ci', '[widgets] Tests failed on main', 'Commit: Fix the export limit\nBy: kit',
                    **{'repo': 'acme/widgets', 'from': 'kit', 'source_url': 'https://github.example/acme/widgets/actions/runs/1'}),
    'github.check': ev('gh', 'check:acme/widgets:1', 'github.check', '[widgets] Tests failed on main',
                       'A failed check in acme/widgets, on main (the default branch).\nCommit 1a2b3c4: Fix the export limit\nBy: kit\n\n'
                       'Tests: unit, at the step "Run tests"\n```\nexpected 12 to equal 13\n```',
                       **{'repo': 'acme/widgets', 'from': 'kit', 'source_url': 'https://github.example/acme/widgets/actions/runs/2'}),
    'shortcut.move': ev('sc', 's1', 'shortcut.move', 'Export to CSV',
                        'Moved: In progress → Done\nCurrent story context (may be newer than this move):\nCurrent state ID: 500000012\n'
                        'Owner IDs: 6512c1d2-1111-4222-8333-944455556666\nRequested by: 6512c1d2-1111-4222-8333-944455556666\nDeadline: 2026-11-13T00:00:00Z\n'
                        'Blocked: False; completed: False\nOne file per month.',
                        **{'sender_display': 'Kit Navarro', 'from': '6512c1d2-1111-4222-8333-944455556666', 'source_url': 'https://app.shortcut.example/story/1'}),
    'trello.action': ev('tr', 'tr1', 'trello.action', 'Venue shortlist', 'Action: updateCard\nBoard: Spring fair\nlistAfter: {"id": "65f0c1d2e3a4b5c6d7e8f901", "name": "Doing"}\n'
                        'listBefore: {"id": "65f0c1d2e3a4b5c6d7e8f902", "name": "Ideas"}\nold: {"idList": "65f0c1d2e3a4b5c6d7e8f902"}',
                        **{'sender_display': 'Kit Navarro', 'from': '65f0c1d2e3a4b5c6d7e8f903', 'source_url': 'https://trello.example/c/1'}),
    'shop.order': ev('shp', 'shop-1', 'shop.order', 'Bean Collective', 'House Blend\nBreakfast Blend',
                     **{'store': 'beans.example', 'shopify': False, 'label': 'Order #1001', 'status': 'delivered', 'currency': 'EUR',
                        'line_items': [{'title': 'House Blend', 'variant': 'Whole bean / 1 kg', 'qty': 1, 'price': '24.50', 'link': None},
                                       {'title': 'Breakfast Blend', 'variant': '', 'qty': 2, 'price': '19.00', 'link': None}]}),
    'stripe.event': ev('st', 'st1', 'stripe.event', 'Payment failed: Harbor Ltd, 1,049.50 EUR',  # as stored before the codes read in words
                       'Payment failed: Harbor Ltd, 1,049.50 EUR.\nEmail: billing@harbor.example\nAttempt 1; no automatic retry scheduled.\n'
                       'Reason: subscription_create.',
                       **{'from': 'billing@harbor.example', 'customer_name': 'Harbor Ltd', 'source_url': 'https://dashboard.stripe.example/invoices/in_1'}),
    'salesforce.opportunity': ev('sf', 'o1', 'salesforce.opportunity', 'Deal: Harbor renewal', 'Stage: Proposal\nAmount: 12,000',
                                 **{'source_url': 'https://acme.salesforce.example/006'}),
    'salesforce.task': ev('sf', 't1', 'salesforce.task', 'Call back about pricing', 'Due: Friday\nWith: Sam Rivera', **{}),
    'salesforce.activity': ev('sf', 'a1', 'salesforce.activity', 'Intro meeting', 'With: Sam Rivera\n\nNotes:\nWants a demo', **{}),
    'salesflare.meeting': ev('crm', 'meeting:1', 'salesflare.meeting', 'Intro call', 'Notes: wants pricing', **{}),
    'zoom.summary': ev('zoom', 'z1', 'zoom.summary', 'Weekly sync', '## Summary\n- Ship the export fix\n- Plan the fair', **{}),
    'zoom.transcript': ev('zoom', 'z2', 'zoom.transcript', 'Weekly sync', 'Kit: Morning all\nRobin: Morning', **{}),
    'google_meet.notes': ev('meet', 'm1', 'google_meet.notes', 'Design review', '**Decisions**\n- Keep the blue', **{}),
    'google_meet.transcript': ev('meet', 'm2', 'google_meet.transcript', 'Design review', 'Kit: Shall we start?', **{}),
    'teams.notes': ev('teams', 'tn1', 'teams.notes', 'Planning', 'Action items: send the deck', **{}),
    'teams.transcript': ev('teams', 'tt1', 'teams.transcript', 'Planning', 'Kit: Hello', **{}),
    'granola.notes': ev('granola', 'gn1', 'granola.notes', 'Quarterly review', '## Action items\n\n- Send the pricing by Friday', **{}),
    'granola.transcript': ev('granola', 'gt1', 'granola.transcript', 'Quarterly review', "Kit: I'll send the pricing by Friday.", **{}),
    'fireflies.notes': ev('fireflies', 'fn1', 'fireflies.notes', 'Quarterly review', '## Overview\n\nPricing is still open.\n\n## Action items\n\n**Kit**\nSend the pricing by Friday (01:00)', **{}),
    'fireflies.transcript': ev('fireflies', 'ft1', 'fireflies.transcript', 'Quarterly review', "Kit: I'll send the pricing by Friday.", **{}),
    'notion.notes': ev('notion', 'nn1', 'notion.notes', 'Quarterly review', '# Quarterly review\n  - Send the pricing by Friday',
                       provider='notion', file_id='1' * 32, doc_title='Quarterly review'),
    'notion.transcript': ev('notion', 'nt1', 'notion.transcript', 'Quarterly review',
                            "[00:01] Kit: I'll send the pricing by Friday.\n- [ ] Kit sends the pricing", provider='notion', file_id='1' * 32,
                            doc_title='Quarterly review'),
    # a transcript the owner pasted on a meeting (machine/meetings/meeting_notes.py), with its raw stamps
    'meeting.transcript': ev('cal', 'transcript:1', 'meeting.transcript', 'Weekly sync',
                             '[0:00:00] Kit Navarro: Morning all.\n[0:00:03] Kit Navarro: Shall we start with the export fix?\n'
                             '[0:00:06] Robin Hale: Yes, it shipped yesterday.\n[0:01:30] Kit Navarro: Great, then the fair.', **{}),
    'docs.comment': ev('docs', 'd1', 'docs.comment', 'Q4 plan', 'On: “launch in May”\n\nKit Navarro: Should this be June?',
                       **{'source_url': 'https://docs.google.com/document/d/1'}),
    'docs.mention': ev('docs', 'd2', 'docs.mention', 'Q4 plan', 'Kit Navarro: @Robin can you check the numbers?',
                       **{'source_url': 'https://docs.google.com/document/d/1'}),
    'docs.suggestion': ev('docs', 'd3', 'docs.suggestion', 'Q4 plan', 'Kit Navarro suggested: replace “May” with “June”', **{}),
    'docs.shared': ev('docs', 'd4', 'docs.shared', 'Budget 2027', 'Kit Navarro shared it with you',
                      **{'source_url': 'https://acme.sharepoint.com/x'}),
    'docs.page': ev('docs', 'page:d5', 'docs.page', 'Q4 plan', 'Q4 plan\nLaunch in June, after the pricing review.\nOwner: Kit Navarro',
                    **{'provider': 'google', 'file_id': 'd5', 'owned': True, 'source_url': 'https://docs.google.com/document/d/d5/edit'}),
    'notion.comment': ev('notion', 'n1', 'notion.comment', 'Launch plan', 'Kit Navarro: Can we move this to **June**?',
                         **{'provider': 'notion', 'source_url': 'https://www.notion.so/Launch-plan-1'}),
    'notion.mention': ev('notion', 'n2', 'notion.mention', 'Partner brief', 'Kit Navarro: Thoughts, @Robin Hale?',
                         **{'provider': 'notion', 'source_url': 'https://www.notion.so/Partner-brief-3'}),
    'notion.task': ev('notion', 'n3', 'notion.task', 'Write the launch notes', 'Assigned to you in Notion. Due 2026-11-20. Status: In progress.',
                      **{'provider': 'notion', 'source_url': 'https://www.notion.so/Write-the-launch-notes-4'}),
    'notion.page': ev('notion', 'n4', 'notion.page', 'Partner pricing', 'Kit Navarro added “Partner pricing” in Notion.',
                      **{'provider': 'notion', 'source_url': 'https://www.notion.so/Partner-pricing-5'}),
    'notion.page#own': ev('notion', 'n6', 'notion.page', 'Launch plan', '## Next steps\n- [ ] Send Avery the **deck**\n- [x] Book the venue',
                          **{'provider': 'notion', 'own': True, 'source_url': 'https://www.notion.so/Launch-plan-7'}),
    'notion.edit': ev('notion', 'n5', 'notion.edit', 'Pricing page', 'Kit Navarro changed “Pricing page”, which you asked to have changed.',
                      **{'provider': 'notion', 'source_url': 'https://www.notion.so/Pricing-page-6'}),
    'obsidian.note': ev('obsidian', 'o1', 'obsidian.note', 'Spring fair', '# Spring fair\n\n- [ ] Ask Avery for the **booth** quote\n- [x] Book the van',
                        **{'path': 'Projects/Spring fair.md', 'folder': 'Projects', 'vault': 'Notes'}),
    'linear.issue': ev('linear', 'l1', 'linear.issue', 'ENG-12 Fix the export', 'Assigned to you in Linear. Status: In Progress. Due 2026-11-20.',
                       **{'provider': 'linear', 'source_url': 'https://linear.app/example/issue/ENG-12/fix-the-export'}),
    'linear.mention': ev('linear', 'l2', 'linear.mention', 'ENG-12 Fix the export', 'Kit Navarro: Can you check this, **@robin**?',
                         **{'provider': 'linear', 'source_url': 'https://linear.app/example/issue/ENG-12#comment-1'}),
    'linear.comment': ev('linear', 'l3', 'linear.comment', 'ENG-12 Fix the export', 'Kit Navarro: Pushed a fix to `staging`.',
                         **{'provider': 'linear', 'source_url': 'https://linear.app/example/issue/ENG-12#comment-2'}),
    'linear.review': ev('linear', 'l4', 'linear.review', 'ENG-12 Fix the export', 'Kit Navarro asked for your review.',
                        **{'provider': 'linear', 'source_url': 'https://linear.app/example/issue/ENG-12/fix-the-export'}),
    'linear.triage': ev('linear', 'l5', 'linear.triage', 'ENG-13 Login loops on Safari', 'New in triage from Kit Navarro.',
                        **{'provider': 'linear', 'source_url': 'https://linear.app/example/issue/ENG-13/login-loops'}),
    'linear.due': ev('linear', 'l6', 'linear.due', 'ENG-12 Fix the export', 'Due date reminder.\n\nStatus: In Progress. Due 2026-11-20.',
                     **{'provider': 'linear', 'source_url': 'https://linear.app/example/issue/ENG-12/fix-the-export'}),
    'todoist.task': ev('todoist', 't1', 'todoist.task', 'Send the Q4 numbers', 'Before the **board** call:\n\n- revenue\n- churn',
                       **{'provider': 'todoist', 'source_url': 'https://app.todoist.com/app/task/6X7rM8997g3RQmvh', 'due': '2026-11-20'}),
    'ticktick.task': ev('ticktick', 'tt1', 'ticktick.task', 'Pick up the library books', 'Bring the returns too.',
                        **{'provider': 'ticktick', 'source_url': 'https://ticktick.com/webapp/', 'due': '2026-11-20'}),
    'ms_todo.task': ev('ms-todo', 'mt1', 'ms_todo.task', 'Renew the parking permit', 'Bring the form and an ID.',
                       **{'provider': 'ms_todo', 'source_url': 'https://to-do.office.com/tasks', 'due': '2026-11-20'}),
    'google_tasks.task': ev('google-tasks', 'gt1', 'google_tasks.task', 'Renew the parking permit', 'Bring the form and an ID.',
                            **{'provider': 'google_tasks', 'source_url': 'https://tasks.google.com/', 'due': '2026-11-20'}),
    'rss.item': ev('rss', 'r1', 'rss.item', 'Release notes 4.2', 'Faster exports and a new dark mode.', **{'source_url': 'https://blog.example/4-2'}),
    'web_page.change': ev('page', 'p1', 'web_page.change', 'Pricing | Example Tools',
                          'Pro\n− $49 per user a month\n+ $59 per user a month\nBilled yearly',
                          **{'source_url': 'https://tools.example/pricing', 'page_text': 'Pricing\nPro\n$59 per user a month\nBilled yearly'}),
    'rankshift.day': ev('rankshift', 'day:1', 'rankshift.day', 'Example Tools AI visibility, 2026-11-15',
                        'Visibility: 12.4% (mentioned in 137 of 1,104 AI answers)\nShare of voice: 3.1%\nBy AI model: ChatGPT 10.0%, Perplexity 15.2%',
                        **{'brand': 'Example Tools', 'day': '2026-11-15', 'source_url': 'https://dashboard.rankshift.ai/'}),
    'rankshift.trend': ev('rankshift', 'trend:1', 'rankshift.trend', 'Example Tools AI visibility, last 30 days',
                          'Visibility by day: 2026-11-14 11.8%, 2026-11-15 12.4%\nAverage visibility: 12.1%\nMost cited sources: example.org (24 answers)',
                          **{'brand': 'Example Tools', 'from': '2026-10-16', 'to': '2026-11-15', 'source_url': 'https://dashboard.rankshift.ai/'}),
    'search_console.day': ev('search', 'day:1', 'search_console.day', 'acme.example in Google Search, 2026-11-15',
                             'Clicks: 40\nImpressions: 1,000\nClick rate: 4.0%\nAverage position: 14.3',
                             **{'brand': 'acme.example', 'day': '2026-11-15', 'source_url': 'https://search.google.com/search-console/performance/search-analytics?resource_id=sc-domain%3Aacme.example'}),
    'search_console.trend': ev('search', 'trend:1', 'search_console.trend', 'acme.example in Google Search, last 28 days',
                               'Clicks: 1,120 (up 12% from 1,000)\nClicks by week (first day): 2026-11-02 270, 2026-11-09 280\nTop searches: example tools (200 clicks · 900 impressions · position 1.2)',
                               **{'brand': 'acme.example', 'from': '2026-10-19', 'to': '2026-11-15', 'source_url': 'https://search.google.com/search-console/performance/search-analytics?resource_id=sc-domain%3Aacme.example'}),
    'trakkr.day': ev('trakkr', 'day:1', 'trakkr.day', 'Example Tools AI visibility, 2026-11-15',
                     'Visibility score: 42.3 of 100\nPresence: 61.0% of AI answers mention it\nCompetitors: Rival One 55.0',
                     **{'brand': 'Example Tools', 'day': '2026-11-15', 'source_url': 'https://trakkr.ai/'}),
    'trakkr.trend': ev('trakkr', 'trend:1', 'trakkr.trend', 'Example Tools AI visibility, last 30 days',
                       'Visibility score by day: 2026-11-14 41.0, 2026-11-15 42.3\nAverage visibility score: 41.7',
                       **{'brand': 'Example Tools', 'from': '2026-10-16', 'to': '2026-11-15', 'source_url': 'https://trakkr.ai/'}),
}

TIMESTAMP = re.compile(r'(?<!\d)1[5-9]\d{8}(?!\d)')
INTERNAL = re.compile(r'\b(?:conversation_attribute_updated\w*|part_type|admin_assignee_id|why you got it|[a-z]+\.[a-z_]+\.?(?:message|notification|event))\b')
RAW = re.compile(r'<[@#!][A-Z0-9^]|<https?://|\b[UWC]0[A-Z0-9]{8,10}\b|\bcom\.\w+\.\w+|operator\+\S*@intercom\.io'
                 # a service's codes and ids: subscription_create, updateCard, {"id": …}, 24 hex digits, a uuid
                 r'|\b(?:Reason|Status|Was): [a-z]+_|\b(?:update|comment|create)Card\b|\{"|\b[0-9a-f]{24}\b|\b[0-9a-f]{8}-[0-9a-f]{4}-')


def fixture(folder):
    store = machine_main.Store(Path(folder) / 'events.sqlite')
    by_account = {}
    for key, e in SAMPLES.items():
        by_account.setdefault(e['account_id'], []).append(e)
    for account, events in by_account.items():
        store.commit_page(account, {}, events, None)
    with store.connect() as db:
        ids = {(r['account_id'], r['source_id']): r['id'] for r in db.execute('SELECT id,account_id,source_id FROM events')}
        db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U0KITNAVA1','Kit Navarro','2026-11-10')")
        # People the graph knows by name, under their address (a sender stored by address shows by this name)
        for node, name in (('email:avery@booths.example', 'Avery Stone'), ('email:robin@owner.example', 'Robin Hale')):
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                       (node, name, json.dumps({'identifiers': [node], 'emails': [node[6:]]})))
    app = object.__new__(machine_main.App)
    app.store = store
    app.store.accounts = []
    app.config = {'accounts': [], 'database': str(Path(folder) / 'events.sqlite')}
    return app, {key: ids[(e['account_id'], e['source_id'])] for key, e in SAMPLES.items()}


def dump(folder):
    """{kind: original} for the dashboard test."""
    app, ids = fixture(folder)
    return json.dumps({k: app.originals('', event_id=i)[0] for k, i in ids.items()})


def shown(o):
    """Every string the viewer shows for one original (a chat with turns shows its turns, not its stored text)."""
    out = [o.get('title'), o.get('from'), None if o.get('turns') else o.get('body'), o.get('sub'), o.get('context'), o.get('chat'), o.get('via')]
    out += [t.get('from') for t in o.get('turns') or ()] + [t.get('body') for t in o.get('turns') or ()]
    out += [v for v in (o.get('card') or {}).values() if isinstance(v, str)]
    return [str(s) for s in out if s]


class Registry(unittest.TestCase):
    def test_every_connector_kind_declares_a_view_and_an_app(self):
        for service in connector_services():
            plugin = load_connector(service)
            kinds = getattr(plugin, 'KINDS', None) or {}
            views = getattr(plugin, 'VIEWS', None)
            self.assertIsInstance(views, dict, f'connectors/{service}.py: add VIEWS (see docs/adding-a-source.md)')
            self.assertEqual(set(views), set(kinds), f'connectors/{service}.py: VIEWS names every kind in KINDS')
            self.assertTrue(set(views.values()) <= set(message_view.VIEWS), service)
            self.assertTrue(hasattr(plugin, 'APP'), f'connectors/{service}.py: add APP, the app its links open in')

    def test_every_connector_kind_has_a_sample_here(self):
        kinds = {k for s in connector_services() for k in (getattr(load_connector(s), 'KINDS', None) or {})}
        self.assertEqual(kinds - {k.split('#')[0] for k in SAMPLES}, set(),
                         'add a made-up message of the new kind to SAMPLES: it is checked against the viewer rules')


class Rules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        app, ids = fixture(cls.temp.name)
        cls.items = {k: app.originals('', event_id=i)[0] for k, i in ids.items()}
        cls.app = app

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_people_by_name_the_address_only_when_none_is_known(self):
        o = self.items['gmail.message#bare']
        self.assertEqual(o['from'], 'Avery Stone <avery@booths.example>')
        self.assertEqual(o['to'], 'Robin Hale <robin@owner.example>, nobody@unknown.example')
        # a to-do's source line, stored with the address, says the name too
        cards = [{'source_line': 'Source: email from avery@booths.example · Sun, Nov 8 (+1 more)'},
                 {'source_line': 'Source: email from nobody@unknown.example · Sun, Nov 8'},
                 {'source_line': 'Source: email from Avery Stone · Sun, Nov 8'}]
        with self.app.store.connect() as db:
            views.source_lines_shown(db, cards)
        self.assertEqual([c['source_line'] for c in cards], ['Source: email from Avery Stone · Sun, Nov 8 (+1 more)',
                                                              'Source: email from nobody@unknown.example · Sun, Nov 8',
                                                              'Source: email from Avery Stone · Sun, Nov 8'])

    def test_a_notion_pages_text_reads_as_markdown_with_its_boxes(self):
        o = self.items['notion.page#own']
        self.assertEqual(o['format'], 'markdown')
        self.assertEqual(o['body'], '## Next steps\n- ☐ Send Avery the **deck**\n- ☑ Book the venue')

    def test_every_kind_reads_in_its_declared_view(self):
        for kind, o in self.items.items():
            self.assertEqual(o['view'], message_view.view_of(kind.split('#')[0]), kind)

    def test_no_raw_ids_times_or_type_names(self):
        for kind, o in self.items.items():
            for s in shown(o):
                self.assertIsNone(TIMESTAMP.search(s), (kind, s))
                self.assertIsNone(INTERNAL.search(s), (kind, s))
                self.assertIsNone(RAW.search(s), (kind, s))

    def test_an_overviews_first_day_is_no_sender(self):
        for kind in ('rankshift.trend', 'trakkr.trend', 'search_console.trend'):
            m = SAMPLES[kind]['metadata']
            row = message_view.list_row(kind, SAMPLES[kind]['title'], SAMPLES[kind]['body'], m if isinstance(m, dict) else json.loads(m))
            self.assertEqual(row['who'], '')

    def test_nothing_said_twice(self):
        for kind, o in self.items.items():
            lines = [line for s in [o.get('title'), o.get('from'), o.get('sub'), o.get('via')] + (o.get('body') or '').split('\n')
                     if s for line in [s] if line.strip()]
            if o['view'] == 'chat':  # titled by its conversation (events-email.js chatTitle), then what was said
                lines = [o.get('subject') or o.get('chat'), *(t['body'] for t in o.get('turns') or [{'body': o['body']}])]
            norm = [message_view.re.sub(r'[\W_]+', ' ', str(x).casefold()).strip() for x in lines if x]
            norm = [x for x in norm if x]  # a code block's marks say nothing
            self.assertEqual(len(norm), len(set(norm)), (kind, lines))

    def test_mail_headers_in_a_body_move_to_the_header(self):
        o = self.items['salesflare.email']
        self.assertEqual(o['view'], 'email')
        self.assertEqual(o['from'], 'Sam Rivera <sam@client.example>')
        self.assertEqual(o['to'], 'Dana Reyes <dana@team.example>, Mira Holt <mira@team.example>')
        self.assertEqual(o['body'], 'Hi Dana,\n\nHow is the setup going?\nAnything we can help with?\n\nThanks,\n\nSam')
        self.assertEqual(o['app'], 'Salesflare')

    def test_email_details_carry_only_what_the_header_doesnt_say(self):
        quiet = self.items['gmail.message#to-only']
        self.assertNotIn('reply_to', quiet)  # Reply-To is the sender itself
        self.assertNotIn('sent_via', quiet)  # sent from the sender's own domain
        self.assertNotIn('sender', quiet)
        loud = self.items['gmail.message#reply-to']
        self.assertEqual(loud['reply_to'], 'Reader Team <readers@paper.example>')
        self.assertEqual(loud['sent_via'], 'sendhub.example')
        self.assertEqual(self.items['gmail.message#cc']['bcc'], 'archive@owner.example')
        shaped = lambda **o: message_view.shape('gmail.message', {'title': 'Hi', 'body': 'Hello', **o}, {})
        self.assertNotIn('sent_via', shaped(**{'from': 'Pat via hello@team.example <hello@team.example>', 'sender': 'hello+bnc@team.example'}))
        self.assertEqual(shaped(**{'from': 'Shop <news@shop.example>', 'sender': 'b@em.mailer.co.uk'})['sent_via'], 'mailer.co.uk')
        # a CRM copy's Reply-To and Bcc header lines move to the header like To and Cc
        crm = message_view.shape('salesflare.email', {'title': 'Hi', 'from': 'sam@client.example', 'body':
                                 'From: Sam <sam@client.example>\nTo: dana@team.example\nBcc: log@team.example\nReply-To: help@client.example\n\nHello'}, {})
        self.assertEqual((crm['bcc'], crm['reply_to'], crm['body']), ('log@team.example', 'help@client.example', 'Hello'))

    def test_an_email_unread_in_the_mailbox_says_so_for_the_reply_window_to_open_it(self):
        shaped = lambda **m: message_view.shape('gmail.message', {'title': 'Hi', 'body': 'Hello', 'from': 'sam@client.example'}, m)
        self.assertIs(shaped(labels=['INBOX', 'UNREAD'])['unread'], True)
        self.assertNotIn('unread', shaped(labels=['INBOX']))
        self.assertNotIn('unread', shaped())

    def test_a_google_group_sender_reads_as_people_say_it(self):
        shown = lambda sender: message_view.shape('gmail.message', {'title': 'Hi', 'body': 'Hello', 'from': sender}, {})['from']
        self.assertEqual(shown("\"'Pat Shop' via hello@team.example readers\" <hello@team.example>"), 'Pat Shop via hello@team.example <hello@team.example>')
        self.assertEqual(shown("'Sam Lee' via Sales <sales@acme.example>"), 'Sam Lee via Sales <sales@acme.example>')
        self.assertEqual(shown('Sam Lee <sam@acme.example>'), 'Sam Lee <sam@acme.example>')

    def test_a_header_like_line_inside_the_text_stays(self):
        self.assertEqual(message_view.header_lines('Hi\nTo: whom it may concern'), ({}, 'Hi\nTo: whom it may concern'))
        self.assertEqual(message_view.header_lines('To: the team\nplease read'), ({}, 'To: the team\nplease read'))

    def test_slack_reads_as_markdown_with_names_and_plain_links(self):
        o = self.items['slack.message']
        self.assertEqual((o['view'], o['from'], o['chat']), ('chat', 'Rowan Vale', '#development-planning'))
        self.assertIn('[the board](https://tracker.example/b/12)', o['body'])
        self.assertIn(' https://tracker.example/b/13.', o['body'])
        self.assertIn('**Ship it** *soon* ~~maybe~~ in #general @here', o['body'])
        self.assertIn('@someone on Slack', o['body'])
        # the title in plain words, never Slack's link markup
        shown = lambda title: message_view.shape('slack.message', {'title': title, 'body': ''}, {})['title']
        self.assertEqual(shown('#sales: ask <mailto:pat@client.example|pat@client.example> about <https://tracker.example/b/12|the board>'),
                         '#sales: ask pat@client.example about the board')
        self.assertEqual(shown('#sales: *ship* it in <#C0GENERAL1|general>'), '#sales: ship it in #general')

    def test_an_unnamed_slack_sender_is_never_the_channel(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'e.sqlite')
        store.accounts = []
        e = dict(SAMPLES['slack.message'], source_id='C1:2.2', metadata={**SAMPLES['slack.message']['metadata'], 'sender_display': ''})
        store.commit_page('slack', {}, [e], None)
        with store.connect() as db:
            [i] = [r[0] for r in db.execute('SELECT id FROM events')]
        self.assertEqual(store.event_views([i])[0]['from'], '')

    def test_a_sender_known_only_by_address_shows_by_the_graphs_name_outside_email_too(self):
        sender_name = message_view.sender_name
        self.assertEqual(sender_name('stripe.event', {'from': 'billing@harbor.example', 'customer_name': 'Harbor Ltd'}), 'Harbor Ltd')
        self.assertEqual(sender_name('stripe.event', {'from': 'billing@harbor.example', 'customer_name': 'billing@harbor.example'}),
                         'billing@harbor.example')
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app, _ = fixture(temp.name)  # the graph knows avery@booths.example as Avery Stone
        store = app.store
        pay = ev('st', 'st9', 'stripe.event', 'Invoice paid', 'Invoice paid', **{'from': 'avery@booths.example'})
        chat = ev('ic', '9109', 'intercom.conversation', 'Hi', 'Hi\n1794488500 · avery@booths.example · comment: thanks',
                  **{'conversation_id': '9109', 'from': 'avery@booths.example', 'contact_email': 'avery@booths.example', 'created_at': 1794488400})
        store.commit_page('st', {}, [pay], None)
        store.commit_page('ic', {}, [chat], None)
        with store.connect() as db:
            ids = [db.execute('SELECT id FROM events WHERE source_id=?', (s,)).fetchone()[0] for s in ('st9', '9109')]
        paid, talk = store.event_views(ids)
        self.assertEqual(paid['from'], 'Avery Stone')
        self.assertEqual((talk['from'], talk['chat']), ('Avery Stone', 'Avery Stone'))
        self.assertTrue(talk['turns'])
        self.assertNotIn('avery@booths.example', [t['from'] for t in talk['turns']])

    def test_intercom_is_a_chat_with_sides_and_no_system_parts(self):
        o = self.items['intercom.conversation']
        self.assertEqual((o['chat'], o['via']), ('Jordan Lake', 'Facebook'))
        self.assertEqual([(t['from'], t['role'], t['body']) for t in o['turns']], [
            ('Jordan Lake', 'customer', 'Hi, how do I export my contacts?\n'
             'We are moving to a new workspace and want to take along the notes and tags our team added.\n\nI need the full list.'),
            ('Fin', 'bot', 'I can help with that. Which plan are you on?'),
            ('Andrea Cole', 'team', 'Hi Jordan, what is the email of your account?'),
            ('Jordan Lake', 'customer', 'jordan@lake.example')])

    def test_github_names_the_author_not_the_bot_and_the_comment_leads(self):
        o = self.items['github.notification']
        self.assertEqual(o['title'], 'Exports stop at 10,000 rows when the report has filters')
        self.assertEqual(o['card']['ref'], 'acme/widgets #812')
        self.assertEqual((o['card']['state'], o['card']['reason'], o['card']['comment_by'], o['card']['comment_bot']),
                         ('open', 'author', 'sweeper[bot]', True))
        self.assertTrue(o['body'].startswith('This issue has had no activity'))
        self.assertEqual(o['context'], GH_ISSUE)
        self.assertEqual(o['app'], 'GitHub')

    def test_a_notification_says_its_text_once(self):
        o = self.items['android.notification']
        self.assertEqual((o['view'], o['app_name'], o['title'], o['body'], o['from']), ('notification', 'Medium', 'Your daily digest is ready', '', ''))

    def test_a_package_id_is_never_a_notifications_title_and_a_bot_address_never_a_sender(self):
        o = self.items['android.notification#summary']
        self.assertEqual((o['app_name'], o['title'], o['body']), ('Acmeshop', '', ''))
        o = self.items['intercom.conversation#bot']
        self.assertEqual(o['from'], 'Sam Reed')  # the customer of the conversation the bot opened
        self.assertNotIn('intercom.io', json.dumps(shown(o)))
        from machine.store.message_view import sender_name
        self.assertEqual(sender_name('intercom.conversation', {'from': 'operator+x1@intercom.io', 'from_name': 'Fin'}), 'Fin')
        self.assertEqual(sender_name('intercom.conversation', {'from': 'ann@x.example', 'from_name': 'Ann Ray'}), 'Ann Ray')
        self.assertEqual(sender_name('intercom.conversation', {'from': 'ann@x.example', 'from_name': 'ann@x.example'}), 'ann@x.example')
        self.assertEqual(sender_name('gmail.message', {'from': 'GitHub <noreply@github.example>'}), 'GitHub')
        self.assertEqual(sender_name('gmail.message', {'from': 'noreply@shop.example'}), 'noreply@shop.example')  # email keeps its From
        self.assertEqual(sender_name('slack.message', {'from': 'Kit Navarro <U0KITNAVA1>'}), 'Kit Navarro')

    def test_an_intercom_opening_is_under_who_wrote_it(self):
        o = self.items['intercom.conversation#team']
        self.assertEqual((o['chat'], o['from']), ('Toby Lark', 'Toby Lark'))  # the conversation reads by its customer
        self.assertEqual([(t['from'], t['role'], t.get('note', False)) for t in o['turns']],
                         [('Mira Holt', 'team', False), ('Toby Lark', 'customer', False), ('Mira Holt', 'team', True)])
        bot = self.items['intercom.conversation#bot']['turns']
        self.assertEqual([(t['from'], t['role']) for t in bot], [('Fin', 'bot'), ('Fin', 'bot')])
        team = SAMPLES['intercom.conversation#team']['metadata']
        row = message_view.list_row('intercom.conversation', 'Program', SAMPLES['intercom.conversation#team']['body'], team)
        self.assertEqual(row['who'], 'Toby Lark')

        self.assertTrue(row['text'].startswith('Mira Holt: The fair’s program'))

        opener = message_view.intercom_opener
        old = {k: v for k, v in team.items() if k != 'author_roles'}  # stored before the roles were kept
        self.assertEqual(opener(old), ('team', 'Mira Holt'))
        self.assertEqual(opener({**old, 'from': 'toby@lark.example', 'from_name': 'Toby Lark'}), ('customer', 'Toby Lark'))
        self.assertEqual(opener({**old, 'from': 'operator+x1@intercom.io', 'from_name': 'Fin'}), ('bot', 'Fin'))
        self.assertEqual(opener({'from': 'kit@owner.example', 'from_name': 'Kit', 'admin_emails': {'7': 'kit@owner.example'}}), ('team', 'Kit'))  # nobody answered
        self.assertEqual(opener({'from': 'ann@x.example', 'from_name': 'Ann Ray'}), ('customer', 'Ann Ray'))  # unknown
        self.assertEqual(opener({'from': '', 'from_name': '', 'author_roles': {'lead': 'customer', 'Mira Holt': 'team'}}), ('customer', ''))
        # a lead Intercom only names by its type never reads as "lead"
        said = message_view.intercom_turns({'from': '', 'author_roles': {'lead': 'customer', 'bot': 'bot'}}, 'Hi\n1794488700 · lead · comment: And?\n1794488800 · bot · comment: Yes', AT)
        self.assertEqual([(t['from'], t['role']) for t in said], [('', 'customer'), ('', 'customer'), ('', 'bot')])

    def test_sender_names_fall_back_to_the_whole_address(self):
        address = 'info@example.com'
        for kind, metadata, expected in (
            ('gmail.message', {'from': address}, address),
            ('gmail.message', {'from': f'INFO <{address}>'}, address),
            ('gmail.message', {'from': f'"Info Desk" <{address}>'}, 'Info Desk'),
            ('gmail.message', {'from': 'Sam <sam@example.com>'}, 'Sam'),
            ('teams.message', {'from': 'info', 'from_email': address}, address),
            ('stripe.event', {'from': address, 'customer_name': 'info'}, address),
            ('intercom.conversation', {'from': address, 'contact_email': address, 'last_author_type': 'lead'}, address),
            ('intercom.conversation', {'from': 'operator+123@intercom.io', 'contact_email': address, 'contact_name': 'info'}, address),
        ):
            with self.subTest(kind=kind, metadata=metadata):
                self.assertEqual(message_view.sender_name(kind, metadata), expected)
        self.assertEqual(message_view.went_to('gmail.message', {'to': f'info <{address}>'}), address)
        self.assertEqual(message_view.sender_name('trello.action', {'from_name': 'A' * 24}), '')

    def test_text_read_by_a_review_or_a_teammate_names_who_opened_it(self):
        e = SAMPLES['intercom.conversation#team']
        text = message_view.intercom_body('intercom.conversation', e['metadata'], e['body'])
        self.assertTrue(text.startswith('1794488400 · Mira Holt · opening: The fair’s program'))
        self.assertEqual(message_view.intercom_body('intercom.conversation', e['metadata'], text), text)  # once
        sent = message_view.intercom_body('intercom.conversation', {**e['metadata'], 'delivered_as': 'automated'}, e['body'])
        self.assertTrue(sent.startswith('1794488400 · Mira Holt · automated: The fair’s program'))
        for kind, key in (('intercom.conversation', 'intercom.conversation'), ('slack.message', 'intercom.conversation#team')):
            self.assertEqual(message_view.intercom_body(kind, SAMPLES[key]['metadata'], e['body']), e['body'])  # the customer's own, another source
        # a teammate it is handed to reads it the same way, without the roles
        carried = message_view.intercom_turns({'contact_email': 'toby@lark.example', 'contact_name': 'Toby Lark', 'from': 'Toby Lark <toby@lark.example>'}, text, AT)
        self.assertEqual([(t['from'], t['role']) for t in carried][:2], [('Mira Holt', 'team'), ('Toby Lark', 'customer')])
        from machine.store.review import review_view
        view = review_view({'id': 1, 'account_id': 'ic', 'source_id': '9103', 'kind': 'intercom.conversation', 'occurred_at': AT, 'title': e['title'],
                            'body': e['body'], 'metadata': {**e['metadata'], 'delivered_as': 'admin_initiated'}})
        self.assertTrue(view['body'].startswith('1794488400 · Mira Holt · opening: The fair’s program'))
        self.assertNotIn('delivered_as', view['metadata'])

    def test_a_to_dos_chat_has_the_customer_on_the_other_side(self):
        from machine.chat import CHAT_PART, chat_conversation
        e = SAMPLES['intercom.conversation#team']
        for title in ('Say which day is best', 'Tell Toby which day'):  # also when the title names the customer
            body = message_view.intercom_body('intercom.conversation', e['metadata'], e['body'] + '\n1794488900 · Kit Navarro · comment: On it.')
            found = chat_conversation(body, [p for p in CHAT_PART.finditer(body) if p[4].strip()], title, 'Dana Reyes', e['metadata'],
                                      lambda name: message_view.intercom_role(name, e['metadata']) == 'customer')
            self.assertEqual([(who, at, note) for who, at, _, note in found], [('Mira Holt', 1794488400000, False), ('Toby Lark', 1794488700000, False)])
            self.assertTrue(found[0][2].startswith('The fair’s program is out'))

    def test_a_to_dos_chat_leads_with_the_customers_ask_not_a_bots_note_under_the_owners_name(self):
        """A support conversation where only an automated note followed the customer's message (an issue detector
        posting under the owner's admin name): the chat showed that note as the conversation's one message."""
        from machine.chat import CHAT_PART, chat_conversation
        meta = {'from': 'Toby Lark <toby@lark.example>', 'contact_email': 'toby@lark.example', 'contact_name': 'Toby Lark', 'created_at': 1794488400}
        body = ('Hi team, we rebranded and your integrations page still shows our old logo. Could you swap in the new one?\n'
                '1794488460 · Fin · conversation_attribute_updated_by_admin:\n'
                '1794488520 · Dana Reyes · note: Issue detector\n\nPossible product issue detected\nType: UX\nArea: Integration directory')
        customer = lambda name: message_view.intercom_role(name, meta) == 'customer'
        parts = [p for p in CHAT_PART.finditer(body) if p[4].strip()]
        found = chat_conversation(body, parts, 'Reply to Toby about the logo', 'Dana Reyes', meta, customer, opener='Toby Lark')
        self.assertEqual([(who, at, note) for who, at, _, note in found], [('Toby Lark', 1794488400000, False)])
        self.assertTrue(found[0][2].startswith('Hi team, we rebranded'))
        # a to-do about a teammate's note (the title names them) still shows that note, as a note
        found = chat_conversation(body, parts, 'Dana needs your call on the logo', 'Kit Navarro', meta, customer, opener='Toby Lark')
        self.assertEqual([(who, note) for who, _, _, note in found], [('Dana Reyes', True)])
        # with no opening of the other side's, a lone note is shown as a note, never as a message
        alone = '1794488520 · Dana Reyes · note: Issue detector\n\nPossible product issue detected'
        found = chat_conversation(alone, list(CHAT_PART.finditer(alone)), 'Look at the issue', 'Dana Reyes', meta, customer)
        self.assertEqual([note for *_, note in found], [True])

    def test_cards_drop_a_first_line_that_repeats_the_title(self):
        self.assertEqual(self.items['trello.action']['body'], 'Moved from Ideas to Doing')
        self.assertTrue(self.items['stripe.event']['body'].startswith('Email:'))

    def test_a_services_codes_read_in_plain_words_also_in_a_stored_event(self):
        o = self.items['stripe.event']
        self.assertEqual((o['title'], o['from']), ('Payment failed: €1,049.50', 'Harbor Ltd'))  # the name once
        self.assertEqual(o['body'], 'Email: billing@harbor.example\nFirst payment of a new subscription.\nAttempt 1. No automatic retry is scheduled.')
        o = self.items['shortcut.move']
        self.assertEqual((o['from'], o['body']), ('Kit Navarro', 'Moved from In progress to Done\nDeadline: Fri, Nov 13\n\nOne file per month.'))
        o = self.items['trello.action']
        self.assertEqual((o['from'], o['card']), ('Kit Navarro', {'ref': 'Spring fair'}))
        row = message_view.list_row('stripe.event', SAMPLES['stripe.event']['title'], SAMPLES['stripe.event']['body'], SAMPLES['stripe.event']['metadata'])
        self.assertEqual((row['title'], row['who']), ('Payment failed: €1,049.50', 'Harbor Ltd'))
        self.assertNotIn('subscription_create', row['text'])
        self.assertEqual(message_view.sender_name('trello.action', {'from': '65f0c1d2e3a4b5c6d7e8f903'}), '')  # an id is nobody's name

        def shown_as(kind, title, *lines):
            return message_view.shape(kind, {'title': title, 'body': '\n'.join(lines), 'from': '', 'url': None}, {})
        for line in ('Reason: subscription_create.', 'First payment of a new subscription.'):  # stored before and since
            self.assertEqual(shown_as('stripe.event', 'Payment failed: Harbor Ltd, 48 EUR', 'Payment failed: Harbor Ltd, 48 EUR.',
                                      'Attempt 2; Stripe retries 2026-10-18.', line)['body'],
                             'First payment of a new subscription.\nAttempt 2. Stripe tries again on Sun, Oct 18.')
        self.assertEqual(shown_as('stripe.event', 'Payment failed: Harbor Ltd, 48 EUR', 'Attempt 1; no automatic retry scheduled.', 'Reason: brand_new_code.')['body'],
                         'Attempt 1. No automatic retry is scheduled.')
        for title, line, body in [
                ('Dispute: Harbor Ltd, 48 EUR', 'Reason: product_not_received. Evidence due 2026-10-18.', 'Reason: Product or service not received\nEvidence due Sun, Oct 18'),
                ('Subscription ended: Harbor Ltd, 48 EUR/month', 'Reason: cancellation_requested. Feedback: too_expensive. Comment: Back next year',
                 'Reason: Cancellation requested\nFeedback: Too expensive\nComment: Back next year'),
                ('Subscription ended: Harbor Ltd, 48 EUR/month', 'Reason: not given.', ''),
                ('New subscription: Harbor Ltd, 48 EUR/month', 'Status: trialing.', 'Status: In its trial'),
                ('Subscription past due: Harbor Ltd, 48 EUR/month', 'Was incomplete_expired.', 'Before: First payment never made'),
                ('Cancellation scheduled: Harbor Ltd, 48 EUR/month', 'Ends 2026-11-13.', 'Ends Fri, Nov 13')]:
            o = shown_as('stripe.event', title, title + '.', line)
            self.assertEqual((o['title'], o['from'], o['body']), (title.replace('Harbor Ltd, 48 EUR', '€48').replace('/month', ' a month'), 'Harbor Ltd', body))
        o = shown_as('stripe.event', 'Payment failed: A customer, 48 EUR', 'Attempt 3; no automatic retry scheduled.')
        self.assertEqual((o['title'], o['from']), ('Payment failed: €48', ''))
        for lines, body in [(('Action: commentCard', 'Board: Fair', 'list: {"name": "Doing"}', 'text: Two things:', 'Note: call the hall', 'dateLastEdited: 2026-10-01'),
                             'Two things:\nNote: call the hall'),
                            (('Action: updateCard', 'Board: Fair', 'old: {"closed": false}'), 'Archived'),
                            (('Action: updateCard', 'Board: Fair', 'old: {"due": null}'), 'The due date changed'),
                            (('Action: updateCheckItemStateOnCard', 'Board: Fair', 'checkItem: {"id": "x", "name": "Book the hall", "state": "complete"}'),
                             'Checked off: Book the hall'),
                            (('Action: copyCommentCard', 'Board: Fair', 'list: {"name": "Doing"}'), 'Changed')]:
            self.assertEqual(shown_as('trello.action', 'Venue shortlist', *lines)['body'], body)

    def test_an_amount_reads_as_the_owner_writes_it(self):
        from decimal import Decimal
        from machine import locale_prefs
        for language, locale, euro, whole, francs in [('en', 'en-US', '€1,234.50', '€240', 'CHF\xa012'), ('nl', 'nl-BE', '€\xa01.234,50', '€\xa0240', 'CHF\xa012'),
                                                      ('de', 'de-DE', '1.234,50\xa0€', '240\xa0€', '12\xa0CHF'), ('fr', 'fr-FR', '1\u202f234,50\xa0€', '240\xa0€', '12\xa0CHF'),
                                                      ('ja', 'ja-JP', '€1,234.50', '€240', 'CHF\xa012')]:
            with patch.object(locale_prefs, '_current', {**locale_prefs._current, 'locale': locale, 'language': language}):
                self.assertEqual([locale_prefs.money_text(Decimal(n), c) for n, c in (('1234.50', 'EUR'), ('240', 'EUR'), ('12', 'CHF'))], [euro, whole, francs])

    def test_a_page_change_reads_as_was_and_now_by_its_site(self):
        o = self.items['web_page.change']
        self.assertEqual(o['card']['ref'], 'tools.example/pricing')
        self.assertEqual(o['changes'], [{'kind': 'same', 'text': 'Pro'}, {'kind': 'was', 'text': '$49 per user a month'},
                                        {'kind': 'now', 'text': '$59 per user a month'}, {'kind': 'same', 'text': 'Billed yearly'}])
        self.assertEqual(o['body'], 'Pro\n$59 per user a month\nBilled yearly')  # what it says now, no diff marks
        row = message_view.list_row('web_page.change', o['title'], SAMPLES['web_page.change']['body'], SAMPLES['web_page.change']['metadata'])
        self.assertNotRegex(row['text'], r'(?m)^[−+] ')

    def test_docs_open_in_the_app_their_link_names(self):
        self.assertEqual(self.items['docs.comment']['app'], 'Google Docs')
        self.assertEqual(self.items['docs.shared']['app'], 'OneDrive')

    def test_a_transcript_reads_as_speaker_turns_at_times_of_day(self):
        o = self.items['meeting.transcript']
        self.assertEqual([(t['from'], t['occurred_at'][11:19]) for t in o['turns']],
                         [('Kit Navarro', '14:01:00'), ('Robin Hale', '14:01:06'), ('Kit Navarro', '14:02:30')])
        self.assertEqual(o['turns'][0]['body'], 'Morning all. Shall we start with the export fix?')  # a speaker's run, joined
        self.assertEqual(o['chat'], 'Weekly sync')
        self.assertNotIn('[0:', json.dumps(shown(o)))


# A turn written each way transcripts come: pasted, Zoom's and Teams' WebVTT, "Name (00:01):" and plain "Name: words"
TRANSCRIPTS = ['[0:00:00] Kit: Hello\n[0:00:06] Robin: Hi there', '00:00:00 Kit: Hello\n00:00:06 Robin: Hi there',
               'Kit (00:00): Hello\nRobin (00:06): Hi there', 'Kit 0:00: Hello\nRobin 0:06: Hi there',
               'WEBVTT\n\n1\n00:00:00.000 --> 00:00:04.000\nKit: Hello\n\n2\n00:00:06.000 --> 00:00:09.000\nRobin: Hi there',
               '- [00:00] Kit: Hello\n- [00:06] Robin: Hi there']


class Rows(unittest.TestCase):
    """A row in Messages (message_view.list_row, events-list.js) keeps the viewer's rules for every kind in the registry."""

    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        app, _ = fixture(cls.temp.name)  # the Graph knows some senders by name
        with app.store.connect() as db:
            cls.shown = dict(zip(SAMPLES, message_view.list_rows(db, [{**e, 'kind': k.split('#')[0]} for k, e in SAMPLES.items()])))

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def rows(self):
        return self.shown

    def test_every_kind_with_a_link_opens_it_in_the_same_way(self):
        for key, row in self.rows().items():
            url = SAMPLES[key]['metadata'].get('source_url') or ''
            self.assertEqual(row['url'], url if url.startswith('https://') else '', key)
            if row['url']:  # "Open in <app> ↗" or "Open original": never a made-up name
                self.assertIsInstance(row['app'], str, key)
                self.assertEqual(row['app'], message_view.app_of(key.split('#')[0], url), key)
        self.assertEqual(message_view.list_row('gmail.message', 'Hi', 'Hi', {'source_url': 'javascript:alert(1)'})['url'], '')

    def test_no_raw_ids_stamps_markup_or_repeats(self):
        for key, row in self.rows().items():
            for s in (row['title'], row['who'], row['text'], *(t['from'] + ' ' + t['body'] for t in row.get('turns') or ())):
                self.assertIsNone(TIMESTAMP.search(s), (key, s))
                self.assertIsNone(INTERNAL.search(s), (key, s))
                self.assertIsNone(RAW.search(s), (key, s))
                self.assertIsNone(re.search(r'\[\d{1,2}:\d{2}', s), (key, s))
                self.assertIsNone(re.search(r'\*\*|\]\(|```|<https?:|\|[^|\s]+>', s), (key, s))  # markup reads as words
            self.assertNotIn('@', row['who'].replace('@owner', ''), key)  # who by name, never an address
            if row['who']:
                self.assertFalse(message_view.words_in(row['who']) <= message_view.words_in(row['title']), (key, row))
            self.assertTrue(row['title'], key)

    def test_notifications_by_their_app_never_a_package(self):
        rows = self.rows()
        self.assertEqual((rows['android.notification']['title'], rows['android.notification']['text'], rows['android.notification']['who']),
                         ('Your daily digest is ready', '', 'Medium'))
        self.assertEqual(rows['android.notification#summary']['title'], 'Acmeshop')

    def test_mail_and_chat_senders_by_name(self):
        rows = self.rows()
        self.assertEqual(rows['gmail.message#bare']['who'], 'Avery Stone')  # stored by address, named by the Graph
        self.assertNotIn('<', rows['slack.message']['text'])

    def test_transcripts_in_every_format_read_as_turns(self):
        for body in TRANSCRIPTS:
            turns = message_view.transcript_turns(body, AT)
            self.assertEqual([(t['from'], t['body'], t['occurred_at'][11:19]) for t in turns],
                             [('Kit', 'Hello', '14:01:00'), ('Robin', 'Hi there', '14:01:06')], body)
            row = message_view.list_row('zoom.transcript', 'Weekly sync', body, {}, AT)
            self.assertEqual(row['turns'], [{'from': 'Kit', 'body': 'Hello'}, {'from': 'Robin', 'body': 'Hi there'}], body)
        # a summary that mentions a time is no transcript: it reads as written
        self.assertEqual(message_view.transcript_turns('We met at 10:30 and agreed on the plan.\nNext: send the deck by Friday to everyone.', AT), [])

    def test_a_long_meeting_keeps_each_turns_own_words_and_time(self):
        said = [(0, 'Dana', 'Shall we start with the pilot?'), (14, 'Kit', 'It has been live for two weeks.'),
                (95, 'Dana', 'How many use it every day?'), (410, 'Robin', 'IT sent the security questions.'),
                (760, 'Dana', 'We can answer those by Thursday.'), (1790, 'Kit', 'Then the second team starts on the 15th.')]
        hms = lambda s, sep='': f'{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}{sep}'
        formats = {'webvtt': 'WEBVTT\n\n' + '\n\n'.join(f'{i}\n{hms(s, ".000")} --> {hms(s + 4, ".000")}\n{w}: {x}' for i, (s, w, x) in enumerate(said, 1)),
                   'name (mm:ss)': '\n'.join(f'{w} ({s // 60:02d}:{s % 60:02d}): {x}' for s, w, x in said),
                   'plain': '\n'.join(f'{w}: {x}' for s, w, x in said)}
        for name, body in formats.items():
            turns = message_view.transcript_turns(body, '2026-11-10T14:00:00+00:00')
            self.assertEqual([(t['from'], t['body']) for t in turns], [(w, x) for _, w, x in said], name)
            times = [t['occurred_at'] for t in turns if not t.get('untimed')]
            if name == 'plain':  # no stamps: no times, rather than the meeting's start on every turn
                self.assertEqual(times, [], name)
            else:
                self.assertEqual(len(times), len(said), name)
                self.assertTrue(all(a < b for a, b in zip(times, times[1:])), (name, times))
                self.assertEqual(times[-1][11:19], '14:29:50', name)


if __name__ == '__main__':
    unittest.main()
