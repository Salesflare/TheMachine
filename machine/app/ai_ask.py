"""The `ask` tool: a question in the owner's own words, answered by the same Ask as in Search (machine/app/search_ask.py, the one
entrance), for The Machine in Slack, its Telegram bot, Siri and the Android assistant (machine/owner_tools.py). It never changes or
sends anything. What others wrote comes back marked."""
from machine import ai_access

SOURCES = 8


def answer(app, question, *, refers='', over=lambda: None):
    """{'answer', 'sources'}, with 'missing' when nothing here answers it, or {'error': why}. {'which': True} with it: it asks
    back which person is meant."""
    found = app.search_ask(question, None, refers=refers, over=over)
    if found.get('none') or not found.get('answer'):
        return {'error': found.get('message') or ('That is no question to look up' if found.get('none') else 'It couldn’t be looked up just now')}
    rests = [{'type': 'message', 'id': s['id'], 'who': s['from'], 'at': s['at'], 'title': s['title']} for s in found.get('sources') or ()]
    rests += [{'type': m['type'], 'id': m['id'], 'who': m.get('from'), 'at': m.get('at'), 'title': m.get('title')} for m in found.get('memory') or ()]
    sources = [{k: ai_access.untrusted(v, 'messages') if k in ('who', 'title') else v for k, v in s.items() if v} for s in rests[:SOURCES]]
    return {'answer': ai_access.untrusted(found['answer'], 'messages'), **({'which': True} if found.get('which') else {}),
            **({} if sources or found.get('which') else {'missing': 'Nothing in their messages, notes and Graph answers it'}), 'sources': sources}
