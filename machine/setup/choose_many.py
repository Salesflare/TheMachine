"""A setup's question with any number of answers, for `assistant connect` in a terminal and on the dashboard (onboarding.UI,
onboarding.WebUI): the sites Search Console follows. How a connector asks it: docs/adding-a-source.md."""


class InTerminal:
    def choose_many(self, prompt, rows, button=(), count='', note=''):
        """Any number of these, at least one. rows: dicts with `value` and `name`, and when there is more to say `about` (what
        it is), `at` (its exact address), `part_of` (the name of the row above it that holds it), `n` (a number: None while it
        is still being read, False when it can't be) and `on` (ticked at first). count: what `n` counts; button: the dashboard's
        ('Follow {} site', 'Follow {} sites'). The rows may still fill in while they are shown. Returns the picked values."""
        rows = list(rows)
        for number, row in enumerate(rows, 1):
            about = ', '.join(filter(None, (row.get('about'), row.get('at'), row.get('part_of') and f'part of {row["part_of"]}')))
            n = f'{row["n"]:,}' if type(row.get('n')) is int else ''
            self.say(f'  {number}. {"*" if row.get("on") else " "} {row["name"]}' + (f' ({about})' if about else '') + (f'  {n}' if n else ''))
        if count:
            self.say(f'  ({count})')
        if note:
            self.say(f'  {note}')
        ticked = [r['value'] for r in rows if r.get('on')]
        while True:
            answer = self.ask(f'{prompt} Numbers (1 3 5), all' + (', or Enter for the ones with *' if ticked else '')).lower().replace(',', ' ').split()
            if answer == ['all'] or not answer and not self.interactive and not ticked:
                return [r['value'] for r in rows]
            if not answer and ticked:
                return ticked
            if answer and all(a.isdigit() and 1 <= int(a) <= len(rows) for a in answer):
                return [r['value'] for number, r in enumerate(rows, 1) if str(number) in {a.lstrip('0') for a in answer}]


class OnPage:
    changing = False  # Change on its card: another pick (SETUP 'picks') on the sign-in it has

    def choose_many(self, prompt, rows, button=(), count='', note=''):
        """As UI.choose_many, in one list with ticks (dashboard/connections-picks.js)."""
        import onboarding
        for number, row in enumerate(list(rows)):  # their order may still change
            row['id'] = number
        self.extra = {'button': list(button), 'count': count, 'note': note}
        picked = self._ask('many', prompt, '', rows)
        chosen = [r['value'] for r in rows if r['id'] in picked] if isinstance(picked, list) else []
        if not chosen:
            raise onboarding.SetupError('Not one of the choices', 'start again')
        return chosen


def shown(question):
    """A setup's open question as the page gets it. A list's values stay here, and its rows may still fill in."""
    if question and question['kind'] == 'many':
        return {**question, 'options': [{k: v for k, v in row.items() if k != 'value'} for row in list(question['options'])]}
    return dict(question) if question else None
