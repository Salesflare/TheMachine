"""The versioned model families that can gain another entry in the picker."""
import json
from pathlib import Path
import re

LAYER = 0  # names of models, read from one list (a leaf)

GPT = re.compile(json.loads((Path(__file__).resolve().parents[1] / 'openclaw-plugin/model-families.json').read_text())['gpt'])
CLAUDE = re.compile(r'claude-(opus|sonnet|haiku|fable)-([0-9]{1,2}(?:[.-][0-9]{1,2})*)(?:-[0-9]{8})?')
CLAUDE_OLD = re.compile(r'claude-([0-9]{1,2}(?:[.-][0-9]{1,2})*)-(opus|sonnet|haiku|fable)(?:-[0-9]{8})?')
GEMINI = re.compile(r'gemini-([0-9]+(?:\.[0-9]+)*)-(pro|flash(?:-lite)?|carbon|neon|argon|hydrogen)(?:-preview(?:-[0-9]{2}-[0-9]{2})?)?')
GPT_SOL = ('gpt', 'sol')


def versioned(name):
    """(family, numeric version), or None for an alias, another family, or an unknown name."""
    for stem, pattern in (('gpt', GPT), ('claude', CLAUDE), ('claude', CLAUDE_OLD), ('gemini', GEMINI)):
        found = pattern.fullmatch(name.lower())
        if found:
            number, tier = found.groups()[::-1] if pattern is CLAUDE else found.groups()
            parts = tuple(map(int, re.split(r'[.-]', number)))
            while len(parts) > 1 and parts[-1] == 0:
                parts = parts[:-1]
            return (stem, tier), parts
    return None


def astra(ref):
    """Whether a model ref or id is any GPT Astra, including a ref with an auth profile."""
    found = versioned(str(ref or '').split('@', 1)[0].rsplit('/', 1)[-1])
    return found is not None and found[0] == ('gpt', 'astra')
