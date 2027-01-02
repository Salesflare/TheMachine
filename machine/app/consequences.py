"""What follows from a change, the App's part (machine/routines/consequences.py).
A mixin of App (machine/main.py, APP_MIXINS)."""


class ConsequencesApp:
    ACTIONS = {}

    def consequences_step(self):
        """Its turn, about every ten minutes while `consequences` is on (machine/routines/finding_steps.py)."""
