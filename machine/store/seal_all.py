"""Every message in a database sealed in place, or opened again, with the search indexes' words and vectors that go with it.
The key, the seal and the guards are message_seal's."""
from machine.message_seal import (
    SEARCH_PLAIN, STAYED_SEALED, SealError, _PUT, _same_words, _set_search, _tables,
    _values, ensure_triggers, is_sealed, is_sealed_json, record_guarded, sealed_columns, triggers)


def protect(db):
    """Seal every message in place. Run inside one transaction, on a connection `attach`ed to the key."""
    with _same_words(db):
        return _protect(db)


def _protect(db):
    sealer = db.sealer
    counts = {}
    for name in SEARCH_PLAIN:  # the index is made anew below, once
        db.execute(f'DROP TRIGGER IF EXISTS {name}')
    for table, column, plain in sealed_columns(db):
        changed = 0
        for rowid, value in _values(db, table, column):  # opened by the row factory
            new = sealer.seal_json(value, plain) if plain is not None else sealer.seal(value)
            if new is not value and new != value:
                db.execute(_PUT[(table, column)], (new, rowid))
                changed += 1
        counts[f'{table}.{column}'] = changed
    ensure_triggers(db)
    record_guarded(db, sealed_columns(db))
    _set_search(db, True)
    _reword(db, sealer)
    return counts


def _reword(db, sealer):
    """The passage indexes' words (machine/search/passages.py, machine/search/result_search.py) and what finds Admin's
    papers (machine/admin/papers.py), hashed with the key or plain again, and
    the vectors that are sealed where messages are (machine/search/embeddings.py)."""
    tables = _tables(db)
    if 'event_vectors' in tables:
        from machine.search import embeddings  # noqa: PLC0415 - it imports this module
        embeddings.reseal(db, sealer)
    if 'todo_vectors' in tables:
        from machine.search import asked_vectors  # noqa: PLC0415 - it imports this module
        asked_vectors.reseal(db, sealer)
    if 'doc_passages' in tables:
        from machine.search import passages  # noqa: PLC0415 - it imports this module
        passages.reword(db, sealer)
    if 'result_passages' in tables:
        from machine.search import result_search  # noqa: PLC0415 - it imports passages, which imports this module
        result_search.reword(db, sealer)
    if 'admin_papers' in tables:
        from machine.admin import papers  # noqa: PLC0415 - it reads the search's words, which imports this module
        papers.reword(db, sealer)
    if 'recall_files' in tables:
        from machine.search import recall_index  # noqa: PLC0415 - it imports passages, which imports this module
        recall_index.clear(db)


def unprotect(db):
    """Open every sealed value in place and return to plain text and a plain index (rolling back, or an export)."""
    with _same_words(db):
        _unprotect(db)


def _unprotect(db):
    for name in list(triggers(db)):
        if name.startswith('mc_') or name in SEARCH_PLAIN:
            db.execute(f'DROP TRIGGER {name}')
    for table, column, plain in sealed_columns(db):
        for rowid, value in _values(db, table, column):
            if is_sealed(value) or is_sealed_json(value):
                raise SealError(STAYED_SEALED)
            db.execute(_PUT[(table, column)], (value, rowid))
    _set_search(db, False)
    _reword(db, None)
