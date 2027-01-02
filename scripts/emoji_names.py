"""Writes machine/emoji_names.json: every standard emoji by the names Slack has for it, from emoji-data, the list Slack's own emojis come
from (github.com/iamcal/emoji-data, MIT). machine/emoji_names.py reads it. Run it again for new emojis, with that project's emoji.json:

    python3 scripts/emoji_names.py emoji.json"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'machine/emoji_names.json'
ALSO = {'simple_smile': 'slightly_smiling_face'}  # Slack's own, from before it had the standard ones


def main():
    names = {}
    for row in json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')):
        emoji = ''.join(chr(int(part, 16)) for part in row['unified'].split('-'))
        for name in dict.fromkeys([row['short_name'], *row['short_names']]):  # the name Slack gives a reaction comes first (emoji_names.code)
            names[name] = emoji
    names.update({name: names[as_] for name, as_ in ALSO.items()})
    OUT.write_text(json.dumps(names, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
