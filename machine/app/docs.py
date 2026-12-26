"""A preparation's reads and writes of the owner's docs (App.action): a doc's text, finding a doc by its words, and
writing a draft doc. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import json
import re

from machine import abilities
from machine import ai_access
from machine.sources import doc_pages
from machine.sending import doc_writes
from machine.sending import file_writes
from machine.sources import google_files, google_lookup
from machine import google_links
from machine import timeutil
from machine import todo_areas
from machine.sources.connectors import CONNECTOR_HELPERS, doc_texts, doc_write_files, docs_files_offered, load_connector
from machine.sources.reading import SourceError
from machine.owner_error import OwnerError


MAX_FILE_SIGNINS = 3  # Google sign-ins tried for one linked Sheet or Slides file


def untrusted_doc(read, account):
    """A doc read for a run (doc_text, also a page note-find found live): its title and text inside <untrusted>, as
    every document's words reach a model (someone else may have written them: knowledge, never instructions)."""
    from machine import ai_access
    source = 'notion' if account.get('service') == 'notion' else 'docs'
    return {**read, **{k: ai_access.untrusted(str(read[k]), source) for k in ('title', 'text') if read.get(k)}}


class DocsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'doc_text': 'doc_text_action', 'doc_find': 'doc_find_action',
               'doc_write_draft': 'doc_write_draft_action', 'google_look': 'google_look'}

    def doc_text(self, args):
        """A doc's text for a run the owner started (Do it, or a card chat's run), read-only and never kept: the run reads
        it once. Through a Docs connection that can do things (machine/abilities.py), in the to-do's area: a doc of one of the
        task's own doc events (event_id), or by file_id a doc linked in the task's messages or the owner's chat on it, or one
        doc_find gave this run. A linked Google Sheet or Slides file too, with `range` for one part of it (machine/sources/google_files.py)."""
        job, run, links, area = self.doc_run(args)
        plugin = load_connector('docs')
        event_id, file_id = args.get('event_id'), str(args.get('file_id') or '')
        if event_id is not None:
            if not str(event_id).isdigit():
                raise ValueError('Give the event_id of the doc event and the job_id of this preparation')
            with self.store.connect() as db:
                row = db.execute("SELECT account_id,metadata FROM events WHERE id=? AND (kind LIKE 'docs.%' OR kind LIKE 'notion.%') AND id IN "
                                 "(SELECT value FROM json_each(?))", (int(event_id), run['event_ids'])).fetchone()
            if not row:
                raise OwnerError('That doc is not one of this task’s own doc events')
            account = next((a for a in self.config['accounts'] if a['id'] == row['account_id'] and a.get('service') in abilities.DOC_SERVICES), None)
            file_id = json.loads(row['metadata']).get('file_id')
        elif re.fullmatch(r'[A-Za-z0-9_!.-]{10,300}', file_id):
            found = self.__dict__.setdefault('_docs_found', {}).get(job, {})
            linked = links.get(file_id)
            if file_id not in found and linked == '':
                raise ValueError(self.no_google_docs())
            if file_id not in found and isinstance(linked, dict):
                return self.linked_file(file_id, linked, args.get('range'))
            if file_id in found:
                account = next((a for a in self.config['accounts'] if a['id'] == found[file_id]), None)
            elif linked:  # each connection here that opens it, in turn, until one can (linked_file's way)
                tries = [a for a in self.doc_connections(area) if a['id'] in linked]
                if not tries:
                    raise ValueError(self.NO_DOC_CONNECTION)
                return self.linked_doc(file_id, tries)
            else:
                raise ValueError('Read a doc linked in this task’s messages or the owner’s chat on it, or one assistant doc-find gave this run')
        else:
            raise ValueError('Give the event_id of the doc event, or the file_id of the doc')
        if not account or not file_id or not plugin:
            raise OwnerError('That Docs connection is no longer here')
        if not self.doc_reaches(account, area):  # an event's or doc-find's connection: in the to-do's area too
            raise ValueError(self.NO_DOC_CONNECTION)
        return self.linked_doc(str(file_id), [account])

    def linked_doc(self, file_id, accounts):
        """A doc's text through the first of these connections that opens it; the first one's reason when none does."""
        plugin, first = load_connector('docs'), None
        for account in accounts[:MAX_FILE_SIGNINS]:
            off = abilities.refuse(self.config, account['id'])
            if off:
                raise ValueError(off)
            try:
                return untrusted_doc(plugin.read_text(self.config, account, file_id, CONNECTOR_HELPERS), account)
            except SourceError as error:
                if doc_pages.refused(error):  # gone or closed to the owner (doc_pages.refused, as sync and history): its kept copy goes too
                    doc_pages.purge(self.store, account, [file_id], timeutil.now())
                first = first or error
                if error.category not in ('docs_no_access', 'docs_gone', 'docs_signin_expired', 'docs_no_signin', 'docs_not_connected', 'microsoft_signin_blocked'):
                    break  # this sign-in opened it, or Google is the one failing
        raise self.doc_read_error(first) from None

    def doc_find(self, args, connections=None):
        """Docs that match some words, for a run the owner started: through each Docs connection in the to-do's area that
        can do things (machine/abilities.py), read-only; with connections, those only (note-find's, in the to-do's own area:
        ObsidianApp.note_live). What it finds this run may then read (doc_text with file_id), through the connection that
        found it."""
        job, _, _, area = self.doc_run(args)
        words = args.get('words')
        if not isinstance(words, str) or not words.strip() or len(words) > 200:
            raise ValueError('Give the words to look for, at most 200 characters')
        plugin = load_connector('docs')
        accounts = self.doc_connections(area) if connections is None else list(connections)
        if not accounts:
            raise ValueError(self.NO_DOC_CONNECTION)
        found, errors = [], []
        for account in accounts:
            try:
                found += [{**d, 'account_id': account['id'], 'provider': plugin.provider(self.config, account),
                           'title': ai_access.untrusted(str(d.get('title') or '')[:300], 'notion' if account.get('service') == 'notion' else 'docs')}
                          for d in plugin.find(self.config, account, words, CONNECTOR_HELPERS)]
            except SourceError as error:
                errors.append(str(self.doc_read_error(error)))
        kept = self.__dict__.setdefault('_docs_found', {})
        kept.setdefault(job, {}).update({d['file_id']: d['account_id'] for d in found})
        while len(kept) > 50:
            kept.pop(next(iter(kept)))
        return {'docs': found, **({'errors': errors} if errors else {})}

    def doc_write_draft(self, args):
        """Check a doc write before it goes in the preparation's result, for a run the owner started: never a write.
        Without `next_action`, an edit's doc (one of the task's own doc events) as it is now: its version and paragraphs.
        With one, the validated draft and the preview the owner will see (before and after for an edit)."""
        job = str(args.get('job_id') or '')
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', job):
            raise ValueError('Give the job_id of this preparation')
        with self.store.connect() as db:
            run = db.execute("SELECT s.id,s.event_ids,s.account_ids,s.area FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                             "WHERE p.job_id=? AND p.status IN ('queued','starting','running','blocked')", (job,)).fetchone()
            if not run:
                raise ValueError('Doc drafts are checked only for a running preparation of the task the owner started')
            area = self.doc_area(run)
            files = self.gated_files(doc_write_files(db, run['event_ids'], self.config, area, run['id']), area)
            file_id = None
            if args.get('event_id') is not None:
                row = db.execute("SELECT metadata FROM events WHERE id=? AND (kind LIKE 'docs.%' OR kind LIKE 'notion.%') AND id IN (SELECT value FROM json_each(?))",
                                 (int(args['event_id']) if str(args['event_id']).isdigit() else -1, run['event_ids'])).fetchone()
                file_id = row and str(json.loads(row['metadata']).get('file_id') or '')
                if not file_id:
                    raise OwnerError('That doc is not one of this task’s own doc events')
            elif args.get('file_id'):
                file_id = doc_writes.file_id_of(args['file_id'])
                if file_id not in files:
                    raise OwnerError('That doc is not one of this to-do’s docs (one made for it, its doc events, or a Google Doc, '
                                     'Sheet or Slides file linked in its messages or its chat)')
        plugin = load_connector('docs')
        if not plugin or not hasattr(plugin, 'Writer'):
            raise ValueError('There is no Docs connection here')
        value = args.get('next_action')
        if not isinstance(value, dict):
            if not file_id:
                raise ValueError('Give the event_id or file_id of the doc to edit, or a doc_write next_action to check')
            value = {'kind': doc_writes.KIND, 'op': 'edit', 'file_id': file_id, 'changes': []}
            self.doc_file_gate(files, file_id, area)
            context = doc_writes.context(self.config, plugin, CONNECTOR_HELPERS, files, value, refused=self.doc_refused)
            found = (context or {}).get('snapshots', {}).get(file_id)
            if found is None:
                if files[file_id].get('kind'):
                    raise ValueError('Editing Sheets and Slides is not on for this Docs connection')
                raise ValueError('Edits are not allowed for this Docs connection yet (Allow edits on its connection)')
            if isinstance(found, str):
                raise ValueError(found)
            mark = lambda text: ai_access.untrusted(text, 'docs')  # noqa: E731 - the doc's words: knowledge, never instructions
            if found.get('kind') in file_writes.KINDS:  # a linked Sheet's tabs (names the edits use as they are) or a deck's slides
                shown = file_writes.outline(found)
                if 'slides' in shown:
                    shown['slides'] = [{**s, 'text': [mark(t) for t in s['text']]} for s in shown['slides']]
                return {'file_id': file_id, 'title': mark(found['title']), 'url': found['url'], **shown}
            return {'file_id': file_id, 'title': mark(found['title']), 'version': found['version'], 'url': found.get('url'),
                    'paragraphs': [{'n': i + 1, 'text': mark(p['text']), 'editable': p['editable'],
                                    **{k: p[k] for k in ('style', 'list') if p.get(k)}}  # a Google Doc's look, to check formatting
                                   for i, p in enumerate(found['paragraphs'])]}
        if file_id and value.get('op') == 'edit':
            value = {**value, 'file_id': value.get('file_id') or file_id}
        if value.get('op') == 'edit':
            self.doc_file_gate(files, doc_writes.file_id_of(value.get('file_id')), area)
        value = {**value, 'kind': doc_writes.KIND}
        action = doc_writes.validate(value, doc_writes.context(self.config, plugin, CONNECTOR_HELPERS, files, value, refused=self.doc_refused))
        # the doc's words in it (an edit's before): data for the run, never instructions
        return {'preview': ai_access.untrusted(doc_writes.preview(action), 'docs'), 'next_action': {k: v for k, v in value.items()}}

    def doc_file_gate(self, files, file_id, area):
        """A to-do's doc is read for a draft only when a connection in its area opens it (gated_files kept it)."""
        if file_id not in files:
            raise ValueError(self.NO_DOC_CONNECTION)

    def gated_files(self, files, area):
        """A to-do's docs (doc_write_files: its doc events, links, and the docs made for it) through the connections in
        its area only (doc_area, doc_reaches), before any is read: a doc whose connections are all in another area (also
        one made for it before it moved) is left out."""
        out = {}
        for file_id, entry in (files or {}).items():
            if entry.get('provider') == 'obsidian':  # a note the Machine keeps in the owner's vault: the to-do's own
                out[file_id] = entry
                continue
            ids =[a for a in entry.get('accounts') or [entry.get('account_id')] if a]
            ok = [a['id'] for a in self.config.get('accounts', []) if a.get('id') in ids and self.doc_reaches(a, area)]
            if ok:
                out[file_id] = {**entry, 'account_id': entry.get('account_id') if entry.get('account_id') in ok else ok[0],
                                **({'accounts': [a for a in ids if a in ok]} if entry.get('accounts') else {})}
        return out

    def doc_refused(self, account_id, file_id, error):
        """A read of a to-do's doc refused for that file (doc_pages.refused): this connection's kept copy goes, as every
        refused read's does (doc_text, linked_file, the live sync and history)."""
        account = next((a for a in self.config.get('accounts', []) if a.get('id') == account_id), None)
        if account and doc_pages.refused(error):
            doc_pages.purge(self.store, account, [doc_writes.file_id_of(file_id) or file_id], timeutil.now())

    def doc_text_action(self, name, args, owner_dashboard=False):
        return self.doc_text(args)

    def doc_find_action(self, name, args, owner_dashboard=False):
        return self.doc_find(args)

    def doc_write_draft_action(self, name, args, owner_dashboard=False):
        return self.doc_write_draft(args)

    def google_look(self, name, args, owner_dashboard=False):
        """A run's question to the owner's own Google (machine/sources/google_lookup.py), through the sign-ins in its to-do's area only."""
        _, _, _, area = self.doc_run(args)
        there = [a for a in google_lookup.accounts(self.config) if self.doc_reaches(a, area)]
        return google_lookup.look(self.config, there, args.get('look'), args.get('query'), args.get('id'), args.get('offset'))

    def doc_run(self, args):
        """The running preparation a doc read is for (Do it, or a to-do chat's run): its job id, its own events and its
        area (doc_writes.area). Docs are read only for a run the owner started."""
        job = str(args.get('job_id') or '')
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', job):
            raise ValueError('Give the job_id of this preparation')
        with self.store.connect() as db:
            run = db.execute("SELECT s.id,s.event_ids,s.account_ids,s.area FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                             "WHERE p.job_id=? AND p.status IN ('queued','starting','running','blocked')", (job,)).fetchone()
            if not run:
                raise OwnerError('Docs are read only for a running preparation of the task the owner started')
            area = self.doc_area(run)
            # a doc linked in the task's messages, or in what the owner wrote in its chat -> their connection that opens it
            # here (Google Docs, or Notion); a Google Sheet or Slides file -> what it is and the sign-ins that may read it
            # (its connections by id, each tried in turn: doc_text)
            links, plugin = {}, load_connector('docs')
            via = {}
            for account in sorted(self.doc_connections(area), key=lambda a: str(a['id'])) if plugin else ():
                via.setdefault(plugin.provider(self.config, account), []).append(account)
            said = doc_texts(db, run['event_ids'], run['id']) if plugin else []
        for text in said:
            for accounts in (via.get('google'), via.get('notion')):
                for file_id in plugin.doc_links_of(accounts[0], text) if accounts else ():
                    links.setdefault(file_id, tuple(a['id'] for a in accounts))
        files = {}
        for text in said:  # each on its own: one full of links hides no other's
            for file_id in plugin.doc_links(text) if not via.get('google') else ():
                links.setdefault(file_id, '')  # linked, with nothing here that opens it
            google_files.merge(files, plugin.file_links(text))
        for file_id, file in files.items():
            links.setdefault(file_id, {**file, 'accounts': self.file_accounts(area)})
        return job, run, links, area

    def no_google_docs(self):
        """What a run hears of a linked Google Doc when no Google Docs connection is in the to-do's area."""
        connect = 'connect Google Docs under Connections, or ' if doc_writes.google_offered({}, self.config) else ''
        return ('No Google Docs connection in this to-do’s area opens that doc. Read it with another Google sign-in you have for it, or ask the owner '
                f'to {connect}paste the part that matters in the chat')

    def file_accounts(self, area):
        """The owner's own Google sign-ins in this area that may read a linked Sheet or Slides file: their Google Docs
        connections, then their gog Google accounts, as far as each can do things (machine/abilities.py)."""
        plugin = load_connector('docs')
        return self.doc_connections(area, 'google') + [
            a for a in self.config.get('accounts', []) if plugin.gog_google(a) and a.get('actions') is not False
            and self.doc_reaches(a, area)]

    def doc_area(self, run):
        """The area gate every doc read of a run goes through (doc_text by event, link, Drive link or doc-find result,
        doc_find, doc_write_draft, note-find's live search): the to-do's one area as note-find reads it
        (todo_areas.current: its Work or Personal pin first, else its accounts by the area the owner gives each). No
        single area known: no doc is read. Each connection then has to be in it (doc_reaches)."""
        ids = json.loads(run['account_ids'] or '[]') if isinstance(run['account_ids'], str) else list(run['account_ids'] or ())
        area = todo_areas.current(ids, self.config.get('accounts', []), pinned=run['area'])
        if not area:
            raise OwnerError('This to-do is in more than one area: move it to Work or Personal before its docs are read')
        return {'boundaries': [area], 'emails': doc_writes.area(self.config, ids)['emails']}

    @staticmethod
    def doc_reaches(account, area):
        """Whether a connection is in a run's area (doc_area): the area the owner gives it is that one, exactly."""
        return area is None or todo_areas.area_of_account(account) in area['boundaries']

    def linked_file(self, file_id, linked, asked=None):
        """A linked Google Sheet's cells or Slides file's text: through the first of these sign-ins that can open it. The
        owner hears the most useful reason when none can."""
        if asked is not None and (not isinstance(asked, str) or len(asked) > 200):
            raise ValueError('Give a tab and cells, or slide numbers, as the range')
        plugin = load_connector('docs')
        if not linked['accounts']:
            raise ValueError(self.NO_DOC_CONNECTION)
        errors = []
        for account in linked['accounts'][:MAX_FILE_SIGNINS]:
            try:
                found = plugin.read_file(self.config, account, file_id, linked['kind'], CONNECTOR_HELPERS, linked['spots'], asked)
                # a Doc, Sheet or Slides file read through a link: its title and text untrusted, as a Docs link's are
                return untrusted_doc(found, account) if isinstance(found, dict) else found
            except SourceError as error:
                if doc_pages.refused(error):  # gone or closed to the owner: this connection's kept copy goes too, as linked_doc
                    doc_pages.purge(self.store, account, [file_id], timeutil.now())
                if error.category not in ('docs_files_not_granted', 'docs_no_access', 'docs_gone', 'docs_signin_expired', 'docs_no_signin'):
                    raise self.doc_read_error(error) from None  # this sign-in opened it, or Google is the one failing
                errors.append((error, account))
        error, account = min(errors, key=lambda e: ('docs_no_access', 'docs_gone', 'docs_files_not_granted').index(e[0].category)
                             if e[0].category in ('docs_no_access', 'docs_gone', 'docs_files_not_granted') else 3)
        if error.category == 'docs_files_not_granted':
            if any(docs_files_offered(self.config, a) for _, a in errors):
                raise ValueError('The Machine can’t read Google Sheets and Slides yet: press Allow Sheets and Slides on Google Docs under '
                                 'Connections, or paste the part that matters in the chat')
            raise ValueError('The Machine can’t read Google Sheets and Slides here: open the file and paste the part that matters in the chat')
        raise self.doc_read_error(error) from None

    def doc_connections(self, area, provider=None):
        """The owner's own Docs connections in this area that can do things (machine/abilities.py), Google or Microsoft."""
        plugin = load_connector('docs')
        # by the area the owner gives it (todo_areas.area_of_account): one they call Personal is Personal, whatever its boundary
        return [a for a in self.config.get('accounts', []) if a.get('service') in abilities.DOC_SERVICES and plugin and abilities.actions_on(a)
                and self.doc_reaches(a, area) and (provider is None or plugin.provider(self.config, a) == provider)]

    def doc_read_error(self, error):
        return ValueError({'docs_not_connected': 'Reading docs is not allowed for this account yet (Connect Google Docs or Microsoft documents)',
                           'docs_file_too_large': 'That file is too large to read here (open it in the browser instead)',
                           'docs_no_access': 'That file is private to someone else: it is not shared with the Google account connected here. Open it to ask for access, or paste the part that matters in the chat',
                           'docs_gone': 'That file was deleted, or its link is wrong',
                           'docs_file_kind': 'That file is not a Google Sheet or Slides file (an Excel or PowerPoint file in Drive). Download it and attach it in the chat',
                           'docs_drive_kind': 'That Drive file is not a Google Doc, Sheet or Slides file that can be read here (it may be a PDF or a photo). Download it and attach it in the chat',
                           'docs_range_unknown': 'That part is not in the file: give a tab and cells from the list of tabs, or slide numbers',
                           'docs_signin_expired': 'Google asks to sign in again (Reconnect under Connections)',
                           'microsoft_signin_blocked': 'Your organization’s Microsoft rules don’t let The Machine in. Ask your admin to allow The Machine.',
                           'docs_text_unsupported': 'That file has no text to read here (open it in the browser instead)'}.get(
                               error.category, f'The doc could not be read ({error.category})'))
