// Files that hold sign-in keys and that no AI run reads (config `block_key_files`, off by default): OpenClaw's config,
// Codex's sign-in and AWS's credentials, with their backup copies. The list and the words are in key-files.json;
// machine/key_files.py is the same check for The Machine's own code. tests/key_files_cases.json goes through both.
//
// A file tool names the file it opens, so there the check holds: links, .. and ~ are followed. A shell command is only
// read from its text: that stops a run that opens the file by itself or because a message told it to, not one that hides
// the name (a script file, an encoded path). Closing that would take the file away from the whole command, and then
// `aws`, `codex` and `openclaw` started from it can't sign in either.
import {readFileSync, readdirSync} from 'node:fs';
import {realpath, stat} from 'node:fs/promises';
import {homedir} from 'node:os';
import {basename, dirname, resolve} from 'node:path';
import {commandStages, lines} from './outbound-urls.ts';

const RULES = JSON.parse(readFileSync(new URL('./key-files.json', import.meta.url), 'utf8'));
export const KEY_FILE_REFUSAL: string = RULES.refusal;
const set = (name: string) => new Set<string>(RULES[name]);
const TEXT = set('text_params'), NOT_READ = set('only_names_or_writes'), FOLDER_TOOLS = set('whole_folder_tools');
const WRAPPERS = set('wrappers'), SHELLS = set('shells'), CODE = set('interpreters'), LOOKERS = set('lookers');
const COPIERS = set('copiers'), SEARCHERS = set('searchers');
const WAIT_MS = 1500;  // a network drive that hangs: the names were checked, the tool finds out about the drive itself
const DEPTH = 5, MANY = 400;

const tilde = (path: string) => path.replace(new RegExp(`^~(?:${basename(homedir()).replace(/\W/g, '\\$&')})?(?=/|$)`), () => homedir());
const at = (folder: string, path: string) => resolve(folder, tilde(path));

// The files themselves, as this Machine has them.
export function keyFiles(config: any = {}): string[] {
  const named = RULES.files.map((file: string) => file.replace(/^\$(\w+)/, (_: string, name: string) => String(process.env[name] || '').trim() || '\0'));
  if (config?.openclaw_config) named.push(String(config.openclaw_config));
  if (config?.openclaw_state) named.push(dirname(dirname(String(config.openclaw_state))) + '/openclaw.json');
  return [...new Set<string>(named.filter((file: string) => !file.includes('\0')).map((file: string) => at('/', file)))];
}
// auth.json itself, or a copy next to it: auth.json.bak, auth.json~, openclaw.json.last-good, .auth.json.swp
const isCopy = (name: string, key: string) => name === key || (name.startsWith(key) && !/[A-Za-z0-9]/.test(name[key.length])) || name === `.${key}.swp`;
const named = (path: string, keys: string[]) => keys.some(key => dirname(path) === dirname(key) && isCopy(basename(path), basename(key)));
const folders = (keys: string[]) => keys.map(key => dirname(key)).filter(folder => !(homedir() + '/').startsWith(folder.replace(/\/$/, '') + '/'));
function withCopies(keys: string[]) {
  const found = new Set(keys);
  for (const folder of new Set(keys.map(key => dirname(key)))) {
    try { for (const name of readdirSync(folder)) if (named(`${folder}/${name}`, keys)) found.add(`${folder}/${name}`); } catch {}
  }
  return [...found];
}

type Read = {path: string; folder?: boolean};

