"""The look back's part of the App (machine/routines/look_further.py) and what the gate needs of it (machine/routines/finding_gate.py).
A mixin of App (machine/main.py, APP_MIXINS)."""
from machine.app.promise_checks import activity_since
from machine.sources.calendar import company_domains


class FindingsApp:
    ACTIONS = {}

    def look_further_step(self):
        """Its turn, about every ten minutes while `look_further` is on (machine/routines/finding_steps.py)."""

    def finding_since(self, db, event_ids, **more):
        """What came after a finding's messages, in their conversations and any other with the same people, older mail included."""
        teammates = {x['email']: x['name'] for x in self.teammate_addresses()}
        return activity_since(db, event_ids, self.store.owner_user_ids, teammates, company_domains(self.config), history=True, **more)
