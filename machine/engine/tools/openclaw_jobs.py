"""Whether a call makes a new OpenClaw scheduled job: the cron tool (automations, its newer name) with add, or its command
in a shell. A to-do's run never makes one: what the owner asks to repeat becomes a routine of the app's own (assistant_signals
routines). Reading, changing or removing a job someone made is no business of this. The OpenClaw plugin decides the same
(openclaw-plugin/review-recovery.ts makesJob; tests/test_engine_gate.py puts the same calls through both)."""
from machine.engine.tools import shell

TOOLS = frozenset(('cron', 'automations'))
MAKERS = TOOLS | shell.TOOLS  # the tools adds() looks at
REFUSED = ('Nothing is scheduled. Not an OpenClaw job: use assistant_signals routines with do: add (when, what, who), so it shows on the Routines page and '
           "on this to-do, and its drafts come as a to-do to send. To do this same to-do once more later, save outcome:'snoozed' with snooze_until and recheck:true.")


def _adds(verb):
    return isinstance(verb, str) and verb.lower() in ('add', 'create')


def adds(tool, params):
    if tool in TOOLS:
        return _adds(params.get('action'))
    if tool not in shell.TOOLS:
        return False
    for stage in shell.stages(shell.command(params)):
        for i, word in enumerate(stage[:-2]):
            if word.rsplit('/', 1)[-1] == 'openclaw' and stage[i + 1] in TOOLS and _adds(stage[i + 2]):
                return True
    return False
