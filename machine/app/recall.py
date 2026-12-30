"""The one way a prompt reads memory (machine/learning/memory_use.py has the shape and the log).

recall(app, purpose, about, budget) gives a prompt builder the memory of its purpose as named blocks. Each block is
one of the existing pickers, unchanged: the builder asks for a block's text where it used to call the picker, so the
prompt is the same text in the same order. What each picker put in is kept as items of one shape (memory_use.Item),
and Recalled.rows() is what the builder logs once its run is admitted (memory_use.record).

A new reader of memory is a block here, not another call in a builder: the builder then gets its text, its items and
its log line the same way as the rest."""
from machine.search import attachment_passages
from machine.search import embeddings
from machine.learning import memory_use
from machine.search import result_search
from machine.search import ask as search_ask
from machine.app import ask_memory
from machine.app import retained_facts
from machine.app import senders
from machine.app.review_facts import ReviewFacts

# A routine's run gets what was learned that its work needs, picked as a preparation picks (Store.facts_picked), in
# this many characters: about 300 and 150 tokens. While all of it fits, all of it.
ROUTINE_FACTS = 1200
ROUTINE_RULES = 600
# A run that leaves a draft also gets how the owner writes on its channel: All and that channel's block, about 200
# tokens at most (a block is at most 450 characters).
ROUTINE_VOICE = 800


