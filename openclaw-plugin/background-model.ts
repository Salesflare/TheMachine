import {readFileSync} from 'node:fs';

const {gpt} = JSON.parse(readFileSync(new URL('./model-families.json', import.meta.url), 'utf8'));
const family = new RegExp(`^${gpt}$`, 'i');
const astra = (ref: string) => family.exec(ref.split('@')[0].split('/').at(-1) || '')?.[2]?.toLowerCase() === 'astra';

export function backgroundFallbacks(config: any, ctx: any) {
  const key = ctx.sessionKey || '';
  const isolated = /^agent:main:assistant-review-(signals|routine|profile|skills)-[a-f0-9]{32}$/.test(key);
  const ahead = /^agent:main:assistant-review-preparation-[a-f0-9]{32}$/.test(key) &&
    ctx.inputProvenance?.kind === 'internal_system' && ctx.inputProvenance?.sourceTool === 'machine-background';
  const oneShot = /^agent:main:explicit:model-run-[a-f0-9-]{36}$/.test(key);
  if (!(isolated || ahead || oneShot)) return;
  const agent = config?.agents?.entries?.main ?? config?.agents?.list?.find((entry: any) => entry?.id === 'main');
  const defaults = config?.agents?.defaults?.model;
  const primary = (typeof agent?.model === 'string' ? agent.model : agent?.model?.primary) ??
    (typeof defaults === 'string' ? defaults : defaults?.primary);
  const fallbacks = agent?.model?.fallbacks ?? defaults?.fallbacks ?? [];
  const blocked = fallbacks.filter((ref: string) => astra(ref));
  if (!blocked.length && !(typeof primary === 'string' && astra(primary))) return;
  // An explicit override of the primary already disables the inherited chain. Do not put it back.
  const requested = `${ctx.modelProviderId}/${ctx.modelId}`;
  return {fallbacksOverride: requested === primary ? fallbacks.filter((ref: string) => !astra(ref)) : []};
}
