"""Owner-dashboard API for standalone LinkedIn initials. Never available to a connected AI or review worker."""
import linkedin_initial
import linkedin_welcome
from machine.owner_error import OwnerError


class LinkedInInitialApp:
    ACTIONS = dict.fromkeys(('linkedin_initial_context', 'linkedin_initial_prepare', 'linkedin_initial_confirm',
                            'linkedin_initial_status'), 'linkedin_initial_action')

    def linkedin_initial_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner sends LinkedIn initials, from the dashboard.')
        if name == 'linkedin_initial_context':
            li = linkedin_initial.account(self.config, args.get('account'))
            return linkedin_initial.context(linkedin_welcome.Reader(self.config, li), args.get('profile'), args.get('owner'))
        if name == 'linkedin_initial_prepare':
            return linkedin_initial.prepare(self.store.connect, self.config, args)
        if name == 'linkedin_initial_confirm':
            return linkedin_initial.confirm(self.store.connect, self.config, args)
        return linkedin_initial.status(self.store.connect, self.config, args.get('token'))
