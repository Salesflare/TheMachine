"""Makes the made-up set of evals/meaning-search: scenarios (a message with the answer, look-alikes that don't have it, a
second message on the same matter, and the questions) in 8 languages, and filler messages. Every person, company and
address is invented by the model, every domain ends in .example.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/meaning-search/make_set.py --out DIR [--cap 6.0]

Answers are kept per call in DIR/raw, so a stopped run goes on where it was. --cap: US dollars at list price
(gpt-6.1-terra 1.00 in, 5.00 out; gpt-6-luna 0.10 in, 0.50 out, per million tokens; developers.openai.com/api/docs/pricing,
2026-12-22). It stops there."""
import argparse
import concurrent.futures
import json
import os
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from machine.locale_prefs import SPOKEN_NAMES  # noqa: E402

LANGS = {code: SPOKEN_NAMES[code] for code in ('en', 'nl', 'fr', 'de', 'es', 'pt', 'it', 'ja')}
LANGS['nl'] += ' (as written in Belgium and the Netherlands)'
LANGS['pt'] = 'Brazilian ' + LANGS['pt']
CROSS = {'en': 'nl', 'nl': 'en', 'fr': 'en', 'de': 'en', 'es': 'en', 'pt': 'en', 'it': 'fr', 'ja': 'en'}
CHANNELS = ['email', 'WhatsApp chat', 'Slack message', 'email', 'meeting notes', 'SMS or app notification', 'support ticket', 'email']
TOPICS = '''a contract renewal and its notice period|a child's school trip|a leaking boiler|a job candidate's salary wish|a delayed delivery of furniture|a customer who wants to leave
a dentist appointment|a conference talk proposal|a broken laptop at work|a shared holiday house|a supplier's price increase|an insurance claim after water damage
a product launch date|a birthday surprise|car maintenance and tires|a tax return document|a bug that customers report|a neighbor's building works
a visa for a business trip|a sports club membership|a pricing page redesign|a lost parcel|a mortgage offer|a new colleague's first day
a vegetarian dinner for guests|an unpaid invoice|a flight change|a school parent meeting|an investor update|a pet at the vet
a server outage|a wedding invitation|a parking permit|a partnership proposal|a physiotherapy schedule|an office move
a password or access request|a football training canceled|a podcast invitation|a garden landscaper's quote|a data processing agreement|a borrowed ladder
an election of the works council|a translation job|a concert ticket|a train strike|a warranty repair of a coffee machine|a survey result'''.replace('\n', '|').split('|')
PRICE = {'gpt-6.1-terra': (1.0, 5.0), 'gpt-6-luna': (0.1, 0.5)}
SCENARIOS = '''Make {n} made-up scenarios to test search in one person's messages. Language of all messages: {lang}. Topics and channels, one per scenario:
{topics}

For each scenario write realistic, specific messages, as real people and companies write them in that channel (lengths vary: a chat line can be 8 words, an email 60 to 180 words, meeting notes 100 to 250 words). Use invented names that fit the language; every email address and website ends in .example. No placeholders.
- "target": the one message that holds a specific answer.
- "near": 3 other messages on the same topic with similar words, from other people or about other cases, that do NOT answer the question. Tempting, not trivially off.
- "follow": one later message about the same matter as the target in ANOTHER channel (someone answering, confirming or canceling it), worded differently, sharing as few words with the target as is natural.
- "ask": the question the person types weeks later, in {lang}, remembered in their own words: it means the same but does not reuse the target's nouns and verbs where a natural other word exists. It must be answerable only by "target".
- "words": what someone types who remembers a detail: 2 to 4 words, all appearing in the target, among them a name or rare word.
- "cross": the same need as "ask", asked in {cross}.
- "answer": the answer, short.
Give JSON only: {{"scenarios":[{{"target":{{"title":"","body":""}},"near":[{{"title":"","body":""}}],"follow":{{"title":"","body":""}},"ask":"","words":"","cross":"","answer":""}}]}}
A chat, SMS or Slack title is the sender's or channel's name.'''
FILLER = '''Write {n} unrelated made-up messages from one person's mailbox and chats, in {lang}, as real ones look: newsletters, receipts, shipping notices, calendar notes, small talk, work threads, ticket updates, reminders. Mix lengths from one line to 150 words. Think of {seed}. Invented names; every address and website ends in .example. JSON only: {{"messages":[{{"title":"","body":""}}]}}'''


class Spent:
    def __init__(self, cap):
        self.cap, self.usd, self.lock = cap, 0.0, threading.Lock()

    def add(self, model, usage):
        i, o = PRICE[model]
        with self.lock:
            self.usd += usage.get('input_tokens', 0) / 1e6 * i + usage.get('output_tokens', 0) / 1e6 * o


