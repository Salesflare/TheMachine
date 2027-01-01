"""The background step that gives each of the three finders its turn (App.style_step, about every ten minutes): what follows from a change
first, as it has a date, then the look back, then recurring work. Each is off until its flag is on, and one that fails never stops the next."""
from __future__ import annotations

import logging

from machine import feature_flags

LOG = logging.getLogger('personal-assistant')
TURNS = (('consequences', 'consequences_step'), ('look_further', 'look_further_step'), ('takeover', 'takeover_step'))  # (its flag, App's method)


def step(app):
    for flag, name in TURNS:
        if not feature_flags.on(app.config, flag):
            continue
        try:
            getattr(app, name)()
        except Exception as error:  # noqa: BLE001 - tried again in ten minutes
            LOG.warning('%s step error=%s', flag, type(error).__name__)
