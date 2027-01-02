"""The background step that gives each of the finders its turn (App.style_step, about every ten minutes): what follows from a change
first, as it has a date, then the look back, then recurring work, then what is looked up again and again. Each is off until its flag is on, and one that fails never stops the next."""
from __future__ import annotations

import logging

from machine import feature_flags

LOG = logging.getLogger('personal-assistant')
TURNS = (('consequences', 'consequences_step'), ('look_further', 'look_further_step'), ('takeover', 'takeover_step'),
         ('lookups_again', 'lookups_step'))  # (its flag, App's method)


def soon(app):
    """The look back's turn between two of these, in the same thread: what it waited for is there."""
    step(app, [t for t in TURNS if t[0] == 'look_further'])


def step(app, turns=TURNS):
    for flag, name in turns:
        if not feature_flags.on(app.config, flag):
            continue
        try:
            getattr(app, name)()
        except Exception as error:  # noqa: BLE001 - tried again in ten minutes
            LOG.warning('%s step error=%s', flag, type(error).__name__)