def call(spent, model, prompt, most=12000):
    if spent.usd >= spent.cap:
        raise SystemExit('cap reached')
    body = {'model': model, 'input': prompt, 'max_output_tokens': most, 'reasoning': {'effort': 'low'}, 'text': {'format': {'type': 'json_object'}}}
    for attempt in range(5):
        request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                         {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(request, timeout=240) as response:
                data = json.load(response)
            spent.add(model, data.get('usage') or {})
            text = ''.join(c.get('text', '') for item in data['output'] if item['type'] == 'message' for c in item['content'])
            return json.loads(text)
        except urllib.error.HTTPError as error:
            if error.code not in (408, 429, 500, 502, 503, 504):
                raise SystemExit(f'http {error.code} {error.read()[:200]}')
        except (OSError, ValueError, KeyError):
            pass
        time.sleep(5 * 2 ** attempt)
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True); p.add_argument('--cap', type=float, default=6.0)
    p.add_argument('--per-lang', type=int, default=48); p.add_argument('--filler', type=int, default=640)
    a = p.parse_args()
    out = Path(a.out); (out / 'raw').mkdir(parents=True, exist_ok=True)
    spent, jobs, rng = Spent(a.cap), [], random.Random(7)
    for code, lang in LANGS.items():
        order = TOPICS[:]; rng.shuffle(order)
        for at in range(0, a.per_lang, 3):
            pick = [(order[(at + k) % len(order)], CHANNELS[(at + k) % len(CHANNELS)]) for k in range(3)]
            jobs.append((f'{code}-s{at:03}', 'gpt-6.1-terra', SCENARIOS.format(n=3, lang=lang, cross=LANGS[CROSS[code]],
                         topics='\n'.join(f'{n}. {t} ({c})' for n, (t, c) in enumerate(pick, 1)))))
        for at in range(0, a.filler, 20):
            jobs.append((f'{code}-f{at:03}', 'gpt-6-luna', FILLER.format(n=20, lang=lang, seed=', '.join(rng.sample(TOPICS, 4)))))

    def run(job):
        name, model, prompt = job
        path = out / 'raw' / (name + '.json')
        if path.exists():
            return
        data = call(spent, model, prompt)
        if data:
            path.write_text(json.dumps(data, ensure_ascii=False))
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for n, _ in enumerate(pool.map(run, jobs), 1):
            if n % 40 == 0:
                print(f'{n}/{len(jobs)} ${spent.usd:.2f}', flush=True)
    build(out)
    print(f'spent ${spent.usd:.2f}')


def clean(m):
    return {'title': re.sub(r'\s+', ' ', str(m.get('title') or ''))[:300], 'body': str(m.get('body') or '')[:8000]}


def build(out):
    """DIR/raw to messages.jsonl (id, lang, title, body) and questions.jsonl (id, split, lang, kind, text or seed, gold, near)."""
    messages, questions = [], []

    def add(lang, m):
        messages.append({'id': len(messages) + 1, 'lang': lang, **clean(m)})
        return len(messages)
    for path in sorted((out / 'raw').glob('*.json')):
        code, part = path.stem.split('-')
        data = json.loads(path.read_text())
        if part[0] == 'f':
            for m in data.get('messages', []):
                if isinstance(m, dict) and m.get('body'):
                    add(code, m)
            continue
        for n, s in enumerate(data.get('scenarios', [])):
            try:
                gold, near, follow = add(code, s['target']), [add(code, m) for m in s['near']], add(code, s['follow'])
                # every third scenario is for building and choosing, the rest is held out
                split = 'dev' if (int(part[1:]) // 3 + n) % 3 == 0 else 'heldout'
                base = {'split': split, 'lang': code, 'near': near, 'answer': s['answer'], 'scenario': f'{path.stem}-{n}'}
                questions += [{**base, 'kind': 'ask', 'text': s['ask'], 'gold': [gold], 'also': [follow]},
                              {**base, 'kind': 'words', 'text': s['words'], 'gold': [gold], 'also': [follow]},
                              {**base, 'kind': 'cross', 'text': s['cross'], 'gold': [gold], 'also': [follow]},
                              {**base, 'kind': 'related', 'seed': gold, 'gold': [follow], 'also': []}]
            except (KeyError, TypeError):
                continue
    for name, rows in (('messages', messages), ('questions', questions)):
        (out / (name + '.jsonl')).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
    print(len(messages), 'messages', len(questions), 'questions')


if __name__ == '__main__':
    main()
