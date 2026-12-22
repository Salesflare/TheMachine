// Files that hold sign-in keys and that no AI run reads (config `block_key_files`, off by default): OpenClaw's config,
// Codex's sign-in and AWS's credentials, with their backup copies. The list and the words are in key-files.json;
// machine/key_files.py is the same check for The Machine's own code. tests/key_files_cases.json goes through both.
//
// A file tool names the file it opens, so there the check holds: links, .. and ~ are followed. A shell command is only
// read from its text: that stops a run that opens the file by itself or because a message told it to, not one that hides
// the name (a script file, an encoded path). Closing that would take the file away from the whole command, and then
// `aws`, `codex` and `openclaw` started from it can't sign in either.
import {readFileSync} from 'node:fs';
import {readdir, realpath, stat} from 'node:fs/promises';
import {homedir} from 'node:os';
import {basename, dirname, resolve} from 'node:path';
import {commandStages, lines} from './outbound-urls.ts';

const RULES = JSON.parse(readFileSync(new URL('./key-files.json', import.meta.url), 'utf8'));
export const KEY_FILE_REFUSAL: string = RULES.refusal;
const set = (name: string) => new Set<string>(RULES[name]);
const TEXT = set('text_params'), TEXT_TOOLS = set('text_tools'), NAMES_ONLY = set('only_names');
const FOLDER_TOOLS = set('whole_folder_tools'), TREE_TOOLS = set('whole_tree_tools');
const WRAPPERS = set('wrappers'), SHELLS = set('shells'), CODE = set('interpreters'), LOOKERS = set('lookers');
const COPIERS = set('copiers'), SEARCHERS = set('searchers');
const WAIT_MS = 1500;  // a network drive that hangs: the names were checked, the tool finds out about the drive itself
const KEPT_MS = 10_000;  // how long what is next to a key file is remembered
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
// path: what is read. folder: everything in it; tree: also everything below. pattern: a glob, for any file it fits.
type Read = {path: string; folder?: boolean; tree?: boolean; pattern?: RegExp};
const above = (path: string, key: string) => key.startsWith(path.replace(/\/$/, '') + '/');
const real = (path: string) => realpath(path).catch(() => '');
const linkId = async (path: string) => { const s = await stat(path).catch(() => undefined); return s?.isFile() && s.nlink > 1 ? `${s.dev}:${s.ino}` : ''; };

// What is on the disk around one key file: its copies, where they really are, and their other (hard) names. Remembered
// for KEPT_MS, and looked up once at a time: a folder on a drive that hangs costs one wait, not one for every call.
type Known = {copies: string[]; ends: string[]; real: string; ids: string[]};
const known = new Map<string, {since: number; ended?: number; found?: Known; look: Promise<Known>}>();
async function lookAround(key: string): Promise<Known> {
  const folder = dirname(key);
  const names = await readdir(folder).catch(() => [] as string[]);
  const copies = [...new Set([key, ...names.map(name => `${folder}/${name}`).filter(path => named(path, [key]))])];
  const ends = (await Promise.all(copies.map(real))).filter(Boolean), realFolder = await real(folder);
  return {copies, ends, real: realFolder && `${realFolder}/${basename(key)}`, ids: (await Promise.all(ends.map(linkId))).filter(Boolean)};
}
async function around(key: string): Promise<Known | undefined> {
  const now = Date.now();
  let entry = known.get(key);
  if (!entry || (entry.ended !== undefined && now - entry.ended > KEPT_MS)) {
    const made: any = {since: now};
    made.look = lookAround(key).then(found => { made.found = found; made.ended = Date.now(); return found; });
    known.set(key, entry = made);
  }
  if (entry!.found) return entry!.found;
  return now - entry!.since > WAIT_MS ? undefined : soon(entry!.look, undefined);
}
async function soon<T>(work: Promise<T>, otherwise: T): Promise<T> {
  let timer: any;
  try { return await Promise.race([work, new Promise<T>(done => { timer = setTimeout(() => done(otherwise), WAIT_MS); })]); }
  finally { clearTimeout(timer); }
}

