// Calls the core from JavaScript: the same names and numbers as the app's Python (core/try/expected.py), or it fails.
//   node core/try/web.mjs <folder wasm-bindgen wrote>
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {resolve} from 'node:path';

const load = performance.now();
const core = createRequire(import.meta.url)(resolve(process.argv[2], 'machine_core_web.js'));
const loaded = performance.now() - load;

function madeUp(count) {
  const out = new Uint8Array(count);
  let seed = 7n;
  for (let i = 0; i < count; i++) {
    seed = (seed * 1103515245n + 12345n) % 2147483648n;
    out[i] = Number(seed >> 16n & 255n);
  }
  return out;
}

assert.deepEqual(['Café', 'РОМАШКА', 'さくら商事', 'Ørsted', 'Straße', 'Nguyễn Ánh'].map(t => core.fold(t)),
  ['cafe', 'ромашка', 'さくら商事', 'orsted', 'strasse', 'nguyen anh']);
const data = madeUp(256 * 1001), rows = data.slice(0, 256000), probe = Int8Array.from(data.slice(256000), b => Math.max(b, 1) - 128);
const vectors = new core.Vectors(256);
assert(vectors.add(rows));
let total = 0;
for (const score of vectors.scores(probe)) total = Math.imul(total, 31) + score >>> 0;
assert.equal(total, 3046010828);
const near = core.nearest(rows, data.slice(-32), new Uint8Array(), 20);
let places = 0;
for (let i = 0; i < 20; i++) places += (i + 1) * (near[2 * i] * 10000 + near[2 * i + 1]);
assert.equal(places, 220042585);

const median = work => Array.from({length: 7}, () => { const start = performance.now(); work(); return (performance.now() - start) * 1000; }).sort((a, b) => a - b)[3].toFixed(0);
for (let i = 1; i < 20; i++) vectors.add(rows);
const codes = new Uint8Array(32 * 100000).map((_, i) => rows[i % 256000]);
console.log(`the same as Python; loaded in ${loaded.toFixed(1)} ms; 20,000 scores (median of 7): ${median(() => vectors.scores(probe))} us, the best 20 ${median(() => vectors.best(probe, 20))} us; ` +
  `nearest 300 of 100,000: ${median(() => core.nearest(codes, data.slice(-32), new Uint8Array(), 300))} us; 10,000 folds: ${median(() => { for (let i = 0; i < 10000; i++) core.fold('José Muñoz García'); })} us`);
