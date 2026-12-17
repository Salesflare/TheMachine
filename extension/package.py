"""Builds the store packages of the browser extension (extension/STORE.md): one zip for the Chrome Web Store
(manifest.json), one for Edge Add-ons (the same files, named "The Machine for Edge": EDGE) and one for Firefox Add-ons
(manifest.firefox.json as its manifest.json). Only the files the extension runs, as they are in the repository without
their comments (plain.py): no minifying, nothing fetched.

    python3 extension/package.py [out_dir]     # default: extension/dist/
"""
import json
import pathlib
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from plain import plain  # noqa: E402
FILES = ('background.js', 'sanitize.js', 'address.js', 'sync.js', 'cdp-schema.js', 'control.js', 'consent.html', 'consent.js', 'options.html', 'options.js', 'popup.html',
         'popup.js', 'page.css', 'icons/16.png', 'icons/32.png', 'icons/48.png', 'icons/128.png')
# Fixed time for every entry, so the same files give the same zip
STAMP = (2026, 1, 1, 0, 0, 0)
# Edge Add-ons asks listings not to name other browsers: its build carries its own name, and its own word in the
# strings that name the browser it runs in (the store text, the tab group's name). Each one must be found, so a
# change to those strings fails the build instead of shipping Chrome's to Edge.
EDGE = {
    'manifest.json': (('"name": "The Machine for Chrome"', '"name": "The Machine for Edge"'),
                      ('in your signed-in Chrome,', 'in your signed-in Edge,')),
    'control.js': (("'Your Machine is using Chrome'", "'Your Machine is using Edge'"),),
    'consent.html': (('<title>The Machine for Chrome</title>', '<title>The Machine for Edge</title>'),
                     ('“Your Machine is using Chrome”', '“Your Machine is using Edge”')),
    'popup.html': (('<title>The Machine for Chrome</title>', '<title>The Machine for Edge</title>'),),
    'options.html': (('<title>The Machine for Chrome settings</title>', '<title>The Machine for Edge settings</title>'),
                     ('<h1>The Machine for Chrome</h1>', '<h1>The Machine for Edge</h1>')),
}


def edge(name, data):
    for old, new in EDGE.get(name, ()):
        text = data.decode('utf-8')
        if text.count(old) != 1:
            raise SystemExit(f'package.py: {name} no longer has {old!r} once; update EDGE')
        data = text.replace(old, new).encode('utf-8')
    return data


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for target, manifest in (('chrome', 'manifest.json'), ('edge', 'manifest.json'), ('firefox', 'manifest.firefox.json')):
        version = json.loads((HERE / manifest).read_text())['version']
        path = out / f'the-machine-browser-history-{target}-{version}.zip'
        files = [('manifest.json', manifest)] + [(name, name) for name in FILES]
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
            for name, source in files:
                data = (HERE / source).read_bytes()
                archive.writestr(zipfile.ZipInfo(name, STAMP), plain(name, edge(name, data) if target == 'edge' else data))
        made.append(path)
    return made


if __name__ == '__main__':
    for made in build(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'dist'):
        print(made)
