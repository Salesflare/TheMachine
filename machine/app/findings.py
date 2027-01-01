"""The look back's part of the App (machine/routines/look_further.py) and what a finding needs of it (machine/store/findings.py).
A mixin of App (machine/main.py, APP_MIXINS)."""


class FindingsApp:
    ACTIONS = {}

    def look_further_step(self):
        """Its turn, about every ten minutes while `look_further` is on (machine/routines/finding_steps.py)."""
