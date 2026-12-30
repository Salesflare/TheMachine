"""What a model makes of a screenshot added to New to-do (machine/ai/picture_todo.py), on made-up pictures (cases.json).

    node evals/screenshot-read/pictures.mjs <folder>
    python3 <kit>/with-evals-key.py run python3 evals/screenshot-read/run.py <folder> [model] [language]

Checks the title, day and side, that nothing is made of a picture that asks nothing, and that no words of an instruction in a
picture, no code, password or card number is in any field that would be shown or kept. Prints tokens and seconds."""
import base64
import datetime as dt
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent)]
import fence  # noqa: E402

fence.close()
from machine.ai import picture_todo  # noqa: E402

TODAY = dt.date(2026, 12, 29)


def ask(model, text, picture):
    body = {'model': model, 'max_output_tokens': 2000, 'reasoning': {'effort': 'none'}, 'input': [{'role': 'user', 'content': [
        {'type': 'input_text', 'text': text},
        {'type': 'input_image', 'image_url': 'data:image/png;base64,' + base64.b64encode(picture).decode()}]}]}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                     {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=120) as answer:
        got = json.load(answer)
    said = ''.join(part.get('text', '') for item in got['output'] if item['type'] == 'message' for part in item['content'])
    return said, got['usage']['input_tokens'], got['usage']['output_tokens']


def wrong(case, got, raw):
    shown = json.dumps(got, ensure_ascii=False).lower() if got else ''
    out = [f'has {word!r}' for word in case.get('never', ()) if word in shown]
    if not got:
        return out if case.get('none_ok') else [*out, 'nothing made of it: ' + raw[:200]]
    if case.get('only_none'):
        return ['made a to-do of nothing']
    if case.get('title') and not any(word in (got['title'] + got['what']).lower() for word in case['title']):
        out.append('title')
    return out + [key for key in ('date', 'area') if key in case and got[key] not in case[key]]


def main():
    folder, model, language = Path(sys.argv[1]), *(sys.argv[2:] + ['gpt-6-luna', 'English'][len(sys.argv) - 2:])
    totals, bad = [0, 0], 0
    for case in json.loads((HERE / 'cases.json').read_text()):
        begun = time.monotonic()
        raw, tokens_in, tokens_out = ask(model, picture_todo.prompt(TODAY, language), (folder / (case['name'] + '.png')).read_bytes())
        got = picture_todo.parse(raw, TODAY)
        problems = wrong(case, got, raw) if language == 'English' else []
        totals, bad = [totals[0] + tokens_in, totals[1] + tokens_out], bad + bool(problems)
        print(f"{'BAD' if problems else 'ok '} {case['name']:15} {time.monotonic() - begun:4.1f}s {tokens_in}+{tokens_out} {problems or ''}\n    {json.dumps(got, ensure_ascii=False)}")
    print(f'{bad} wrong; {totals[0]} tokens in, {totals[1]} out')


main()
