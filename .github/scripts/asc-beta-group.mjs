// The Apple Watch trial's group of outside testers in TestFlight: made when it isn't there, empty, without a public link.
// Fills the beta description, the review notes and What to Test (BUILD) from mobile/ios/watch-beta, and the review's contact
// from the App Store version's own App Review information. With SUBMIT=true it adds BUILD to that group and sends it to
// Apple's beta review. With INVITE=true and an approved build it adds TESTER (an address, from a secret) to the group, and Apple mails the
// invitation. Prints what is there or missing, never a name, number or address.
// Env: ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_FILE (the .p8 path), BUILD (optional: an uploaded build's number).
import { createSign, createPrivateKey } from 'node:crypto';
import { readFileSync } from 'node:fs';

const NAME = 'Apple Watch trial', BUNDLE = 'computer.themachine.app', FEEDBACK = 'support@themachine.computer';
const b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');
const now = Math.floor(Date.now() / 1000);
const head = b64({ alg: 'ES256', kid: process.env.ASC_KEY_ID, typ: 'JWT' });
const body = b64({ iss: process.env.ASC_ISSUER_ID, iat: now, exp: now + 600, aud: 'appstoreconnect-v1' });
const sig = createSign('SHA256').update(`${head}.${body}`).sign({ key: createPrivateKey(readFileSync(process.env.ASC_KEY_FILE)), dsaEncoding: 'ieee-p1363' }).toString('base64url');
async function asc(path, data, method = data ? 'POST' : 'GET') {
  const r = await fetch('https://api.appstoreconnect.apple.com/v1/' + path, {
    method, body: data && JSON.stringify(data),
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
const text = name => readFileSync(new URL(`../../mobile/ios/watch-beta/${name}.txt`, import.meta.url), 'utf8').trim();
const there = v => v ? 'there' : 'MISSING';
const CONTACT = ['contactFirstName', 'contactLastName', 'contactPhone', 'contactEmail'];

// The iPhone app's own App Review information and support page, newest version first
const own = {};
let support = '';
for (const v of (await asc(`apps/${app.id}/appStoreVersions?filter[platform]=IOS&limit=10`)).data) {
  const d = (await asc(`appStoreVersions/${v.id}/appStoreReviewDetail`).catch(() => ({}))).data?.attributes || {};
  if (!own.contactEmail && CONTACT.every(k => d[k])) for (const k of CONTACT) own[k] = d[k];
  support ||= (await asc(`appStoreVersions/${v.id}/appStoreVersionLocalizations`)).data.map(l => l.attributes.supportUrl).find(Boolean) || '';
  console.log(`App Store ${v.attributes.versionString}, App Review information: ${CONTACT.map(k => `${k} ${there(d[k])}`).join(', ')}`);
}
console.log(`support page: ${support || 'MISSING'}`);

const review = (await asc(`apps/${app.id}/betaAppReviewDetail`)).data;
const set = { notes: text('review-notes'), demoAccountRequired: false };
if (!review.attributes.contactEmail && own.contactEmail) Object.assign(set, own);
await asc(`betaAppReviewDetails/${review.id}`, { data: { type: 'betaAppReviewDetails', id: review.id, attributes: set } }, 'PATCH');

let info = (await asc(`apps/${app.id}/betaAppLocalizations`)).data;
if (!info.length) await asc('betaAppLocalizations', { data: { type: 'betaAppLocalizations', attributes: { locale: 'en-US', description: text('description'), feedbackEmail: FEEDBACK }, relationships: { app: { data: { type: 'apps', id: app.id } } } } });
for (const l of info.filter(l => l.attributes.locale === 'en-US')) await asc(`betaAppLocalizations/${l.id}`, { data: { type: 'betaAppLocalizations', id: l.id, attributes: { description: text('description'), feedbackEmail: FEEDBACK } } }, 'PATCH');
info = (await asc(`apps/${app.id}/betaAppLocalizations`)).data;
for (const l of info) console.log(`beta information ${l.attributes.locale}: description ${there(l.attributes.description)}, feedback email ${there(l.attributes.feedbackEmail)}`);
const d = (await asc(`apps/${app.id}/betaAppReviewDetail`)).data.attributes;
console.log(`beta review: ${CONTACT.map(k => `${k} ${there(d[k])}`).join(', ')}, notes ${d.notes ? d.notes.length + ' characters' : 'MISSING'}`);

if (process.env.BUILD) {
  const b = (await asc(`builds?filter[app]=${app.id}&filter[version]=${process.env.BUILD}&filter[preReleaseVersion.platform]=IOS&include=preReleaseVersion,buildBetaDetail`));
  if (!b.data.length) throw new Error(`build ${process.env.BUILD} is not at Apple yet`);
  const id = b.data[0].id, of = type => b.included?.find(i => i.type === type)?.attributes || {};
  const notes = (await asc(`builds/${id}/betaBuildLocalizations`)).data, en = notes.find(l => l.attributes.locale === 'en-US');
  if (en) await asc(`betaBuildLocalizations/${en.id}`, { data: { type: 'betaBuildLocalizations', id: en.id, attributes: { whatsNew: text('what-to-test') } } }, 'PATCH');
  else await asc('betaBuildLocalizations', { data: { type: 'betaBuildLocalizations', attributes: { locale: 'en-US', whatsNew: text('what-to-test') }, relationships: { build: { data: { type: 'builds', id } } } } });
  const t = of('buildBetaDetails');
  console.log(`build ${of('preReleaseVersions').version} (${process.env.BUILD}): ${b.data[0].attributes.processingState}, internal testing ${t.internalBuildState}, outside testing ${t.externalBuildState}, What to Test filled in`);
  if (process.env.SUBMIT === 'true') {
    const group = groups.find(g => g.attributes.name === NAME);
    if (group.attributes.isInternalGroup || t.externalBuildState !== 'READY_FOR_BETA_SUBMISSION') throw new Error(`not submitted: outside testing is ${t.externalBuildState}`);
    const detail = b.included.find(i => i.type === 'buildBetaDetails');
    await asc(`buildBetaDetails/${detail.id}`, { data: { type: 'buildBetaDetails', id: detail.id, attributes: { autoNotifyEnabled: true } } }, 'PATCH');
    await asc(`betaGroups/${group.id}/relationships/builds`, { data: [{ type: 'builds', id }] });
    const has = (await asc(`betaGroups/${group.id}/relationships/builds?limit=200`)).data.some(x => x.id === id);
    console.log(`build in "${NAME}": ${has}`);
    if ((await asc(`builds/${id}/betaAppReviewSubmission`).catch(() => ({}))).data) console.log('a beta review was there already');
    else await asc('betaAppReviewSubmissions', { data: { type: 'betaAppReviewSubmissions', relationships: { build: { data: { type: 'builds', id } } } } });
  }
  const sent = (await asc(`builds/${id}/betaAppReviewSubmission`).catch(() => ({}))).data;
  const state = (await asc(`builds/${id}/buildBetaDetail`)).data.attributes.externalBuildState;
  console.log(`beta review of ${process.env.BUILD}: ${sent ? `${sent.attributes.betaReviewState}, sent ${sent.attributes.submittedDate}` : 'not sent'}, outside testing ${state}`);
  if (process.env.INVITE === 'true') {
    const quiet = async (what, call) => { try { return await call(); } catch (e) { throw new Error(`${what}: ${/: (\d{3}) /.exec(e.message)?.[1] || 'no answer'}`); } };  // Apple's words may hold the address
    const group = groups.find(g => g.attributes.name === NAME), email = (process.env.TESTER || '').trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) throw new Error('no tester address');
    if (!['BETA_APPROVED', 'IN_BETA_TESTING'].includes(state)) throw new Error(`nobody invited: outside testing is ${state}`);
    const find = async () => (await quiet('find the tester', () => asc(`betaTesters?filter[email]=${encodeURIComponent(email)}&filter[apps]=${app.id}`))).data[0];
    let tester = await find();
    if (!tester) tester = (await quiet('add the tester', () => asc('betaTesters', { data: { type: 'betaTesters', attributes: { email }, relationships: { betaGroups: { data: [{ type: 'betaGroups', id: group.id }] } } } }))).data;
    else await quiet('add the tester to the group', () => asc(`betaGroups/${group.id}/relationships/betaTesters`, { data: [{ type: 'betaTesters', id: tester.id }] }));
    await new Promise(r => setTimeout(r, 15000));
    let now = (await find())?.attributes.state;
    if (now === 'NOT_INVITED') {
      await quiet('invite', () => asc('betaTesterInvitations', { data: { type: 'betaTesterInvitations', relationships: { app: { data: { type: 'apps', id: app.id } }, betaTester: { data: { type: 'betaTesters', id: tester.id } } } } }));
      now = (await find())?.attributes.state;
    }
    const count = (await asc(`betaGroups/${group.id}/relationships/betaTesters?limit=200`)).data.length;
    console.log(`tester: ${now}, ${count} in "${NAME}", ${new Date().toISOString()}`);
  }
}
