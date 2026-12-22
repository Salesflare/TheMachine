// Starts of a preparation, and status checks on running Machine turns (a preparation, a review, a profile draft, Find my
// skills, a routine's run), from
// one long-running process, instead of a new `node preparation-run.mjs` per check: each of those loaded OpenClaw again
// (about 0.9 CPU-seconds and 175 MB), every few seconds while work ran. This process loads it once and answers each
// request with the same handle() the program runs, so the Gateway calls and receipts are the same. Stops, the other
// kinds' starts and a start with images still go through the program (machine/run_status.py).
//
// The service writes requests as JSON lines on stdin: {id, request}. Each answer is one JSON line on stdout:
// {id, receipt}, {id, failed: true} (an invalid request: the program would have exited non-zero), or {id, program: true}
// (not taken here: the service runs the program instead). Several can run at once. It exits when stdin closes, after
// IDLE_MS without a request, or, once nothing is in flight, after MAX_AGE_MS, over MAX_RSS of memory, or once OpenClaw
// was updated under it (its files are loaded lazily, so an old process could fail on files that are gone). It writes
// {bye: true} before it exits, so the service doesn't count a planned exit as a failure.
//
// Memory: the service starts it with a small V8 heap (run_status.py), where it levels off at about 230 MB over thousands
// of checks. With Node's default heap it grew by about 13 MB per 100 checks.
import {statSync} from 'node:fs';
import {basename} from 'node:path';
import {createInterface} from 'node:readline';
import {OPENCLAW, gatewayRuntime} from './openclaw-root.mjs';
import {handle} from './preparation-run.mjs';

export const IDLE_MS = 2 * 60 * 1000;
export const MAX_AGE_MS = 30 * 60 * 1000;
export const MAX_RSS = 250 * 1024 * 1024;  // a little over its steady size; never below its own start plus 50 MB
const ID = /^[A-Za-z0-9-]{1,64}$/;
// What is taken here. A start with images is not: up to 20 MB of them doesn't fit the small heap.
const taken = request => request?.action === 'status' ||
  (request?.action === 'start' && (request.kind ?? 'preparation') === 'preparation' && !request.attachments?.length);

// What says which OpenClaw is installed: its package.json, by inode, size and time (a reinstall replaces it).
export function installed(root = OPENCLAW) {
  try { const s = statSync(`${root}/package.json`); return `${s.ino}:${s.size}:${s.mtimeMs}`; } catch { return null; }
}

// Answer requests from `input` on `output`. runtime: OpenClaw's Gateway runtime; run: the handler; version: what is
// installed now (all stand-ins in tests).
export async function serve({runtime = gatewayRuntime, run = handle, input = process.stdin, output = process.stdout,
                             exit = code => process.exit(code), idleMs = IDLE_MS, maxAgeMs = MAX_AGE_MS,
                             version = installed, clock = Date.now, rss = process.memoryUsage.rss,
                             maxRss = MAX_RSS} = {}) {
  const {callGatewayFromCli} = await runtime();
  const started = clock(), loaded = version(), cap = Math.max(maxRss, rss() + 50 * 1024 * 1024);
  const write = line => output.write(JSON.stringify(line) + '\n');
  let idle, inFlight = 0, retiring = false, gone = false;
  const leave = () => { if (!gone) { gone = true; clearTimeout(idle); write({bye: true}); exit(0); } };
  const rest = () => { clearTimeout(idle); idle = setTimeout(leave, idleMs); };
  const settle = () => { if (retiring && inFlight === 0) leave(); };
  rest();
  write({ready: true});
  const lines = createInterface({input});
  lines.on('line', async line => {
    rest();
    let given;
    try { given = JSON.parse(line); } catch { return; }
    if (typeof given?.id !== 'string' || !ID.test(given.id)) return;
    if (!retiring && (clock() - started > maxAgeMs || rss() > cap || version() !== loaded)) retiring = true;
    // Anything else, and anything once it is on its way out, goes back to the program.
    if (retiring || !taken(given.request)) { write({id: given.id, program: true}); settle(); return; }
    inFlight += 1;
    try { write({id: given.id, receipt: await run(given.request, callGatewayFromCli)}); }
    catch { write({id: given.id, failed: true}); }
    finally { inFlight -= 1; settle(); }
  });
  lines.on('close', leave);
}

// Run as the program (not imported): by its file name, which stays true through symlinks, spaces and Windows paths.
if (basename(process.argv[1] || '') === 'preparation-status-service.mjs') await serve();
