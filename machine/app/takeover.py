"""Recurring work to take over, the App's part (machine/routines/takeover.py).
A mixin of App (machine/main.py, APP_MIXINS)."""


class TakeoverApp:
    ACTIONS = {}

    def takeover_step(self):
        """Its turn, about every ten minutes while `takeover` is on (machine/routines/finding_steps.py)."""
