// Import this first in a test that names days ("yesterday", "3 days ago", "Sat, Dec 19"): its clock and its pages' clocks
// (tests/browser.mjs) start at noon UTC today and run on from there. On the real clock a run over midnight made its data
// on one day and read the page on the next. tests/test_noon.mjs checks it.
function move(offset) {
  const Real = Date;
  class Moved extends Real {
    constructor(...given) { if (given.length) super(...given); else super(Real.now() + offset); }
    static now() { return Real.now() + offset; }
  }
  globalThis.Date = new Proxy(Moved, {apply: () => new Moved().toString()});
  Moved.prototype.constructor = globalThis.Date;
}
const offset = new Date().setUTCHours(12, 0, 0, 0) - Date.now();
move(offset);
globalThis.startAtNoon = (context) => context.addInitScript(move, offset);
