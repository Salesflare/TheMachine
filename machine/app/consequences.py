"""What follows from a change, the App's part (machine/routines/consequences.py).
A mixin of App (machine/main.py, APP_MIXINS)."""
from machine.owner_error import OwnerError
from machine.store import matters


class ConsequencesApp:
    ACTIONS = {'matter_line': 'matter_line'}

    def matter_line(self, name, args, owner_dashboard):
        """Not needed on one line of a to-do, a question on it answered, or that taken back (matters.answer)."""
        if not owner_dashboard:
            raise OwnerError('The owner picks this on the dashboard')
        return matters.answer(self, args.get('suggestion_id'), args.get('part'), args.get('to'))

    def consequences_step(self):
        """Its turn, about every ten minutes while `consequences` is on (machine/routines/finding_steps.py)."""
