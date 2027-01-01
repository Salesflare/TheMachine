"""The `ask` tool: a question in the owner's own words, answered by the same Ask as in Search (machine/app/search_ask.py, the one
entrance), for The Machine in Slack, its Telegram bot, Siri and the Android assistant (machine/owner_tools.py), and for connected AIs
(machine/app/ask_seen.py, which gives it only what the connection may see). It never changes or sends anything. What others wrote comes back marked."""
from machine import ai_access, feature_flags, turn_steps
from machine.app import ask_owner
from machine.prompts import character

SOURCES = 8
FIRST_WORDS = 'chat_first_words'  # flag: an answer shows and is said from its first sentence, and stands while more is looked for
READ = {'message': 'read_thread', 'meeting': 'read_thread', 'document': 'get_note', 'todo': 'get_todo', 'purchase': 'get_purchase',
        'person': 'get_graph_record', 'org': 'get_graph_record', 'project': 'get_graph_record'}  # the tool that opens a source by its id
NOTE = "Answered by The Machine from the owner's own messages and records. Open a source with its `read` tool and id for the rest."


NEAR = 'None of it says the answer outright. The closest are about it: open or compare them when that may answer it, before you say there is nothing'


def _first_words(app):
    """Who shows or says the answer before it is whole gets its first words, as the whole one gives them."""
    tell = turn_steps.telling() if feature_flags.on(app.config, FIRST_WORDS) else None
    return {'tell': lambda text, further=False: tell(ai_access.unmarked(ai_access.readable(text)), further)} if tell else {}


def answer(app, question, *, refers='', over=lambda: None, before=None, via=False, own=False):
    """{'answer', 'sources'}, with 'missing' when nothing here answers it, or {'error': why}. {'which': True} with it: it asks
    back which person is meant. before: what was asked and answered just before, oldest first.
    via: a message also says which kind it is, for The Machine's own conversations ("how do you know"), and an earlier answer that was wrong gets a sorry (character.SORRY).
    own: only the owner reads the answer (search_ask)."""
    found = app.search_ask(question, None, before=before, refers=refers, over=over, **({'tone': character.SORRY} if via and before else {}), **({'own': True} if own else {}), **_first_words(app))
    if found.get('none') or not found.get('answer'):
        return {'error': found.get('message') or ('That is no question to look up' if found.get('none') else 'It couldn’t be looked up just now')}
    rests = [{'type': 'message', 'id': s['id'], 'who': s['from'], 'at': s['at'], 'title': s['title'], **({'via': ask_owner.message(s['kind'], '')} if via else {})} for s in found.get('sources') or ()]
    rests += [{'type': m['type'], 'id': m['id'], 'who': m.get('from'), 'at': m.get('at'), 'title': m.get('title'), 'line': m.get('line'), 'learned': m.get('learned')} for m in found.get('memory') or ()]
    sources = [{k: ai_access.untrusted(v, 'messages') if k in ('who', 'title', 'line', 'learned') else v for k, v in {**s, 'read': READ.get(s['type'])}.items() if v} for s in rests[:SOURCES]]
    near = [{'id': s['id'], 'who': ai_access.untrusted(s['from'], 'messages'), 'title': ai_access.untrusted(s['title'], 'messages'), 'at': s['at'], 'read': READ['message']} for s in found.get('closest') or ()] if via and not sources else []
    return {'answer': ai_access.untrusted(ai_access.readable(found['answer']), 'messages'), **({'closest': near} if near else {}), **({'partly': True} if via and found.get('partly') else {}), **({'which': True} if found.get('which') else {}),
            **({} if sources or found.get('which') else {'missing': NEAR if near else 'Nothing in their messages, notes and Graph answers it'}), 'sources': sources}
