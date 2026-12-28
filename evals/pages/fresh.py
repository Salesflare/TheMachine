"""New requests over the same made-up company and household, by a model that knows what a page is for and the facts, and nothing of the code or of
the requests there are: python3 evals/pages/fresh.py <relay> <file> [files of earlier requests]. Read the answers it gives before using them (run.py --requests)."""
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent.parent)]
import world  # noqa: E402

ASK = '''Robin Vale runs a small company, Lantern Software, and has a family life. Robin's own assistant reads their mail, WhatsApp, LinkedIn messages, calendar, shared documents and
Rankshift (AI visibility), and keeps the people and organizations they know, birthdays, promises, project boards, to-dos, goals and routines. Its Pages tab makes a page
from one sentence: "What should this page show?". Today is Monday 14 December 2026.
FACTS is all there is to know. Write 20 sentences Robin, or somebody else with this data, would really type there: short, loose, the way people type on a phone, some with a typo or half a
sentence. Languages: 6 in English, and 2 each in Dutch, German, French, Spanish, Italian, Brazilian Portuguese and Japanese. Spread them over people, organizations,
projects, money, travel, messages, habits and time; none twice. Two of the 20 ask for something the facts can't tell.
For each give the right answer from FACTS, exact and complete, with what a page may leave out or show as well. Reply only with JSON:
[{"lang":"en","about":"people","say":"...","right":"..."}]
FACTS
'''


def main():
    facts = json.dumps(dict(truth=world.truth(), mail=[dict(days_ago=m[1], sender=m[2], title=m[3], body=m[4]) for m in world.MAIL], goals=['Run a half marathon in spring', 'Ten paying design studios by March'],
                            routines=['Weekly numbers', 'Water the plants']), ensure_ascii=False)
    before = [x['say'] for name in sys.argv[3:] for x in json.loads(Path(name).read_text())]
    ask = ASK.replace('FACTS\n', 'Somebody else wrote these before; write other ones: ' + json.dumps(before, ensure_ascii=False) + '\nFACTS\n') if before else ASK
    body = dict(model='gpt-6.1-terra', input=ask + facts, reasoning=dict(effort='medium'), max_output_tokens=8000)
    with urllib.request.urlopen(urllib.request.Request(sys.argv[1] + '/responses', json.dumps(body).encode(), {'Content-Type': 'application/json'}), timeout=170) as answer:
        text = ''.join(c.get('text', '') for x in json.load(answer).get('output', []) for c in x.get('content') or [])
    found = json.loads(re.search(r'\[.*\]', text, re.S)[0])
    Path(sys.argv[2]).write_text(json.dumps([dict(n=(201 if before else 101) + n, **x) for n, x in enumerate(found)], ensure_ascii=False, indent=1) + '\n')
    print(len(found))


if __name__ == '__main__':
    main()
