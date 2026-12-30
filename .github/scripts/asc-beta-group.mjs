// The Apple Watch trial's group of outside testers in TestFlight: made when it isn't there, empty, without a public link.
// Adds no build and no tester, and sends nothing to Apple's review. Prints what TestFlight still lacks, never contacts.
// Env: ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_FILE (the .p8 path).
import { createSign, createPrivateKey } from 'node:crypto';
import { readFileSync } from 'node:fs';

const NAME = 'Apple Watch trial', BUNDLE = 'computer.themachine.app';
const b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');
const now = Math.floor(Date.now() / 1000);
const head = b64({ alg: 'ES256', kid: process.env.ASC_KEY_ID, typ: 'JWT' });
const body = b64({ iss: process.env.ASC_ISSUER_ID, iat: now, exp: now + 600, aud: 'appstoreconnect-v1' });
const sig = createSign('SHA256').update(`${head}.${body}`).sign({ key: createPrivateKey(readFileSync(process.env.ASC_KEY_FILE)), dsaEncoding: 'ieee-p1363' }).toString('base64url');
async function asc(path, data) {
  const r = await fetch('https://api.appstoreconnect.apple.com/v1/' + path, {
    method: data ? 'POST' : 'GET', body: data && JSON.stringify(data),
    headers: { Authorization: `Bearer ${head}.${body}.${sig}`, 'Content-Type': 'application/json' } });
  const o = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`${path.split('?')[0]}: ${r.status} ${(o.errors || []).map(e => e.detail).join('; ')}`);
  return o;
}

const app = (await asc(`apps?filter[bundleId]=${BUNDLE}&fields[apps]=bundleId`)).data.find(a => a.attributes.bundleId === BUNDLE);
let groups = (await asc(`apps/${app.id}/betaGroups?limit=50`)).data;
if (!groups.some(g => g.attributes.name === NAME)) {
  await asc('betaGroups', { data: { type: 'betaGroups', attributes: { name: NAME, publicLinkEnabled: false, feedbackEnabled: true },
    relationships: { app: { data: { type: 'apps', id: app.id } } } } });
  groups = (await asc(`apps/${app.id}/betaGroups?limit=50`)).data;
}
for (const g of groups) {
  const a = g.attributes, testers = await asc(`betaGroups/${g.id}/relationships/betaTesters?limit=200`);
  const builds = await asc(`betaGroups/${g.id}/relationships/builds?limit=200`);
  console.log(`group "${a.name}": ${a.isInternalGroup ? 'internal' : 'external'}, ${testers.data.length} testers, ${builds.data.length} builds, public link ${a.publicLinkEnabled ? 'on' : 'off'}`);
}
for (const l of (await asc(`apps/${app.id}/betaAppLocalizations`)).data)
  console.log(`beta information ${l.attributes.locale}: description ${l.attributes.description ? 'there' : 'missing'}, feedback email ${l.attributes.feedbackEmail ? 'there' : 'missing'}, privacy policy ${l.attributes.privacyPolicyUrl ? 'there' : 'missing'}`);
const d = (await asc(`apps/${app.id}/betaAppReviewDetail`)).data.attributes;
console.log(`review details: contact ${d.contactEmail && d.contactPhone && d.contactFirstName ? 'there' : 'missing'}, demo account ${d.demoAccountRequired ? 'required' : 'not required'}, notes ${d.notes ? d.notes.length + ' characters' : 'none'}`);
