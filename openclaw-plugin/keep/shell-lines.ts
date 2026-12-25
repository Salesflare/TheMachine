// Small shell lexer: keep quoted arguments together, but check every separate command.
// This catches ordinary mistakes; Python and other legitimate tools remain available.
export function commandStages(text: string) {
  const tokens = text.match(/(?:"(?:\\.|[^"\\])*"|'[^']*'|\\.|[^\s;&|<>])+|&&|\|\||[;&|<>]+/g) || [];
  const stages: string[][] = [[]];
  for (const token of tokens) {
    if (/^[;&|]+$/.test(token)) stages.push([]);
    else stages.at(-1)!.push(token.replace(/^(['"])(.*)\1$/, '$2'));
  }
  return stages.filter(s => s.length);
}

// Newlines outside quotes end a command, as ; does (a heredoc's lines are commands of the shell it feeds).
export function lines(text: string) {
  let out = '', quote = '';
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quote) { if (c === quote) quote = ''; else if (c === '\\' && quote === '"') { out += c + (text[++i] ?? ''); continue; } }
    else if (c === '\\') { out += c + (text[++i] ?? ''); continue; }
    else if (c === '"' || c === "'") quote = c;
    out += !quote && c === '\n' ? ';' : c;
  }
  return out;
}