// Whether one of these is a key file: by its name, by where a link ends, or as a second (hard) link to it.
async function anyKey(reads: Read[], keys: string[]): Promise<boolean> {
  const whole = folders(keys);
  if (reads.some(r => named(r.path, keys) || (r.folder && whole.includes(r.path)))) return true;
  const real = (path: string) => realpath(path).catch(() => '');
  const look = async () => {
    const paths = (await Promise.all([...new Map(reads.map(r => [r.path, r])).values()].slice(0, MANY)
      .map(async r => ({...r, path: await real(r.path)})))).filter(r => r.path);
    if (!paths.length) return false;
    const files = withCopies(keys);
    const ends = (await Promise.all(files.map(real))).filter(Boolean);
    const homes = (await Promise.all(keys.map(async key => ({folder: await real(dirname(key)), name: basename(key)})))).filter(k => k.folder);
    const realKeys = homes.map(k => `${k.folder}/${k.name}`), realWhole = folders(realKeys);
    if (paths.some(r => ends.includes(r.path) || named(r.path, realKeys) || (r.folder && realWhole.includes(r.path)))) return true;
    const id = async (path: string) => { const s = await stat(path).catch(() => undefined); return s?.isFile() && s.nlink > 1 ? `${s.dev}:${s.ino}` : ''; };
    const linked = (await Promise.all(ends.map(id))).filter(Boolean);
    return linked.length > 0 && (await Promise.all(paths.map(r => id(r.path)))).some(one => linked.includes(one));
  };
  let timer: any;
  try { return await Promise.race([look(), new Promise<boolean>(done => { timer = setTimeout(() => done(false), WAIT_MS); })]); }
  finally { clearTimeout(timer); }
}

// --- a shell command, from its text -----------------------------------------------------------------------------------

