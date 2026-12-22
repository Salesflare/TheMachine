// Shows an iOS version in App Store Connect, and with SUBMIT=true sends it to App Review: makes the version if it isn't
// there, writes its What's New, attaches the uploaded build and submits. Without SUBMIT it only reads. Running it again
// is safe: a version already with Apple is left alone, and what a stopped run made is used again.
// Env: ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_FILE (the .p8 path), APP_VERSION (1.0.9), BUILD (its build number), WHATS_NEW.
import { createSign, createPrivateKey } from 'node:crypto';
import { readFileSync } from 'node:fs';

const { APP_VERSION, BUILD, WHATS_NEW, SUBMIT, ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_FILE } = process.env;
const BUNDLE = 'computer.themachine.app';
const stop = why => { console.log(`::error::${why}`); process.exit(1); };
if (!/^\d+(\.\d+){1,2}$/.test(APP_VERSION || '')) stop('the version should look like 1.0.9');
if (!/^\d+$/.test(BUILD || '')) stop('the build should be a number');

const b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');
const key = createPrivateKey(readFileSync(ASC_KEY_FILE));
function token() {
  const now = Math.floor(Date.now() / 1000);
  const text = `${b64({ alg: 'ES256', kid: ASC_KEY_ID, typ: 'JWT' })}.${b64({ iss: ASC_ISSUER_ID, iat: now, exp: now + 600, aud: 'appstoreconnect-v1' })}`;
  return `${text}.${createSign('SHA256').update(text).sign({ key, dsaEncoding: 'ieee-p1363' }).toString('base64url')}`;
}
async function asc(method, path, data) {
  const r = await fetch(`https://api.appstoreconnect.apple.com/v1/${path}`, {
    method,
    headers: { Authorization: `Bearer ${token()}`, 'Content-Type': 'application/json' },
    body: data && JSON.stringify({ data }),
  });
  const text = await r.text();
  if (r.ok) return text ? JSON.parse(text) : {};
  let why = '';
  try {
    const { errors = [] } = JSON.parse(text);
    const more = errors.flatMap(e => Object.values(e.meta?.associatedErrors || {}).flat());
    why = [...errors, ...more].map(e => `${e.code}: ${e.detail || e.title}`).join('; ');
  } catch { /* not JSON: the status says enough */ }
  return stop(`Apple said ${r.status} to ${method} ${path.split('?')[0]}. ${why}`);
}
const ref = (type, id) => ({ data: { type, id } });

const app = (await asc('GET', `apps?filter[bundleId]=${BUNDLE}`)).data.find(a => a.attributes.bundleId === BUNDLE);
if (!app) stop(`no app ${BUNDLE} for this key`);
const versions = (await asc('GET', `apps/${app.id}/appStoreVersions?filter[platform]=IOS&limit=10`)).data;
for (const v of versions) console.log(`version ${v.attributes.versionString}: ${v.attributes.appVersionState || v.attributes.appStoreState}, release ${v.attributes.releaseType}`);
const build = (await asc('GET', `builds?filter[app]=${app.id}&filter[version]=${BUILD}&filter[preReleaseVersion.version]=${APP_VERSION}&filter[preReleaseVersion.platform]=IOS`)).data[0];
console.log(`build ${APP_VERSION} (${BUILD}): ${build ? build.attributes.processingState : 'not at Apple'}`);
const open = (await asc('GET', `reviewSubmissions?filter[app]=${app.id}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW,WAITING_FOR_REVIEW,IN_REVIEW,UNRESOLVED_ISSUES`)).data;
for (const s of open) console.log(`review submission: ${s.attributes.state}`);
let version = versions.find(v => v.attributes.versionString === APP_VERSION);
if (SUBMIT !== 'true') process.exit(0);

const EDITABLE = ['PREPARE_FOR_SUBMISSION', 'DEVELOPER_REJECTED', 'REJECTED', 'METADATA_REJECTED', 'INVALID_BINARY'];
const state = version && (version.attributes.appVersionState || version.attributes.appStoreState);
if (version && !EDITABLE.includes(state)) stop(`${APP_VERSION} is ${state}: nothing to submit`);
if (!WHATS_NEW?.trim()) stop("What's New is empty");
if (build?.attributes.processingState !== 'VALID') stop(`build ${BUILD} isn't ready at Apple yet`);
if (open.some(s => s.attributes.state !== 'READY_FOR_REVIEW')) stop('another submission is still with Apple');

if (!version) {
  version = (await asc('POST', 'appStoreVersions', {
    type: 'appStoreVersions',
    attributes: { platform: 'IOS', versionString: APP_VERSION, releaseType: 'AFTER_APPROVAL' },
    relationships: { app: ref('apps', app.id) },
  })).data;
  console.log(`made version ${APP_VERSION}`);
}
for (const l of (await asc('GET', `appStoreVersions/${version.id}/appStoreVersionLocalizations`)).data) {
  await asc('PATCH', `appStoreVersionLocalizations/${l.id}`, { type: 'appStoreVersionLocalizations', id: l.id, attributes: { whatsNew: WHATS_NEW.trim() } });
  console.log(`What's New written for ${l.attributes.locale}`);
}
await asc('PATCH', `appStoreVersions/${version.id}/relationships/build`, { type: 'builds', id: build.id });
console.log(`attached build ${BUILD}`);

const submission = open[0] || (await asc('POST', 'reviewSubmissions', {
  type: 'reviewSubmissions', attributes: { platform: 'IOS' }, relationships: { app: ref('apps', app.id) },
})).data;
// A submission left open earlier may hold something else: only this version goes to Apple
const items = (await asc('GET', `reviewSubmissions/${submission.id}/items?include=appStoreVersion`)).data;
const mine = i => i.relationships?.appStoreVersion?.data?.id === version.id;
if (items.some(i => !mine(i))) stop('an open submission holds other items: look at it in App Store Connect');
if (!items.length) {
  await asc('POST', 'reviewSubmissionItems', {
    type: 'reviewSubmissionItems',
    relationships: { reviewSubmission: ref('reviewSubmissions', submission.id), appStoreVersion: ref('appStoreVersions', version.id) },
  });
}
const sent = (await asc('PATCH', `reviewSubmissions/${submission.id}`, { type: 'reviewSubmissions', id: submission.id, attributes: { submitted: true } })).data;
console.log(`submitted ${APP_VERSION} (${BUILD}): ${sent.attributes.state}`);
