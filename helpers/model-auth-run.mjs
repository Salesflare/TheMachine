// Which model providers the Gateway has a working sign-in or key for (models.py model_ready): its models.authStatus,
// asked by this small program (about 100 MB for a second) instead of `openclaw models status` (400 to 520 MB, 10 s or
// more). Prints {providers: [...]}, names only, or {status: 'unavailable'}. Read-only. No credentials here.
import {gatewayRuntime} from './openclaw-root.mjs';
const WORKS = ['ok', 'expiring', 'static'];  // static: a key, which has no end date
try {
  const {callGatewayFromCli} = await gatewayRuntime();
  const said = await callGatewayFromCli('models.authStatus', {timeout: '15000'}, {agentId: 'main'}, {scopes: ['operator.read']});
  if (said?.unavailable || !Array.isArray(said?.providers)) throw new Error('unavailable');
  process.stdout.write(JSON.stringify({providers: said.providers.filter(p => WORKS.includes(p?.status)).map(p => p.provider)}));
} catch {
  process.stdout.write(JSON.stringify({status: 'unavailable'}));
}
