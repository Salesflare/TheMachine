"""LinkedIn sequences on the LinkedIn connection (linkedin_sequences.py): the list with the account-wide limits, a
sequence's editor (steps, limits, send hours, who may add people), Approve, Pause, Resume, Stop and Delete, and its
people (add a pasted list or a CSV file, write someone's personal line, stop or remove someone). A mixin of assistant.App (APP_MIXINS). Each action is
the owner's own, on the dashboard, never an agent's or a connected AI's call. Only while the config flag
"linkedin_sequences" is on; with it off the LinkedIn welcome's own card stays (machine/app/linkedin_welcome.py)."""
from machine import ai_access
import i18n
import linkedin_sequences as seq

from machine import feature_flags
from machine.app import sequence_stops
from machine.owner_error import OwnerError

STATES = {'pause': seq.pause, 'resume': seq.resume, 'stop': seq.stop}


class LinkedInSequencesApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('linkedin_sequences_view', 'linkedin_sequence_get', 'linkedin_sequence_create', 'linkedin_sequence_save',
                             'linkedin_sequence_approve', 'linkedin_sequence_state', 'linkedin_sequence_people', 'linkedin_sequence_person',
                             'linkedin_limits_save'), 'linkedin_sequences_action') | {'linkedin_sequences_resume': 'linkedin_sequences_resume'}

    def linkedin_sequences_resume(self, name, args, owner_dashboard=False):
        """Resume on the to-do about sequences that stopped by themselves: all of them with its reason, the welcome too with
        only its own flag on. The to-do closes at once."""
        if not owner_dashboard:
            raise OwnerError('Only the owner sets LinkedIn sequences, on the dashboard')
        why, account = args.get('why'), args.get('account')
        if why not in seq.PAUSES or not isinstance(account, str) or not seq.account(self.config, account):
            raise OwnerError('Connect LinkedIn first.')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            resumed = seq.resume_all(db, account, why)
        sequence_stops.todos(self.store, self.config)
        return {'resumed': len(resumed)}

    def linkedin_sequences_connections(self, db):
        return [(r['id'], r['name']) for r in self.linkedin_welcome_sources(db)]

    def linkedin_sequences_overview(self, db):
        rows = self.linkedin_welcome_sources(db)
        li = seq.account(self.config)
        now = ai_access.stamp()
        return {**seq.overview(db, [(r['id'], r['name']) for r in rows], li['id'] if li else None, config=self.config),
                'has_key': any(r['kind'] == 'key' and r['expires_at'] > now for r in rows), 'connected': bool(li)}

    def _linkedin_person(self, db, sid, slug, name, company, line):
        """One row of the owner's list into a sequence; a line that can't go out refuses the list, saying whose."""
        try:
            return seq.add(db, sid, name, slug, 'owner', company=company, line=line)
        except OwnerError as error:
            raise OwnerError(i18n.t('{}: {}', name or slug, error), field='text') from None

    def linkedin_sequences_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner sets LinkedIn sequences, on the dashboard')
        if not feature_flags.on(self.config, 'linkedin_sequences'):
            raise OwnerError('LinkedIn sequences aren’t on for this Machine')
        sid = args.get('id')
        try:
            with self.store.connect() as db:
                if name == 'linkedin_sequences_view':
                    return self.linkedin_sequences_overview(db)
                if name == 'linkedin_sequence_get':
                    return seq.detail(db, sid if isinstance(sid, int) else None, self.linkedin_sequences_connections(db), config=self.config)
                db.execute('BEGIN IMMEDIATE')
                if name == 'linkedin_limits_save':
                    li = seq.account(self.config)
                    if not li:
                        raise OwnerError('Connect LinkedIn first.')
                    seq.save_limits(db, li['id'], args.get('limits') or {})
                    return self.linkedin_sequences_overview(db)
                if name == 'linkedin_sequence_create':
                    li = seq.account(self.config)
                    sid = seq.create(db, args.get('name'), args.get('preset') or 'existing', account=li['id'] if li else None)['id']
                elif not isinstance(sid, int) or seq.get(db, sid) is None:
                    raise OwnerError('That sequence is gone.')
                elif name == 'linkedin_sequence_save':
                    changes = {k: args[k] for k in ('name', 'area', 'steps', 'cap', 'hourly', 'hours', 'sources') if k in args}
                    allowed = {c for c, _ in self.linkedin_sequences_connections(db)}
                    if any(s not in allowed for s in changes.get('sources') or ()):
                        raise OwnerError('Pick a connection with Read & edit.')
                    seq.save(db, sid, changes)
                elif name == 'linkedin_sequence_approve':
                    if not seq.flag_on(seq.get(db, sid), self.config):
                        raise OwnerError('The LinkedIn welcome isn’t on for this Machine')
                    li = seq.account(self.config)
                    if not li:
                        raise OwnerError('Connect LinkedIn first.')
                    seq.approve(db, sid, args.get('revision'), account=li['id'])  # it sends from this account only
                elif name == 'linkedin_sequence_state':
                    do = args.get('do')
                    if do == 'delete':
                        seq.delete(db, sid)
                        return self.linkedin_sequences_overview(db)
                    if do not in STATES:
                        raise OwnerError('Say pause, resume, stop or delete')
                    STATES[do](db, sid, by='owner') if do != 'pause' else seq.pause(db, sid, None, by='owner')
                elif name == 'linkedin_sequence_people':
                    found = seq.parse_people(args.get('text'))
                    if not found:
                        raise OwnerError('Paste LinkedIn profile links, one per line.')
                    got = [self._linkedin_person(db, sid, *p) for p in found[:500]]
                    return {**seq.detail(db, sid, self.linkedin_sequences_connections(db), config=self.config),
                            'added': got.count('added') + got.count('resumed'),
                            'no_line': got.count('no-line'), 'given': len(found)}
                elif name == 'linkedin_sequence_person':
                    person, do = args.get('person'), args.get('do')
                    if not isinstance(person, int) or do not in ('stop', 'remove', 'line'):
                        raise OwnerError('Say stop, remove or line')
                    if do == 'line':
                        seq.set_line(db, sid, person, args.get('line'))
                    else:
                        (seq.stop_person if do == 'stop' else seq.remove_person)(db, sid, person)
                return seq.detail(db, sid, self.linkedin_sequences_connections(db), config=self.config)
        except ValueError as error:
            raise OwnerError(str(error), field=getattr(error, 'field', None)) from None