def recall(app, purpose, about=None, budget=0):
    """The memory for one prompt. purpose: review, preparation, ask, routine, talk, chat or todo_chat. about: what it is for
    ({'todo': id}, {'run': id, 'title': its routine's name, 'text': its words, 'channels': its drafts' channels}, {'run': id, 'analysis': id} for the batch a review claimed,
    {'question': text}). budget: the prompt's character limit,
    for Recalled.fit. Returns a memory_use.Recalled: text(block) or fit(block, used, reserve) for the prompt,
    picked() for the items per kind, rows() for the log.

    Blocks by purpose:
    - review: history (what the owner did with the last 30 days' to-dos), facts (all learned, with ids, while they
      fit; past the cap the standing ones) and batch_facts (past the cap: the ones picked for this batch,
      review_facts.py), promises (the open ones), sender (who wrote the claimed batch: one line per sender the Graph
      knows something specific about, senders.lines; read when the batch is claimed, with the claim's reply as its
      budget), retained (ended and replaced facts, as history, that bear on the waiting signals, retained_facts.py).
    - preparation: rules and facts (for this to-do), retained (history that bears on it), records (the people and projects on it), skills(rules, room),
      team (the Work Fleet's lines, team learnings among them), related (signals close in meaning), notes (the owner's
      Obsidian notes in the to-do's area that bear on it, untrusted: ObsidianApp.note_lines), files (parts of email
      files in its accounts that bear on it, untrusted: attachment_passages.prep_lines), results(room): earlier Do
      it results of to-dos in its area that bear on it, marked as AI conclusions, in what the notes left of their room
      (result_search.prep_lines, prep_room).
    - ask: sources (search_ask.ask with its own arguments: the messages that fit the prompt), and what matches the
      question of promises, facts, records (a person's summary, a named project or organization), meetings, documents
      and earlier results (machine/app/ask_memory.py, each with (what it goes on, room)).
    - routine: facts and rules (what was learned and the draft rules its work needs: all while they fit, else by
      closeness in meaning to its name and words, or without embeddings the ones that share its words, then those
      that count most; Store.facts_picked, as a preparation, with the same scopes: no area's own rules, a channel's
      only for the channels its drafts go out on; up to ROUTINE_FACTS and ROUTINE_RULES characters), so a
      run and the draft it may leave follow them; voice(channels):
      the owner's voice for the channels a draft of the run may go out on (Store.voice_text, up to ROUTINE_VOICE
      characters), read for a routine that left a draft before (machine.app.routines.routine_draft_channels) or when a run
      hands its first one in (machine.app.routines.routine_draft_voice); results(room): earlier Do it results that share its
      name and words, of the companies it works in when a message started it, else of Work, in what its facts left of
      ROUTINE_FACTS (result_search.routine_lines).
    - talk: facts(words) for its recall tool: the owner's own facts and rules that share the words in their plain
      form, then those close in meaning by their stored vectors when embeddings are on (ask_memory.learned), next to
      OpenClaw's memory search.
    - chat (the owner's main chat, {'question': words}): learned(question), read only when the chat asks (the bridge's
      assistant_memory tool): the owner's own facts and draft rules that match by words, then by meaning from their
      stored vectors when embeddings are on, then the historical ones, in ask_memory.CHAT_CHARS (ask_memory.for_chat).
    - todo_chat (a turn of a to-do's chat, {'todo': id, 'session': its session's job id}): new (what changed in
      what was learned since the session last read it, a small delta: retained_facts.since_session) and retained, as
      for its preparation, in a smaller slice; the rest of what was learned is in the session from its preparation."""
    about = dict(about or {})
    memory = memory_use.Recalled(purpose, about, budget)
    store, todo = app.store, about.get('todo')
    if purpose == 'review':
        memory.add('history', lambda: store.preference_summary())
        facts = ReviewFacts(app)  # all of them while they fit; else the standing ones, and the batch's own after them
        memory.add('facts', facts.standing)
        memory.add('batch_facts', facts.for_batch)
        memory.add('promises', lambda: store.promises_text())
        memory.add('sender', lambda: senders.lines(app, about.get('analysis')))
        memory.add('retained', lambda: retained_facts.for_review(app))
    elif purpose == 'preparation':
        known = embeddings.settings(app.config)  # what was learned that this to-do needs, not all of it
        first = about.get('first') or {}  # {block: ids picked before the owner's latest words} (prep_context.start_memory)
        memory.add('rules', lambda: store.facts_for(todo, 'draft', known, accounts=app.config.get('accounts', []), first=first.get('rules', ())))
        memory.add('facts', lambda: store.facts_for(todo, 'fact', known, accounts=app.config.get('accounts', []), first=first.get('facts', ())))
        memory.add('retained', lambda: retained_facts.for_todo(app, todo))
        # a fact about a record on the to-do is in the facts block (picked by record): the record's line doesn't say it again
        memory.add('records', lambda: app.graph_lines(todo, {int(i.row_id) for i in memory.blocks.get('facts', ()) if i.kind == 'fact'}))
        memory.add('skills', lambda rules, room: app.prep_skill_lines(todo, rules, room))
        memory.add('private', lambda: app.private_lines(todo))  # only a preparation's start asks for it (App.full_start)
        memory.add('team', lambda: app.fleet.lines(todo))
        memory.add('related', lambda: app.related_lines(todo))
        memory.add('notes', lambda: app.note_lines(todo))
        memory.add('files', lambda: attachment_passages.prep_lines(app, todo))
        memory.add('results', lambda room: result_search.prep_lines(app, todo, room))
    elif purpose == 'todo_chat':
        memory.add('new', lambda: retained_facts.since_session(app, todo, about.get('session')))
        memory.add('retained', lambda: retained_facts.for_todo(app, todo, retained_facts.CHAT_CHARS))
    elif purpose == 'ask':
        memory.add('sources', search_ask.ask)
        ask_memory.add(memory, app)
    elif purpose == 'routine':
        known = embeddings.settings(app.config)
        asked = {'title': about.get('title') or '', 'text': about.get('text') or '', 'channels': about.get('channels') or (),
                 # a run a message started: that area's only (Store.in_scope), as a to-do's
                 **({'area': about['area'], 'accounts': about.get('accounts') or []} if about.get('area') else {})}
        memory.add('facts', lambda: store.facts_picked(asked, 'fact', known, ROUTINE_FACTS, ROUTINE_FACTS))
        memory.add('rules', lambda: store.facts_picked(asked, 'draft', known, ROUTINE_RULES, ROUTINE_RULES))
        memory.add('voice', lambda channels: store.voice_text(channels, ROUTINE_VOICE))
        # results: its companies' when a message started it (the accounts it works in, about['scope']), else Work's
        memory.add('results', lambda room: result_search.routine_lines(app, {**asked, 'scope': about.get('scope') if about.get('area') else None}, room))
    elif purpose == 'chat':
        memory.add('learned', lambda question: ask_memory.for_chat(app, question, budget or ask_memory.CHAT_CHARS))
    elif purpose == 'talk':
        memory.add('facts', lambda words, own=False: ask_memory.learned(store, words, embeddings.settings(app.config), own))
    return memory
