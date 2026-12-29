// The real screenshots in What's new (`shot` on an entry, machine/store/whats_new.py), taken from a running sandbox, so from
// made-up data only. Each is a 440 by 180 piece of the page around its one highlight, light and dark, at twice that size,
// at most 40 KB. Writes brand/news/<entry id>-light.webp and -dark.webp.
//
//   python3 sandbox/run.py --state busy,trip_line,detail_sources,spam_auto --port 8876
//   node sandbox/whats_new_shots.mjs --url http://127.0.0.1:8876
//   node sandbox/whats_new_shots.mjs --only trip-line --out /tmp/news
//
// Keep the top right corner empty: the notice's × is there. A new one: add its entry id to SHOTS with the page (`hash`), what to press there (`open`), what to ring (`ring`) and, when the crop
// needs it, how far that stands from the top (`top`, else centered), a wider page (`width`) and what to leave out (`hide`). Then `shot` on its entry.
import {mkdirSync, writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {join} from 'node:path';

const args = Object.fromEntries(process.argv.slice(2).reduce((out, a, i, all) => a.startsWith('--') ? [...out, [a.slice(2), all[i + 1]]] : out, []));
const url = args.url || 'http://127.0.0.1:8870', out = args.out || fileURLToPath(new URL('../brand/news', import.meta.url));
const W = 440, H = 180, KB = 40;

const SHOTS = {
  'trip-line': {hash: '#todos', ring: '.trip-line', top: 48, hide: '.setup-card,.ms-card,.xr-row,#head-line,.page-hello'},
  'how-do-you-know': {hash: '#graph/' + encodeURIComponent('email:mila@northwindanalytics.example'), ring: '.known-box', width: 480, top: 89, hide: '.org-actions', open: page => page.locator('[data-known=title]').first().click()},
  'spam-by-itself': {hash: '#routines', ring: '.rt-moved li', top: 42, open: page => page.locator('.rt-moved>summary').first().click()},
};

const {chromium} = await import('../tests/browser.mjs');
const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium', headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
let failed = 0;
mkdirSync(out, {recursive: true});
try {
  for (const [id, shot] of Object.entries(SHOTS)) {
    if (args.only && args.only !== id) continue;
    for (const theme of ['light', 'dark']) {
      const context = await browser.newContext({viewport: {width: shot.width || W, height: 1400}, colorScheme: theme, deviceScaleFactor: 2, reducedMotion: 'reduce', locale: 'en-US'});
      await context.route('**/*', route => new URL(route.request().url()).hostname === '127.0.0.1' ? route.continue() : route.abort());
      const page = await context.newPage();
      page.setDefaultTimeout(15000);
      await page.goto(url + '/' + shot.hash, {waitUntil: 'networkidle'});
      await page.addStyleTag({content: 'html{scrollbar-width:none!important;scrollbar-gutter:auto!important}' + (shot.hide ? shot.hide + '{display:none!important}' : '')});
      await shot.open?.(page);
      const target = page.locator(shot.ring).first();
      await target.waitFor();
      await target.scrollIntoViewIfNeeded();
      await page.evaluate(() => document.fonts.ready);
      // The ring is drawn over the page, so nothing in it moves
      const clip = await target.evaluate((el, {W, H, top}) => {
        const r = el.getBoundingClientRect(), x = Math.max(6, r.left - 8), ring = document.body.appendChild(document.createElement('div'));
        ring.style.cssText = `position:absolute;z-index:9999;left:${x}px;top:${r.top + scrollY - 5}px;width:${Math.min(innerWidth - 6, r.right + 8) - x}px;height:${r.height + 10}px;box-sizing:border-box;border:2px solid var(--c-accent);border-radius:12px;pointer-events:none`;
        return {x: (innerWidth - W) / 2, y: Math.max(0, r.top + scrollY - (top ?? Math.max(8, (H - r.height) / 2))), width: W, height: H};
      }, {W, H, top: shot.top});
      const png = await page.screenshot({clip, fullPage: true, animations: 'disabled'});
      // The browser writes the webp, a little smaller each time until it fits
      const webp = await page.evaluate(async ({png, max}) => {
        const image = new Image();
        image.src = 'data:image/png;base64,' + png;
        await image.decode();
        const canvas = Object.assign(document.createElement('canvas'), {width: image.width, height: image.height});
        canvas.getContext('2d').drawImage(image, 0, 0);
        for (let q = .9; q > .4; q -= .1) { const data = canvas.toDataURL('image/webp', q).split(',')[1]; if (data.length * .75 <= max) return data; }
        return '';
      }, {png: png.toString('base64'), max: KB * 1024});
      if (!webp) { failed++; console.log(`${id}-${theme}: over ${KB} KB`); }
      else { const file = join(out, `${id}-${theme}.webp`); writeFileSync(file, Buffer.from(webp, 'base64')); console.log(`${file} ${Math.round(webp.length * .75 / 1024)} KB`); }
      if (args.page) await page.screenshot({path: join(args.page, `${id}-${theme}-page.png`)});
      await context.close();
    }
  }
} finally { await browser.close(); }
process.exit(failed ? 1 : 0);
