"""A prompt that says how much of its start is the same as last time, so a provider can keep that part (chatgpt_plan.request)."""
LAYER = 0


class Cut(str):
    """The prompt's text, for whoever doesn't look at `fixed`: the number of characters at its start that stay the same between calls."""

    fixed = 0

    def __new__(cls, start, rest=''):
        made = super().__new__(cls, start + rest)
        made.fixed = len(start)
        return made

    def __add__(self, more):  # what is said after it leaves its start as it was
        made = Cut(str(self) + more)
        made.fixed = self.fixed
        return made