// Whether one of these is a key file: by its name, by where a link ends, or as a second (hard) link to it.
async function anyKey(reads: Read[], keys: string[]): Promise<boolean> {
  const fits = (r: Read, files: string[]) => r.pattern ? files.some(file => r.pattern!.test(file))
    : named(r.path, files) || (!!r.folder && folders(files).includes(r.path)) || (!!r.tree && files.some(file => above(r.path, file)));
  if (reads.some(r => fits(r, keys))) return true;
  const found = (await Promise.all(keys.map(around))).filter(one => one !== undefined) as Known[];
  if (reads.some(r => r.pattern && fits(r, found.flatMap(one => one.copies)))) return true;
  const ends = new Set(found.flatMap(one => one.ends)), ids = new Set(found.flatMap(one => one.ids));
  const realKeys = found.map(one => one.real).filter(Boolean);
  const paths = [...new Map(reads.filter(r => !r.pattern).map(r => [r.path, r])).values()].slice(0, MANY);
  return soon(Promise.all(paths.map(async r => {
    const path = await real(r.path);
    return !!path && (ends.has(path) || fits({...r, path}, realKeys) || (ids.size > 0 && ids.has(await linkId(path))));
  })).then(all => all.includes(true)), false);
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
  cwd: string;
  constructor(cwd: string) { this.cwd = cwd; }

  filled(token: string) {
    return unquoted(token).replace(/\$(?:(\w+)|\{(\w+)(?::?[-=][^}]*)?\})/g, (_, a, b) => this.vars.get(a || b) ?? process.env[a || b] ?? '');
  }
  add(word: string, bases: string[], folder = false) {
    for (const one of braces(word)) for (const base of bases) {
      const path = at(base, one.replace(/^file:\/\//, ''));
      if (!/[*?[]/.test(one)) { this.reads.push({path, folder}); continue; }
      const pattern = glob(path);
      if (pattern) this.reads.push({path, pattern});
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
    let program = basename(this.filled(stage[i] || '').replace(/^(?:\$\(|[(`!{])+/, ''));
    const args = stage.slice(i + (/^\d*[<>]/.test(program) ? 0 : 1));
    // What the command writes to (> file) isn't read; a heredoc belongs to the program it is given to.
    let kept: string[] = [];
    const bases = [this.cwd];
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
    if (program === 'git' && words()[0] === 'grep') { program = 'grep'; kept = kept.slice(kept.indexOf('grep') + 1); }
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
  if (NAMES_ONLY.has(tool) || !params || typeof params !== 'object') return false;
  const keys = keyFiles(config), reads: Read[] = [];
  const cwd = at(workspace, String(params.cwd || params.workdir || '.'));
  const run = (command: any) => {
    const shell = new Command(cwd);
    if (Array.isArray(command)) shell.stage(command.map(String)); else shell.text(String(command));
    reads.push(...shell.reads);
  };
  const folder = FOLDER_TOOLS.has(tool), tree = TREE_TOOLS.has(tool);
  const walk = (value: any, key: string, depth: number) => {
    if (depth > 6 || reads.length > MANY) return;
    if (key === 'command' || key === 'cmd' || (tool === 'process' && (key === 'data' || key === 'text'))) {
      if (typeof value === 'string' || Array.isArray(value)) return run(value);
    }
    if (typeof value === 'string') {
      if ((TEXT.has(key) && TEXT_TOOLS.has(tool)) || value.length > 4096 || /[\n\0]/.test(value) || /^(?!file:)[a-z][a-z0-9+.-]+:\/\//i.test(value)) return;
      // As OpenClaw reads a file reference: MEDIA: and one @ in front, file://, a leftover closing tag. @name can also be a file's own name.
      let path = value.trim().replace(/^MEDIA\s*:\s*/i, '').replace(/<\/arg_value>>+$/, '');
      if (/^@[^@]/.test(path)) { reads.push({path: at(cwd, path), folder, tree}); path = path.slice(1); }
      if (/^file:/i.test(path)) { path = path.replace(/^file:(?:\/\/(?:localhost)?(?=\/))?/i, '').replace(/[?#].*$/, ''); try { path = decodeURIComponent(path); } catch {} }
      if (path) reads.push({path: at(cwd, path), folder, tree});
      if (path && tool === 'browser' && key === 'paths') reads.push({path: at(RULES.upload_folder, path)});
    } else if (Array.isArray(value)) for (const item of value) walk(item, key, depth + 1);
    else if (value && typeof value === 'object') for (const [name, item] of Object.entries(value)) walk(item, name, depth + 1);
  };
  if (SHELL_TOOLS.has(tool)) run(params.command ?? params.cmd ?? params.action?.command ?? '');
  else {
    walk(params, '', 0);
    // What was in a changed or overwritten file comes back with the result; a deleted one's lines don't.
    if (tool === 'apply_patch') for (const value of Object.values(params)) if (typeof value === 'string')
      for (const found of value.matchAll(/^\*\*\* (?:Add File|Update File|Move to): (.+)$/gm)) reads.push({path: at(cwd, found[1].trim())});
  }
  return reads.length > 0 && anyKey(reads, keys);
}
