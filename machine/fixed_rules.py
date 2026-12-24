"""A one-shot prompt that knows how much of its start is fixed rules, the same in every such call. A model reads earlier text
again from its cache only up to the end of its instructions, never halfway through one message (measured 2026-12-24), so a way
that can sends the rules as instructions and the rest as the message (machine/engine/kinds/once.py). Every other way sends it whole, as any text."""
LAYER = 0


class Prompt(str):
    """`rules` then `rest`, as one text. Text added to its end keeps the mark."""
    rules = ''

    def __new__(cls, rules, rest=''):
        out = super().__new__(cls, rules + rest)
        out.rules = rules
        return out

    def __add__(self, more):
        return Prompt(self.rules, str(self)[len(self.rules):] + more)


def split(text):
    """(the fixed rules, '' when it has none marked; the rest)"""
    rules = getattr(text, 'rules', '')
    return rules, str(text)[len(rules):].lstrip('\n') if rules else str(text)
