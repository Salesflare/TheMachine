#!/usr/bin/env python3
"""Refresh ai_tools.json: what a connected AI gets from a hosted Machine with its default settings, its capabilities and
its tools/list. The hosted service answers an AI with this file while a Machine is off (a trial that ended, say), so the
AI keeps the tools and their cards. It copies the file as data and never runs this code.

    python3 scripts/ai_tools.py          # after changing a tool; tests/test_ai_tools_file.py fails until then

The list is ChatGPT's, the longest: it has the tools only a card calls, which are marked as not for the model."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / 'ai_tools.json'


def make():
    sys.path.insert(0, str(ROOT))
    import ai_access
    import ai_apps
    import ai_skill_serve
    resources = (ai_apps.Host('chatgpt', None), *((ai_skill_serve.Skills(),) if ai_skill_serve.on({}) else ()))
    made = {'capabilities': ai_access._capabilities(True, resources),
            'tools': ai_access.tool_list(learnings=True, flags=ai_access.flags_on({}), resources=resources)}
    return json.dumps(made, ensure_ascii=False, indent=1) + '\n'


def compared(text):
    """The file as the test compares it: a card's address (ui://the-machine/<card>.<hash>.html) changes with every edit
    of its page, which needs no refresh."""
    return json.loads(re.sub(r'(ui://the-machine/\w+)\.[0-9a-f]{8}\.html', r'\1.html', text))


if __name__ == '__main__':
    FILE.write_text(make(), encoding='utf-8')
    print(f'{FILE.name} written')
