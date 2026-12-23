// A headless Chromium with a DevTools port for the Python tests, cut off from the desktop as every test's browser is
// (tests/browser.mjs), with a profile folder of its own that the caller made. Prints its port; ends when stdin closes.
//   node tests/fenced_chrome.mjs PROFILE_FOLDER [DOWNLOAD_FOLDER]
import {spawn} from 'node:child_process';
import {readFileSync, writeFileSync, mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {fencedEnv} from './browser.mjs';

const [profile, downloads] = process.argv.slice(2);
if (downloads) {
  mkdirSync(join(profile, 'Default'), {recursive: true});
  writeFileSync(join(profile, 'Default', 'Preferences'), JSON.stringify({download: {default_directory: downloads, prompt_for_download: false}}));
}
const chrome = spawn(process.env.CHROMIUM_PATH || '/usr/bin/chromium', ['--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage', '--use-mock-keychain',
  '--no-first-run', '--window-size=1280,900', '--remote-debugging-port=0', '--user-data-dir=' + profile, 'about:blank'], {env: fencedEnv(), stdio: 'ignore'});
chrome.on('exit', () => process.exit(0));
const until = Date.now() + 60000;
for (let port; !port; await new Promise(r => setTimeout(r, 50))) {
  try { port = readFileSync(join(profile, 'DevToolsActivePort'), 'utf8').split('\n')[0]; if (port) console.log(port); } catch { if (Date.now() > until) process.exit(1); }
}
process.stdin.resume();
process.stdin.on('end', () => chrome.kill());
