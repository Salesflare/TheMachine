"""LinkedIn sequences on the LinkedIn connection (linkedin_sequences.py): the list with the account-wide limits, a
sequence's editor (steps, limits, send hours, who may add people), Approve, Pause, Resume, Stop and Delete, and its
people (add a pasted list or a CSV file, stop or remove someone). A mixin of assistant.App (APP_MIXINS). Each action is
the owner's own, on the dashboard, never an agent's or a connected AI's call. Only while the config flag
"linkedin_sequences" is on; with it off the LinkedIn welcome's own card stays (machine/app/linkedin_welcome.py)."""
import ai_access
import linkedin_sequences as seq

from machine.owner_error import OwnerError

STATES = {'pause': seq.pause, 'resume': seq.resume, 'stop': seq.stop}


class LinkedInSequencesApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('linkedin_sequences_view', 'linkedin_sequence_get', 'linkedin_sequence_create', 'linkedin_sequence_save',
                             'linkedin_sequence_approve', 'linkedin_sequence_state', 'linkedin_sequence_people', 'linkedin_sequence_person',
                             'linkedin_limits_save'), 'linkedin_sequences_action')

    def linkedin_sequences_connections(self, db):
        return [(r['id'], r['name']) for r in self.linkedin_welcome_sources(db)]

    def linkedin_sequences_overview(self, db):
        rows = self.linkedin_welcome_sources(db)
        li = seq.account(self.config)
        now = ai_access.stamp()
        return {**seq.overview(db, [(r['id'], r['name']) for r in rows], li['id'] if li else None),
                'has_key': any(r['kind'] == 'key' and r['expires_at'] > now for r in rows), 'connected': bool(li)}

    def linkedin_sequences_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner sets LinkedIn sequences, on the dashboard')
        if not self.config.get('linkedin_sequences'):
            raise OwnerError('LinkedIn sequences aren’t on for this Machine')
        sid = args.get('id')
        try:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if name == 'linkedin_sequences_view':
                    return self.linkedin_sequences_overview(db)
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
                    added = sum(seq.add(db, sid, n, slug, 'owner', company=c) == 'added' for slug, n, c in found[:500])
                    return {**seq.detail(db, sid, self.linkedin_sequences_connections(db)), 'added': added, 'given': len(found)}
                elif name == 'linkedin_sequence_person':
                    person, do = args.get('person'), args.get('do')
                    if not isinstance(person, int) or do not in ('stop', 'remove'):
                        raise OwnerError('Say stop or remove')
                    (seq.stop_person if do == 'stop' else seq.remove_person)(db, sid, person)
                return seq.detail(db, sid, self.linkedin_sequences_connections(db))
        except ValueError as error:
            raise OwnerError(str(error), field=getattr(error, 'field', None)) from None
