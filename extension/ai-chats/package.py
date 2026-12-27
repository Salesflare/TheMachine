"""Builds the AI chats extension (docs/agents.md, ChatGPT and Claude chats): one zip to unpack and load by hand in Chrome
or Edge. It is in no store. Its own files, and from the Browser history extension next to it the ones both use as they are
(address.js, page.css, the icons). Without their comments (../plain.py); no minifying, nothing fetched.

    python3 extension/ai-chats/package.py [out_dir]     # default: extension/dist/
"""
import json
import pathlib
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from plain import plain  # noqa: E402
FILES = {name: HERE / name for name in ('manifest.json', 'background.js', 'older.js', 'older-page.js', 'page.js', 'sites.js', 'relay.js', 'options.html', 'options.css', 'options.js')}
FILES.update({name: HERE.parent / name for name in ('address.js', 'page.css', 'icons/16.png', 'icons/32.png', 'icons/48.png', 'icons/128.png')})
STAMP = (2026, 1, 1, 0, 0, 0)  # fixed time for every entry, so the same files give the same zip


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    version = json.loads((HERE / 'manifest.json').read_text())['version']
    path = out / f'the-machine-ai-chats-{version}.zip'
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
        for name, source in FILES.items():
            archive.writestr(zipfile.ZipInfo(name, STAMP), plain(name, source.read_bytes()))
    return [path]


if __name__ == '__main__':
    for made in build(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'dist'):
        print(made)