const unquoted = (token: string) => token.replace(/['"\\]/g, '');
const INNER = /\$\(((?:[^()]|\([^()]*\))*)\)|`([^`]*)`/g;
const HEREDOC = /<<-?[ \t]*(['"]?)(\w+)\1([^\n]*)\n([\s\S]*?)\n[ \t]*\2(?=\s|\)|$)/g;

function braces(text: string): string[] {
  let out = [text];
  for (let i = 0; i < 4 && out.length < 64; i++) out = out.flatMap(one => {
    const found = /\{([^{}]*,[^{}]*)\}/.exec(one);
    return found ? found[1].split(',').map(part => one.slice(0, found.index) + part + one.slice(found.index + found[0].length)) : [one];
  });
  return out;
}
function glob(pattern: string) {
  const body = pattern.replace(/\[!?[^\]/]+\]|[\s\S]/g, (part, i: number) => part.length > 1 ? part.replace('[!', '[^').replace(/\\/g, '\\\\')
    : part === '*' ? (pattern[i - 1] === '/' ? '(?!\\.)' : '') + '[^/]*' : part === '?' ? '[^/]' : part.replace(/[.*+?^${}()|[\]\\]/, '\\$&'));
  try { return new RegExp(`^${body}$`); } catch { return undefined; }
}

class Command {
  reads: Read[] = [];
  vars = new Map<string, string>();
  keys: string[];
  cwd: string;
  constructor(keys: string[], cwd: string) { this.keys = keys; this.cwd = cwd; }

  filled(token: string) {
    return unquoted(token).replace(/\$(?:(\w+)|\{(\w+)(?::?[-=][^}]*)?\})/g, (_, a, b) => this.vars.get(a || b) ?? process.env[a || b] ?? '');
  }
  add(word: string, bases: string[], folder = false) {
    for (const one of braces(word)) for (const base of bases) {
      const path = at(base, one.replace(/^file:\/\//, ''));
      if (!/[*?[]/.test(one)) { this.reads.push({path, folder}); continue; }
      const pattern = glob(path);
      for (const file of pattern ? withCopies(this.keys) : []) if (pattern!.test(file)) this.reads.push({path: file});
    }
  }
  // One argument: the word itself, or the path in --file=path, -d @path, -fpath, a:b
  word(token: string, bases: string[], folder: boolean) {
    const word = this.filled(token).replace(/^(?:\$\(|[(`])+/, '').replace(/[)`]+$/, '');
    if (!word) return;
    for (const part of new Set([word, ...(/\s/.test(word) ? [] : [word.replace(/^-\w/, ''), ...word.split(/[=@:]/)])])) if (part) this.add(part, bases, folder);
  }
  // Code (python -c, node -e, awk, a heredoc): every path written in it, also one joined from pieces next to each other.
  code(text: string) {
    const plain = text.replace(/\$\{?(?:process\.env\.)?HOME\}?/g, homedir());
    for (const word of plain.split(/[\s'"`,;()[\]{}<>|=]+/)) if (/[/~]/.test(word) || RULES.files.some((file: string) => basename(file) === word)) {
      this.add(word, [this.cwd]);
      if (word.startsWith('/.')) this.add(homedir() + word, ['/']);
    }
    const joined = plain.replace(/\/?['"]\s*\)?\s*[,/+]\s*['"]\/?/g, '/');
    if (joined !== plain) for (const word of joined.split(/[\s'"`,;()[\]{}<>|=]+/)) if (/^~?\/?\.\w/.test(word)) this.add(word.replace(/^~?\/?/, homedir() + '/'), ['/']);
  }
  text(command: string, depth = 0) {
    if (depth > DEPTH) return;
    const bodies: {body: string; quoted: boolean}[] = [];
    const bare = command.replace(HEREDOC, (_, quote, _end, rest, body) => { bodies.push({body, quoted: !!quote}); return `<<HEREDOC ${rest}\n`; });
    for (const inner of bare.matchAll(INNER)) this.text(inner[1] ?? inner[2], depth + 1);
    const stages = commandStages(lines(bare)), xargs = stages.some(stage => stage.some(token => unquoted(token) === 'xargs'));
    for (const stage of stages) this.stage(stage, depth, xargs, bodies);
  }
  stage(stage: string[], depth = 0, xargs = false, bodies: {body: string; quoted: boolean}[] = []) {
    let i = 0, wrapped = false;
    for (; i < stage.length; i++) {
      const token = this.filled(stage[i]).replace(/^(?:\$\(|[(`!{])+/, ''), given = /^(\w+)=([\s\S]*)$/.exec(token);
      if (given) this.vars.set(given[1], tilde(given[2]));
      else if (WRAPPERS.has(basename(token))) wrapped = true;
      else if (token && !/^(?:then|do|else|elif|if|while|until)$/.test(token) && !(wrapped && /^(?:-|\d)/.test(token))) break;
    }
    const program = basename(this.filled(stage[i] || '').replace(/^(?:\$\(|[(`!{])+/, ''));
    const args = stage.slice(i + (/^\d*[<>]/.test(program) ? 0 : 1));
    // What the command writes to (> file) isn't read; a heredoc belongs to the program it is given to.
    const kept: string[] = [], bases = [this.cwd];
    let doc: {body: string; quoted: boolean} | undefined;
    for (let n = 0; n < args.length; n++) {
      if (args[n] === '<<') { doc = bodies.shift(); n++; }
      else if (/^&?>+$/.test(args[n])) n++;
      else if (args[n] === '-C') bases.push(at(this.cwd, this.filled(args[++n] || '')));
      else if (!/^<+$/.test(args[n])) kept.push(args[n]);
    }
    if (doc && !doc.quoted) for (const inner of doc.body.matchAll(INNER)) this.text(inner[1] ?? inner[2], depth + 1);
    const words = () => kept.filter(token => !token.startsWith('-'));
    if (program === 'cd' || program === 'pushd') { this.cwd = at(this.cwd, this.filled(words()[0] || '~')); return; }
    if (program === 'export') for (const token of kept) { const given = /^(\w+)=([\s\S]*)$/.exec(this.filled(token)); if (given) this.vars.set(given[1], tilde(given[2])); }
    if (SHELLS.has(program)) {
      if (doc) this.text(doc.body, depth + 1);
      if (program === 'eval') return this.text(kept.map(unquoted).join(' '), depth + 1);
      for (const token of kept) if (/\s/.test(token)) this.text(token.replace(/\\(["$`\\])/g, '$1'), depth + 1);
    } else if (CODE.has(program.replace(/[\d.]+$/, ''))) {
      if (doc) this.code(doc.body);
      for (const token of kept) if (/[\s()]/.test(token)) this.code(token);
    }
    const needs = RULES.whole_folder[program];
    const folder = needs !== undefined && (!needs || kept.some(token => new RegExp(needs).test(token))) &&
      !kept.some(token => /^(?:--exclude|--glob|--iglob|-g|-x)/.test(token));
    if (LOOKERS.has(program) && !folder && !xargs) return;
    let read = kept;
    if (SEARCHERS.has(program) && !kept.some(token => /^(?:-e|-f|--regexp|--file)/.test(token)) && words().length > 1) {
      const pattern = kept.findIndex(token => !token.startsWith('-'));
      read = kept.filter((_, n) => n !== pattern);
    }
    if (folder && SEARCHERS.has(program) && words().length < 2) this.reads.push({path: this.cwd, folder});
    if (COPIERS.has(program) && words().length > 1 && !kept.some(token => /^(?:-t|--target-directory)/.test(token))) read = read.slice(0, read.lastIndexOf(words().at(-1)!));
    for (const token of read) this.word(token, bases, folder);
  }
}

// --- a tool call ------------------------------------------------------------------------------------------------------

const SHELL_TOOLS = new Set(['exec', 'bash', 'shell', 'shell_command', 'exec_command', 'local_shell']);

export async function readsKeyFile(tool: string, params: any, workspace: string, config: any = {}): Promise<boolean> {
  if (NOT_READ.has(tool) || !params || typeof params !== 'object') return false;
  const keys = keyFiles(config), reads: Read[] = [];
  const cwd = at(workspace, String(params.cwd || params.workdir || '.'));
  const run = (command: any) => {
    const shell = new Command(keys, cwd);
    if (Array.isArray(command)) shell.stage(command.map(String)); else shell.text(String(command));
    reads.push(...shell.reads);
  };
  const folder = FOLDER_TOOLS.has(tool);
  const walk = (value: any, key: string, depth: number) => {
    if (depth > 6 || reads.length > MANY) return;
    if (key === 'command' || key === 'cmd' || (tool === 'process' && (key === 'data' || key === 'text'))) {
      if (typeof value === 'string' || Array.isArray(value)) return run(value);
    }
    if (typeof value === 'string') {
      if (TEXT.has(key) || value.length > 4096 || /[\n\0]/.test(value) || /^(?!file:)[a-z][a-z0-9+.-]+:\/\//i.test(value)) return;
      let path = value.trim().replace(/^MEDIA\s*:\s*/i, '').replace(/^@(?=[/~.])/, '');
      if (/^file:/i.test(path)) { path = path.replace(/^file:(?:\/\/(?:localhost)?(?=\/))?/i, '').replace(/[?#].*$/, ''); try { path = decodeURIComponent(path); } catch {} }
      if (path) reads.push({path: at(cwd, path), folder});
    } else if (Array.isArray(value)) for (const item of value) walk(item, key, depth + 1);
    else if (value && typeof value === 'object') for (const [name, item] of Object.entries(value)) walk(item, name, depth + 1);
  };
  if (SHELL_TOOLS.has(tool)) run(params.command ?? params.cmd ?? params.action?.command ?? '');
  else {
    walk(params, '', 0);
    // A changed file comes back with the lines around the change; a new or deleted one doesn't.
    if (tool === 'apply_patch') for (const value of Object.values(params)) if (typeof value === 'string')
      for (const found of value.matchAll(/^\*\*\* Update File: (.+)$/gm)) reads.push({path: at(cwd, found[1].trim())});
  }
  return reads.length > 0 && anyKey(reads, keys);
}
