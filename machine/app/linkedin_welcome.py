"""The LinkedIn welcome's card on the LinkedIn connection (machine/people/linkedin_welcome.py): the owner writes the three texts, picks
the daily cap and the key connection that adds people, approves exactly that once, and pauses, resumes or stops it. A
mixin of assistant.App (APP_MIXINS). Each action is the owner's own, on the dashboard, never an agent's or a connected
AI's call. Only while the config flag "linkedin_welcome" is on."""
from machine import ai_access
from machine.people import linkedin_welcome

from machine import feature_flags
from machine.owner_error import OwnerError


class LinkedInWelcomeApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('linkedin_welcome_view', 'linkedin_welcome_save', 'linkedin_welcome_approve', 'linkedin_welcome_state'),
                            'linkedin_welcome_action')

    def linkedin_welcome_sources(self, db):
        """Connected AIs and keys with Read & edit, with key details for the setup hint."""
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='ai_connections'").fetchone():
            return []
        return db.execute("SELECT id,name,kind,expires_at FROM ai_connections WHERE level='draft' AND off_at IS NULL ORDER BY name,id").fetchall()

    def linkedin_welcome_view(self, db):
        rows = self.linkedin_welcome_sources(db)
        now = ai_access.stamp()
        return {**linkedin_welcome.view(db, ((r['id'], r['name']) for r in rows)),
                'has_key': any(r['kind'] == 'key' and r['expires_at'] > now for r in rows)}

    def linkedin_welcome_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner sets the LinkedIn welcome, on the dashboard')
        if name == 'linkedin_welcome_view' and feature_flags.on(self.config, 'linkedin_sequences'):
            return {'sequences': True}  # the card shows LinkedIn sequences instead, the welcome among them
        if not feature_flags.on(self.config, 'linkedin_welcome') or not feature_flags.linkedin_welcome_on(self.config):
            raise OwnerError('The LinkedIn welcome isn’t on for this Machine')
        with self.store.connect() as db:
            if name == 'linkedin_welcome_view':
                return self.linkedin_welcome_view(db)
            db.execute('BEGIN IMMEDIATE')
            if name == 'linkedin_welcome_save':
                texts, cap, source = args.get('texts'), args.get('cap'), args.get('adds') or None  # not `source`: the dashboard sets that
                if not isinstance(texts, dict) or not isinstance(cap, int) or isinstance(cap, bool) or not 1 <= cap <= 50:
                    raise OwnerError('The daily cap is 1 to 50 invites.')
                if source and not any(r['id'] == source for r in self.linkedin_welcome_sources(db)):
                    raise OwnerError('Pick a connection with Read & edit.')
                if any(len(str(texts.get(k) or '')) > 2000 for k in ('invite', 'dm1', 'dm2')):
                    raise OwnerError('Keep each message under 2000 characters.')
                linkedin_welcome.save(db, texts, cap, source)
            elif name == 'linkedin_welcome_approve':
                try:
                    li = linkedin_welcome.account(self.config)
                    if not li:
                        raise OwnerError('Connect LinkedIn first.')
                    linkedin_welcome.approve(db, args.get('revision'), account=li['id'])  # it sends from this account only
                except ValueError as error:
                    raise OwnerError(str(error)) from None
            elif name == 'linkedin_welcome_state':
                do = args.get('do')
                if do == 'pause':
                    linkedin_welcome.pause(db, None, by='owner')
                elif do == 'resume':
                    linkedin_welcome.resume(db)
                elif do == 'stop':
                    linkedin_welcome.stop(db)
                else:
                    raise OwnerError('Say pause, resume or stop')
            return self.linkedin_welcome_view(db)
