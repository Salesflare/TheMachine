"""Prepare the bounded data a teammate's signed blob can add to the Graph."""
import json
import re

import crm_fields
import person_birthday
import project_about
import shared_graph_lines
import shared_graph_logos as logos
from shared_graph_logos import team_logo


def listed_files(db, fleet, member, threads=None, wanted=None):
    """The file tags in the mail that will remain visible, read before taking the write lock."""
    out = set()
    for row in db.execute('SELECT body FROM team_mail WHERE fleet=? AND member=? '
                          'AND (? IS NULL OR tag IN (SELECT value FROM json_each(?)))',
                          (fleet, member, threads, threads)):
        for message in json.loads(row['body']).get('messages') or []:
            for attachment in message.get('attachments') or []:
                tag = attachment.get('file')
                if tag == wanted and wanted is not None:
                    return {tag}
                if wanted is None and isinstance(tag, str):
                    out.add(tag)
    return out


def _clean_text(value, chars):
    return ' '.join(str(value).split())[:chars] if isinstance(value, (str, int, float)) and str(value).strip() else None


def _clean_record(r):
    """A teammate's record in a fixed form: short text, hashes and numbers only."""
    import shared_graph as sg
    text = lambda k, n: _clean_text(r.get(k), n)
    hashes = lambda v: [h for h in (v if isinstance(v, list) else [v]) if isinstance(h, str) and sg.HEX.fullmatch(h)][:40]
    org = r.get('org') if isinstance(r.get('org'), dict) else None
    out = {'r': r['r'], 't': r['t'], 'name': text('name', 100) or '?', 'name_hand': r.get('name_hand') is True, 'role': text('role', 80),
           'role_hand': r.get('role_hand') is True, 'score': float(r['score']) if isinstance(r.get('score'), (int, float)) else 0.0,
           'last': text('last', 10), 'kv': text('kv', 16),
           **({'owner_pick': r['owner_pick']} if isinstance(r.get('owner_pick'), str) and sg.MEMBER_ID.fullmatch(r['owner_pick']) else {}),
           'timeline': [{'at': _clean_text(x.get('at'), 25), 'line': _clean_text(x.get('line'), 160), **({'private': True} if x.get('private') else {}),
                         **({'tag': x['tag']} if sg.HEX.fullmatch(str(x.get('tag'))) else {}), **shared_graph_lines.cleaned(x)}
                        for x in (r.get('timeline') or [])[:sg.TIMELINE_PROJECT if r.get('t') == 'project' else sg.TIMELINE] if isinstance(x, dict) and _clean_text(x.get('line'), 160)]}
    if org:
        out['org'] = {'name': _clean_text(org.get('name'), 100), **({'d': hashes(org['d'] if isinstance(org.get('d'), list) else [org.get('d')])} if org.get('d') else {}),
                      **({'logo': org['logo']} if team_logo(org.get('logo')) else {})}
        out['org_hand'] = r.get('org_hand') is True
    out['threads'] = hashes(r.get('threads'))[:40] if r['t'] != 'org' else []
    fields = [f for f in (r.get('fields') or [])[:crm_fields.MAX_FIELDS] if isinstance(f, dict)] if isinstance(r.get('fields'), list) else []
    fields = [{'name': _clean_text(f.get('name'), 40), 'type': f.get('type') if f.get('type') in crm_fields.TYPES else 'text',
               'value': _clean_text(f.get('value'), crm_fields.MAX_TEXT)} for f in fields]
    fields = [f for f in fields if f['name'] and f['value'] and not person_birthday.is_name(f['name'])]  # personal, never the team's
    if fields:
        out['fields'] = fields
    tags = [_clean_text(t, 40) for t in (r.get('tags') or [])[:crm_fields.MAX_TAGS]] if isinstance(r.get('tags'), list) else []
    if any(tags):
        out['tags'] = [t for t in tags if t]
    if r['t'] in ('person', 'org'):
        out.update(d=hashes(r.get('d')), **({'ids': hashes(r.get('ids'))} if r['t'] == 'person' else {}))
        logos.clean(r, out)  # an organization's logo (LinkedIn's, else its own site's) or a person's photo, checked and drawn again
    else:
        stages = [s for s in (r.get('stages') or []) if _clean_text(s, 40)][:8] if isinstance(r.get('stages'), list) else None
        out.update(board=text('board', 60), stages=[_clean_text(s, 40) for s in stages] if stages else None, stage=text('stage', 40),
                   stage_hand=r.get('stage_hand') is True, stage_at=text('stage_at', 25), since=text('since', 25), waiting=text('waiting', 25),
                   why=text('why', 160), next=text('next', 120),
                   about=text('about', project_about.OWNER_CHARS), people=hashes(r.get('people')))
        out.update({'board_seen': r['board_seen']} if r.get('board_seen') in ('team', 'people') else {})  # the whole team's, or by name
    return out


def _mime(value):
    value = str(value or '').strip().lower()
    return value if re.fullmatch(r'[a-z0-9.+-]{1,40}/[a-z0-9.+-]{1,60}', value) else 'application/octet-stream'


def _clean_mail(body, tag):
    import shared_graph as sg
    if body.get('private'):
        return {'tag': tag, 'private': True, 'at': _clean_text(body.get('at'), 25), 'line': _clean_text(body.get('line'), 120) or 'Private thread'}
    messages = []
    for m in (body.get('messages') or [])[:sg.MAX_MESSAGES]:
        if isinstance(m, dict):
            messages.append({'at': _clean_text(m.get('at'), 25), 'from': _clean_text(m.get('from'), 200), 'to': _clean_text(m.get('to'), 500),
                             'cc': _clean_text(m.get('cc'), 500), 'body': str(m.get('body') or '')[:sg.MAX_BODY],
                             **({'ref': m['ref']} if sg.HEX.fullmatch(str(m.get('ref'))) else {}),
                             'attachments': [{'name': _clean_text(a.get('name'), 120) or 'attachment', 'size': a.get('size') if isinstance(a.get('size'), int) else None,
                                              **({'file': a['file']} if sg.HEX.fullmatch(str(a.get('file'))) else {'too_large': True} if a.get('too_large') else {'not_shared': True} if a.get('not_shared') else {})}
                                             for a in (m.get('attachments') or [])[:20] if isinstance(a, dict)]})
    kind = body.get('kind') if body.get('kind') in sg.ITEM_WORDS else None  # a meeting, Intercom or a chat, not mail
    return {'tag': tag, 'subject': _clean_text(body.get('subject'), 200), 'at': _clean_text(body.get('at'), 25), 'messages': messages,
            **({'kind': kind} if kind else {})}
