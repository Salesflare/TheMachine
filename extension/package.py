"""Builds the store packages of the browser extension (extension/STORE.md): one zip for the Chrome Web Store and Edge
Add-ons (manifest.json) and one for Firefox Add-ons (manifest.firefox.json as its manifest.json). Only the files the
extension runs, as they are in the repository: no build step, no minifying, nothing fetched.

    python3 extension/package.py [out_dir]     # default: extension/dist/
"""
import json
import pathlib
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
FILES = ('background.js', 'sanitize.js', 'address.js', 'sync.js', 'cdp-schema.js', 'control.js', 'consent.html', 'consent.js', 'options.html', 'options.js', 'popup.html',
         'popup.js', 'page.css', 'icons/16.png', 'icons/32.png', 'icons/48.png', 'icons/128.png')
# Fixed time for every entry, so the same files give the same zip
STAMP = (2026, 1, 1, 0, 0, 0)


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for target, manifest in (('chrome', 'manifest.json'), ('firefox', 'manifest.firefox.json')):
        version = json.loads((HERE / manifest).read_text())['version']
        path = out / f'the-machine-browser-history-{target}-{version}.zip'
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(zipfile.ZipInfo('manifest.json', STAMP), (HERE / manifest).read_bytes())
            for name in FILES:
                archive.writestr(zipfile.ZipInfo(name, STAMP), (HERE / name).read_bytes())
        made.append(path)
    return made


if __name__ == '__main__':
    for made in build(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'dist'):
        print(made)
