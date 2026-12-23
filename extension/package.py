"""Builds the store packages of the browser extension (extension/STORE.md): one zip for the Chrome Web Store
(manifest.json), one for Edge Add-ons (the same files, saying Edge instead of Chrome: edge) and one for Firefox Add-ons
(manifest.firefox.json as its manifest.json). Only the files the extension runs, as they are in the repository without
their comments (plain.py): no minifying, nothing fetched.

    python3 extension/package.py [out_dir]     # default: extension/dist/
"""
import json
import pathlib
import re
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from plain import plain  # noqa: E402
FILES = ('background.js', 'sanitize.js', 'address.js', 'sync.js', 'cdp-schema.js', 'control.js', 'consent.html', 'consent.js', 'options.html', 'options.js', 'popup.html',
         'popup.js', 'page.css', 'icons/16.png', 'icons/32.png', 'icons/48.png', 'icons/128.png')
# Fixed time for every entry, so the same files give the same zip
STAMP = (2026, 1, 1, 0, 0, 0)
# Edge Add-ons asks listings not to name other browsers: its build says Edge wherever a person reads Chrome or this
# Chrome, in the manifest, the pages and their scripts, and the tab group's name. Elsewhere the word is the browser's
# user agent and stays.
SEEN = ('manifest.json', 'consent.html', 'consent.js', 'options.html', 'options.js', 'popup.html', 'popup.js')


def edge(name, data):
    if name in SEEN:
        return re.sub(rb'\b(?:this )?Chrome\b', b'Edge', data)
    return data.replace(b"'Your Machine is using Chrome'", b"'Your Machine is using Edge'") if name == 'control.js' else data


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for target, manifest in (('chrome', 'manifest.json'), ('edge', 'manifest.json'), ('firefox', 'manifest.firefox.json')):
        version = json.loads((HERE / manifest).read_text())['version']
        path = out / f'the-machine-browser-history-{target}-{version}.zip'
        files = [('manifest.json', manifest)] + [(name, name) for name in FILES]
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
            for name, source in files:
                data = plain(name, (HERE / source).read_bytes())
                archive.writestr(zipfile.ZipInfo(name, STAMP), edge(name, data) if target == 'edge' else data)
        made.append(path)
    return made


if __name__ == '__main__':
    for made in build(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'dist'):
        print(made)
